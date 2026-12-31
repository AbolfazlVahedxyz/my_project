#!/usr/bin/env python3
"""آیا پروفایل failover واقعاً «قطع نمی‌شود»؟ این اسکریپت جواب می‌دهد.

پروفایل را با sing-box بالا می‌آورد و یک سری درخواست پشت سر هم (پیش‌فرض: ۳۰
درخواست، هر ۳ ثانیه) از داخلش می‌فرستد؛ هر درخواست واقعاً محتوای
`generate_204` را می‌خواهد. در پایان می‌گوید چند درصد موفق بود، بلندترین رشتهٔ
قطعی چقدر بود و خروج چند بار عوض شد (یعنی failover کار کرد).

    python3 resilience_check.py --bin /path/to/sing-box \\
        --config resilient_singbox.json --requests 30
"""
from __future__ import annotations

import argparse
import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROBE = "https://www.gstatic.com/generate_204"
EXIT_INFO = "https://api.country.is"
# چرخهٔ تست: هر سومین درخواست، محتوای واقعی تیک‌تاک/اینستاگرام
CONTENT = [("tiktok", "https://www.tiktok.com/", 4000),
           ("instagram", "https://www.instagram.com/", 4000)]


def _port_of(cfg_path: str) -> int:
    cfg = json.loads(Path(cfg_path).read_text())
    for inbound in cfg.get("inbounds", []):
        if inbound.get("listen_port"):
            return int(inbound["listen_port"])
    return 10808


def wait_port(port: int, timeout: float = 15.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.25)
    return False


def curl(port: int, url: str, timeout: int) -> tuple[str, str]:
    r = subprocess.run(
        ["curl", "-s", "--max-time", str(timeout), "-x", f"socks5h://127.0.0.1:{port}",
         "-w", "\n%{http_code}", url], capture_output=True, text=True)
    body = r.stdout.rsplit("\n", 1)[0] if "\n" in r.stdout else ""
    code = (r.stdout.rsplit("\n", 1)[-1] or "").strip()
    return code, body


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--requests", type=int, default=30)
    ap.add_argument("--interval", type=float, default=3.0)
    ap.add_argument("--timeout", type=int, default=8)
    args = ap.parse_args()

    port = _port_of(args.config)
    tmp = Path(tempfile.mkdtemp(prefix="resilience-"))
    log = open(tmp / "singbox.log", "wb")
    proc = subprocess.Popen([args.bin, "run", "-c", args.config],
                            stdout=log, stderr=log)
    try:
        if not wait_port(port, 20):
            print("sing-box بالا نیامد:")
            print("\n".join((tmp / "singbox.log").read_text(errors="ignore").splitlines()[-10:]))
            return 1
        print(f"sing-box روی 127.0.0.1:{port} بالا آمد؛ {args.requests} درخواست …\n")

        ok = fail = 0
        streak = longest = 0
        exits: list[str] = []
        timeline: list[str] = []
        content_hits = 0
        for i in range(1, args.requests + 1):
            label = ""
            if i % 3 == 0:
                name, url, min_bytes = CONTENT[(i // 3) % len(CONTENT)]
                code, body = curl(port, url, args.timeout)
                good = code in ("200", "204") and len(body) >= min_bytes
                label = f" {name}={len(body)}B"
                content_hits += 1 if good else 0
            else:
                code, _ = curl(port, PROBE, args.timeout)
                good = code in ("204", "200")
            if good:
                ok += 1
                streak = 0
            else:
                fail += 1
                streak += 1
                longest = max(longest, streak)
            # هر ۵ درخواست، خروج را چک کن تا معلوم شود پرش بین سرورها رخ داده
            exit_note = ""
            if i % 5 == 0:
                code2, body = curl(port, EXIT_INFO, args.timeout)
                if code2 in ("200", "204") and body.strip().startswith("{"):
                    try:
                        ip = json.loads(body).get("ip", "?")
                        if not exits or exits[-1] != ip:
                            exits.append(ip)
                        exit_note = f" exit={ip}"
                    except json.JSONDecodeError:
                        pass
            timeline.append(f"  [{i:02d}/{args.requests}] code={code or '-':<3}"
                            f"{' OK' if good else ' FAIL'}{label}{exit_note}")
            time.sleep(args.interval)

        print("\n".join(timeline))
        rate = 100.0 * ok / args.requests
        print(f"\nموفق: {ok}/{args.requests} ({rate:.0f}%) — ناموفق: {fail}"
              f" | بلندترین رشتهٔ قطعی: {longest} درخواست")
        print(f"محتوای تیک‌تاک/اینستاگرام: {content_hits} بار سالم دانلود شد")
        print(f"خروج‌های دیده‌شده ({len(exits)}): {', '.join(exits) or '—'}")
        if len(exits) > 1:
            print("→ failover واقعاً رخ داد: ترافیک بین سرورها جابه‌جا شد.")
        return 0 if rate >= 90 else 1
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        log.close()


if __name__ == "__main__":
    raise SystemExit(main())
