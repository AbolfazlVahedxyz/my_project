package com.brawldns.app

import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class V17FeaturesTest {

    private fun ip(a: Int, b: Int, c: Int, d: Int) =
        byteArrayOf(a.toByte(), b.toByte(), c.toByte(), d.toByte())

    private fun fold(sumIn: Long): Int {
        var sum = sumIn
        while (sum ushr 16 != 0L) sum = (sum and 0xffff) + (sum ushr 16)
        return sum.toInt()
    }

    /** One's-complement sum over 16-bit BE words (odd byte padded with 0). */
    private fun wordSum(bytes: ByteArray, off: Int, len: Int): Long {
        var sum = 0L
        var i = off
        while (i + 1 < off + len) {
            sum += ((bytes[i].toInt() and 0xff) shl 8) or (bytes[i + 1].toInt() and 0xff)
            i += 2
        }
        if (i < off + len) sum += (bytes[i].toInt() and 0xff) shl 8
        return sum
    }

    // ------------------------------------------------------------ token + headers

    @Test
    fun tokenBytes_stable8() {
        val a = RelayCodec.tokenBytes("secret")
        val b = RelayCodec.tokenBytes("secret")
        assertEquals(8, a.size)
        assertArrayEquals(a, b)
        val c = RelayCodec.tokenBytes("other")
        assertTrue(!a.contentEquals(c))
    }

    @Test
    fun dataReply_roundtrip() {
        val token = RelayCodec.tokenBytes("s3cret")
        val wire = RelayCodec.buildDataRequest(token, 40000, ip(1, 2, 3, 4), 9999, "abc".toByteArray())
        // relay receives a data request; the reply mirrors it
        val relaySeenPort = ((wire[18].toInt() and 0xff) shl 8) or (wire[19].toInt() and 0xff)
        val relaySeenIp = wire.copyOfRange(14, 18)
        assertEquals(9999, relaySeenPort)
        assertArrayEquals(ip(1, 2, 3, 4), relaySeenIp)

        val reply = RelayCodec.buildDataReply(token, 40000, ip(1, 2, 3, 4), 9999, "xyz".toByteArray())
        val parsed = RelayCodec.parseDataReply(reply, reply.size, token)
        assertNotNull(parsed)
        assertEquals(40000, parsed!!.flowPort)
        assertArrayEquals(ip(1, 2, 3, 4), parsed.srcIp)
        assertEquals(9999, parsed.srcPort)
        assertEquals("xyz", String(parsed.payload, Charsets.UTF_8))
    }

    @Test
    fun pingReply_roundtripAndWrongToken() {
        val token = RelayCodec.tokenBytes("s3cret")
        val wire = RelayCodec.buildPingReply(token, 7, ip(9, 9, 9, 9), 443, 123)
        val parsed = RelayCodec.parsePingReply(wire, wire.size, token)
        assertNotNull(parsed)
        assertEquals(7, parsed!!.seq)
        assertEquals(123, parsed.connectMs)
        val wrong = RelayCodec.tokenBytes("nope")
        assertNull(RelayCodec.parsePingReply(wire, wire.size, wrong))
        assertNull(RelayCodec.parseDataReply(wire, wire.size, token)) // type mismatch
        assertEquals(-1, RelayCodec.peekType(byteArrayOf(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), 20, token))
    }

    // ------------------------------------------------------------ packet parse/build

    @Test
    fun parseUdpDatagram_roundtrip() {
        val pkt = DnsPacket.buildUdpPacket(ip(10, 0, 0, 2), ip(1, 2, 3, 4), 1111, 9999, "hi".toByteArray())
        val d = RelayCodec.parseUdpDatagram(pkt)
        assertNotNull(d)
        assertArrayEquals(ip(10, 0, 0, 2), d!!.srcIp)
        assertArrayEquals(ip(1, 2, 3, 4), d.dstIp)
        assertEquals(1111, d.srcPort)
        assertEquals(9999, d.dstPort)
        assertEquals("hi", String(d.payload, Charsets.UTF_8))
        // truncated input rejected
        assertNull(RelayCodec.parseUdpDatagram(pkt.copyOf(20)))
    }

    @Test
    fun buildUdpPacket_ipChecksumValid() {
        val pkt = DnsPacket.buildUdpPacket(ip(1, 2, 3, 4), ip(10, 0, 0, 2), 53, 4000, byteArrayOf(9, 9))
        assertEquals(0xffff, fold(wordSum(pkt, 0, 20)))
    }

    private fun fakeTcpSynPacket(): ByteArray {
        val p = ByteArray(40)
        p[0] = 0x45
        p[2] = 0; p[3] = 40
        p[8] = 64; p[9] = 6
        System.arraycopy(ip(10, 0, 0, 2), 0, p, 12, 4)
        System.arraycopy(ip(1, 2, 3, 4), 0, p, 16, 4)
        p[20] = (54321 ushr 8).toByte(); p[21] = (54321 and 0xff).toByte()
        p[22] = (443 ushr 8).toByte(); p[23] = (443 and 0xff).toByte()
        p[27] = 0xe8.toByte() // seq = 1000 (0x000003E8)
        p[26] = 0x03
        p[32] = 0x50 // data offset 20
        p[33] = 0x02 // SYN
        return p
    }

    @Test
    fun buildTcpRst_fieldsAndChecksums() {
        val rst = RelayCodec.buildTcpRst(fakeTcpSynPacket())
        assertNotNull(rst)
        rst!!
        assertEquals(40, rst.size)
        assertEquals(4, rst[0].toInt() ushr 4)
        assertEquals(6, rst[9].toInt() and 0xff)
        assertArrayEquals(ip(1, 2, 3, 4), rst.copyOfRange(12, 16))
        assertArrayEquals(ip(10, 0, 0, 2), rst.copyOfRange(16, 20))
        // ports swapped
        assertEquals(443, ((rst[20].toInt() and 0xff) shl 8) or (rst[21].toInt() and 0xff))
        assertEquals(54321, ((rst[22].toInt() and 0xff) shl 8) or (rst[23].toInt() and 0xff))
        // flags RST|ACK
        assertEquals(0x14, rst[33].toInt() and 0xff)
        // ack = orig seq (1000) + 1 for SYN
        val ack = ((rst[28].toLong() and 0xff) shl 24) or ((rst[29].toLong() and 0xff) shl 16) or
            ((rst[30].toLong() and 0xff) shl 8) or (rst[31].toLong() and 0xff)
        assertEquals(1001L, ack)
        // IP checksum valid
        assertEquals(0xffff, fold(wordSum(rst, 0, 20)))
        // TCP checksum valid: pseudo-header + segment folds to 0xffff
        var sum = wordSum(rst, 12, 8) + 6 + 20 + wordSum(rst, 20, 20)
        assertEquals(0xffff, fold(sum))
    }

    @Test
    fun buildTcpRst_rejectsUdp() {
        val udp = DnsPacket.buildUdpPacket(ip(10, 0, 0, 2), ip(1, 2, 3, 4), 1, 2, byteArrayOf(1))
        assertNull(RelayCodec.buildTcpRst(udp))
    }
}
