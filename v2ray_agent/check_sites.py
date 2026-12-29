#!/usr/bin/env python3
"""Live-test V2Ray configs with xray-core — Iran-first, quality gated.

The pipeline is deliberately ordered from the cheapest and most selective
check to the most expensive one:

  Phase 1  TCP reachability from nodes *inside Iran* (check-host.net IR
           nodes).  This is the single most important property for a user in
           Karaj: a server that Iran cannot reach is useless no matter how
           fast it is.  It is also cheap (one handshake per server) and the
           results are cached on disk for hours.
  Phase 2  Functional test of the Iran-reachable survivors only: real page
           content from Google / YouTube / Telegram / Gemini / TikTok /
           Instagram, a non-Iranian exit IP, and measured download
           throughput (general + Telegram CDN).
  Phase 3  Publish the survivors, ranked by Iranian RTT and real speed.

Why not just "any HTTP status"?  A block page, a captive portal or a login
wall also returns a status code.  Earlier versions of this script accepted
those and produced lists that did nothing for the user.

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

#: filled with one line per failed throughput probe (diagnostics)
SPEED_LOG: list[str] = []

#: (name, url, body markers — any of them proves it is the real site, min bytes)
#:
#: Instagram is tested FIRST on purpose: opening Instagram is the explicit
#: requirement, and a config that cannot carry it fails in one request
#: instead of after five successful ones.
SITES = [
    ("instagram", "https://www.instagram.com/", ["instagram", "igcdn", "meta"], 4000),
    ("google",    "https://www.google.com/",     ["google", "consent", "gstatic"], 4000),
    ("youtube",   "https://www.youtube.com/",    ["youtube", "ytimg", "googleapis"], 4000),
    ("telegram",  "https://telegram.org/",       ["telegram"], 2000),
    ("gemini",    "https://gemini.google.com/",  ["gemini", "google"], 2000),
    ("tiktok",    "https://www.tiktok.com/",     ["tiktok", "musical", "bytedance"], 4000),
]

INSTAGRAM_SITE = SITES[0]

#: general-purpose throughput probes.  The GitHub release CDN is tried first
#: because a CI runner can always reach it, while the public speed-test hosts
#: are frequently blocked or rate limited from cloud IP ranges.
SPEED_URLS = [
    "https://github.com/XTLS/Xray-core/releases/download/v26.12.22/Xray-linux-64.zip",
    "https://speed.cloudflare.com/__down?bytes=4000000",
    "https://proof.ovh.net/files/10Mb.dat",
]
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
def _curl_fetch(port: int, url: str, out_path: Path, timeout: int) -> tuple[int, int, int]:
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


def _check_site(port: int, name: str, url: str, markers: list[str], min_bytes: int,
                tmpdir: str, timeout: int) -> dict:
    """Download the page and verify it really is the site's content."""
    out_path = Path(tmpdir) / f"{name}.html"
    code, ms, size = _curl_fetch(port, url, out_path, timeout=timeout)
    body = ""
    try:
        with open(out_path, "rb") as fh:
            body = fh.read(400_000).decode("utf-8", "ignore").lower()
    except OSError:
        pass
    marker_ok = any(m.lower() in body for m in markers) if markers else True
    # Marker is mandatory.  The old ``or size >= 25_000`` fallback let a
    # large block page / login wall / captive portal pass as the real site
    # (Instagram in particular serves big HTML shell pages to bots).
    ok = (code in OK_CODES) and marker_ok
    return {"ok": ok, "code": code, "ms": ms, "bytes": size, "marker": marker_ok}


def _latency(port: int, samples: int = 2, timeout: int = 6) -> tuple[int, int]:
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


def _speed_raw(port: int, url: str, timeout: int = 15,
               range_bytes: str = "", via_proxy: bool = True) -> tuple[int, float, int, str]:
    """Run one throughput probe.  Returns (code, Mbps, bytes, curl stderr)."""
    cmd = ["curl", "-sS", "-L", "-o", "/dev/null",
           "-w", "%{http_code} %{speed_download} %{size_download}",
           "-m", str(timeout), "-H", f"User-Agent: {UA}"]
    if via_proxy:
        cmd += ["-x", f"socks5h://127.0.0.1:{port}"]
    if range_bytes:
        cmd += ["-r", range_bytes]
    cmd += [url]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 5)
    except Exception as exc:
        return 0, 0.0, 0, str(exc)[:120]
    parts = (r.stdout or "").strip().split()
    if len(parts) < 3:
        return 0, 0.0, 0, ((r.stderr or r.stdout or "")[:120])
    try:
        return int(parts[0]), float(parts[1]) * 8 / 1_000_000, int(float(parts[2])), ""
    except ValueError:
        return 0, 0.0, 0, (r.stdout or "")[:120]


def _speed(port: int, timeout: int = 15, range_bytes: str = "",
           telegram: bool = False, via_proxy: bool = True) -> float:
    """Measure download throughput (Mbps) through the tunnel.

    ``telegram=True`` measures the Telegram CDN (a different host), otherwise
    the generic speed-test endpoints are used.  ``via_proxy=False`` measures
    the runner's own connection (the ceiling any tunnel can reach).
    """
    urls = (TELEGRAM_SPEED_URL,) if telegram else tuple(SPEED_URLS)
    for url in urls:
        code, mbps, size, err = _speed_raw(port, url, timeout=timeout,
                                          range_bytes=range_bytes,
                                          via_proxy=via_proxy)
        if code in OK_CODES and mbps > 0 and size >= 100_000:
            return round(mbps, 2)
        SPEED_LOG.append(f"{url.split('/')[2]}: code={code} mbps={mbps:.2f} "
                         f"bytes={size} err={err or '-'}")
    return 0.0


def _direct_speed(timeout: int = 15) -> float:
    """Throughput of the runner itself — the ceiling any tunnel can reach."""
    return _speed(0, timeout=timeout, range_bytes="0-8000000", via_proxy=False)


def _exit_country(port: int, timeout: int = 8) -> tuple[str, str]:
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
def test_config_sites(bin_path: str, cfg: Config, timeout: int = 8,
                      min_mbps: float = 1.0) -> tuple[dict | None, str]:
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

            lat_ms, jitter = _latency(port, samples=2, timeout=timeout)
            if lat_ms <= 0:
                return None, "no_latency"

            results: dict[str, dict] = {"google_latency": {"ms": lat_ms, "jitter_ms": jitter}}
            for name, url, markers, min_bytes in SITES:
                info = _check_site(port, name, url, markers, min_bytes, tmp, timeout=timeout)
                results[name] = info
                if not info["ok"]:
                    return None, f"site:{name}"

            country, exit_ip = _exit_country(port, timeout=timeout)
            if country == "IR":
                return None, "exit_iran"

            mbps = _speed(port, timeout=15, range_bytes="0-8000000")
            tg_mbps = _speed(port, timeout=15, range_bytes="0-8000000", telegram=True)
            if tg_mbps <= 0:
                tg_mbps = mbps
            if max(mbps, tg_mbps) < min_mbps:
                return None, f"slow:{max(mbps, tg_mbps):.2f}Mbps"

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
def test_config_instagram(bin_path: str, cfg: Config, timeout: int = 10,
                          confirmations: int = 1,
                          extra_sites: tuple[str, ...] = (),
                          require_exit: bool = False,
                          ) -> tuple[dict | None, str]:
    """Fast gate used by the personal refresh: tunnel latency + Instagram.

    This is deliberately much cheaper than :func:`test_config_sites`
    (no six-site sweep, no multi-megabyte speed probes — those probes are
    slow, flaky from datacenter IPs, and were the main reason the old
    5-minute personal refresh never finished before being cancelled).
    A config passes only if a real xray tunnel fetches instagram.com
    and returns its real content (HTTP 200 + an Instagram marker).

    ``confirmations=2`` fetches Instagram twice through independent
    requests and requires *both* to return the real page — one lucky
    response is not proof.  ``extra_sites`` names additional sites from
    :data:`SITES` that must also return real content through the same
    tunnel (used by the personal agent's local/definitive mode).
    ``require_exit=True`` additionally requires a known, non-Iranian
    exit country.
    """
    port = _free_port()
    try:
        conf = build_xray_config(cfg, port)
    except Exception:
        return None, "bad_config"

    by_name = {s[0]: s for s in SITES}
    with tempfile.TemporaryDirectory(prefix="xrayig-") as tmp:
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
            results: dict[str, dict] = {
                "google_latency": {"ms": lat_ms, "jitter_ms": jitter}}
            name, url, markers, min_bytes = INSTAGRAM_SITE
            attempts = []
            info = None
            for _ in range(max(1, int(confirmations))):
                info = _check_site(port, name, url, markers, min_bytes, tmp,
                                   timeout=max(timeout, 10))
                attempts.append(info)
                if not info["ok"]:
                    return None, "site:instagram"
            results["instagram"] = info
            results["instagram_attempts"] = attempts
            for site_name in extra_sites:
                s_name, s_url, s_markers, s_min = by_name[site_name]
                s_info = _check_site(port, s_name, s_url, s_markers, s_min,
                                     tmp, timeout=max(timeout, 10))
                results[site_name] = s_info
                if not s_info["ok"]:
                    return None, f"site:{site_name}"
            country, exit_ip = _exit_country(port, timeout=6)
            if country == "IR":
                return None, "exit_iran"
            if require_exit and not country:
                return None, "exit_unknown"
            return {
                "protocol": cfg.protocol,
                "name": cfg.display_name,
                "address": cfg.address,
                "port": cfg.port,
                "link": cfg.raw,
                "sources": list(cfg.extra.get("sources") or []),
                "ping_ms": lat_ms,
                "jitter_ms": jitter,
                "mbps": 0.0,
                "tg_mbps": 0.0,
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


def test_config_strict(bin_path: str, cfg: Config, timeout: int = 12,
                       confirmations: int = 2,
                       ) -> tuple[dict | None, str]:
    """Definitive local gate: Instagram twice + YouTube + Telegram.

    Used when the agent runs on the user's own line inside Iran — then
    the tunnel itself is the ground truth (the user's ISP either lets
    this config through to Instagram/YouTube/Telegram or it does not),
    and the exit country must be known and non-Iranian.  Passing this
    is as close to "100% works on my phone" as a public free config
    can get at test time.
    """
    return test_config_instagram(
        bin_path, cfg, timeout=timeout, confirmations=confirmations,
        extra_sites=("youtube", "telegram"), require_exit=True)


def _interleave_by_source(configs: list, limit: int) -> list:
    """Round-robin ``configs`` across their primary sources, capped.

    ``collect`` returns configs grouped by source priority.  Taking a
    flat ``configs[:400]`` slice therefore spent the entire (rate-limited)
    Iran-check budget on the first sources in line — in practice the
    ~3400-config Raydikal FAST dump filled every slot and no
    Iran-verified source past it was ever tested, which is why the
    published lists were 100% the same public Raydikal servers.
    Interleaving gives every source representation in the slice while
    keeping higher-priority sources ahead within each round.
    """
    groups: dict[str, list] = {}
    order: list[str] = []
    for cfg in configs:
        src = cfg.source or (cfg.extra.get("sources") or ["?"])[0]
        if src not in groups:
            groups[src] = []
            order.append(src)
        groups[src].append(cfg)
    out: list = []
    idx = 0
    while len(out) < limit:
        progressed = False
        for src in order:
            bucket = groups[src]
            if idx < len(bucket):
                out.append(bucket[idx])
                progressed = True
                if len(out) >= limit:
                    break
        if not progressed:
            break
        idx += 1
    return out


# ---------------------------------------------------------------------- #
def speedtest_mode() -> int:
    """Diagnostic mode: show what every throughput endpoint answers."""
    print("== direct probes (no proxy) ==", flush=True)
    for url in SPEED_URLS + [TELEGRAM_SPEED_URL]:
        for rng in ("0-8000000", ""):
            code, mbps, size, err = _speed_raw(0, url, timeout=20, range_bytes=rng,
                                              via_proxy=False)
            print(f"  {url.split('/')[2]:<40} range={rng or '-':<12} code={code} "
                  f"mbps={mbps:.2f} bytes={size} err={err or '-'}", flush=True)
    return 0


def main() -> int:
    if os.environ.get("MODE", "").lower() in ("speedtest", "probe"):
        return speedtest_mode()
    source_ids = [s.strip() for s in os.environ.get(
        "SOURCES",
        "penvpn-top,morpheus-iran,radikal-iran,caa-iran,mahsafree-mtn,"
        "mahsafree-mci,abol-iran,radikal-fast,radikal-verified,penvpn-all,"
        "configfree-web"
    ).split(",") if s.strip()]
    iran_max = int(os.environ.get("IRAN_MAX", "400"))
    test_max = int(os.environ.get("TEST_MAX", "90"))
    want = int(os.environ.get("WANT", "40"))
    timeout = int(os.environ.get("TIMEOUT", "8"))
    max_ping = int(os.environ.get("MAX_PING_MS", "1500"))
    min_mbps = float(os.environ.get("MIN_MBPS", "0.2"))
    workers = int(os.environ.get("WORKERS", "8"))
    iran_check = os.environ.get("IRAN_CHECK", "1") not in ("0", "false", "no")
    #: a server must answer from at least this many Iranian nodes to be
    #: published as "reachable from Iran" (one flaky node is not proof)
    min_iran_nodes = int(os.environ.get("MIN_IRAN_NODES", "2"))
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
    print(f"{len(configs)} configs collected, {len(unique)} unique servers", flush=True)

    t0 = time.monotonic()
    runner_mbps = _direct_speed(timeout=15)
    print(f"runner direct speed: {runner_mbps} Mbps (ceiling for any tunnel)",
          flush=True)

    # ------------------------------------------------------------------ #
    # phase 1 — reachable from inside Iran?
    # ------------------------------------------------------------------ #
    iran_info: dict[str, dict] = {}
    # Fair slice across sources (see _interleave_by_source): without this
    # the first ~3400-config source consumed the whole Iran-check budget.
    candidates_ir: list[Config] = _interleave_by_source(unique, iran_max)
    if iran_check:
        print(f"phase 1: TCP reachability from Iranian nodes for "
              f"{len(candidates_ir)} server(s) ...", flush=True)
        checker = IranChecker(logger=print, cache_path=Path("cache") / "iran_reach.json")
        iran_info = checker.check_many([(c.address, int(c.port)) for c in candidates_ir])
        ok_ct = sum(1 for v in iran_info.values() if v.get("checked"))
        reach_ct = sum(1 for v in iran_info.values() if v.get("reachable"))
        print(f"phase 1 done in {time.monotonic()-t0:.0f}s — {reach_ct} server(s) "
              f"reachable from Iran ({ok_ct} actually tested)", flush=True)

    def iran_state(cfg: Config) -> str:
        info = iran_info.get(f"{cfg.address}:{cfg.port}")
        if not info:
            return "unknown"
        if info.get("reachable") and int(info.get("ok") or 0) >= min_iran_nodes:
            return "reachable"
        if info.get("checked"):
            return "blocked"
        return "unknown"

    # Only servers Iran can actually reach are worth a full functional
    # test.  The old fallback ("phase 1 found nothing reachable, test the
    # first candidates anyway") silently published configs that were
    # never verified from Iran at all — exactly the lists that timed out
    # in the user's app.  With IRAN_CHECK=1 an empty pool now means
    # "publish nothing" (send_hourly_email keeps the previous list).
    # IRAN_CHECK=0 is for running this script on a line *inside* Iran,
    # where the tunnel test itself originates in Iran.
    if iran_check:
        pool = [c for c in candidates_ir if iran_state(c) == "reachable"]
        if not pool:
            print("phase 1: no server reachable from >= "
                  f"{min_iran_nodes} Iranian node(s) — publishing nothing "
                  "this run instead of unverified configs", flush=True)
    else:
        pool = list(candidates_ir)
    pool = pool[:test_max]

    # ------------------------------------------------------------------ #
    # phase 2 — functional test
    # ------------------------------------------------------------------ #
    print(f"phase 2: functional test of {len(pool)} candidate(s) "
          f"({workers} workers, >= {min_mbps} Mbps) ...", flush=True)
    reasons: Counter = Counter()
    speeds: list[float] = []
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
                # keep the site name (site:instagram vs site:google...) —
                # collapsing to bare "site" hid which gate was failing
                key = reason if reason.startswith("site:") else reason.split(":")[0]
                reasons[key] += 1
                if key == "slow" and ":" in reason:
                    try:
                        speeds.append(float(reason.split(":")[1].replace("Mbps", "")))
                    except ValueError:
                        pass
                if i % 20 == 0:
                    print(f"  [{i}/{len(pool)}] {len(survivors)} survivor(s) "
                          f"({time.monotonic()-t0:.0f}s) — rejects: "
                          f"{dict(reasons.most_common(6))}", flush=True)
                continue
            if res["ping_ms"] > max_ping:
                reasons["high_ping"] += 1
                continue
            info = iran_info.get(f"{res['address']}:{res['port']}", {})
            res["iran_reachable"] = bool(info.get("reachable"))
            res["iran_ok"] = int(info.get("ok") or 0)
            res["iran_rtt_ms"] = info.get("rtt_ms")
            if iran_check and not (res["iran_reachable"]
                                   and res["iran_ok"] >= min_iran_nodes):
                reasons["iran:not_verified"] += 1
                continue
            survivors.append(res)
            print(f"  [{i}/{len(pool)}] OK {res['protocol']:<6} {res['address']}:{res['port']} "
                  f"exit={res['exit_country']} lat={res['ping_ms']}ms "
                  f"IR={res['iran_rtt_ms']}ms tg={res['tg_mbps']}Mbps "
                  f"all={res['mbps']}Mbps", flush=True)

    if speeds:
        speeds.sort()
        print(f"measured throughput of the content-passing configs: "
              f"min={speeds[0]:.2f} median={statistics.median(speeds):.2f} "
              f"max={speeds[-1]:.2f} Mbps (runner ceiling {runner_mbps} Mbps)",
              flush=True)
    if SPEED_LOG:
        print("throughput probe diagnostics (last 12 failures):", flush=True)
        for line in SPEED_LOG[-12:]:
            print(f"  {line}", flush=True)
    print(f"phase 2 done in {time.monotonic()-t0:.0f}s — {len(survivors)} survivor(s). "
          f"rejects: {dict(reasons.most_common())}", flush=True)

    # ------------------------------------------------------------------ #
    # phase 3 — rank and publish
    # ------------------------------------------------------------------ #
    winners: list[dict] = []
    for s in survivors:
        quality = min(s["mbps"], s["tg_mbps"] or s["mbps"])
        s["quality_mbps"] = quality
        s["score"] = round(
            (s["iran_rtt_ms"] if s["iran_rtt_ms"] is not None else 3000)
            + 1500 / max(min(quality, 40), 0.3), 1)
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
        "min_iran_nodes": min_iran_nodes if iran_check else 0,
        "instagram_required": True,
        "runner_mbps": runner_mbps,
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
             "| # | proto | server | exit | ping | IR ping | IG ms | Telegram | speed | score |",
             "|---|-------|--------|------|------|---------|-------|----------|-------|-------|"]
    for i, w in enumerate(winners, 1):
        lines.append(
            f"| {i} | {w['protocol']} | {w['address']}:{w['port']} | {w['exit_country']} | "
            f"{w['ping_ms']}ms | {w['iran_rtt_ms']}ms | "
            f"{(w.get('sites') or {}).get('instagram', {}).get('ms', '—')}ms | "
            f"{w['tg_mbps']}Mbps | "
            f"{w['mbps']}Mbps | {w['score']} |")
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"DONE in {time.monotonic()-t0:.1f}s — {len(winners)} config(s) published")
    return 0


if __name__ == "__main__":
    sys.exit(main())
