package com.brawldns.app

import android.content.Context
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * v26: builds the full plain-text diagnostics report shared in one tap from
 * the Logs screen (paste into chat / e-mail — far more readable than a
 * screenshot): lag-session numbers + transport verdict + every recent
 * query with its winning transport / failure causes + lifecycle events.
 * Also formats single query-log lines for the on-screen log view.
 *
 * [fmt] is only touched from UI-thread callers (LogsActivity refresh/share).
 */
object DiagReport {

    private val fmt = SimpleDateFormat("HH:mm:ss", Locale.US)

    fun formatEntry(e: VpnState.QueryLogEntry): String {
        val time = fmt.format(Date(e.timeMs))
        val type = VpnState.qtypeName(e.qtype)
        val domain = e.domain.ifEmpty { "(unknown)" }
        val bracket = when {
            e.blocked -> "BLOCKED ${e.latencyMs}ms"
            e.ok -> {
                val via = if (e.transport.isNotEmpty()) "via=${e.transport} " else ""
                val rc = if (e.rcode >= 0) " r=${e.rcode}" else ""
                "OK ${via}${e.latencyMs}ms$rc"
            }
            e.detail.isNotEmpty() -> "FAIL ${e.latencyMs}ms ${e.detail}"
            else -> "FAIL ${e.latencyMs}ms"
        }
        return "$time  $type  $domain  [$bracket]"
    }

    fun buildFull(ctx: Context): String {
        val entries = VpnState.snapshot()
        val s = DiagAnalyzer.analyze(entries)
        val sb = StringBuilder()
        sb.append(LagSession.buildReport(ctx))
        sb.append("\n--- DNS log summary (last ").append(entries.size).append(" queries) ---\n")
        sb.append("verdict: ").append(s.headline.name).append("\n")
        sb.append("queries: ").append(s.total)
            .append(" ok=").append(s.okCount)
            .append(" fail=").append(s.total - s.okCount)
            .append(" blocked=").append(s.blockedCount).append("\n")
        if (s.wins.isNotEmpty()) {
            sb.append("answered via: ").append(
                s.wins.entries.sortedByDescending { it.value }
                    .joinToString(" ") { "${it.key}=${it.value}" }
            ).append("\n")
        }
        if (s.okAvgMs >= 0) sb.append("ok latency avg ms: ").append(s.okAvgMs).append("\n")
        if (s.servfailLegs > 0) sb.append("SERVFAIL leg answers: ").append(s.servfailLegs).append("\n")
        if (s.failOutcomes.isNotEmpty()) {
            sb.append("failure causes: ").append(
                s.failOutcomes.entries.sortedByDescending { it.value }
                    .joinToString(" ") { "${it.key}=${it.value}" }
            ).append("\n")
        }
        sb.append("\n--- recent DNS queries (newest first) ---\n")
        for (e in entries) sb.append(formatEntry(e)).append("\n")
        val events = DiagLog.tailText(80)
        if (events.isNotEmpty()) {
            sb.append("\n--- diagnostic events ---\n").append(events).append("\n")
        }
        return sb.toString()
    }
}
