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
 *  - We set the device's DNS server to the VPN's local address (10.0.0.1).
 *  - Android therefore sends every DNS query (UDP/53) into our tunnel.
 *  - We read each query from the tun, forward it over a protected UDP socket
 *    to the selected upstream DNS server, and write the answer back.
 *
 * This is the same "DNS-only VPN" technique used by apps like Intra / Nebulo.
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
                if (!isDnsUdp(packet)) continue
                Thread { handleQuery(packet, output, upstreamDns) }.start()
            }
        }

        private fun isDnsUdp(p: ByteArray): Boolean {
            if (p[0].toInt() ushr 4 != 4) return false          // IPv4 only
            if (p[9].toInt() and 0xff != 17) return false        // protocol = UDP
            val destPort = ((p[22].toInt() and 0xff) shl 8) or (p[23].toInt() and 0xff)
            return destPort == 53
        }
    }

    private fun handleQuery(packet: ByteArray, output: FileOutputStream, upstreamDns: String) {
        val socket = DatagramSocket()
        try {
            protect(socket) // route via underlying network, avoid a routing loop
            socket.soTimeout = 5000 // give up if the upstream DNS never answers

            val clientIp = packet.copyOfRange(12, 16)
            val clientPort =
                ((packet[20].toInt() and 0xff) shl 8) or (packet[21].toInt() and 0xff)
            val udpLen = ((packet[24].toInt() and 0xff) shl 8) or (packet[25].toInt() and 0xff)
            var payloadLen = udpLen - 8
            if (payloadLen < 0 || 28 + payloadLen > packet.size) payloadLen = packet.size - 28
            if (payloadLen <= 0) return
            val payload = packet.copyOfRange(28, 28 + payloadLen)

            val server = InetSocketAddress(Inet4Address.getByName(upstreamDns), 53)
            socket.send(DatagramPacket(payload, payload.size, server))

            val respBuf = ByteArray(8192)
            val resp = DatagramPacket(respBuf, respBuf.size)
            socket.receive(resp)
            val respData = respBuf.copyOf(resp.length)

            val vpnAddr = Inet4Address.getByName(VPN_ADDR).address
            val outPacket = buildUdp(vpnAddr, clientIp, 53, clientPort, respData)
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

    /** Build a minimal IPv4/UDP packet carrying [payload] from src->dst. */
    private fun buildUdp(
        srcIp: ByteArray,
        dstIp: ByteArray,
        srcPort: Int,
        dstPort: Int,
        payload: ByteArray
    ): ByteArray {
        val udpLen = 8 + payload.size
        val total = 20 + udpLen
        val buf = ByteArray(total)
        // IPv4 header
        buf[0] = 0x45.toByte()
        buf[1] = 0x00
        buf[2] = (total ushr 8).toByte()
        buf[3] = (total and 0xff).toByte()
        buf[4] = 0; buf[5] = 0
        buf[6] = 0x40.toByte(); buf[7] = 0
        buf[8] = 64
        buf[9] = 17
        buf[10] = 0; buf[11] = 0 // checksum (filled later)
        System.arraycopy(srcIp, 0, buf, 12, 4)
        System.arraycopy(dstIp, 0, buf, 16, 4)
        // UDP header
        buf[20] = (srcPort ushr 8).toByte()
        buf[21] = (srcPort and 0xff).toByte()
        buf[22] = (dstPort ushr 8).toByte()
        buf[23] = (dstPort and 0xff).toByte()
        buf[24] = (udpLen ushr 8).toByte()
        buf[25] = (udpLen and 0xff).toByte()
        buf[26] = 0; buf[27] = 0 // UDP checksum = 0 (valid for IPv4)
        System.arraycopy(payload, 0, buf, 28, payload.size)
        // IP header checksum
        val cs = ipChecksum(buf)
        buf[10] = (cs ushr 8).toByte()
        buf[11] = (cs and 0xff).toByte()
        return buf
    }

    private fun ipChecksum(buf: ByteArray): Int {
        var sum = 0
        var i = 0
        while (i < 20) {
            sum += ((buf[i].toInt() and 0xff) shl 8) or (buf[i + 1].toInt() and 0xff)
            i += 2
        }
        while (sum ushr 16 != 0) {
            sum = (sum and 0xffff) + (sum ushr 16)
        }
        return sum.inv() and 0xffff
    }
}
