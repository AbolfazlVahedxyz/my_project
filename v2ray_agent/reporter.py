"""
Build the human readable report, the plain-text config list and the email
payload from the collected/tested configs.
"""
from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from collector import Source
from parser import Config
from tester import TestResult


def _source_lookup(sources: list[Source]) -> dict:
    return {s.id: s for s in sources}


def rank_configs(configs: list[Config], results: dict[str, TestResult],
                 sources: list[Source]) -> list[dict]:
    """Sort configs: verified+fast first, then verified, then unverified."""
    src_map = _source_lookup(sources)

    def sort_key(item: dict) -> tuple:
        cfg = item["config"]
        res = item["result"]
        src = src_map.get(cfg.source)
        iran = 0 if (src and src.iran_verified) else 1
        priority = src.priority if src else 999
        confidence = len(cfg.extra.get("sources", []))
        if res is not None and res.ok:
            return (0, res.latency_ms or 0, iran, priority, -confidence)
        if res is not None and res.method != "none":
            return (1, 0, iran, priority, -confidence)
        return (2, iran, priority, -confidence)

    items = []
    for cfg in configs:
        items.append({"config": cfg, "result": results.get(cfg.key)})
    items.sort(key=sort_key)
    return items


def _fmt_ping(res: Optional[TestResult]) -> str:
    if res is None:
        return "—"
    if res.latency_ms is None:
        return "نامشخص"
    return f"{res.latency_ms:.0f} ms"


def _status(res: Optional[TestResult]) -> str:
    if res is None:
        return "untested"
    if res.ok:
        return "ok"
    return f"fail: {res.error}" if res.error else "fail"


def write_outputs(ranked: list[dict], out_dir: Path, meta: dict,
                  good_only: bool = False,
                  sources: Optional[list[Source]] = None) -> dict:
    """Write configs.txt / report.md / report.html into ``out_dir``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = meta.get("generated_at", datetime.now(timezone.utc).isoformat())

    selected = [i for i in ranked
                if (not good_only) or (i["result"] is not None and i["result"].ok)]

    # plain share-link list (what you paste into v2rayNG / Hiddify / NekoBox)
    lines = [i["config"].raw for i in selected if i["config"].raw]
    (out_dir / "configs.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # machine readable
    payload = []
    for i in selected:
        row = i["config"].to_dict()
        row["test"] = i["result"].as_dict() if i["result"] else None
        payload.append(row)
    (out_dir / "report.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # markdown
    md = [
        "# کانفیگ‌های V2Ray — گزارش ایجنت",
        "",
        f"- زمان گزارش: `{stamp}`",
        f"- تعداد کل: **{len(ranked)}**",
        f"- تست‌شده و سالم: **{sum(1 for i in ranked if i['result'] and i['result'].ok)}**",
        f"- موتور تست: `{meta.get('engine', 'n/a')}`",
        f"- محل تست: `{meta.get('tested_from', 'n/a')}`",
        "",
        "| # | نام | پروتکل | آدرس | پینگ | وضعیت | منبع |",
        "|---|-----|--------|------|------|-------|------|",
    ]
    src_map = _source_lookup(sources or [])
    for idx, item in enumerate(selected, 1):
        cfg = item["config"]
        res = item["result"]
        src = src_map.get(cfg.source)
        src_text = f"{cfg.source} ({src.label})" if src else cfg.source
        md.append(
            f"| {idx} | {cfg.display_name[:40]} | {cfg.protocol} | "
            f"`{cfg.address}:{cfg.port}` | {_fmt_ping(res)} | {_status(res)} | {src_text} |"
        )
    (out_dir / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # html
    rows = []
    for idx, item in enumerate(selected, 1):
        cfg = item["config"]
        res = item["result"]
        src = src_map.get(cfg.source)
        src_text = f"{cfg.source} ({src.label})" if src else cfg.source
        rows.append(
            "<tr>"
            f"<td>{idx}</td><td>{html.escape(cfg.display_name)}</td>"
            f"<td>{cfg.protocol}</td>"
            f"<td><code>{html.escape(cfg.address)}:{cfg.port}</code></td>"
            f"<td>{_fmt_ping(res)}</td><td>{_status(res)}</td>"
            f"<td>{html.escape(src_text)}</td>"
            "</tr>"
        )
    doc = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head><meta charset="utf-8"><title>کانفیگ‌های V2Ray</title>
<style>
body{{font-family:system-ui,Tahoma,sans-serif;direction:rtl;margin:24px}}
table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ddd;padding:6px 8px;font-size:13px;text-align:right}}
th{{background:#f5f5f5}}
code{{direction:ltr;display:inline-block}}
</style></head>
<body>
<h1>کانفیگ‌های V2Ray — گزارش ایجنت</h1>
<p>زمان: {stamp} · کل: {len(ranked)} · سالم: {sum(1 for i in ranked if i['result'] and i['result'].ok)} · موتور: {meta.get('engine','n/a')}</p>
<table>
<tr><th>#</th><th>نام</th><th>پروتکل</th><th>آدرس</th><th>پینگ</th><th>وضعیت</th><th>منبع</th></tr>
{''.join(rows)}
</table>
</body></html>"""
    (out_dir / "report.html").write_text(doc, encoding="utf-8")

    return {"configs": len(lines), "out_dir": str(out_dir)}


def source_status(src: Optional[Source]) -> str:
    if src is None:
        return "جمع‌آوری‌شده"
    if src.iran_verified and src.fast:
        return "تست‌شده از داخل ایران + پینگ خوب"
    if src.iran_verified:
        return "تست‌شده از داخل ایران"
    if src.fast:
        return "پینگ خوب (median < 800ms)"
    if src.id == "radikal-verified":
        return "تست‌شده (درخواست واقعی پروکسی موفق)"
    return "جمع‌آوری‌شده / بدون تست زنده"


def _confidence_badge(cfg: Config) -> str:
    n = len(cfg.extra.get("sources", []))
    if n >= 3:
        return "✅✅"
    if n == 2:
        return "✅"
    return ""


_IRAN_SOURCE_IDS = {"penvpn-top", "radikal-iran", "caa-iran",
                    "mahsafree-mtn", "mahsafree-mci", "configfree-web"}

# Presentation tiers, in order.  Each config is assigned to exactly one tier
# based on which trusted sources publish it.
_TIERS = [
    ("penvpn", "🏆 PenVPN — تست‌شده از داخل ایران، مرتب بر اساس پینگ",
     "تست‌شده از داخل ایران · ترتیب بر اساس پینگ"),
    ("iran-fast", "🇮🇷⚡ تست‌شده از ایران + پینگ خوب",
     "شبکه‌های داخل ایران به سرور دسترسی داشتند + median delay کمتر از ۸۰۰ms"),
    ("iran", "🇮🇷 سایر کانفیگ‌های تست‌شده از ایران",
     "تست‌شده از داخل ایران"),
    ("fast", "⚡ پینگ خوب (median کمتر از ۸۰۰ms)",
     "verified و median delay کمتر از ۸۰۰ms"),
    ("other", "🌐 سایر کانفیگ‌های جمع‌آوری‌شده",
     "جمع‌آوری‌شده از منابع عمومی"),
]


def _tier_of(cfg: Config) -> str:
    srcs = set(cfg.extra.get("sources", []) or [])
    if not srcs and cfg.source:
        srcs = {cfg.source}
    if "penvpn-top" in srcs:
        return "penvpn"
    if "radikal-iran" in srcs and "radikal-fast" in srcs:
        return "iran-fast"
    if srcs & _IRAN_SOURCE_IDS:
        return "iran"
    if "radikal-fast" in srcs:
        return "fast"
    return "other"


def _group_for_email(ranked: list[dict], sources: list[Source],
                     max_sources: int = 5, max_per_source: int = 10) -> list[dict]:
    groups: list[dict] = []
    for tier_id, label, status in _TIERS:
        groups.append({"tier": tier_id, "label": label, "status": status,
                       "items": []})
    index = {g["tier"]: g for g in groups}
    for item in ranked:
        group = index[_tier_of(item["config"])]
        if len(group["items"]) < max_per_source:
            group["items"].append(item)
    return [g for g in groups if g["items"]]


def build_email(ranked: list[dict], meta: dict, sources: list[Source],
                max_sources: int = 4, max_per_source: int = 12) -> dict:
    """Create a Persian email (text + html) with the best configs."""
    good = [i for i in ranked if i["result"] is not None and i["result"].ok]
    groups = _group_for_email(ranked, sources, max_sources, max_per_source)
    stamp = meta.get("generated_at", "")[:19].replace("T", " ")

    text_lines = [
        "سلام 👋",
        "",
        "ایجنت کانفیگ V2Ray لیست امروز را جمع‌آوری کرد.",
        "",
        f"• زمان: {stamp} UTC",
        f"• کل کانفیگ‌های یکتا: {len(ranked)}",
        f"• موتور تست زنده: {meta.get('engine', 'n/a')}",
        f"• محل تست زنده: {meta.get('tested_from', 'n/a')}",
        "",
    ]
    if good:
        text_lines.append(f"• تست‌شده و سالم: {len(good)}")
        text_lines.append("")

    counter = 0
    for group in groups:
        if not group["items"]:
            continue
        text_lines.append(group["label"])
        text_lines.append(f"   {group['status']}")
        for item in group["items"]:
            counter += 1
            cfg = item["config"]
            res = item["result"]
            if res is not None and res.latency_ms is not None:
                ping = f"ping {res.latency_ms:.0f}ms"
            elif res is not None and not res.ok:
                ping = f"ناموفق ({res.error})"
            else:
                ping = "ping: نامشخص (ترتیب منبع)"
            text_lines.append(
                f"   {counter}) {cfg.protocol.upper()} | {cfg.display_name[:44]} | {ping} "
                f"{_confidence_badge(cfg)}")
            text_lines.append(f"      {cfg.raw}")
        text_lines.append("")

    text_lines += [
        "نکات مهم:",
        "• منابع 🇮🇷 کانفیگ‌ها را از داخل ایران (شبکه‌های خانگی) تست می‌کنند؛ بهترین گزینه برای استفاده در کرج/تهران هستند.",
        "• برای استفاده: لینک‌ها را در v2rayNG / Hiddify / NekoBox / v2rayN وارد کنید و «Real delay» بگیرید تا سریع‌ترین را ببینید.",
        "• کانفیگ‌های رایگان می‌توانند هر لحظه از کار بیفتند؛ لیست تازه روی همان منبع همیشه موجود است.",
    ]
    if (meta.get("engine") or "none") in ("none", "", None):
        text_lines += [
            "• تست زندهٔ xray-core در محیط اجرای ایجنت ممکن نبود (دسترسی شبکه محدود بود)؛ رتبه‌بندی بر اساس",
            "  منابعی است که خودشان از داخل ایران تست می‌کنند. برای پینگ زنده روی دستگاه خودتان:",
            "  python3 agent.py --once --download-xray --tested-from \"Karaj, IR\"",
        ]
    else:
        text_lines.append("• برای تست زنده با xray-core روی دستگاه خودتان: python3 agent.py --once --download-xray")
    text_lines += ["", "— V2Ray Config Agent"]

    rows = []
    counter = 0
    for group in groups:
        if not group["items"]:
            continue
        rows.append(
            f'<tr class="grp"><td colspan="5">{html.escape(group["label"])} '
            f'— <span class="st">{html.escape(group["status"])}</span></td></tr>')
        for item in group["items"]:
            counter += 1
            cfg = item["config"]
            res = item["result"]
            if res is not None and res.latency_ms is not None:
                ping = f"{res.latency_ms:.0f} ms"
            elif res is not None and not res.ok:
                ping = "ناموفق"
            else:
                ping = "—"
            rows.append(
                "<tr>"
                f"<td>{counter}</td><td>{html.escape(cfg.display_name)} "
                f"{_confidence_badge(cfg)}</td>"
                f"<td>{cfg.protocol}</td><td>{ping}</td>"
                f"<td><code>{html.escape(cfg.raw)}</code></td>"
                "</tr>"
            )
    body_html = f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<style>
body{{font-family:system-ui,Tahoma,sans-serif;direction:rtl;margin:20px}}
table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #ddd;padding:6px;font-size:12px}}
th{{background:#f5f5f5}}code{{direction:ltr;display:inline-block;word-break:break-all}}
tr.grp td{{background:#eef6ff;font-weight:bold}} .st{{color:#555;font-weight:normal}}
</style></head>
<body>
<h2>کانفیگ‌های V2Ray — گزارش ایجنت</h2>
<p>کل: {len(ranked)} · موتور تست: {meta.get('engine','n/a')} · محل تست: {meta.get('tested_from','n/a')}</p>
<table>
<tr><th>#</th><th>نام</th><th>پروتکل</th><th>پینگ</th><th>کانفیگ</th></tr>
{''.join(rows)}
</table>
<p style="color:#666;font-size:12px">کانفیگ‌های رایگان ممکن است هر لحظه از کار بیفتند. برای تست نهایی در v2rayNG از Real delay استفاده کنید.</p>
</body></html>"""

    subject = f"کانفیگ‌های V2Ray — {len(good) or len(ranked)} کانفیگ ({stamp})"
    return {"subject": subject, "body_text": "\n".join(text_lines), "body_html": body_html}
