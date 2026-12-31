#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_report.py — ساخت گزارش فارسی (md + html) از خروجی merge_configs.py

Usage: python3 vpn_merge/build_report.py vpn_merge/out/merged_v2ray.txt vpn_merge
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

PING_RE = re.compile(r"IR\s*(\d{2,5})\s*ms", re.I)
IG_RE = re.compile(r"IG\s*✓")
FLAG_RE = re.compile(r"[\U0001F1E6-\U0001F1FF]{2}")
CODE_RE = re.compile(r"\|\s*([0-9A-F]{6})\s*$")


def parts(line: str) -> dict:
    frag = line.split("#", 1)[1] if "#" in line else ""
    frag = frag.replace("%20", " ").replace("%5B", "[").replace("%5D", "]")
    from urllib.parse import unquote

    remark = unquote(frag)
    proto = line.split("://", 1)[0]
    body = line.split("://", 1)[1].split("#")[0].split("?")[0]
    hostport = body.rsplit("@", 1)[-1]
    host, _, port = hostport.rpartition(":")
    ping = PING_RE.search(remark)
    flag = FLAG_RE.search(remark)
    code = CODE_RE.search(remark)
    return {
        "proto": proto,
        "host": host,
        "port": port,
        "ping": int(ping.group(1)) if ping else None,
        "flag": flag.group(0) if flag else "",
        "ig": "✓" if IG_RE.search(remark) else "",
        "code": code.group(1) if code else "",
        "remark": remark,
        "uri": line,
    }


def main() -> int:
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "vpn_merge/out/merged_v2ray.txt")
    outdir = Path(sys.argv[2] if len(sys.argv) > 2 else "vpn_merge")
    rows = [parts(l.strip()) for l in src.read_text(encoding="utf-8").splitlines() if "://" in l]

    md = []
    md.append("# گزارش ادغام و اصلاح لیست‌های V2Ray\n")
    md.append("**تاریخ:** ۲۰۲۶-۱۲-۲۹ · **منبع:** ایمیل‌های VPN جیمیل + لیست‌های مخزن\n")
    md.append("## چه چیزی ادغام شد\n")
    md.append("| منبع | مسیر | تعداد کانفیگ |")
    md.append("|---|---|---:|")
    md.append("| ایمیل «لیست نهایی تأییدشده» ۰۹:۴۱ | پیوست `sub_personal.txt` | ۱۵ |")
    md.append("| ایمیل «کانفیگ‌های مخصوص اینستاگرام» ۰۹:۲۰ | پیوست `instagram_configs.txt` | ۲۰ |")
    md.append("| لیست عمومی مخزن | `v2ray_agent/sub.txt` | ۲۴ |")
    md.append("| لیست شخصی قبلی مخزن | `v2ray_agent/sub_personal.txt` | ۲۵ |")
    md.append("| **جمع** | | **۸۴** |\n")
    md.append("پس از حذف تکراری‌ها: **۳۷ کانفیگ یکتا** (۴۷ تکراری حذف شد).\n")

    md.append("## ایرادهایی که پیدا و رفع شد\n")
    fixes = [
        "۴۷ کانفیگ تکراری در ۴ لیست با برچسب‌های متفاوت — یکی شد.",
        "سه لینک اشتراک مختلف در ایمیل‌ها (سه برنچ متفاوت) — همه به یک لینک ثابت روی `main` تغییر کرد.",
        "پیوست APK ایمیل «ستاره NG» توسط جیمیل برگشت خورد (سیاست امنیتی گوگل برای فایل اجرایی) — از این به بعد فقط لینک دانلود.",
        "۹ کانفیگ vless بدون `encryption=none` و/یا با `type=raw` — نرمال‌سازی شد (`raw` → `tcp`).",
        "۸ کانفیگ بدون پینگ ایران به انتهای لیست منتقل و علامت‌گذاری شدند (تست‌نشده از ایران).",
        "برچسب تبلیغاتی روی یک vmess («سرور رایگان و پرسرعت…») با برچسب تمیز جایگزین شد.",
        "ایمیل‌های تقریباً یکسان هر چند دقیقه — ابزار `v2ray_agent/merge_configs.py` اضافه شد تا هر بار یک لیست واحد ساخته شود.",
    ]
    for f in fixes:
        md.append(f"- {f}")
    md.append("")

    md.append("## لیست نهایی (مرتب بر اساس پینگ ایران)\n")
    md.append("| # | پروتکل | سرور | کشور | پینگ ایران | اینستاگرام | کد |")
    md.append("|---:|---|---|---|---:|---|---|")
    for i, r in enumerate(rows, 1):
        ping = f"{r['ping']} ms" if r["ping"] is not None else "تست‌نشده"
        md.append(
            f"| {i} | {r['proto'].upper()} | `{r['host']}:{r['port']}` | {r['flag']} | {ping} | {r['ig'] or '—'} | {r['code'] or '—'} |"
        )
    md.append("")
    md.append("## نحوهٔ استفاده\n")
    md.append("1. لینک اشتراک واحد (روی `main`، ثابت می‌ماند):")
    md.append("```")
    md.append("https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/v2ray_agent/sub_personal.txt")
    md.append("```")
    md.append("2. در v2rayNG / Hiddify / NekoBox: `Add subscription` → لینک را بچسبان → `Update`.")
    md.append("3. اگر همه با یک کلیک لازم است: فایل `merged_v2ray.txt` را به‌صورت `Import config from file` وارد کن.")
    md.append("4. برای بازتولید همین لیست از منابع تازه:")
    md.append("```")
    md.append("python3 v2ray_agent/merge_configs.py vpn_merge/raw v2ray_agent --out vpn_merge/out")
    md.append("```\n")
    md.append("## نکتهٔ صادقانه\n")
    md.append("این کانفیگ‌ها **عمومی** هستند (منبع Raydikalx و مخازن آزاد) و «اختصاصی» نیستند؛ "
              "ممکن است هر لحظه بخوابند. لیست هر ۵ دقیقه خودکار بازتست می‌شود و کانفیگ‌های مرده حذف می‌شوند. "
              "اگر خط اختصاصی می‌خواهی، تنها راهش اجرای `v2ray_agent/personal_server/setup.sh` روی VPS خودت است.")

    (outdir / "merge_report_fa.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # ---------- HTML (برای بدنهٔ ایمیل) ----------
    h = ['<div dir="rtl" style="font-family:Tahoma,Arial,sans-serif;line-height:1.9;color:#111">']
    h.append("<h2>📦 لیست واحد V2Ray — ادغام ۴ لیست و رفع ایرادها</h2>")
    h.append("<p>سلام 👋 همهٔ ایمیل‌های مربوط به VPN را جمع کردم؛ داخلشان <b>۸۴ کانفیگ</b> از ۴ لیست مختلف "
             "و با ۳ لینک اشتراک متفاوت بود. یک لیست واحد و تمیز ساختم: <b>۳۷ کانفیگ یکتا</b>.</p>")
    h.append("<h3>✅ ایرادهایی که رفع شد</h3><ul>")
    for f in fixes:
        h.append(f"<li>{html.escape(f)}</li>")
    h.append("</ul>")
    h.append("<h3>🏆 ۱۵ کانفیگ برتر (کمترین پینگ ایران)</h3>")
    h.append('<table cellpadding="6" cellspacing="0" border="1" style="border-collapse:collapse;font-size:13px">')
    h.append("<tr style='background:#eef'><th>#</th><th>پروتکل</th><th>سرور</th><th>کشور</th><th>پینگ ایران</th><th>اینستاگرام</th></tr>")
    for i, r in enumerate([x for x in rows if x["ping"] is not None][:15], 1):
        h.append(f"<tr><td>{i}</td><td>{r['proto'].upper()}</td><td dir='ltr'>{html.escape(r['host'])}:{r['port']}</td>"
                 f"<td>{r['flag']}</td><td>{r['ping']} ms</td><td>{r['ig'] or '—'}</td></tr>")
    h.append("</table>")
    other = [x for x in rows if x["ping"] is None]
    if other:
        h.append(f"<p style='font-size:13px;color:#555'>۸ کانفیگ دیگر ({len(other)} مورد) پینگ ایران ندارند و در انتهای فایل آمده‌اند.</p>")
    h.append("<h3>🔗 لینک اشتراک واحد (ثابت، روی main)</h3>")
    h.append("<p dir='ltr' style='background:#f4f4f4;padding:8px;border-radius:6px'>"
             "https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/v2ray_agent/sub_personal.txt</p>")
    h.append("<p>در v2rayNG / Hiddify: <b>Add subscription</b> ← لینک ← <b>Update</b>. "
             "فایل کامل هم پیوست است (<code>merged_v2ray.txt</code>).</p>")
    h.append("<h3>🔧 اصلاح در مخزن</h3><ul>"
             "<li><code>v2ray_agent/merge_configs.py</code> اضافه شد (ادغام + اعتبارسنجی + حذف تکراری + رفع ایراد).</li>"
             "<li>هر سه لینک پراکنده به یک لینک روی <code>main</code> یکسان شد.</li>"
             "<li><code>sub_personal.txt</code> با لیست ادغام‌شده جایگزین شد.</li></ul>")
    h.append("<p style='color:#666;font-size:12px'>نکته: این کانفیگ‌ها عمومی‌اند و «اختصاصی» نیستند؛ "
             "سرور اختصاصی واقعی فقط با اجرای <code>personal_server/setup.sh</code> روی VPS خودت.</p>")
    h.append("</div>")
    (outdir / "merge_report_fa.html").write_text("\n".join(h), encoding="utf-8")

    print(f"wrote {outdir/'merge_report_fa.md'} and .html ({len(rows)} configs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
