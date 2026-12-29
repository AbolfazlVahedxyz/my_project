#!/usr/bin/env python3
"""ایجنت «کانفیگ اختصاصی‌ساز» — ساخت و نگهبانی از لیست شخصی شما.

این ایجنت برای یک کاربر ساخته شده، نه برای همه:

  ۱) از منابعی جمع می‌کند که خودشان از داخل ایران تست می‌کنند
     (PenVPN، morpheusadam، Raydikal IRAN READY، CAA، Mahsa MTN/MCI، Abol-Ghasem)
  ۲) هر کانفیگ را با دو گیت سخت‌گیرانه رد یا قبول می‌کند:
     • گیت ایران — اتصال تازه از حداقل ۲ نود داخل ایران (تهران) با پینگ
     • گیت اینستاگرام ×۲ — تونل واقعی xray دو بار پشت سر هم اینستاگرام را
       با محتوای واقعی باز کند (یک بار شانسی قبول نیست)
  ۳) خروجی: ‎sub_personal.txt‎ با اسم ‎[IR 85ms IG✓✓]‎ تا پینگ ایران
     قبل از وصل شدن توی اپ معلوم باشد + گزارش کامل هر اجرا.

حالت‌های اجرا
------------
ساخت لیست از صفر (روی سرور/GitHub — گیت ایران از نودهای تهران):
    python3 personal_agent.py

تست قطعی روی خط خودتان داخل ایران (حقیقت نهایی همین است):
    python3 personal_agent.py --local
  در این حالت نود خارجی لازم نیست؛ خودِ تونل از اینترنت شما می‌گذرد و
  علاوه بر اینستاگرام ×۲، یوتیوب و تلگرام هم با محتوای واقعی + خروجی
  غیرایرانیِ معلوم چک می‌شوند. هر کانفیگی که رد شود یعنی روی خط شما
  اینستاگرام را باز نمی‌کند — تمام.

فقط بازبینی لیست فعلی (کانفیگ مرده همان لحظه حذف می‌شود):
    python3 personal_agent.py --check [--local]

نگهبان دائمی (هر ‎--interval‎ ثانیه بازبینی + اگر تعداد زنده‌ها کم شد،
از منابع تازه پر می‌کند):
    python3 personal_agent.py --loop --local --interval 900

سرویس روی شبکه شما (گوشی از همان وای‌فای لینک تازه می‌گیرد، بدون GitHub):
    python3 personal_agent.py --serve --port 8765            # فقط سرویس
    python3 personal_agent.py --loop --local --serve         # نگهبان + سرویس

خروجی‌ها: ‎sub_personal.txt‎ ، ‎out/personal_agent_report.md‎ ،
‎out/personal_agent_state.json‎ (تاریخچه اجراها)
"""
from __future__ import annotations

import argparse
import html
import json
import os
import socket
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.chdir(Path(__file__).resolve().parent)

from check_sites import _interleave_by_source, test_config_instagram, test_config_strict
from collector import collect
from iran_check import IranChecker
from parser import parse_share_link
from refresh_personal import SOURCE_LISTS, labelled_link
from sources import SOURCES
from tester import download_xray, find_xray

ROOT = Path(__file__).resolve().parent
PERSONAL_PATH = ROOT / "sub_personal.txt"
OUT_DIR = ROOT / "out"
REPORT_PATH = OUT_DIR / "personal_agent_report.md"
STATE_PATH = OUT_DIR / "personal_agent_state.json"


def log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ---------------------------------------------------------------------- #
# candidates
# ---------------------------------------------------------------------- #
def _usable(cfg) -> bool:
    if cfg.protocol == "ss" and (not cfg.method or cfg.method == "none"
                                 or cfg.method.startswith("mlkem")):
        return False
    return (cfg.network or "tcp").lower() not in ("xhttp",)


def load_current() -> list:
    cfgs, seen = [], set()
    for path in SOURCE_LISTS:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            cfg = parse_share_link(line, source="personal")
            if cfg is None or cfg.key in seen:
                continue
            seen.add(cfg.key)
            cfgs.append(cfg)
    return cfgs


def collect_candidates(cap: int) -> list:
    iran_sources = [s for s in SOURCES if s.iran_verified]
    log(f"جمع‌آوری از {len(iran_sources)} منبع تست‌شده از داخل ایران ...")
    configs, _stats = collect(iran_sources, cache_dir=Path("cache"),
                              logger=lambda m: log(m))
    usable = [c for c in configs if _usable(c)]
    picked = _interleave_by_source(usable, cap)
    log(f"{len(configs)} کانفیگ جمع شد، {len(picked)} تا برای تست انتخاب شد")
    return picked


# ---------------------------------------------------------------------- #
# gates
# ---------------------------------------------------------------------- #
def iran_gate(cfgs: list, min_nodes: int, rejects: dict):
    checker = IranChecker(logger=lambda m: log(m),
                          cache_path=ROOT / "cache" / "iran_reach.json",
                          cache_ttl=600, chunk_size=50)
    targets = list({(c.address, int(c.port)) for c in cfgs})
    info_all = checker.check_many(targets)
    pool = []
    for cfg in cfgs:
        info = info_all.get(f"{cfg.address}:{cfg.port}", {})
        if info.get("reachable") and int(info.get("ok") or 0) >= min_nodes:
            pool.append(cfg)
        elif info.get("checked"):
            rejects["iran:unreachable"] = rejects.get("iran:unreachable", 0) + 1
        else:
            rejects["iran:unknown"] = rejects.get("iran:unknown", 0) + 1
    log(f"گیت ایران: {len(pool)}/{len(cfgs)} سرور از حداقل {min_nodes} نود "
          f"داخل ایران قابل دسترسی‌اند")
    return pool, info_all


def tunnel_gate(bin_path: str, cfgs: list, local: bool, workers: int,
                timeout: int, rejects: dict, verbose_dead: bool):
    alive = []

    def work(cfg):
        try:
            if local:
                return test_config_strict(bin_path, cfg, timeout=timeout,
                                          confirmations=2)
            return test_config_instagram(bin_path, cfg, timeout=timeout,
                                         confirmations=2)
        except Exception:
            return None, "exception"

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(work, c): c for c in cfgs}
        for fut in as_completed(futs):
            cfg = futs[fut]
            res, reason = fut.result()
            if res is None:
                rejects[reason or "unknown"] = rejects.get(reason or "unknown", 0) + 1
                if verbose_dead:
                    log(f"  ✗ {cfg.protocol} {cfg.address}:{cfg.port} — {reason}")
                continue
            alive.append(res)
            ig = (res.get("sites") or {}).get("instagram") or {}
            log(f"  ✓✓ {res['protocol']} {res['address']}:{res['port']} "
                f"خروجی={res['exit_country']} تونل={res['ping_ms']}ms "
                f"اینستاگرام={ig.get('ms')}ms")
    return alive


def evaluate(cfgs: list, *, local: bool, bin_path: str, workers: int,
             timeout: int, min_nodes: int, verbose_dead: bool):
    """Run both gates; return (winners_sorted, rejects, iran_ok_count)."""
    rejects: dict[str, int] = {}
    iran_info: dict = {}
    iran_ok = len(cfgs)
    pool = cfgs
    if not local:
        pool, iran_info = iran_gate(cfgs, min_nodes, rejects)
        iran_ok = len(pool)
    if not pool:
        return [], rejects, 0
    alive = tunnel_gate(bin_path, pool, local, workers, timeout,
                        rejects, verbose_dead)
    # Quality ceilings: a config that technically answers but needs
    # >0.8s just to reach the server from Iran, or >2s through the
    # tunnel, is a "dead ping" from the phone's point of view.
    max_ir_rtt = int(os.environ.get("MAX_IR_RTT_MS", "800"))
    max_tunnel = int(os.environ.get("MAX_TUNNEL_PING_MS", "2000"))
    for w in alive:
        info = iran_info.get(f"{w['address']}:{w['port']}", {})
        w["iran_rtt_ms"] = info.get("rtt_ms")
        w["iran_ok"] = int(info.get("ok") or 0)
        w["score"] = ((w["iran_rtt_ms"] if w["iran_rtt_ms"] is not None
                       else w["ping_ms"]) + 0.25 * w["ping_ms"])
    if not local:
        before = len(alive)
        alive = [w for w in alive
                 if w.get("iran_rtt_ms") is None
                 or w["iran_rtt_ms"] <= max_ir_rtt]
        if len(alive) < before:
            log(f"سقف پینگ ایران ({max_ir_rtt}ms): {before-len(alive)} کانفیگ کنار گذاشته شد")
            rejects["iran:too_slow"] = rejects.get("iran:too_slow", 0) + (before - len(alive))
    before = len(alive)
    alive = [w for w in alive if w["ping_ms"] <= max_tunnel]
    if len(alive) < before:
        log(f"سقف پینگ تونل ({max_tunnel}ms): {before-len(alive)} کانفیگ کنار گذاشته شد")
        rejects["tunnel:too_slow"] = rejects.get("tunnel:too_slow", 0) + (before - len(alive))
    alive.sort(key=lambda r: r["score"])
    # One entry per server (address:port): the same Cloudflare IP often
    # appears twice with different credentials — the phone only needs
    # the best-scoring one.
    uniq, seen_srv = [], set()
    for w in alive:
        srv = (w["address"], w["port"])
        if srv in seen_srv:
            rejects["duplicate:server"] = rejects.get("duplicate:server", 0) + 1
            continue
        seen_srv.add(srv)
        uniq.append(w)
    return uniq, rejects, iran_ok


# ---------------------------------------------------------------------- #
# publish
# ---------------------------------------------------------------------- #
def publish(winners: list, *, local: bool, rejects: dict, checked: int,
            iran_ok: int, min_nodes: int, want: int) -> int:
    winners = winners[:want]
    if winners:
        links = []
        for w in winners:
            cfg = parse_share_link(w["link"], source="personal")
            if cfg is None:
                continue
            rtt = w["ping_ms"] if local else w.get("iran_rtt_ms")
            links.append(labelled_link(cfg, rtt, ig_marks="✓✓",
                                       tag="LOCAL" if local else "IR"))
        tmp = PERSONAL_PATH.with_suffix(".txt.tmp")
        tmp.write_text("\n".join(links) + "\n", encoding="utf-8")
        tmp.replace(PERSONAL_PATH)
    else:
        log("هیچ کانفیگی هر دو گیت را پاس نکرد — فایل قبلی دست‌نخورده ماند")

    payload = {
        "checked_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "mode_local": local, "checked": checked, "iran_ok_count": iran_ok,
        "min_iran_nodes": 0 if local else min_nodes,
        "count": len(winners), "rejects": rejects, "winners": winners,
    }
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "personal_agent_state.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# گزارش ایجنت کانفیگ اختصاصی", "",
        f"* زمان: {payload['checked_at']}",
        f"* حالت: {'لوکال (روی خط شما داخل ایران)' if local else 'ریموت (گیت ایران از نودهای تهران)'}",
        f"* بررسی‌شده: {checked} | رسیده به ایران: {iran_ok} | منتشرشده: {len(winners)}",
        f"* ردشده‌ها: {rejects}", "",
        "| # | پروتکل | سرور | خروجی | پینگ ایران | پینگ تونل | اینستاگرام |",
        "|---|---------|-------|--------|-------------|------------|------------|",
    ]
    for i, w in enumerate(winners, 1):
        ig = (w.get("sites") or {}).get("instagram") or {}
        lines.append(
            f"| {i} | {w['protocol']} | {w['address']}:{w['port']} | "
            f"{w.get('exit_country')} | {w.get('iran_rtt_ms')}ms | "
            f"{w['ping_ms']}ms | {ig.get('ms')}ms ✓✓ |")
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    append_state(payload)
    log(f"تمام شد: {len(winners)} کانفیگ اختصاصی در sub_personal.txt "
        f"(گزارش: {REPORT_PATH})")
    return len(winners)


def append_state(payload: dict) -> None:
    try:
        history = json.loads(STATE_PATH.read_text(encoding="utf-8")) \
            if STATE_PATH.exists() else []
        if not isinstance(history, list):
            history = []
    except (OSError, ValueError):
        history = []
    history.append({k: payload[k] for k in
                    ("checked_at", "mode_local", "checked", "iran_ok_count",
                     "count", "rejects")})
    STATE_PATH.write_text(json.dumps(history[-100:], ensure_ascii=False,
                                     indent=2), encoding="utf-8")


# ---------------------------------------------------------------------- #
# runs
# ---------------------------------------------------------------------- #
def run_build(args, bin_path: str) -> int:
    cfgs = collect_candidates(args.collect_max)
    # Merge with the current personal list: configs that already proved
    # themselves get re-tested through the same gates and compete on
    # score, instead of being thrown away by a fresh collection.
    current = load_current()
    seen_keys = {c.key for c in cfgs}
    extra = [c for c in current if c.key not in seen_keys]
    if extra:
        log(f"ادغام {len(extra)} کانفیگ لیست فعلی با کاندیدهای تازه")
        cfgs = cfgs + extra
    winners, rejects, iran_ok = evaluate(
        cfgs, local=args.local, bin_path=bin_path, workers=args.workers,
        timeout=args.timeout, min_nodes=args.min_iran_nodes,
        verbose_dead=False)
    return publish(winners, local=args.local, rejects=rejects,
                   checked=len(cfgs), iran_ok=iran_ok,
                   min_nodes=args.min_iran_nodes, want=args.want)


def run_check(args, bin_path: str) -> int:
    cfgs = load_current()
    if not cfgs:
        log("لیست فعلی خالی است — اول بدون --check بسازید")
        return 0
    log(f"بازبینی {len(cfgs)} کانفیگ فعلی لیست شما ...")
    winners, rejects, iran_ok = evaluate(
        cfgs, local=args.local, bin_path=bin_path, workers=args.workers,
        timeout=args.timeout, min_nodes=args.min_iran_nodes,
        verbose_dead=True)
    return publish(winners, local=args.local, rejects=rejects,
                   checked=len(cfgs), iran_ok=iran_ok,
                   min_nodes=args.min_iran_nodes, want=args.want)


def run_loop(args, bin_path: str) -> None:
    log(f"نگهبان شروع شد — هر {args.interval} ثانیه بازبینی؛ "
        f"حداقل زنده نگه‌داشته‌شده: {args.min_alive}")
    while True:
        try:
            n = run_check(args, bin_path)
            if n < args.min_alive:
                log(f"زنده‌ها {n} تا شده (کمتر از {args.min_alive}) — "
                    f"پر کردن از منابع تازه ...")
                run_build(args, bin_path)
        except KeyboardInterrupt:
            log("خداحافظ 👋")
            return
        except Exception as exc:  # keep the guardian alive on any failure
            log(f"خطا در این دور: {exc}")
        log(f"دور بعد تا {args.interval} ثانیه دیگر ... (Ctrl+C برای توقف)")
        try:
            time.sleep(args.interval)
        except KeyboardInterrupt:
            log("خداحافظ 👋")
            return


# ---------------------------------------------------------------------- #
# LAN server for the phone
# ---------------------------------------------------------------------- #
def _lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return "127.0.0.1"


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):  # quiet
            pass

        def _send(self, code, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):  # noqa: N802 (http.server API)
            path = urlparse(self.path).path
            if path in ("/sub.txt", "/sub_personal.txt"):
                if PERSONAL_PATH.exists() and PERSONAL_PATH.read_text(
                        encoding="utf-8").strip():
                    self._send(200, PERSONAL_PATH.read_bytes(),
                               "text/plain; charset=utf-8")
                else:
                    self._send(404, "هنوز لیستی ساخته نشده\n".encode("utf-8"),
                               "text/plain; charset=utf-8")
                return
            if path == "/health.json":
                links = []
                if PERSONAL_PATH.exists():
                    links = [ln for ln in PERSONAL_PATH.read_text(
                        encoding="utf-8").splitlines() if ln.strip()]
                self._send(200, json.dumps(
                    {"ok": True, "count": len(links),
                     "sub_url": f"http://{self.headers.get('Host', '')}/sub.txt"},
                    ensure_ascii=False).encode("utf-8"),
                    "application/json; charset=utf-8")
                return
            if path == "/":
                host = self.headers.get("Host", f"{_lan_ip()}:8765")
                sub_url = html.escape(f"http://{host}/sub.txt")
                count = 0
                if PERSONAL_PATH.exists():
                    count = len([ln for ln in PERSONAL_PATH.read_text(
                        encoding="utf-8").splitlines() if ln.strip()])
                page = f"""<!doctype html><html lang="fa" dir="rtl"><head>
<meta charset="utf-8"><title>کانفیگ اختصاصی من</title>
<style>body{{font-family:sans-serif;background:#0f1115;color:#eee;text-align:center;padding:24px}}
code{{background:#1c2027;padding:10px 14px;border-radius:8px;direction:ltr;display:inline-block;word-break:break-all}}
button{{padding:10px 18px;border:0;border-radius:8px;font-size:16px;cursor:pointer}}</style></head>
<body><h2>🤖 کانفیگ اختصاصی من</h2>
<p>{count} کانفیگِ تازه‌تست‌شده (ایران + اینستاگرام)</p>
<p><code id="u">{sub_url}</code></p>
<button onclick="navigator.clipboard.writeText(document.getElementById('u').textContent)">کپی لینک</button>
<p>این لینک را در اپ (v2rayNG / Hiddify / NekoBox) به‌عنوان Subscription اضافه کنید.</p>
</body></html>"""
                self._send(200, page.encode("utf-8"),
                           "text/html; charset=utf-8")
                return
            self._send(404, b"not found\n", "text/plain")

    return Handler


def serve_forever(port: int) -> None:
    server = ThreadingHTTPServer(("0.0.0.0", port), make_handler())
    ip = _lan_ip()
    log(f"سرویس روی شبکه شما: http://{ip}:{port}/sub.txt")
    log("این لینک را روی گوشی (همان وای‌فای) در اپ اضافه کنید. Ctrl+C برای توقف.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log("سرویس متوقف شد")
        server.shutdown()


def serve_in_thread(port: int) -> None:
    server = ThreadingHTTPServer(("0.0.0.0", port), make_handler())
    log(f"سرویس روی شبکه شما: http://{_lan_ip()}:{port}/sub.txt")
    threading.Thread(target=server.serve_forever, daemon=True).start()


# ---------------------------------------------------------------------- #
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="ایجنت کانفیگ اختصاصی‌ساز — لیست شخصی تست‌شده از ایران")
    ap.add_argument("--local", action="store_true",
                    help="روی خط خودتان داخل ایران اجرا می‌شود (تست قطعی)")
    ap.add_argument("--check", action="store_true",
                    help="فقط لیست فعلی را بازبینی کن (مرده‌ها حذف می‌شوند)")
    ap.add_argument("--loop", action="store_true",
                    help="نگهبان دائمی: بازبینی دوره‌ای + پر کردن از منابع")
    ap.add_argument("--interval", type=int, default=900,
                    help="فاصله دورهای نگهبان (ثانیه، پیش‌فرض ۹۰۰)")
    ap.add_argument("--serve", action="store_true",
                    help="لیست را روی شبکه شما با HTTP سرو کن (برای گوشی)")
    ap.add_argument("--port", type=int, default=8765, help="پورت سرویس")
    ap.add_argument("--want", type=int, default=20, help="تعداد نهایی لیست")
    ap.add_argument("--collect-max", type=int, default=250,
                    help="حداکثر کاندید از منابع در حالت ساخت")
    ap.add_argument("--min-alive", type=int, default=5,
                    help="در حالت نگهبان، زیر این تعداد دوباره از منابع پر کن")
    ap.add_argument("--min-iran-nodes", type=int, default=2)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=12)
    args = ap.parse_args(argv)
    if os.environ.get("SKIP_IRAN_CHECK"):
        args.local = True

    need_xray = args.loop or args.check or not args.serve
    bin_path = ""
    if need_xray:
        bin_path = find_xray() or download_xray(logger=log)
        if not bin_path:
            log("⛔ xray-core پیدا/دانلود نشد — اینترنت را چک کنید")
            return 1

    if args.serve and args.loop:
        serve_in_thread(args.port)
        run_loop(args, bin_path)
        return 0
    if args.loop:
        run_loop(args, bin_path)
        return 0
    if args.check:
        run_check(args, bin_path)
        if args.serve:
            serve_forever(args.port)
        return 0
    if args.serve and PERSONAL_PATH.exists() and \
            PERSONAL_PATH.read_text(encoding="utf-8").strip():
        serve_forever(args.port)
        return 0
    run_build(args, bin_path)
    if args.serve:
        serve_forever(args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
