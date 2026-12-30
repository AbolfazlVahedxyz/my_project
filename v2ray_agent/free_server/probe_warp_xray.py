#!/usr/bin/env python3
"""چرا xray از داخل WARP بایت رد نمی‌کند، در حالی که خود WireGuard کار می‌کند؟

همان کلید و همان endpoint را با چند قالب مختلف outbound در xray امتحان می‌کند
و می‌گوید کدام قالب واقعاً ۲۰۴ می‌دهد. (کلید را از warp_key.json می‌خواند.)

    python3 probe_warp_xray.py --xray /path/to/xray
"""
from __future__ import annotations

import argparse
import base64
import json
import socket
import subprocess
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_port(port: int, timeout: float = 5.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.1)
    return False


def to_url(b64: str) -> str:
    raw = base64.b64decode(b64)
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def variants(key: dict, endpoint: str) -> dict[str, dict]:
    priv, peer = key["private_key"], key["peer_public_key"]
    v4, v6 = f"{key['address_v4']}/32", f"{key.get('address_v6') or ''}"
    out: dict[str, dict] = {}

    def build(addresses, allowed, mtu, secret=priv, public=peer, extra=None):
        settings = {"secretKey": secret, "address": addresses,
                    "peers": [{"publicKey": public, "endpoint": endpoint,
                               "allowedIPs": allowed}], "mtu": mtu}
        if extra:
            settings.update(extra)
        return {"tag": "proxy", "protocol": "wireguard", "settings": settings}

    out["1-std-v4v6-v4allowed"] = build([v4, v6], ["0.0.0.0/0"], 1280)
    out["2-std-v4only"] = build([v4], ["0.0.0.0/0"], 1280)
    out["3-std-both-allowed"] = build([v4, v6], ["0.0.0.0/0", "::/0"], 1280)
    out["4-std-urlkeys"] = build([v4], ["0.0.0.0/0"], 1280,
                                 secret=to_url(priv), public=to_url(peer))
    out["5-std-mtu1420"] = build([v4], ["0.0.0.0/0"], 1420)
    out["6-std-reserved"] = build([v4], ["0.0.0.0/0"], 1280,
                                  extra={"reserved": [0, 0, 0]})
    out["7-std-v4only-keepalive"] = build([v4], ["0.0.0.0/0"], 1280,
                                          extra={"peers": [{
                                              "publicKey": peer, "endpoint": endpoint,
                                              "allowedIPs": ["0.0.0.0/0"],
                                              "persistentKeepalive": 25}]})
    return out


def run(xray: str, outbound: dict, tmp: Path, name: str) -> tuple[bool, str]:
    socks = free_port()
    cfg = {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": socks, "protocol": "socks",
                      "settings": {"auth": "noauth", "udp": False}}],
        "outbounds": [outbound, {"protocol": "freedom", "tag": "direct"}],
    }
    path = tmp / f"{name}.json"
    path.write_text(json.dumps(cfg))
    log = open(tmp / f"{name}.log", "wb")
    proc = subprocess.Popen([xray, "run", "-c", str(path)], stdout=log, stderr=log)
    try:
        if not wait_port(socks, 6):
            return False, "xray_start"
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "12",
             "-x", f"socks5h://127.0.0.1:{socks}", "https://www.gstatic.com/generate_204"],
            capture_output=True, text=True)
        code = (r.stdout or "").strip()
        return code in ("204", "200"), f"http={code or '-'}"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
        log.close()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xray", required=True)
    ap.add_argument("--endpoint", default="")
    args = ap.parse_args()

    key = json.loads((HERE / "warp_key.json").read_text())
    endpoint = args.endpoint
    if not endpoint:
        best = HERE / "warp_best.json"
        endpoint = (json.loads(best.read_text())["endpoint"] if best.exists()
                    else "162.159.192.1:2408")
    print(f"endpoint: {endpoint}")
    print(f"keys: priv={key['private_key'][:10]}… peer={key['peer_public_key'][:10]}…")

    good = []
    with tempfile.TemporaryDirectory(prefix="warp-xray-") as td:
        tmp = Path(td)
        for name, outbound in variants(key, endpoint).items():
            ok, detail = run(args.xray, outbound, tmp, name)
            print(f"{'PASS' if ok else 'FAIL'}  {name:<24} {detail}")
            if ok:
                good.append(name)
                (HERE / "warp_outbound_working.json").write_text(
                    json.dumps(outbound, indent=2))
        if not good:
            print("\nهیچ قالبی جواب نداد — لاگ‌های نمونه:")
            for logfile in sorted(tmp.glob("*.log"))[:2]:
                print(f"--- {logfile.name} ---")
                print("\n".join(logfile.read_text(errors="ignore").splitlines()[-8:]))
    print(f"\n{len(good)} قالب کار می‌کند: {', '.join(good) or '—'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
