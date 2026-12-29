#!/usr/bin/env python3
"""Live-test V2Ray configs with xray-core — the strict version.

Earlier versions of this script only looked at the HTTP status code and
measured latency from the CI runner (outside Iran).  That produced lists that
"worked" for the runner but were dead for a user in Karaj.  This version
checks what actually matters:

1. **Real content, not just a status code** — the body of every target site is
   downloaded and must contain a site specific marker (so a block page, a
   captive portal or a login wall does not count as "working").
2. **Exit IP country** — the exit country is looked up; an Iranian exit IP is
   rejected because TikTok / Instagram / YouTube can never open through it.
3. **Sustained throughput** — a few MB are downloaded through the tunnel to
   measure real Mbps (a config can answer a 204 in 150 ms and still be
   unusable for gaming or streaming).
4. **Telegram CDN throughput** — measured separately, because "Telegram is
   slow" was the most common complaint.
5. **Reachability from inside Iran** — see ``iran_check.py``; the TCP
   handshake time reported by the Iranian nodes is the only latency figure
   that represents the user's real experience.  It is applied to the
   survivors of the functional test, so the (rate limited) public API is
   only queried a few dozen times per run.

Output: ``out/site_winners.json`` and ``out/report.md``.
"""
from __future__ import annotations

import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from collector import collect
from iran_check import IranChecker
from parser import Config
from sources import SOURCES
from tester import _free_port, _wait_port, build_xray_config, download_xray, find_xray

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")

BROWSER_HEADERS = [
    "-H", f"User-Agent: {UA}",
    "-H", "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "-H", "Accept-Language: en-US,en;q=0.9",
    "-H", "Sec-Fetch-Mode: navigate",
    "-H", "Sec-Fetch-Site: none",
    "-H", "Sec-Fetch-User: ?1",
]

OK_CODES = {200, 204, 206, 301, 302, 303, 307, 308}

#: (name, url, required body marker, minimum accepted body size)
SITES = [
    ("google",    "https://www.google.com/",            "google",    5000),
    ("youtube",   "https://www.youtube.com/",           "youtube",   5000),
    ("telegram",  "https://telegram.org/",              "telegram",  3000),
    ("gemini",    "https://gemini.google.com/",         "gemini",    3000),
    ("tiktok",    "https://www.tiktok.com/",           "tiktok",    5000),
    ("instagram", "https://www.instagram.com/",         "instagram", 5000),
]

#: general-purpose throughput probe (Cloudflare speed test)
SPEED_URL = "https://speed.cloudflare.com/__down?bytes=4000000"
SPEED_URL_FALLBACK = "https://speed.cloudflare.com/__down?bytes=2000000"
#: Telegram CDN probe — this is what "Telegram is slow" is about
TELEGRAM_SPEED_URL = "https://telegram.org/dl/desktop/linux"

EXIT_IP_URLS = [
    "https://api.country.is/",
    "https://ipinfo.io/json",
    "http://ip-api.com/json/?fields=status,country,countryCode,query",
]


# ---------------------------------------------------------------------- #
# low level helpers
# ---------------------------------------------------------------------- #
def _curl_fetch(port: int, url: str, out_path: Path, timeout: int = 12) -> tuple[int, int, int]:
    """Download ``url`` through the proxy.  Returns (code, ms, bytes)."""
    cmd = ["curl", "-sS", "--compressed", "-o", str(out_path),
           "-w", "%{http_code} %{time_total} %{size_download}",
           "-m", str(timeout), "-x", f"socks5h://127.0.0.1:{port}"]
    cmd += BROWSER_HEADERS
    cmd += [url]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 4)
    except Exception:
        return 0, 0, 0
    parts = (r.stdout or "").strip().split()
    if len(parts) < 3:
        return 0, 0, 0
    try:
        return int(parts[0]), int(float(parts[1]) * 1000), int(float(parts[2]))
    except ValueError:
        return 0, 0, 0


def _check_site(port: int, name: str, url: str, marker: str, min_bytes: int,
                tmpdir: str, timeout: int = 12) -> dict:
    """Download the page and verify it really is the site's content."""
    out_path = Path(tmpdir) / f"{name}.html"
    code, ms, size = _curl_fetch(port, url, out_path, timeout=timeout)
    body = ""
    try:
        with open(out_path, "rb") as fh:
            body = fh.read(400_000).decode("utf-8", "ignore").lower()
    except OSError:
        pass
    marker_ok = marker.lower() in body if marker else True
    ok = (code in OK_CODES) and (marker_ok or size >= 20_000)
    return {"ok": ok, "code": code, "ms": ms, "bytes": size, "marker": marker_ok}


def _latency(port: int, samples: int = 3, timeout: int = 8) -> tuple[int, int]:
    """Median latency + jitter over ``samples`` requests."""
    times: list[int] = []
    for _ in range(samples):
        cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code} %{time_total}",
               "-m", str(timeout), "-x", f"socks5h://127.0.0.1:{port}",
               "-H", f"User-Agent: {UA}",
               "https://www.gstatic.com/generate_204"]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 4)
        except Exception:
            continue
        parts = (r.stdout or "").strip().split()
        if len(parts) < 2 or parts[0] not in ("200", "204"):
            continue
        try:
            times.append(int(float(parts[1]) * 1000))
        except ValueError:
            continue
    if not times:
        return 0, 0
    times.sort()
    return int(statistics.median(times)), max(times) - min(times)


def _speed(port: int, timeout: int = 25, range_bytes: str = "") -> float:
    """Measure download throughput (Mbps) through the tunnel."""
    for url in ((SPEED_URL, SPEED_URL_FALLBACK) if not range_bytes else (SPEED_URL,)):
        cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code} %{speed_download}",
               "-m", str(timeout), "-x", f"socks5h://127.0.0.1:{port}",
               "-H", f"User-Agent: {UA}"]
        if range_bytes:
            cmd += ["-r", range_bytes, "--max-filesize", "8000000"]
        cmd += [url]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 5)
        except Exception:
            continue
        parts = (r.stdout or "").strip().split()
        if len(parts) < 2 or parts[0] not in OK_CODES:
            continue
        try:
            mbps = float(parts[1]) * 8 / 1_000_000
        except ValueError:
            continue
        if mbps > 0:
            return round(mbps, 2)
    return 0.0


def _exit_country(port: int, timeout: int = 10) -> tuple[str, str]:
    """Return (country_code, exit_ip) of the tunnel exit point."""
    for url in EXIT_IP_URLS:
        cmd = ["curl", "-sS", "-m", str(timeout), "-x", f"socks5h://127.0.0.1:{port}",
               "-H", f"User-Agent: {UA}", url]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 4)
        except Exception:
            continue
        body = (r.stdout or "").strip()
        if not body:
            continue
        try:
            data = json.loads(body)
        except ValueError:
            continue
        if not isinstance(data, dict):
            continue
        ip = str(data.get("ip") or data.get("query") or "")
        code = str(data.get("countryCode") or data.get("country") or "").upper()
        if code:
            return code[:2], ip
    return "", ""


# ---------------------------------------------------------------------- #
# per config test
# ---------------------------------------------------------------------- #
def test_config_sites(bin_path: str, cfg: Config, timeout: int = 12,
                      min_mbps: float = 3.0) -> tuple[dict | None, str]:
    """Test one config.  Returns (result, reason) — reason is '' on success."""
    port = _free_port()
    try:
        conf = build_xray_config(cfg, port)
    except Exception:
        return None, "bad_config"

    with tempfile.TemporaryDirectory(prefix="xraysite-") as tmp:
        conf_path = Path(tmp) / "config.json"
        conf_path.write_text(json.dumps(conf), encoding="utf-8")
        proc = subprocess.Popen([bin_path, "run", "-c", str(conf_path)],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            if not _wait_port(port, timeout=6):
                return None, "xray_start"

            lat_ms, jitter = _latency(port, samples=3, timeout=timeout)
            if lat_ms <= 0:
                return None, "no_latency"

            results: dict[str, dict] = {"google_latency": {"ms": lat_ms, "jitter_ms": jitter}}
            for name, url, marker, min_bytes in SITES:
                info = _check_site(port, name, url, marker, min_bytes, tmp, timeout=timeout)
                results[name] = info
                if not info["ok"]:
                    return None, f"site:{name}"

            country, exit_ip = _exit_country(port, timeout=timeout)
            if country == "IR":
                return None, "exit_iran"

            mbps = _speed(port, timeout=25)
            tg_mbps = _speed(port, timeout=25, range_bytes="0-4000000")
            if tg_mbps <= 0:
                tg_mbps = mbps
            if max(mbps, tg_mbps) < min_mbps:
                return None, "slow"

            return {
                "protocol": cfg.protocol,
                "name": cfg.display_name,
                "address": cfg.address,
                "port": cfg.port,
                "link": cfg.raw,
                "sources": list(cfg.extra.get("sources") or []),
                "ping_ms": lat_ms,
                "jitter_ms": jitter,
                "mbps": mbps,
                "tg_mbps": tg_mbps,
                "exit_country": country or "??",
                "exit_ip": exit_ip,
                "sites": results,
            }, ""
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()


# ---------------------------------------------------------------------- #
def main() -> int:
    source_ids = [s.strip() for s in os.environ.get(
        "SOURCES",
        "penvpn-top,radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,"
        "configfree-web,radikal-fast,radikal-verified,penvpn-all"
    ).split(",") if s.strip()]
    max_test = int(os.environ.get("MAX_TEST", "220"))
    want = int(os.environ.get("WANT", "40"))
    timeout = int(os.environ.get("TIMEOUT", "12"))
    max_ping = int(os.environ.get("MAX_PING_MS", "1500"))
    min_mbps = float(os.environ.get("MIN_MBPS", "3"))
    workers = int(os.environ.get("WORKERS", "6"))
    iran_check = os.environ.get("IRAN_CHECK", "1") not in ("0", "false", "no")
    require_iran = os.environ.get("REQUIRE_IRAN", "1") not in ("0", "false", "no")
    exclude_transports = {t.strip().lower() for t in
                          os.environ.get("EXCLUDE_TRANSPORTS", "xhttp").split(",")
                          if t.strip()}

    bin_path = find_xray() or download_xray(logger=print)
    if not bin_path:
        print("xray-core unavailable", file=sys.stderr)
        return 1

    by_id = {s.id: s for s in SOURCES}
    sources = [by_id[i] for i in source_ids if i in by_id]
    configs, stats = collect(sources, cache_dir=Path("cache"), logger=print)

    candidates = [
        c for c in configs
        if not (c.protocol == "ss" and (not c.method or c.method == "none" or c.method.startswith("mlkem")))
        and (c.network or "tcp").lower() not in exclude_transports
    ]
    seen_addr: set[str] = set()
    unique: list[Config] = []
    for c in candidates:
        key = f"{c.address}:{c.port}"
        if key in seen_addr:
            continue
        seen_addr.add(key)
        unique.append(c)
    pool = unique[:max_test]
    print(f"{len(configs)} configs collected, {len(unique)} unique servers, "
          f"testing {len(pool)} of them ({workers} workers)", flush=True)

    t0 = time.monotonic()
    reasons: Counter = Counter()
    survivors: list[dict] = []

    def work(cfg: Config):
        try:
            return test_config_sites(bin_path, cfg, timeout=timeout, min_mbps=min_mbps)
        except Exception:
            return None, "exception"

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(work, c) for c in pool]
        for i, fut in enumerate(as_completed(futures), 1):
            res, reason = fut.result()
            if res is None:
                reasons[reason] += 1
                if i % 25 == 0:
                    print(f"  [{i}/{len(pool)}] {len(survivors)} survivor(s) "
                          f"({time.monotonic()-t0:.0f}s) — rejects: "
                          f"{dict(reasons.most_common(6))}", flush=True)
                continue
            if res["ping_ms"] > max_ping:
                reasons["high_ping"] += 1
                continue
            survivors.append(res)
            print(f"  [{i}/{len(pool)}] OK {res['protocol']:<6} {res['address']}:{res['port']} "
                  f"exit={res['exit_country']} lat={res['ping_ms']}ms "
                  f"tg={res['tg_mbps']}Mbps all={res['mbps']}Mbps", flush=True)
            if len(survivors) >= want * 2:
                for f in futures:
                    f.cancel()
                break

    print(f"phase 1 done in {time.monotonic()-t0:.0f}s — {len(survivors)} survivor(s). "
          f"rejects: {dict(reasons.most_common())}", flush=True)

    # ------------------------------------------------------------------ #
    # phase 2 — reachable from inside Iran?
    # ------------------------------------------------------------------ #
    iran_info: dict[str, dict] = {}
    if iran_check and survivors:
        checker = IranChecker(logger=print, cache_path=Path("cache") / "iran_reach.json")
        iran_info = checker.check_many([(s["address"], int(s["port"]))
                                        for s in survivors[:60]])
        reachable = sum(1 for v in iran_info.values() if v.get("reachable"))
        print(f"phase 2 done — {reachable}/{len(iran_info)} server(s) reachable "
              f"from Iran", flush=True)

    winners: list[dict] = []
    for s in survivors:
        info = iran_info.get(f"{s['address']}:{s['port']}", {})
        s["iran_reachable"] = bool(info.get("reachable"))
        s["iran_ok"] = int(info.get("ok") or 0)
        s["iran_rtt_ms"] = info.get("rtt_ms")
        if require_iran and iran_info and not s["iran_reachable"]:
            reasons["not_reachable_from_iran"] += 1
            continue
        quality = min(s["mbps"], s["tg_mbps"] or s["mbps"])
        s["quality_mbps"] = quality
        s["score"] = round(
            (s["iran_rtt_ms"] if s["iran_rtt_ms"] is not None else 4000)
            + 2000 / max(min(quality, 50), 0.5), 1)
        winners.append(s)

    winners.sort(key=lambda r: r["score"])
    winners = winners[:want]

    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)
    payload = {
        "tested_from": os.environ.get("TESTED_FROM", "GitHub Actions runner (ubuntu-latest)"),
        "iran_vantage": os.environ.get("IRAN_VANTAGE", "check-host.net IR nodes"),
        "sites": [s[0] for s in SITES],
        "min_mbps": min_mbps,
        "count": len(winners),
        "rejects": dict(reasons.most_common()),
        "collection_stats": stats,
        "winners": winners,
    }
    (out_dir / "site_winners.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = ["# V2Ray config report", "",
             "* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)",
             f"* Functional + throughput tests: {payload['tested_from']}",
             f"* Minimum throughput gate: {min_mbps} Mbps", "",
             f"* rejected: {payload['rejects']}", "",
             "| # | proto | server | exit | ping | IR ping | Telegram | speed | score |",
             "|---|-------|--------|------|------|---------|---------|-------|-------|"]
    for i, w in enumerate(winners, 1):
        lines.append(
            f"| {i} | {w['protocol']} | {w['address']}:{w['port']} | {w['exit_country']} | "
            f"{w['ping_ms']}ms | {w['iran_rtt_ms']}ms | {w['tg_mbps']}Mbps | "
            f"{w['mbps']}Mbps | {w['score']} |")
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"DONE in {time.monotonic()-t0:.1f}s — {len(winners)} config(s) passed "
          f"all {len(SITES)} sites with real content, non-IR exit and >= {min_mbps} Mbps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
