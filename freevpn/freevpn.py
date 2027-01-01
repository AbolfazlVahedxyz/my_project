#!/usr/bin/env python3
"""FreeVPN — فیلترشکن رایگان برای کاربران داخل ایران.

One command, no account, no server, no pip install: it collects public Xray
configs, verifies them with the official xray-core engine from *your* network,
then gives you a local SOCKS/HTTP proxy that keeps itself alive by switching
to the next working config when one dies.

    python3 freevpn.py doctor      # check what this machine can reach
    python3 freevpn.py refresh     # collect + live test + build subscription
    python3 freevpn.py up          # run the local proxy (auto failover)
    python3 freevpn.py sub         # share the subscription with your phone
    python3 freevpn.py selftest    # prove the engine works (offline friendly)

Everything lives in ``~/.freevpn`` (override with ``FREEVPN_HOME``).
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fvcore import __version__, export, net, paths, service, store, xraycore  # noqa: E402
from fvcore import selftest as selftest_mod  # noqa: E402
from fvcore.collect import Collection, collect, pick_candidates  # noqa: E402
from fvcore.health import probe_many, probe_proxy  # noqa: E402
from fvcore.runner import Runner, read_state  # noqa: E402
from fvcore.sources import SOURCES, by_id, config_sources  # noqa: E402
from fvcore.ui import banner, err, info, ok, progress, rule, say, step, warn  # noqa: E402


# ---------------------------------------------------------------------- #
# helpers
# ---------------------------------------------------------------------- #
def lan_addresses() -> list:
    found = []
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            found.append(sock.getsockname()[0])
    except OSError:
        pass
    try:
        hostname = socket.gethostname()
        for item in socket.getaddrinfo(hostname, None, socket.AF_INET):
            addr = item[4][0]
            if addr not in found and not addr.startswith("127."):
                found.append(addr)
    except OSError:
        pass
    usable = [a for a in found if not a.startswith(("169.254.", "127."))]
    return usable or found or ["127.0.0.1"]


def ensure_xray(args, logger=say) -> str:
    binary = xraycore.binary_path()
    if binary:
        return binary
    logger("xray-core پیدا نشد — دانلود از آینه‌ها ...")
    binary = xraycore.download(logger=lambda m: info(m.lstrip()))
    if not binary:
        err("دانلود xray-core ممکن نشد.")
        err("راه‌حل: فایل xray را دستی در ~/.freevpn/bin/ بگذارید یا "
            "FREEVPN_XRAY=/path/to/xray را ست کنید.")
        raise SystemExit(3)
    return binary


def pretty_proxy_line(entry) -> str:
    cfg = entry.config
    ping = f"{entry.latency_ms:.0f}ms" if entry.latency_ms else "—"
    flag = "🇮🇷" if entry.iran else "  "
    server = f"{cfg.address}:{cfg.port}"
    return (f"{flag} {cfg.protocol:9s} {server:<32s} {ping:>7s} "
            f"{entry.exit_country or '??'} "
            f"{export.clean_name(entry.name)[:30]}")


# ---------------------------------------------------------------------- #
# doctor
# ---------------------------------------------------------------------- #
def cmd_doctor(args) -> int:
    banner(__version__)
    rule()
    say(f"سیستم: {sys.platform} · پایتون {sys.version.split()[0]}")
    say(f"پوشهٔ داده: {paths.home()}")

    problems = 0
    try:
        paths.ensure(paths.home())
        probe_file = paths.home() / ".write-test"
        probe_file.write_text("ok", encoding="utf-8")
        probe_file.unlink()
        ok("دسترسی نوشتن به پوشهٔ داده")
    except OSError as exc:
        err(f"پوشهٔ داده قابل نوشتن نیست: {exc}")
        problems += 1

    binary = xraycore.binary_path()
    if binary:
        ok(f"xray-core: {xraycore.version(binary)}")
    else:
        warn("xray-core نصب نیست (با `freevpn.py up` خودکار دانلود می‌شود)")

    rule()
    say("دسترسی به اینترنت و آینه‌ها:")
    targets = [
        ("cloudflare 204", "http://cp.cloudflare.com/generate_204"),
        ("google 204", "http://connectivitycheck.gstatic.com/generate_204"),
        ("github api", "https://api.github.com/zen"),
        ("raw.githubusercontent", "https://raw.githubusercontent.com/XTLS/Xray-core/main/README.md"),
        ("jsDelivr CDN", "https://cdn.jsdelivr.net/gh/XTLS/Xray-core@main/README.md"),
        ("ghproxy.net", "https://ghproxy.net/https://raw.githubusercontent.com/XTLS/Xray-core/main/README.md"),
        ("ghfast.top", "https://ghfast.top/https://raw.githubusercontent.com/XTLS/Xray-core/main/README.md"),
    ]
    results = net.probe_hosts(targets, timeout=7.0)
    for label, good, detail in results:
        (ok if good else err)(f"{label:24s} {detail}")

    if not any(good for label, good, _ in results[:2]):
        warn("اینترنت مستقیم جواب نمی‌دهد؛ FreeVPN برای تست کانفیگ‌ها به اینترنت "
             "نیاز دارد (اگر پشت پروکسی دیگری هستید، HTTP_PROXY را ست کنید).")
        problems += 1
    if not any(good for label, good, _ in results[2:]):
        err("هیچ‌کدام از آینه‌ها جواب ندادند — جمع‌آوری کانفیگ ممکن نیست.")
        problems += 1

    age = store.out_age_seconds()
    if age is None:
        info("هنوز اشتراکی ساخته نشده — بعدی: python3 freevpn.py refresh")
    else:
        hours = age / 3600
        info(f"آخرین ساخت اشتراک: {hours:.1f} ساعت پیش")

    state = read_state()
    if state.get("healthy"):
        ok(f"پروکسی در حال اجراست: {state.get('profile')} "
           f"(HTTP {state.get('http')})")

    rule()
    if problems == 0:
        ok("همه‌چیز آماده است. دستور بعدی: python3 freevpn.py up")
    else:
        warn("موارد بالا را ببینید؛ در بیشتر شبکه‌های ایران این هشدارها طبیعی است "
             "و FreeVPN با آینه‌ها دور می‌زند.")
    return 0


# ---------------------------------------------------------------------- #
# refresh
# ---------------------------------------------------------------------- #
def cmd_refresh(args) -> int:
    started = time.time()
    chosen = list(SOURCES)
    mt_only = False
    if args.sources:
        wanted = {s.strip() for s in args.sources.split(",") if s.strip()}
        chosen = [s for s in SOURCES if s.id in wanted]
        mt_only = all(s.kind == "mtproto" for s in chosen)
        unknown = wanted - set(by_id())
        if unknown:
            warn(f"منبع ناشناس: {', '.join(sorted(unknown))}")

    out_dir = Path(args.out).expanduser() if args.out else paths.out_dir()
    say(f"→ جمع‌آوری از {len(chosen)} منبع (TTL کش {args.ttl}s) ...")
    collection = collect(chosen, ttl=args.ttl, use_cache=not args.no_cache,
                         max_bytes_override=0 if not args.full else 8_000_000,
                         logger=info)
    ok(f"{len(collection.entries)} کانفیگ یکتا · "
       f"{len(collection.mtproxies)} پروکسی تلگرام · "
       f"{collection.ok_sources}/{len(collection.stats)} منبع موفق")

    entries = collection.top(0)
    engine = "none"
    if entries and not args.no_test and not mt_only:
        binary = xraycore.binary_path()
        if not binary and not args.download_xray:
            warn("xray-core نیست؛ تست زنده انجام نشد (با --download-xray خودکار "
                 "نصب می‌شود). رتبه‌بندی بر اساس اعتبار منابع است.")
        else:
            binary = binary or ensure_xray(args)
            candidates = pick_candidates(collection, args.max_test)
            engine = f"xray-core {xraycore.version(binary)}"
            say(f"→ تست زندهٔ {len(candidates)} کانفیگ از همین شبکه ...")
            probes = probe_many(
                binary,
                [entry.config for entry in candidates],
                timeout=args.timeout,
                attempts=args.attempts,
                logger=info,
                progress=lambda i, total: progress(i, total, "تست"),
            )
            for entry, probe in zip(candidates, probes):
                entry.healthy = probe.ok
                entry.latency_ms = probe.latency_ms
                entry.exit_ip = probe.exit_ip
                entry.exit_country = probe.exit_country
                entry.error = probe.error
            entries = collection.top(0)
            healthy = [e for e in entries if e.healthy]
            if healthy:
                ok(f"{len(healthy)} کانفیگ سالم")
                entries = healthy
            else:
                warn("هیچ کانفیگی از این شبکه جواب نداد (اینترنت مستقیم/تست‌ها "
                     "بسته است؟). لیست بدون تست نوشته می‌شود تا بتوانید روی "
                     "گوشی امتحان کنید.")
                entries = collection.top(0)

    meta = {
        "generated_at": export.now_iso(),
        "engine": engine,
        "tested_from": args.tested_from or socket.gethostname(),
        "sources_ok": collection.ok_sources,
        "sources_total": len(collection.stats),
        "unique": len(collection.entries),
        "healthy": sum(1 for e in entries if e.healthy),
        "mtproxies": len(collection.mtproxies),
        "freevpn_version": __version__,
    }

    if not entries and not collection.mtproxies:
        err("هیچ چیزی جمع نشد. اتصال اینترنت/آینه‌ها را با `freevpn.py doctor` چک کنید.")
        return 2

    export.write_all(collection, entries, out_dir, meta,
                     tg_limit=args.tg_limit,
                     write_configs=bool(entries))
    ok(f"فایل‌ها در {out_dir}")
    info(f"sub.txt · clash.yaml · singbox.json · telegram_proxies.txt · report.md")

    if entries:
        rule()
        say("۵ کانفیگ برتر:")
        for entry in entries[:5]:
            say("  " + pretty_proxy_line(entry))

    if collection.mtproxies:
        rule()
        say(f"پروکسی تلگرام: {len(collection.mtproxies)} عدد — در فایل "
            f"telegram_proxies.txt و صفحهٔ محلی قابل کلیک است.")

    rule()
    say(f"✓ آماده در {time.time() - started:.0f} ثانیه")
    say("  اجرای پروکسی:  python3 freevpn.py up")
    say("  اشتراک برای گوشی:  python3 freevpn.py sub")
    print(json.dumps({"out": str(out_dir), **{k: meta[k] for k in
                                              ("unique", "healthy", "mtproxies")}},
                     ensure_ascii=False))
    return 0


# ---------------------------------------------------------------------- #
# up
# ---------------------------------------------------------------------- #
def cmd_up(args) -> int:
    out_dir = Path(args.out).expanduser() if args.out else paths.out_dir()
    entries = store.load_entries(out_dir)
    age = store.out_age_seconds(out_dir)
    stale = age is None or age > args.max_age
    if not entries or stale:
        say("→ لیست کانفیگ قدیمی/خالی است؛ یک بار refresh ...")
        refresh_args = argparse.Namespace(
            sources="", out=str(out_dir), ttl=net.DEFAULT_TTL, no_cache=False,
            full=False, no_test=False, download_xray=True, max_test=args.max_test,
            timeout=args.timeout, attempts=2, tested_from="", tg_limit=80)
        code = cmd_refresh(refresh_args)
        if code not in (0,):
            return code
        entries = store.load_entries(out_dir)

    entries = [e for e in entries if e.healthy is not False] or entries
    if not entries:
        err("کانفیگ سالمی نداشتیم. `freevpn.py refresh` را دوباره اجرا کنید.")
        return 2

    binary = xraycore.binary_path() or ensure_xray(args)

    if args.check_ports:
        for port, label in ((args.socks_port, "SOCKS"), (args.http_port, "HTTP")):
            with socket.socket() as sock:
                sock.settimeout(0.4)
                if sock.connect_ex(("127.0.0.1", port)) == 0:
                    err(f"پورت {port} ({label}) اشغال است — با --socks-port/"
                        f"--http-port عوضش کنید")
                    return 4

    runner = Runner(binary, entries, socks_port=args.socks_port,
                    http_port=args.http_port, interval=args.interval,
                    probe_timeout=args.timeout)
    if args.once:
        if not runner.activate_next():
            err("هیچ کانفیگی جواب نداد.")
            runner.stop()
            return 2
        entry = runner.current
        probe = runner.check(fast=False)
        rule()
        ok(f"کانفیگ فعال: {entry.name}")
        ping = f"{probe.latency_ms:.0f}ms" if probe.latency_ms else "?"
        info(f"{entry.config.protocol} {entry.config.address}:{entry.config.port}"
             f" · پینگ {ping} · خروج {probe.exit_country or '?'}")
        info(f"SOCKS5 127.0.0.1:{args.socks_port} · HTTP 127.0.0.1:{args.http_port}")
        runner.stop()
        return 0 if probe.ok else 2

    rule()
    say(f"SOCKS5 → 127.0.0.1:{args.socks_port}")
    say(f"HTTP   → 127.0.0.1:{args.http_port}   (برای مرورگر از این یکی استفاده کنید)")
    info("در ویندوز: Settings → Network → Proxy → Manual → "
         f"127.0.0.1:{args.http_port}")
    info("در مک: System Settings → Network → Proxies → Web/Secure Proxy")
    info(f"در ترمینال: export https_proxy=http://127.0.0.1:{args.http_port} "
         f"http_proxy=http://127.0.0.1:{args.http_port}")
    info("برای گوشی روی همان وای‌فای: python3 freevpn.py sub")
    rule()
    return runner.run()


# ---------------------------------------------------------------------- #
# sub (LAN server)
# ---------------------------------------------------------------------- #
def cmd_sub(args) -> int:
    import http.server
    import threading

    out_dir = Path(args.out).expanduser() if args.out else paths.out_dir()
    if store.out_age_seconds(out_dir) is None:
        err("اول `freevpn.py refresh` را اجرا کنید.")
        return 2

    files = {
        "/": ("index.html", "text/html; charset=utf-8"),
        "/index.html": ("index.html", "text/html; charset=utf-8"),
        "/sub": ("sub.txt", "text/plain; charset=utf-8"),
        "/sub.txt": ("sub.txt", "text/plain; charset=utf-8"),
        "/clash.yaml": ("clash.yaml", "text/yaml; charset=utf-8"),
        "/clash": ("clash.yaml", "text/yaml; charset=utf-8"),
        "/singbox.json": ("singbox.json", "application/json; charset=utf-8"),
        "/telegram_proxies.txt": ("telegram_proxies.txt", "text/plain; charset=utf-8"),
        "/report.md": ("report.md", "text/markdown; charset=utf-8"),
    }

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            path = self.path.split("?")[0].rstrip("/") or "/"
            if path == "/status":
                payload = json.dumps(read_state(), ensure_ascii=False).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            entry = files.get(path)
            if not entry:
                self.send_error(404)
                return
            name, mime = entry
            try:
                body = (out_dir / name).read_bytes()
            except OSError:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("profile-title", "FreeVPN")
            self.send_header("profile-update-interval", "1")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            return

    server = http.server.ThreadingHTTPServer(("0.0.0.0", args.port), Handler)
    rule()
    say(f"سرور اشتراک روی پورت {args.port} بالا آمد.")
    say("آدرس‌هایی که گوشی/تبلت باید باز کند:")
    for addr in lan_addresses():
        say(f"  http://{addr}:{args.port}/        ← صفحهٔ راهنما")
        say(f"  http://{addr}:{args.port}/sub     ← لینک اشتراک")
    info("در v2rayNG: + → Import config from URL → همان لینک /sub")
    info("کلیدهای Ctrl+C برای توقف")
    rule()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        say("\n→ توقف سرور")
        server.shutdown()
    return 0


# ---------------------------------------------------------------------- #
# list / status / check
# ---------------------------------------------------------------------- #
def cmd_list(args) -> int:
    entries = store.load_entries(Path(args.out).expanduser() if args.out else None)
    if not entries:
        err("لیست خالی است — `freevpn.py refresh`")
        return 2
    rule()
    for index, entry in enumerate(entries[:args.limit], 1):
        say(f"{index:3d}. {pretty_proxy_line(entry)}")
    rule()
    say(f"{len(entries)} کانفیگ · سالم: {sum(1 for e in entries if e.healthy)}")
    return 0


def cmd_status(args) -> int:
    state = read_state()
    if not state:
        info("پروکسی در حال اجرا نیست.")
        return 1
    healthy = state.get("healthy")
    (ok if healthy else err)(f"وضعیت: {'سالم' if healthy else 'قطع'}")
    for key in ("profile", "protocol", "server", "latency_ms", "exit_country",
                "socks", "http", "switches", "since", "updated_at"):
        if state.get(key) not in (None, ""):
            say(f"  {key:12s} {state[key]}")
    return 0


def cmd_check(args) -> int:
    state = read_state()
    port = args.http_port or state.get("http") or 10809
    probe = probe_proxy(("127.0.0.1", int(port)), timeout=args.timeout,
                        attempts=1, urls=(args.url,), trace=True)
    if probe.ok:
        ok(f"از طریق پروکسی جواب گرفت: {probe.latency_ms:.0f}ms · "
           f"خروج {probe.exit_ip} {probe.exit_country}")
        return 0
    err(f"پروکسی جواب نداد: {probe.error}")
    return 1


# ---------------------------------------------------------------------- #
# selftest / service / version
# ---------------------------------------------------------------------- #
def cmd_selftest(args) -> int:
    binary = xraycore.binary_path() or ensure_xray(args)
    say(f"selftest با {xraycore.version(binary)}")
    good = selftest_mod.run(binary, logger=lambda m: info(m.lstrip()))
    return 0 if good else 1


def cmd_service(args) -> int:
    if args.action == "install":
        return 0 if service.install(args.args or "") else 1
    if args.action == "uninstall":
        return 0 if service.uninstall() else 1
    say(service.status())
    return 0


def cmd_version(args) -> int:
    say(f"FreeVPN {__version__}")
    binary = xraycore.binary_path()
    say(f"xray-core: {xraycore.version(binary) if binary else 'not installed'}")
    say(f"home: {paths.home()}")
    return 0


REPO = "AbolfazlVahedxyz/my_project"


def _branch() -> str:
    if os.environ.get("FREEVPN_BRANCH"):
        return os.environ["FREEVPN_BRANCH"].strip()
    try:
        import subprocess
        root = Path(__file__).resolve().parents[1]
        out = subprocess.run(["git", "-C", str(root), "rev-parse",
                              "--abbrev-ref", "HEAD"],
                             capture_output=True, text=True, timeout=5)
        name = (out.stdout or "").strip()
        if name and name != "HEAD":
            return name
    except Exception:
        pass
    return "main"


def cmd_url(args) -> int:
    """Print ready-to-use subscription URLs (phone import)."""
    branch = args.branch or _branch()
    base = f"https://raw.githubusercontent.com/{REPO}/{branch}/freevpn/public"
    jsd = f"https://cdn.jsdelivr.net/gh/{REPO}@{branch}/freevpn/public"
    rule()
    say("لینک اشتراک (v2rayNG / Hiddify / NekoBox → Import from URL):")
    say(f"  {base}/sub.txt")
    say(f"  {jsd}/sub.txt        ← آینه (اگر اولی باز نشد)")
    rule()
    say("پروفایل Clash:")
    say(f"  {base}/clash.yaml")
    say("پروفایل sing-box:")
    say(f"  {base}/singbox.json")
    say("پروکسی تلگرام (لینک‌های tg://):")
    say(f"  {base}/telegram_proxies.txt")
    rule()
    info("اگر 404 داد یعنی هنوز CI این شاخه را نساخته؛ یک بار "
         "`freevpn.py refresh` و push کنید یا از صفحهٔ فایل در گیت‌هاب Raw بگیرید.")
    return 0


def cmd_sources(args) -> int:
    rule()
    for src in SOURCES:
        flag = "IR" if src.iran else "  "
        say(f"{flag} {src.id:22s} {src.repo}/{src.path}")
        if args.verbose:
            info(f"     {src.label}")
    rule()
    say(f"{len(SOURCES)} منبع ({len(config_sources())} کانفیگ + "
        f"{len(SOURCES) - len(config_sources())} تلگرام)")
    return 0


# ---------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="freevpn",
        description="فیلترشکن رایگان با کانفیگ‌های عمومی + تست زنده + سوییچ خودکار",
    )
    parser.add_argument("--version", action="store_true", help="نسخه")
    sub = parser.add_subparsers(dest="command")

    p_doctor = sub.add_parser("doctor", help="عیب‌یابی شبکه و پیش‌نیازها")
    p_doctor.set_defaults(func=cmd_doctor)

    p_refresh = sub.add_parser("refresh", help="جمع‌آوری + تست + ساخت اشتراک")
    p_refresh.add_argument("--sources", default="", help="لیست شناسه‌های منبع")
    p_refresh.add_argument("--out", default="", help="پوشهٔ خروجی")
    p_refresh.add_argument("--ttl", type=int, default=net.DEFAULT_TTL,
                           help="اعتبار کش منبع (ثانیه)")
    p_refresh.add_argument("--no-cache", action="store_true")
    p_refresh.add_argument("--full", action="store_true",
                           help="فایل‌های بزرگ‌تر از ۳ مگابایت هم دانلود شوند")
    p_refresh.add_argument("--no-test", action="store_true",
                           help="بدون تست زنده (سریع، کم‌دقت)")
    p_refresh.add_argument("--download-xray", action="store_true",
                           help="در صورت نبودن، xray-core را دانلود کن")
    p_refresh.add_argument("--max-test", type=int, default=60,
                           help="حداکثر کانفیگ برای تست زنده")
    p_refresh.add_argument("--timeout", type=float, default=10.0)
    p_refresh.add_argument("--attempts", type=int, default=2)
    p_refresh.add_argument("--tested-from", default="")
    p_refresh.add_argument("--tg-limit", type=int, default=80)
    p_refresh.set_defaults(func=cmd_refresh)

    p_up = sub.add_parser("up", help="اجرای پروکسی محلی با سوییچ خودکار")
    p_up.add_argument("--socks-port", type=int, default=10808)
    p_up.add_argument("--http-port", type=int, default=10809)
    p_up.add_argument("--interval", type=float, default=45.0,
                      help="فاصلهٔ بررسی سلامت (ثانیه)")
    p_up.add_argument("--timeout", type=float, default=8.0)
    p_up.add_argument("--out", default="")
    p_up.add_argument("--max-age", type=float, default=3 * 3600,
                      help="اگر لیست قدیمی‌تر از این بود، اول refresh کن")
    p_up.add_argument("--max-test", type=int, default=60)
    p_up.add_argument("--check-ports", action="store_true", default=True)
    p_up.add_argument("--once", action="store_true",
                      help="فقط یک کانفیگ را انتخاب/تست کن و خارج شو")
    p_up.set_defaults(func=cmd_up)

    p_sub = sub.add_parser("sub", help="سرو اشتراک روی شبکهٔ محلی")
    p_sub.add_argument("--port", type=int, default=8888)
    p_sub.add_argument("--out", default="")
    p_sub.set_defaults(func=cmd_sub)

    p_list = sub.add_parser("list", help="نمایش کانفیگ‌ها")
    p_list.add_argument("--limit", type=int, default=20)
    p_list.add_argument("--out", default="")
    p_list.set_defaults(func=cmd_list)

    p_status = sub.add_parser("status", help="وضعیت پروکسی در حال اجرا")
    p_status.set_defaults(func=cmd_status)

    p_check = sub.add_parser("check", help="تست یک آدرس از طریق پروکسی در حال اجرا")
    p_check.add_argument("--url", default="https://www.gstatic.com/generate_204")
    p_check.add_argument("--http-port", type=int, default=0)
    p_check.add_argument("--timeout", type=float, default=12.0)
    p_check.set_defaults(func=cmd_check)

    p_self = sub.add_parser("selftest", help="تست کامل موتور به‌صورت آفلاین")
    p_self.set_defaults(func=cmd_selftest)

    p_service = sub.add_parser("service", help="نصب/حذف اجرای خودکار")
    p_service.add_argument("action", choices=["install", "uninstall", "status"])
    p_service.add_argument("--args", default="", help="آرگومان‌های اضافی برای up")
    p_service.set_defaults(func=cmd_service)

    p_url = sub.add_parser("url", help="چاپ لینک‌های اشتراک آماده")
    p_url.add_argument("--branch", default="")
    p_url.set_defaults(func=cmd_url)

    p_sources = sub.add_parser("sources", help="نمایش منابع")
    p_sources.add_argument("-v", "--verbose", action="store_true")
    p_sources.set_defaults(func=cmd_sources)

    p_version = sub.add_parser("version", help="نسخه")
    p_version.set_defaults(func=cmd_version)
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "version", False):
        return cmd_version(args)
    if not getattr(args, "command", None):
        banner(__version__)
        parser.print_help()
        return 0
    try:
        return int(args.func(args) or 0)
    except KeyboardInterrupt:
        say("\n→ توقف")
        return 130
    except SystemExit:
        raise
    except Exception as exc:  # keep the CLI friendly
        err(f"خطای غیرمنتظره: {exc}")
        if os.environ.get("FREEVPN_DEBUG"):
            raise
        return 1


if __name__ == "__main__":
    sys.exit(main())
