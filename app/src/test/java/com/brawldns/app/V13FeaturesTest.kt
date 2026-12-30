package com.brawldns.app

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * v13 (Iranian DNS expansion): preset catalog correctness.
 *
 * IPs cross-checked Dec 2026 against the public Zoomit guide and the
 * open-source roozysoft/DNSs list. The 10.202.x addresses are private-range
 * and only answer on Iranian networks — that is exactly why v13 selection
 * is measurement-based at runtime (parallel benchmark of primary AND
 * secondary, then racing queries): unreachable servers are excluded
 * automatically wherever the user actually is.
 */
class V13FeaturesTest {

    @Test
    fun catalogExpandedBeyondV12() {
        assertTrue(DnsPresets.ALL.size >= 10)
        val ids = DnsPresets.ALL.map { it.id }
        assertEquals(ids.size, ids.toSet().size)
    }

    @Test
    fun allIpsAndSecondariesValid() {
        for (p in DnsPresets.ALL) {
            assertTrue("bad ip ${p.ip}", IpChecks.isValidIpv4(p.ip))
            p.secondaryIp?.let { assertTrue("bad secondary $it", IpChecks.isValidIpv4(it)) }
        }
    }

    @Test
    fun shecanSecondaryAndSecureTransports() {
        val p = DnsPresets.byId("shecan")!!
        assertEquals("178.22.122.100", p.ip)
        assertEquals("185.51.200.2", p.secondaryIp)
        assertEquals("https://free.shecan.ir/dns-query", p.dohUrl)
        assertEquals("free.shecan.ir", p.dotHost)
    }

    @Test
    fun offline403WithDohAndDot() {
        val p = DnsPresets.byId("dns403")!!
        assertEquals("10.202.10.202", p.ip)
        assertEquals("10.202.10.102", p.secondaryIp)
        assertEquals("https://dns.403.online/dns-query", p.dohUrl)
        assertEquals("dns.403.online", p.dotHost)
    }

    @Test
    fun radarGameCorrectPrivateIps() {
        val p = DnsPresets.byId("radar")!!
        assertEquals("10.202.10.10", p.ip)
        assertEquals("10.202.10.11", p.secondaryIp)
    }

    @Test
    fun begzarAndXoDnsSecondaries() {
        assertEquals("185.55.225.25", DnsPresets.byId("begzar")!!.secondaryIp)
        val xo = DnsPresets.byId("xodns")!!
        assertEquals("85.208.255.182", xo.ip)
        assertEquals("85.208.255.71", xo.secondaryIp)
    }

    @Test
    fun byIpResolvesIranianPresets() {
        assertEquals("radar", DnsPresets.byIp("10.202.10.10")!!.id)
        assertEquals("dns403", DnsPresets.byIp("10.202.10.202")!!.id)
        assertEquals("electro", DnsPresets.byIp("78.157.42.100")!!.id)
        assertNotNull(DnsPresets.byId("cloudflare"))
    }
}
