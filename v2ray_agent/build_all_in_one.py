#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_all_in_one.py — همهٔ کانفیگ‌های تأییدشده و کاندیدها را در **یک فایل/یک لینک** جمع می‌کند.

• کانفیگ‌هایی که تست واقعی تونل را پاس کرده‌اند اول می‌آیند و با «✔» در نامشان علامت می‌خورند.
• بقیه (کاندیدهای تأییدنشده) بعد از آن‌ها می‌آیند.
• تکراری‌ها بر اساس (پروتکل، میزبان، پورت، اعتبارنامه) حذف می‌شوند.

    python3 build_all_in_one.py --verified sub.txt --candidates ../vpn_merge/merged/merged_v2ray.txt \
        --out sub_all.txt
"""
from __future__ import annotations

import argparse
import base64
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from merge_configs import parse_uri  # noqa: E402


def mark(line: str) -> str:
    """برچسب «✔» را به نام کانفیگ اضافه می‌کند (بدون دست‌زدن به بقیهٔ URI)."""
    if line.startswith("vmess://"):
        body = line[len("vmess://"):]
        try:
            obj = json.loads(base64.b64decode(body + "=" * (-len(body) % 4)).decode())
        except Exception:
            return line
        ps = str(obj.get("ps", ""))
        if not ps.startswith("✔"):
            obj["ps"] = "✔ " + ps
        enc = base64.b64encode(json.dumps(obj, ensure_ascii=False).encode()).decode()
        return "vmess://" + enc
    if "#" in line:
        head, frag = line.split("#", 1)
    else:
        head, frag = line, ""
    remark = urllib.parse.unquote(frag)
    if not remark.startswith("✔"):
        remark = "✔ " + remark
    return head + "#" + urllib.parse.quote(remark, safe="")


def load(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if "://" in ln]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verified", default="sub.txt")
    ap.add_argument("--candidates", default="../vpn_merge/merged/merged_v2ray.txt")
    ap.add_argument("--out", default="sub_all.txt")
    args = ap.parse_args(argv)

    out: list[str] = []
    seen: set[tuple] = set()
    stats = {"verified": 0, "verified_dup": 0, "candidate": 0, "candidate_dup": 0, "bad": 0}

    for group, path in (("verified", Path(args.verified)), ("candidate", Path(args.candidates))):
        for line in load(path):
            cfg = parse_uri(line)
            if cfg is None:
                stats["bad"] += 1
                continue
            if cfg.key in seen:
                stats[f"{group}_dup"] += 1
                continue
            seen.add(cfg.key)
            stats[group] += 1
            out.append(mark(line) if group == "verified" else line)

    Path(args.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{args.out}: {len(out)} unique configs "
          f"(verified {stats['verified']} + candidates {stats['candidate']}; "
          f"dups {stats['verified_dup'] + stats['candidate_dup']}, bad {stats['bad']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
