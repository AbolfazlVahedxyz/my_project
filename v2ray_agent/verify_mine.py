#!/usr/bin/env python3
"""تست از خط خودتان — نسخه جدید «verify_mine.py» قدیمی.

روی خط داخل ایران اجرا کنید؛ فقط کانفیگ‌هایی در sub_personal.txt
می‌مانند که روی همان خط اینستاگرام (دو بار) + یوتیوب + تلگرام را
با محتوای واقعی باز کنند:

    python3 verify_mine.py            # بازبینی لیست فعلی
    python3 verify_mine.py --build    # ساخت از منابع + بازبینی

همه کار را personal_agent انجام می‌دهد؛ این فایل فقط میان‌بُر است.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from personal_agent import main

if __name__ == "__main__":
    argv = sys.argv[1:]
    if "--build" in argv:
        argv = [a for a in argv if a != "--build"]
        sys.exit(main(["--local", *argv]))
    sys.exit(main(["--local", "--check", *argv]))
