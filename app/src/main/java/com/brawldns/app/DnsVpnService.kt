package com.brawldns.app

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Intent
import android.content.pm.ServiceInfo
import android.net.VpnService
import android.os.Build
import android.os.ParcelFileDescriptor
import android.system.OsConstants
import android.util.Log
import com.wireguard.android.backend.GoBackend
import com.wireguard.android.backend.Tunnel
import com.wireguard.config.Config
import com.wireguard.crypto.Key
import java.io.BufferedReader
import java.io.FileInputStream
import java.io.StringReader
import java.io.FileOutputStream
import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.Inet4Address
import java.net.InetAddress
import java.net.InetSocketAddress
import java.net.Socket
import java.util.Random
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.ExecutorService
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicInteger

/**
 * BrawlDNS v11 — gaming-optimized local DNS tunnel.
 *
 * Why v10 DNS "had no effect" on the game, and what v11 does about it:
 *  1) IPv6 bypass: v10 tunnelled IPv4 DNS only. Android also resolves AAAA
 *     over IPv6 DNS servers, completely bypassing an IPv4-only tunnel.
 *     v11 adds fd00::2/128 + route/DNS fd00::1/128 and parses IPv6 UDP.
 *  2) Wrong/slow resolver picked manually: v11 can benchmark every preset
 *     on connect and auto-pick the fastest (Prefs.isAutoBestEnabled).
 *  3) UDP/53 throttling/hijacking (common on Iranian ISPs): v11 falls back
 *     UDP -> TCP/53 -> DoH, and offers encrypted DoT (port 853) mode.
 *  4) Repeated slow lookups on every lobby join: v11 adds a TTL-aware
 *     in-memory cache (B6) plus prefetch of game/service domains on connect.
 *  5) A dead/slow resolver stayed selected forever: v11 watchdog probes the
 *     upstream every ~20s and auto-switches after repeated failures (B8).
 *
 * Honest scope (also stated in-app): DNS is consulted once at connect time.
 * After the game has the server IP, match traffic flows directly to that IP
 * and no DNS setting can change in-match routing/ping. What DNS *can* do —
 * fast reliable resolution, no hijack, no leaks, instant re-joins — is what
 * this service optimizes.
 *
 * Routing (proven on emulator since v9): tun 10.0.0.2/32 + DNS 10.0.0.1/32
 * route (+ the IPv6 mirror), allowBypass keeps everything else outside.
 */
class DnsVpnService : VpnService() {

    companion object {
        const val EXTRA_DNS = "extra_dns"
        const val EXTRA_LABEL = "extra_label"
        const val EXTRA_DOH_URL = "extra_doh_url"
        const val EXTRA_DOT_HOST = "extra_dot_host"
        const val EXTRA_SECONDARY_DNS = "extra_secondary_dns"
        const val EXTRA_PRESET_ID = "extra_preset_id"
        const val EXTRA_MODE = "extra_mode"
        const val EXTRA_FILTER = "extra_filter"
        const val EXTRA_BOOST = "extra_boost"
        const val EXTRA_BOOST_GAME = "extra_boost_game"
        const val EXTRA_WARP = "extra_warp"
        const val ACTION_STOP = "com.brawldns.app.STOP"
        private const val TAG = "BrawlDNS"
        private const val TUN_ADDR = "10.0.0.2"
        private const val DNS_ADDR = "10.0.0.1"
        private const val TUN6_ADDR = "fd00::2"
        private const val DNS6_ADDR = "fd00::1"
        private const val MTU = 1500
        private const val CHANNEL_ID = "brawldns_channel"
        private const val NOTIF_ID = 1
        private const val PROBE_INTERVAL_MS = 20_000L
        private const val PROBE_FAILURE_LIMIT = 2
        private const val LAG_PROBE_INTERVAL_MS = 3_000L
        private const val LAG_PROBE_TIMEOUT_MS = 2_000
        private const val OPT_INTERVAL_MS = 15_000L
        private const val OPT_PROBE_TIMEOUT_MS = 900
        private const val OPT_MAX_CANDIDATES = 8
        private const val OPT_HARVEST_TIMEOUT_MS = 1500
        private const val WARP_HANDSHAKE_TIMEOUT_MS = 10_000L
        private const val WARP_STATS_INTERVAL_MS = 3_000L
        private val OPT_EXTRA_RESOLVERS = listOf("1.1.1.1", "8.8.8.8")

        /** Domains resolved into the cache at connect so joins feel instant (B8 prefetch). */
        private val PREFETCH_DOMAINS = listOf(
            "supercell.com",
            "id.supercell.com",
            "play.google.com",
            "www.google.com",
            "gstatic.com",
            "googleapis.com"
        )

        /** Fallback order for the watchdog (fastest/most reliable first). */
        private val FALLBACK_ORDER = listOf(
            "cloudflare", "google", "quad9", "shecan", "electro", "dns403", "adguard", "begzar", "radar", "xodns"
        )
    }

    private data class Cfg(
        val dns: String,
        val label: String,
        val dohUrl: String?,
        val dotHost: String?,
        val secondaryDns: String = "",
        val mode: DnsMode,
        val filterEnabled: Boolean,
        val cacheEnabled: Boolean = true,
        val prefetchEnabled: Boolean = true,
        val failoverEnabled: Boolean = true,
        val boostEnabled: Boolean = false,
        val boostGameId: String = "",
        val relayEnabled: Boolean = false,
        val relayHost: String = "",
        val relayPort: Int = 5353,
        val relayToken: String = "",
        val warpEnabled: Boolean = false
    )

    @Volatile
    private var running = false
    private val generation = AtomicInteger(0)
    private var vpnInterface: ParcelFileDescriptor? = null
    private var worker: Thread? = null
    private var pool: ExecutorService? = null
    private val cache = DnsCache(maxEntries = 512)
    private val routeOptimizer = RouteOptimizer()

    /** v17: endpoint IPs routed into the TUN for relaying (set at establish). */
    @Volatile
    private var relayRouteIps: Set<String> = emptySet()

    @Volatile
    private var relayForwarder: RelayForwarder? = null

    /** v18: active WireGuard backend/tunnel while in WARP boost mode. */
    @Volatile
    private var warpBackend: GoBackend? = null

    @Volatile
    private var warpTunnel: Tunnel? = null

    /** Set when WARP failed and the session fell back to the direct path. */
    @Volatile
    private var pendingWarpFallback = false

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        if (intent != null && ACTION_STOP == intent.action) {
            stopVpn()
            VpnState.onStopped()
            stopSelf()
            return START_NOT_STICKY
        }
        val presetById = intent?.getStringExtra(EXTRA_PRESET_ID)?.let { DnsPresets.byId(it) }
        val preset = presetById ?: Prefs.effectivePreset(this)
        val boostEnabled = intent?.getBooleanExtra(EXTRA_BOOST, Prefs.isBoostEnabled(this))
            ?: Prefs.isBoostEnabled(this)
        val boostGameId = intent?.getStringExtra(EXTRA_BOOST_GAME) ?: Prefs.getBoostGameId(this)
        val cfg = Cfg(
            dns = intent?.getStringExtra(EXTRA_DNS) ?: preset?.ip ?: "178.22.122.100",
            label = intent?.getStringExtra(EXTRA_LABEL) ?: preset?.label ?: "DNS",
            dohUrl = intent?.getStringExtra(EXTRA_DOH_URL) ?: preset?.dohUrl,
            dotHost = intent?.getStringExtra(EXTRA_DOT_HOST) ?: preset?.dotHost,
            secondaryDns = intent?.getStringExtra(EXTRA_SECONDARY_DNS)
                ?: preset?.secondaryIp
                ?: DnsPresets.byIp(intent?.getStringExtra(EXTRA_DNS))?.secondaryIp
                ?: "",
            mode = runCatching {
                DnsMode.valueOf(intent?.getStringExtra(EXTRA_MODE) ?: Prefs.getMode(this).name)
            }.getOrDefault(DnsMode.UDP),
            filterEnabled = intent?.getBooleanExtra(
                EXTRA_FILTER, Prefs.isFilterEnabled(this)
            ) ?: true,
            cacheEnabled = true,
            prefetchEnabled = Prefs.isPrefetchEnabled(this),
            failoverEnabled = Prefs.isFailoverEnabled(this),
            boostEnabled = boostEnabled,
            boostGameId = boostGameId,
            relayEnabled = Prefs.isRelayEnabled(this),
            relayHost = Prefs.getRelayHost(this),
            relayPort = Prefs.getRelayPort(this),
            relayToken = Prefs.getRelayToken(this),
            warpEnabled = intent?.getBooleanExtra(EXTRA_WARP, Prefs.isWarpEnabled(this))
                ?: Prefs.isWarpEnabled(this)
        )

        DiagLog.e("VPN", "start requested label=${cfg.label} dns=${cfg.dns} mode=${cfg.mode} boost=${cfg.boostEnabled} warp=${cfg.warpEnabled}")
        if (running) stopVpn()
        startVpn(cfg)
        return START_STICKY
    }

    private fun startVpn(cfg: Cfg) {
        createNotificationChannel()
        val notifText = if (cfg.warpEnabled && cfg.boostEnabled) {
            "WARP روشن است • ${cfg.label}"
        } else {
            "DNS روشن است • ${cfg.label}"
        }
        val notification = buildNotification(notifText)
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
                startForeground(NOTIF_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE)
            } else {
                startForeground(NOTIF_ID, notification)
            }
        } catch (e: Exception) {
            Log.w(TAG, "startForeground with type failed, retrying plain: ${e.message}")
            try {
                startForeground(NOTIF_ID, notification)
            } catch (_: Exception) {
            }
        }
        // v18: BOOST with WARP on = real WireGuard tunnel through
        // Cloudflare's edge (like a VPN). Our own TUN is NOT established in
        // this mode; GoBackend owns it. Any failure falls back inside
        // startWarpMode to the exact v17 direct/relay path below.
        if (cfg.warpEnabled && cfg.boostEnabled) {
            val claimGen = generation.incrementAndGet()
            startWarpMode(cfg, claimGen)
        } else if (cfg.relayEnabled && cfg.boostEnabled) {
            // v17: with a relay configured, harvest endpoint IPs BEFORE establish
            // so their /32 routes are baked into this TUN (single start, no
            // restart flapping). A generation CAS aborts cleanly when a
            // stop/restart lands while harvesting.
            val claimGen = generation.incrementAndGet()
            Thread {
                val routeIps = runCatching { harvestRouteIps(cfg) }.getOrDefault(emptyList())
                if (!generation.compareAndSet(claimGen, claimGen + 1)) return@Thread
                establishAndRun(cfg, routeIps, claimGen + 1)
            }.also { it.isDaemon = true; it.start() }
        } else {
            establishAndRun(cfg, emptyList(), generation.incrementAndGet())
        }
    }

    private fun establishAndRun(cfg: Cfg, routeIps: List<String>, gen: Int) {
        val builder = Builder()
            .setSession("BrawlDNS")
            .addAddress(TUN_ADDR, 32)
            .addRoute(DNS_ADDR, 32)
            .addDnsServer(DNS_ADDR)
            // IPv6 mirror (v11 #1): intercept AAAA lookups too.
            .addAddress(TUN6_ADDR, 128)
            .addRoute(DNS6_ADDR, 128)
            .addDnsServer(DNS6_ADDR)
            .setMtu(MTU)
        // v17 relay capture: session endpoint IPs enter the TUN as /32s.
        if (cfg.relayEnabled) {
            for (ip in routeIps) {
                try {
                    builder.addRoute(ip, 32)
                } catch (e: Exception) {
                    Log.w(TAG, "relay route $ip failed: ${e.message}")
                }
            }
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            try {
                builder.setBlocking(true)
            } catch (_: Exception) {
            }
            try {
                builder.allowFamily(OsConstants.AF_INET)
                builder.allowFamily(OsConstants.AF_INET6)
            } catch (_: Exception) {
            }
        }
        // v11 split tunnel: excluded apps bypass the tunnel entirely.
        for (pkg in Prefs.getExcludedPackages(this)) {
            try {
                builder.addDisallowedApplication(pkg)
            } catch (e: Exception) {
                Log.w(TAG, "exclude $pkg failed (not installed?): ${e.message}")
            }
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            try {
                builder.allowBypass()
            } catch (e: Exception) {
                Log.w(TAG, "allowBypass not supported: ${e.message}")
            }
        }

        vpnInterface = builder.establish()
        if (vpnInterface == null) {
            Log.e(TAG, "VPN establish() returned null - VPN permission missing?")
            DiagLog.e("ERR", "VPN establish() returned null (permission/another VPN?)")
            VpnState.onStopped()
            VpnState.setLastError("روشن نشد: VPN دیگری فعال است یا مجوز VPN داده نشده")
            stopSelf()
            return
        }
        running = true
        relayRouteIps = routeIps.toSet()
        VpnState.onStarted(cfg.label, cfg.boostEnabled, cfg.boostGameId)
        if (pendingWarpFallback) {
            // v18: this direct session exists because WARP failed; keep the
            // UI honest about it (onStarted above reset the flag).
            VpnState.recordWarp(false, -1L, 0L, 0L, "", fallback = true)
            pendingWarpFallback = false
        }
        LagSession.start(this, cfg.label, cfg.boostGameId)
        routeOptimizer.clear()
        pool = Executors.newFixedThreadPool(16)
        Log.i(TAG, "VPN up dns=${cfg.dns} mode=${cfg.mode} filter=${cfg.filterEnabled} gen=$gen routes=${routeIps.size}")
        DiagLog.e("VPN", "up label=${cfg.label} mode=${cfg.mode} dns=${cfg.dns} secondary=${cfg.secondaryDns.ifEmpty { "-" }} doh=${if (cfg.dohUrl != null) "yes" else "no"} dot=${if (cfg.dotHost != null) "yes" else "no"} boost=${cfg.boostEnabled} warp=${cfg.warpEnabled}")
        val tunOut = FileOutputStream(vpnInterface!!.fileDescriptor)
        worker = Thread(VpnWorker(vpnInterface!!.fileDescriptor, cfg, tunOut)).also { it.start() }
        if (cfg.prefetchEnabled) startPrefetch(cfg, gen)
        if (cfg.boostEnabled) startRouteOptimizer(cfg, gen)
        if (cfg.failoverEnabled) startWatchdog(cfg, gen)
        startLagSampler(cfg, gen)
        startEgressFetch(gen)
        if (cfg.relayEnabled && cfg.boostEnabled && routeIps.isNotEmpty()) {
            val fwd = RelayForwarder(cfg, tunOut, gen)
            relayForwarder = fwd
            fwd.start()
        }
    }

    // ---------------------------------------------- v18 built-in WARP tunnel

    /** Minimal [Tunnel] handle for the GoBackend lifecycle callbacks. */
    private inner class WarpTunnelImpl : Tunnel {
        override fun getName(): String = "brawldns-warp"

        override fun onStateChange(newState: Tunnel.State) {
            Log.i(TAG, "WarpTunnel state=$newState")
        }
    }

    /**
     * v18: BOOST through a real WireGuard/WARP tunnel (Cloudflare edge),
     * exactly like turning on a VPN — no VPS, no manual setup. Our own TUN
     * is NOT established in this mode (Android allows a single active VPN);
     * GoBackend's service owns the TUN with a full-tunnel profile. Any
     * failure (no consent, registration blocked, no handshake) falls back
     * to the v17 direct/relay path so gameplay never hard-breaks.
     */
    private fun startWarpMode(cfg: Cfg, gen: Int) {
        Thread {
            var backend: GoBackend? = null
            var tunnel: Tunnel? = null
            try {
                val resolved = WarpClient.resolve(this)
                val endpointLabel = WarpClient.wireGuardEndpoint(resolved.config.endpoint)
                Log.i(
                    TAG,
                    "WarpTunnel config ready endpoint=$endpointLabel " +
                        "addrs=${resolved.config.v4}/${resolved.config.v6}"
                )
                DiagLog.e("WARP", "config ready endpoint=$endpointLabel")
                val profileText = WarpClient.buildProfileText(resolved.privateKeyB64, resolved.config)
                val wgConfig = Config.parse(BufferedReader(StringReader(profileText)))
                backend = GoBackend(applicationContext)
                tunnel = WarpTunnelImpl()
                warpBackend = backend
                warpTunnel = tunnel
                backend.setState(tunnel, Tunnel.State.UP, wgConfig)
                if (generation.get() != gen) {
                    runCatching { backend.setState(tunnel, Tunnel.State.DOWN, null) }
                    return@Thread
                }
                // Force the first packets through the new TUN so wireguard-go
                // initiates a handshake immediately instead of waiting for
                // game traffic (or the 25s keepalive).
                triggerTunnelTraffic()
                val deadline = System.currentTimeMillis() + WARP_HANDSHAKE_TIMEOUT_MS
                var handshakeMs = 0L
                while (System.currentTimeMillis() < deadline && generation.get() == gen) {
                    handshakeMs = warpHandshakeMs(backend, tunnel, resolved.config.peerPublicKey)
                    if (handshakeMs > 0) break
                    Thread.sleep(500)
                }
                if (generation.get() != gen) return@Thread
                if (handshakeMs <= 0) {
                    runCatching { backend.setState(tunnel, Tunnel.State.DOWN, null) }
                    DiagLog.e("WARP", "no handshake within ${WARP_HANDSHAKE_TIMEOUT_MS}ms -> direct fallback")
                    warpFallback(cfg, gen, "no-handshake-${WARP_HANDSHAKE_TIMEOUT_MS}ms")
                    return@Thread
                }
                // v19: a handshake only proves the peer answered. If the ISP
                // throttles/kills the endpoint right after it (or packets
                // blackhole), the tunnel looks "up" while carrying nothing
                // and the game cannot even log in. Require real traffic.
                var probeOk = false
                var probeTries = 0
                while (!probeOk && probeTries < 2 && generation.get() == gen) {
                    probeOk = warpProbeThroughTunnel()
                    probeTries++
                    if (!probeOk) Thread.sleep(700)
                }
                if (generation.get() != gen) return@Thread
                if (!probeOk) {
                    runCatching { backend.setState(tunnel, Tunnel.State.DOWN, null) }
                    DiagLog.e("WARP", "traffic probe failed (1.1.1.1+supercell via tunnel) -> direct fallback")
                    warpFallback(cfg, gen, "traffic-probe-failed")
                    return@Thread
                }
                running = true
                VpnState.onWarpSession(cfg.label, true, cfg.boostGameId, endpointLabel)
                LagSession.start(this, cfg.label, cfg.boostGameId)
                LagSession.recordWarp("up_endpoint=${endpointLabel}_probe=ok")
                Log.i(TAG, "WarpTunnel UP endpoint=$endpointLabel handshake=ok")
                DiagLog.e("WARP", "up endpoint=$endpointLabel probe=ok")
                startWarpStatsLoop(cfg, gen, backend, tunnel, endpointLabel, resolved.config.peerPublicKey)
                startEgressFetch(gen)
                startLagSampler(cfg, gen)
            } catch (e: Exception) {
                Log.w(TAG, "WarpTunnel failed (${e.message}), falling back to direct")
                DiagLog.e("WARP", "startup failed: ${e.message} -> direct fallback")
                if (backend != null && tunnel != null) {
                    runCatching { backend.setState(tunnel, Tunnel.State.DOWN, null) }
                }
                if (warpBackend === backend) {
                    warpBackend = null
                    warpTunnel = null
                }
                val why = (e.message ?: "warp-error").replace(' ', '_').take(80)
                warpFallback(cfg, gen, why)
            }
        }.also { it.isDaemon = true; it.start() }
    }

    private fun warpFallback(cfg: Cfg, gen: Int, why: String) {
        if (generation.get() != gen) return
        stopWarpTunnel()
        pendingWarpFallback = true
        VpnState.recordWarp(false, -1L, 0L, 0L, "", fallback = true)
        LagSession.recordWarp("fallback_$why")
        Log.w(TAG, "WarpTunnel FALLBACK direct: $why")
        DiagLog.e("WARP", "fallback to direct: $why")
        val routeIps = if (cfg.relayEnabled && cfg.boostEnabled) {
            runCatching { harvestRouteIps(cfg) }.getOrDefault(emptyList())
        } else {
            emptyList()
        }
        if (generation.get() != gen) return
        establishAndRun(cfg, routeIps, gen)
    }

    private fun warpHandshakeMs(backend: GoBackend, tunnel: Tunnel, peerPubB64: String): Long =
        try {
            // PeerStats is a Java record: component accessors are methods.
            backend.getStatistics(tunnel).peer(Key.fromBase64(peerPubB64))
                ?.latestHandshakeEpochMillis() ?: 0L
        } catch (_: Exception) {
            0L
        }

    /**
     * v19/v21: end-to-end tunnel check — bare TCP connects through the WARP
     * TUN to Cloudflare AND to a Supercell host. Deliberately NOT
     * protect()ed: in warp mode the WG TUN is the default route, so these
     * really traverse the tunnel. The Supercell target matters: 1.1.1.1
     * alone can pass while the game itself is refused (geo/IP filtering
     * of the WARP egress), which previously stranded users at login;
     * failing here triggers the direct+Iranian-DNS fallback instead.
     */
    private fun warpProbeThroughTunnel(): Boolean {
        val targets = listOf("1.1.1.1" to 443, "supercell.com" to 443)
        for ((host, port) in targets) {
            val socket = Socket()
            val ok = try {
                socket.connect(InetSocketAddress(InetAddress.getByName(host), port), 1_500)
                true
            } catch (_: Exception) {
                false
            } finally {
                try {
                    socket.close()
                } catch (_: Exception) {
                }
            }
            DiagLog.e("WARP", "probe $host:$port ok=$ok")
            if (!ok) return false
        }
        return true
    }

    /** One unprotected DNS packet: routes into the WARP TUN, forces a handshake. */
    private fun triggerTunnelTraffic() {
        var sock: DatagramSocket? = null
        try {
            sock = DatagramSocket()
            sock.soTimeout = 3000
            val payload = DnsPacket.buildQuery("one.one.one.one", DnsPacket.TYPE_A, 0xB0B0)
            sock.send(
                DatagramPacket(
                    payload, payload.size,
                    InetSocketAddress(InetAddress.getByName("1.1.1.1"), 53)
                )
            )
            val buf = ByteArray(1024)
            val pkt = DatagramPacket(buf, buf.size)
            sock.receive(pkt)
        } catch (_: Exception) {
            // The handshake may still complete via keepalive; the poll decides.
        } finally {
            try {
                sock?.close()
            } catch (_: Exception) {
            }
        }
    }

    /** v18: 3s tunnel telemetry — handshake age + byte counters -> UI + lag report. */
    private fun startWarpStatsLoop(
        cfg: Cfg,
        gen: Int,
        backend: GoBackend,
        tunnel: Tunnel,
        endpointLabel: String,
        peerPubB64: String
    ) {
        var probeFails = 0
        Thread {
            while (running && generation.get() == gen) {
                try {
                    val state = backend.getState(tunnel)
                    if (state != Tunnel.State.UP) {
                        Log.w(TAG, "WarpTunnel state changed to $state (revoked by system?)")
                        VpnState.recordWarp(
                            false, -1L,
                            VpnState.warpRxBytes, VpnState.warpTxBytes, endpointLabel
                        )
                        LagSession.recordWarp("down_state=$state")
                        break
                    }
                    val stats = backend.getStatistics(tunnel)
                    val peer = stats.peer(Key.fromBase64(peerPubB64))
                    val hs = peer?.latestHandshakeEpochMillis() ?: 0L
                    val ageSec = if (hs > 0) {
                        ((System.currentTimeMillis() - hs) / 1000).coerceAtLeast(0)
                    } else {
                        -1L
                    }
                    val healthy = ageSec in 0..120
                    // v19: health means traffic flows, not just a handshake.
                    val probeOk = warpProbeThroughTunnel()
                    if (probeOk) probeFails = 0 else probeFails++
                    VpnState.recordWarp(healthy && probeOk, ageSec, stats.totalRx(), stats.totalTx(), endpointLabel)
                    LagSession.recordWarp("hs=${ageSec}s_rx=${stats.totalRx()}_tx=${stats.totalTx()}_probe=${if (probeOk) "ok" else "fail"}")
                    Log.i(TAG, "WarpTunnel stats hsAge=${ageSec}s rx=${stats.totalRx()} tx=${stats.totalTx()} probe=$probeOk")
                    if (probeFails >= 3) {
                        Log.w(TAG, "WarpTunnel traffic probe failed 3x in a row - falling back to direct")
                        warpFallback(cfg, gen, "traffic-probe-failed-x3")
                        break
                    }
                } catch (e: Exception) {
                    Log.w(TAG, "WarpTunnel stats failed: ${e.message}")
                }
                try {
                    Thread.sleep(WARP_STATS_INTERVAL_MS)
                } catch (_: InterruptedException) {
                    break
                }
            }
        }.also { it.isDaemon = true; it.start() }
    }

    private fun stopWarpTunnel() {
        val backend = warpBackend
        val tunnel = warpTunnel
        warpBackend = null
        warpTunnel = null
        if (backend != null && tunnel != null) {
            try {
                backend.setState(tunnel, Tunnel.State.DOWN, null)
                Log.i(TAG, "WarpTunnel DOWN")
            } catch (e: Exception) {
                Log.w(TAG, "WarpTunnel down failed: ${e.message}")
            }
        }
    }

    /** v15: once per session, learn where traffic exits (for the lag doctor). */
    private fun startEgressFetch(gen: Int) {
        Thread {
            val e = EgressInfo.fetch() ?: return@Thread
            if (!running || generation.get() != gen) return@Thread
            VpnState.setEgress(e)
            LagSession.recordEgress(e.ip, e.loc, e.colo)
            Log.i(TAG, "egress ip=${e.ip} loc=${e.loc} colo=${e.colo}")
        }.also { it.isDaemon = true; it.start() }
    }

    // ------------------------------------------------------------ v17 UDP relay

    /**
     * Endpoint IPs to capture into the TUN for relaying: harvested from the
     * game's session hosts only (login hosts like id.supercell.com are NEVER
     * routed, so HTTPS account traffic keeps flowing direct).
     */
    private fun harvestRouteIps(cfg: Cfg): List<String> {
        val game = GameCatalog.byId(cfg.boostGameId) ?: return emptyList()
        val hosts = game.warmHosts.filter { !it.startsWith("id.") }.ifEmpty { game.warmHosts }
        val all = ArrayList<List<String>>()
        for (host in hosts) {
            all.add(harvestCandidates(cfg, host).first)
        }
        return RouteOptimizer.unionCandidates(all, 16)
    }

    /**
     * Consume TUN packets bound for relay-routed endpoints.
     * UDP -> relay/direct forwarder; TCP -> RST (fail fast); rest dropped.
     * Returns false when the packet is not ours (normal DNS path).
     */
    private fun handleRelayPacket(packet: ByteArray, output: FileOutputStream): Boolean {
        if (packet.size < 20 || (packet[0].toInt() ushr 4) != 4) return false
        if (ipToString(packet.copyOfRange(16, 20)) !in relayRouteIps) return false
        return when (packet[9].toInt() and 0xff) {
            17 -> {
                val d = RelayCodec.parseUdpDatagram(packet)
                val fwd = relayForwarder
                if (d != null && fwd != null) fwd.submit(d)
                true
            }
            6 -> {
                val rst = RelayCodec.buildTcpRst(packet)
                if (rst != null) writeToTun(output, rst)
                true
            }
            else -> true
        }
    }

    private fun writeToTun(output: FileOutputStream, packet: ByteArray) {
        synchronized(output) {
            try {
                output.write(packet)
            } catch (_: Exception) {
            }
        }
    }

    /**
     * v17 UDP relay forwarder: game UDP arriving on the TUN (dst = routed
     * endpoint) is encapsulated to the user's relay server. A ping loop
     * measures app->relay RTT plus the relay's own connect time to the
     * game endpoint; when the relay stops answering, traffic falls back
     * to direct protected sockets so the game never hard-breaks.
     */
    private inner class RelayForwarder(
        private val cfg: Cfg,
        private val output: FileOutputStream,
        private val gen: Int
    ) {
        private val token = RelayCodec.tokenBytes(cfg.relayToken.ifBlank { "brawldns" })
        private val relaySock = DatagramSocket()
        private val directFlows = ConcurrentHashMap<String, DatagramSocket>()
        private val flowClients = ConcurrentHashMap<String, ByteArray>()
        private val pendingPings = ConcurrentHashMap<Int, java.util.concurrent.CountDownLatch>()
        private val pingResults = ConcurrentHashMap<Int, Int>()
        private val seqGen = AtomicInteger(0)

        @Volatile
        var healthy: Boolean = false
            private set

        private fun alive() = running && generation.get() == gen

        private fun flowKey(srcPort: Int, dstIp: ByteArray, dstPort: Int): String =
            "$srcPort|${ipToString(dstIp)}|$dstPort"

        fun start() {
            try {
                protect(relaySock)
            } catch (_: Exception) {
            }
            Thread { readerLoop() }.apply { isDaemon = true }.start()
            Thread { pingLoop() }.apply { isDaemon = true }.start()
            Log.i(TAG, "RelayTunnel started relay=${cfg.relayHost}:${cfg.relayPort} routes=${relayRouteIps.size}")
        }

        fun close() {
            try {
                relaySock.close()
            } catch (_: Exception) {
            }
            directFlows.values.forEach { try { it.close() } catch (_: Exception) {} }
            directFlows.clear()
        }

        fun submit(d: RelayCodec.UdpDatagram) {
            flowClients[flowKey(d.srcPort, d.dstIp, d.dstPort)] = d.srcIp
            if (healthy) {
                val req = RelayCodec.buildDataRequest(token, d.srcPort, d.dstIp, d.dstPort, d.payload)
                try {
                    val target = InetSocketAddress(InetAddress.getByName(cfg.relayHost), cfg.relayPort)
                    relaySock.send(DatagramPacket(req, req.size, target))
                    return
                } catch (_: Exception) {
                    // fall through to direct
                }
            }
            directSend(d)
        }

        private fun directSend(d: RelayCodec.UdpDatagram) {
            val key = flowKey(d.srcPort, d.dstIp, d.dstPort)
            val sock = directFlows.getOrPut(key) {
                DatagramSocket().also { s ->
                    try {
                        protect(s)
                    } catch (_: Exception) {
                    }
                    try {
                        s.connect(InetAddress.getByAddress(d.dstIp), d.dstPort)
                    } catch (_: Exception) {
                    }
                    Thread { directReader(key, d, s) }.apply { isDaemon = true }.start()
                }
            }
            try {
                sock.send(DatagramPacket(d.payload, d.payload.size))
            } catch (_: Exception) {
                directFlows.remove(key)
            }
        }

        private fun directReader(key: String, orig: RelayCodec.UdpDatagram, sock: DatagramSocket) {
            val buf = ByteArray(2048)
            try {
                sock.soTimeout = 30_000
            } catch (_: Exception) {
            }
            while (alive()) {
                val pkt = DatagramPacket(buf, buf.size)
                try {
                    sock.receive(pkt)
                } catch (_: Exception) {
                    break
                }
                val payload = buf.copyOf(pkt.length)
                val outPkt = DnsPacket.buildUdpPacket(orig.dstIp, orig.srcIp, orig.dstPort, orig.srcPort, payload)
                writeToTun(output, outPkt)
            }
            directFlows.remove(key)
            try {
                sock.close()
            } catch (_: Exception) {
            }
        }

        private fun readerLoop() {
            val buf = ByteArray(2048)
            while (alive()) {
                val pkt = DatagramPacket(buf, buf.size)
                try {
                    relaySock.receive(pkt)
                } catch (_: Exception) {
                    break
                }
                val len = pkt.length
                when (RelayCodec.peekType(buf, len, token)) {
                    RelayCodec.TYPE_DATA -> {
                        val rep = RelayCodec.parseDataReply(buf, len, token) ?: continue
                        val clientIp = flowClients["${rep.flowPort}|${ipToString(rep.srcIp)}|${rep.srcPort}"]
                            ?: continue
                        val outPkt = DnsPacket.buildUdpPacket(
                            rep.srcIp, clientIp, rep.srcPort, rep.flowPort, rep.payload
                        )
                        writeToTun(output, outPkt)
                    }
                    RelayCodec.TYPE_PING -> {
                        val rep = RelayCodec.parsePingReply(buf, len, token) ?: continue
                        pingResults[rep.seq] = rep.connectMs
                        pendingPings[rep.seq]?.countDown()
                    }
                }
            }
        }

        private fun pingLoop() {
            while (alive()) {
                try {
                    pingOnce()
                    Thread.sleep(5000)
                } catch (_: InterruptedException) {
                    break
                } catch (_: Exception) {
                    try {
                        Thread.sleep(5000)
                    } catch (_: InterruptedException) {
                        break
                    }
                }
            }
        }

        private fun pingOnce() {
            val targetIpStr = VpnState.boostEndpointIp.ifEmpty { relayRouteIps.firstOrNull() ?: "" }
            val targetBytes = runCatching { InetAddress.getByName(targetIpStr).address }.getOrNull()
                ?: return
            if (cfg.relayHost.isBlank()) return
            val seq = seqGen.incrementAndGet() and 0xffff
            val latch = java.util.concurrent.CountDownLatch(1)
            pendingPings[seq] = latch
            val req = RelayCodec.buildPingRequest(token, seq, targetBytes, 443)
            val label = "${cfg.relayHost}:${cfg.relayPort}"
            var ok = false
            var connectMs = RelayCodec.CONNECT_FAILED
            val t0 = System.nanoTime()
            try {
                val target = InetSocketAddress(InetAddress.getByName(cfg.relayHost), cfg.relayPort)
                relaySock.send(DatagramPacket(req, req.size, target))
                if (latch.await(2, java.util.concurrent.TimeUnit.SECONDS)) {
                    ok = true
                    connectMs = pingResults.remove(seq) ?: RelayCodec.CONNECT_FAILED
                }
            } catch (_: Exception) {
            }
            pendingPings.remove(seq)
            val rtt = (System.nanoTime() - t0) / 1_000_000
            if (ok) {
                healthy = true
                val path = if (connectMs == RelayCodec.CONNECT_FAILED) -1L else rtt + connectMs
                VpnState.recordRelay(true, rtt, path, label)
                LagSession.recordRelay("${label}_ping=${rtt}_path=${path}")
                Log.i(TAG, "RelayTunnel ping ok rtt=${rtt}ms relayConnect=${connectMs}ms path=${path}ms")
            } else {
                healthy = false
                VpnState.recordRelay(false, -2L, -1L, label)
                Log.w(TAG, "RelayTunnel ping failed, direct fallback active")
            }
        }
    }

    private fun stopVpn() {
        stopWarpTunnel()
        relayForwarder?.close()
        relayForwarder = null
        relayRouteIps = emptySet()
        LagSession.stop()
        running = false
        generation.incrementAndGet()
        try {
            pool?.shutdownNow()
        } catch (_: Exception) {
        }
        pool = null
        worker?.interrupt()
        worker = null
        try {
            vpnInterface?.close()
        } catch (_: Exception) {
        }
        vpnInterface = null
    }

    /** Resolve game/service hostnames into the cache right after connect (best-effort). */
    private fun startPrefetch(cfg: Cfg, gen: Int) {
        // v13: warm every domain in parallel (was a sequential loop where one
        // dead upstream stalled all remaining warmups behind its timeouts).
        for (domain in PREFETCH_DOMAINS) {
            Thread {
                if (!running || generation.get() != gen) return@Thread
                try {
                    val payload = DnsPacket.buildQuery(domain, DnsPacket.TYPE_A, Random().nextInt(65536))
                    val resp = upstreamQuery(payload, cfg).resp ?: return@Thread
                    cache.put(domain, DnsPacket.TYPE_A, DnsPacket.CLASS_IN, resp)
                } catch (_: Exception) {
                }
            }.also { it.isDaemon = true; it.start() }
        }
    }

    /** Probe upstream; after repeated failures switch to the next fallback preset (B8). */
    private fun startWatchdog(cfg: Cfg, gen: Int) {
        Thread {
            var failures = 0
            while (running && generation.get() == gen) {
                try {
                    Thread.sleep(PROBE_INTERVAL_MS)
                } catch (_: InterruptedException) {
                    break
                }
                if (!running || generation.get() != gen) break
                val ms = probeUpstream(cfg)
                LagSession.recordProbe(ms)
                if (ms != null) {
                    failures = 0
                    VpnState.lastProbeMs = ms
                    VpnState.lastProbeOk = true
                } else {
                    failures++
                    VpnState.lastProbeMs = -1L
                    VpnState.lastProbeOk = false
                    Log.w(TAG, "upstream probe failed ($failures/$PROBE_FAILURE_LIMIT) for ${cfg.dns}")
                    DiagLog.e("PROBE", "upstream probe failed ($failures/$PROBE_FAILURE_LIMIT) dns=${cfg.dns}")
                }
                if (failures >= PROBE_FAILURE_LIMIT) {
                    val target = nextFallback(cfg) ?: break
                    Log.w(TAG, "auto-failover ${cfg.dns} -> ${target.ip} (${target.id})")
                    DiagLog.e("PROBE", "auto-failover ${cfg.dns} -> ${target.ip} (${target.id})")
                    Prefs.setPresetId(this, target.id)
                    Prefs.setCustomIp(this, "")
                    try {
                        startService(
                            Intent(this, DnsVpnService::class.java)
                                .putExtra(EXTRA_PRESET_ID, target.id)
                        )
                    } catch (_: Exception) {
                    }
                    break
                }
            }
        }.also { it.isDaemon = true; it.start() }
    }

    /** v14: light upstream probe every ~3s while a lag session records. */
    private fun startLagSampler(cfg: Cfg, gen: Int) {
        Thread {
            while (running && generation.get() == gen) {
                try {
                    Thread.sleep(LAG_PROBE_INTERVAL_MS)
                } catch (_: InterruptedException) {
                    break
                }
                if (!running || generation.get() != gen) break
                val ms = probeUpstream(cfg, LAG_PROBE_TIMEOUT_MS)
                LagSession.recordProbe(ms)
                VpnState.lastProbeMs = ms ?: -1L
                VpnState.lastProbeOk = ms != null
            }
        }.also { it.isDaemon = true; it.start() }
    }

    private fun nextFallback(cfg: Cfg): DnsPreset? {
        val current = DnsPresets.byIp(cfg.dns)
        for (id in FALLBACK_ORDER) {
            val p = DnsPresets.byId(id) ?: continue
            if (current != null && p.id == current.id) continue
            if (p.ip == cfg.dns) continue
            return p
        }
        return null
    }

    /**
     * v16 live steering: patch the answer to the optimizer's current best
     * endpoint. No probing on the query path (rounds run in background),
     * so repeat lookups never stall behind connect probes.
     */
    private fun steerWithOptimizer(resp: ByteArray, host: String): ByteArray? {
        val best = routeOptimizer.bestFor(host) ?: return null
        val bestBytes = runCatching { best.split('.').map { it.toInt().toByte() }.toByteArray() }
            .getOrNull() ?: return null
        if (bestBytes.size != 4) return null
        return DnsPacket.patchFirstAnswerIp(resp, bestBytes)
    }

    /** TCP connect timing to one candidate endpoint (protect()ed, bypasses tun). */
    private fun probeTcpConnect(ip: ByteArray, port: Int, timeoutMs: Int): Long? {
        val socket = Socket()
        return try {
            protectSocket(socket)
            val t0 = System.nanoTime()
            socket.connect(InetSocketAddress(InetAddress.getByAddress(ip), port), timeoutMs)
            (System.nanoTime() - t0) / 1_000_000
        } catch (e: Exception) {
            null
        } finally {
            try {
                socket.close()
            } catch (_: Exception) {
            }
        }
    }

    private fun ipToString(ip: ByteArray): String =
        ip.joinToString(".") { (it.toInt() and 0xff).toString() }

    /**
     * v16 RouteOptimizer loop: first round immediately (primes the cache
     * with steered answers), then re-probe every [OPT_INTERVAL_MS] so the
     * chosen endpoint tracks the real route (peak-hour changes included).
     */
    private fun startRouteOptimizer(cfg: Cfg, gen: Int) {
        val game = GameCatalog.byId(cfg.boostGameId) ?: return
        Thread {
            while (running && generation.get() != gen) {
                try {
                    optimizeRound(cfg, game, gen)
                    Thread.sleep(OPT_INTERVAL_MS)
                } catch (_: InterruptedException) {
                    break
                } catch (e: Exception) {
                    Log.w(TAG, "route optimizer round failed: ${e.message}")
                    try {
                        Thread.sleep(OPT_INTERVAL_MS)
                    } catch (_: InterruptedException) {
                        break
                    }
                }
            }
        }.also { it.isDaemon = true; it.start() }
    }

    private fun optimizeRound(cfg: Cfg, game: GameEntry, gen: Int) {
        for (host in game.warmHosts) {
            if (!running || generation.get() != gen) return
            try {
                optimizeHost(cfg, host)
            } catch (e: Exception) {
                Log.w(TAG, "route optimizer $host failed: ${e.message}")
            }
        }
    }

    private fun optimizeHost(cfg: Cfg, host: String) {
        val (candidates, baselineIp) = harvestCandidates(cfg, host)
        if (candidates.isEmpty()) return
        val state = routeOptimizer.stateFor(host)
        synchronized(routeOptimizer) { state.noteBaseline(baselineIp) }
        probeCandidates(host, candidates)
        var pickedBest: String? = null
        var bestMs = -1L
        var bestScore = -1L
        var baseMs = -1L
        synchronized(routeOptimizer) {
            val picked = state.pickBest()
            val bestEp = picked?.let { state.endpoints[it] }
            if (picked != null && bestEp != null) {
                pickedBest = picked
                bestMs = bestEp.ewmaMs.toLong()
                bestScore = bestEp.score.toLong()
                baseMs = state.baselineEndpoint()?.ewmaMs?.toLong() ?: -1L
            }
        }
        val best = pickedBest ?: return
        val changed = VpnState.boostEndpointIp != best
        VpnState.recordBoostEndpoint(host, best, bestMs)
        VpnState.recordOptimizer(best, bestMs, baseMs, candidates.size)
        if (changed) LagSession.recordBoostEndpoint(best, bestMs)
        Log.i(
            TAG,
            "RouteOptimizer $host best=$best (${bestMs}ms score=${bestScore}) " +
                "baseline=${state.baselineIp} (${baseMs}ms) candidates=${candidates.size}"
        )
        refreshSteeredCache(cfg, host, best)
    }

    /** Candidate IPs: own resolver answer + two public resolvers (GeoDNS diversity), unioned. */
    private fun harvestCandidates(cfg: Cfg, host: String): Pair<List<String>, String?> {
        val answers = ArrayList<List<String>>()
        var baseline: String? = null
        val payload = DnsPacket.buildQuery(host, DnsPacket.TYPE_A, Random().nextInt(65536))
        val resp = upstreamQuery(payload, cfg, OPT_HARVEST_TIMEOUT_MS).resp
        if (resp != null) {
            val ips = DnsPacket.parseAnswerIpsA(resp).map { ipToString(it) }
            if (ips.isNotEmpty()) baseline = ips.first()
            answers.add(ips)
        }
        for (resolver in OPT_EXTRA_RESOLVERS) {
            val extra = queryUdp(
                DnsPacket.buildQuery(host, DnsPacket.TYPE_A, Random().nextInt(65536)),
                resolver,
                OPT_HARVEST_TIMEOUT_MS
            ) ?: continue
            answers.add(DnsPacket.parseAnswerIpsA(extra).map { ipToString(it) })
        }
        return RouteOptimizer.unionCandidates(answers, OPT_MAX_CANDIDATES) to baseline
    }

    private fun probeCandidates(host: String, candidates: List<String>) {
        val now = System.currentTimeMillis()
        val threads = candidates.map { ip ->
            Thread {
                val bytes = runCatching { InetAddress.getByName(ip).address }.getOrNull()
                val ms = bytes?.let { probeTcpConnect(it, 443, OPT_PROBE_TIMEOUT_MS) }
                routeOptimizer.record(host, ip, ms, now)
            }.apply { isDaemon = true }
        }
        threads.forEach { it.start() }
        threads.forEach { it.join(OPT_PROBE_TIMEOUT_MS + 400L) }
    }

    private fun refreshSteeredCache(cfg: Cfg, host: String, bestIp: String) {
        val payload = DnsPacket.buildQuery(host, DnsPacket.TYPE_A, Random().nextInt(65536))
        val resp = upstreamQuery(payload, cfg, OPT_HARVEST_TIMEOUT_MS).resp ?: return
        val bestBytes = runCatching { bestIp.split('.').map { it.toInt().toByte() }.toByteArray() }
            .getOrNull() ?: return
        if (bestBytes.size != 4) return
        val patched = DnsPacket.patchFirstAnswerIp(resp, bestBytes) ?: resp
        cache.put(host, DnsPacket.TYPE_A, DnsPacket.CLASS_IN, patched)
    }

    /** One-shot health probe in the configured mode. Returns RTT ms or null. */
    private fun probeUpstream(cfg: Cfg, timeoutMs: Int = 3000): Long? {
        val id = Random().nextInt(65536)
        val payload = DnsPacket.buildQuery("example.com", DnsPacket.TYPE_A, id)
        val start = System.nanoTime()
        val resp = upstreamQuery(payload, cfg, timeoutMs = timeoutMs).resp ?: return null
        if (DnsPacket.messageId(resp) != id) return null
        return (System.nanoTime() - start) / 1_000_000
    }

    /** v26 diagnostics carrier: winning answer + winning leg + every leg's outcome. */
    private data class UpstreamResult(
        val resp: ByteArray?,
        val winner: String = "",
        val rcode: Int = -1,
        val outcomes: List<Pair<String, String>> = emptyList()
    )

    /**
     * Upstream resolution — v13 RACING (Intra/Nebulo technique): every leg
     * fires at once and the first valid answer wins, replacing the old
     * sequential UDP(4.5s) -> TCP -> DoH chain. Inside Iran UDP/53 is often
     * throttled per-operator, so the chain added seconds of artificial lag
     * to each lookup; racing secondary-IP and TCP legs answers within
     * ~1 RTT whenever UDP is dead. Losing legs are daemon threads that
     * expire at their own socket timeout and simply discard results.
     *
     * v25: always race the encrypted DoH/DoT legs too (port 443/853 bypass
     * port-53 interception); only well-formed NOERROR/NXDOMAIN answers win.
     * v26: legs are labelled and every leg's outcome is classified
     * (ok/nxdomain/timeout/conn-fail/rcodename/...) so the query log shows
     * exactly WHERE resolution breaks on hostile networks.
     */
    private fun upstreamQuery(payload: ByteArray, cfg: Cfg, timeoutMs: Int = 3000): UpstreamResult {
        val legs = ArrayList<Pair<String, () -> ByteArray?>>()
        fun udp(ip: String) { legs.add("udp:$ip" to { queryUdp(payload, ip, timeoutMs) }) }
        fun tcp(ip: String) { legs.add("tcp:$ip" to { TcpDns.queryTcp(ip, payload, timeoutMs) { s -> protectSocket(s) } }) }
        fun doh() { legs.add("doh" to { cfg.dohUrl?.let { DohClient.query(it, payload, timeoutMs) } }) }
        fun dot() { legs.add("dot" to { cfg.dotHost?.let { TcpDns.queryDot(it, payload, timeoutMs) { s -> protectSocket(s) } } }) }
        when (cfg.mode) {
            DnsMode.DOH -> { doh(); udp(cfg.dns) }
            DnsMode.DOT -> { dot(); udp(cfg.dns) }
            DnsMode.UDP -> {
                udp(cfg.dns)
                if (cfg.secondaryDns.isNotBlank()) udp(cfg.secondaryDns)
                tcp(cfg.dns)
            }
        }
        // v25 (from a field DNS log screenshot): on hijacked/throttled
        // Iranian networks UDP/TCP port 53 yields only 3.7s timeouts or
        // instant SERVFAIL answers, so Supercell hosts never resolve and
        // the game cannot open. Always race the encrypted transports too
        // when the preset offers them; port 443/853 legs bypass the
        // port-53 interception.
        if (cfg.mode != DnsMode.DOH) doh()
        if (cfg.mode != DnsMode.DOT) dot()
        if (legs.size == 1) {
            val (label, leg) = legs[0]
            return runLeg(label, leg, payload, timeoutMs)
        }
        val winner = java.util.concurrent.atomic.AtomicReference<UpstreamResult?>()
        val done = java.util.concurrent.CountDownLatch(1)
        val remainingLegs = java.util.concurrent.atomic.AtomicInteger(legs.size)
        val outcomes = java.util.Collections.synchronizedList(ArrayList<Pair<String, String>>())
        for ((label, leg) in legs) {
            Thread {
                try {
                    val r = runLeg(label, leg, payload, timeoutMs, outcomes)
                    if (r.resp != null && winner.compareAndSet(null, r)) {
                        done.countDown()
                    }
                } catch (_: Exception) {
                } finally {
                    // v25: every leg finished without a usable answer ->
                    // stop waiting instead of burning the full timeout.
                    if (remainingLegs.decrementAndGet() == 0) done.countDown()
                }
            }.apply { isDaemon = true }.start()
        }
        try {
            done.await(timeoutMs + 700L, java.util.concurrent.TimeUnit.MILLISECONDS)
        } catch (_: InterruptedException) {
            Thread.currentThread().interrupt()
        }
        val snap = synchronized(outcomes) { outcomes.toList() }
        val w = winner.get()
        if (w != null) return w.copy(outcomes = snap)
        // failure: legs still running at latch timeout are marked pending.
        val seen = snap.map { it.first }.toSet()
        val full = snap + legs.map { it.first }.filter { it !in seen }.map { it to "pending" }
        return UpstreamResult(null, "", -1, full)
    }

    private fun runLeg(
        label: String,
        leg: () -> ByteArray?,
        payload: ByteArray,
        timeoutMs: Int,
        outcomes: MutableList<Pair<String, String>>? = null
    ): UpstreamResult {
        val t0 = System.nanoTime()
        var resp: ByteArray? = null
        var threw = false
        try {
            resp = leg()
        } catch (_: Exception) {
            threw = true
        }
        val elapsedMs = (System.nanoTime() - t0) / 1_000_000
        val outcome = classifyLeg(resp, payload, elapsedMs, timeoutMs, threw)
        outcomes?.add(label to outcome)
        val usable = outcome == "ok" || outcome == "nxdomain"
        return if (usable && resp != null) {
            UpstreamResult(resp, label, if (outcome == "ok") 0 else 3, listOf(label to outcome))
        } else {
            UpstreamResult(null, "", -1, listOf(label to outcome))
        }
    }

    /** v26: why a leg produced no usable answer (or which rcode it returned). */
    private fun classifyLeg(
        resp: ByteArray?,
        payload: ByteArray,
        elapsedMs: Long,
        timeoutMs: Int,
        threw: Boolean
    ): String {
        if (threw) return "error"
        if (resp == null) return if (elapsedMs >= timeoutMs * 0.9) "timeout" else "conn-fail"
        if (resp.size < 12) return "garbage"
        if ((resp[2].toInt() and 0x80) == 0) return "not-response"
        val payloadId = DnsPacket.messageId(payload) ?: return "garbage"
        if (DnsPacket.messageId(resp) != payloadId) return "wrong-id"
        return when (val rc = resp[3].toInt() and 0x0F) {
            0 -> "ok"
            3 -> "nxdomain"
            1 -> "rcode=FORMERR"
            2 -> "rcode=SERVFAIL"
            4 -> "rcode=NOTIMP"
            5 -> "rcode=REFUSED"
            else -> "rcode=$rc"
        }
    }

    /** v25: a leg only wins with a well-formed NOERROR/NXDOMAIN answer for our query ID. */
    private fun isUsableResponse(resp: ByteArray?, payload: ByteArray): Boolean {
        if (resp == null || resp.size < 12) return false
        if ((resp[2].toInt() and 0x80) == 0) return false // QR bit must be set
        val payloadId = DnsPacket.messageId(payload) ?: return false
        if (DnsPacket.messageId(resp) != payloadId) return false
        val rcode = resp[3].toInt() and 0x0F
        return rcode == 0 || rcode == 3
    }

    private fun queryUdp(payload: ByteArray, ip: String, timeoutMs: Int): ByteArray? {
        val socket = DatagramSocket()
        return try {
            protect(socket)
            socket.soTimeout = timeoutMs
            val server = InetSocketAddress(Inet4Address.getByName(ip), 53)
            socket.send(DatagramPacket(payload, payload.size, server))
            val respBuf = ByteArray(8192)
            val resp = DatagramPacket(respBuf, respBuf.size)
            socket.receive(resp)
            respBuf.copyOf(resp.length)
        } catch (e: Exception) {
            Log.d(TAG, "UDP upstream $ip failed: ${e.message}")
            null
        } finally {
            socket.close()
        }
    }

    private fun protectSocket(socket: Socket): Boolean = try {
        protect(socket)
    } catch (_: Exception) {
        true
    }

    override fun onRevoke() {
        Log.i(TAG, "VPN revoked by system/user")
        DiagLog.e("VPN", "revoked by system/user")
        stopVpn()
        VpnState.onStopped()
        stopSelf()
        super.onRevoke()
    }

    override fun onDestroy() {
        stopVpn()
        VpnState.onStopped()
        super.onDestroy()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(CHANNEL_ID, "BrawlDNS", NotificationManager.IMPORTANCE_LOW)
            getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
        }
    }

    private fun buildNotification(text: String): Notification {
        val builder = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            Notification.Builder(this, CHANNEL_ID)
        } else {
            @Suppress("DEPRECATION")
            Notification.Builder(this)
        }
        val openIntent = PendingIntent.getActivity(
            this, 0,
            Intent(this, MainActivity::class.java).addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP
            ),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val stopIntent = PendingIntent.getService(
            this, 1,
            Intent(this, DnsVpnService::class.java).setAction(ACTION_STOP),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        return builder
            .setContentTitle("BrawlDNS")
            .setContentText(text)
            .setSmallIcon(R.drawable.ic_notification)
            .setContentIntent(openIntent)
            .addAction(
                Notification.Action.Builder(
                    android.graphics.drawable.Icon.createWithResource(this, R.drawable.ic_notification),
                    "توقف", stopIntent
                ).build()
            )
            .setOngoing(true)
            .build()
    }

    // ----- Worker: tun packets (IPv4 + IPv6) -> filter/cache/upstream -> tun -----
    private inner class VpnWorker(
        private val fd: java.io.FileDescriptor,
        private val cfg: Cfg,
        private val output: FileOutputStream
    ) : Runnable {
        override fun run() {
            val input = FileInputStream(fd)
            val buffer = ByteArray(MTU)
            while (running) {
                val len = try {
                    input.read(buffer)
                } catch (_: Exception) {
                    -1
                }
                if (len <= 0) {
                    if (running) continue else break
                }
                val packet = buffer.copyOf(len)
                if (cfg.relayEnabled && relayRouteIps.isNotEmpty() &&
                    handleRelayPacket(packet, output)
                ) {
                    continue
                }
                if (DnsPacket.isDnsUdpQuery(packet) || DnsPacket.isDnsUdp6Query(packet)) {
                    Log.d(TAG, "DNS query in tun ($len bytes), forwarding to ${cfg.dns}")
                }
                when {
                    len >= 28 && DnsPacket.isDnsUdpQuery(packet) -> {
                        val parsed = DnsPacket.parseQuery(packet) ?: continue
                        submit {
                            handlePayload(parsed.payload) { resp ->
                                writeOut(
                                    output,
                                    DnsPacket.buildUdpPacket(
                                        parsed.serverIp, parsed.clientIp, 53, parsed.clientPort, resp
                                    )
                                )
                            }
                        }
                    }
                    len >= 48 && DnsPacket.isDnsUdp6Query(packet) -> {
                        val parsed6 = DnsPacket.parseQuery6(packet) ?: continue
                        submit {
                            handlePayload(parsed6.payload) { resp ->
                                writeOut(
                                    output,
                                    DnsPacket.buildUdp6Packet(
                                        parsed6.serverIp, parsed6.clientIp, 53, parsed6.clientPort, resp
                                    )
                                )
                            }
                        }
                    }
                    else -> continue
                }
            }
        }

        private fun submit(task: () -> Unit) {
            pool?.execute { task() } ?: Thread { task() }.start()
        }

        private fun writeOut(output: FileOutputStream, packet: ByteArray) {
            synchronized(output) {
                try {
                    output.write(packet)
                    output.flush()
                } catch (_: Exception) {
                }
            }
        }

        private fun handlePayload(payload: ByteArray, respond: (ByteArray) -> Unit) {
            val startNs = System.nanoTime()
            val question = DnsPacket.parseQuestion(payload)
            val domain = question?.name ?: ""
            val qtype = question?.qtype ?: 0
            val qclass = question?.qclass ?: 1

            // 1) On-device filter.
            if (cfg.filterEnabled && domain.isNotEmpty() && FilterEngine.isBlocked(domain)) {
                val blocked = DnsPacket.buildBlockedResponse(payload)
                if (blocked != null) {
                    respond(blocked)
                    record(domain, qtype, true, true, startNs, transport = "filter")
                    return
                }
            }

            // v12 Game Boost: game hosts bypass the plain cache so answers
            // can be steered to the fastest reachable endpoint IP.
            val boostGame = if (cfg.boostEnabled) GameCatalog.byId(cfg.boostGameId) else null
            val steer = boostGame != null && question != null &&
                qtype == DnsPacket.TYPE_A && GameCatalog.matches(boostGame, domain)

            // 2) Cache (v11 B6). v13: steered game answers are cached too —
            //    the stored payload already carries the fastest endpoint IP,
            //    so repeat game queries answer locally with zero lag instead
            //    of re-probing every candidate on every single query.
            if (cfg.cacheEnabled && question != null) {
                val hit = cache.get(domain, qtype, qclass, DnsPacket.messageId(payload) ?: 0)
                if (hit != null) {
                    respond(hit)
                    record(
                        domain, qtype, false, true, startNs, transport = "cache",
                        rcode = if (hit.size >= 12) hit[3].toInt() and 0x0F else -1
                    )
                    return
                }
            }

            // 3) Upstream with fallbacks (+ v12 steering for game hosts).
            val up = upstreamQuery(payload, cfg)
            val resp0 = up.resp
            val resp = if (resp0 != null && steer) steerWithOptimizer(resp0, domain) ?: resp0 else resp0
            val ms = (System.nanoTime() - startNs) / 1_000_000
            if (resp != null) {
                Log.d(TAG, "DNS answer ${resp.size} bytes via ${cfg.label}")
                if (cfg.cacheEnabled && question != null) {
                    cache.put(domain, qtype, qclass, resp)
                }
                respond(resp)
                VpnState.record(
                    VpnState.QueryLogEntry(
                        System.currentTimeMillis(), domain, qtype, cfg.label, ms, false, true,
                        transport = up.winner.substringBefore(':'), rcode = up.rcode
                    )
                )
            } else {
                // v26: record WHY every leg failed (timeout/SERVFAIL/...).
                val detail = up.outcomes.joinToString(",") {
                    "${it.first.substringBefore(':')}:${it.second}"
                }
                VpnState.record(
                    VpnState.QueryLogEntry(
                        System.currentTimeMillis(), domain, qtype, cfg.label, ms, false, false,
                        detail = detail
                    )
                )
            }
        }

        private fun record(
            domain: String, qtype: Int, blocked: Boolean, ok: Boolean, startNs: Long,
            transport: String = "", rcode: Int = -1, detail: String = ""
        ) {
            val ms = (System.nanoTime() - startNs) / 1_000_000
            VpnState.record(
                VpnState.QueryLogEntry(
                    System.currentTimeMillis(), domain, qtype, cfg.label, ms, blocked, ok,
                    transport = transport, rcode = rcode, detail = detail
                )
            )
        }
    }
}
