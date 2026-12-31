#!/usr/bin/env python3
"""Rank WARP endpoints by real download throughput, not by ping.

    python3 warp_speed.py --conf free_server/warp.conf \
        --endpoints free_server/warp_endpoints.txt --limit 24 \
        --bin /tmp/bin/sing-box --out /tmp/speed.json

Ping says almost nothing about how fast a page loads; a server can answer in
20 ms and still move 40 KB/s. This downloads a fixed payload through each
candidate endpoint and prints MB/s, then rebuilds the WireGuard profile with the
winner and the best MTU.
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import statistics
import subprocess
import tempfile
import time
from pathlib import Path

PAYLOAD_URL = "https://speed.cloudflare.com/__down?bytes={bytes}"
DEFAULT_BYTES = 8_000_000
PORTS = [500, 854, 859, 1701, 2408, 4500]  # WARP's usual entry ports


def parse_warp(text: str) -> dict:
    def grab(pattern: str) -> str | None:
        match = re.search(pattern, text)
        return match.group(1).strip() if match else None

    conf = {
        "private_key": grab(r"PrivateKey\s*=\s*(\S+)"),
        "address": grab(r"Address\s*=\s*([0-9./]+)"),
        "public_key": grab(r"PublicKey\s*=\s*(\S+)"),
        "mtu": int(grab(r"MTU\s*=\s*(\d+)") or 1280),
    }
    if not (conf["private_key"] and conf["public_key"]):
        raise SystemExit("could not read PrivateKey/PublicKey from the config")
    return conf


def singbox_config(warp: dict, endpoint: str, mtu: int, socks_port: int) -> dict:
    host, _, port = endpoint.partition(":")
    return {
        "log": {"level": "error"},
        "inbounds": [{
            "type": "socks", "tag": "in", "listen": "127.0.0.1",
            "listen_port": socks_port,
        }],
        "outbounds": [{
            "type": "wireguard",
            "tag": "wg",
            "server": host,
            "server_port": int(port),
            "local_address": [warp["address"]],
            "private_key": warp["private_key"],
            "peer_public_key": warp["public_key"],
            "mtu": mtu,
            "reserved": [0, 0, 0],
        }],
    }


def wait_port(port: int, timeout: float = 8.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.2)
    return False


def measure(binary: Path, warp: dict, endpoint: str, mtu: int,
            size: int, timeout: float) -> float:
    """Megabits per second through this endpoint, 0.0 when it does not work."""
    port = 10888
    cfg = singbox_config(warp, endpoint, mtu, port)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(cfg, fh)
        path = fh.name

    proc = subprocess.Popen([str(binary), "run", "-c", path],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        if not wait_port(port):
            return 0.0
        started = time.monotonic()
        res = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "--max-time", str(timeout),
             "--socks5-hostname", f"127.0.0.1:{port}",
             "-w", "%{size_download}", PAYLOAD_URL.format(bytes=size)],
            capture_output=True, text=True,
        )
        elapsed = time.monotonic() - started
        got = int((res.stdout or "0").strip() or 0)
        if got < size * 0.5:  # a stalled transfer is not a fast endpoint
            return 0.0
        return round((got * 8) / elapsed / 1_000_000, 2)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        Path(path).unlink(missing_ok=True)


def read_endpoints(path: str | None) -> list[str]:
    if not path:
        return []
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and ":" in line:
            out.append(line)
    return out


def same_host_other_ports(endpoint: str) -> list[str]:
    host = endpoint.split(":")[0]
    return [f"{host}:{port}" for port in PORTS]


def write_conf(warp: dict, endpoint: str, mtu: int, path: Path) -> None:
    path.write_text(
        "# Cloudflare WARP — ساخته‌شده از روی اندازه‌گیری سرعت واقعی (نه ping)\n"
        "# در Hiddify / WireGuard ایمپورت کن.\n"
        "[Interface]\n"
        f"PrivateKey = {warp['private_key']}\n"
        f"Address = {warp['address']}\n"
        "DNS = 1.1.1.1, 1.0.0.1\n"
        f"MTU = {mtu}\n\n"
        "[Peer]\n"
        f"PublicKey = {warp['public_key']}\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        f"Endpoint = {endpoint}\n"
        "PersistentKeepalive = 25\n",
        encoding="utf-8",
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--conf", default="v2ray_agent/free_server/warp.conf")
    ap.add_argument("--endpoints", default="v2ray_agent/free_server/warp_endpoints.txt")
    ap.add_argument("--bin", required=True, help="sing-box binary")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--bytes", type=int, default=DEFAULT_BYTES)
    ap.add_argument("--timeout", type=float, default=25.0)
    ap.add_argument("--report", default="", help="JSON report path")
    ap.add_argument("--out", default="", help="write the fastest config here")
    args = ap.parse_args()

    binary = Path(args.bin)
    warp = parse_warp(Path(args.conf).read_text(encoding="utf-8"))

    candidates = read_endpoints(args.endpoints)[: args.limit]
    if not candidates:
        raise SystemExit("no endpoints to test")

    results = []
    for endpoint in candidates:
        mbps = measure(binary, warp, endpoint, warp["mtu"], args.bytes, args.timeout)
        results.append({"endpoint": endpoint, "mtu": warp["mtu"], "mbps": mbps})
        print(f"  {endpoint:<24} {mbps:>7.2f} Mbps", flush=True)

    winners = sorted([r for r in results if r["mbps"] > 0],
                     key=lambda r: r["mbps"], reverse=True)
    if not winners:
        print("هیچ endpoint ای جواب نداد")
        return 1

    best = winners[0]
    print(f"\nبهترین: {best['endpoint']} با {best['mbps']} Mbps")

    # MTU matters as much as the endpoint on mobile links
    mtu_rows = []
    for mtu in (1280, 1360, 1420):
        mbps = measure(binary, warp, best["endpoint"], mtu, args.bytes, args.timeout)
        mtu_rows.append({"mtu": mtu, "mbps": mbps})
        print(f"  MTU {mtu:<5} {mbps:>7.2f} Mbps", flush=True)
    best_mtu = max(mtu_rows, key=lambda r: r["mbps"])
    usable = [r for r in mtu_rows if r["mbps"] > 0]
    if usable:
        values = [r["mbps"] for r in usable]
        print(f"  میانهٔ MTU: {statistics.median(values):.2f} Mbps")
        best_mtu = max(usable, key=lambda r: r["mbps"])

    if args.out:
        write_conf(warp, best["endpoint"], best_mtu["mtu"], Path(args.out))
        print(f"کانفیگ سریع‌تر نوشته شد: {args.out} "
              f"({best['endpoint']}, MTU {best_mtu['mtu']})")

    if args.report:
        Path(args.report).write_text(json.dumps({
            "payload_bytes": args.bytes,
            "endpoints": results,
            "mtu": mtu_rows,
            "best": {"endpoint": best["endpoint"], "mtu": best_mtu["mtu"],
                     "mbps": max(best["mbps"], best_mtu["mbps"])},
        }, indent=2), encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
