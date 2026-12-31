#!/usr/bin/env python3
"""BrawlDNS UDP relay server (v17).

Runs on a cheap VPS near the game servers (e.g. Istanbul or Frankfurt).
The BrawlDNS app encapsulates the game's UDP traffic to this relay when
the direct ISP route is bad; the relay forwards it to the game server
and sends replies back. If the relay is unreachable the app falls back
to direct traffic automatically, so this script can never hard-break
the game.

Protocol (mirrors app/src/main/java/com/brawldns/app/RelayCodec.kt):
  header 20B: magic "BR1" | token8 | type | flowPort | addr | port | payload
  token8 = first 8 bytes of SHA-256(token); type 0 = data, 1 = ping.
  Ping replies append the relay-side TCP-connect time to addr:port (u16,
  0xFFFF = connect failed) so the app can compare relay-path vs direct.

Usage:
  python3 brawldns_relay.py --port 5353 --token 'choose-a-secret'
  # systemd: see relay/README.md
"""

import argparse
import asyncio
import hashlib
import hmac
import socket
import struct
import sys
import time

MAGIC = b"BR1"
HEADER_LEN = 20
TYPE_DATA = 0
TYPE_PING = 1
CONNECT_FAILED = 0xFFFF
IDLE_TIMEOUT_SEC = 120.0


def be16(buf, off):
    return (buf[off] << 8) | buf[off + 1]


class FlowProtocol(asyncio.DatagramProtocol):
    """One connected UDP socket to a game endpoint; replies go back wrapped."""

    def __init__(self, server, client_addr, flow_port, flow_key):
        self.server = server
        self.client_addr = client_addr
        self.flow_port = flow_port
        self.flow_key = flow_key
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        self.server.touch(self.flow_key)
        header = (
            MAGIC
            + self.server.relay.token8
            + bytes([TYPE_DATA])
            + struct.pack(">H", self.flow_port)
            + socket.inet_aton(addr[0])
            + struct.pack(">H", addr[1])
        )
        if self.server.server_transport is not None:
            self.server.server_transport.sendto(header + data, self.client_addr)

    def error_received(self, exc):
        pass


class RelayProtocol(asyncio.DatagramProtocol):
    def __init__(self, relay):
        self.relay = relay
        self.server_transport = None
        self.flows = {}  # key -> [transport, last_seen_monotonic]

    def connection_made(self, transport):
        self.server_transport = transport
        self.relay.server_transport = transport

    def touch(self, key):
        entry = self.flows.get(key)
        if entry is not None:
            entry[1] = time.monotonic()

    def datagram_received(self, data, addr):
        if len(data) < HEADER_LEN:
            return
        if data[:3] != MAGIC:
            return
        if not hmac.compare_digest(data[3:11], self.relay.token8):
            return
        typ = data[11]
        flow_port = be16(data, 12)
        dst_ip = bytes(data[14:18])
        dst_port = be16(data, 18)
        if typ == TYPE_PING:
            asyncio.ensure_future(self.handle_ping(addr, flow_port, dst_ip, dst_port))
            return
        if typ != TYPE_DATA:
            return
        payload = bytes(data[HEADER_LEN:])
        key = (addr, flow_port, dst_ip, dst_port)
        entry = self.flows.get(key)
        if entry is not None:
            entry[1] = time.monotonic()
            entry[0].sendto(payload)
            return
        asyncio.ensure_future(self.open_flow(key, addr, flow_port, dst_ip, dst_port, payload))

    async def open_flow(self, key, addr, flow_port, dst_ip, dst_port, first_payload):
        loop = asyncio.get_running_loop()
        proto = FlowProtocol(self, addr, flow_port, key)
        try:
            transport, _ = await loop.create_datagram_endpoint(
                lambda: proto,
                remote_addr=(socket.inet_ntoa(dst_ip), dst_port),
            )
        except Exception as exc:  # noqa: BLE001
            print(f"relay: flow open failed {key}: {exc}", flush=True)
            return
        proto.transport = transport
        self.flows[key] = [transport, time.monotonic()]
        transport.sendto(first_payload)
        print(
            f"relay: flow open client={addr[0]}:{flow_port} -> "
            f"{socket.inet_ntoa(dst_ip)}:{dst_port}",
            flush=True,
        )

    async def handle_ping(self, addr, seq, dst_ip, dst_port):
        ms = CONNECT_FAILED
        try:
            started = time.monotonic()
            _reader, writer = await asyncio.wait_for(
                asyncio.open_connection(socket.inet_ntoa(dst_ip), dst_port),
                timeout=1.2,
            )
            ms = int((time.monotonic() - started) * 1000)
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass
        except Exception:
            ms = CONNECT_FAILED
        reply = (
            MAGIC
            + self.relay.token8
            + bytes([TYPE_PING])
            + struct.pack(">H", seq)
            + dst_ip
            + struct.pack(">H", dst_port)
            + struct.pack(">H", ms)
        )
        if self.server_transport is not None:
            self.server_transport.sendto(reply, addr)
        if self.relay.verbose:
            print(f"relay: ping seq={seq} connectMs={ms}", flush=True)

    async def cleanup_loop(self):
        while True:
            await asyncio.sleep(30)
            now = time.monotonic()
            stale = [k for k, v in self.flows.items() if now - v[1] > IDLE_TIMEOUT_SEC]
            for key in stale:
                transport, _seen = self.flows.pop(key)
                try:
                    transport.close()
                except Exception:
                    pass
            if stale:
                print(f"relay: closed {len(stale)} idle flow(s)", flush=True)


class Relay:
    def __init__(self, token, verbose=False):
        self.token8 = hashlib.sha256(token.encode("utf-8")).digest()[:8]
        self.verbose = verbose
        self.server_transport = None
        self.protocol = RelayProtocol(self)


async def serve(relay, host, port):
    loop = asyncio.get_running_loop()
    transport, protocol = await loop.create_datagram_endpoint(
        lambda: relay.protocol, local_addr=(host, port)
    )
    relay.server_transport = transport
    print(f"BrawlDNS relay ready host={host} port={port} token=set", flush=True)
    asyncio.ensure_future(protocol.cleanup_loop())
    try:
        await asyncio.Future()  # run forever
    finally:
        transport.close()


def main():
    parser = argparse.ArgumentParser(description="BrawlDNS UDP relay server")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=5353)
    parser.add_argument("--token", required=True, help="shared secret, same as in the app")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    relay = Relay(args.token, verbose=args.verbose)
    try:
        asyncio.run(serve(relay, args.host, args.port))
    except KeyboardInterrupt:
        print("relay stopped", flush=True)
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
