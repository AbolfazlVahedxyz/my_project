package com.brawldns.app

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Intent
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

/**
 * BrawlDNS - a no-root DNS changer for Brawl Stars (and any app).
 *
 * How it works:
 *  - We create a VPN (VpnService) but we do NOT add a default route, so no
 *    regular traffic is captured.
 *  - We set the device's DNS server to the VPN's local address (10.0.0.1) and
 *    add a /32 route for it, so DNS queries are routed into our tunnel.
 *  - Android therefore sends every DNS query (UDP/53) into our tunnel.
 *  - We read each query from the tun, forward it over a protected UDP socket
 *    to the selected upstream DNS server, and write the answer back.
 *
 * This is the same "DNS-only VPN" technique used by apps like Intra / Nebulo.
 * Packet parsing/building lives in [DnsPacket] (unit-tested on the JVM).
 */
class DnsVpnService : VpnService() {

    companion object {
        const val EXTRA_DNS = "extra_dns"
        const val ACTION_STOP = "com.brawldns.app.STOP"
        private const val TAG = "BrawlDNS"
        private const val VPN_ADDR = "10.0.0.1"
        private const val MTU = 1500
        private const val CHANNEL_ID = "brawldns_channel"
    }

    @Volatile
    private var running = false
    private var vpnInterface: ParcelFileDescriptor? = null
    private var worker: Thread? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        if (intent != null && ACTION_STOP == intent.action) {
            stopVpn()
            stopSelf()
            return START_NOT_STICKY
        }
        val dns = intent?.getStringExtra(EXTRA_DNS) ?: "178.22.122.100"
        startVpn(dns)
        return START_STICKY
    }

    private fun startVpn(dns: String) {
        if (running) return
        createNotificationChannel()
        startForeground(1, buildNotification("BrawlDNS روشن شد"))

        val builder = Builder()
            .setSession("BrawlDNS")
            .addAddress(VPN_ADDR, 24)
            .addRoute(VPN_ADDR, 32) // route DNS queries (destined to our local DNS) into the tun
            .addDnsServer(VPN_ADDR)
            .setMtu(MTU)
            .allowFamily(OsConstants.AF_INET)

        vpnInterface = builder.establish()
        if (vpnInterface == null) {
            Log.e(TAG, "VPN establish() returned null - VPN permission missing?")
            stopSelf()
            return
        }
        running = true
        Log.i(TAG, "VPN established, upstream DNS = $dns")
        worker = Thread(VpnWorker(vpnInterface!!.fileDescriptor, dns)).also { it.start() }
    }

    private fun stopVpn() {
        running = false
        worker?.interrupt()
        try {
            vpnInterface?.close()
        } catch (_: Exception) {
        }
        vpnInterface = null
    }

    override fun onDestroy() {
        stopVpn()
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
            Notification.Builder(this)
        }
        return builder
            .setContentTitle("BrawlDNS")
            .setContentText(text)
            .setSmallIcon(R.drawable.ic_notification)
            .build()
    }

    // ----- Worker thread: read DNS queries from the tun, forward, write back -----
    private inner class VpnWorker(
        private val fd: java.io.FileDescriptor,
        private val upstreamDns: String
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
                Thread { handleQuery(packet, output, upstreamDns) }.start()
            }
        }
    }

    private fun handleQuery(packet: ByteArray, output: FileOutputStream, upstreamDns: String) {
        val socket = DatagramSocket()
        try {
            protect(socket) // route via underlying network, avoid a routing loop
            socket.soTimeout = 5000 // give up if the upstream DNS never answers

            val parsed = DnsPacket.parseQuery(packet) ?: return

            val server = InetSocketAddress(Inet4Address.getByName(upstreamDns), 53)
            socket.send(DatagramPacket(parsed.payload, parsed.payload.size, server))

            val respBuf = ByteArray(8192)
            val resp = DatagramPacket(respBuf, respBuf.size)
            socket.receive(resp)
            val respData = respBuf.copyOf(resp.length)
            Log.d(TAG, "DNS answer ${respData.size} bytes via $upstreamDns")

            val vpnAddr = Inet4Address.getByName(VPN_ADDR).address
            val outPacket = DnsPacket.buildUdpPacket(
                vpnAddr, parsed.clientIp, 53, parsed.clientPort, respData
            )
            synchronized(output) {
                output.write(outPacket)
                output.flush()
            }
        } catch (e: Exception) {
            Log.w(TAG, "handleQuery failed: ${e.message}")
        } finally {
            socket.close()
        }
    }
}
