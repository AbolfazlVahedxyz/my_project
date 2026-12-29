#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""survivors_history.py — فقط کانفیگ‌هایی را منتشر می‌کند که در چند اجرای مستقل
تست را پاس کرده‌اند.

CI هر اجرا فایل ``ci-results/history/<timestamp>.json`` را نگه می‌دارد؛ اینجا
برای هر کانفیگ شمرده می‌شود در چند اجرا (اجراهای مختلف، ساعت‌های مختلف، لیست
کاندیدهای مختلف) زنده بوده است.  آن‌هایی که ``MIN_RUNS`` (پیش‌فرض ۲) یا بیشتر
دوام آورده‌اند در ``sub_stable.txt`` نوشته می‌شوند.

    python3 survivors_history.py --history ../ci-results/history --out sub_stable.txt
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from merge_configs import parse_uri  # noqa: E402


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--history", default="../ci-results/history")
    ap.add_argument("--current", default="../ci-results/site_winners.json")
    ap.add_argument("--out", default="sub_stable.txt")
    ap.add_argument("--min-runs", type=int, default=2)
    args = ap.parse_args(argv)

    files = sorted(Path(args.history).glob("*.json"))
    cur = Path(args.current)
    if cur.exists():
        files.append(cur)

    seen_runs: dict[tuple, set[int]] = defaultdict(set)
    meta: dict[tuple, dict] = {}
    for idx, f in enumerate(files):
        try:
            rows = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(rows, list):
            items = rows
        else:
            items = rows.get("winners") or rows.get("configs") or []
        for row in items:
            link = row.get("link") or row.get("uri") or ""
            cfg = parse_uri(link)
            if cfg is None:
                continue
            seen_runs[cfg.key].add(idx)
            m = meta.setdefault(cfg.key, {"link": link, "pings": [], "mbps": [], "ir": []})
            if row.get("ping_ms"):
                m["pings"].append(row["ping_ms"])
            if row.get("mbps"):
                m["mbps"].append(row["mbps"])
            if row.get("iran_rtt_ms"):
                m["ir"].append(row["iran_rtt_ms"])

    kept = [(k, v) for k, v in seen_runs.items() if len(v) >= args.min_runs]
    kept.sort(key=lambda kv: (statistics.median(meta[kv[0]]["ir"]) if meta[kv[0]]["ir"] else 10**6,
                              -len(kv[1])))
    lines = [meta[k]["link"] for k, _ in kept]
    Path(args.out).write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    print(f"{len(files)} run file(s) → {len(kept)} config(s) survived >= {args.min_runs} runs "
          f"→ {args.out}")
    for k, v in kept[:20]:
        m = meta[k]
        ping = f"{statistics.median(m['pings']):.0f}ms" if m["pings"] else "?"
        mbps = f"{statistics.median(m['mbps']):.1f}Mbps" if m["mbps"] else "?"
        print(f"  {len(v)}x  {k[0]:<7} {k[1]}:{k[2]:<6} {ping:<8} {mbps}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
