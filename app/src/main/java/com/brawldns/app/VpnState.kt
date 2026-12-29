package com.brawldns.app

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
        val ok: Boolean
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

    val queryCount = AtomicLong(0)
    val blockedCount = AtomicLong(0)

    private const val MAX_LOG = 120
    private val logLock = Object()
    private val entries = ArrayDeque<QueryLogEntry>()

    fun onStarted(serverLabel: String) {
        isRunning = true
        startedAtMs = System.currentTimeMillis()
        activeServerLabel = serverLabel
        lastProbeMs = -1L
        lastProbeOk = false
        queryCount.set(0)
        blockedCount.set(0)
    }

    fun onStopped() {
        isRunning = false
        activeServerLabel = ""
    }

    fun uptimeMs(): Long =
        if (isRunning && startedAtMs > 0) System.currentTimeMillis() - startedAtMs else 0L

    fun record(entry: QueryLogEntry) {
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
