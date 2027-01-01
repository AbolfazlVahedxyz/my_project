package com.brawldns.app

import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.atomic.AtomicLong

/**
 * In-memory runtime state shared by the VPN service, the UI and the QS tile
 * (Agent C3 - like Intra/Nebulo query logs and counters). Same process, so a
 * plain singleton is enough. Nothing here is persisted or uploaded.
 */
object VpnState {

    data class QueryLogEntry(
        val timeMs: Long,
        val domain: String,
        val qtype: Int,
        val serverLabel: String,
        val latencyMs: Long,
        val blocked: Boolean,
        val ok: Boolean,
        /** v26 diagnostics: winning transport kind (udp/tcp/doh/dot/cache/filter); "" = unknown. */
        val transport: String = "",
        /** v26 diagnostics: rcode of the winning answer (-1 = none/unknown). */
        val rcode: Int = -1,
        /** v26 diagnostics: failure breakdown "udp:timeout,doh:rcode=SERVFAIL,..." ("" on success). */
        val detail: String = ""
    )

    @Volatile
    var isRunning: Boolean = false
        private set

    @Volatile
    var startedAtMs: Long = 0L
        private set

    @Volatile
    var activeServerLabel: String = ""
        private set

    /** v11 watchdog: last upstream probe round-trip (ms), -1 = unknown/failed. */
    @Volatile
    var lastProbeMs: Long = -1L

    @Volatile
    var lastProbeOk: Boolean = false

    /** v15 egress (public exit) info from EgressInfo; "" = unknown. */
    @Volatile
    var egressIp: String = ""
        private set

    @Volatile
    var egressLoc: String = ""
        private set

    @Volatile
    var egressColo: String = ""
        private set

    fun setEgress(e: EgressInfo.Egress) {
        egressIp = e.ip
        egressLoc = e.loc
        egressColo = e.colo
    }

    /** v12 Game Boost: active boost session + best steered endpoint. */
    @Volatile
    var boostActive: Boolean = false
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

    private val boostRouteMs = ConcurrentHashMap<String, Long>()

    /** v16 RouteOptimizer snapshot for the Boost screen (rolling endpoint quality). */
    @Volatile
    var optBestIp: String = ""
        private set

    @Volatile
    var optBestMs: Long = -1L
        private set

    /** EWMA connect ms of the resolver's default endpoint (-1 = unknown). */
    @Volatile
    var optBaselineMs: Long = -1L
        private set

    @Volatile
    var optCandidates: Int = 0
        private set

    @Volatile
    var optUpdatedAtMs: Long = 0L
        private set

    fun recordOptimizer(bestIp: String, bestMs: Long, baselineMs: Long, candidates: Int) {
        optBestIp = bestIp
        optBestMs = bestMs
        optBaselineMs = baselineMs
        optCandidates = candidates
        optUpdatedAtMs = System.currentTimeMillis()
    }

    /** v17 relay status for the Boost screen: pingMs=-1 unknown, -2 unreachable. */
    @Volatile
    var relayHealthy: Boolean = false
        private set

    @Volatile
    var relayPingMs: Long = -1L
        private set

    /** app->relay RTT + relay->game connect ms; -1 = unknown. */
    @Volatile
    var relayPathMs: Long = -1L
        private set

    @Volatile
    var relayLabel: String = ""
        private set

    fun recordRelay(healthy: Boolean, pingMs: Long, pathMs: Long, label: String) {
        relayHealthy = healthy
        relayPingMs = pingMs
        relayPathMs = pathMs
        relayLabel = label
    }

    /** v18 built-in WARP tunnel status for the Boost screen. */
    @Volatile
    var warpMode: Boolean = false
        private set

    /** True while the last WireGuard handshake is fresh (healthy tunnel). */
    @Volatile
    var warpHealthy: Boolean = false
        private set

    /** Seconds since the latest handshake with the Cloudflare peer; -1 = none yet. */
    @Volatile
    var warpHandshakeAgeSec: Long = -1L
        private set

    @Volatile
    var warpRxBytes: Long = 0L
        private set

    @Volatile
    var warpTxBytes: Long = 0L
        private set

    @Volatile
    var warpEndpoint: String = ""
        private set

    /** Session wanted WARP but fell back to the direct path (still playing). */
    @Volatile
    var warpFallback: Boolean = false
        private set

    /** v23: last start-failure reason shown on the home screen status line. */
    @Volatile
    var lastError: String = ""
        private set

    fun setLastError(msg: String) {
        lastError = msg
    }

    /** v24: a start was requested but onStarted/onStopped has not fired yet. */
    @Volatile
    var starting: Boolean = false
        private set

    fun setStarting(v: Boolean) {
        starting = v
    }

    fun onWarpSession(serverLabel: String, boost: Boolean, boostGame: String, endpoint: String) {
        onStarted(serverLabel, boost, boostGame)
        warpMode = true
        warpEndpoint = endpoint
        warpHealthy = true
        warpHandshakeAgeSec = 0L
    }

    fun recordWarp(
        healthy: Boolean,
        handshakeAgeSec: Long,
        rxBytes: Long,
        txBytes: Long,
        endpoint: String = warpEndpoint,
        fallback: Boolean = false
    ) {
        warpHealthy = healthy
        warpHandshakeAgeSec = handshakeAgeSec
        warpRxBytes = rxBytes
        warpTxBytes = txBytes
        if (endpoint.isNotEmpty()) warpEndpoint = endpoint
        warpFallback = fallback
    }

    fun recordBoostEndpoint(host: String, ip: String, connectMs: Long) {
        boostEndpointIp = ip
        boostEndpointMs = connectMs
        boostRouteMs[host] = connectMs
    }

    fun boostRouteStats(): Map<String, Long> = HashMap(boostRouteMs)

    val queryCount = AtomicLong(0)
    val blockedCount = AtomicLong(0)

    private const val MAX_LOG = 120
    private val logLock = Object()
    private val entries = ArrayDeque<QueryLogEntry>()

    fun onStarted(serverLabel: String, boost: Boolean = false, boostGame: String = "") {
        isRunning = true
        startedAtMs = System.currentTimeMillis()
        lastError = ""
        starting = false
        activeServerLabel = serverLabel
        lastProbeMs = -1L
        lastProbeOk = false
        queryCount.set(0)
        blockedCount.set(0)
        boostActive = boost
        boostGameId = boostGame
        boostEndpointIp = ""
        boostEndpointMs = -1L
        boostRouteMs.clear()
        egressIp = ""
        egressLoc = ""
        egressColo = ""
        optBestIp = ""
        optBestMs = -1L
        optBaselineMs = -1L
        optCandidates = 0
        optUpdatedAtMs = 0L
        relayHealthy = false
        relayPingMs = -1L
        relayPathMs = -1L
        relayLabel = ""
        warpMode = false
        warpHealthy = false
        warpHandshakeAgeSec = -1L
        warpRxBytes = 0L
        warpTxBytes = 0L
        warpEndpoint = ""
        warpFallback = false
    }

    fun onStopped() {
        isRunning = false
        activeServerLabel = ""
        boostActive = false
        boostGameId = ""
        boostEndpointIp = ""
        boostEndpointMs = -1L
        warpMode = false
        warpHealthy = false
        warpHandshakeAgeSec = -1L
        warpFallback = false
        starting = false
        lastError = ""
    }

    fun uptimeMs(): Long =
        if (isRunning && startedAtMs > 0) System.currentTimeMillis() - startedAtMs else 0L

    fun record(entry: QueryLogEntry) {
        // v14: forward every real DNS query to the lag recorder (no-op when
        // no lag session is active).
        LagSession.recordQuery(entry.latencyMs, entry.ok)
        // v26: forward transport/rcod/failure detail for the session counters.
        LagSession.recordQueryDetail(entry.transport, entry.rcode, entry.detail, entry.ok, entry.blocked)
        queryCount.incrementAndGet()
        if (entry.blocked) blockedCount.incrementAndGet()
        synchronized(logLock) {
            entries.addLast(entry)
            while (entries.size > MAX_LOG) entries.removeFirst()
        }
    }

    /** Newest first. */
    fun snapshot(): List<QueryLogEntry> = synchronized(logLock) {
        entries.toList().reversed()
    }

    fun clearLog() = synchronized(logLock) { entries.clear() }

    fun qtypeName(qtype: Int): String = when (qtype) {
        DnsPacket.TYPE_A -> "A"
        DnsPacket.TYPE_AAAA -> "AAAA"
        5 -> "CNAME"
        15 -> "MX"
        16 -> "TXT"
        33 -> "SRV"
        65 -> "HTTPS"
        else -> "TYPE$qtype"
    }
}
