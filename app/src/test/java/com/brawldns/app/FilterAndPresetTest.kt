package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Agent B4/D1: on-device filter rules. */
class FilterEngineTest {

    @Test
    fun blocksKnownAdDomainsAndSubdomains() {
        assertTrue(FilterEngine.isBlocked("googleads.g.doubleclick.net"))
        assertTrue(FilterEngine.isBlocked("pagead2.googlesyndication.com"))
        assertTrue(FilterEngine.isBlocked("stats.google-analytics.com"))
        assertTrue(FilterEngine.isBlocked("WWW.GOOGLEADS.G.DOUBLECLICK.NET."))
    }

    @Test
    fun doesNotBlockOrdinaryDomainsOrLookalikes() {
        assertFalse(FilterEngine.isBlocked("www.google.com"))
        assertFalse(FilterEngine.isBlocked("example.com"))
        assertFalse(FilterEngine.isBlocked("notdoubleclick.net")) // suffix lookalike
        assertFalse(FilterEngine.isBlocked("doubleclick.net.evil.example.com"))
        assertFalse(FilterEngine.isBlocked(""))
        assertFalse(FilterEngine.isBlocked(null))
    }

    @Test
    fun hasARespectableBuiltInRuleCount() {
        assertTrue(FilterEngine.ruleCount >= 40)
    }
}

/** Agent E/D1: preset catalog integrity. */
class DnsPresetTest {

    @Test
    fun presetIdsAreUniqueAndIpsValid() {
        val ids = DnsPresets.ALL.map { it.id }
        assertEquals(ids.size, ids.toSet().size)
        for (p in DnsPresets.ALL) {
            assertTrue("bad ip for ${p.id}: ${p.ip}", IpChecks.isValidIpv4(p.ip))
            p.secondaryIp?.let { assertTrue("bad secondary for ${p.id}", IpChecks.isValidIpv4(it)) }
            p.dohUrl?.let { assertTrue("doh must be https for ${p.id}", it.startsWith("https://")) }
        }
    }

    @Test
    fun defaultPresetIsShecan() {
        assertEquals("shecan", DnsPresets.ALL[0].id)
        assertEquals("178.22.122.100", DnsPresets.ALL[0].ip)
    }

    @Test
    fun ipv4ValidationAcceptsAndRejects() {
        assertTrue(IpChecks.isValidIpv4("1.1.1.1"))
        assertTrue(IpChecks.isValidIpv4("255.255.255.255"))
        assertFalse(IpChecks.isValidIpv4("256.1.1.1"))
        assertFalse(IpChecks.isValidIpv4("1.1.1"))
        assertFalse(IpChecks.isValidIpv4("01.1.1.1")) // leading zero
        assertFalse(IpChecks.isValidIpv4("1.1.1.1:53"))
        assertFalse(IpChecks.isValidIpv4("dns.google"))
        assertFalse(IpChecks.isValidIpv4(""))
        assertFalse(IpChecks.isValidIpv4(null))
    }
}
