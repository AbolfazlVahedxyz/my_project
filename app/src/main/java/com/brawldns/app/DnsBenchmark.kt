package com.brawldns.app

import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.Inet4Address
import java.net.InetSocketAddress
import java.util.Random

/**
 * One-shot UDP DNS latency probe used by the "benchmark all servers" button
 * (Agent E: Nebulo/Intra ship a DNS speed test). Returns round-trip ms or
 * null when the server does not answer in time.
 */
object DnsBenchmark {

    fun pingUdp(ip: String, timeoutMs: Int = 2500): Long? {
        val id = Random().nextInt(65536)
        val query = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_A, id)
        val socket = DatagramSocket()
        return try {
            socket.soTimeout = timeoutMs
            val addr = InetSocketAddress(Inet4Address.getByName(ip), 53)
            val start = System.nanoTime()
            socket.send(DatagramPacket(query, query.size, addr))
            val buf = ByteArray(2048)
            val resp = DatagramPacket(buf, buf.size)
            socket.receive(resp)
            val elapsedMs = (System.nanoTime() - start) / 1_000_000
            val data = buf.copyOf(resp.length)
            if (resp.length < 12 || DnsPacket.messageId(data) != id) null
            // v25: an ISP-hijacked resolver can answer instantly with
            // SERVFAIL — that does not count as a live resolver.
            else if ((data[3].toInt() and 0x0F) != 0) null else elapsedMs
        } catch (e: Exception) {
            null
        } finally {
            socket.close()
        }
    }

    /**
     * v25: DoH latency probe (same example.com question over HTTPS). Used
     * when UDP/53 yields nothing — e.g. networks where port 53 is
     * hijacked but 443 to the preset's DoH endpoint still answers.
     */
    fun dohPing(dohUrl: String, timeoutMs: Int = 2000): Long? {
        val id = Random().nextInt(65536)
        val query = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_A, id)
        val start = System.nanoTime()
        val resp = DohClient.query(dohUrl, query, timeoutMs) ?: return null
        if (resp.size < 12 || DnsPacket.messageId(resp) != id) return null
        if ((resp[3].toInt() and 0x0F) != 0) return null
        return (System.nanoTime() - start) / 1_000_000
    }

    /**
     * v13: probe primary + secondary in parallel, return the fastest RTT.
     * Inside Iran one of the pair is often throttled/blocked per-operator,
     * so racing both (Nebulo/Intra-style) picks the live one instantly
     * instead of waiting out a full timeout on the dead address.
     */
    fun pingBestOf(vararg ips: String?, timeoutMs: Int = 1500): Long? {
        val targets = ips.filterNotNull().filter { it.isNotBlank() }.distinct()
        if (targets.isEmpty()) return null
        if (targets.size == 1) return pingUdp(targets[0], timeoutMs)
        val results = java.util.concurrent.CopyOnWriteArrayList<Long>()
        val threads = targets.map { ip ->
            Thread { pingUdp(ip, timeoutMs)?.let { results.add(it) } }.apply { isDaemon = true }
        }
        threads.forEach { it.start() }
        threads.forEach { it.join(timeoutMs + 300L) }
        return results.minOrNull()
    }
}
