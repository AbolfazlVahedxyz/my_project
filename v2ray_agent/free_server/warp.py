#!/usr/bin/env python3
"""رایگان‌ترین «سرور» ممکن: Cloudflare WARP — بدون حساب، بدون کارت، بدون هزینه.

WARP یک دروازهٔ خروج مجانی روی شبکهٔ Cloudflare است. کلید WireGuard آن را
می‌توان بدون هیچ حساب کاربری از API عمومی خود Cloudflare گرفت (همان کاری که
اپ 1.1.1.1 می‌کند). خروجی این اسکریپت یک فایل WireGuard (.conf) و یک کانفیگ
xray است که در Hiddify / v2rayNG / اپ WireGuard import می‌شود.

دستورها
-------
    python3 warp.py gen                 # ساخت کلید رایگان WARP + ذخیره در warp_key.json
    python3 warp.py scan                # پیدا کردن endpoint‌ای که از این خط کار می‌کند
    python3 warp.py verify              # تست واقعی محتوا (تیک‌تاک/اینستا) از داخل WARP
    python3 warp.py export              # نوشتن warp.conf + warp_xray.json
    python3 warp.py all                 # gen + scan + verify + export

چرا scan لازم است؟
-------------------
Cloudflare هزاران IP دارد و از ایران فقط بخشی از آن‌ها جواب می‌دهد (بقیه throttle
یا بلاک‌اند). آدرس `engage.cloudflareclient.com` همیشه بهترین نیست؛ اسکریپت
چند ده کاندید را با دست‌دادن واقعی WireGuard امتحان می‌کند، نه با ping.

هزینه: صفر. نه کارت، نه ایمیل، نه احراز هویت.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))



API_VERSIONS = ["v0a2158", "v0a1922", "v0a2090", "v0a737", "v0i190228", "v0a1980"]
API_PATHS = ["reg", "registration"]
API = "https://api.cloudflareclient.com/v0a2158/registration"
UA = "okhttp/3.12.1"
CF_CLIENT_VERSION = "a-6.30-2223"

KEY_FILE = HERE / "warp_key.json"
BEST_FILE = HERE / "warp_best.json"

# پورت‌هایی که WARP روی آن‌ها گوش می‌دهد (لیست عمومی جامعهٔ WireGuard).
PORTS = [2408, 500, 854, 859, 864, 878, 880, 890, 891, 894, 903, 908, 928, 934,
         939, 942, 943, 945, 946, 955, 968, 987, 988, 1002, 1010, 1014, 1018,
         1070, 1074, 1180, 1387, 1701, 1843, 2371, 2506, 3138, 3476, 3581, 3859,
         4177, 4198, 4233, 5279, 5956, 7103, 7152, 7156, 7281, 7559, 8319, 8742,
         8854, 8886]

SEED_HOSTS = ["engage.cloudflareclient.com", "162.159.192.1", "162.159.193.1",
              "188.114.96.1", "188.114.97.1", "188.114.98.1", "188.114.99.1",
              "162.159.192.10", "162.159.192.50", "162.159.193.10"]


# --------------------------------------------------------------------------- #
# keys
# --------------------------------------------------------------------------- #
def _b64url_to_std(value: str) -> str:
    """xray کلیدها را base64url و بدون padding چاپ می‌کند؛ WireGuard استاندارد می‌خواهد."""
    pad = "=" * (-len(value) % 4)
    return base64.b64encode(base64.urlsafe_b64decode(value + pad)).decode()


def keypair(xray: str) -> tuple[str, str]:
    out = subprocess.run([xray, "x25519"], capture_output=True, text=True).stdout
    priv = pub = ""
    for line in out.splitlines():
        low = line.lower()
        if low.startswith(("privatekey", "private key")):
            priv = line.split(":", 1)[1].strip()
        elif low.startswith(("publickey", "public key", "password")):
            pub = line.split(":", 1)[1].strip()
    if not priv or not pub:
        raise SystemExit("xray x25519 کلید نداد")
    return _b64url_to_std(priv), _b64url_to_std(pub)


# --------------------------------------------------------------------------- #
# registration (no account, no card)
# --------------------------------------------------------------------------- #
def register(pubkey_b64: str, timeout: int = 25) -> dict:
    """ثبت رایگان کلید؛ چند نسخهٔ API و چند قالب TOS را امتحان می‌کند."""
    tos_values = [time.strftime("%Y-%m-%dT%H:%M:%S.000+00:00", time.gmtime()),
                  "2023-08-01T00:00:00.000+00:00"]
    last_error = ""
    for version in API_VERSIONS:
        for path in API_PATHS:
            for tos in tos_values:
                body = {"key": pubkey_b64, "install_id": "", "fcm_token": "",
                        "tos": tos, "model": "PC", "serial_number": "", "locale": "en_US"}
                req = urllib.request.Request(
                    f"https://api.cloudflareclient.com/{version}/{path}",
                    data=json.dumps(body).encode(),
                    headers={"Content-Type": "application/json", "User-Agent": UA,
                             "CF-Client-Version": CF_CLIENT_VERSION,
                             "Accept": "application/json"},
                    method="POST")
                try:
                    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310
                        return json.loads(resp.read())
                except urllib.error.HTTPError as exc:               # noqa: PERF203
                    detail = exc.read().decode("utf-8", "ignore")[:300]
                    last_error = f"{version} tos={tos[:10]} -> HTTP {exc.code} {detail}"
                    print(f"  ! {last_error}", flush=True)
                except Exception as exc:                            # noqa: BLE001
                    last_error = f"{version} -> {exc}"
                    print(f"  ! {last_error}", flush=True)
    raise SystemExit(f"ثبت WARP شکست خورد: {last_error}")


def cmd_gen(args) -> int:
    if KEY_FILE.exists() and not args.force:
        data = json.loads(KEY_FILE.read_text())
        print(f"کلید موجود است: {KEY_FILE} (--force برای کلید نو)")
        print(f"  IPv4: {data['address_v4']}")
        return 0
    xray = ensure_xray()
    priv, pub = keypair(xray)
    print(f"کلید ساخت: {pub[:12]}…  ثبت رایگان روی Cloudflare …")
    info = register(pub)
    peer = (info.get("config", {}).get("peers") or [{}])[0]
    addrs = info.get("config", {}).get("interface", {}).get("addresses", {})
    data = {
        "private_key": priv,
        "public_key": pub,
        "peer_public_key": peer.get("public_key", ""),
        "address_v4": addrs.get("v4", "172.16.0.2"),
        "address_v6": addrs.get("v6", ""),
        "client_id": info.get("id", ""),
        "license": info.get("account", {}).get("license", ""),
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    if not data["peer_public_key"]:
        raise SystemExit(f"پاسخ Cloudflare ناقص بود: {json.dumps(info)[:300]}")
    KEY_FILE.write_text(json.dumps(data, indent=2))
    print(f"ذخیره شد: {KEY_FILE}")
    print(f"  IPv4: {data['address_v4']}  peer: {data['peer_public_key'][:12]}…")
    return 0


# --------------------------------------------------------------------------- #
# endpoints
# --------------------------------------------------------------------------- #
def candidates(max_n: int) -> list[tuple[str, int]]:
    hosts: list[str] = []
    for host in SEED_HOSTS:
        if host[0].isdigit():
            hosts.append(host)
            continue
        try:
            infos = socket.getaddrinfo(host, None, socket.AF_INET)
            hosts.extend(sorted({i[4][0] for i in infos}))
        except OSError:
            continue
    pairs: list[tuple[str, int]] = []
    for h in hosts:
        for p in PORTS[:6]:
            pairs.append((h, p))
    for h in hosts[:6]:
        for p in PORTS[6:]:
            pairs.append((h, p))
    seen: set[tuple[str, int]] = set()
    out: list[tuple[str, int]] = []
    for pair in pairs:
        if pair not in seen:
            seen.add(pair)
            out.append(pair)
    return out[:max_n]


def wireguard_outbound(key: dict, endpoint: str, mtu: int = 1280) -> dict:
    # اندازه‌گیری‌شده (probe_warp_xray.py روی xray 26.12.22): اگر آدرس IPv6 داده
    # شود ولی allowedIPs فقط 0.0.0.0/0 باشد، تونل هیچ بایتی رد نمی‌کند. یا هر دو
    # آدرس/هر دو allowedIPs، یا فقط IPv4. اینجا هر دو را می‌دهیم.
    settings = {
        "secretKey": key["private_key"],
        "address": [f"{key['address_v4']}/32"],
        "peers": [{"publicKey": key["peer_public_key"], "endpoint": endpoint,
                   "allowedIPs": ["0.0.0.0/0", "::/0"]}],
        "mtu": mtu,
    }
    if key.get("address_v6"):
        settings["address"].append(f"{key['address_v6']}/128")
    return {"tag": "proxy", "protocol": "wireguard", "settings": settings}


def _client_config(key: dict, endpoint: str, socks: int) -> dict:
    return {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": socks, "protocol": "socks",
                      "settings": {"auth": "noauth", "udp": False}}],
        "outbounds": [wireguard_outbound(key, endpoint),
                      {"protocol": "freedom", "tag": "direct"}],
    }


def _probe(xray: str, key: dict, ip: str, port: int, timeout: int = 8,
           debug: bool = False) -> tuple[bool, str]:
    socks = _free_port()
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(_client_config(key, f"{ip}:{port}", socks), fh)
        conf_path = Path(fh.name)
    sink = open("/tmp/warp_client.log", "wb") if debug else subprocess.DEVNULL
    proc = subprocess.Popen([xray, "run", "-c", str(conf_path)],
                            stdout=sink, stderr=sink)
    try:
        if not _wait_port(socks, 4):
            return False, "xray_start"
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", str(timeout),
             "-x", f"socks5h://127.0.0.1:{socks}", "https://www.gstatic.com/generate_204"],
            capture_output=True, text=True)
        code = (r.stdout or "").strip()
        return code in ("204", "200"), f"http={code or '-'}"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
        conf_path.unlink(missing_ok=True)


def udp_diagnostic() -> str:
    """آیا اصلاً UDP از این شبکه بیرون می‌رود؟ WARP فقط UDP است."""
    query = bytes.fromhex("abcd01000001000000000000") + b"\x07example\x03com\x00" + \
            bytes.fromhex("00010001")
    results = []
    for host, port, label in (("1.1.1.1", 53, "DNS/1.1.1.1:53"),
                              ("8.8.8.8", 53, "DNS/8.8.8.8:53")):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(4)
        try:
            sock.sendto(query, (host, port))
            data, _ = sock.recvfrom(512)
            results.append(f"{label}=OK({len(data)}B)")
        except Exception as exc:                              # noqa: BLE001
            results.append(f"{label}=FAIL({type(exc).__name__})")
        finally:
            sock.close()
    return "  ".join(results)


def cmd_scan(args) -> int:
    key = json.loads(KEY_FILE.read_text())
    xray = ensure_xray()
    pairs = candidates(args.max)
    print(f"{len(pairs)} endpoint کاندید، {args.workers} کارگر …", flush=True)
    winners: list[tuple[str, int]] = []
    reasons: dict[str, int] = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(_probe, xray, key, ip, port, args.timeout): (ip, port)
                   for ip, port in pairs}
        for fut in as_completed(futures):
            ip, port = futures[fut]
            try:
                ok, detail = fut.result()
            except Exception as exc:                       # noqa: BLE001
                ok, detail = False, str(exc)[:60]
            if ok:
                winners.append((ip, port))
                print(f"  ✔ {ip}:{port}  {detail}", flush=True)
            else:
                reasons[detail] = reasons.get(detail, 0) + 1
    if not winners:
        print("هیچ endpoint‌ای جواب نداد — یک کاندید با لاگ کامل:", flush=True)
        print("  UDP خروجی: " + udp_diagnostic(), flush=True)
        ip, port = pairs[0]
        ok, detail = _probe(xray, key, ip, port, args.timeout, debug=True)
        print(f"  {ip}:{port} -> {ok} {detail}")
        log = Path("/tmp/warp_client.log")
        if log.exists():
            print("----- client log -----")
            print("\n".join(log.read_text(errors="ignore").splitlines()[-15:]))
        print("----- what was sent -----")
        print(json.dumps(_client_config(key, f"{ip}:{port}", 1080), indent=2)[:900])
        return 1
    print(f"  دلایل رد: {reasons}", flush=True)
    winners.sort()
    best = {"endpoint": f"{winners[0][0]}:{winners[0][1]}",
            "all": [f"{ip}:{port}" for ip, port in winners],
            "scanned": len(pairs), "found": len(winners),
            "scanned_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    BEST_FILE.write_text(json.dumps(best, indent=2))
    print(f"\n{len(winners)} endpoint کار می‌کند → بهترین: {best['endpoint']}")
    return 0


# --------------------------------------------------------------------------- #
# content verification (same gate as the public pipeline)
# --------------------------------------------------------------------------- #
def cmd_verify(args) -> int:
    from check_sites import SITES, _check_site
    key = json.loads(KEY_FILE.read_text())
    best = json.loads(BEST_FILE.read_text())
    xray = ensure_xray()
    endpoints = [best["endpoint"]] + [e for e in best.get("all", []) if e != best["endpoint"]]
    endpoints = endpoints[: max(1, args.tries)]

    ordered = [name for name, *_ in SITES]
    for endpoint in endpoints:
        socks = _free_port()
        tmpdir = Path(tempfile.mkdtemp(prefix="warp-"))
        (tmpdir / "config.json").write_text(json.dumps(_client_config(key, endpoint, socks)))
        proc = subprocess.Popen([xray, "run", "-c", str(tmpdir / "config.json")],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        failures = 0
        try:
            if not _wait_port(socks, 8):
                print(f"  {endpoint}: xray بالا نیامد", flush=True)
                continue
            print(f"\n== {endpoint} ==", flush=True)
            for name, url, markers, min_bytes in SITES:
                rounds = (1, 2) if name in ("tiktok", "instagram") else (1,)
                for attempt in rounds:
                    info = _check_site(socks, name if attempt == 1 else f"{name}_2",
                                       url, markers, min_bytes, tmpdir, timeout=args.timeout)
                    ok = bool(info.get("ok"))
                    failures += 0 if ok else 1
                    print(f"  {'✔' if ok else '✘'} {name}"
                          f"{'' if attempt == 1 else ' (بار دوم)'}  "
                          f"{info.get('bytes', 0)}B  {info.get('error', '') or ''}", flush=True)
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()

        if failures == 0:
            best["endpoint"] = endpoint
            best["content_gate"] = "pass"
            best["verified_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            BEST_FILE.write_text(json.dumps(best, indent=2))
            print(f"\nهمهٔ سایت‌ها از داخل WARP باز شدند ({endpoint}) — همان‌جا ذخیره شد.")
            return 0
        print(f"  {failures} تست رد شد برای {endpoint} — endpoint بعدی …", flush=True)

    print("\nهیچ endpoint‌ای گیت محتوا را پاس نکرد.")
    return 1


# --------------------------------------------------------------------------- #
# export
# --------------------------------------------------------------------------- #
def cmd_export(args) -> int:
    key = json.loads(KEY_FILE.read_text())
    best = (json.loads(BEST_FILE.read_text()) if BEST_FILE.exists()
            else {"endpoint": "engage.cloudflareclient.com:2408"})
    endpoint = best["endpoint"]
    host, _, port = endpoint.rpartition(":")

    conf = f"""# Cloudflare WARP — رایگان، بدون حساب. در Hiddify / WireGuard import کن.
# endpoint از روی خط خودت انتخاب شده (اسکن واقعی، نه ping).
[Interface]
PrivateKey = {key['private_key']}
Address = {key['address_v4']}/32
DNS = 1.1.1.1, 1.0.0.1
MTU = 1280

[Peer]
PublicKey = {key['peer_public_key']}
AllowedIPs = 0.0.0.0/0, ::/0
Endpoint = {host}:{port}
PersistentKeepalive = 25
"""
    (HERE / "warp.conf").write_text(conf)
    (HERE / "warp_xray.json").write_text(
        json.dumps(_client_config(key, endpoint, 10808), indent=2))
    # همهٔ endpoint‌های سالم؛ برای وقتی که یکی روی خط تو بسته باشد
    alts = best.get("all") or [endpoint]
    (HERE / "warp_endpoints.txt").write_text("\n".join(alts) + "\n")
    # چند فایل آمادهٔ جایگزین (فقط خط Endpoint عوض می‌شود)
    for idx, alt in enumerate(alts[1:6], start=2):
        (HERE / f"warp_alt{idx}.conf").write_text(conf.replace(f"Endpoint = {host}:{port}",
                                                                f"Endpoint = {alt}"))
    print("نوشته شد: warp.conf, warp_xray.json, warp_endpoints.txt, warp_alt*.conf")
    print(f"endpoint: {endpoint}")
    if len(best.get("all", [])) > 1:
        print(f"جایگزین‌ها ({len(best['all'])}): " + ", ".join(best["all"][:8]))
    return 0


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_port(port: int, timeout: float = 6.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.15)
    return False


def ensure_xray() -> str:
    # import داخل تابع تا `export` بدون نصب requests/xray هم کار کند
    from tester import download_xray, find_xray
    binary = find_xray(os.environ.get("XRAY_BIN", ""))
    if binary:
        return binary
    print("xray-core پیدا نشد؛ دانلود …", flush=True)
    binary = download_xray()
    if not binary:
        raise SystemExit("دانلود xray شکست خورد")
    return binary


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["gen", "scan", "verify", "export", "all"])
    ap.add_argument("--force", action="store_true", help="ساخت کلید نو")
    ap.add_argument("--max", type=int, default=int(os.environ.get("SCAN_MAX", "90")))
    ap.add_argument("--workers", type=int, default=int(os.environ.get("SCAN_WORKERS", "16")))
    ap.add_argument("--timeout", type=int, default=int(os.environ.get("TIMEOUT", "8")))
    ap.add_argument("--tries", type=int, default=int(os.environ.get("VERIFY_TRIES", "3")),
                    help="چند endpoint را برای گیت محتوا امتحان کند")
    args = ap.parse_args()

    if args.action == "all":
        for step in (cmd_gen, cmd_scan, cmd_verify, cmd_export):
            rc = step(args)
            if rc != 0 and step in (cmd_gen, cmd_scan):
                print("\nبدون کلید/endpoint کاری ادامه معنی ندارد.")
                return rc
        return 0
    return {"gen": cmd_gen, "scan": cmd_scan, "verify": cmd_verify,
            "export": cmd_export}[args.action](args)


if __name__ == "__main__":
    raise SystemExit(main())
