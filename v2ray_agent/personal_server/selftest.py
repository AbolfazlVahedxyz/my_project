#!/usr/bin/env python3
"""خودت تست کن — بدون خرید هیچ سروری.

این همان آزمایشی است که من روی سرور ۳ دلاری اجرا کردم، ولی روی کامپیوتر خودت:
با `setup.sh` یک سرور واقعی روی 127.0.0.1 ساخته می‌شود، بالا می‌آید، و یک کلاینت
واقعی از داخلش به اینترنت وصل می‌شود. اگر این پاس شود یعنی:

  ✔ اسکریپت سالم است (کلید می‌سازد، کانفیگ می‌نویسد، سرور بالا می‌آید)
  ✔ REALITY بین کلاینت و سرور دست می‌دهد (نه پینگ، نه TCP ساده)
  ✔ از داخل تونل واقعاً دیتا رد می‌شود

یک نکتهٔ صادقانه: چون سرور و کلاینت هر دو روی همین کامپیوتر هستند، خروجِ ترافیک
همان IP خودت است. پس اگر داخل ایران باشی، تستِ محتوای تیک‌تاک/اینستاگرام اینجا
معنی ندارد (خروج ایرانی است) — این اسکریپت آن حالت را تشخیص می‌دهد و جدا گزارش
می‌کند. برای تست محتوا یا باید خروج غیرایرانی باشد، یا از `verify_mine.py` روی
یک سرور واقعی/کانفیگ آماده استفاده کنی.

اجرا:
    python3 personal_server/selftest.py                # همه‌چیز خودکار
    python3 personal_server/selftest.py --keep         # فایل‌ها را نگه دار
    XRAY_BIN=/path/to/xray python3 personal_server/selftest.py
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

GOOD, BAD, WARN = "\033[92m✔\033[0m", "\033[91m✘\033[0m", "\033[93m!\033[0m"


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_port(port: int, timeout: float = 8.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.15)
    return False


def ensure_xray() -> str:
    from tester import download_xray, find_xray
    binary = find_xray(os.environ.get("XRAY_BIN", ""))
    if binary:
        print(f"xray: {binary}")
        return binary
    print("xray-core پیدا نشد؛ دانلود می‌کنم …", flush=True)
    binary = download_xray()
    if not binary:
        raise SystemExit("دانلود xray شکست خورد — دستی از github.com/XTLS/Xray-core بگیر")
    return binary


def build_server(xray: str, workdir: Path, dest: str) -> tuple[Path, Path]:
    """setup.sh را در حالت DRY_RUN اجرا می‌کند و مسیر کانفیگ و ساب را برمی‌گرداند."""
    state = workdir / "state"
    subdir = workdir / "sub"
    env = dict(os.environ)
    env.update({
        "DRY_RUN": "1",
        "STATE_DIR": str(state),
        "SUB_DIR": str(subdir),
        "SERVER_IP": "127.0.0.1",
        "REALITY_PORT": str(free_port()),
        "SS_PORT": str(free_port()),
        "SUB_PORT": str(free_port()),
        "DEST": dest,
        "XRAY_BIN": xray,
    })
    print("\n[1/4] ساختن سرور با setup.sh …")
    proc = subprocess.run(["bash", str(HERE / "setup.sh")], env=env,
                          capture_output=True, text=True)
    for line in (proc.stdout or "").splitlines():
        if line.startswith("[setup]"):
            print("   " + line)
    if proc.returncode != 0:
        print(proc.stderr[-800:])
        raise SystemExit("setup.sh شکست خورد")
    conf = state / "config.json"
    sub = subdir / "sub.txt"
    if not conf.exists() or not sub.exists():
        raise SystemExit("setup.sh فایل کانفیگ/ساب نساخت")
    json.loads(conf.read_text())          # فقط برای اطمینان از سالم بودن JSON
    return conf, sub


def run_checks(xray: str, conf: Path, sub: Path, timeout: int) -> int:
    from check_sites import SITES, _check_site, _exit_country
    from parser import parse_subscription
    from tester import build_xray_config

    print("\n[2/4] بالا آوردن سرور ساخته‌شده …")
    server_log = conf.parent / "server.log"
    with open(server_log, "wb") as fh:
        server = subprocess.Popen([xray, "run", "-c", str(conf)], stdout=fh, stderr=fh)
    try:
        cfg_port = json.loads(conf.read_text())["inbounds"][0]["port"]
        if not wait_port(cfg_port):
            print(server_log.read_text(errors="ignore")[-800:])
            print(f"{BAD} سرور بالا نیامد")
            return 1
        print(f"   سرور روی 127.0.0.1:{cfg_port} بالا آمد")

        cfgs = parse_subscription(sub.read_text())
        print(f"\n[3/4] تونل از داخل سرور ({len(cfgs)} کانفیگ) …")
        failures = 0
        exit_country = ""
        for cfg in cfgs:
            socks = free_port()
            tmpdir = Path(tempfile.mkdtemp(prefix="selftest-"))
            (tmpdir / "client.json").write_text(
                json.dumps(build_xray_config(cfg, socks)))
            client = subprocess.Popen([xray, "run", "-c", str(tmpdir / "client.json")],
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                if not wait_port(socks, 6):
                    print(f"   {BAD} {cfg.protocol:<6} کلاینت بالا نیامد")
                    failures += 1
                    continue
                info = _check_site(socks, "neutral", "https://www.gstatic.com/generate_204",
                                   [], 100, tmpdir, timeout=timeout)
                if not info.get("ok"):
                    print(f"   {BAD} {cfg.protocol:<6} از داخل تونل دیتا رد نشد "
                          f"({info.get('error', '')})")
                    failures += 1
                    continue
                country, ip = _exit_country(socks, timeout=timeout)
                exit_country = country or exit_country
                print(f"   {GOOD} {cfg.protocol:<6} تونل واقعی کار کرد — "
                      f"خروج: {country or '?'} ({ip or '?'})")
            finally:
                client.terminate()
                try:
                    client.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    client.kill()

        if failures:
            print(f"\n{BAD} {failures} کانفیگ از تونل رد نشد — یعنی اسکریپت/سرور مشکل دارد.")
            return 1

        print("\n[4/4] گیت محتوا (تیک‌تاک / اینستاگرام / بقیه) …")
        if exit_country == "IR":
            print(f"   {WARN} خروج این تست IP خودت است (ایران) — پس محتوای "
                  "تیک‌تاک/اینستاگرام از اینجا قابل سنجش نیست.")
            print("   برای تست محتوا: روی سرور واقعی یا کانفیگ آماده، "
                  "`python3 verify_mine.py` را اجرا کن.")
            print(f"\n{GOOD} مکانیک کامل سالم است: کلید، دست‌دادن REALITY، و رد شدن دیتا.")
            return 0

        socks = free_port()
        tmpdir = Path(tempfile.mkdtemp(prefix="selftest-gate-"))
        (tmpdir / "client.json").write_text(
            json.dumps(build_xray_config(cfgs[0], socks)))
        client = subprocess.Popen([xray, "run", "-c", str(tmpdir / "client.json")],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        bad_sites = 0
        try:
            if not wait_port(socks, 6):
                print(f"   {BAD} کلاینت برای گیت محتوا بالا نیامد")
                return 1
            for name, url, markers, min_bytes in SITES:
                rounds = (1, 2) if name in ("tiktok", "instagram") else (1,)
                for attempt in rounds:
                    info = _check_site(socks, name if attempt == 1 else f"{name}_2",
                                       url, markers, min_bytes, tmpdir, timeout=timeout)
                    ok = bool(info.get("ok"))
                    bad_sites += 0 if ok else 1
                    print(f"   {'✔' if ok else '✘'} {name}"
                          f"{'' if attempt == 1 else ' (بار دوم)'}  {info.get('bytes', 0)}B")
        finally:
            client.terminate()
            try:
                client.wait(timeout=3)
            except subprocess.TimeoutExpired:
                client.kill()

        if bad_sites:
            print(f"\n{BAD} {bad_sites} تست محتوا رد شد.")
            return 1
        print(f"\n{GOOD} همه‌چیز پاس شد: تونل + محتوای واقعی ۶ سایت (تیک‌تاک/اینستا دو بار).")
        return 0
    finally:
        server.terminate()
        try:
            server.wait(timeout=3)
        except subprocess.TimeoutExpired:
            server.kill()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", default="www.bing.com",
                    help="سایتی که REALITY جلوی آن پنهان می‌شود")
    ap.add_argument("--timeout", type=int, default=10)
    ap.add_argument("--keep", action="store_true", help="فایل‌های تست را پاک نکن")
    args = ap.parse_args()

    xray = ensure_xray()
    workdir = Path(tempfile.mkdtemp(prefix="selftest-personal-"))
    try:
        conf, sub = build_server(xray, workdir, args.dest)
        print(f"\n   ساب ساخته‌شده:\n{chr(10).join('   ' + l for l in sub.read_text().strip().splitlines())}")
        rc = run_checks(xray, conf, sub, args.timeout)
        if args.keep:
            print(f"\nفایل‌های تست: {workdir}")
        return rc
    finally:
        if not args.keep:
            shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
