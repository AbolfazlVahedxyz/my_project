package com.brawldns.app

/**
 * Pure IPv4/UDP/DNS packet helpers used by [DnsVpnService].
 *
 * Deliberately free of Android dependencies so the logic can be covered by
 * fast JVM unit tests (app/src/test/java/com/brawldns/app/DnsPacketTest.kt)
 * and run in CI without an emulator.
 *
 * v10 additions (Agent B): question parsing (domain + qtype for the query
 * log and the filter engine), building standard queries (for the speed
 * benchmark), and building blocked/filtered answers locally.
 */
object DnsPacket {

    const val TYPE_A = 1
    const val TYPE_AAAA = 28
    const val CLASS_IN = 1

    data class ParsedQuery(
        val clientIp: ByteArray,
        val clientPort: Int,
        val serverIp: ByteArray,
        val payload: ByteArray
    )

    data class Question(
        val name: String,
        val qtype: Int,
        val qclass: Int,
        /** Offset just past the question section in the DNS payload. */
        val endOffset: Int
    )

    /** True if [p] is an IPv4/UDP packet addressed to port 53 (DNS). */
    fun isDnsUdpQuery(p: ByteArray): Boolean {
        if (p.size < 28) return false
        if ((p[0].toInt() ushr 4) != 4) return false                  // IPv4 only
        if ((p[9].toInt() and 0xff) != 17) return false                // protocol = UDP
        val destPort = ((p[22].toInt() and 0xff) shl 8) or (p[23].toInt() and 0xff)
        return destPort == 53
    }

    /** Extract client address/port, queried server IP and DNS payload, or null if not a DNS query. */
    fun parseQuery(p: ByteArray): ParsedQuery? {
        if (!isDnsUdpQuery(p)) return null
        val clientIp = p.copyOfRange(12, 16)
        val clientPort = ((p[20].toInt() and 0xff) shl 8) or (p[21].toInt() and 0xff)
        val serverIp = p.copyOfRange(16, 20)
        val udpLen = ((p[24].toInt() and 0xff) shl 8) or (p[25].toInt() and 0xff)
        var payloadLen = udpLen - 8
        if (payloadLen < 0 || 28 + payloadLen > p.size) payloadLen = p.size - 28
        if (payloadLen <= 0) return null
        return ParsedQuery(clientIp, clientPort, serverIp, p.copyOfRange(28, 28 + payloadLen))
    }

    /** Parse the (single) question section of a DNS query payload. */
    fun parseQuestion(payload: ByteArray): Question? {
        if (payload.size < 12) return null
        val labels = ArrayList<String>()
        var offset = 12
        while (true) {
            if (offset >= payload.size) return null
            val len = payload[offset].toInt() and 0xff
            if (len == 0) {
                offset += 1
                break
            }
            if (len and 0xC0 != 0) return null // compression pointer in a question: don't guess
            offset += 1
            if (offset + len > payload.size) return null
            labels.add(String(payload, offset, len, Charsets.US_ASCII))
            offset += len
        }
        if (offset + 4 > payload.size) return null
        val qtype = ((payload[offset].toInt() and 0xff) shl 8) or (payload[offset + 1].toInt() and 0xff)
        val qclass = ((payload[offset + 2].toInt() and 0xff) shl 8) or (payload[offset + 3].toInt() and 0xff)
        return Question(labels.joinToString("."), qtype, qclass, offset + 4)
    }

    /** Transaction ID of a DNS message, or null when malformed. */
    fun messageId(payload: ByteArray): Int? {
        if (payload.size < 12) return null
        return ((payload[0].toInt() and 0xff) shl 8) or (payload[1].toInt() and 0xff)
    }

    /** Build a standard recursive query (RD=1, one question) - used by benchmarks and DoH. */
    fun buildQuery(name: String, qtype: Int, id: Int): ByteArray {
        val out = java.io.ByteArrayOutputStream()
        out.write((id ushr 8) and 0xff)
        out.write(id and 0xff)
        out.write(0x01) // flags: RD
        out.write(0x00)
        out.write(0x00); out.write(0x01) // QDCOUNT
        out.write(0x00); out.write(0x00) // ANCOUNT
        out.write(0x00); out.write(0x00) // NSCOUNT
        out.write(0x00); out.write(0x00) // ARCOUNT
        for (label in name.trimEnd('.').split('.')) {
            if (label.isEmpty()) continue
            val bytes = label.toByteArray(Charsets.US_ASCII)
            require(bytes.size in 1..63) { "bad DNS label: $label" }
            out.write(bytes.size)
            out.write(bytes, 0, bytes.size)
        }
        out.write(0x00)
        out.write((qtype ushr 8) and 0xff); out.write(qtype and 0xff)
        out.write(0x00); out.write(0x01) // IN
        return out.toByteArray()
    }

    /**
     * Build a local answer for a filtered domain (Agent B4):
     * - A     -> 0.0.0.0 (like personalDNSfilter returning the loopback/unspecified address)
     * - AAAA  -> :: (all-zero IPv6)
     * - other -> NXDOMAIN
     * Returns null when the payload has no parseable question.
     */
    fun buildBlockedResponse(payload: ByteArray): ByteArray? {
        val q = parseQuestion(payload) ?: return null
        val out = java.io.ByteArrayOutputStream()
        // Header: copy ID, set QR=1 RD=1 RA=1, QDCOUNT=1
        out.write(payload[0].toInt() and 0xff)
        out.write(payload[1].toInt() and 0xff)
        val isAddressQuery = q.qtype == TYPE_A || q.qtype == TYPE_AAAA
        val flags = if (isAddressQuery) 0x8180 else 0x8183 // +NXDOMAIN for non-address types
        out.write((flags ushr 8) and 0xff); out.write(flags and 0xff)
        out.write(0x00); out.write(0x01) // QDCOUNT
        out.write(0x00); out.write(if (isAddressQuery) 0x01 else 0x00) // ANCOUNT
        out.write(0x00); out.write(0x00) // NSCOUNT
        out.write(0x00); out.write(0x00) // ARCOUNT
        // Question section, verbatim
        out.write(payload, 12, q.endOffset - 12)
        if (isAddressQuery) {
            out.write(0xC0); out.write(0x0C) // name pointer to offset 12
            out.write((q.qtype ushr 8) and 0xff); out.write(q.qtype and 0xff)
            out.write(0x00); out.write(0x01) // IN
            out.write(0x00); out.write(0x00); out.write(0x00); out.write(0x3C) // TTL 60
            if (q.qtype == TYPE_A) {
                out.write(0x00); out.write(0x04) // RDLENGTH
                out.write(ByteArray(4)) // 0.0.0.0
            } else {
                out.write(0x00); out.write(0x10) // RDLENGTH 16
                out.write(ByteArray(16)) // ::
            }
        }
        return out.toByteArray()
    }

    /** Build a minimal IPv4/UDP packet carrying [payload] from src -> dst. */
    fun buildUdpPacket(
        srcIp: ByteArray,
        dstIp: ByteArray,
        srcPort: Int,
        dstPort: Int,
        payload: ByteArray
    ): ByteArray {
        val udpLen = 8 + payload.size
        val total = 20 + udpLen
        val buf = ByteArray(total)
        // IPv4 header
        buf[0] = 0x45.toByte()
        buf[1] = 0x00
        buf[2] = (total ushr 8).toByte()
        buf[3] = (total and 0xff).toByte()
        buf[4] = 0; buf[5] = 0
        buf[6] = 0x40.toByte(); buf[7] = 0
        buf[8] = 64
        buf[9] = 17
        buf[10] = 0; buf[11] = 0 // checksum (filled in below)
        System.arraycopy(srcIp, 0, buf, 12, 4)
        System.arraycopy(dstIp, 0, buf, 16, 4)
        // UDP header
        buf[20] = (srcPort ushr 8).toByte()
        buf[21] = (srcPort and 0xff).toByte()
        buf[22] = (dstPort ushr 8).toByte()
        buf[23] = (dstPort and 0xff).toByte()
        buf[24] = (udpLen ushr 8).toByte()
        buf[25] = (udpLen and 0xff).toByte()
        buf[26] = 0; buf[27] = 0 // UDP checksum = 0 (valid for IPv4)
        System.arraycopy(payload, 0, buf, 28, payload.size)
        // IP header checksum
        val cs = ipv4HeaderChecksum(buf)
        buf[10] = (cs ushr 8).toByte()
        buf[11] = (cs and 0xff).toByte()
        return buf
    }

    // ------------------------------------------------------------ IPv6 (v11)
    // Android's system resolver also asks AAAA questions over IPv6 once the
    // network advertises an IPv6 DNS server. The v10 tunnel was IPv4-only,
    // so those queries bypassed BrawlDNS entirely (a real reason users saw
    // "no effect"). These helpers parse/build IPv6 UDP DNS packets so the
    // tunnel can intercept them on fd00::1 as well.

    data class ParsedQuery6(
        /** 16-byte client IPv6 address. */
        val clientIp: ByteArray,
        val clientPort: Int,
        /** 16-byte queried server IPv6 address (our fd00::1). */
        val serverIp: ByteArray,
        val payload: ByteArray
    )

    /** True if [p] is an IPv6/UDP packet (no extension headers) to port 53. */
    fun isDnsUdp6Query(p: ByteArray): Boolean {
        if (p.size < 48) return false
        if ((p[0].toInt() ushr 4) != 6) return false
        if ((p[6].toInt() and 0xff) != 17) return false // Next Header = UDP
        val destPort = ((p[42].toInt() and 0xff) shl 8) or (p[43].toInt() and 0xff)
        return destPort == 53
    }

    fun parseQuery6(p: ByteArray): ParsedQuery6? {
        if (!isDnsUdp6Query(p)) return null
        val clientIp = p.copyOfRange(8, 24)
        val clientPort = ((p[40].toInt() and 0xff) shl 8) or (p[41].toInt() and 0xff)
        val serverIp = p.copyOfRange(24, 40)
        val udpLen = ((p[44].toInt() and 0xff) shl 8) or (p[45].toInt() and 0xff)
        var payloadLen = udpLen - 8
        if (payloadLen < 0 || 48 + payloadLen > p.size) payloadLen = p.size - 48
        if (payloadLen <= 0) return null
        return ParsedQuery6(clientIp, clientPort, serverIp, p.copyOfRange(48, 48 + payloadLen))
    }

    /** Build a minimal IPv6/UDP packet (with a real UDP checksum, mandatory on IPv6). */
    fun buildUdp6Packet(
        srcIp16: ByteArray,
        dstIp16: ByteArray,
        srcPort: Int,
        dstPort: Int,
        payload: ByteArray
    ): ByteArray {
        require(srcIp16.size == 16 && dstIp16.size == 16)
        val udpLen = 8 + payload.size
        val total = 40 + udpLen
        val buf = ByteArray(total)
        buf[0] = 0x60 // IPv6
        buf[4] = (udpLen ushr 8).toByte()
        buf[5] = (udpLen and 0xff).toByte()
        buf[6] = 17 // UDP
        buf[7] = 64 // hop limit
        System.arraycopy(srcIp16, 0, buf, 8, 16)
        System.arraycopy(dstIp16, 0, buf, 24, 16)
        buf[40] = (srcPort ushr 8).toByte()
        buf[41] = (srcPort and 0xff).toByte()
        buf[42] = (dstPort ushr 8).toByte()
        buf[43] = (dstPort and 0xff).toByte()
        buf[44] = (udpLen ushr 8).toByte()
        buf[45] = (udpLen and 0xff).toByte()
        System.arraycopy(payload, 0, buf, 48, payload.size)
        val cs = ipv6UdpChecksum(srcIp16, dstIp16, buf.copyOfRange(40, total))
        buf[46] = (cs ushr 8).toByte()
        buf[47] = (cs and 0xff).toByte()
        return buf
    }

    /** IPv6 UDP checksum over pseudo-header + UDP segment (checksum field must be 0). */
    fun ipv6UdpChecksum(srcIp16: ByteArray, dstIp16: ByteArray, udpSegment: ByteArray): Int {
        val pseudo = ByteArray(40)
        System.arraycopy(srcIp16, 0, pseudo, 0, 16)
        System.arraycopy(dstIp16, 0, pseudo, 16, 16)
        val udpLen = udpSegment.size
        pseudo[32] = (udpLen ushr 24).toByte()
        pseudo[33] = (udpLen ushr 16).toByte()
        pseudo[34] = (udpLen ushr 8).toByte()
        pseudo[35] = (udpLen and 0xff).toByte()
        pseudo[39] = 17 // next header UDP (bytes 36..38 stay zero)
        val sum = foldSum16(pseudo) + foldSum16(udpSegment)
        var folded = sum
        while (folded ushr 16 != 0L) {
            folded = (folded and 0xffff) + (folded ushr 16)
        }
        val cs = folded.inv().toInt() and 0xffff
        return if (cs == 0) 0xffff else cs
    }

    /** One's-complement sum of 16-bit big-endian words (odd trailing byte padded with 0). */
    private fun foldSum16(data: ByteArray): Long {
        var sum = 0L
        var i = 0
        while (i + 1 < data.size) {
            sum += (((data[i].toInt() and 0xff) shl 8) or (data[i + 1].toInt() and 0xff)).toLong()
            i += 2
        }
        if (i < data.size) {
            sum += ((data[i].toInt() and 0xff) shl 8).toLong()
        }
        while (sum ushr 16 != 0L) {
            sum = (sum and 0xffff) + (sum ushr 16)
        }
        return sum
    }

    // ------------------------------------------------- TCP framing (v11, B7)
    // DNS over TCP/53 and DNS-over-TLS (RFC 1035 §4.2.2, RFC 7858):
    // a two-byte big-endian length prefix in front of the DNS message.

    fun frameTcpMessage(payload: ByteArray): ByteArray {
        require(payload.size in 1..65535) { "DNS message too large for TCP framing: ${payload.size}" }
        val out = ByteArray(2 + payload.size)
        out[0] = (payload.size ushr 8).toByte()
        out[1] = (payload.size and 0xff).toByte()
        System.arraycopy(payload, 0, out, 2, payload.size)
        return out
    }

    /** Inverse of [frameTcpMessage]; exact-length only. */
    fun unframeTcpMessage(data: ByteArray): ByteArray? {
        if (data.size < 2) return null
        val len = ((data[0].toInt() and 0xff) shl 8) or (data[1].toInt() and 0xff)
        if (len <= 0 || data.size != 2 + len) return null
        return data.copyOfRange(2, data.size)
    }

    // ------------------------------------------------- answer steering (v12)

    /** Offset just past the name at [start] (labels or a compression pointer), or null if malformed. */
    private fun skipDnsName(p: ByteArray, start: Int): Int? {
        var offset = start
        var guard = 0
        while (true) {
            if (offset >= p.size || guard++ > 130) return null
            val len = p[offset].toInt() and 0xff
            if (len == 0) return offset + 1
            if (len and 0xC0 == 0xC0) {
                return if (offset + 1 < p.size) offset + 2 else null
            }
            if (len and 0xC0 != 0) return null
            offset += 1 + len
            if (offset > p.size) return null
        }
    }

    private fun u16(p: ByteArray, off: Int): Int =
        ((p[off].toInt() and 0xff) shl 8) or (p[off + 1].toInt() and 0xff)

    /**
     * All A-record IPs in the answer section (in order, max 16); empty when
     * the message is malformed or has no A answers. Used by the v12 Game
     * Boost steering to probe candidate endpoints.
     */
    fun parseAnswerIpsA(payload: ByteArray): List<ByteArray> {
        if (payload.size < 12) return emptyList()
        val qd = u16(payload, 4)
        val an = u16(payload, 6)
        var offset = 12
        repeat(qd) {
            offset = skipDnsName(payload, offset) ?: return emptyList()
            offset += 4
            if (offset > payload.size) return emptyList()
        }
        val out = ArrayList<ByteArray>()
        var i = 0
        while (i < an && out.size < 16) {
            val nameEnd = skipDnsName(payload, offset) ?: return out
            if (nameEnd + 10 > payload.size) return out
            val type = u16(payload, nameEnd)
            val rdlen = u16(payload, nameEnd + 8)
            val rdata = nameEnd + 10
            if (rdata + rdlen > payload.size) return out
            if (type == TYPE_A && rdlen == 4) {
                out.add(payload.copyOfRange(rdata, rdata + 4))
            }
            offset = rdata + rdlen
            i++
        }
        return out
    }

    /**
     * Copy of [payload] with the first A answer's address replaced by [ip]
     * (must be 4 bytes). Null when there is no A answer or [ip] is malformed.
     */
    fun patchFirstAnswerIp(payload: ByteArray, ip: ByteArray): ByteArray? {
        if (ip.size != 4 || payload.size < 12) return null
        val qd = u16(payload, 4)
        val an = u16(payload, 6)
        var offset = 12
        repeat(qd) {
            offset = skipDnsName(payload, offset) ?: return null
            offset += 4
            if (offset > payload.size) return null
        }
        var i = 0
        while (i < an) {
            val nameEnd = skipDnsName(payload, offset) ?: return null
            if (nameEnd + 10 > payload.size) return null
            val type = u16(payload, nameEnd)
            val rdlen = u16(payload, nameEnd + 8)
            val rdata = nameEnd + 10
            if (rdata + rdlen > payload.size) return null
            if (type == TYPE_A && rdlen == 4) {
                val copy = payload.copyOf()
                System.arraycopy(ip, 0, copy, rdata, 4)
                return copy
            }
            offset = rdata + rdlen
            i++
        }
        return null
    }

    /** IPv4 header checksum over the first 20 bytes of [header]. */
    fun ipv4HeaderChecksum(header: ByteArray): Int {
        var sum = 0
        var i = 0
        while (i < 20) {
            sum += ((header[i].toInt() and 0xff) shl 8) or (header[i + 1].toInt() and 0xff)
            i += 2
        }
        while (sum ushr 16 != 0) {
            sum = (sum and 0xffff) + (sum ushr 16)
        }
        return sum.inv() and 0xffff
    }
}
