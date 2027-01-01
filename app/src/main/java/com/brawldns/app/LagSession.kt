package com.brawldns.app

import android.content.Context
import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.atomic.AtomicLong

/**
 * v14 lag recorder (+ v15 lag doctor verdict in reports): while a VPN/boost session runs, it collects upstream
 * probe RTT samples (a light UDP probe every ~3s from the service, plus the
 * watchdog samples) and real DNS query latencies, then renders a shareable
 * plain-text report. Samples are also appended to filesDir/lag_session.txt
 * so a report can still be built if the process was killed mid-session.
 *
 * Honesty note (shown in the UI): this measures the DNS path and the
 * resolver/link RTT — in-match ping to the game server depends on the ISP
 * route and is not changed by DNS.
 */
object LagSession {

    data class ProbeStats(
        val count: Int,
        val lost: Int,
        val avgMs: Long,
        val minMs: Long,
        val maxMs: Long,
        val jitterMs: Long
    )

    private const val FILE_NAME = "lag_session.txt"
    private const val MAX_REPORT_SAMPLES = 90

    @Volatile
    var active: Boolean = false
        private set

    @Volatile
    var startedAtMs: Long = 0L
        private set

    @Volatile
    var endedAtMs: Long = 0L
        private set

    @Volatile
    var serverLabel: String = ""
        private set

    @Volatile
    var boostGameId: String = ""
        private set

    @Volatile
    var boostEndpointIp: String = ""
        private set

    @Volatile
    var boostEndpointMs: Long = -1L
        private set

    /** v15 egress exit info ("ip loc colo") + colo for the lag doctor. */
    @Volatile
    var egressDesc: String = ""
        private set

    @Volatile
    var egressColo: String = ""
        private set

    /** v17 relay snapshot line ("host:port_ping=.._path=.."), "" = unused. */
    @Volatile
    var relayDesc: String = ""
        private set

    /** v18 WARP tunnel snapshot line ("hs=..s_rx=.._tx=.._ep=.."), "" = unused. */
    @Volatile
    var warpDesc: String = ""
        private set

    private val lock = Object()
    private val probes = ArrayList<Long>()

    @Volatile
    private var logFile: File? = null

    val queryCount = AtomicLong(0)
    val queryFailCount = AtomicLong(0)
    private val queryLatencyTotalMs = AtomicLong(0)
    private val queryLatencySamples = AtomicLong(0)

    // v26 diagnostics: transport wins, winning rcodes, per-leg failure causes.
    private val transportWins = java.util.concurrent.ConcurrentHashMap<String, AtomicLong>()
    private val rcodeCounts = java.util.concurrent.ConcurrentHashMap<Int, AtomicLong>()
    private val failOutcomes = java.util.concurrent.ConcurrentHashMap<String, AtomicLong>()

    fun start(ctx: Context, label: String, boostGame: String) {
        synchronized(lock) {
            probes.clear()
            serverLabel = label
            boostGameId = boostGame
            startedAtMs = System.currentTimeMillis()
            endedAtMs = 0L
            boostEndpointIp = ""
            boostEndpointMs = -1L
            egressDesc = ""
            egressColo = ""
            relayDesc = ""
            warpDesc = ""
            queryCount.set(0)
            queryFailCount.set(0)
            queryLatencyTotalMs.set(0)
            queryLatencySamples.set(0)
            transportWins.clear()
            rcodeCounts.clear()
            failOutcomes.clear()
            active = true
            logFile = runCatching { File(ctx.applicationContext.filesDir, FILE_NAME) }.getOrNull()
            logFile?.let { f ->
                runCatching { f.writeText("START $startedAtMs boost=$boostGame server=$label\n") }
            }
        }
    }

    fun stop() {
        synchronized(lock) {
            if (!active) return
            active = false
            endedAtMs = System.currentTimeMillis()
            logFile?.let { f -> runCatching { f.appendText("END $endedAtMs\n") } }
        }
    }

    fun recordProbe(ms: Long?) {
        if (!active) return
        val v = ms ?: -1L
        synchronized(lock) {
            probes.add(v)
            logFile?.let { f ->
                runCatching { f.appendText("P ${System.currentTimeMillis()} $v\n") }
            }
        }
    }

    fun recordQuery(ms: Long, ok: Boolean) {
        if (!active) return
        queryCount.incrementAndGet()
        queryLatencyTotalMs.addAndGet(ms)
        queryLatencySamples.incrementAndGet()
        if (!ok) queryFailCount.incrementAndGet()
    }

    /** v26: per-query transport detail forwarded from VpnState.record. */
    fun recordQueryDetail(transport: String, rcode: Int, detail: String, ok: Boolean, blocked: Boolean) {
        if (!active) return
        if (ok && !blocked && transport.isNotEmpty()) bump(transportWins, transport)
        if (rcode >= 0) bump(rcodeCounts, rcode)
        if (!ok && detail.isNotEmpty()) {
            for (token in detail.split(",")) {
                val t = token.trim()
                if (t.contains(':')) bump(failOutcomes, t)
            }
        }
    }

    private fun <K : Any> bump(map: java.util.concurrent.ConcurrentHashMap<K, AtomicLong>, key: K) {
        map.computeIfAbsent(key) { AtomicLong(0) }.incrementAndGet()
    }

    fun udpWins(): Long = transportWins["udp"]?.get() ?: 0L

    fun encryptedWins(): Long =
        (transportWins["doh"]?.get() ?: 0L) + (transportWins["dot"]?.get() ?: 0L)

    fun servfailAnswers(): Long =
        failOutcomes.entries.filter { it.key.endsWith("rcode=SERVFAIL") }.sumOf { it.value.get() }

    /** v26: compact transports summary for reports ("" when nothing recorded). */
    fun transportSummaryText(): String {
        if (transportWins.isEmpty() && failOutcomes.isEmpty()) return ""
        val sb = StringBuilder()
        if (transportWins.isNotEmpty()) {
            sb.append("answered via: ").append(
                transportWins.entries.sortedByDescending { it.value.get() }
                    .joinToString(" ") { "${it.key}=${it.value.get()}" }
            ).append("\n")
        }
        if (rcodeCounts.isNotEmpty()) {
            sb.append("response rcodes: ").append(
                rcodeCounts.entries.sortedBy { it.key }
                    .joinToString(" ") { "${it.key}=${it.value.get()}" }
            ).append("\n")
        }
        if (failOutcomes.isNotEmpty()) {
            sb.append("failure causes: ").append(
                failOutcomes.entries.sortedByDescending { it.value.get() }
                    .joinToString(" ") { "${it.key}=${it.value.get()}" }
            ).append("\n")
        }
        return sb.toString().trimEnd('\n')
    }

    fun recordBoostEndpoint(ip: String, ms: Long) {
        if (!active) return
        synchronized(lock) {
            boostEndpointIp = ip
            boostEndpointMs = ms
            logFile?.let { f ->
                runCatching { f.appendText("B ${System.currentTimeMillis()} $ip $ms\n") }
            }
        }
    }

    /** v15: egress exit point fetched once per session (see EgressInfo). */
    fun recordEgress(ip: String, loc: String, colo: String) {
        if (!active) return
        synchronized(lock) {
            egressDesc = listOf(ip, loc, colo).filter { it.isNotEmpty() }.joinToString(" ")
            egressColo = colo
            logFile?.let { f ->
                runCatching { f.appendText("E ${System.currentTimeMillis()} $ip $loc $colo\n") }
            }
        }
    }

    /** v17: latest relay health line (space-free, file-friendly). */
    fun recordRelay(desc: String) {
        if (!active) return
        synchronized(lock) {
            relayDesc = desc
            logFile?.let { f ->
                runCatching { f.appendText("R ${System.currentTimeMillis()} $desc\n") }
            }
        }
    }

    /** v18: latest WARP tunnel health line (space-free, file-friendly). */
    fun recordWarp(desc: String) {
        if (!active) return
        synchronized(lock) {
            warpDesc = desc
            logFile?.let { f ->
                runCatching { f.appendText("W ${System.currentTimeMillis()} $desc\n") }
            }
        }
    }

    fun hasData(): Boolean =
        synchronized(lock) { probes.isNotEmpty() } || queryCount.get() > 0

    fun hasSavedData(ctx: Context): Boolean = runCatching {
        val f = File(ctx.applicationContext.filesDir, FILE_NAME)
        f.exists() && f.length() > 0 && f.readLines().any { it.startsWith("P ") }
    }.getOrDefault(false)

    fun probeStats(): ProbeStats = synchronized(lock) { summarize(probes) }

    fun avgQueryMs(): Long {
        val n = queryLatencySamples.get()
        return if (n > 0) queryLatencyTotalMs.get() / n else -1L
    }

    /** Pure aggregation — unit-tested. Negative entries count as lost. */
    fun summarize(samples: List<Long>): ProbeStats {
        var lost = 0
        var sum = 0L
        var okCount = 0
        var min = Long.MAX_VALUE
        var max = 0L
        var jitterSum = 0.0
        var jitterN = 0
        var prevOk: Long? = null
        for (v in samples) {
            if (v < 0) {
                lost++
            } else {
                okCount++
                sum += v
                if (v < min) min = v
                if (v > max) max = v
                val p = prevOk
                if (p != null) {
                    jitterSum += kotlin.math.abs(v - p).toDouble()
                    jitterN++
                }
                prevOk = v
            }
        }
        return ProbeStats(
            count = samples.size,
            lost = lost,
            avgMs = if (okCount > 0) sum / okCount else -1L,
            minMs = if (okCount > 0) min else -1L,
            maxMs = if (okCount > 0) max else -1L,
            jitterMs = if (jitterN > 0) (jitterSum / jitterN).toLong() else 0L
        )
    }

    fun buildReport(ctx: Context): String {
        val samples: List<Long> = synchronized(lock) { probes.toList() }
        if (samples.isEmpty() && queryCount.get() == 0L) {
            val parsed = parseFile(ctx)
            return renderReport(
                startedAtMs = parsed.startMs,
                endedAtMs = parsed.endMs,
                serverLabel = parsed.server,
                boostGameId = parsed.boost,
                stats = parsed.stats,
                samples = parsed.samples,
                queryCount = 0,
                queryFail = 0,
                avgQueryMs = -1L,
                fromFile = true,
                boostEndpointIp = parsed.boostEndpointIp,
                boostEndpointMs = parsed.boostEndpointMs,
                egress = parsed.egress,
                egressColo = parsed.egressColo,
                relay = parsed.relay,
                warp = parsed.warp,
                diagEvents = DiagLog.tailText(40)
            )
        }
        return renderReport(
            startedAtMs = startedAtMs,
            endedAtMs = endedAtMs,
            serverLabel = serverLabel,
            boostGameId = boostGameId,
            stats = summarize(samples),
            samples = samples,
            queryCount = queryCount.get(),
            queryFail = queryFailCount.get(),
            avgQueryMs = avgQueryMs(),
            fromFile = false,
            boostEndpointIp = boostEndpointIp,
            boostEndpointMs = boostEndpointMs,
            egress = synchronized(lock) { egressDesc },
            egressColo = synchronized(lock) { egressColo },
            relay = synchronized(lock) { relayDesc },
            warp = synchronized(lock) { warpDesc },
            transportSummary = transportSummaryText(),
            diagEvents = DiagLog.tailText(40),
            udpWins = udpWins(),
            encryptedWins = encryptedWins(),
            servfailAnswers = servfailAnswers()
        )
    }

    private data class FileReport(
        val startMs: Long,
        val endMs: Long,
        val server: String,
        val boost: String,
        val boostEndpointIp: String,
        val boostEndpointMs: Long,
        val samples: List<Long>,
        val stats: ProbeStats,
        val egress: String = "",
        val egressColo: String = "",
        val relay: String = "",
        val warp: String = ""
    )

    private fun parseFile(ctx: Context): FileReport {
        var start = 0L
        var end = 0L
        var server = ""
        var boost = ""
        var boostEndpointIp = ""
        var boostEndpointMs = -1L
        var egress = ""
        var egressColo = ""
        var relay = ""
        var warp = ""
        val samples = ArrayList<Long>()
        runCatching {
            val f = File(ctx.applicationContext.filesDir, FILE_NAME)
            if (f.exists()) {
                for (line in f.readLines()) {
                    when {
                        line.startsWith("START ") -> {
                            val parts = line.split(" ")
                            start = parts.getOrNull(1)?.toLongOrNull() ?: 0L
                            server = if (line.contains("server=")) line.substringAfter("server=") else ""
                            boost = parts.firstOrNull { it.startsWith("boost=") }
                                ?.removePrefix("boost=") ?: ""
                        }
                        line.startsWith("END ") ->
                            end = line.split(" ").getOrNull(1)?.toLongOrNull() ?: 0L
                        line.startsWith("B ") -> {
                            val bp = line.split(" ")
                            boostEndpointIp = bp.getOrNull(2) ?: boostEndpointIp
                            boostEndpointMs = bp.getOrNull(3)?.toLongOrNull() ?: boostEndpointMs
                        }
                        line.startsWith("E ") -> {
                            val ep = line.split(" ")
                            val ip = ep.getOrNull(2) ?: ""
                            val loc = ep.getOrNull(3) ?: ""
                            val colo = ep.getOrNull(4) ?: ""
                            egress = listOf(ip, loc, colo).filter { it.isNotEmpty() }.joinToString(" ")
                            egressColo = colo
                        }
                        line.startsWith("R ") ->
                            relay = line.substringAfter(" ", "").substringAfter(" ").trim()
                        line.startsWith("W ") ->
                            warp = line.substringAfter(" ", "").substringAfter(" ").trim()
                        line.startsWith("P ") ->
                            line.split(" ").getOrNull(2)?.toLongOrNull()?.let { samples.add(it) }
                    }
                }
            }
        }
        return FileReport(
            start, end, server, boost, boostEndpointIp, boostEndpointMs,
            samples, summarize(samples), egress, egressColo, relay, warp
        )
    }

    fun renderReport(
        startedAtMs: Long,
        endedAtMs: Long,
        serverLabel: String,
        boostGameId: String,
        stats: ProbeStats,
        samples: List<Long>,
        queryCount: Long,
        queryFail: Long,
        avgQueryMs: Long,
        fromFile: Boolean,
        boostEndpointIp: String = "",
        boostEndpointMs: Long = -1L,
        egress: String = "",
        egressColo: String = "",
        relay: String = "",
        warp: String = "",
        transportSummary: String = "",
        diagEvents: String = "",
        udpWins: Long = -1,
        encryptedWins: Long = -1,
        servfailAnswers: Long = 0
    ): String {
        val fmt = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US)
        val sb = StringBuilder()
        sb.append("BrawlDNS lag report\n")
        sb.append("start: ")
            .append(if (startedAtMs > 0) fmt.format(Date(startedAtMs)) else "-")
            .append("\n")
        sb.append("end: ")
            .append(
                when {
                    endedAtMs > 0 -> fmt.format(Date(endedAtMs))
                    fromFile -> "unknown"
                    else -> "(still recording)"
                }
            )
            .append("\n")
        sb.append("server: ").append(serverLabel.ifEmpty { "-" }).append("\n")
        sb.append("boost game: ").append(boostGameId.ifEmpty { "-" }).append("\n")
        if (boostEndpointIp.isNotEmpty()) {
            sb.append("boost endpoint: ").append(boostEndpointIp)
            if (boostEndpointMs >= 0) sb.append(" (").append(boostEndpointMs).append("ms)")
            sb.append("\n")
        }
        sb.append("probe samples: ").append(stats.count)
            .append(" (lost ").append(stats.lost).append(")\n")
        if (stats.avgMs >= 0) {
            sb.append("probe RTT avg/min/max ms: ")
                .append(stats.avgMs).append(" / ").append(stats.minMs)
                .append(" / ").append(stats.maxMs).append("\n")
            sb.append("probe jitter avg ms: ").append(stats.jitterMs).append("\n")
        }
        sb.append("DNS queries: ").append(queryCount)
            .append(" (failed ").append(queryFail).append(")\n")
        if (avgQueryMs >= 0) {
            sb.append("DNS latency avg ms: ").append(avgQueryMs).append("\n")
        }
        if (egress.isNotEmpty()) {
            sb.append("egress (public exit): ").append(egress).append("\n")
        }
        if (relay.isNotEmpty()) {
            sb.append("relay: ").append(relay).append("\n")
        }
        if (warp.isNotEmpty()) {
            sb.append("warp tunnel: ").append(warp).append("\n")
        }
        if (transportSummary.isNotEmpty()) {
            sb.append("transports:\n").append(transportSummary).append("\n")
        }
        // v15 lag doctor verdict, computed from the same numbers above.
        val dx = LagDiagnosis.diagnose(
            stats, queryCount, queryFail, avgQueryMs,
            egressColo.ifEmpty { null },
            udpWins, encryptedWins, servfailAnswers
        )
        sb.append("diagnosis: ").append(dx.verdict.name)
            .append(" — ").append(dx.headline).append("\n")
        sb.append("advice: ").append(dx.advice).append("\n")
        if (fromFile) sb.append("source: saved session file (app was closed)\n")
        if (diagEvents.isNotEmpty()) {
            sb.append("diagnostic events:\n").append(diagEvents).append("\n")
        }
        val tail = if (samples.size > MAX_REPORT_SAMPLES) {
            samples.takeLast(MAX_REPORT_SAMPLES)
        } else {
            samples
        }
        sb.append("samples(ms, -1=lost): ")
        sb.append(tail.joinToString(","))
        sb.append("\n")
        return sb.toString()
    }
}
