package com.brawldns.app

import java.net.URL
import javax.net.ssl.HttpsURLConnection

/**
 * Minimal DNS-over-HTTPS client (RFC 8484, Agent B3) using only the JDK -
 * no third-party dependency (same "no heavy deps" spirit as Nebulo/Intra,
 * implemented here from scratch for BrawlDNS).
 *
 * The query payload is forwarded verbatim (application/dns-message) and the
 * answer payload is returned verbatim. Traffic to the DoH endpoint is NOT
 * routed into our tun: the tunnel only routes the local DNS address
 * (10.0.0.1/32) and [java.net.VpnService] allowBypass keeps everything else
 * on the underlying network, so there is no routing loop.
 */
object DohClient {

    fun query(dohUrl: String, dnsPayload: ByteArray, timeoutMs: Int = 5000): ByteArray? {
        var conn: HttpsURLConnection? = null
        return try {
            conn = (URL(dohUrl).openConnection() as HttpsURLConnection).apply {
                requestMethod = "POST"
                connectTimeout = timeoutMs
                readTimeout = timeoutMs
                doOutput = true
                setRequestProperty("Content-Type", "application/dns-message")
                setRequestProperty("Accept", "application/dns-message")
                setFixedLengthStreamingMode(dnsPayload.size)
            }
            conn.outputStream.use { it.write(dnsPayload) }
            if (conn.responseCode != HttpsURLConnection.HTTP_OK) {
                null
            } else {
                conn.inputStream.use { it.readBytes() }
            }
        } catch (e: Exception) {
            null
        } finally {
            conn?.disconnect()
        }
    }
}
