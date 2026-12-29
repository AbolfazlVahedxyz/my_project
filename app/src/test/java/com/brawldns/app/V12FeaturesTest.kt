package com.brawldns.app

import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assert.assertFalse
import org.junit.Test

/** v12 Game Boost steering tests (Agent C4): catalog matching + DNS answer patching. */

class V12FeaturesTest {

    private fun ip(a: Int, b: Int, c: Int, d: Int): ByteArray =
        byteArrayOf(a.toByte(), b.toByte(), c.toByte(), d.toByte())

    /** Build a DNS response for supercell.com with the given A answers. */
    private fun responseWithIps(vararg ips: ByteArray): ByteArray {
        val q = DnsPacket.buildQuery("supercell.com", DnsPacket.TYPE_A, 0x1234)
        val out = java.io.ByteArrayOutputStream()
        out.write(0x12); out.write(0x34) // ID
        out.write(0x81); out.write(0x80) // QR RD RA
        out.write(0x00); out.write(0x01) // QDCOUNT
        out.write(0x00); out.write(ips.size) // ANCOUNT
        out.write(0x00); out.write(0x00) // NSCOUNT
        out.write(0x00); out.write(0x00) // ARCOUNT
        out.write(q, 12, q.size - 12) // question section verbatim
        for (answerIp in ips) {
            out.write(0xC0); out.write(0x0C) // name pointer
            out.write(0x00); out.write(0x01) // TYPE A
            out.write(0x00); out.write(0x01) // CLASS IN
            out.write(0x00); out.write(0x00); out.write(0x00); out.write(0x3C) // TTL 60
            out.write(0x00); out.write(0x04) // RDLENGTH
            out.write(answerIp)
        }
        return out.toByteArray()
    }

    // ---------------------------------------------------------- catalog

    @Test
    fun catalogMatchesGameSubdomains() {
        val game = GameCatalog.byId("brawlstars")!!
        assertTrue(GameCatalog.matches(game, "supercell.com"))
        assertTrue(GameCatalog.matches(game, "id.supercell.com"))
        assertTrue(GameCatalog.matches(game, "API.Supercell.COM."))
        assertTrue(GameCatalog.matches(game, "deep.sub.supercell.com"))
    }

    @Test
    fun catalogRejectsLookalikeDomains() {
        val game = GameCatalog.byId("brawlstars")!!
        assertFalse(GameCatalog.matches(game, "evilsupercell.com"))
        assertFalse(GameCatalog.matches(game, "supercell.com.evil.example"))
        assertFalse(GameCatalog.matches(game, "example.com"))
        assertFalse(GameCatalog.matches(game, ""))
    }

    @Test
    fun pickBestChoosesFastestReachable() {
        val best = GameCatalog.pickBest(
            mapOf<String, Long?>(
                "1.1.1.1" to 240L,
                "8.8.8.8" to null,
                "9.9.9.9" to 90L
            )
        )
        assertEquals("9.9.9.9", best)
    }

    @Test
    fun pickBestReturnsNullWhenAllProbesFailed() {
        assertNull(GameCatalog.pickBest(mapOf<String, Long?>("1.1.1.1" to null)))
        assertNull(GameCatalog.pickBest(emptyMap()))
    }

    // ------------------------------------------------- answer ips + patch

    @Test
    fun parseAnswerIpsAReturnsAllInOrder() {
        val resp = responseWithIps(ip(1, 1, 1, 1), ip(8, 8, 8, 8), ip(9, 9, 9, 9))
        val parsed = DnsPacket.parseAnswerIpsA(resp)
        assertEquals(3, parsed.size)
        assertArrayEquals(ip(1, 1, 1, 1), parsed[0])
        assertArrayEquals(ip(8, 8, 8, 8), parsed[1])
        assertArrayEquals(ip(9, 9, 9, 9), parsed[2])
    }

    @Test
    fun patchFirstAnswerIpReplacesOnlyFirst() {
        val resp = responseWithIps(ip(1, 1, 1, 1), ip(8, 8, 8, 8))
        val patched = DnsPacket.patchFirstAnswerIp(resp, ip(5, 5, 5, 5))!!
        val parsed = DnsPacket.parseAnswerIpsA(patched)
        assertEquals(2, parsed.size)
        assertArrayEquals(ip(5, 5, 5, 5), parsed[0])
        assertArrayEquals(ip(8, 8, 8, 8), parsed[1])
        // original untouched
        assertArrayEquals(ip(1, 1, 1, 1), DnsPacket.parseAnswerIpsA(resp)[0])
    }

    @Test
    fun patchRejectsMalformedInput() {
        val resp = responseWithIps(ip(1, 1, 1, 1))
        assertNull(DnsPacket.patchFirstAnswerIp(resp, byteArrayOf(1, 2)))
        assertNull(DnsPacket.patchFirstAnswerIp(byteArrayOf(1, 2, 3), ip(5, 5, 5, 5)))
        assertNull(DnsPacket.patchFirstAnswerIp(responseWithIps(), ip(5, 5, 5, 5)))
    }

    @Test
    fun parseAnswerIpsASurvivesTruncatedMessage() {
        val resp = responseWithIps(ip(1, 1, 1, 1), ip(8, 8, 8, 8))
        val truncated = resp.copyOf(resp.size - 3)
        // must not throw; whatever parses cleanly is returned
        DnsPacket.parseAnswerIpsA(truncated)
        assertTrue(DnsPacket.parseAnswerIpsA(byteArrayOf()).isEmpty())
    }
}
