package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class V15FeaturesTest {

    private fun statsOf(samples: List<Long>) = LagSession.summarize(samples)
    private fun steady(ms: Long, n: Int = 10) = statsOf(List(n) { ms })

    // ------------------------------------------------------------ verdicts

    @Test
    fun diagnose_insufficient() {
        val d = LagDiagnosis.diagnose(statsOf(listOf(20L, 22L)), 3, 0, 20, "FRA")
        assertEquals(LagDiagnosis.Verdict.INSUFFICIENT_DATA, d.verdict)
    }

    @Test
    fun diagnose_dnsFailing() {
        val d = LagDiagnosis.diagnose(steady(30), 100, 30, 40, "FRA")
        assertEquals(LagDiagnosis.Verdict.DNS_FAILING, d.verdict)
    }

    @Test
    fun diagnose_dnsSlow() {
        val d = LagDiagnosis.diagnose(steady(30), 50, 0, 400, "FRA")
        assertEquals(LagDiagnosis.Verdict.DNS_SLOW, d.verdict)
    }

    @Test
    fun diagnose_routeFar() {
        val d = LagDiagnosis.diagnose(steady(40), 50, 0, 30, "IAD")
        assertEquals(LagDiagnosis.Verdict.ROUTE_FAR, d.verdict)
    }

    @Test
    fun diagnose_unstableByLoss() {
        val samples = MutableList(8) { 30L } + listOf(-1L, -1L) // 20% loss, no jitter
        val d = LagDiagnosis.diagnose(statsOf(samples), 50, 0, 30, "FRA")
        assertEquals(LagDiagnosis.Verdict.LINK_UNSTABLE, d.verdict)
    }

    @Test
    fun diagnose_unstableByJitter() {
        val samples = List(10) { if (it % 2 == 0) 10L else 90L } // jitter 80ms, avg 50ms
        val d = LagDiagnosis.diagnose(statsOf(samples), 50, 0, 30, "FRA")
        assertEquals(LagDiagnosis.Verdict.LINK_UNSTABLE, d.verdict)
    }

    @Test
    fun diagnose_congested() {
        val d = LagDiagnosis.diagnose(steady(150), 50, 0, 30, "FRA")
        assertEquals(LagDiagnosis.Verdict.ROUTE_CONGESTED, d.verdict)
    }

    @Test
    fun diagnose_healthy() {
        val d = LagDiagnosis.diagnose(steady(40), 50, 0, 25, null)
        assertEquals(LagDiagnosis.Verdict.HEALTHY, d.verdict)
    }

    @Test
    fun diagnose_priorityDnsFailingOverRouteFar() {
        val d = LagDiagnosis.diagnose(steady(150), 100, 40, 30, "IAD")
        assertEquals(LagDiagnosis.Verdict.DNS_FAILING, d.verdict)
    }

    @Test
    fun diagnose_priorityRouteFarOverCongested() {
        val d = LagDiagnosis.diagnose(steady(150), 50, 0, 30, "SIN")
        assertEquals(LagDiagnosis.Verdict.ROUTE_FAR, d.verdict)
    }

    // ------------------------------------------------------------ egress

    @Test
    fun colo_nearFarUnknown() {
        assertEquals(true, EgressInfo.isNearColo("FRA"))
        assertEquals(true, EgressInfo.isNearColo("dxb"))
        assertEquals(false, EgressInfo.isNearColo("IAD"))
        assertEquals(false, EgressInfo.isNearColo("SIN"))
        assertNull(EgressInfo.isNearColo(""))
        assertNull(EgressInfo.isNearColo(null))
        assertNull(EgressInfo.isNearColo("XX"))
    }

    @Test
    fun parseTrace_ok() {
        val body = "fl=123\nip=203.0.113.9\nloc=IR\ncolo=fra\nhttp=http/2\n"
        val e = EgressInfo.parseTrace(body)
        assertEquals("203.0.113.9", e?.ip)
        assertEquals("IR", e?.loc)
        assertEquals("FRA", e?.colo)
    }

    @Test
    fun parseTrace_noIp() {
        assertNull(EgressInfo.parseTrace("loc=IR\ncolo=FRA\n"))
    }

    // ------------------------------------------------------------ report

    @Test
    fun report_includesEgressAndDiagnosis() {
        val text = LagSession.renderReport(
            startedAtMs = 1700000000000L,
            endedAtMs = 1700000060000L,
            serverLabel = "Shecan",
            boostGameId = "brawlstars",
            stats = steady(150),
            samples = List(10) { 150L },
            queryCount = 50,
            queryFail = 0,
            avgQueryMs = 30L,
            fromFile = false,
            egress = "203.0.113.9 IR FRA",
            egressColo = "FRA"
        )
        assertTrue(text.contains("egress (public exit): 203.0.113.9 IR FRA"))
        assertTrue(text.contains("diagnosis: ROUTE_CONGESTED"))
        assertTrue(text.contains("advice:"))
    }
}
