package com.brawldns.app

/**
 * v26: pure analysis of the in-memory DNS query log -> a one-glance verdict
 * that names WHERE the problem is. Motivation: a field screenshot showed
 * only "[FAIL 3700ms]" lines with no cause; now every entry knows which
 * transport answered and how each leg failed, so the pattern is obvious:
 * UDP legs all timing out while DoH answers = port 53 blocked by the ISP;
 * instant SERVFAIL legs with zero UDP wins = hijacked resolver answers;
 * nothing answering at all = the network itself is down for DNS.
 * JVM-testable: no Android dependencies.
 */
object DiagAnalyzer {

    enum class Headline {
        NOT_ENOUGH_DATA,
        HEALTHY,
        HIJACK_SERVFAIL,
        PORT53_BLOCKED,
        ALL_TRANSPORTS_DEAD,
        PARTIAL_FAILURES
    }

    data class Summary(
        val headline: Headline,
        val total: Int,
        val okCount: Int,
        val blockedCount: Int,
        val wins: Map<String, Int>,
        val failOutcomes: Map<String, Int>,
        val servfailLegs: Int,
        val okAvgMs: Long
    )

    private const val MIN_ENTRIES = 5
    private const val SERVFAIL_HIJACK_MIN = 3

    fun analyze(entries: List<VpnState.QueryLogEntry>): Summary {
        val real = entries.filter { !it.blocked }
        val blockedCount = entries.size - real.size
        val okEntries = real.filter { it.ok }
        val wins = okEntries.groupingBy { it.transport.ifEmpty { "unknown" } }.eachCount()
        val failOutcomes = HashMap<String, Int>()
        var servfailLegs = 0
        for (e in real) {
            if (e.ok || e.detail.isEmpty()) continue
            for (token in e.detail.split(",")) {
                val t = token.trim()
                if (t.isEmpty()) continue
                failOutcomes[t] = (failOutcomes[t] ?: 0) + 1
                if (t.endsWith("rcode=SERVFAIL")) servfailLegs++
            }
        }
        val udpWins = wins["udp"] ?: 0
        val tcpWins = wins["tcp"] ?: 0
        val encWins = (wins["doh"] ?: 0) + (wins["dot"] ?: 0)
        val headline = when {
            real.size < MIN_ENTRIES -> Headline.NOT_ENOUGH_DATA
            okEntries.isEmpty() -> Headline.ALL_TRANSPORTS_DEAD
            servfailLegs >= SERVFAIL_HIJACK_MIN && udpWins == 0 -> Headline.HIJACK_SERVFAIL
            udpWins == 0 && tcpWins == 0 && encWins > 0 -> Headline.PORT53_BLOCKED
            okEntries.size.toDouble() / real.size >= 0.9 -> Headline.HEALTHY
            else -> Headline.PARTIAL_FAILURES
        }
        return Summary(
            headline = headline,
            total = real.size,
            okCount = okEntries.size,
            blockedCount = blockedCount,
            wins = wins,
            failOutcomes = failOutcomes,
            servfailLegs = servfailLegs,
            okAvgMs = if (okEntries.isEmpty()) -1L
            else okEntries.sumOf { it.latencyMs } / okEntries.size
        )
    }
}
