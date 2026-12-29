#!/usr/bin/env python3
"""Refresh the personal subscription list — Iran + Instagram hard gates.

Why this rewrite exists
-----------------------
The previous personal list was *not* personal and did not ping from
Iran, for three concrete reasons:

1. It re-tested configs through an xray tunnel on a GitHub runner
   (outside Iran) and read the Iranian RTT from a cache that could be
   24 hours old.  A config that answered in Virginia was published
   even when **no Iranian node could reach it at all**.
2. ``sub.txt`` itself was filled from the first sources in line
   (~3400 public Raydikal configs), so the "personal" list was the
   same public servers everybody else gets.
3. The 5-minute workflow re-ran six site checks plus two big
   throughput probes per config, took >5 minutes, and then cancelled
   *itself* (self-dispatch + ``cancel-in-progress``), so the list
   that reached the phone was whatever stale file was already there.

Hard gates now (a config must pass ALL of them to be published):

* **Fresh Iran reachability** — TCP connect from check-host.net nodes
  *inside Iran* (Tehran), checked seconds ago (cache TTL 15 min),
  from at least ``MIN_IRAN_NODES`` (default 2) nodes, with an RTT.
* **Real Instagram through the tunnel** — an actual xray-core tunnel
  fetches ``https://www.instagram.com/`` and gets HTTP 200 with real
  Instagram content (marker check, no size fallback), plus a working
  ``generate_204`` latency probe.
* **Non-Iranian exit** — the tunnel's exit country is not IR
  (an Iranian exit is useless for Instagram/TikTok).

Ranking is by the *Iranian* RTT first — that is the "ping" the user
sees in the app when a config works.  Display names are rewritten to
``[IR 85ms IG✓] <original name>`` so the ping is visible in v2rayNG
before connecting.

Running it on a line inside Iran
--------------------------------
On the GitHub runner the tunnel test necessarily originates outside
Iran; check-host supplies the Iranian vantage point for the network
path.  If you run this script yourself on your own connection in
Iran (Karaj, Termux, your PC), set ``SKIP_IRAN_CHECK=1`` — then the
tunnel test itself originates from your ISP and only configs that
open Instagram *on your line* survive.  That is the definitive test.

Output: ``v2ray_agent/sub_personal.txt``, ``out/personal_winners.json``
and ``out/personal_report.md``.  If nothing passes, the previous file
is kept untouched (never emptied, never filled with unverified
configs) and the report says so.
"""
from __future__ import annotations

import base64
import json
import re
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote, unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_sites import test_config_instagram
from iran_check import IranChecker
from parser import parse_share_link
from tester import download_xray, find_xray

ROOT = Path(__file__).resolve().parent
PERSONAL_PATH = ROOT / "sub_personal.txt"
SOURCE_LISTS = [ROOT / "sub.txt", ROOT / "sub_personal.txt"]
OUT_DIR = ROOT / "out"


# ---------------------------------------------------------------------- #
# link labelling: "[IR 85ms IG✓] original name" visible in the app
# ---------------------------------------------------------------------- #
_OLD_PREFIX_RE = re.compile(r"^(\[(?:IR|LOCAL) [^\]]+\]\s*)+")


def labelled_link(cfg, iran_rtt_ms, ig_marks: str = "✓", tag: str = "IR") -> str:
    """Return the share link with a fresh IR-ping prefix in its name.

    Re-labelling a link from a previous refresh must *replace* the old
    prefix, not stack a second one (vmess links did exactly that).
    """
    rtt = f"{iran_rtt_ms:.0f}ms" if iran_rtt_ms is not None else "?ms"
    prefix = f"[{tag} {rtt} IG{ig_marks}] "
    raw = (cfg.raw or "").strip()
    if cfg.protocol == "vmess":
        # vmess links are base64(JSON) with no fragment — rewrite "ps".
        try:
            body = raw[len("vmess://"):]
            body += "=" * (-len(body) % 4)
            data = json.loads(base64.b64decode(body).decode("utf-8"))
            old = _OLD_PREFIX_RE.sub("", str(data.get("ps") or cfg.display_name))
            data["ps"] = prefix + old
            return "vmess://" + base64.b64encode(
                json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
        except Exception:
            return raw
    base, _, frag = raw.partition("#")
    name = unquote(frag) if frag else cfg.display_name
    name = _OLD_PREFIX_RE.sub("", name)
    return f"{base}#{quote(prefix + name, safe='')}"


def load_candidates(cap: int) -> list:
    """Parse the currently published links (deep list + personal list)."""
    cfgs = []
    seen_lines: set[str] = set()
    seen_keys: set[str] = set()
    for path in SOURCE_LISTS:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line in seen_lines:
                continue
            cfg = parse_share_link(line, source="personal")
            if cfg is None:
                continue
            seen_lines.add(line)
            # The same server appears both unlabelled (sub.txt) and
            # labelled "[IR .. IG✓] ..." (previous personal list):
            # de-duplicate by config identity, not by raw string.
            if cfg.key in seen_keys:
                continue
            seen_keys.add(cfg.key)
            cfgs.append(cfg)
    return cfgs[:cap]


def personal_score(w: dict) -> float:
    """Lower is better: Iranian RTT first, then tunnel latency."""
    iran = w.get("iran_rtt_ms")
    iran = float(iran) if iran is not None else 3000.0
    return round(iran + 0.25 * float(w.get("ping_ms") or 1500), 1)


def write_report(payload: dict) -> None:
    lines = [
        "# Personal subscription report",
        "",
        f"* checked_at: {payload.get('checked_at')}",
        f"* candidates: {payload.get('checked')} | "
        f"Iran-reachable (fresh, >={payload.get('min_iran_nodes')} nodes): "
        f"{payload.get('iran_ok_count')} | published: {payload.get('count')}",
        f"* skip_iran_check (local line inside Iran): {payload.get('skip_iran_check')}",
        f"* rejects: {payload.get('rejects')}",
        "",
        "| # | proto | server | exit | IR ping | tunnel ping | IG ms | score |",
        "|---|-------|--------|------|---------|-------------|-------|-------|",
    ]
    for i, w in enumerate(payload.get("winners") or [], 1):
        ig = (w.get("sites") or {}).get("instagram") or {}
        lines.append(
            f"| {i} | {w['protocol']} | {w['address']}:{w['port']} | "
            f"{w.get('exit_country')} | {w.get('iran_rtt_ms')}ms | "
            f"{w.get('ping_ms')}ms | {ig.get('ms', '—')}ms | {w.get('score')} |")
    (OUT_DIR / "personal_report.md").write_text("\n".join(lines) + "\n",
                                                encoding="utf-8")


def main() -> int:
    t0 = time.monotonic()
    want = int(os.environ.get("PERSONAL_WANT", "20"))
    timeout = int(os.environ.get("TIMEOUT", "10"))
    workers = int(os.environ.get("WORKERS", "8"))
    min_iran_nodes = int(os.environ.get("MIN_IRAN_NODES", "2"))
    cap = int(os.environ.get("PERSONAL_CANDIDATES", "80"))
    skip_iran = os.environ.get("SKIP_IRAN_CHECK", "") not in (
        "", "0", "false", "no")

    bin_path = find_xray() or download_xray(logger=print)
    if not bin_path:
        print("xray-core unavailable", file=sys.stderr)
        return 1

    candidates = load_candidates(cap)
    print(f"re-testing {len(candidates)} published config(s) "
          f"(Iran gate {'SKIPPED — local line' if skip_iran else 'fresh'}, "
          f">= {min_iran_nodes} IR node(s), Instagram required) ...",
          flush=True)
    if not candidates:
        print("nothing published yet — nothing to refresh")
        return 0

    rejects: dict[str, int] = {}

    def reject(reason: str) -> None:
        rejects[reason] = rejects.get(reason, 0) + 1

    # ------------------------------------------------------------------ #
    # gate 1 — fresh reachability from inside Iran
    # ------------------------------------------------------------------ #
    iran_info: dict[str, dict] = {}
    if skip_iran:
        pool = candidates
        iran_ok_count = len(candidates)
    else:
        checker = IranChecker(
            logger=print,
            cache_path=ROOT / "cache" / "iran_reach.json",
            cache_ttl=int(os.environ.get("IRAN_CACHE_TTL", "900")),
        )
        targets = list({(c.address, int(c.port)) for c in candidates})
        iran_info = checker.check_many(targets)
        pool = []
        for cfg in candidates:
            info = iran_info.get(f"{cfg.address}:{cfg.port}", {})
            if info.get("reachable") and int(info.get("ok") or 0) >= min_iran_nodes:
                pool.append(cfg)
            elif info.get("checked"):
                reject("iran:unreachable")
                print(f"  IR✗ {cfg.protocol} {cfg.address}:{cfg.port} "
                      f"not reachable from Iran nodes", flush=True)
            else:
                reject("iran:unknown")
                print(f"  IR? {cfg.protocol} {cfg.address}:{cfg.port} "
                      f"check-host gave no answer — not published", flush=True)
        iran_ok_count = len(pool)
        print(f"gate 1 (Iran): {iran_ok_count}/{len(candidates)} config(s) "
              f"reachable from >= {min_iran_nodes} Iranian node(s)", flush=True)

    if not pool:
        payload = {
            "checked_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
            "checked": len(candidates), "iran_ok_count": 0, "count": 0,
            "min_iran_nodes": min_iran_nodes, "skip_iran_check": skip_iran,
            "rejects": rejects, "winners": [], "kept_previous": True,
        }
        OUT_DIR.mkdir(exist_ok=True)
        (OUT_DIR / "personal_winners.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        write_report(payload)
        print("gate 1: nothing reachable from Iran — keeping the previous "
              "sub_personal.txt unchanged instead of publishing dead configs")
        return 2

    # ------------------------------------------------------------------ #
    # gate 2 — real tunnel to Instagram
    # ------------------------------------------------------------------ #
    alive: list[dict] = []

    def work(cfg):
        try:
            res, reason = test_config_instagram(
                bin_path, cfg, timeout=timeout, confirmations=2)
            return cfg, res, reason
        except Exception:
            return cfg, None, "exception"

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(work, c) for c in pool]
        for fut in as_completed(futures):
            cfg, res, reason = fut.result()
            if res is None:
                reject(reason or "unknown")
                continue
            info = iran_info.get(f"{res['address']}:{res['port']}", {})
            res["iran_rtt_ms"] = info.get("rtt_ms")
            res["iran_ok"] = int(info.get("ok") or 0)
            res["iran_reachable"] = True if skip_iran else bool(
                info.get("reachable"))
            res["score"] = personal_score(res)
            alive.append(res)
            ig_ms = (res.get("sites") or {}).get("instagram", {}).get("ms")
            print(f"  IG✓ {res['protocol']:<6} {res['address']}:{res['port']} "
                  f"exit={res['exit_country']} IR={res['iran_rtt_ms']}ms "
                  f"tunnel={res['ping_ms']}ms ig={ig_ms}ms", flush=True)

    alive.sort(key=lambda r: r["score"])
    # Quality ceilings + de-duplication (same rules as personal_agent):
    # one entry per server, Iranian RTT and tunnel ping must be usable.
    max_ir_rtt = int(os.environ.get("MAX_IR_RTT_MS", "800"))
    max_tunnel = int(os.environ.get("MAX_TUNNEL_PING_MS", "2000"))
    uniq: list[dict] = []
    seen_w: set[str] = set()
    seen_srv: set[tuple] = set()
    for w in alive:
        if not skip_iran and w.get("iran_rtt_ms") is not None \
                and w["iran_rtt_ms"] > max_ir_rtt:
            reject("iran:too_slow")
            continue
        if (w.get("ping_ms") or 0) > max_tunnel:
            reject("tunnel:too_slow")
            continue
        c = parse_share_link(w["link"], source="personal")
        key = c.key if c is not None else w["link"]
        srv = (w["address"], w["port"])
        if key in seen_w or srv in seen_srv:
            reject("duplicate")
            continue
        seen_w.add(key)
        seen_srv.add(srv)
        uniq.append(w)
    winners = uniq[:want]

    if winners:
        links = []
        for w in winners:
            cfg = parse_share_link(w["link"], source="personal")
            links.append(labelled_link(cfg, w.get("iran_rtt_ms"),
                                       ig_marks="✓✓")
                         if cfg is not None else w["link"].strip())
        tmp = PERSONAL_PATH.with_suffix(".txt.tmp")
        tmp.write_text("\n".join(links) + "\n", encoding="utf-8")
        tmp.replace(PERSONAL_PATH)
    else:
        print("gate 2: no config opened Instagram — keeping the previous "
              "sub_personal.txt unchanged")

    payload = {
        "checked_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "checked": len(candidates),
        "iran_ok_count": iran_ok_count,
        "count": len(winners),
        "min_iran_nodes": 0 if skip_iran else min_iran_nodes,
        "skip_iran_check": skip_iran,
        "instagram_required": True,
        "rejects": rejects,
        "kept_previous": not bool(winners),
        "personal_url": os.environ.get("PERSONAL_SUB_URL", ""),
        "winners": winners,
    }
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "personal_winners.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_report(payload)

    print(f"personal list: {len(winners)} config(s) that are reachable from "
          f"Iran AND open Instagram written to {PERSONAL_PATH.name} "
          f"(rejects: {rejects}, {time.monotonic()-t0:.0f}s)", flush=True)
    return 0 if winners else 2


if __name__ == "__main__":
    sys.exit(main())
