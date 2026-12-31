#!/usr/bin/env python3
"""Which shadowsocks outbound shape does THIS xray accept?

xray changed the shadowsocks outbound schema over time and the two shapes are
not interchangeable for every method:

  inline   {"settings": {"address": .., "port": .., "method": .., "password": ..}}
  servers  {"settings": {"servers": [{"address": .., "port": .., "method": .., "password": ..}]}}

`xray run -test` builds the config without touching the network, so this prints
exactly which combination is valid for the installed binary.

    python3 probe_ss_shapes.py --xray /path/to/xray
"""
from __future__ import annotations

import argparse
import base64
import json
import subprocess
import tempfile
from pathlib import Path

METHODS = [
    ("chacha20-ietf-poly1305", "test-password"),
    ("aes-256-gcm", "test-password"),
    ("aes-128-gcm", "test-password"),
    ("2022-blake3-aes-128-gcm", base64.b64encode(b"0123456789abcdef").decode()),
    ("2022-blake3-aes-256-gcm", base64.b64encode(b"0123456789abcdef" * 2).decode()),
]


def build(shape: str, method: str, password: str) -> dict:
    server = {"address": "127.0.0.1", "port": 8388,
              "method": method, "password": password}
    if shape == "inline":
        settings = dict(server)
    else:
        settings = {"servers": [server]}
    return {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": 10809, "protocol": "socks",
                      "settings": {"auth": "noauth"}}],
        "outbounds": [{"tag": "proxy", "protocol": "shadowsocks", "settings": settings,
                       "streamSettings": {"network": "tcp", "security": "none"}},
                      {"protocol": "freedom", "tag": "direct"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xray", required=True)
    args = ap.parse_args()

    failures = 0
    for shape in ("inline", "servers"):
        for method, password in METHODS:
            cfg = build(shape, method, password)
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
                json.dump(cfg, fh)
                path = Path(fh.name)
            r = subprocess.run([args.xray, "run", "-test", "-c", str(path)],
                               capture_output=True, text=True)
            ok = r.returncode == 0
            failures += 0 if ok else 1
            detail = "" if ok else (r.stderr or r.stdout).strip().splitlines()[-1][:120]
            print(f"{'PASS' if ok else 'FAIL'}  {shape:<8} {method:<26} {detail}")
            path.unlink(missing_ok=True)
    print(f"\n{failures} combination(s) rejected by this xray")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
