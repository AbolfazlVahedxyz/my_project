#!/usr/bin/env python3
"""Turn your own Cloudflare Worker into a client profile.

    python3 build_cf_profile.py --host myworker.myname.workers.dev \
        --uuid 4f2c...-... --out cf_profile.json

What it does, and why each part exists:

  * the node address is a plain Cloudflare anycast IP, *not* the worker's own
    hostname. On Iranian mobile networks the ``*.workers.dev`` name is what gets
    blocked (DNS and SNI), while the address keeps working — so the name moves
    into the ``Host`` header / TLS SNI, where the client sends it, and the IP
    stays swappable;
  * every such IP becomes a separate outbound and they are all put behind one
    ``urltest`` group, so a dead address is replaced within seconds;
  * every address also carries the worker's name as SNI, because Cloudflare
    answers 403 to a ``*.workers.dev`` site addressed by any other name;
  * ``?ed=2048`` asks for 0-RTT early data, i.e. fewer round trips.

Hiddify: add profile → import file. Anything sing-box based works as well.
"""

from __future__ import annotations

import argparse
import json
import socket
import sys
from pathlib import Path

# Cloudflare anycast addresses that carry workers.dev traffic. Any of them
# reaches the same worker; which ones a given ISP lets through differs, so we
# keep a handful and let urltest pick.
CLEAN_IPS = [
    "104.16.132.229",
    "104.17.132.229",
    "104.18.132.229",
    "104.19.132.229",
    "104.20.132.229",
    "104.21.132.229",
    "104.22.132.229",
    "172.64.132.229",
    "172.65.132.229",
    "172.66.132.229",
]


def resolve(host: str) -> list[str]:
    """The addresses the worker hostname actually resolves to right now."""
    try:
        infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
    except OSError:
        return []
    out = []
    for info in infos:
        ip = info[4][0]
        if ip not in out:
            out.append(ip)
    return out


def outbound(tag: str, address: str, host: str, uuid: str, path: str,
             port: int, fragment: str = "") -> dict:
    tls = {
        "enabled": True,
        "server_name": host,
        "utls": {"enabled": True, "fingerprint": "chrome"},
    }
    if fragment:
        # sing-box 1.12–1.14 want a boolean here, 1.15 wants a size range such
        # as "1-3". A wrong type makes the whole profile fail to load, so the
        # caller decides, and Hiddify has the same switch in its UI anyway.
        tls["fragment"] = True if fragment.lower() == "true" else fragment
    return {
        "type": "vless",
        "tag": tag,
        "server": address,
        "server_port": port,
        "uuid": uuid,
        "tls": tls,
        "transport": {
            "type": "ws",
            # the path stays clean: early data is negotiated through
            # max_early_data below, not through a "?ed=" suffix that sing-box
            # would treat as part of the request path
            "path": path,
            "headers": {"Host": host},
            "max_early_data": 2048,
            "early_data_header_name": "Sec-WebSocket-Protocol",
        },
    }


def build(host: str, uuid: str, path: str, extra_ips: list[str],
          port: int, fragment: str = "") -> dict:
    addresses = []
    for ip in resolve(host) + extra_ips + CLEAN_IPS:
        if ip and ip not in addresses:
            addresses.append(ip)

    members = []
    for index, ip in enumerate(addresses):
        members.append(outbound(f"cf-{index}", ip, host, uuid, path, port, fragment))

    members.append({"type": "direct", "tag": "direct"})
    members.append({"type": "block", "tag": "block"})
    tags = [m["tag"] for m in members if m["tag"].startswith("cf-")]

    members.insert(0, {
        "type": "urltest",
        "tag": "auto",
        "outbounds": tags,
        "url": "https://www.gstatic.com/generate_204",
        "interval": "30s",
        "tolerance": 20,
    })

    return {
        "log": {"level": "warn"},
        "inbounds": [{
            "type": "mixed",
            "tag": "mixed-in",
            "listen": "127.0.0.1",
            "listen_port": 10808,
        }],
        "outbounds": members,
        "route": {"final": "auto"},
    }


def vless_link(host: str, uuid: str, ip: str, path: str, port: int) -> str:
    query = (
        f"encryption=none&security=tls&sni={host}&type=ws&host={host}"
        f"&path={path}%3Fed%3D2048&fp=chrome"
    )
    return f"vless://{uuid}@{ip}:{port}?{query}#cf-{host.split('.')[0]}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--host", required=True, help="your worker host, e.g. x.y.workers.dev")
    ap.add_argument("--uuid", required=True, help="the UUID you set on the worker")
    ap.add_argument("--path", default="/", help="worker PATH variable (default /)")
    ap.add_argument("--port", type=int, default=443)
    ap.add_argument("--ips", nargs="*", default=[], help="extra addresses to try first")
    ap.add_argument("--fragment", default="",
                    help='"true" for sing-box 1.12-1.14, a range like "1-3" for '
                         '1.15+, empty to leave it to the client (Hiddify has the '
                         'same switch in its UI)')
    ap.add_argument("--out", default="cf_profile.json")
    args = ap.parse_args()

    profile = build(args.host, args.uuid, args.path, args.ips, args.port,
                    args.fragment)
    Path(args.out).write_text(json.dumps(profile, indent=2), encoding="utf-8")

    first = next(m for m in profile["outbounds"] if m["tag"].startswith("cf-"))
    print(f"پروفایل: {args.out}")
    print(f"سرورها: {len([o for o in profile['outbounds'] if o['tag'].startswith('cf-')])} "
          f"(urltest، هر ۳۰ ثانیه)")
    print(f"\nلینک تک‌سروره:\n{vless_link(args.host, args.uuid, first['server'], args.path, args.port)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
