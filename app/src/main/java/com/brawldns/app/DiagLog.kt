package com.brawldns.app

import android.util.Log
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * v26 in-memory diagnostic event log: the lifecycle moments that explain
 * WHERE a problem is — VPN establish result, WARP register/handshake/
 * traffic-probe outcome, watchdog probe failures + auto-failover, and
 * benchmark choices. The per-query outcomes live in VpnState's query log;
 * this ring buffer holds the session story around them. Rendered at the
 * tail of shared reports so a pasted report alone localizes the fault.
 * Newest lines last; capped so memory stays bounded.
 */
object DiagLog {

    private const val TAG = "BrawlDiag"
    private const val MAX_LINES = 400

    private val lock = Object()
    private val lines = ArrayDeque<String>()
    private val fmt = SimpleDateFormat("HH:mm:ss", Locale.US)

    fun e(category: String, message: String) {
        val line = synchronized(lock) {
            val s = "${fmt.format(Date())} [$category] $message"
            lines.addLast(s)
            while (lines.size > MAX_LINES) lines.removeFirst()
            s
        }
        Log.d(TAG, line)
    }

    /** Chronological (oldest first). */
    fun snapshot(): List<String> = synchronized(lock) { lines.toList() }

    fun tailText(n: Int): String = snapshot().takeLast(n).joinToString("\n")

    fun clear() {
        synchronized(lock) { lines.clear() }
    }
}
