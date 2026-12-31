#!/usr/bin/env python3
"""Read a run report and say whether the tunnel really carried content."""
import re
import sys


def grab(text: str, name: str) -> str:
    match = re.search(rf"== {re.escape(name)} ==\n(\S+)", text)
    return match.group(1) if match else "—"


def main() -> int:
    text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    code = grab(text, "generate_204").strip()
    tiktok = grab(text, "tiktok")
    instagram = grab(text, "instagram")
    google = grab(text, "google")

    tiktok_bytes = int(re.sub(r"\D", "", tiktok) or 0)
    ok = code == "204" and tiktok_bytes > 50_000

    print()
    print("نتیجه:", "✅ تونل واقعاً کار می‌کند" if ok else "❌ از این مسیر وصل نشد")
    print(f"  generate_204: {code} | گوگل: {google} | تیک‌تاک: {tiktok} | اینستاگرام: {instagram}")
    if code == "204" and not ok:
        print("  ۲۰۴ سالم است ولی محتوا نیامد → مشکل مسیر/DPI سمت شماست، نه worker.")
        print("  پروفایل را با --fragment true بساز یا در Hiddify دکمهٔ Fragment را روشن کن.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
