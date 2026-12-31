package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class LagSessionTest {

    @Test
    fun summarize_empty() {
        val s = LagSession.summarize(emptyList())
        assertEquals(0, s.count)
        assertEquals(0, s.lost)
        assertEquals(-1L, s.avgMs)
    }

    @Test
    fun summarize_basic() {
        val s = LagSession.summarize(listOf(10L, 20L, 30L))
        assertEquals(3, s.count)
        assertEquals(0, s.lost)
        assertEquals(20L, s.avgMs)
        assertEquals(10L, s.minMs)
        assertEquals(30L, s.maxMs)
        assertEquals(10L, s.jitterMs)
    }

    @Test
    fun summarize_lossAndJitter() {
        val s = LagSession.summarize(listOf(10L, -1L, 30L, -1L))
        assertEquals(4, s.count)
        assertEquals(2, s.lost)
        assertEquals(20L, s.avgMs)
        assertEquals(20L, s.jitterMs) // |30-10| across the lost gap
    }

    @Test
    fun summarize_allLost() {
        val s = LagSession.summarize(listOf(-1L, -1L))
        assertEquals(2, s.count)
        assertEquals(2, s.lost)
        assertEquals(-1L, s.avgMs)
        assertEquals(0L, s.jitterMs)
    }

    @Test
    fun renderReport_containsStats() {
        val stats = LagSession.summarize(listOf(12L, 18L))
        val text = LagSession.renderReport(
            startedAtMs = 1700000000000L,
            endedAtMs = 1700000060000L,
            serverLabel = "Shecan",
            boostGameId = "brawlstars",
            stats = stats,
            samples = listOf(12L, 18L),
            queryCount = 42,
            queryFail = 1,
            avgQueryMs = 15L,
            fromFile = false,
            boostEndpointIp = "203.0.113.7",
            boostEndpointMs = 42L
        )
        assertTrue(text.contains("Shecan"))
        assertTrue(text.contains("boost endpoint: 203.0.113.7 (42ms)"))
        assertTrue(text.contains("probe RTT avg/min/max ms: 15 / 12 / 18"))
        assertTrue(text.contains("DNS queries: 42 (failed 1)"))
        assertTrue(text.contains("DNS latency avg ms: 15"))
        assertTrue(text.contains("12,18"))
    }
}
