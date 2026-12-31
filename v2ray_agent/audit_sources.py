#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_sources.py — سلامت‌سنجی منابع لیست V2Ray.

برای هر منبع در ``sources.py`` بررسی می‌کند:
  * مخزن/فایل وجود دارد یا حذف شده (بعضی مخازن با شکایت DMCA توسط گیت‌هاب
    غیرفعال می‌شوند و آن‌وقت لیست بی‌صدا خالی می‌شود)
  * آخرین آپدیت مخزن چند روز پیش بوده (لیست کهنه = کانفیگ مرده)
  * چند کانفیگ واقعاً از فایل خوانده می‌شود

خروجی: جدول + کد خروج ۱ اگر هیچ منبع سالمی نبود.

    python3 audit_sources.py            # جدول خوانا
    python3 audit_sources.py --json     # خروجی ماشینی
    python3 audit_sources.py --max-age-days 2
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import requests
except ImportError:  # pragma: no cover
    print("requests is required: pip install requests", file=sys.stderr)
    raise SystemExit(2)

from sources import SOURCES  # noqa: E402

API = "https://api.github.com"
UA = "Mozilla/5.0 (compatible; v2ray-source-audit/1.0)"
LINK_RE = ("vless://", "vmess://", "trojan://", "ss://", "hysteria2://", "hy2://", "tuic://")


def _headers(token: str, raw: bool = False) -> dict:
    h = {"User-Agent": UA, "Accept": "application/vnd.github.v3+json"}
    if raw:
        h["Accept"] = "application/vnd.github.raw"
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _verify():
    """همان منطق collector: اگر TLS محیط با گواهی سفارشی رهگیری می‌شود،
    باندل سیستم را ترجیح می‌دهیم."""
    import os

    env = os.environ.get("REQUESTS_CA_BUNDLE") or os.environ.get("CURL_CA_BUNDLE")
    if env:
        return env
    system_bundle = "/etc/ssl/certs/ca-certificates.crt"
    return system_bundle if os.path.exists(system_bundle) else True


def _get(url: str, token: str = "", raw: bool = False, timeout: int = 30):
    return requests.get(url, headers=_headers(token, raw), timeout=timeout, verify=_verify())


def repo_meta(repo: str, token: str) -> dict:
    r = _get(f"{API}/repos/{repo}", token)
    if r.status_code == 404:
        return {"state": "blocked-or-missing", "pushed_at": None}
    if r.status_code >= 400:
        return {"state": f"http-{r.status_code}", "pushed_at": None}
    d = r.json()
    if d.get("disabled"):
        return {"state": "disabled", "pushed_at": d.get("pushed_at")}
    if d.get("archived"):
        return {"state": "archived", "pushed_at": d.get("pushed_at")}
    return {"state": "alive", "pushed_at": d.get("pushed_at")}


def count_links(text: str) -> int:
    """تعداد لینک‌های کانفیگ؛ ساب‌های base64 هم رمزگشایی و شمرده می‌شوند."""
    n = sum(text.count(p) for p in LINK_RE)
    if n:
        return n
    import base64

    body = text.strip()
    if not body or len(body) > 8_000_000:
        return 0
    try:
        dec = base64.b64decode(body + "=" * (-len(body) % 4)).decode("utf-8", "replace")
    except Exception:
        return 0
    return sum(dec.count(p) for p in LINK_RE)


def audit(max_age_days: float, token: str = "") -> list[dict]:
    rows: list[dict] = []
    metas: dict[str, dict] = {}
    for src in SOURCES:
        row = {"id": src.id, "kind": src.kind, "priority": src.priority,
               "labeled_iran_verified": bool(src.iran_verified),
               "status": "?", "age_days": None, "links": 0, "error": ""}
        if src.kind == "github_contents":
            if src.repo not in metas:
                metas[src.repo] = repo_meta(src.repo, token)
            meta = metas[src.repo]
            row["repo"] = f"{src.repo}/{src.path}"
            row["status"] = meta["state"]
            if meta.get("pushed_at"):
                pushed = datetime.fromisoformat(meta["pushed_at"].replace("Z", "+00:00"))
                age = (datetime.now(timezone.utc) - pushed).total_seconds() / 86400
                row["age_days"] = round(age, 2)
            if row["status"] == "alive":
                try:
                    r = _get(f"{API}/repos/{src.repo}/contents/{src.path}",
                             token, raw=True, timeout=60)
                    if r.status_code == 404:
                        row["status"] = "file-missing"
                    elif r.status_code >= 400:
                        row["status"] = f"http-{r.status_code}"
                    else:
                        row["links"] = count_links(r.text)
                except Exception as exc:  # pragma: no cover
                    row["error"] = str(exc)[:80]
        elif src.kind == "http":
            row["repo"] = src.url
            row["status"] = "http (needs runner)"
        else:
            row["repo"] = f"search:{src.query}"
            row["status"] = "dynamic"

        # حکم نهایی
        verdict = "ok"
        if row["status"] in ("blocked-or-missing", "disabled", "archived", "file-missing"):
            verdict = "DEAD"
        elif row["status"].startswith("http-"):
            verdict = "ERROR"
        elif row["age_days"] is not None and row["age_days"] > max_age_days:
            verdict = "STALE"
        elif row["kind"] == "github_contents" and row["links"] == 0 and row["status"] == "alive":
            verdict = "EMPTY"
        elif row["status"] == "alive":
            verdict = "OK"
        row["verdict"] = verdict
        rows.append(row)
    return rows


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-age-days", type=float, default=2.0)
    ap.add_argument("--token", default="")
    args = ap.parse_args(argv)

    rows = audit(args.max_age_days, args.token)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        w = max(len(r["id"]) for r in rows) + 2
        print(f"{'source'.ljust(w)}{'verdict':<9}{'age(d)':>8}{'links':>8}  target")
        print("-" * (w + 40))
        for r in sorted(rows, key=lambda x: x["priority"]):
            age = "—" if r["age_days"] is None else f"{r['age_days']:.2f}"
            print(f"{r['id'].ljust(w)}{r['verdict']:<9}{age:>8}{r['links']:>8}  {r['repo']}")
        ok = [r for r in rows if r["verdict"] == "OK"]
        print(f"\n{len(ok)}/{len(rows)} source(s) healthy (max age {args.max_age_days}d).")

    return 0 if any(r["verdict"] == "OK" for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
