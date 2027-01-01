package com.brawldns.app

/**
 * v15 lag doctor: turns the recorded session numbers (LagSession probes +
 * real DNS query outcomes + the egress colo from EgressInfo) into ONE
 * verdict with an actionable advice. Pure logic — unit-tested on the JVM.
 *
 * The verdicts mirror the field findings for ME gaming lag:
 *  - DNS path broken/slow      -> fixable here (change resolver / DoH)
 *  - traffic exits far away    -> routing problem, DNS cannot fix it
 *  - jitter/loss               -> local link (Wi-Fi/mobile signal)
 *  - high RTT, clean link      -> ISP route congestion to the game server
 *  - everything healthy        -> in-game/server side, retest elsewhere
 *
 * Thresholds are deliberately conservative: a verdict only fires on
 * evidence from the current session.
 */
object LagDiagnosis {

    enum class Verdict {
        INSUFFICIENT_DATA,
        DNS_FAILING,
        DNS_SLOW,
        PORT53_BLOCKED,
        NO_DNS_PATH,
        ROUTE_FAR,
        LINK_UNSTABLE,
        ROUTE_CONGESTED,
        HEALTHY
    }

    data class Diagnosis(
        val verdict: Verdict,
        /** Short English headline for the shareable report (UI uses string resources). */
        val headline: String,
        /** One actionable sentence for the shareable report. */
        val advice: String
    )

    private const val MIN_PROBES = 5
    private const val MIN_QUERIES = 10
    private const val DNS_FAIL_MIN = 3
    private const val DNS_FAIL_RATE = 0.20
    private const val DNS_SLOW_MS = 250L
    private const val UNSTABLE_LOSS_MIN = 2
    private const val UNSTABLE_LOSS_RATE = 0.10
    private const val UNSTABLE_JITTER_MS = 50L
    private const val CONGESTED_AVG_MS = 120L

    fun diagnose(
        stats: LagSession.ProbeStats,
        queryCount: Long,
        queryFail: Long,
        avgQueryMs: Long,
        egressColo: String?,
        // v26 transport counters (-1 = unknown, keeps old callers/tests valid).
        udpWins: Long = -1,
        encryptedWins: Long = -1,
        servfailAnswers: Long = 0
    ): Diagnosis {
        val enoughProbes = stats.count >= MIN_PROBES
        val enoughQueries = queryCount >= MIN_QUERIES
        if (!enoughProbes && !enoughQueries) {
            return Diagnosis(
                Verdict.INSUFFICIENT_DATA,
                "not enough samples yet",
                "Keep DNS/boost on and play for a few seconds, then read the verdict."
            )
        }

        // v26: name the exact transport problem before the generic verdicts.
        if (queryCount >= MIN_QUERIES && udpWins == 0L && encryptedWins == 0L &&
            queryFail >= MIN_QUERIES
        ) {
            return Diagnosis(
                Verdict.NO_DNS_PATH,
                "no DNS transport answers on this network (plain and encrypted DNS both failing)",
                "BrawlDNS cannot resolve anything here: test the internet WITHOUT the app; if the browser also fails, the network/ISP is down for DNS — try mobile data or another network."
            )
        }
        if (queryCount >= MIN_QUERIES && udpWins == 0L && encryptedWins > 0) {
            val hijacked = servfailAnswers >= 3
            return Diagnosis(
                Verdict.PORT53_BLOCKED,
                if (hijacked) {
                    "plain DNS (port 53) is hijacked on this network ($servfailAnswers SERVFAIL answers) but encrypted DNS works"
                } else {
                    "plain DNS (port 53) is blocked on this network but encrypted DNS (DoH/DoT) works"
                },
                "Keep BrawlDNS ON: resolution uses encrypted DoH/DoT which bypasses the port-53 block. If the game still will not open, the block is deeper than DNS — try WARP/boost or another network."
            )
        }

        if (queryCount > 0 && queryFail >= DNS_FAIL_MIN &&
            queryFail.toDouble() / queryCount.toDouble() >= DNS_FAIL_RATE
        ) {
            return Diagnosis(
                Verdict.DNS_FAILING,
                "the DNS upstream is failing often",
                "Switch the DNS server or enable encrypted DoH mode; the ISP may be interfering with plain DNS."
            )
        }

        if (avgQueryMs >= DNS_SLOW_MS) {
            return Diagnosis(
                Verdict.DNS_SLOW,
                "DNS answers are very slow (avg ${avgQueryMs}ms)",
                "Try another resolver (Cloudflare/Google) or DoH mode; slow DNS delays every connection."
            )
        }

        if (EgressInfo.isNearColo(egressColo) == false) {
            return Diagnosis(
                Verdict.ROUTE_FAR,
                "traffic exits far away (colo $egressColo), far from EU/ME game servers",
                "DNS cannot fix routing: use a VPN with a nearby exit, or test with mobile data / another ISP."
            )
        }

        val lossRate = if (stats.count > 0) stats.lost.toDouble() / stats.count.toDouble() else 0.0
        if ((stats.lost >= UNSTABLE_LOSS_MIN && lossRate >= UNSTABLE_LOSS_RATE) ||
            stats.jitterMs >= UNSTABLE_JITTER_MS
        ) {
            return Diagnosis(
                Verdict.LINK_UNSTABLE,
                "high jitter/packet loss on your link (jitter ${stats.jitterMs}ms, lost ${stats.lost}/${stats.count})",
                "Likely Wi-Fi or mobile signal: use 5GHz Wi-Fi near the router, stop background downloads, or test on mobile data."
            )
        }

        if (stats.avgMs >= CONGESTED_AVG_MS) {
            return Diagnosis(
                Verdict.ROUTE_CONGESTED,
                "ISP route to the game server is slow (probe RTT avg ${stats.avgMs}ms)",
                "This is not a DNS problem: play off-peak or try a VPN with a better route; share this report with your ISP."
            )
        }

        return Diagnosis(
            Verdict.HEALTHY,
            "DNS and route look healthy (probe avg ${stats.avgMs}ms, jitter ${stats.jitterMs}ms)",
            "If in-game lag persists it is likely game-server side or momentary: retest at another time or on mobile data to isolate Wi-Fi vs ISP."
        )
    }
}
