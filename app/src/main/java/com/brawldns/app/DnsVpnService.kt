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
import java.io.FileInputStream
import java.io.FileOutputStream
import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.Inet4Address
import java.net.InetSocketAddress
import java.util.concurrent.ExecutorService
import java.util.concurrent.Executors

/**
 * BrawlDNS - a no-root DNS changer (Kotlin + VpnService packet loop, the
 * same technique used by Intra/Nebulo/personalDNSfilter).
 *
 * Routing (proven on emulator in v9.0, mirrors the aerodns config):
 *  - tun interface is 10.0.0.2/32; the device DNS server is 10.0.0.1 (a
 *    DIFFERENT address - if it were the tun's own address, queries would be
 *    delivered locally and never reach us).
 *  - A /32 route sends packets destined to 10.0.0.1 into the tunnel and
 *    allowBypass() keeps all non-DNS traffic on the underlying network.
 *
 * v10 additions:
 *  - bounded worker pool instead of a thread per query
 *  - optional on-device filter (Agent B4): blocked domains are answered
 *    locally (0.0.0.0 / :: / NXDOMAIN) and never leave the phone
 *  - optional DNS-over-HTTPS upstream (Agent B3, RFC 8484) with UDP fallback
 *  - query log + counters in [VpnState] (Agent C3)
 *  - foreground-service type for Android 14 (specialUse)
 *  - switching server without stopping: a new start command restarts the tun
 */
class DnsVpnService : VpnService() {

    companion object {
        const val EXTRA_DNS = "extra_dns"
        const val EXTRA_LABEL = "extra_label"
        const val EXTRA_DOH_URL = "extra_doh_url"
        const val EXTRA_MODE = "extra_mode"
        const val EXTRA_FILTER = "extra_filter"
        const val ACTION_STOP = "com.brawldns.app.STOP"
        private const val TAG = "BrawlDNS"
        private const val TUN_ADDR = "10.0.0.2"
        private const val DNS_ADDR = "10.0.0.1"
        private const val MTU = 1500
        private const val CHANNEL_ID = "brawldns_channel"
        private const val NOTIF_ID = 1
    }

    @Volatile
    private var running = false
    private var vpnInterface: ParcelFileDescriptor? = null
    private var worker: Thread? = null
    private var pool: ExecutorService? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        if (intent != null && ACTION_STOP == intent.action) {
            stopVpn()
            VpnState.onStopped()
            stopSelf()
            return START_NOT_STICKY
        }
        val preset = Prefs.effectivePreset(this)
        val dns = intent?.getStringExtra(EXTRA_DNS) ?: preset?.ip ?: "178.22.122.100"
        val label = intent?.getStringExtra(EXTRA_LABEL) ?: preset?.label ?: dns
        val dohUrl = intent?.getStringExtra(EXTRA_DOH_URL) ?: preset?.dohUrl
        val mode = runCatching {
            DnsMode.valueOf(intent?.getStringExtra(EXTRA_MODE) ?: "UDP")
        }.getOrDefault(DnsMode.UDP)
        val filterEnabled = intent?.getBooleanExtra(EXTRA_FILTER, Prefs.isFilterEnabled(this)) ?: true

        // Switching servers while running: restart cleanly with the new tun.
        if (running) stopVpn()
        startVpn(dns, label, dohUrl, mode, filterEnabled)
        return START_STICKY
    }

    private fun startVpn(
        dns: String,
        label: String,
        dohUrl: String?,
        mode: DnsMode,
        filterEnabled: Boolean
    ) {
        createNotificationChannel()
        val notification = buildNotification("DNS روشن است • $label")
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
                startForeground(
                    NOTIF_ID,
                    notification,
                    ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE
                )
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

        val builder = Builder()
            .setSession("BrawlDNS")
            .addAddress(TUN_ADDR, 32)
            .addRoute(DNS_ADDR, 32)
            .addDnsServer(DNS_ADDR)
            .setMtu(MTU)
        // setBlocking/allowFamily arrived in later APIs: guard by SDK level
        // instead of try/catch (a missing method throws Error, not Exception,
        // which would crash the service on very old Android versions).
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            try {
                builder.setBlocking(true)
            } catch (_: Exception) {
            }
            try {
                builder.allowFamily(OsConstants.AF_INET)
            } catch (_: Exception) {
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
            VpnState.onStopped()
            stopSelf()
            return
        }
        running = true
        VpnState.onStarted(label)
        pool = Executors.newFixedThreadPool(16)
        Log.i(TAG, "VPN established, upstream DNS = $dns mode=$mode filter=$filterEnabled")
        worker = Thread(
            VpnWorker(vpnInterface!!.fileDescriptor, dns, label, dohUrl, mode, filterEnabled)
        ).also { it.start() }
    }

    private fun stopVpn() {
        running = false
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

    override fun onRevoke() {
        Log.i(TAG, "VPN revoked by system/user")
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
            val channel = NotificationChannel(
                CHANNEL_ID, "BrawlDNS", NotificationManager.IMPORTANCE_LOW
            )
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
            this,
            0,
            Intent(this, MainActivity::class.java).addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP
            ),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val stopIntent = PendingIntent.getService(
            this,
            1,
            Intent(this, DnsVpnService::class.java).setAction(ACTION_STOP),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        return builder
            .setContentTitle("BrawlDNS")
            .setContentText(text)
            .setSmallIcon(R.drawable.ic_notification)
            .setContentIntent(openIntent)
            .addAction(Notification.Action.Builder(null, "توقف", stopIntent).build())
            .setOngoing(true)
            .build()
    }

    // ----- Worker thread: read DNS queries from the tun, forward, write back -----
    private inner class VpnWorker(
        private val fd: java.io.FileDescriptor,
        private val upstreamDns: String,
        private val serverLabel: String,
        private val dohUrl: String?,
        private val mode: DnsMode,
        private val filterEnabled: Boolean
    ) : Runnable {
        override fun run() {
            val input = FileInputStream(fd)
            val output = FileOutputStream(fd)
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
                if (len < 28) continue
                val packet = buffer.copyOf(len)
                if (!DnsPacket.isDnsUdpQuery(packet)) continue
                Log.d(TAG, "DNS query in tun ($len bytes), forwarding to $upstreamDns")
                pool?.execute { handleQuery(packet, output) } ?: run {
                    Thread { handleQuery(packet, output) }.start()
                }
            }
        }

        private fun handleQuery(packet: ByteArray, output: FileOutputStream) {
            val startNs = System.nanoTime()
            val parsed = DnsPacket.parseQuery(packet) ?: return
            val question = DnsPacket.parseQuestion(parsed.payload)
            val domain = question?.name ?: ""
            val qtype = question?.qtype ?: 0

            // 1) On-device filter: answer locally, never touch the network.
            if (filterEnabled && domain.isNotEmpty() && FilterEngine.isBlocked(domain)) {
                val blocked = DnsPacket.buildBlockedResponse(parsed.payload)
                if (blocked != null) {
                    writeBack(output, parsed, blocked)
                    val ms = (System.nanoTime() - startNs) / 1_000_000
                    VpnState.record(
                        VpnState.QueryLogEntry(
                            System.currentTimeMillis(), domain, qtype,
                            serverLabel, ms, blocked = true, ok = true
                        )
                    )
                    return
                }
            }

            // 2) Upstream: DoH (when selected + available) else plain UDP/53.
            var respData: ByteArray? = null
            if (mode == DnsMode.DOH && !dohUrl.isNullOrBlank()) {
                respData = DohClient.query(dohUrl, parsed.payload)
                if (respData != null) {
                    Log.d(TAG, "DNS answer ${respData.size} bytes via DoH $dohUrl")
                } else {
                    Log.w(TAG, "DoH failed, falling back to UDP $upstreamDns")
                }
            }
            if (respData == null) {
                respData = queryUdp(parsed.payload)
            }

            val ms = (System.nanoTime() - startNs) / 1_000_000
            if (respData != null) {
                writeBack(output, parsed, respData)
                VpnState.record(
                    VpnState.QueryLogEntry(
                        System.currentTimeMillis(), domain, qtype,
                        serverLabel, ms, blocked = false, ok = true
                    )
                )
            } else {
                VpnState.record(
                    VpnState.QueryLogEntry(
                        System.currentTimeMillis(), domain, qtype,
                        serverLabel, ms, blocked = false, ok = false
                    )
                )
            }
        }

        private fun queryUdp(payload: ByteArray): ByteArray? {
            val socket = DatagramSocket()
            return try {
                protect(socket) // route via underlying network, avoid a routing loop
                socket.soTimeout = 5000
                val server = InetSocketAddress(Inet4Address.getByName(upstreamDns), 53)
                socket.send(DatagramPacket(payload, payload.size, server))
                val respBuf = ByteArray(8192)
                val resp = DatagramPacket(respBuf, respBuf.size)
                socket.receive(resp)
                val data = respBuf.copyOf(resp.length)
                Log.d(TAG, "DNS answer ${data.size} bytes via $upstreamDns")
                data
            } catch (e: Exception) {
                Log.w(TAG, "UDP upstream failed: ${e.message}")
                null
            } finally {
                socket.close()
            }
        }

        private fun writeBack(
            output: FileOutputStream,
            parsed: DnsPacket.ParsedQuery,
            dnsPayload: ByteArray
        ) {
            val outPacket = DnsPacket.buildUdpPacket(
                parsed.serverIp, parsed.clientIp, 53, parsed.clientPort, dnsPayload
            )
            synchronized(output) {
                try {
                    output.write(outPacket)
                    output.flush()
                } catch (_: Exception) {
                }
            }
        }
    }
}
