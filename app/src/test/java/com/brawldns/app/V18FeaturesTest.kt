package com.brawldns.app

import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

/**
 * v18: built-in WARP (WireGuard) client logic. Mirrors the reference
 * behavior of the open-source wgcf tool test-for-test (register payload
 * fields, endpoint selection) plus CF API response parsing and profile
 * generation. Pure JVM — no Android framework calls.
 */
class V18FeaturesTest {

    // ------------------------------------------------------------ register body

    @Test
    fun registerBodyMatchesWgcfPayload() {
        val body = JSONObject(
            WarpClient.buildRegisterBody("public-key", "PC", "tos-time")
        )
        assertEquals("public-key", body.getString("key"))
        assertEquals("", body.getString("install_id"))
        assertEquals("", body.getString("fcm_token"))
        assertEquals("tos-time", body.getString("tos"))
        assertEquals("PC", body.getString("model"))
        assertEquals("", body.getString("serial_number"))
        assertEquals("16.0.0", body.getString("os_version"))
        assertEquals("curve25519", body.getString("key_type"))
        assertEquals("wireguard", body.getString("tunnel_type"))
        assertEquals("en_US", body.getString("locale"))
    }

    @Test
    fun tosTimestampIsRfc3339Utc() {
        val ts = WarpClient.nowTosTimestamp(0L)
        assertEquals("1970-01-01T00:00:00.000Z", ts)
        val now = WarpClient.nowTosTimestamp(1_700_000_000_123L)
        assertTrue(now.matches(Regex("""\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z""")))
    }

    @Test
    fun deviceModelJoinsAndFallsBack() {
        assertEquals("Google Pixel 8", WarpClient.deviceModel("Google", "Pixel 8"))
        assertEquals("Android", WarpClient.deviceModel(null, null))
        assertEquals("Android", WarpClient.deviceModel(" ", ""))
        assertEquals(48, WarpClient.deviceModel("A".repeat(60), "B".repeat(60)).length)
    }

    // ------------------------------------------------------- endpoint selection

    @Test
    fun endpointIpv4UsesFirstPort() {
        val ep = WarpClient.Endpoint(v4 = "192.0.2.10", ports = listOf(2408, 500))
        assertEquals("192.0.2.10:2408", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointIpv6GetsBrackets() {
        val ep = WarpClient.Endpoint(v6 = "2001:db8::1", ports = listOf(500))
        assertEquals("[2001:db8::1]:500", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointStripsPlaceholderPortV4() {
        val ep = WarpClient.Endpoint(v4 = "198.51.100.4:0", ports = listOf(2408, 500))
        assertEquals("198.51.100.4:2408", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointStripsPlaceholderPortV6() {
        val ep = WarpClient.Endpoint(v6 = "[2001:db8::4]:0", ports = listOf(2408, 500))
        assertEquals("[2001:db8::4]:2408", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointDefaultPort2408() {
        val ep = WarpClient.Endpoint(v4 = "192.0.2.10")
        assertEquals("192.0.2.10:2408", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointHostWinsVerbatim() {
        val ep = WarpClient.Endpoint(
            host = "engage.cloudflareclient.com:2408",
            v4 = "192.0.2.10", ports = listOf(500)
        )
        assertEquals("engage.cloudflareclient.com:2408", WarpClient.wireGuardEndpoint(ep))
    }

    @Test
    fun endpointEmptyThrows() {
        try {
            WarpClient.wireGuardEndpoint(WarpClient.Endpoint())
            fail("expected WarpException for empty endpoint")
        } catch (e: WarpClient.WarpException) {
            // expected
        }
    }

    // ------------------------------------------------------------- CF responses

    private val sampleConfigJson = """
        {
          "client_id": "00000000-0000-0000-0000-000000000000",
          "interface": {"addresses": {"v4": "172.16.0.2", "v6": "fd01::2"}},
          "peers": [{
            "public_key": "bmXOC+F1FxEMF9dyiK2H5/1SUt4Wmeu5cargeMJcXM="
          }],
          "services": {}
        }
    """.trimIndent()

    private fun sampleDeviceJson(): String = """
        {
          "id": "device-123",
          "token": "token-abc",
          "config": {
            "client_id": "x",
            "interface": {"addresses": {"v4": "172.16.0.2", "v6": "fd01::2"}},
            "peers": [{
              "public_key": "bmXOC+F1FxEMF9dyiK2H5/1SUt4Wmeu5cargeMJcXM=",
              "endpoint": {"host": "", "v4": "162.159.193.5", "v6": "2606:4700:d0::a29f:c005", "ports": [2408, 500]}
            }],
            "services": {"http_proxy": null}
          }
        }
    """.trimIndent()

    @Test
    fun parseRegisterResponseReadsIdTokenConfig() {
        val account = WarpClient.parseRegisterResponse(sampleDeviceJson())
        assertEquals("device-123", account.deviceId)
        assertEquals("token-abc", account.token)
        val cfg = account.config
        assertEquals("172.16.0.2", cfg?.v4)
        assertEquals("fd01::2", cfg?.v6)
        assertEquals("bmXOC+F1FxEMF9dyiK2H5/1SUt4Wmeu5cargeMJcXM=", cfg?.peerPublicKey)
        assertEquals(listOf(2408, 500), cfg?.endpoint?.ports)
        assertEquals("162.159.193.5:2408", cfg?.let { WarpClient.wireGuardEndpoint(it.endpoint) })
    }

    @Test
    fun parseDeviceResponseReadsConfig() {
        val cfg = WarpClient.parseDeviceResponse(sampleDeviceJson())
        assertEquals("172.16.0.2", cfg.v4)
        assertEquals("fd01::2", cfg.v6)
        assertEquals("162.159.193.5:2408", WarpClient.wireGuardEndpoint(cfg.endpoint))
    }

    @Test
    fun parseRegisterResponseWithoutConfigIsNullConfig() {
        val account = WarpClient.parseRegisterResponse(
            """{"id":"d1","token":"t1"}"""
        )
        assertEquals("d1", account.deviceId)
        assertEquals("t1", account.token)
        assertEquals(null, account.config)
    }

    @Test
    fun parseRegisterResponseRejectsMissingToken() {
        try {
            WarpClient.parseRegisterResponse("""{"id":"d1"}""")
            fail("expected WarpException when token is missing")
        } catch (e: WarpClient.WarpException) {
            // expected
        }
    }

    // ------------------------------------------------------------- profile text

    private fun sampleConfig() = WarpClient.DeviceConfig(
        v4 = "172.16.0.2",
        v6 = "fd01::2",
        peerPublicKey = "bmXOC+F1FxEMF9dyiK2H5/1SUt4Wmeu5cargeMJcXM=",
        endpoint = WarpClient.Endpoint(v4 = "162.159.193.5", ports = listOf(2408))
    )

    @Test
    fun profileTextMatchesWgcfTemplate() {
        val text = WarpClient.buildProfileText("cHJpdmF0ZS1rZXk=", sampleConfig())
        assertTrue(text.contains("[Interface]"))
        assertTrue(text.contains("PrivateKey = cHJpdmF0ZS1rZXk="))
        assertTrue(text.contains("Address = 172.16.0.2/32, fd01::2/128"))
        assertTrue(text.contains("DNS = 1.1.1.1, 1.0.0.1"))
        assertTrue(text.contains("MTU = 1280"))
        assertTrue(text.contains("[Peer]"))
        assertTrue(text.contains("PublicKey = bmXOC+F1FxEMF9dyiK2H5/1SUt4Wmeu5cargeMJcXM="))
        assertTrue(text.contains("AllowedIPs = 0.0.0.0/0, ::/0"))
        assertTrue(text.contains("Endpoint = 162.159.193.5:2408"))
        assertTrue(text.contains("PersistentKeepalive = 25"))
    }

    @Test
    fun profileTextV4OnlyAddress() {
        val cfg = sampleConfig().copy(v6 = "")
        val text = WarpClient.buildProfileText("cHJpdmF0ZS1rZXk=", cfg)
        assertTrue(text.contains("Address = 172.16.0.2/32\n"))
    }

    @Test
    fun profileTextKeepaliveOmittedWhenZero() {
        val text = WarpClient.buildProfileText("cHJpdmF0ZS1rZXk=", sampleConfig(), keepaliveSec = 0)
        assertTrue(!text.contains("PersistentKeepalive"))
    }

    @Test
    fun profileTextRejectsNoAddresses() {
        val cfg = sampleConfig().copy(v4 = "", v6 = "")
        try {
            WarpClient.buildProfileText("cHJpdmF0ZS1rZXk=", cfg)
            fail("expected IllegalArgumentException when no addresses")
        } catch (e: IllegalArgumentException) {
            // expected
        }
    }

    @Test
    fun profileTextCustomDns() {
        val text = WarpClient.buildProfileText(
            "cHJpdmF0ZS1rZXk=", sampleConfig(),
            dnsServers = listOf("9.9.9.9")
        )
        assertTrue(text.contains("DNS = 9.9.9.9\n"))
    }

    // --------------------------------------------------------------- constants

    @Test
    fun apiConstantsMatchOfficialApp() {
        assertEquals("v0a5641", WarpClient.API_VERSION)
        assertEquals("https://api.cloudflareclient.com", WarpClient.API_BASE)
        assertEquals(2408, WarpClient.DEFAULT_PORT)
        assertEquals(1280, WarpClient.MTU)
    }
}
