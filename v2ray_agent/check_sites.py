#!/usr/bin/env python3
"""Live-test V2Ray configs with xray-core against Google, Telegram, Gemini, YouTube, TikTok, Instagram.

Note: ping is measured from wherever this script runs (on CI that is a GitHub
Actions runner, NOT inside Iran/Karaj). Run it on your own machine in Iran to
get true Iran ping.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from collector import collect
from parser import Config
from sources import SOURCES
from tester import _free_port, _wait_port, build_xray_config, download_xray, find_xray

SITES = [
    ("google",    "https://www.google.com/generate_204"),
    ("youtube",   "https://www.youtube.com/generate_204"),
    ("telegram",  "https://telegram.org/"),
    ("gemini",    "https://gemini.google.com/"),
    ("tiktok",    "https://www.tiktok.com/"),
    ("instagram", "https://www.instagram.com/"),
]
OK_CODES = {200, 204, 301, 302, 303, 307, 308}


def _curl_status(port: int, url: str, timeout: int = 6) -> tuple[bool, int, int]:
    cmd = [
        "curl", "-sS", "-o", "/dev/null",
        "-w", "%{http_code} %{time_total}",
        "-m", str(timeout),
        "-x", f"socks5h://127.0.0.1:{port}",
        "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36",
        url,
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 2)
    except Exception:
        return False, 0, 0
    parts = (r.stdout or "").strip().split()
    if len(parts) < 2:
        return False, 0, 0
    try:
        code = int(parts[0])
        ms = int(float(parts[1]) * 1000)
    except ValueError:
        return False, 0, 0
    return (code in OK_CODES), code, ms


def test_config_sites(bin_path: str, cfg: Config, timeout: int = 6) -> dict | None:
    port = _free_port()
    try:
        conf = build_xray_config(cfg, port)
    except Exception:
        return None
    with tempfile.TemporaryDirectory(prefix="xraysite-") as tmp:
        conf_path = Path(tmp) / "config.json"
        conf_path.write_text(json.dumps(conf), encoding="utf-8")
        proc = subprocess.Popen(
            [bin_path, "run", "-c", str(conf_path)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        try:
            if not _wait_port(port, timeout=5):
                return None
            # Quick gate: must pass Google first before checking all 6 sites
            ok, code, google_ms = _curl_status(port, SITES[0][1], timeout=timeout)
            if not ok:
                return None
            results = {"google": {"ok": True, "code": code, "ms": google_ms}}
            all_ok = True
            for name, url in SITES[1:]:
                s_ok, s_code, s_ms = _curl_status(port, url, timeout=timeout)
                results[name] = {"ok": s_ok, "code": s_code, "ms": s_ms}
                if not s_ok:
                    all_ok = False
            if not all_ok:
                return None
            return {
                "protocol": cfg.protocol,
                "name": cfg.display_name,
                "address": cfg.address,
                "port": cfg.port,
                "link": cfg.raw,
                "sources": list(cfg.extra.get("sources") or []),
                "ping_ms": google_ms,
                "sites": results,
            }
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()


def main() -> int:
    source_ids = [s.strip() for s in os.environ.get(
        "SOURCES", "radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,radikal-verified"
    ).split(",") if s.strip()]
    max_test = int(os.environ.get("MAX_TEST", "120"))
    want = int(os.environ.get("WANT", "15"))
    timeout = int(os.environ.get("TIMEOUT", "6"))
    max_ping = int(os.environ.get("MAX_PING_MS", "9999"))

    bin_path = find_xray() or download_xray(logger=print)
    if not bin_path:
        print("xray-core unavailable", file=sys.stderr)
        return 1

    by_id = {s.id: s for s in SOURCES}
    sources = [by_id[i] for i in source_ids if i in by_id]
    configs, _ = collect(sources, cache_dir=Path("cache"), logger=print)
    # Skip obviously broken/mislabeled shadowsocks configs
    candidates = [
        c for c in configs
        if not (c.protocol == "ss" and (not c.method or c.method == "none" or c.method.startswith("mlkem")))
    ]
    print(f"checking up to {min(len(candidates), max_test)} candidates for ALL 6 sites (target {want}) ...")

    winners: list[dict] = []
    t0 = time.monotonic()
    for i, cfg in enumerate(candidates[:max_test], 1):
        res = test_config_sites(bin_path, cfg, timeout=timeout)
        if res:
            winners.append(res)
            sites_str = " ".join(f"{k}:{v['code']}/{v['ms']}ms" for k, v in res["sites"].items())
            print(f"  [{i}/{min(len(candidates), max_test)}] PASS #{len(winners)} {cfg.protocol:<6} {cfg.address}:{cfg.port} {sites_str}", flush=True)
            if len(winners) >= want:
                break
        elif i % 10 == 0:
            print(f"  [{i}/{min(len(candidates), max_test)}] ... {len(winners)} full-pass so far ({time.monotonic()-t0:.0f}s)", flush=True)

    winners.sort(key=lambda r: r["ping_ms"])
    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)
    (out_dir / "site_winners.json").write_text(
        json.dumps({"tested_from": os.environ.get("TESTED_FROM", "GitHub Actions runner (ubuntu-latest)"),
                    "sites": [s[0] for s in SITES],
                    "count": len(winners),
                    "winners": winners}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"DONE in {time.monotonic()-t0:.1f}s — {len(winners)} config(s) passed ALL 6 sites")
    return 0


if __name__ == "__main__":
    sys.exit(main())
