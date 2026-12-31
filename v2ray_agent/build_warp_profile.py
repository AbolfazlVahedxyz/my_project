#!/usr/bin/env python3
"""Turn a WireGuard profile into a sing-box profile Hiddify can import.

Hiddify's "add profile from link" treats a link as a subscription and a raw
`.conf` is not one, which is why the import comes back empty. A sing-box JSON
profile is imported as a profile, and sing-box speaks WireGuard natively —
so this is the format that actually loads.

    python3 build_warp_profile.py --conf free_server/warp_fast.conf \
        --out free_server/warp_profile.json [--more free_server/warp_fast2.conf ...]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

WARP_PUBLIC_KEY = "bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo="


def parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")

    def grab(name: str, default: str = "") -> str:
        match = re.search(rf"^\s*{name}\s*=\s*(\S+)", text, re.MULTILINE)
        return match.group(1) if match else default

    mtu = re.search(r"^\s*MTU\s*=\s*(\d+)", text, re.MULTILINE)
    address = grab("Address", "172.16.0.2/32")
    if "/" not in address:
        address += "/32"
    return {
        "private_key": grab("PrivateKey"),
        "address": address,
        "public_key": grab("PublicKey", WARP_PUBLIC_KEY),
        "endpoint": grab("Endpoint"),
        "mtu": int(mtu.group(1)) if mtu else 1280,
    }


def endpoint_block(tag: str, conf: dict) -> dict:
    host, _, port = conf["endpoint"].partition(":")
    return {
        "type": "wireguard",
        "tag": tag,
        "system": False,
        "mtu": conf["mtu"],
        "address": [conf["address"]],
        "private_key": conf["private_key"],
        "peers": [{
            "address": host,
            "port": int(port or 2408),
            "public_key": conf["public_key"],
            "allowed_ips": ["0.0.0.0/0", "::/0"],
            "persistent_keepalive_interval": 25,
            # WARP uses the first three bytes of the client id as a routing hint
            "reserved": [0, 0, 0],
        }],
    }


def build(paths: list[Path]) -> dict:
    confs = [parse(p) for p in paths]
    endpoints = [endpoint_block(f"warp-{i}", c) for i, c in enumerate(confs, 1)]
    tags = [e["tag"] for e in endpoints]

    profile = {
        "log": {"level": "warn"},
        # DNS inside the tunnel: an Iranian resolver would answer with poisoned
        # addresses, so resolution has to happen through WARP itself.
        # The 1.12+ server format is used because the legacy one is deprecated
        # and sing-box 1.14 removes it — Hiddify ships 1.12 or newer.
        "dns": {
            "servers": [{"type": "https", "tag": "cf", "server": "1.1.1.1",
                         "detour": tags[0]}],
            "final": "cf",
        },
        "inbounds": [{
            "type": "mixed",
            "tag": "mixed-in",
            "listen": "127.0.0.1",
            "listen_port": 10808,
        }],
        "endpoints": endpoints,
    }
    if len(tags) > 1:
        profile["outbounds"] = [{
            "type": "urltest",
            "tag": "auto",
            "outbounds": tags,
            "url": "https://www.gstatic.com/generate_204",
            "interval": "1m",
            "tolerance": 20,
        }]
        profile["route"] = {"final": "auto"}
    else:
        profile["route"] = {"final": tags[0]}
    return profile


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--conf", required=True)
    ap.add_argument("--more", nargs="*", default=[])
    ap.add_argument("--out", default="warp_profile.json")
    args = ap.parse_args()

    paths = [Path(args.conf)] + [Path(p) for p in args.more]
    profile = build(paths)
    Path(args.out).write_text(json.dumps(profile, indent=2), encoding="utf-8")
    print(f"{len(paths)} سرور → {args.out}")
    for end in profile["endpoints"]:
        peer = end["peers"][0]
        print(f"  {end['tag']}: {peer['address']}:{peer['port']} MTU {end['mtu']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
