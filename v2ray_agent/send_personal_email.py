#!/usr/bin/env python3
"""Mail the personal subscription link — only when the list actually changed.

Safety rules (REUSE_PROMPT.md):
  * credentials come only from the environment
    (GMAIL_USER / GMAIL_APP_PASSWORD / EMAIL_TO);
  * the "last sent" marker is written only after a successful SMTP send;
  * a SHA-256 of the published list is stored, so an unchanged list never
    produces a duplicate mail;
  * a cooldown keeps the mailbox quiet when the list churns every 5 minutes.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import smtplib
import sys
import time
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PERSONAL_PATH = ROOT / "sub_personal.txt"
STATE_DIR = ROOT.parent / "ci-results"
HASH_PATH = STATE_DIR / "personal_sent.sha"
TIME_PATH = STATE_DIR / "personal_sent_at"
RESULT_PATH = ROOT / "out" / "personal_winners.json"

#: The workflow sets PERSONAL_SUB_URL to its own branch
#: (raw.../<ref_name>/v2ray_agent/sub_personal.txt); the default is the
#: stable main-branch URL used by the scheduled runs on main.
DEFAULT_PERSONAL_URL = (
    "https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/"
    "main/v2ray_agent/sub_personal.txt"
)


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    if not PERSONAL_PATH.exists():
        print("no sub_personal.txt — nothing to send")
        return 0

    content = PERSONAL_PATH.read_text(encoding="utf-8").strip()
    if not content:
        print("sub_personal.txt is empty — nothing to send")
        return 0
    digest = _sha(content)

    gmail_user = os.environ.get("GMAIL_USER", "").strip()
    gmail_pass = os.environ.get("GMAIL_APP_PASSWORD", "").strip()
    email_to = os.environ.get("EMAIL_TO", "").strip()
    personal_url = os.environ.get("PERSONAL_SUB_URL", DEFAULT_PERSONAL_URL).strip()
    cooldown = int(os.environ.get("MAIL_COOLDOWN_MIN", "60"))

    if not (gmail_user and gmail_pass and email_to):
        print("SMTP secrets not configured — list updated, email skipped")
        return 0

    # unchanged list -> no mail
    if HASH_PATH.exists() and HASH_PATH.read_text(encoding="utf-8").strip() == digest:
        print("not_due: the personal list did not change")
        return 0

    # cooldown
    if TIME_PATH.exists():
        try:
            last = float(TIME_PATH.read_text(encoding="utf-8").strip())
        except ValueError:
            last = 0.0
        waited = (time.time() - last) / 60
        if waited < cooldown:
            print(f"not_due: last mail was {waited:.0f} min ago "
                  f"(cooldown {cooldown} min)")
            return 0

    winners = []
    if RESULT_PATH.exists():
        try:
            winners = json.loads(RESULT_PATH.read_text(encoding="utf-8")).get("winners", [])
        except ValueError:
            winners = []

    top = winners[:5]
    top_lines = []
    for i, w in enumerate(top, 1):
        ig_ms = (w.get("sites") or {}).get("instagram", {}).get("ms", "—")
        top_lines.append(
            f"{i}) {w['protocol'].upper()} — {w['address']}:{w['port']} — "
            f"خروجی {w.get('exit_country', '—')} | "
            f"پینگ ایران {w.get('iran_rtt_ms') if w.get('iran_rtt_ms') is not None else '—'}ms | "
            f"اینستاگرام {ig_ms}ms ✓")

    now = dt.datetime.now(dt.timezone.utc)
    subject = (f"لیست اختصاصی شما — {len(content.splitlines())} کانفیگ "
               f"تست‌شده ({now.strftime('%H:%M UTC')})")
    body_text = (
        "سلام 👋\n\n"
        f"لیست اختصاصی شما به‌روز شد: {len(content.splitlines())} کانفیگ که همین الان "
        "• تازه از نودهای داخل ایران (تهران) قابل دسترسی‌اند (حداقل ۲ نود) "
        "• با تونل واقعی اینستاگرام را باز کردند ✓\n\n"
        f"لینک اختصاصی (یک بار در اپ اضافه کنید، بعد فقط Update subscription):\n"
        f"{personal_url}\n\n"
        "۵ کانفیگ برتر:\n" + ("\n".join(top_lines) if top_lines else "—") + "\n\n"
        "این لیست به‌صورت دوره‌ای دوباره با همین دو گیت تست می‌شود و "
        "کانفیگ مرده یا بلاک‌شده از ایران خودکار حذف می‌شود.\n\n"
        "— V2Ray Config Agent\n"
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
        print(f"SMTP send failed (will retry on the next refresh): {exc}", file=sys.stderr)
        return 1

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    HASH_PATH.write_text(digest + "\n", encoding="utf-8")
    TIME_PATH.write_text(str(time.time()) + "\n", encoding="utf-8")
    print(f"personal list e-mail sent to {email_to}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
