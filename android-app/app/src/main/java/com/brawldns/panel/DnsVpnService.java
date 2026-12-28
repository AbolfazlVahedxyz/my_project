package com.brawldns.panel;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.net.VpnService;
import android.os.Build;
import android.os.ParcelFileDescriptor;

import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.util.Arrays;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * Minimal DNS-only VPN (foreign gaming-DNS app style):
 *  - system DNS points at the chosen gaming resolver through our TUN interface
 *  - only traffic to DNS-server IPs is routed into the tunnel; the rest stays direct
 *  - NULLS profile: *.supercell.com -> dns.nullsproxy.com over TCP/53 (its UDP is
 *    disabled), everything else -> Cloudflare 1.1.1.1
 *  - other profiles: plain UDP/53 forwarding to primary, then secondary on failure
 * In-match battle traffic is direct, exactly like the original services.
 */
public class DnsVpnService extends VpnService {

    public static volatile boolean RUNNING = false;
    public static volatile String PROFILE_LABEL = "";

    private static final String CHANNEL_ID = "brawl_dns";
    private static final int NOTIF_ID = 1;

    private ParcelFileDescriptor tun;
    private FileOutputStream tunOut;
    private Thread readThread;
    private volatile boolean running = false;
    private ExecutorService workers;

    private DnsProfiles.Profile profile;
    private InetAddress dnsServerIp;   // what Android sends DNS to (arrives via TUN)
    private InetAddress upstream1;
    private InetAddress upstream2;
    private InetAddress nullsIp;

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        String key = "NULLS";
        if (intent != null && intent.getStringExtra("profile") != null) {
            key = intent.getStringExtra("profile");
        }
        profile = DnsProfiles.find(key);
        PROFILE_LABEL = profile.name;

        try {
            if ("NULLS".equals(profile.mode)) {
                try {
                    nullsIp = InetAddress.getByName("dns.nullsproxy.com");
                } catch (Exception e) {
                    nullsIp = InetAddress.getByName("45.139.239.56"); // last known; IP rotates
                }
                dnsServerIp = nullsIp;
                upstream1 = nullsIp;
                upstream2 = InetAddress.getByName(profile.secondary); // 1.1.1.1
            } else {
                upstream1 = InetAddress.getByName(profile.primary);
                dnsServerIp = upstream1;
                upstream2 = InetAddress.getByName(profile.secondary);
            }
        } catch (Exception e) {
            stopSelf();
            return START_NOT_STICKY;
        }

        workers = Executors.newCachedThreadPool();
        running = true;
        RUNNING = true;

        Builder builder = new Builder();
        builder.setSession("Brawl DNS");
        builder.setMtu(1500);
        builder.addAddress("10.0.0.2", 32);
        builder.addDnsServer(dnsServerIp);
        builder.addRoute(dnsServerIp, 32);
        if ("NULLS".equals(profile.mode)) {
            try { builder.addRoute(upstream2, 32); } catch (Exception ignored) {}
        }
        tun = builder.establish();
        if (tun == null) {
            running = false; RUNNING = false;
            stopSelf();
            return START_NOT_STICKY;
        }
        try {
            tunOut = new FileOutputStream(tun.getFileDescriptor());
        } catch (Exception e) {
            stopSelf();
            return START_NOT_STICKY;
        }

        startForegroundCompat();

        readThread = new Thread(this::readLoop, "dns-read");
        readThread.setDaemon(true);
        readThread.start();
        return START_STICKY;
    }

    private void startForegroundCompat() {
        try {
            Notification n;
            if (Build.VERSION.SDK_INT >= 26) {
                NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
                if (nm != null) {
                    nm.createNotificationChannel(new NotificationChannel(
                            CHANNEL_ID, "Brawl DNS", NotificationManager.IMPORTANCE_LOW));
                }
                n = new Notification.Builder(this, CHANNEL_ID)
                        .setContentTitle("Brawl DNS وصل است ⭐")
                        .setContentText("DNS گیمینگ فعاله — براول رو باز کن")
                        .setSmallIcon(android.R.drawable.ic_menu_compass)
                        .build();
            } else {
                //noinspection deprecation
                n = new Notification.Builder(this)
                        .setContentTitle("Brawl DNS وصل است ⭐")
                        .setContentText("DNS گیمینگ فعاله — براول رو باز کن")
                        .setSmallIcon(android.R.drawable.ic_menu_compass)
                        .build();
            }
            if (Build.VERSION.SDK_INT >= 29) {
                startForeground(NOTIF_ID, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE);
            } else {
                startForeground(NOTIF_ID, n);
            }
        } catch (Exception ignored) {
            // foreground notification is best-effort; the VPN works without it
        }
    }

    private void readLoop() {
        try {
            FileInputStream in = new FileInputStream(tun.getFileDescriptor());
            byte[] buffer = new byte[32767];
            while (running) {
                int len = in.read(buffer);
                if (len <= 0) break;
                byte[] packet = Arrays.copyOf(buffer, len);
                workers.submit(() -> handlePacket(packet));
            }
        } catch (Exception ignored) {
        }
    }

    private void handlePacket(byte[] pkt) {
        try {
            if (pkt.length < 28) return;
            int version = (pkt[0] >> 4) & 0xF;
            if (version != 4) return;
            int ihl = (pkt[0] & 0x0F) * 4;
            if (pkt[9] != 17) return;                    // UDP only
            int udpOff = ihl;
            int srcPort = u16(pkt, udpOff);
            int dstPort = u16(pkt, udpOff + 2);
            if (dstPort != 53) return;                   // DNS only
            int udpLen = u16(pkt, udpOff + 4);
            int payloadOff = udpOff + 8;
            int payloadLen = Math.min(udpLen - 8, pkt.length - payloadOff);
            if (payloadLen <= 12) return;
            byte[] query = Arrays.copyOfRange(pkt, payloadOff, payloadOff + payloadLen);
            byte[] srcIp = Arrays.copyOfRange(pkt, 12, 16);
            byte[] dstIp = Arrays.copyOfRange(pkt, 16, 20);

            String qname = parseQName(query);
            boolean supercell = qname != null &&
                    (qname.equals("supercell.com") || qname.endsWith(".supercell.com"));

            byte[] response = null;
            if ("NULLS".equals(profile.mode) && supercell) {
                response = queryTcp(nullsIp, query);
                if (response == null) response = queryUdp(upstream2, query);
            } else if ("NULLS".equals(profile.mode)) {
                response = queryUdp(upstream2, query);
                if (response == null) response = queryTcp(nullsIp, query);
            } else {
                response = queryUdp(upstream1, query);
                if (response == null && upstream2 != null) response = queryUdp(upstream2, query);
            }
            if (response == null) return;

            byte[] out = buildUdpPacket(dstIp, srcIp, dstPort, srcPort, response);
            synchronized (tunOut) {
                tunOut.write(out);
                tunOut.flush();
            }
        } catch (Exception ignored) {
        }
    }

    private byte[] queryUdp(InetAddress server, byte[] query) {
        DatagramSocket sock = null;
        try {
            sock = new DatagramSocket();
            if (!protect(sock)) return null;              // bypass our own TUN
            sock.setSoTimeout(4000);
            sock.connect(server, 53);
            sock.send(new DatagramPacket(query, query.length));
            byte[] buf = new byte[4096];
            DatagramPacket resp = new DatagramPacket(buf, buf.length);
            sock.receive(resp);
            return Arrays.copyOf(resp.getData(), resp.getLength());
        } catch (Exception e) {
            return null;
        } finally {
            if (sock != null) sock.close();
        }
    }

    private byte[] queryTcp(InetAddress server, byte[] query) {
        Socket sock = null;
        try {
            sock = new Socket();
            if (!protect(sock)) return null;
            sock.connect(new InetSocketAddress(server, 53), 4000);
            sock.setSoTimeout(4000);
            OutputStream out = sock.getOutputStream();
            out.write((query.length >> 8) & 0xFF);
            out.write(query.length & 0xFF);
            out.write(query);
            out.flush();
            InputStream in = sock.getInputStream();
            int hi = in.read(), lo = in.read();
            if (hi < 0 || lo < 0) return null;
            int len = (hi << 8) | lo;
            byte[] resp = new byte[len];
            int read = 0;
            while (read < len) {
                int n = in.read(resp, read, len - read);
                if (n < 0) break;
                read += n;
            }
            return read == len ? resp : null;
        } catch (Exception e) {
            return null;
        } finally {
            if (sock != null) {
                try { sock.close(); } catch (Exception ignored) {}
            }
        }
    }

    private static String parseQName(byte[] dns) {
        try {
            StringBuilder sb = new StringBuilder();
            int i = 12, steps = 0;
            while (i < dns.length && steps++ < 64) {
                int len = dns[i] & 0xFF;
                if (len == 0) break;
                if ((len & 0xC0) == 0xC0) break;
                i++;
                for (int j = 0; j < len && i < dns.length; j++) sb.append((char) dns[i++]);
                sb.append('.');
            }
            String name = sb.toString();
            if (name.endsWith(".")) name = name.substring(0, name.length() - 1);
            return name.toLowerCase(java.util.Locale.ROOT);
        } catch (Exception e) {
            return null;
        }
    }

    private static byte[] buildUdpPacket(byte[] srcIp, byte[] dstIp, int srcPort, int dstPort, byte[] payload) {
        int udpLen = 8 + payload.length;
        int total = 20 + udpLen;
        byte[] pkt = new byte[total];
        pkt[0] = 0x45;
        pkt[2] = (byte) ((total >> 8) & 0xFF);
        pkt[3] = (byte) (total & 0xFF);
        int id = (int) (Math.random() * 65535);
        pkt[4] = (byte) ((id >> 8) & 0xFF);
        pkt[5] = (byte) (id & 0xFF);
        pkt[8] = 64;
        pkt[9] = 17;
        System.arraycopy(srcIp, 0, pkt, 12, 4);
        System.arraycopy(dstIp, 0, pkt, 16, 4);
        long sum = 0;
        for (int i = 0; i < 20; i += 2) sum += u16(pkt, i);
        while ((sum >> 16) != 0) sum = (sum & 0xFFFF) + (sum >> 16);
        int csum = (int) (~sum & 0xFFFF);
        pkt[10] = (byte) ((csum >> 8) & 0xFF);
        pkt[11] = (byte) (csum & 0xFF);
        pkt[20] = (byte) ((srcPort >> 8) & 0xFF);
        pkt[21] = (byte) (srcPort & 0xFF);
        pkt[22] = (byte) ((dstPort >> 8) & 0xFF);
        pkt[23] = (byte) (dstPort & 0xFF);
        pkt[24] = (byte) ((udpLen >> 8) & 0xFF);
        pkt[25] = (byte) (udpLen & 0xFF);
        System.arraycopy(payload, 0, pkt, 28, payload.length);
        return pkt;
    }

    private static int u16(byte[] b, int off) {
        return ((b[off] & 0xFF) << 8) | (b[off + 1] & 0xFF);
    }

    @Override
    public void onRevoke() {
        stopSelf();
    }

    @Override
    public void onDestroy() {
        running = false;
        RUNNING = false;
        try { if (tunOut != null) tunOut.close(); } catch (Exception ignored) {}
        try { if (tun != null) tun.close(); } catch (Exception ignored) {}
        if (workers != null) workers.shutdownNow();
        super.onDestroy();
    }
}
