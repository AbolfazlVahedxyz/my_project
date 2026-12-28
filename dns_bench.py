#!/usr/bin/env python3
"""
⭐ Brawl Stars DNS Benchmark — ابزار پیدا کردن سریع‌ترین DNS رایگان برای اینترنت خودت

بدون هیچ کتابخانه‌ی اضافه‌ای (فقط پایتون استاندارد) روی ویندوز، مک و لینوکس اجرا می‌شه.

نحوه اجرا:
    python dns_bench.py
    python dns_bench.py --count 5
    python dns_bench.py --server 1.1.1.1 --server 8.8.8.8

خروجی: جدول مرتب‌شده‌ی DNSها بر اساس میانه‌ی زمان پاسخ به دامنه‌های سوپرسل
       + بهترین ترکیب پیشنهادی به‌همراه دستور تنظیم برای اندروید/آیفون/ویندوز.

نکته‌ی صادقانه: این ابزار زمان «پیدا شدن آدرس سرور» (DNS lookup) رو اندازه می‌گیره.
پینگ داخل مچ بعد از وصل شدن مستقیم به IP سرور سوپرسل حساب می‌شه و به مسیر اینترنتت بستگی داره.
DNS خوب یعنی ورود سریع، بدون گیر کردن روی ۲۰٪ و بدون خطای Supercell ID.
"""

import argparse
import json
import random
import socket
import statistics
import struct
import sys
import time

# ---------------------------------------------------------------- DNS servers
# (نام فارسی/انگلیسی, دسته, DNS اصلی, DNS دوم, نام میزبان Private DNS اندروید)
SERVERS = [
    ("الکترو (Electro)",   "iran",  "78.157.42.100",  "78.157.42.101",  "dns.elteam.ir"),
    ("رادار گیم (Radar)",  "iran",  "10.202.10.10",   "10.202.10.11",   ""),
    ("۴۰۳ آنلاین (403)",   "iran",  "10.202.10.202",  "10.202.10.102",  "dns.403.online"),
    ("شکن (Shecan)",       "iran",  "178.22.122.100", "185.51.200.2",   "free.shecan.ir"),
    ("بگذر (Begzar)",      "iran",  "185.55.226.26",  "185.55.225.25",  ""),
    ("کلودفلر Cloudflare", "world", "1.1.1.1",        "1.0.0.1",        "one.one.one.one"),
    ("Quad9",              "world", "9.9.9.9",        "149.112.112.112","dns.quad9.net"),
    ("گوگل Google",        "world", "8.8.8.8",        "8.8.4.4",        "dns.google"),
    ("AdGuard",            "world", "94.140.14.14",   "94.140.15.15",   "dns.adguard-dns.com"),
]

# دامنه‌هایی که موقع ورود به براول استارز استفاده می‌شن + یه دامنه‌ی عمومی برای مقایسه
DOMAINS = ["supercell.com", "www.supercell.com", "google.com"]


def build_query(domain: str, qid: int) -> bytes:
    """ساخت یه بسته‌ی DNS کوئری نوع A (بدون نیاز به dnslib)."""
    header = struct.pack("!HHHHHH", qid, 0x0100, 1, 0, 0, 0)  # RD=1, QDCOUNT=1
    qname = b"".join(bytes([len(part)]) + part.encode() for part in domain.split(".")) + b"\x00"
    return header + qname + struct.pack("!HH", 1, 1)  # TYPE=A, CLASS=IN


def query_once(server: str, domain: str, timeout: float = 2.0):
    """یه کوئری به DNS می‌فرسته و زمان پاسخ (ms) رو برمی‌گردونه؛ خطا => None"""
    qid = random.randint(0, 65535)
    packet = build_query(domain, qid)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)
    try:
        start = time.perf_counter()
        sock.sendto(packet, (server, 53))
        data, _ = sock.recvfrom(512)
        elapsed = (time.perf_counter() - start) * 1000
        if len(data) < 12:
            return None
        rid, flags = struct.unpack("!HH", data[:4])
        rcode = flags & 0x000F
        if rid != qid or rcode != 0:  # NOERROR=0
            return None
        return elapsed
    except (socket.timeout, OSError):
        return None
    finally:
        sock.close()


def bench_server(name: str, server: str, tries: int):
    """هر سرور رو چند بار برای دامنه‌های مختلف تست می‌کنه؛ اولین پاسخ رو (کش سرد) دور می‌ندازه."""
    times = []
    for _ in range(tries):
        ms = query_once(server, DOMAINS[0])
        if ms is not None:
            times.append(ms)
    if len(times) > 1:
        times = times[1:]  # پاسخ اول کش سرد است، حذفش کن
    if not times:
        return {"name": name, "server": server, "median": None, "ok": 0, "total": tries}
    return {"name": name, "server": server, "median": round(statistics.median(times), 1),
            "min": round(min(times), 1), "ok": len(times), "total": tries}


def main():
    ap = argparse.ArgumentParser(description="تست سرعت DNS برای براول استارز ⭐")
    ap.add_argument("--count", type=int, default=5, help="تعداد تست برای هر DNS (پیش‌فرض ۵)")
    ap.add_argument("--server", action="append", dest="extra",
                    help="افزودن DNS دلخواه؛ مثال: --server 1.1.1.1")
    ap.add_argument("--json", action="store_true", help="خروجی JSON")
    args = ap.parse_args()

    servers = [(n, c, p, s, priv) for (n, c, p, s, priv) in SERVERS]
    if args.extra:
        for ip in args.extra:
            servers.append((f"custom {ip}", "custom", ip, "", ""))

    print("\n⭐ Brawl Stars DNS Benchmark")
    print("در حال تست DNSها روی دامنه‌ی supercell.com ...\n")

    results = []
    by_ip = {}
    for name, cat, primary, secondary, priv in servers:
        r = bench_server(name, primary, args.count)
        r.update({"category": cat, "secondary": secondary, "private_dns": priv})
        by_ip[primary] = r
        results.append(r)
        status = f"{r['median']} ms" if r["median"] is not None else "❌ بدون پاسخ (timeout)"
        print(f"  {name:<24} {primary:<17} {status}")

    ranked = sorted([r for r in results if r["median"] is not None], key=lambda r: r["median"])

    print("\n" + "=" * 62)
    if not ranked:
        print("❌ هیچ DNSـی پاسخ نداد! یعنی پورت 53 روی شبکه‌ات بسته است یا اینترنت نداری.")
        print("   یه بار بدون فیلترشکن/با وای‌فای دیگه تست کن.")
    else:
        print("🏆 نتیجه — سریع‌ترین DNSها برای اینترنت تو:")
        for i, r in enumerate(ranked[:5], 1):
            print(f"   {i}. {r['name']}  ({r['server']})  →  میانه {r['median']}ms")
        best = ranked[0]
        print("\n" + "-" * 62)
        print(f"✅ پیشنهاد نهایی: {best['name']}")
        print(f"   DNS اصلی : {best['server']}")
        if best["secondary"]:
            print(f"   DNS دوم  : {best['secondary']}")
        if best["private_dns"]:
            print(f"   اندروید Private DNS: {best['private_dns']}")
        print("""
📱 تنظیم در گوشی:
   اندروید: تنظیمات ← شبکه و اینترنت ← Private DNS ← نام میزبان خصوصی
            (برای DNSهای عددی، از تنظیمات وای‌فای دستی وارد کن)
   آیفون : تنظیمات ← Wi-Fi ← (i) کنار شبکه ← Configure DNS ← Manual ← Add Server
   ویندوز: Properties کارت شبکه ← IPv4 ← Use the following DNS addresses
            بعد در CMD بزن: ipconfig /flushdns""")

        if best["category"] == "iran" and len(ranked) > 1:
            print("\n💡 اگه این DNS بازی رو باز نکرد، به ترتیب اینا رو هم تست کن:")
            for r in ranked[1:4]:
                print(f"   - {r['name']}: {r['server']} / {r['secondary']}")

    if args.json:
        print("\n---JSON---")
        print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
