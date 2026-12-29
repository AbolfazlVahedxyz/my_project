package com.brawldns.app

import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Agent B6/B7 + IPv6 interception tests (v11). */
class V11FeaturesTest {

    private fun ip6(last: Int): ByteArray {
        val b = ByteArray(16)
        b[0] = 0xFD.toByte()
        b[15] = last.toByte()
        return b
    }

    /** Independent one's-complement fold used to *verify* built packets. */
    private fun foldAll(data: ByteArray): Int {
        var sum = 0L
        var i = 0
        while (i + 1 < data.size) {
            sum += (((data[i].toInt() and 0xff) shl 8) or (data[i + 1].toInt() and 0xff)).toLong()
            i += 2
        }
        if (i < data.size) sum += ((data[i].toInt() and 0xff) shl 8).toLong()
        while (sum ushr 16 != 0L) sum = (sum and 0xffff) + (sum ushr 16)
        return sum.toInt()
    }

    private fun verifyUdp6Checksum(pkt: ByteArray) {
        val src = pkt.copyOfRange(8, 24)
        val dst = pkt.copyOfRange(24, 40)
        val segment = pkt.copyOfRange(40, pkt.size)
        val pseudo = ByteArray(40)
        System.arraycopy(src, 0, pseudo, 0, 16)
        System.arraycopy(dst, 0, pseudo, 16, 16)
        val len = segment.size
        pseudo[32] = (len ushr 24).toByte(); pseudo[33] = (len ushr 16).toByte()
        pseudo[34] = (len ushr 8).toByte(); pseudo[35] = (len and 0xff).toByte()
        pseudo[39] = 17
        // A correct checksum makes pseudo+segment fold to all-ones (0xFFFF).
        assertEquals(0xFFFF, foldAll(pseudo + segment))
    }

    // ------------------------------------------------------------------ IPv6

    @Test
    fun buildUdp6PacketRoundTripsAndHasValidChecksum() {
        val payload = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_AAAA, 0x4242)
        val pkt = DnsPacket.buildUdp6Packet(ip6(1), ip6(2), 53, 53111, payload)
        assertEquals(48 + payload.size, pkt.size)
        assertEquals(6, pkt[0].toInt() ushr 4)
        verifyUdp6Checksum(pkt)

        assertTrue(DnsPacket.isDnsUdp6Query(
            DnsPacket.buildUdp6Packet(ip6(2), ip6(1), 53111, 53, payload)
        ))
        val parsed = DnsPacket.parseQuery6(
            DnsPacket.buildUdp6Packet(ip6(2), ip6(1), 53111, 53, payload)
        )!!
        assertEquals(53111, parsed.clientPort)
        assertArrayEquals(ip6(2), parsed.clientIp)
        assertArrayEquals(ip6(1), parsed.serverIp)
        assertArrayEquals(payload, parsed.payload)
    }

    @Test
    fun rejectsNonDnsIpv6Packets() {
        val payload = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_A, 1)
        val wrongPort = DnsPacket.buildUdp6Packet(ip6(2), ip6(1), 53111, 5353, payload)
        assertFalse(DnsPacket.isDnsUdp6Query(wrongPort))

        val tcp = DnsPacket.buildUdp6Packet(ip6(2), ip6(1), 53111, 53, payload)
        tcp[6] = 6 // TCP next-header
        assertFalse(DnsPacket.isDnsUdp6Query(tcp))
        assertNull(DnsPacket.parseQuery6(tcp))
    }

    // ------------------------------------------------------------ TCP framing

    @Test
    fun tcpFramingRoundTripsAndRejectsMalformed() {
        val payload = DnsPacket.buildQuery("www.example.com", DnsPacket.TYPE_A, 7)
        val framed = DnsPacket.frameTcpMessage(payload)
        assertEquals(payload.size, ((framed[0].toInt() and 0xff) shl 8) or (framed[1].toInt() and 0xff))
        assertArrayEquals(payload, DnsPacket.unframeTcpMessage(framed))

        assertNull(DnsPacket.unframeTcpMessage(byteArrayOf(0x00)))                 // too short
        assertNull(DnsPacket.unframeTcpMessage(framed.copyOf(framed.size - 1)))    // truncated
        assertNull(DnsPacket.unframeTcpMessage(framed + byteArrayOf(0x61)))        // trailing junk
        assertNull(DnsPacket.unframeTcpMessage(byteArrayOf(0, 0)))                 // zero length
    }

    // ------------------------------------------------------------------- cache

    private fun blockedAnswerPayload(name: String): ByteArray =
        DnsPacket.buildBlockedResponse(DnsPacket.buildQuery(name, DnsPacket.TYPE_A, 111))!!

    @Test
    fun cacheServesHitWithRewrittenTxidUntilTtlExpires() {
        var now = 1_000_000L
        val cache = DnsCache(maxEntries = 8, nowMs = { now })
        val payload = blockedAnswerPayload("ads.example.com") // TTL 60 in the builder
        cache.put("ads.example.com", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, payload)

        val hit = cache.get("ADS.example.com.", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, 222)!!
        assertEquals(222, DnsPacket.messageId(hit)) // TXID rewritten for this query
        assertNotNull(DnsPacket.parseQuestion(hit))

        assertNull(cache.get("ads.example.com", DnsPacket.TYPE_AAAA, DnsPacket.CLASS_IN, 1))
        assertNull(cache.get("other.example.com", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, 1))

        now += 61_000L // past the 60 s TTL
        assertNull(cache.get("ads.example.com", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, 333))
    }

    @Test
    fun cacheDoesNotStoreAnswerlessPayloads() {
        val cache = DnsCache(nowMs = { 0L })
        val queryOnly = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_A, 5)
        cache.put("example.com", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, queryOnly)
        assertNull(cache.get("example.com", DnsPacket.TYPE_A, DnsPacket.CLASS_IN, 6))
        assertEquals(0, cache.size())
    }

    @Test
    fun minTtlParsesBlockedAnswer() {
        assertEquals(60, DnsCache.minAnswerTtl(blockedAnswerPayload("x.example.com")))
    }
}
