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
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_sites import SITES, _check_site, _exit_country, test_config_sites  # noqa: E402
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


# --------------------------------------------------------------------------- #
# WireGuard (فایل .conf) — برای تست کانفیگ رایگان WARP روی خط خودت
# --------------------------------------------------------------------------- #
def parse_wg_conf(path: str) -> tuple[dict, dict]:
    iface: dict = {}
    peer: dict = {}
    section = iface
    for raw in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.lower() == "[interface]":
            section = iface
            continue
        if line.lower() == "[peer]":
            section = peer
            continue
        key, sep, value = line.partition("=")
        if sep:
            section[key.strip().lower()] = value.strip()
    return iface, peer


def wg_outbound(iface: dict, peer: dict, endpoint: str = "") -> dict:
    addresses = [a.strip() for a in iface.get("address", "").split(",") if a.strip()]
    # قاعدهٔ اندازه‌گیری‌شده: allowedIPs باید با خانوادهٔ آدرس‌ها هم‌خوان باشد.
    # آدرس IPv6 بدون ::/0 (و برعکس) تونل را بی‌صدا می‌کشد.
    allowed = ["0.0.0.0/0"]
    if any(":" in a for a in addresses):
        allowed.append("::/0")
    settings = {
        "secretKey": iface.get("privatekey", ""),
        "address": addresses,
        "peers": [{
            "publicKey": peer.get("publickey", ""),
            "endpoint": endpoint or peer.get("endpoint", ""),
            "allowedIPs": allowed,
        }],
        "mtu": int(iface.get("mtu") or 1280),
    }
    return {"tag": "proxy", "protocol": "wireguard", "settings": settings}


def gate_with_outbound(xray: str, outbound: dict, timeout: int) -> int:
    """تونل را با این outbound بالا می‌آورد و همان گیت سخت را اجرا می‌کند."""
    import tempfile as _tf
    port = _free_port()
    tmp = Path(_tf.mkdtemp(prefix="gate-"))
    (tmp / "client.json").write_text(json.dumps({
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": port, "protocol": "socks",
                      "settings": {"auth": "noauth", "udp": False}}],
        "outbounds": [outbound, {"protocol": "freedom", "tag": "direct"}],
    }))
    proc = subprocess.Popen([xray, "run", "-c", str(tmp / "client.json")],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        if not _wait_port(port, 8):
            print(f"{BAD} تونل بالا نیامد (کلید/پورت/فایروال)")
            return 1
        country, ip = _exit_country(port, timeout=timeout)
        print(f"خروج: {country or '?'}  ({ip or '?'})")
        failures = 0
        for name, url, markers, min_bytes in SITES:
            rounds = (1, 2) if name in ("tiktok", "instagram") else (1,)
            for attempt in rounds:
                info = _check_site(port, name if attempt == 1 else f"{name}_2",
                                   url, markers, min_bytes, tmp, timeout=timeout)
                ok = bool(info.get("ok"))
                failures += 0 if ok else 1
                print(f"  {'✔' if ok else '✘'} {name}"
                      f"{'' if attempt == 1 else ' (بار دوم)'}  "
                      f"{info.get('bytes', 0)}B  {info.get('error', '') or ''}", flush=True)
        print("\n" + ("همهٔ سایت‌ها از داخل این تونل باز شدند." if not failures
                      else f"{failures} تست رد شد."))
        return 0 if not failures else 1
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


def _free_port() -> int:
    import socket as _socket
    with _socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_port(port: int, timeout: float = 8.0) -> bool:
    import socket as _socket
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with _socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.15)
    return False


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
    ap.add_argument("--wg", action="append",
                    help="فایل WireGuard (.conf) — مثلا warp.conf رایگان")
    ap.add_argument("--endpoint", default="",
                    help="با --wg: جایگزینی آدرس endpoint (ip:port)")
    ap.add_argument("--json", help="write the full result as JSON here")
    args = ap.parse_args()

    if not (args.link or args.sub or args.sub_file or args.wg):
        ap.error("یکی از --sub / --sub-file / --link / --wg لازم است")

    if args.wg:
        xray = ensure_xray()
        rc = 1
        for path in args.wg:
            iface, peer = parse_wg_conf(path)
            candidates = [args.endpoint] if args.endpoint else [peer.get("endpoint", "")]
            # اگر فایل لیست endpoint کنارش بود، در صورت شکست چندتای بعدی را هم امتحان کن
            listing = Path(path).with_name("warp_endpoints.txt")
            if listing.exists() and not args.endpoint:
                candidates += [l.strip() for l in listing.read_text().splitlines() if l.strip()]
            for endpoint in candidates[:4]:
                print(f"\n== {path} → {endpoint} ==")
                rc = gate_with_outbound(
                    xray, wg_outbound(iface, peer, endpoint), args.timeout)
                if rc == 0:
                    break
                print("— endpoint بعدی —")
        return rc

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
