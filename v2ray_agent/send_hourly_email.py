#!/usr/bin/env python3
"""Update v2ray_agent/sub.txt and send an hourly Persian summary email via Gmail SMTP_SSL.

Follows the REUSE_PROMPT.md safety & idempotency rules:
- Credentials come ONLY from environment variables (GMAIL_USER, GMAIL_APP_PASSWORD, EMAIL_TO).
- Idempotency key is the current UTC hour (YYYY-MM-DDTHH) stored in ../ci-results/last_sent_hour.txt.
- last_sent_hour is written ONLY after a successful SMTP send.
- If SMTP env vars are not set, skips email cleanly (sub.txt is still updated).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WINNERS_PATH = ROOT / "out" / "site_winners.json"
SUB_PATH = ROOT / "sub.txt"
MARKER_PATH = ROOT.parent / "ci-results" / "last_sent_hour.txt"
DEFAULT_SUB_URL = (
    "https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/"
    "arena/b9cc6881-my-project/v2ray_agent/sub.txt"
)


def main() -> int:
    if not WINNERS_PATH.exists():
        print("no out/site_winners.json found — skipping")
        return 0

    data = json.loads(WINNERS_PATH.read_text(encoding="utf-8"))
    winners = sorted(data.get("winners") or [], key=lambda x: x.get("ping_ms", 99999))
    if not winners:
        print("0 winners — skipping sub.txt update and email")
        return 0

    # 1) Always update sub.txt atomically with verified links (sorted fastest first)
    links = [w["link"].strip() for w in winners if w.get("link")]
    tmp_sub = SUB_PATH.with_suffix(".txt.tmp")
    tmp_sub.write_text("\n".join(links) + "\n", encoding="utf-8")
    tmp_sub.replace(SUB_PATH)
    print(f"updated {SUB_PATH.name} with {len(links)} verified links")

    # 2) Check idempotency marker (UTC hour)
    now_utc = dt.datetime.now(dt.timezone.utc)
    hour_key = now_utc.strftime("%Y-%m-%dT%H")
    if MARKER_PATH.exists() and MARKER_PATH.read_text(encoding="utf-8").strip() == hour_key:
        print(f"not_due: already sent email for {hour_key} UTC")
        return 0

    # 3) Check SMTP credentials
    gmail_user = os.environ.get("GMAIL_USER", "").strip()
    gmail_pass = os.environ.get("GMAIL_APP_PASSWORD", "").strip()
    email_to = os.environ.get("EMAIL_TO", "").strip()
    sub_url = os.environ.get("SUB_URL", DEFAULT_SUB_URL).strip()

    if not (gmail_user and gmail_pass and email_to):
        print("SMTP secrets not configured (GMAIL_USER / GMAIL_APP_PASSWORD / EMAIL_TO) — skipping email")
        return 0

    top_lines = []
    for i, w in enumerate(winners[:5], 1):
        s = w.get("sites") or {}
        top_lines.append(
            f"{i}) {w['protocol'].upper()} — {w['address']}:{w['port']} — "
            f"Google {w['ping_ms']}ms / YouTube {s.get('youtube', {}).get('ms', '-')}ms / "
            f"Telegram {s.get('telegram', {}).get('ms', '-')}ms / "
            f"TikTok {s.get('tiktok', {}).get('ms', '-')}ms"
        )

    subject = f"آپدیت ساعتی V2Ray — {len(links)} کانفیگ تأییدشده ({now_utc.strftime('%Y-%m-%d %H:%M UTC')})"
    body_text = (
        f"سلام 👋\n\n"
        f"لیست ساعتی کانفیگ‌های V2Ray آپدیت شد.\n"
        f"همهٔ {len(links)} کانفیگ با xray-core تست زنده شده‌اند و گوگل، یوتوب، تلگرام، جمنای، تیک‌تاک و اینستاگرام را باز کردند.\n\n"
        f"لینک سابسکریپشن (یکجا کپی و پیست کنید):\n{sub_url}\n\n"
        f"۵ کانفیگ سریع‌ترین:\n" + "\n".join(top_lines) + "\n\n"
        f"— V2Ray Config Agent (hourly)\n"
    )

    msg = EmailMessage()
    msg["From"] = gmail_user
    msg["To"] = email_to
    msg["Subject"] = subject
    msg.set_content(body_text)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as smtp:
            smtp.login(gmail_user, gmail_pass)
            smtp.send_message(msg)
    except Exception as exc:
        print(f"SMTP send failed (will retry next hour): {exc}", file=sys.stderr)
        return 1

    # 4) Record last_sent_hour ONLY after successful send
    MARKER_PATH.parent.mkdir(parents=True, exist_ok=True)
    MARKER_PATH.write_text(hour_key + "\n", encoding="utf-8")
    print(f"email sent to {email_to} and marked {hour_key} UTC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
