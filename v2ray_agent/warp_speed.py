#!/usr/bin/env python3
"""Find the fastest WARP entry point by downloading through it, not pinging it.

    sudo python3 warp_speed.py --conf free_server/warp.conf \\
        --endpoints free_server/warp_endpoints.txt --limit 24 \\
        --out free_server/warp_fast.conf

Ping says nothing about throughput: an endpoint can answer in 20 ms and still
move 40 KB/s. This brings the tunnel up for every candidate, downloads a fixed
payload through it, prints Mbit/s, then writes a config with the winner and the
MTU that measured best on it.
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import subprocess
import tempfile
import time
from pathlib import Path

PAYLOAD_HOST = "speed.cloudflare.com"
PAYLOAD_PATH = "/__down?bytes={bytes}"
DEFAULT_BYTES = 8_000_000
IFACE_CONF = Path("/tmp/wgspeed.conf")


def parse_conf(text: str) -> dict:
    def grab(name: str) -> str:
        match = re.search(rf"^\s*{name}\s*=\s*(\S+)", text, re.MULTILINE)
        if not match:
            raise SystemExit(f"{name} missing from the profile")
        return match.group(1)

    return {
        "private_key": grab("PrivateKey"),
        "address": grab("Address"),
        "public_key": grab("PublicKey"),
        "mtu": int((re.search(r"^\s*MTU\s*=\s*(\d+)", text, re.MULTILINE) or [None, 1280])[1]),
    }


def conf_text(conf: dict, endpoint: str, mtu: int) -> str:
    host, _, port = endpoint.partition(":")
    return (
        "[Interface]\n"
        f"PrivateKey = {conf['private_key']}\n"
        f"Address = {conf['address']}\n"
        f"MTU = {mtu}\n\n"
        "[Peer]\n"
        f"PublicKey = {conf['public_key']}\n"
        "AllowedIPs = 0.0.0.0/0\n"
        f"Endpoint = {host}:{port or 2408}\n"
        "PersistentKeepalive = 25\n"
    )


def resolve(host: str) -> str | None:
    try:
        return socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)[0][4][0]
    except OSError:
        return None


def sh(cmd: list[str], timeout: float = 30) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def tunnel_up(conf: dict, endpoint: str, mtu: int) -> bool:
    IFACE_CONF.write_text(conf_text(conf, endpoint, mtu), encoding="utf-8")
    out = sh(["wg-quick", "up", str(IFACE_CONF)], timeout=45)
    if out.returncode != 0:
        print(f"    wg-quick: {(out.stderr or out.stdout).strip()[:160]}")
        return False
    return True


def tunnel_down() -> None:
    sh(["wg-quick", "down", str(IFACE_CONF)], timeout=30)
    IFACE_CONF.unlink(missing_ok=True)


def download(ip: str, size: int, timeout: float) -> tuple[int, float]:
    started = time.monotonic()
    url = f"https://{PAYLOAD_HOST}{PAYLOAD_PATH.format(bytes=size)}"
    out = sh(["curl", "-s", "-o", "/dev/null", "--max-time", str(timeout),
              "--resolve", f"{PAYLOAD_HOST}:443:{ip}",
              "-w", "%{size_download}", url], timeout=timeout + 10)
    elapsed = max(time.monotonic() - started, 0.001)
    try:
        got = int((out.stdout or "0").strip() or 0)
    except ValueError:
        got = 0
    return got, elapsed


def measure(conf: dict, endpoint: str, mtu: int, ip: str,
            size: int, timeout: float) -> float:
    if not tunnel_up(conf, endpoint, mtu):
        return 0.0
    try:
        got, elapsed = download(ip, size, timeout)
        if got < 200_000:
            return 0.0
        return round(got * 8 / elapsed / 1_000_000, 2)
    finally:
        tunnel_down()


def read_endpoints(path: str) -> list[str]:
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and ":" in line:
            out.append(line)
    return out


def write_conf(conf: dict, endpoint: str, mtu: int, path: Path) -> None:
    path.write_text(
        "# Cloudflare WARP — از روی اندازه‌گیری سرعت واقعی ساخته شد (نه ping)\n"
        "# در Hiddify / WireGuard ایمپورت کن.\n"
        "[Interface]\n"
        f"PrivateKey = {conf['private_key']}\n"
        f"Address = {conf['address']}\n"
        "DNS = 1.1.1.1, 1.0.0.1\n"
        f"MTU = {mtu}\n\n"
        "[Peer]\n"
        f"PublicKey = {conf['public_key']}\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        f"Endpoint = {endpoint}\n"
        "PersistentKeepalive = 25\n",
        encoding="utf-8",
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--conf", default="v2ray_agent/free_server/warp.conf")
    ap.add_argument("--endpoints", default="v2ray_agent/free_server/warp_endpoints.txt")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--bytes", type=int, default=DEFAULT_BYTES)
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--report", default="")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    conf = parse_conf(Path(args.conf).read_text(encoding="utf-8"))
    ip = resolve(PAYLOAD_HOST)
    if not ip:
        raise SystemExit(f"cannot resolve {PAYLOAD_HOST}")
    print(f"payload: {PAYLOAD_HOST} ({ip}), {args.bytes / 1e6:.0f} MB per sample")

    rows = []
    for endpoint in read_endpoints(args.endpoints)[: args.limit]:
        mbps = measure(conf, endpoint, conf["mtu"], ip, args.bytes, args.timeout)
        rows.append({"endpoint": endpoint, "mtu": conf["mtu"], "mbps": mbps})
        print(f"  {endpoint:<24} {mbps:>7.2f} Mbps", flush=True)

    usable = sorted([r for r in rows if r["mbps"] > 0],
                    key=lambda r: r["mbps"], reverse=True)
    if not usable:
        print("هیچ endpoint ای از این ماشین جواب نداد")
        return 1

    best = usable[0]
    print(f"\nبهترین endpoint: {best['endpoint']} — {best['mbps']} Mbps")

    mtu_rows = []
    for mtu in (1280, 1360, 1420):
        mbps = measure(conf, best["endpoint"], mtu, ip, args.bytes, args.timeout)
        mtu_rows.append({"mtu": mtu, "mbps": mbps})
        print(f"  MTU {mtu:<5} {mbps:>7.2f} Mbps", flush=True)
    mtu_usable = [r for r in mtu_rows if r["mbps"] > 0]
    best_mtu = max(mtu_usable, key=lambda r: r["mbps"]) if mtu_usable else mtu_rows[0]

    if args.out:
        write_conf(conf, best["endpoint"], best_mtu["mtu"], Path(args.out))
        print(f"کانفیگ ساخته شد: {args.out} → {best['endpoint']}، MTU {best_mtu['mtu']}")

    if args.report:
        Path(args.report).write_text(json.dumps({
            "payload_bytes": args.bytes,
            "endpoints": rows,
            "mtu": mtu_rows,
            "best": best,
            "best_mtu": best_mtu,
        }, indent=2), encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
