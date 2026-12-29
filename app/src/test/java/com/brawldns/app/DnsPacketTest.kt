package com.brawldns.app

import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * JVM unit tests for [DnsPacket] - the core packet logic of the DNS forwarder.
 * Expected checksum values were cross-checked with an independent Python
 * implementation of RFC 1071 one's-complement checksum.
 */
class DnsPacketTest {

    private fun ip(a: Int, b: Int, c: Int, d: Int) =
        byteArrayOf(a.toByte(), b.toByte(), c.toByte(), d.toByte())

    /** Build a packet via the real builder, then mutate header fields under test. */
    private fun queryPacket(
        destPort: Int = 53,
        proto: Int = 17,
        version: Int = 4,
        payload: ByteArray = byteArrayOf(0x12, 0x34, 0x01, 0x00)
    ): ByteArray {
        val pkt = DnsPacket.buildUdpPacket(ip(10, 0, 0, 2), ip(10, 0, 0, 1), 54321, destPort, payload)
        pkt[0] = ((version shl 4) or 5).toByte()
        pkt[9] = proto.toByte()
        return pkt
    }

    @Test
    fun checksumMatchesKnownVector() {
        // IPv4 header with zero checksum field:
        // 45 00 0073 0000 4000 4011 0000 c0a80101 c0a80102
        val header = byteArrayOf(
            0x45, 0x00, 0x00, 0x73, 0x00, 0x00, 0x40, 0x00, 0x40, 0x11, 0x00, 0x00,
            0xc0.toByte(), 0xa8.toByte(), 0x01, 0x01,
            0xc0.toByte(), 0xa8.toByte(), 0x01, 0x02
        )
        assertEquals(0xB726, DnsPacket.ipv4HeaderChecksum(header))
    }

    @Test
    fun buildUdpPacketHeaderFields() {
        val payload = byteArrayOf(0xAA.toByte(), 0xBB.toByte(), 0xCC.toByte())
        val pkt = DnsPacket.buildUdpPacket(ip(10, 0, 0, 1), ip(10, 0, 0, 2), 53, 54321, payload)

        assertEquals(20 + 8 + payload.size, pkt.size)
        assertEquals(0x45, pkt[0].toInt() and 0xff)                       // IPv4, IHL 5
        assertEquals(17, pkt[9].toInt() and 0xff)                         // UDP
        val totalLen = ((pkt[2].toInt() and 0xff) shl 8) or (pkt[3].toInt() and 0xff)
        assertEquals(pkt.size, totalLen)
        assertEquals(53, ((pkt[20].toInt() and 0xff) shl 8) or (pkt[21].toInt() and 0xff))
        assertEquals(54321, ((pkt[22].toInt() and 0xff) shl 8) or (pkt[23].toInt() and 0xff))
        assertArrayEquals(ip(10, 0, 0, 1), pkt.copyOfRange(12, 16))       // src IP
        assertArrayEquals(ip(10, 0, 0, 2), pkt.copyOfRange(16, 20))       // dst IP
        assertArrayEquals(payload, pkt.copyOfRange(28, pkt.size))         // payload intact
    }

    @Test
    fun buildUdpPacketChecksumIsValid() {
        val pkt = DnsPacket.buildUdpPacket(
            ip(10, 0, 0, 1), ip(10, 0, 0, 2), 53, 12345, byteArrayOf(1, 2, 3, 4, 5)
        )
        // Checksum over a complete valid header (including checksum field) folds to 0.
        assertEquals(0, DnsPacket.ipv4HeaderChecksum(pkt.copyOf(20)))
    }

    @Test
    fun acceptsDnsUdpToPort53() {
        assertTrue(DnsPacket.isDnsUdpQuery(queryPacket()))
    }

    @Test
    fun rejectsNonDnsPackets() {
        assertFalse(DnsPacket.isDnsUdpQuery(queryPacket(destPort = 5353))) // mDNS, not DNS
        assertFalse(DnsPacket.isDnsUdpQuery(queryPacket(proto = 6)))      // TCP
        assertFalse(DnsPacket.isDnsUdpQuery(queryPacket(version = 6)))    // IPv6
        assertFalse(DnsPacket.isDnsUdpQuery(byteArrayOf(0x45, 0x00)))     // too short
    }

    @Test
    fun parseQueryExtractsFields() {
        val payload = byteArrayOf(0x12, 0x34, 0x01, 0x00, 0x00, 0x01)
        val parsed = DnsPacket.parseQuery(queryPacket(payload = payload))
        assertNotNull(parsed)
        parsed!!
        assertEquals(54321, parsed.clientPort)
        assertArrayEquals(ip(10, 0, 0, 2), parsed.clientIp)
        assertArrayEquals(ip(10, 0, 0, 1), parsed.serverIp) // the queried DNS address
        assertArrayEquals(payload, parsed.payload)
    }

    @Test
    fun parseQueryReturnsNullForNonDns() {
        assertNull(DnsPacket.parseQuery(queryPacket(destPort = 9999)))
    }

    // -------------------------------------------------- v10: question parsing

    @Test
    fun buildQueryRoundTripsThroughParseQuestion() {
        val q = DnsPacket.buildQuery("www.example.com", DnsPacket.TYPE_A, 0x1234)
        assertEquals(0x1234, DnsPacket.messageId(q))
        val parsed = DnsPacket.parseQuestion(q)
        assertNotNull(parsed)
        parsed!!
        assertEquals("www.example.com", parsed.name)
        assertEquals(DnsPacket.TYPE_A, parsed.qtype)
        assertEquals(DnsPacket.CLASS_IN, parsed.qclass)
        assertEquals(q.size, parsed.endOffset)
    }

    @Test
    fun parseQuestionHandlesAaaaAndTrailingDotNames() {
        val q = DnsPacket.buildQuery("example.com.", DnsPacket.TYPE_AAAA, 7)
        val parsed = DnsPacket.parseQuestion(q)!!
        assertEquals("example.com", parsed.name)
        assertEquals(DnsPacket.TYPE_AAAA, parsed.qtype)
    }

    @Test
    fun parseQuestionRejectsTruncatedPayload() {
        assertNull(DnsPacket.parseQuestion(byteArrayOf(0x00, 0x01)))
        val q = DnsPacket.buildQuery("a.com", DnsPacket.TYPE_A, 1)
        assertNull(DnsPacket.parseQuestion(q.copyOf(q.size - 2)))
    }

    // --------------------------------------------------- v10: blocked answers

    private fun ancountOf(resp: ByteArray): Int =
        ((resp[6].toInt() and 0xff) shl 8) or (resp[7].toInt() and 0xff)

    @Test
    fun blockedAAnswerIsZeroAddressWithResponseFlag() {
        val query = DnsPacket.buildQuery("ads.example.com", DnsPacket.TYPE_A, 0xBEEF)
        val resp = DnsPacket.buildBlockedResponse(query)!!
        assertEquals(0xBEEF, DnsPacket.messageId(resp))
        assertEquals(0x80, resp[2].toInt() and 0x80) // QR bit set
        assertEquals(1, ancountOf(resp))
        // Answer RDATA (last 4 bytes) must be 0.0.0.0
        assertArrayEquals(byteArrayOf(0, 0, 0, 0), resp.copyOfRange(resp.size - 4, resp.size))
    }

    @Test
    fun blockedAaaaAnswerIsAllZeroIpv6() {
        val query = DnsPacket.buildQuery("tracker.example.com", DnsPacket.TYPE_AAAA, 9)
        val resp = DnsPacket.buildBlockedResponse(query)!!
        assertEquals(1, ancountOf(resp))
        assertArrayEquals(ByteArray(16), resp.copyOfRange(resp.size - 16, resp.size))
    }

    @Test
    fun blockedOtherTypesReturnNxdomain() {
        val query = DnsPacket.buildQuery("ads.example.com", 16, 3) // TXT
        val resp = DnsPacket.buildBlockedResponse(query)!!
        assertEquals(0, ancountOf(resp))
        assertEquals(3, resp[3].toInt() and 0x0F) // RCODE = NXDOMAIN
    }
}
