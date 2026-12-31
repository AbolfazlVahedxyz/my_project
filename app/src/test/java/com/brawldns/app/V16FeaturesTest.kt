package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class V16FeaturesTest {

    // ------------------------------------------------------------ EWMA + score

    @Test
    fun endpoint_ewma() {
        val ep = RouteOptimizer.Endpoint("1.2.3.4")
        ep.record(100, 0)
        assertEquals(100.0, ep.ewmaMs, 0.001)
        ep.record(200, 1)
        assertEquals(140.0, ep.ewmaMs, 0.001) // 100*0.6 + 200*0.4
        assertEquals(2, ep.probes)
        assertEquals(2, ep.successes)
        assertEquals(1.0, ep.successRate, 0.001)
    }

    @Test
    fun endpoint_failedProbesDoNotMoveEwma() {
        val ep = RouteOptimizer.Endpoint("1.2.3.4")
        ep.record(100, 0)
        ep.record(null, 1)
        assertEquals(100.0, ep.ewmaMs, 0.001)
        assertEquals(2, ep.probes)
        assertEquals(1, ep.successes)
        assertEquals(0.5, ep.successRate, 0.001)
    }

    @Test
    fun endpoint_scorePenalizesFailures() {
        val solid = RouteOptimizer.Endpoint("1.1.1.1").apply { record(50, 0) }
        val flaky = RouteOptimizer.Endpoint("2.2.2.2")
        repeat(5) { flaky.record(40, it.toLong()) }
        repeat(5) { flaky.record(null, (10 + it).toLong()) }
        // flaky is faster when it works (40 < 50) but fails half the time:
        // expected cost incl. retries = 40 * 10/5 = 80 > solid's 50.
        assertEquals(50.0, solid.score, 0.001)
        assertEquals(80.0, flaky.score, 0.001)
    }

    @Test
    fun endpoint_scoreInfiniteUntilFirstSuccess() {
        val ep = RouteOptimizer.Endpoint("1.2.3.4")
        ep.record(null, 0)
        assertEquals(Double.POSITIVE_INFINITY, ep.score, 0.0)
    }

    // ------------------------------------------------------------ picking

    @Test
    fun pickBest_prefersLowestScore() {
        val st = RouteOptimizer.HostState("game.example.com")
        st.endpoint("10.0.0.1").record(120, 0)
        st.endpoint("10.0.0.2").record(60, 0)
        assertEquals("10.0.0.2", st.pickBest())
    }

    @Test
    fun pickBest_hysteresis() {
        val st = RouteOptimizer.HostState("game.example.com")
        st.endpoint("10.0.0.2").record(100, 0)
        assertEquals("10.0.0.2", st.pickBest()) // incumbent
        st.endpoint("10.0.0.1").record(90, 0) // only 10% better: within margin
        assertEquals("10.0.0.2", st.pickBest())
        st.endpoint("10.0.0.1").record(70, 0) // ewma 82: now >15% better
        assertEquals("10.0.0.1", st.pickBest())
    }

    @Test
    fun pickBest_nullWhenNothingAnswers() {
        val st = RouteOptimizer.HostState("game.example.com")
        st.endpoint("10.0.0.1").record(null, 0)
        st.endpoint("10.0.0.2").record(null, 0)
        assertNull(st.pickBest())
    }

    @Test
    fun baseline_rememberedOnce() {
        val st = RouteOptimizer.HostState("game.example.com")
        st.noteBaseline(null)
        st.noteBaseline("9.9.9.9")
        st.noteBaseline("8.8.8.8")
        assertEquals("9.9.9.9", st.baselineIp)
    }

    // ------------------------------------------------------------ optimizer

    @Test
    fun optimizer_bestForIsHostCaseInsensitive() {
        val opt = RouteOptimizer()
        opt.record("Game.Example.COM", "1.2.3.4", 50, 1000)
        repeat(3) { opt.record("game.example.com", "5.6.7.8", 200, 1000L + it) }
        assertEquals("1.2.3.4", opt.bestFor("game.example.com"))
        assertNull(opt.bestFor("unknown.example.com"))
    }

    @Test
    fun unionCandidates_dedupOrderCap() {
        val answers = listOf(
            listOf("a", "b"),
            listOf("b", "c"),
            emptyList(),
            listOf("d", " a ")
        )
        assertEquals(listOf("a", "b", "c", "d"), RouteOptimizer.unionCandidates(answers))
        assertEquals(listOf("a", "b", "c"), RouteOptimizer.unionCandidates(answers, cap = 3))
        assertEquals(emptyList<String>(), RouteOptimizer.unionCandidates(listOf(listOf("", "  "))))
    }

    @Test
    fun failureBurstInflatesScoreUntilChallengerWins() {
        val st = RouteOptimizer.HostState("game.example.com")
        val cur = st.endpoint("10.0.0.1")
        cur.record(100, 0)
        assertEquals("10.0.0.1", st.pickBest())
        // incumbent starts failing: score 100 * probes/1 grows past challenger
        st.endpoint("10.0.0.2").record(160, 0)
        repeat(9) { cur.record(null, (it + 1).toLong()) }
        assertEquals(1000.0, cur.score, 0.001)
        assertEquals("10.0.0.2", st.pickBest())
    }
}
