package com.brawldns.panel;

import java.io.InputStream;
import java.io.OutputStream;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.util.Random;

/**
 * Real reachability/speed test: sends one DNS query for supercell.com
 * straight to the profile's resolver (TCP for Null's Proxy, UDP for the
 * rest — exactly how the VPN service will use it) and times the answer.
 * Returns milliseconds, or -1 on timeout/failure. Runs BEFORE the VPN
 * is up, so results reflect the phone's real network route.
 */
public class DnsTester {

    private static final int TIMEOUT_MS = 3500;

    public static long testProfile(DnsProfiles.Profile p) {
        byte[] query = buildQuery("supercell.com");
        long start = System.currentTimeMillis();
        byte[] resp;
        if ("NULLS".equals(p.mode)) {
            try {
                InetAddress ip = InetAddress.getByName("dns.nullsproxy.com");
                resp = queryTcp(ip, query);
            } catch (Exception e) {
                resp = null;
            }
        } else {
            resp = queryUdp(p.primary, query);
            if (resp == null) resp = queryUdp(p.secondary, query);
        }
        if (resp == null) return -1;
        return System.currentTimeMillis() - start;
    }

    static byte[] buildQuery(String host) {
        try {
            int id = new Random().nextInt(65535);
            byte[] body = new byte[12 + host.length() + 2 + 4];
            body[0] = (byte) ((id >> 8) & 0xFF);
            body[1] = (byte) (id & 0xFF);
            body[2] = 0x01; // RD=1
            body[5] = 1;    // QDCOUNT=1
            int pos = 12;
            for (String label : host.split("\\.")) {
                body[pos++] = (byte) label.length();
                for (char c : label.toCharArray()) body[pos++] = (byte) c;
            }
            body[pos++] = 0;
            body[pos++] = 0; body[pos++] = 1; // TYPE=A
            body[pos++] = 0; body[pos++] = 1; // CLASS=IN
            return body;
        } catch (Exception e) {
            return new byte[0];
        }
    }

    static byte[] queryUdp(String ipStr, byte[] query) {
        DatagramSocket sock = null;
        try {
            InetAddress ip = InetAddress.getByName(ipStr);
            sock = new DatagramSocket();
            sock.setSoTimeout(TIMEOUT_MS);
            sock.connect(ip, 53);
            sock.send(new DatagramPacket(query, query.length));
            byte[] buf = new byte[4096];
            DatagramPacket resp = new DatagramPacket(buf, buf.length);
            sock.receive(resp);
            return resp.getLength() > 12 ? resp.getData() : null;
        } catch (Exception e) {
            return null;
        } finally {
            if (sock != null) sock.close();
        }
    }

    static byte[] queryTcp(InetAddress server, byte[] query) {
        Socket sock = null;
        try {
            sock = new Socket();
            sock.connect(new InetSocketAddress(server, 53), TIMEOUT_MS);
            sock.setSoTimeout(TIMEOUT_MS);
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
}
