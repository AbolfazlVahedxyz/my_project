package com.brawldns.app

import java.security.MessageDigest

/**
 * v17 UDP-relay wire codec + IPv4 packet helpers (pure JVM, unit-tested).
 *
 * Relay protocol (app <-> user's own server, see relay/brawldns_relay.py):
 *   header 20B: magic "BR1" | token8 | type | flowPort | addr | port | payload
 *     token8   = first 8 bytes of SHA-256(shared token)
 *     type 0   = data (flowPort = original client source port)
 *     type 1   = ping (flowPort = sequence; reply appends connectMs u16,
 *                0xFFFF = relay could not TCP-connect to the target)
 * Replies mirror the layout with src addr/port of the game server.
 *
 * The relay only forwards UDP. TCP segments addressed to relay-routed
 * endpoint IPs are answered with a hand-built RST (see [buildTcpRst]) so
 * the game fails fast instead of hanging, while login hosts are never
 * routed (see DnsVpnService.harvestRouteIps).
 */
object RelayCodec {

    private val MAGIC = byteArrayOf(0x42, 0x52, 0x31) // "BR1"
    const val TYPE_DATA = 0
    const val TYPE_PING = 1
    const val HEADER_LEN = 20
    const val CONNECT_FAILED = 0xFFFF

    fun tokenBytes(token: String): ByteArray =
        MessageDigest.getInstance("SHA-256").digest(token.toByteArray(Charsets.UTF_8)).copyOf(8)

    private fun put16(buf: ByteArray, off: Int, v: Int) {
        buf[off] = (v ushr 8).toByte()
        buf[off + 1] = (v and 0xff).toByte()
    }

    private fun get16(buf: ByteArray, off: Int): Int =
        ((buf[off].toInt() and 0xff) shl 8) or (buf[off + 1].toInt() and 0xff)

    private fun buildHeader(token: ByteArray, type: Int, flowPort: Int, addr: ByteArray, port: Int, extra: Int = 0): ByteArray {
        val buf = ByteArray(HEADER_LEN + extra)
        System.arraycopy(MAGIC, 0, buf, 0, 3)
        System.arraycopy(token, 0, buf, 3, 8)
        buf[11] = type.toByte()
        put16(buf, 12, flowPort)
        System.arraycopy(addr, 0, buf, 14, 4)
        put16(buf, 18, port)
        return buf
    }

    fun buildDataRequest(token: ByteArray, flowPort: Int, dstIp: ByteArray, dstPort: Int, payload: ByteArray): ByteArray {
        val out = buildHeader(token, TYPE_DATA, flowPort, dstIp, dstPort, payload.size)
        System.arraycopy(payload, 0, out, HEADER_LEN, payload.size)
        return out
    }

    fun buildPingRequest(token: ByteArray, seq: Int, dstIp: ByteArray, dstPort: Int): ByteArray =
        buildHeader(token, TYPE_PING, seq, dstIp, dstPort)

    fun buildDataReply(token: ByteArray, flowPort: Int, srcIp: ByteArray, srcPort: Int, payload: ByteArray): ByteArray {
        val out = buildHeader(token, TYPE_DATA, flowPort, srcIp, srcPort, payload.size)
        System.arraycopy(payload, 0, out, HEADER_LEN, payload.size)
        return out
    }

    fun buildPingReply(token: ByteArray, seq: Int, dstIp: ByteArray, dstPort: Int, connectMs: Int): ByteArray {
        val out = buildHeader(token, TYPE_PING, seq, dstIp, dstPort, 2)
        put16(out, HEADER_LEN, connectMs)
        return out
    }

    private fun headerType(bytes: ByteArray, len: Int, token: ByteArray): Int {
        if (len < HEADER_LEN) return -1
        for (i in 0..2) if (bytes[i] != MAGIC[i]) return -1
        for (i in 0..7) if (bytes[3 + i] != token[i]) return -1
        return bytes[11].toInt() and 0xff
    }

    data class DataReply(val flowPort: Int, val srcIp: ByteArray, val srcPort: Int, val payload: ByteArray)

    fun parseDataReply(bytes: ByteArray, len: Int, token: ByteArray): DataReply? {
        if (headerType(bytes, len, token) != TYPE_DATA) return null
        return DataReply(
            flowPort = get16(bytes, 12),
            srcIp = bytes.copyOfRange(14, 18),
            srcPort = get16(bytes, 18),
            payload = bytes.copyOfRange(HEADER_LEN, len)
        )
    }

    data class PingReply(val seq: Int, val connectMs: Int)

    fun parsePingReply(bytes: ByteArray, len: Int, token: ByteArray): PingReply? {
        if (headerType(bytes, len, token) != TYPE_PING) return null
        if (len < HEADER_LEN + 2) return null
        return PingReply(seq = get16(bytes, 12), connectMs = get16(bytes, HEADER_LEN))
    }

    /** Type byte of a relay datagram, or -1 when magic/token do not match. */
    fun peekType(bytes: ByteArray, len: Int, token: ByteArray): Int = headerType(bytes, len, token)

    // ------------------------------------------------------------ IPv4 UDP

    data class UdpDatagram(
        val srcIp: ByteArray,
        val dstIp: ByteArray,
        val srcPort: Int,
        val dstPort: Int,
        val payload: ByteArray
    )

    fun parseUdpDatagram(p: ByteArray): UdpDatagram? {
        if (p.size < 28) return null
        if ((p[0].toInt() ushr 4) != 4) return null
        val ihl = (p[0].toInt() and 0x0f) * 4
        if (ihl < 20 || ihl + 8 > p.size) return null
        if ((p[9].toInt() and 0xff) != 17) return null // UDP
        val udpLen = get16(p, ihl + 4)
        if (udpLen < 8) return null
        val end = minOf(ihl + udpLen, p.size)
        return UdpDatagram(
            srcIp = p.copyOfRange(12, 16),
            dstIp = p.copyOfRange(16, 20),
            srcPort = get16(p, ihl),
            dstPort = get16(p, ihl + 2),
            payload = p.copyOfRange(ihl + 8, end)
        )
    }

    // ------------------------------------------------------------ TCP RST

    /**
     * Build an RST+ACK answer for an incoming IPv4/TCP packet (addresses and
     * ports swapped, seq/ack crossed with payload length accounted). The TCP
     * checksum is computed properly (pseudo-header), the IP header checksum
     * via [DnsPacket.ipv4HeaderChecksum]. Null for non-TCP IPv4 input.
     */
    fun buildTcpRst(p: ByteArray): ByteArray? {
        if (p.size < 40) return null
        if ((p[0].toInt() ushr 4) != 4) return null
        val ihl = (p[0].toInt() and 0x0f) * 4
        if (ihl < 20 || ihl + 20 > p.size) return null
        if ((p[9].toInt() and 0xff) != 6) return null // TCP
        val totalLenField = get16(p, 2)
        val ipPayloadLen = wereIpPayloadLen(p, totalLenField, ihl)
        val tcp = p.copyOfRange(ihl, ihl + ipPayloadLen)
        val dataOffset = ((tcp[12].toInt() and 0xff) ushr 4) * 4
        if (dataOffset < 20 || dataOffset > tcp.size) return null
        val payloadLen = tcp.size - dataOffset
        val flags = tcp[13].toInt() and 0xff
        var seqConsumed = payloadLen
        if (flags and 0x02 != 0) seqConsumed += 1 // SYN
        if (flags and 0x01 != 0) seqConsumed += 1 // FIN

        val out = ByteArray(40)
        // IPv4 header: swap src/dst.
        out[0] = 0x45
        out[2] = 0; out[3] = 40
        out[6] = 0x40; out[7] = 0 // DF
        out[8] = 64               // TTL
        out[9] = 6                // TCP
        System.arraycopy(p, 16, out, 12, 4)
        System.arraycopy(p, 12, out, 16, 4)
        val ipCs = DnsPacket.ipv4HeaderChecksum(out)
        put16(out, 10, ipCs)
        // TCP header: swap ports, cross seq/ack, RST+ACK, window 0.
        System.arraycopy(tcp, 2, out, 20, 2)
        System.arraycopy(tcp, 0, out, 22, 2)
        System.arraycopy(tcp, 8, out, 24, 4) // seq := incoming ack
        val ack = (u32(tcp, 4) + seqConsumed.toLong()) and 0xFFFFFFFFL
        put32(out, 28, ack)
        out[32] = 0x50.toByte()  // data offset 20B
        out[33] = 0x14.toByte()  // RST|ACK
        val tcpCs = tcpChecksum(out.copyOfRange(12, 20), out.copyOfRange(20, 40))
        put16(out, 36, tcpCs)
        return out
    }

    private fun wereIpPayloadLen(p: ByteArray, totalLenField: Int, ihl: Int): Int {
        val avail = p.size - ihl
        val declared = totalLenField - ihl
        return when {
            declared in 20..avail -> declared
            else -> avail
        }
    }

    private fun u32(buf: ByteArray, off: Int): Long =
        ((buf[off].toLong() and 0xff) shl 24) or
            ((buf[off + 1].toLong() and 0xff) shl 16) or
            ((buf[off + 2].toLong() and 0xff) shl 8) or
            (buf[off + 3].toLong() and 0xff)

    private fun put32(buf: ByteArray, off: Int, v: Long) {
        buf[off] = (v ushr 24).toByte()
        buf[off + 1] = (v ushr 16).toByte()
        buf[off + 2] = (v ushr 8).toByte()
        buf[off + 3] = (v and 0xff).toByte()
    }

    /** TCP checksum over pseudo-header (src+dst+proto+len) + TCP segment. */
    private fun tcpChecksum(ipAddrs: ByteArray, tcp: ByteArray): Int {
        var sum = 0L
        var i = 0
        while (i < 8) {
            sum += ((ipAddrs[i].toInt() and 0xff) shl 8) or (ipAddrs[i + 1].toInt() and 0xff)
            i += 2
        }
        sum += 6 // zero byte + protocol
        sum += tcp.size
        i = 0
        while (i + 1 < tcp.size) {
            sum += ((tcp[i].toInt() and 0xff) shl 8) or (tcp[i + 1].toInt() and 0xff)
            i += 2
        }
        if (i < tcp.size) sum += (tcp[i].toInt() and 0xff) shl 8
        while (sum ushr 16 != 0L) sum = (sum and 0xffff) + (sum ushr 16)
        return (sum.inv() and 0xffff).toInt()
    }
}
