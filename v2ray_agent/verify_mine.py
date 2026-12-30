#!/usr/bin/env python3
"""Verify *your own* server — or any single config — with the same hard gate
that the live-test pipeline uses for public configs.

Why this exists
---------------
A VPS is only useful once you have seen, with your own eyes, that a real
client tunnel through it delivers real TikTok/Instagram content.  Ping is
not evidence; a TCP handshake is not evidence.  This script opens a real
xray tunnel from this machine to the server and then:

  * downloads the *actual* pages of Google / YouTube / Telegram / Gemini /
    TikTok / Instagram and checks for page markers (a block page, a login
    wall or an empty body fails),
  * repeats the TikTok and Instagram checks a second time (anti-flake),
  * probes the mobile app APIs of Instagram and TikTok through the tunnel,
  * reads the exit country/IP (must not be Iran),
  * measures real throughput (general + Telegram CDN).

Usage
-----
    # the subscription link printed by personal_server/setup.sh
    python3 verify_mine.py --sub http://1.2.3.4:8080/sub.txt

    # raw links / a local file with links
    python3 verify_mine.py --link "vless://..." --link "ss://..."
    python3 verify_mine.py --sub-file sub.txt

    # a subscription that is base64-encoded (most panels)
    python3 verify_mine.py --sub https://panel.example.com/sub/abc

Exit code 0 means every tested config passed every gate.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_sites import SITES, test_config_sites          # noqa: E402
from parser import Config, parse_share_link, parse_subscription  # noqa: E402
from tester import download_xray, find_xray               # noqa: E402

# Human explanation for every rejection code the gate can produce.
REASONS = {
    "bad_config": "لینک قابل خواندن نبود (پارامترهای ناقص/خراب)",
    "xray_start": "تونل بالا نیامد: کلید اشتباه، پورت بسته یا فایروال ابری",
    "no_latency": "داخل تونل هیچ پاسخی نیامد",
    "exit_iran": "خروجِ سرور داخل ایران است (چیزی باز نمی‌شود)",
    "app:none": "API اپ تیک‌تاک/اینستاگرام باز نشد",
}

GOOD = "\033[92m✔\033[0m"
BAD = "\033[91m✘\033[0m"


def _reason_text(reason: str) -> str:
    if reason in REASONS:
        return REASONS[reason]
    if reason.startswith("site:"):
        return f"محتوای واقعی «{reason[5:]}» از داخل تونل نیامد"
    if reason.startswith("flake:"):
        return f"«{reason[6:]}» بار اول آمد و بار دوم نیامد (کانفیگ لرزان)"
    if reason.startswith("slow:"):
        return f"سرعت واقعی کم است ({reason[5:]})"
    return reason


def _fetch(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "v2rayagent/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:   # noqa: S310
        raw = resp.read()
    text = raw.decode("utf-8", "ignore")
    if "://" not in text:
        # most panels return a base64 blob
        try:
            pad = "=" * (-len(text.strip()) % 4)
            text = base64.b64decode(text.strip() + pad).decode("utf-8", "ignore")
        except Exception:
            pass
    return text


def collect_configs(args) -> list[Config]:
    configs: list[Config] = []
    for link in args.link or []:
        cfg = parse_share_link(link.strip(), source="cli")
        if cfg:
            configs.append(cfg)
    for path in args.sub_file or []:
        text = Path(path).read_text(encoding="utf-8", errors="ignore")
        configs.extend(parse_subscription(text, source=str(path)))
    for url in args.sub or []:
        text = _fetch(url)
        configs.extend(parse_subscription(text, source=url))
    seen: set[tuple] = set()
    unique: list[Config] = []
    for cfg in configs:
        key = (cfg.protocol, cfg.address, cfg.port, cfg.uuid or cfg.password)
        if key in seen:
            continue
        seen.add(key)
        unique.append(cfg)
    return unique


def ensure_xray() -> str:
    bin_path = find_xray(os.environ.get("XRAY_BIN", ""))
    if bin_path:
        return bin_path
    print("xray-core نصب نیست؛ دانلود می‌کنم ...", flush=True)
    bin_path = download_xray()
    if not bin_path:
        print("دانلود xray شکست خورد. دستی نصب کن: https://github.com/XTLS/Xray-core", flush=True)
        raise SystemExit(3)
    return bin_path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sub", action="append", help="subscription URL (http/b64)")
    ap.add_argument("--sub-file", action="append", help="local file with links")
    ap.add_argument("--link", action="append", help="a single share link")
    ap.add_argument("--min-mbps", type=float,
                    default=float(os.environ.get("MIN_MBPS", "3")))
    ap.add_argument("--timeout", type=int, default=int(os.environ.get("TIMEOUT", "10")))
    ap.add_argument("--json", help="write the full result as JSON here")
    args = ap.parse_args()

    if not (args.link or args.sub or args.sub_file):
        ap.error("یکی از --sub / --sub-file / --link لازم است")

    configs = collect_configs(args)
    if not configs:
        print("هیچ کانفیگی پیدا نشد.", flush=True)
        return 2

    bin_path = ensure_xray()
    print(f"xray: {bin_path}", flush=True)
    print(f"{len(configs)} کانفیگ | گیت: ۶ سایت واقعی + تیک‌تاک/اینستا دو بار + "
          f"API اپ + خروج غیرایرانی + حداقل {args.min_mbps:g}Mbps\n", flush=True)

    results = []
    failed = 0
    for idx, cfg in enumerate(configs, 1):
        label = cfg.display_name if hasattr(cfg, "display_name") else cfg.name
        print(f"[{idx}/{len(configs)}] {cfg.protocol:<6} {cfg.address}:{cfg.port}  {label}",
              end="  ", flush=True)
        started = time.time()
        if os.environ.get("XRAY_DEBUG"):
            os.environ["XRAY_LOG"] = f"/tmp/client-{idx}-{cfg.protocol}.log"
        info, reason = test_config_sites(bin_path, cfg, timeout=args.timeout,
                                         min_mbps=args.min_mbps)
        took = time.time() - started
        if info is None:
            failed += 1
            print(f"{BAD} {_reason_text(reason)}  ({took:.0f}s)", flush=True)
            results.append({"link": cfg.raw, "ok": False, "reason": reason,
                            "seconds": round(took, 1)})
            continue
        sites = info.get("sites", {})
        ok_sites = [name for name, _, _, _ in SITES
                    if (sites.get(name) or {}).get("ok")]
        app_hits = (sites.get("app_hits") or {}).get("hits", 0)
        print(f"{GOOD} exit={info['exit_country']} "
              f"speed={info['mbps']:.1f}Mbps (tg {info['tg_mbps']:.1f}) "
              f"sites={len(ok_sites)}/6 app={app_hits}/2  ({took:.0f}s)", flush=True)
        info["ok"] = True
        info["seconds"] = round(took, 1)
        results.append(info)

    passed = len(results) - failed
    print("\n" + "=" * 62)
    print(f"  قبولی: {passed}/{len(results)}   "
          f"(گیت: محتوای واقعی ۶ سایت + تیک‌تاک/اینستا ×۲ + API اپ + سرعت)")
    if failed:
        print("  کانفیگ‌های ردشده را بالا ببین؛ پیام هر کدام دلیل دقیق را می‌گوید.")
    else:
        print("  هر کدام را در اپ import کن — این‌ها روی همین خط تست شده‌اند.")
    print("=" * 62, flush=True)

    if args.json:
        Path(args.json).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json).write_text(json.dumps(results, indent=2, ensure_ascii=False),
                                   encoding="utf-8")
        print(f"JSON: {args.json}", flush=True)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
