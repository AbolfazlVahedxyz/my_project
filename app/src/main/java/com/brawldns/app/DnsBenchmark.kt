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
            if (resp.length < 12 || DnsPacket.messageId(data) != id) null else elapsedMs
        } catch (e: Exception) {
            null
        } finally {
            socket.close()
        }
    }
}
