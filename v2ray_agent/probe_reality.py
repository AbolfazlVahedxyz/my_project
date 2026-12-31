#!/usr/bin/env python3
"""Probe REALITY variants against a local xray server and report which one
actually carries traffic.

This exists because "REALITY: processed invalid connection" on the server side
is a generic message: wrong key, wrong shortId, wrong SNI or a flow mismatch all
look identical.  Instead of guessing, build a server/client pair for each
variant on loopback and see which combination moves bytes.

    python3 probe_reality.py --xray /path/to/xray
"""
from __future__ import annotations

import argparse
import json
import secrets
import socket
import subprocess
import tempfile
import time
from pathlib import Path


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_port(port: int, timeout: float = 8.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.15)
    return False


def keypair(xray: str) -> tuple[str, str]:
    out = subprocess.run([xray, "x25519"], capture_output=True, text=True).stdout
    priv = pub = ""
    for line in out.splitlines():
        if line.lower().startswith(("privatekey", "private key")):
            priv = line.split(":", 1)[1].strip()
        elif line.lower().startswith(("publickey", "public key", "password")):
            pub = line.split(":", 1)[1].strip()
    return priv, pub


def run_variant(xray: str, name: str, dest: str, sni: str, sid: str,
                flow: str, tmp: Path) -> tuple[bool, str, str]:
    priv, pub = keypair(xray)
    uuid = subprocess.run([xray, "uuid"], capture_output=True, text=True).stdout.strip()
    sport, cport = free_port(), free_port()

    inbound = {
        "listen": "127.0.0.1",
        "port": sport,
        "protocol": "vless",
        "settings": {"clients": [{"id": uuid, "flow": flow}] if flow
                     else [{"id": uuid}], "decryption": "none"},
        "streamSettings": {
            "network": "tcp",
            "security": "reality",
            "realitySettings": {
                "show": True,
                "dest": f"{dest}:443",
                "xver": 0,
                "serverNames": [sni],
                "privateKey": priv,
                "shortIds": [sid],
            },
        },
    }
    server_cfg = {"log": {"loglevel": "debug"}, "inbounds": [inbound],
                  "outbounds": [{"protocol": "freedom"}]}
    sp = tmp / f"{name}-server.json"
    sp.write_text(json.dumps(server_cfg))

    client_out = {
        "tag": "proxy", "protocol": "vless",
        "settings": {"address": "127.0.0.1", "port": sport, "id": uuid,
                     "encryption": "none", **({"flow": flow} if flow else {})},
        "streamSettings": {
            "network": "tcp", "security": "reality",
            "realitySettings": {"publicKey": pub, "fingerprint": "chrome",
                                "serverName": sni, **({"shortId": sid} if sid else {})},
        },
    }
    client_cfg = {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": cport, "protocol": "socks",
                      "settings": {"auth": "noauth", "udp": False}}],
        "outbounds": [client_out, {"protocol": "freedom", "tag": "direct"}],
    }
    cp = tmp / f"{name}-client.json"
    cp.write_text(json.dumps(client_cfg))

    slog = open(tmp / f"{name}-server.log", "wb")
    srv = subprocess.Popen([xray, "run", "-c", str(sp)], stdout=slog, stderr=slog)
    cli = None
    detail = ""
    ok = False
    try:
        if not wait_port(sport):
            detail = "server did not listen"
        else:
            clog = open(tmp / f"{name}-client.log", "wb")
            cli = subprocess.Popen([xray, "run", "-c", str(cp)], stdout=clog, stderr=clog)
            if not wait_port(cport):
                detail = "client socks did not listen"
            else:
                r = subprocess.run(
                    ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                     "--max-time", "10", "-x", f"socks5h://127.0.0.1:{cport}",
                     "https://www.gstatic.com/generate_204"],
                    capture_output=True, text=True)
                code = (r.stdout or "").strip()
                ok = code in ("204", "200")
                detail = f"http={code or '-'} err={(r.stderr or '').strip()[:80]}"
    finally:
        for proc in (cli, srv):
            if proc is not None:
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()
        slog.close()

    server_log = (tmp / f"{name}-server.log").read_text(errors="ignore")
    reality_lines = [ln for ln in server_log.splitlines()
                     if "REALITY" in ln or "invalid" in ln.lower()]
    return ok, detail, " | ".join(reality_lines[-3:])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xray", required=True)
    args = ap.parse_args()

    sid = secrets.token_hex(8)
    variants = [
        ("A-vision-microsoft", "www.microsoft.com", "www.microsoft.com", sid, "xtls-rprx-vision"),
        ("B-noflow-microsoft", "www.microsoft.com", "www.microsoft.com", sid, ""),
        ("C-vision-empty-sid", "www.microsoft.com", "www.microsoft.com", "", "xtls-rprx-vision"),
        ("D-vision-google", "dl.google.com", "dl.google.com", sid, "xtls-rprx-vision"),
        ("E-vision-bing", "www.bing.com", "www.bing.com", sid, "xtls-rprx-vision"),
    ]
    failures = 0
    with tempfile.TemporaryDirectory(prefix="reality-") as td:
        tmp = Path(td)
        print(f"xray: {args.xray}")
        print(f"private/public: {keypair(args.xray)}")
        for name, dest, sni, s, flow in variants:
            ok, detail, log = run_variant(args.xray, name, dest, sni, s, flow, tmp)
            failures += 0 if ok else 1
            print(f"{'PASS' if ok else 'FAIL'}  {name:<22} {detail}")
            if log:
                print(f"        server: {log[:300]}")
        print(f"\n{len(variants) - failures}/{len(variants)} variants carried traffic")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
