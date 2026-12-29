#!/usr/bin/env python3
"""Publish v2ray_agent/sub.txt and mail the updated link (Gmail SMTP_SSL).

Safety rules (from REUSE_PROMPT.md):
- credentials come ONLY from environment variables
  (GMAIL_USER, GMAIL_APP_PASSWORD, EMAIL_TO) — never from code or logs;
- ``last_sent_hour`` is written ONLY after a successful SMTP send, so a failed
  send is retried on the next run instead of being marked as done;
- the idempotency key is the current UTC hour (YYYY-MM-DDTHH);
- the existing subscription file is NEVER emptied: a failed or empty test run
  keeps the last good list.

Output: ``v2ray_agent/sub.txt`` (sorted fastest / best from Iran first).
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
MIN_PUBLISH = int(os.environ.get("MIN_PUBLISH", "3"))
#: The workflow sets SUB_URL to its own branch
#: (raw.../<ref_name>/v2ray_agent/sub.txt); the default is the stable
#: main-branch URL used by the scheduled runs on main.
DEFAULT_SUB_URL = (
    "https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/"
    "main/v2ray_agent/sub.txt"
)


def _fmt(v, suffix: str = "ms") -> str:
    if v is None:
        return "—"
    return f"{v}{suffix}"


def publish(winners: list[dict]) -> int:
    """Write the winners to sub.txt atomically.  Returns the number written."""
    links = [w["link"].strip() for w in winners if w.get("link")]
    if len(links) < MIN_PUBLISH:
        print(f"only {len(links)} winner(s) — keeping the previous sub.txt")
        return 0
    tmp = SUB_PATH.with_suffix(".txt.tmp")
    tmp.write_text("\n".join(links) + "\n", encoding="utf-8")
    tmp.replace(SUB_PATH)
    print(f"published {len(links)} config(s) to {SUB_PATH.name}")
    return len(links)


def main() -> int:
    if not WINNERS_PATH.exists():
        print("no out/site_winners.json found — nothing to publish")
        return 0

    data = json.loads(WINNERS_PATH.read_text(encoding="utf-8"))
    winners = sorted(data.get("winners") or [], key=lambda x: x.get("score", 99999))
    published = publish(winners)
    if published == 0:
        return 0

    # --- idempotency: one email per UTC hour -----------------------------
    now_utc = dt.datetime.now(dt.timezone.utc)
    hour_key = now_utc.strftime("%Y-%m-%dT%H")
    if MARKER_PATH.exists() and MARKER_PATH.read_text(encoding="utf-8").strip() == hour_key:
        print(f"not_due: already sent email for {hour_key} UTC")
        return 0

    gmail_user = os.environ.get("GMAIL_USER", "").strip()
    gmail_pass = os.environ.get("GMAIL_APP_PASSWORD", "").strip()
    email_to = os.environ.get("EMAIL_TO", "").strip()
    sub_url = os.environ.get("SUB_URL", DEFAULT_SUB_URL).strip()

    if not (gmail_user and gmail_pass and email_to):
        print("SMTP secrets not configured (GMAIL_USER / GMAIL_APP_PASSWORD / EMAIL_TO)"
              " — subscription updated, email skipped")
        return 0

    top = winners[:5]
    top_lines = []
    for i, w in enumerate(top, 1):
        top_lines.append(
            f"{i}) {w['protocol'].upper()} — {w['address']}:{w['port']} — "
            f"خروجی {w.get('exit_country', '—')} | "
            f"پینگ ایران {_fmt(w.get('iran_rtt_ms'))} | "
            f"تلگرام {_fmt(w.get('tg_mbps'), 'Mbps')} | "
            f"سرعت {_fmt(w.get('mbps'), 'Mbps')}")

    subject = (f"آپدیت ساعتی V2Ray — {published} کانفیگ تأییدشده "
               f"(تست‌شده از داخل ایران) — {now_utc.strftime('%Y-%m-%d %H:%M UTC')}")
    body_text = (
        "سلام 👋\n\n"
        f"لیست ساعتی کانفیگ‌های V2Ray آپدیت شد: {published} کانفیگ.\n\n"
        "این بار هر کانفیگ:\n"
        "• از داخل ایران (نودهای تهران) از حداقل ۲ نود قابل دسترسی بوده\n"
        "• محتوای واقعی گوگل، یوتوب، تلگرام، جمنای، تیک‌تاک و اینستاگرام را باز کرده\n"
        "• خروجی‌اش ایرانی نبوده (برای تیک‌تاک/اینستاگرام الزامی است)\n"
        "• سرعت دانلود و سرعت CDN تلگرامش اندازه‌گیری و تأیید شده\n\n"
        f"لینک سابسکریپشن (یکجا کپی و پیست کنید):\n{sub_url}\n\n"
        "۵ کانفیگ برتر:\n" + "\n".join(top_lines) + "\n\n"
        "در برنامه روی Update subscription بزنید و یک بار Real delay بگیرید.\n\n"
        "— V2Ray Config Agent (hourly)\n"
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
        print(f"SMTP send failed (will retry next run): {exc}", file=sys.stderr)
        return 1

    MARKER_PATH.parent.mkdir(parents=True, exist_ok=True)
    MARKER_PATH.write_text(hour_key + "\n", encoding="utf-8")
    print(f"email sent to {email_to} and marked {hour_key} UTC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
