#!/usr/bin/env python3
"""Diagnose the local xray-core harness (used by CI)."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from parser import parse_subscription
from tester import _free_port, _wait_port, build_xray_config, download_xray, find_xray


def main() -> int:
    bin_path = find_xray() or download_xray(logger=print)
    print("binary:", bin_path)
    if not bin_path:
        return 1

    r = subprocess.run([bin_path, "version"], capture_output=True, text=True)
    print("version rc:", r.returncode)
    print("version out:", (r.stdout or "").strip()[:300])
    print("version err:", (r.stderr or "").strip()[:300])

    # 1) minimal socks inbound + freedom outbound
    port = _free_port()
    minimal = {
        "log": {"loglevel": "warning"},
        "inbounds": [{"tag": "socks-in", "listen": "127.0.0.1", "port": port,
                      "protocol": "socks", "settings": {"auth": "noauth", "udp": True}}],
        "outbounds": [{"tag": "direct", "protocol": "freedom"}],
    }
    with tempfile.TemporaryDirectory() as tmp:
        conf = Path(tmp) / "minimal.json"
        conf.write_text(json.dumps(minimal), encoding="utf-8")
        proc = subprocess.Popen([bin_path, "run", "-c", str(conf)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        opened = _wait_port(port, 8)
        print("minimal config -> socks port opened:", opened)
        proc.terminate()
        try:
            out, err = proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate()
        print("minimal stdout:", (out or "").strip()[:500])
        print("minimal stderr:", (err or "").strip()[:500])

    # 2) a real config from the first source
    cfgs = parse_subscription(
        Path(__file__).resolve().parent.joinpath("cache", "penvpn-top.txt")
        .read_text(encoding="utf-8", errors="ignore")) \
        if Path(__file__).resolve().parent.joinpath("cache", "penvpn-top.txt").exists() else []
    if not cfgs:
        print("no cached configs to diagnose")
        return 0
    cfg = cfgs[0]
    port = _free_port()
    full = build_xray_config(cfg, port)
    with tempfile.TemporaryDirectory() as tmp:
        conf = Path(tmp) / "real.json"
        conf.write_text(json.dumps(full), encoding="utf-8")
        print("real config protocol:", cfg.protocol, cfg.address, cfg.port)
        proc = subprocess.Popen([bin_path, "run", "-c", str(conf)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        opened = _wait_port(port, 8)
        print("real config -> socks port opened:", opened)
        proc.terminate()
        try:
            out, err = proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate()
        print("real stdout:", (out or "").strip()[:800])
        print("real stderr:", (err or "").strip()[:800])
    return 0


if __name__ == "__main__":
    sys.exit(main())
