#!/usr/bin/env python3
"""Rebuild every published artifact from the freshest sources.

Run by .github/workflows/refresh-all.yml. Each output is derived, never hand
edited, so one run keeps all the links consistent:

  main:v2ray_agent/sub_personal.txt  → v2box_sub.txt (base64) + v2box_first_link.txt
  sub_stable.txt + sub.txt           → resilient_singbox.json (+ _xray.json with --xray)
  free_server/warp_fast*.conf        → free_server/warp_profile.json
"""
from __future__ import annotations

import argparse
import base64
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "AbolfazlVahedxyz/my_project"
FRESH_LIST = (f"https://raw.githubusercontent.com/{REPO}/main/"
              "v2ray_agent/sub_personal.txt")


def fetch(url: str, timeout: int = 30) -> str | None:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.read().decode("utf-8", "replace")
    except Exception as exc:  # network hiccup must not kill the refresh
        print(f"  ! {url}: {exc}")
        return None


def refresh_v2box() -> int:
    text = fetch(FRESH_LIST)
    if not text:
        return 0
    links = [line.strip() for line in text.splitlines()
             if line.strip().startswith(("vless://", "vmess://", "trojan://", "ss://"))]
    if not links:
        return 0
    payload = ("\n".join(links) + "\n").encode()
    (ROOT / "v2box_sub.txt").write_bytes(base64.b64encode(payload))
    (ROOT / "v2box_first_link.txt").write_text(links[0] + "\n", encoding="utf-8")
    print(f"  v2box: {len(links)} کانفیگ")
    return len(links)


def refresh_resilient(xray: bool) -> bool:
    # The freshest list wins: main/sub_personal.txt is rebuilt every five
    # minutes, the local sub_*.txt files are snapshots from days ago. Building
    # the anti-drop profiles from the fresh one is the whole point of the loop.
    subs = []
    fresh = fetch(FRESH_LIST)
    if fresh:
        links = [line.strip() for line in fresh.splitlines()
                 if line.strip().startswith(("vless://", "vmess://", "trojan://", "ss://"))]
        if links:
            fresh_path = ROOT / "sub_fresh.txt"
            fresh_path.write_text("\n".join(links) + "\n", encoding="utf-8")
            subs.append(str(fresh_path))
            print(f"  fresh source: {len(links)} کانفیگ از main")
    subs += [str(ROOT / "sub_stable.txt")]
    subs = [p for p in subs if Path(p).exists()]
    if not subs:
        return False
    cmd = [sys.executable, str(ROOT / "build_resilient.py"), "--limit", "40"]
    for sub in subs:
        cmd += ["--sub", sub]
    if xray:
        cmd.append("--xray")
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    print("  " + (out.stdout or out.stderr).strip().splitlines()[0] if (out.stdout or out.stderr) else "  resilient: خروجی نداشت")
    return out.returncode == 0


def refresh_warp_profile() -> bool:
    confs = [ROOT / "free_server" / name
             for name in ("warp_fast.conf", "warp_fast2.conf", "warp_fast3.conf")]
    confs = [c for c in confs if c.exists()]
    if not confs:
        return False
    cmd = [sys.executable, str(ROOT / "build_warp_profile.py"),
           "--conf", str(confs[0]), "--out", str(ROOT / "free_server" / "warp_profile.json")]
    if len(confs) > 1:
        cmd += ["--more"] + [str(c) for c in confs[1:]]
    out = subprocess.run(cmd, capture_output=True, text=True)
    print("  warp profile: " + ("OK" if out.returncode == 0 else (out.stderr or "")[:120]))
    return out.returncode == 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--xray", action="store_true", help="also build resilient_xray.json")
    ap.add_argument("--tick", default=str(ROOT / ".refresh-tick"))
    args = ap.parse_args()

    print(datetime.now(timezone.utc).isoformat())
    refresh_v2box()
    refresh_resilient(args.xray)
    refresh_warp_profile()

    Path(args.tick).write_text(datetime.now(timezone.utc).isoformat() + "\n",
                               encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
