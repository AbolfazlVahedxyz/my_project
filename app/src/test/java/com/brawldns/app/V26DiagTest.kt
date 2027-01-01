package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Test

/** v26 diagnostics: DiagAnalyzer verdicts + transport-aware lag diagnosis. */
class V26DiagTest {

    private fun entry(
        ok: Boolean,
        transport: String = "",
        rcode: Int = -1,
        detail: String = "",
        latency: Long = 50
    ) = VpnState.QueryLogEntry(
        timeMs = 0L, domain = "game.brawlstarsgame.com", qtype = 1,
        serverLabel = "Shecan", latencyMs = latency, blocked = false, ok = ok,
        transport = transport, rcode = rcode, detail = detail
    )

    @Test
    fun port53BlockedWhenOnlyEncryptedAnswers() {
        val entries = mutableListOf<VpnState.QueryLogEntry>()
        repeat(4) { entries.add(entry(true, transport = "doh", rcode = 0, latency = 80)) }
        repeat(6) { entries.add(entry(false, detail = "udp:timeout,doh:timeout,dot:conn-fail")) }
        val s = DiagAnalyzer.analyze(entries)
        assertEquals(DiagAnalyzer.Headline.PORT53_BLOCKED, s.headline)
        assertEquals(4, s.wins["doh"])
        assertEquals(80L, s.okAvgMs)
    }

    @Test
    fun hijackServfailOutranksPort53() {
        val entries = mutableListOf<VpnState.QueryLogEntry>()
        repeat(3) { entries.add(entry(true, transport = "doh", rcode = 0)) }
        repeat(5) { entries.add(entry(false, detail = "udp:rcode=SERVFAIL,doh:timeout")) }
        val s = DiagAnalyzer.analyze(entries)
        assertEquals(DiagAnalyzer.Headline.HIJACK_SERVFAIL, s.headline)
        assertEquals(5, s.servfailLegs)
    }

    @Test
    fun healthyWhenUdpAnswers() {
        val entries = List(10) { entry(true, transport = "udp", rcode = 0, latency = 30) }
        val s = DiagAnalyzer.analyze(entries)
        assertEquals(DiagAnalyzer.Headline.HEALTHY, s.headline)
        assertEquals(10, s.wins["udp"])
    }

    @Test
    fun allDeadWhenNothingAnswers() {
        val entries = List(6) { entry(false, detail = "udp:timeout,doh:timeout") }
        val s = DiagAnalyzer.analyze(entries)
        assertEquals(DiagAnalyzer.Headline.ALL_TRANSPORTS_DEAD, s.headline)
        assertEquals(0, s.okCount)
    }

    @Test
    fun notEnoughDataBelowThreshold() {
        val entries = List(3) { entry(true, transport = "doh", rcode = 0) }
        val s = DiagAnalyzer.analyze(entries)
        assertEquals(DiagAnalyzer.Headline.NOT_ENOUGH_DATA, s.headline)
    }

    @Test
    fun lagDiagnosisPort53Verdict() {
        val stats = LagSession.summarize(listOf(20L, 22L, 24L, 21L, 23L))
        val d = LagDiagnosis.diagnose(
            stats, 20, 15, 3000, "FRA",
            udpWins = 0, encryptedWins = 5, servfailAnswers = 0
        )
        assertEquals(LagDiagnosis.Verdict.PORT53_BLOCKED, d.verdict)
    }

    @Test
    fun lagDiagnosisNoDnsPathVerdict() {
        val stats = LagSession.summarize(listOf(20L, 22L, 24L, 21L, 23L))
        val d = LagDiagnosis.diagnose(
            stats, 20, 20, 3700, "FRA",
            udpWins = 0, encryptedWins = 0, servfailAnswers = 0
        )
        assertEquals(LagDiagnosis.Verdict.NO_DNS_PATH, d.verdict)
    }
}
