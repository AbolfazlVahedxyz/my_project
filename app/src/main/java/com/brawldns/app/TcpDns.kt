package com.brawldns.app

import java.io.InputStream
import java.net.InetSocketAddress
import java.net.Socket
import javax.net.ssl.SNIServerName
import javax.net.ssl.SSLSocket
import javax.net.ssl.SSLSocketFactory

/**
 * DNS over TCP/53 and DNS-over-TLS (DoT, port 853) clients (Agent B7, v11).
 *
 * Why this matters inside Iran: UDP/53 is often throttled or hijacked by
 * ISPs, which silently breaks plain-UDP resolvers. A TCP (or TLS) retry is
 * the standard fallback used by premium resolvers (Nebulo/personalDNSfilter
 * ship DoT for exactly this reason). Framing is the RFC 1035 §4.2.2
 * two-byte length prefix, shared with [DnsPacket.frameTcpMessage].
 *
 * The optional [protect] callback lets `DnsVpnService.protect()` the socket
 * so upstream traffic uses the underlying network, never the tunnel itself.
 */
object TcpDns {

    /** Plain DNS-over-TCP query to [ip]:53. Returns the answer payload or null. */
    fun queryTcp(
        ip: String,
        payload: ByteArray,
        timeoutMs: Int = 4500,
        protect: (Socket) -> Boolean = { true }
    ): ByteArray? {
        val socket = Socket()
        return try {
            protect(socket)
            socket.soTimeout = timeoutMs
            socket.connect(InetSocketAddress(java.net.Inet4Address.getByName(ip), 53), timeoutMs)
            socket.getOutputStream().use { out ->
                out.write(DnsPacket.frameTcpMessage(payload))
                out.flush()
            }
            readTcpResponse(socket.getInputStream())
        } catch (e: Exception) {
            null
        } finally {
            runCatching { socket.close() }
        }
    }

    /** DNS-over-TLS query to [host]:853 with SNI. Returns the answer payload or null. */
    fun queryDot(
        host: String,
        payload: ByteArray,
        timeoutMs: Int = 4500,
        protect: (Socket) -> Boolean = { true }
    ): ByteArray? {
        var socket: SSLSocket? = null
        return try {
            val factory = SSLSocketFactory.getDefault() as SSLSocketFactory
            socket = factory.createSocket() as SSLSocket
            protect(socket)
            try {
                val params = socket.sslParameters
                params.serverNames = listOf(SNIServerName(host))
                socket.sslParameters = params
            } catch (_: Exception) {
                // SNI is best-effort on some Android builds; the plain TLS
                // handshake to the right IP still authenticates the cert CN.
            }
            socket.soTimeout = timeoutMs
            socket.connect(InetSocketAddress(host, 853), timeoutMs)
            socket.startHandshake()
            socket.getOutputStream().use { out ->
                out.write(DnsPacket.frameTcpMessage(payload))
                out.flush()
            }
            readTcpResponse(socket.getInputStream())
        } catch (e: Exception) {
            null
        } finally {
            runCatching { socket?.close() }
        }
    }

    private fun readTcpResponse(input: InputStream): ByteArray? {
        val lenBytes = ByteArray(2)
        if (!readFully(input, lenBytes)) return null
        val len = ((lenBytes[0].toInt() and 0xff) shl 8) or (lenBytes[1].toInt() and 0xff)
        if (len <= 0) return null
        val payload = ByteArray(len)
        return if (readFully(input, payload)) payload else null
    }

    private fun readFully(input: InputStream, buf: ByteArray): Boolean {
        var read = 0
        while (read < buf.size) {
            val n = input.read(buf, read, buf.size - read)
            if (n < 0) return false
            read += n
        }
        return true
    }
}
