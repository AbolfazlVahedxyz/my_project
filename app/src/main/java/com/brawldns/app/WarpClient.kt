package com.brawldns.app

import android.content.Context
import android.os.Build
import com.wireguard.crypto.Key
import com.wireguard.crypto.KeyPair
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone

/**
 * v18: built-in Cloudflare WARP (WireGuard) client — the same public
 * registration protocol the open-source `wgcf` tool and the official
 * 1.1.1.1 app use:
 *
 *  1. generate/reuse a Curve25519 keypair (stored locally, never uploaded —
 *     only the PUBLIC key is sent in the register request),
 *  2. POST /reg to create a WARP device for that public key,
 *  3. GET the device config (our tunnel IPs + peer public key + endpoint),
 *  4. build a standard WireGuard profile and hand it to GoBackend.
 *
 * The pure builders/parsers below mirror wgcf behavior exactly (endpoint
 * selection, register payload fields, MTU 1280, profile template) and are
 * unit-tested on the JVM. Any failure here makes the service fall back to
 * the v17 direct/relay path — the game never hard-breaks because of WARP.
 */
object WarpClient {

    const val API_BASE = "https://api.cloudflareclient.com"
    const val API_VERSION = "v0a5641"
    const val USER_AGENT = "1.1.1.1/6.38.9-5641 (Android 16.0.0)"
    const val CLIENT_VERSION = "a-6.38.9-5641"
    const val DEFAULT_PORT = 2408
    const val MTU = 1280
    const val KEEPALIVE_SEC = 25
    val DEFAULT_DNS = listOf("1.1.1.1", "1.0.0.1")

    class WarpException(message: String, val httpCode: Int = -1) : Exception(message)

    data class Endpoint(
        val host: String? = null,
        val v4: String = "",
        val v6: String = "",
        val ports: List<Int> = emptyList()
    )

    data class DeviceConfig(
        val v4: String,
        val v6: String,
        val peerPublicKey: String,
        val endpoint: Endpoint
    )

    data class Account(
        val deviceId: String,
        val token: String,
        val config: DeviceConfig?
    )

    data class Resolved(
        val privateKeyB64: String,
        val config: DeviceConfig
    )

    // ------------------------------------------------------------ pure logic

    /** RFC3339 timestamp for the register `tos` field (UTC, millis). */
    fun nowTosTimestamp(nowMs: Long = System.currentTimeMillis()): String {
        val fmt = SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSS'Z'", Locale.US)
        fmt.timeZone = TimeZone.getTimeZone("UTC")
        return fmt.format(Date(nowMs))
    }

    /** Device model label sent at registration; never empty, capped length. */
    fun deviceModel(manufacturer: String?, model: String?): String {
        val joined = listOfNotNull(manufacturer?.trim()?.takeIf { it.isNotEmpty() },
            model?.trim()?.takeIf { it.isNotEmpty() }).joinToString(" ")
        return (joined.ifEmpty { "Android" }).take(48)
    }

    /** Register request body — field-for-field the wgcf/official-app payload. */
    fun buildRegisterBody(publicKeyB64: String, model: String, tos: String): String {
        val body = JSONObject()
        body.put("fcm_token", "")
        body.put("install_id", "")
        body.put("key", publicKeyB64)
        body.put("locale", "en_US")
        body.put("model", model)
        body.put("tos", tos)
        body.put("serial_number", "")
        body.put("os_version", "16.0.0")
        body.put("key_type", "curve25519")
        body.put("tunnel_type", "wireguard")
        return body.toString()
    }

    fun parseRegisterResponse(json: String): Account {
        val root = JSONObject(json)
        val deviceId = root.optString("id", "")
        val token = root.optString("token", "")
        if (deviceId.isEmpty() || token.isEmpty()) {
            throw WarpException("register response missing id/token")
        }
        return Account(deviceId, token, parseConfigObject(root))
    }

    fun parseDeviceResponse(json: String): DeviceConfig =
        parseConfigObject(JSONObject(json))
            ?: throw WarpException("device response missing config/peers")

    private fun parseConfigObject(root: JSONObject): DeviceConfig? {
        val config = root.optJSONObject("config") ?: return null
        val addresses = config.optJSONObject("interface")?.optJSONObject("addresses")
        val v4 = addresses?.optString("v4", "") ?: ""
        val v6 = addresses?.optString("v6", "") ?: ""
        val peers = config.optJSONArray("peers") ?: return null
        if (peers.length() == 0) return null
        val peer = peers.optJSONObject(0) ?: return null
        val peerKey = peer.optString("public_key", "")
        if (peerKey.isEmpty()) return null
        val epObj = peer.optJSONObject("endpoint")
        val ports = ArrayList<Int>()
        val portsArr = epObj?.optJSONArray("ports")
        if (portsArr != null) {
            for (i in 0 until portsArr.length()) ports.add(portsArr.optInt(i))
        }
        val endpoint = Endpoint(
            host = epObj?.optString("host", null)?.takeIf { it.isNotEmpty() },
            v4 = epObj?.optString("v4", "") ?: "",
            v6 = epObj?.optString("v6", "") ?: "",
            ports = ports
        )
        return DeviceConfig(v4, v6, peerKey, endpoint)
    }

    /**
     * Endpoint string for the WireGuard profile — mirrors wgcf's
     * WireGuardEndpoint test-for-test:
     *  - explicit `host` wins verbatim;
     *  - else v4 (or v6), stripping any placeholder ":port" already attached;
     *  - port = ports[0], default 2408; IPv6 literals get brackets.
     */
    fun wireGuardEndpoint(ep: Endpoint): String {
        ep.host?.takeIf { it.isNotEmpty() }?.let { return it }
        var host = ep.v4.ifEmpty { ep.v6 }
        if (host.isEmpty()) throw WarpException("device response has no WireGuard endpoint")
        // Strip an attached placeholder port ("198.51.100.4:0", "[2001:db8::4]:0").
        host = when {
            host.startsWith("[") -> host.substringBefore("]:") + if (host.contains("]:")) "]" else ""
            host.count { it == ':' } == 1 -> host.substringBefore(':')
            else -> host
        }
        val port = ep.ports.firstOrNull() ?: DEFAULT_PORT
        return when {
            host.startsWith("[") -> "$host:$port"
            host.contains(':') -> "[$host]:$port"
            else -> "$host:$port"
        }
    }

    /** wgcf-compatible WireGuard profile text (MTU 1280, full-tunnel AllowedIPs). */
    fun buildProfileText(
        privateKeyB64: String,
        cfg: DeviceConfig,
        dnsServers: List<String> = DEFAULT_DNS,
        keepaliveSec: Int = KEEPALIVE_SEC
    ): String {
        val addresses = listOf(cfg.v4, cfg.v6).filter { it.isNotEmpty() }
        require(addresses.isNotEmpty()) { "WARP config has no interface addresses" }
        val addrPart = addresses.joinToString(", ") { addr ->
            // IPv6 addresses in the API response are bare; wgcf appends /128.
            if (addr.contains(':')) "$addr/128" else "$addr/32"
        }
        val dnsPart = dnsServers.filter { it.isNotEmpty() }
            .ifEmpty { DEFAULT_DNS }.joinToString(", ")
        return buildString {
            append("[Interface]\n")
            append("PrivateKey = ").append(privateKeyB64).append('\n')
            append("Address = ").append(addrPart).append('\n')
            append("DNS = ").append(dnsPart).append('\n')
            append("MTU = ").append(MTU).append('\n')
            append("[Peer]\n")
            append("PublicKey = ").append(cfg.peerPublicKey).append('\n')
            append("AllowedIPs = 0.0.0.0/0, ::/0\n")
            append("Endpoint = ").append(wireGuardEndpoint(cfg.endpoint)).append('\n')
            if (keepaliveSec > 0) append("PersistentKeepalive = ").append(keepaliveSec).append('\n')
        }
    }

    // ------------------------------------------------------------- network

    private fun baseHeaders(conn: HttpURLConnection, token: String?) {
        conn.setRequestProperty("User-Agent", USER_AGENT)
        conn.setRequestProperty("CF-Client-Version", CLIENT_VERSION)
        conn.setRequestProperty("Connection", "Keep-Alive")
        if (!token.isNullOrEmpty()) {
            conn.setRequestProperty("Authorization", "Bearer $token")
        }
        conn.connectTimeout = 10_000
        conn.readTimeout = 15_000
    }

    private fun readBody(conn: HttpURLConnection): String {
        val stream = if (conn.responseCode in 200..299) conn.inputStream else conn.errorStream
        return stream?.bufferedReader()?.use { it.readText() } ?: ""
    }

    /** POST /reg — creates a new WARP device for [publicKeyB64]. */
    fun register(publicKeyB64: String, model: String): Account {
        val url = URL("$API_BASE/$API_VERSION/reg")
        val conn = url.openConnection() as HttpURLConnection
        try {
            conn.requestMethod = "POST"
            conn.doOutput = true
            baseHeaders(conn, null)
            conn.setRequestProperty("Content-Type", "application/json; charset=utf-8")
            conn.setRequestProperty("Accept", "application/json")
            val body = buildRegisterBody(publicKeyB64, model, nowTosTimestamp())
            conn.outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
            val text = readBody(conn)
            if (conn.responseCode !in 200..299) {
                throw WarpException("register http ${conn.responseCode}: ${text.take(160)}", conn.responseCode)
            }
            return parseRegisterResponse(text)
        } finally {
            conn.disconnect()
        }
    }

    /** GET /reg/{deviceId} — current WireGuard config for a registered device. */
    fun fetchDeviceConfig(deviceId: String, token: String): DeviceConfig {
        val url = URL("$API_BASE/$API_VERSION/reg/$deviceId")
        val conn = url.openConnection() as HttpURLConnection
        try {
            conn.requestMethod = "GET"
            baseHeaders(conn, token)
            conn.setRequestProperty("Accept", "application/json")
            val text = readBody(conn)
            if (conn.responseCode !in 200..299) {
                throw WarpException("fetch device http ${conn.responseCode}: ${text.take(160)}", conn.responseCode)
            }
            return parseDeviceResponse(text)
        } finally {
            conn.disconnect()
        }
    }

    /**
     * Ensure a usable (privateKey, DeviceConfig) pair:
     * reuse the stored device when the API still knows it, otherwise
     * (re)register with the stored keypair — the private key never leaves
     * the device, only its derived public key is sent.
     */
    fun resolve(ctx: Context): Resolved {
        var priv = Prefs.getWarpPrivateKey(ctx)
        if (priv.isBlank()) {
            priv = KeyPair().privateKey.toBase64()
            Prefs.setWarpPrivateKey(ctx, priv)
        }
        val pub = KeyPair(Key.fromBase64(priv)).publicKey.toBase64()

        val deviceId = Prefs.getWarpDeviceId(ctx)
        val token = Prefs.getWarpToken(ctx)
        if (deviceId.isNotBlank() && token.isNotBlank()) {
            try {
                return Resolved(priv, fetchDeviceConfig(deviceId, token))
            } catch (e: WarpException) {
                // Stale device (deleted/expired server-side): register afresh
                // with the same key below. Real network errors propagate.
                if (e.httpCode != 404 && e.httpCode != 401 && e.httpCode != 403) throw e
            }
        }

        val account = register(pub, deviceModel(Build.MANUFACTURER, Build.MODEL))
        Prefs.setWarpDeviceId(ctx, account.deviceId)
        Prefs.setWarpToken(ctx, account.token)
        val cfg = account.config ?: fetchDeviceConfig(account.deviceId, account.token)
        return Resolved(priv, cfg)
    }
}
