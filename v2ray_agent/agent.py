#!/usr/bin/env python3
"""
V2Ray config agent — collect, test and report fresh V2Ray/Xray configs.

Quick start
-----------
    cd v2ray_agent
    pip install -r requirements.txt
    python3 agent.py --once                 # collect + report (no live test)
    python3 agent.py --once --download-xray # also install xray-core and test
    python3 agent.py --loop --interval 3600 # run every hour

Email
-----
Set the SMTP_* environment variables (or pass --smtp-*) and use
``--email-to you@example.com``.  Without SMTP settings the email body is
printed to stdout so it can be sent by any other channel.
"""
from __future__ import annotations

import argparse
import json
import os
import smtplib
import sys
import time
from datetime import datetime, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

from collector import Source, collect
from parser import Config
from reporter import build_email, rank_configs, write_outputs
from sources import SOURCES
from tester import XrayTester, download_xray, find_xray, selftest

BASE_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------- #
def log(msg: str) -> None:
    print(msg, flush=True)


def _source_map(sources: list[Source]) -> dict:
    return {s.id: s for s in sources}


def select_candidates(configs: list[Config], sources: list[Source],
                      limit: int) -> list[Config]:
    """Pick the configs worth live-testing (best sources first)."""
    src_map = _source_map(sources)

    def key(cfg: Config):
        src = src_map.get(cfg.source)
        return (0 if (src and src.iran_verified) else 1,
                src.priority if src else 999)

    ordered = sorted(configs, key=key)
    return ordered[:limit] if limit and limit > 0 else ordered


# ---------------------------------------------------------------------- #
def send_smtp(email: dict, to: list[str], logger=print) -> bool:
    host = os.environ.get("SMTP_HOST", "")
    port = int(os.environ.get("SMTP_PORT", "587") or 587)
    user = os.environ.get("SMTP_USER", "")
    password = os.environ.get("SMTP_PASSWORD", "")
    from_addr = os.environ.get("SMTP_FROM") or user
    if not host or not user or not password:
        logger("  ! SMTP settings missing; printing the email instead of sending it.")
        return False
    msg = MIMEMultipart("alternative")
    msg["Subject"] = email["subject"]
    msg["From"] = from_addr
    msg["To"] = ", ".join(to)
    msg.attach(MIMEText(email["body_text"], "plain", "utf-8"))
    msg.attach(MIMEText(email["body_html"], "html", "utf-8"))
    try:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.starttls()
            server.login(user, password)
            server.sendmail(from_addr, to, msg.as_string())
        logger(f"  ✓ email sent to {', '.join(to)}")
        return True
    except Exception as exc:
        logger(f"  ! sending failed: {exc}")
        return False


# ---------------------------------------------------------------------- #
def run_once(args, sources: list[Source]) -> dict:
    started = time.time()
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    cache = Path(args.cache) if args.cache else None

    log(f"→ collecting from {len(sources)} source(s) ...")
    configs, stats = collect(sources, token=token, cache_dir=cache,
                             max_age=args.max_age, logger=log)
    log(f"  total unique configs: {len(configs)}")

    results = {}
    engine = "none"
    tested_from = "n/a"
    if not args.no_test:
        tester = XrayTester(xray_bin=args.xray_bin, timeout=args.timeout,
                            attempts=args.attempts, max_ping_ms=args.ping_max,
                            test_url=args.test_url,
                            allow_tcp_fallback=args.tcp_fallback, logger=log)
        if not tester.available and args.download_xray:
            tester.xray_bin = download_xray(logger=log)
        if tester.available:
            engine = "xray-core"
            tested_from = args.tested_from or "local machine"
            candidates = select_candidates(configs, sources, args.max_test)
            log(f"→ live testing {len(candidates)} candidate(s) with xray-core ...")
            for idx, cfg in enumerate(candidates, 1):
                res = tester.test(cfg)
                results[cfg.key] = res
                mark = "✓" if res.ok else "✗"
                ping = f"{res.latency_ms:.0f}ms" if res.latency_ms else "-"
                log(f"  [{idx}/{len(candidates)}] {mark} {cfg.protocol:9s} "
                    f"{cfg.address}:{cfg.port} ping={ping} {res.error or ''}")
        else:
            log("  ! xray-core not available — skipping live tests "
                "(use --download-xray or install xray-core)")
            if args.tcp_fallback:
                tester = XrayTester(xray_bin="", allow_tcp_fallback=True, logger=log)
                for cfg in select_candidates(configs, sources, args.max_test):
                    results[cfg.key] = tester.test(cfg)
    else:
        log("  (live testing disabled with --no-test)")

    ranked = rank_configs(configs, results, sources)
    good = [i for i in ranked if i["result"] is not None and i["result"].ok]

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "engine": engine,
        "tested_from": tested_from,
        "total": len(configs),
        "good": len(good),
        "sources": stats,
        "test_url": args.test_url,
        "ping_max_ms": args.ping_max,
    }

    out_dir = Path(args.out)
    summary = write_outputs(ranked, out_dir, meta, good_only=args.good_only,
                            sources=sources)
    log(f"  ✓ wrote {summary['configs']} config(s) to {out_dir}")

    email = build_email(ranked, meta, sources,
                        max_sources=args.email_sources,
                        max_per_source=args.email_items)
    if args.email_file:
        Path(args.email_file).write_text(
            json.dumps(email, ensure_ascii=False, indent=2), encoding="utf-8")
        log(f"  ✓ email payload written to {args.email_file}")
    if args.email_to:
        send_smtp(email, args.email_to, logger=log)
    if args.print_email:
        print("\n" + "=" * 70)
        print("Subject:", email["subject"])
        print("=" * 70)
        print(email["body_text"])

    log(f"✓ done in {time.time() - started:.1f}s — {len(good)} healthy config(s)")
    return {"meta": meta, "email": email, "ranked": ranked}


# ---------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="V2Ray config agent")
    p.add_argument("--sources", help="comma separated source ids to use (default: all)")
    p.add_argument("--list-sources", action="store_true", help="print the source registry")
    p.add_argument("--once", action="store_true", help="run a single pass (default)")
    p.add_argument("--loop", action="store_true", help="keep running forever")
    p.add_argument("--interval", type=int, default=3600, help="seconds between passes")
    p.add_argument("--cache", default=str(BASE_DIR / "cache"), help="cache directory")
    p.add_argument("--max-age", type=int, default=1800, help="cache validity in seconds")
    p.add_argument("--out", default=str(BASE_DIR / "out"), help="output directory")
    p.add_argument("--good-only", action="store_true", help="only write/test results to files")
    p.add_argument("--max-test", type=int, default=80,
                   help="maximum number of configs to live test per pass")
    p.add_argument("--no-test", action="store_true", help="skip live testing")
    p.add_argument("--xray-bin", default="", help="path to the xray binary")
    p.add_argument("--download-xray", action="store_true",
                   help="download the official xray-core binary if missing")
    p.add_argument("--selftest", action="store_true",
                   help="validate the harness against a loopback xray server")
    p.add_argument("--timeout", type=int, default=12, help="per-request timeout (s)")
    p.add_argument("--attempts", type=int, default=3, help="requests per config")
    p.add_argument("--ping-max", type=float, default=1500, help="max acceptable ping (ms)")
    p.add_argument("--test-url", default="https://www.gstatic.com/generate_204")
    p.add_argument("--tcp-fallback", action="store_true",
                   help="use a plain TCP connect probe when xray-core is missing")
    p.add_argument("--tested-from", default="",
                   help="label describing where the live test runs (e.g. 'Karaj, IR')")
    p.add_argument("--email-file", default="",
                   help="write the email payload (subject/text/html) to a JSON file")
    p.add_argument("--email-to", nargs="*", default=[],
                   help="send the report to these addresses via SMTP")
    p.add_argument("--email-items", type=int, default=12, help="configs per source in the email")
    p.add_argument("--email-sources", type=int, default=4, help="sources in the email")
    p.add_argument("--print-email", action="store_true", help="print the email body")
    p.add_argument("--json", action="store_true", help="print a JSON summary")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)

    sources = SOURCES
    if args.sources:
        wanted = {s.strip() for s in args.sources.split(",") if s.strip()}
        sources = [s for s in sources if s.id in wanted]

    if args.list_sources:
        for s in sorted(sources, key=lambda x: x.priority):
            flag = "IR" if s.iran_verified else "  "
            log(f"{flag} {s.priority:>3}  {s.id:20s} {s.kind:16s} {s.label}")
        return 0

    if args.selftest:
        bin_path = find_xray(args.xray_bin) or (download_xray(logger=log) if args.download_xray else None)
        return 0 if selftest(bin_path or "", logger=log) else 1

    if not args.loop:
        result = run_once(args, sources)
        if args.json:
            print(json.dumps(result["meta"], ensure_ascii=False, indent=2))
        return 0

    log(f"→ loop mode, every {args.interval}s (Ctrl+C to stop)")
    while True:
        try:
            run_once(args, sources)
        except Exception as exc:  # keep the loop alive
            log(f"  ! pass failed: {exc}")
        time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
