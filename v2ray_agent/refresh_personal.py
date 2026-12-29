#!/usr/bin/env python3
"""Refresh the personal subscription list (every 5 minutes).

The hourly "deep" run discovers new servers and measures how reachable they
are from inside Iran.  This script is the fast companion: it re-tests the
configs that are currently published and rebuilds a **personal** list that is
ranked for one user only.

What makes the personal list different from the generic ``sub.txt``:

* it only contains configs that are alive *right now* (the deep run's result
  may be up to an hour old),
* it is ranked with the personal weighting — low latency from Iran (gaming),
  a fast Telegram CDN, and a non-Iranian exit,
* it drops transports that many mobile clients (v2rayNG) cannot use,
* it keeps a fixed, small size so the client never has to churn through
  dozens of dead servers.

The Iranian RTT comes from the cache written by ``iran_check.py`` (the deep
run), so this script makes **no** requests to the rate limited public API.

Output: ``v2ray_agent/sub_personal.txt`` and ``out/personal_winners.json``.
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_sites import test_config_sites
from iran_check import IranChecker
from parser import parse_share_link
from tester import download_xray, find_xray

ROOT = Path(__file__).resolve().parent
PERSONAL_PATH = ROOT / "sub_personal.txt"
SOURCE_LISTS = [ROOT / "sub.txt"]
OUT_DIR = ROOT / "out"


def load_candidates() -> list:
    """Parse the currently published links back into config objects."""
    cfgs = []
    seen = set()
    for path in SOURCE_LISTS:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line in seen:
                continue
            cfg = parse_share_link(line, source="personal")
            if cfg is None:
                continue
            seen.add(line)
            cfgs.append(cfg)
    return cfgs


def personal_score(w: dict) -> float:
    """Lower is better.  Gaming first, then Telegram, then raw speed."""
    iran = w.get("iran_rtt_ms")
    iran = iran if iran is not None else 800
    tg = w.get("tg_mbps") or 0
    all_mbps = w.get("mbps") or 0
    quality = min(tg, all_mbps)
    return round(iran + 1200 / max(min(quality, 40), 0.5)
                 + 200 / max(w.get("ping_ms", 500), 50), 1)


def main() -> int:
    t0 = time.monotonic()
    min_mbps = float(os.environ.get("MIN_MBPS", "1.5"))
    want = int(os.environ.get("PERSONAL_WANT", "25"))
    timeout = int(os.environ.get("TIMEOUT", "8"))
    workers = int(os.environ.get("WORKERS", "8"))

    bin_path = find_xray() or download_xray(logger=print)
    if not bin_path:
        print("xray-core unavailable", file=sys.stderr)
        return 1

    candidates = load_candidates()
    print(f"re-testing {len(candidates)} published config(s) ...", flush=True)
    if not candidates:
        print("nothing published yet — nothing to refresh")
        return 0

    # Iranian RTT comes from the cache the deep run maintains
    cache = IranChecker(cache_path=ROOT / "cache" / "iran_reach.json")._load_cache()

    alive: list[dict] = []
    dead = 0

    def work(cfg):
        try:
            return test_config_sites(bin_path, cfg, timeout=timeout, min_mbps=min_mbps)
        except Exception:
            return None, "exception"

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(work, c) for c in candidates]
        for i, fut in enumerate(as_completed(futures), 1):
            res, reason = fut.result()
            if res is None:
                dead += 1
                continue
            info = cache.get(f"{res['address']}:{res['port']}", {})
            res["iran_rtt_ms"] = info.get("rtt_ms")
            res["iran_reachable"] = bool(info.get("reachable"))
            res["score"] = personal_score(res)
            alive.append(res)
            print(f"  [{i}/{len(candidates)}] alive {res['protocol']:<6} "
                  f"{res['address']}:{res['port']} exit={res['exit_country']} "
                  f"IR={res['iran_rtt_ms']}ms tg={res['tg_mbps']}Mbps "
                  f"all={res['mbps']}Mbps score={res['score']}", flush=True)

    alive.sort(key=lambda r: r["score"])
    winners = alive[:want]

    links = [w["link"].strip() for w in winners if w.get("link")]
    if links:
        tmp = PERSONAL_PATH.with_suffix(".txt.tmp")
        tmp.write_text("\n".join(links) + "\n", encoding="utf-8")
        tmp.replace(PERSONAL_PATH)

    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "personal_winners.json").write_text(json.dumps({
        "checked": len(candidates),
        "alive": len(alive),
        "dead": dead,
        "count": len(winners),
        "personal_url": os.environ.get("PERSONAL_SUB_URL", ""),
        "winners": winners,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"personal list: {len(winners)} alive config(s) written to "
          f"{PERSONAL_PATH.name} ({dead} dead dropped, "
          f"{time.monotonic()-t0:.0f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
