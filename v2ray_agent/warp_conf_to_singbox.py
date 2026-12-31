#!/usr/bin/env python3
"""Turn a WireGuard profile into a sing-box config (no root, no wg-quick).

    python3 warp_conf_to_singbox.py warp.conf out.json [--socks-port 10808]
"""
import argparse
import json
import re
from pathlib import Path


def field(text: str, name: str) -> str:
    match = re.search(rf"^\s*{name}\s*=\s*(\S+)", text, re.MULTILINE)
    if not match:
        raise SystemExit(f"{name} not found in the config")
    return match.group(1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("conf")
    ap.add_argument("out")
    ap.add_argument("--socks-port", type=int, default=10808)
    args = ap.parse_args()

    text = Path(args.conf).read_text(encoding="utf-8")
    endpoint = field(text, "Endpoint")
    host, _, port = endpoint.partition(":")
    mtu = int(re.search(r"^\s*MTU\s*=\s*(\d+)", text, re.MULTILINE).group(1)
              if re.search(r"^\s*MTU\s*=\s*(\d+)", text, re.MULTILINE) else 1280)

    cfg = {
        "log": {"level": "error"},
        "inbounds": [{"type": "socks", "tag": "in", "listen": "127.0.0.1",
                      "listen_port": args.socks_port}],
        "outbounds": [{
            "type": "wireguard",
            "tag": "wg",
            "server": host,
            "server_port": int(port or 2408),
            "local_address": [field(text, "Address")],
            "private_key": field(text, "PrivateKey"),
            "peer_public_key": field(text, "PublicKey"),
            "mtu": mtu,
            "reserved": [0, 0, 0],
        }],
    }
    Path(args.out).write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    print(f"{endpoint} (MTU {mtu}) → {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
