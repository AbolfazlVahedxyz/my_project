package com.brawldns.app

import java.io.BufferedReader
import java.io.InputStreamReader
import java.net.HttpURLConnection
import java.net.URL
import java.util.Locale

/**
 * v15: where does this device's traffic actually exit? One HTTPS GET to
 * Cloudflare's trace endpoint returns the public IP, country and colo
 * (airport code of the nearest Cloudflare edge). A colo far from EU/ME
 * (e.g. US east coast) is strong evidence that the in-game lag is an ISP
 * routing detour that no DNS setting can fix — the lag doctor uses it.
 *
 * Privacy: the result (our own public IP seen by Cloudflare) is kept in
 * memory + the local session file only, and only shown in the shareable
 * report the user explicitly sends.
 */
object EgressInfo {

    data class Egress(val ip: String, val loc: String, val colo: String)

    private val TRACE_URLS = listOf(
        "https://www.cloudflare.com/cdn-cgi/trace",
        "https://1.1.1.1/cdn-cgi/trace"
    )

    /**
     * Airport codes close enough to EU/ME game regions that routing via
     * them is normal. Anything else known is "far". Null = unknown colo.
     */
    private val NEAR_COLOS = setOf(
        // Europe
        "FRA", "AMS", "BRU", "CDG", "LHR", "MAN", "MAD", "BCN", "FCO", "MXP",
        "LIN", "VIE", "ZRH", "GVA", "PRG", "WAW", "BUD", "OTP", "SOF", "ATH",
        "CPH", "ARN", "OSL", "HEL", "DUB", "EDI", "LIS", "TLN",
        // Middle East / North Africa
        "IST", "SAW", "ESB", "DXB", "AUH", "SHJ", "DOH", "RUH", "JED", "DMM",
        "MCT", "BAH", "KWI", "AMM", "TLV", "BEY", "CAI"
    )

    fun isNearColo(colo: String?): Boolean? {
        val c = colo?.trim()?.uppercase(Locale.US).orEmpty()
        if (c.length != 3) return null
        return c in NEAR_COLOS
    }

    /** Parse a /cdn-cgi/trace body ("key=value" lines). Pure — unit-tested. */
    fun parseTrace(body: String): Egress? {
        var ip = ""
        var loc = ""
        var colo = ""
        for (line in body.lineSequence()) {
            val eq = line.indexOf('=')
            if (eq <= 0) continue
            val key = line.substring(0, eq).trim()
            val value = line.substring(eq + 1).trim()
            when (key) {
                "ip" -> ip = value
                "loc" -> loc = value.uppercase(Locale.US)
                "colo" -> colo = value.uppercase(Locale.US)
            }
        }
        if (ip.isEmpty()) return null
        return Egress(ip, loc, colo)
    }

    fun fetch(timeoutMs: Int = 4000): Egress? {
        for (url in TRACE_URLS) {
            val got = fetchOne(url, timeoutMs)
            if (got != null) return got
        }
        return null
    }

    private fun fetchOne(url: String, timeoutMs: Int): Egress? {
        var conn: HttpURLConnection? = null
        return try {
            conn = (URL(url).openConnection() as HttpURLConnection).apply {
                connectTimeout = timeoutMs
                readTimeout = timeoutMs
                instanceFollowRedirects = true
                setRequestProperty("User-Agent", "BrawlDNS/15")
            }
            if (conn.responseCode !in 200..299) return null
            val body = BufferedReader(InputStreamReader(conn.inputStream)).use { r ->
                val sb = StringBuilder()
                var line: String?
                while (r.readLine().also { line = it } != null) {
                    sb.append(line).append('\n')
                    if (sb.length > 8192) break
                }
                sb.toString()
            }
            parseTrace(body)
        } catch (e: Exception) {
            null
        } finally {
            conn?.disconnect()
        }
    }
}
