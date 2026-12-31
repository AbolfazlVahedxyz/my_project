#!/usr/bin/env python3
"""«همش قطع» را با failover خودکار حل می‌کنیم: یک پروفایل، چند ده سرور.

به‌جای یک کانفیگ، یک پروفایل می‌سازد که همهٔ سرورهای لیست را همزمان نگه می‌دارد،
هر ۳ دقیقه همه را با URL-test می‌سنجد و لحظه‌ای که سرور فعال مرد، ترافیک را روی
سرور سالم بعدی می‌برد — بدون اینکه تو کاری بکنی.

دو خروجی:
    resilient_singbox.json   ← برای Hiddify (موبایل/دسکتاپ) و sing-box
    resilient_xray.json      ← برای xray روی کامپیوتر (balancer + observatory)

اجرا:
    python3 build_resilient.py --sub sub_stable.txt --sub sub.txt
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from parser import Config, parse_subscription  # noqa: E402

PROBE_URL = "https://www.gstatic.com/generate_204"
SUPPORTED = {"vless", "vmess", "trojan", "ss"}
# sing-box فقط این‌ها را می‌شناسد؛ بعضی لینک‌ها مقدارهای عجیب دارند
# (مثلاً hellofirefox_120) که باعث FATAL موقع اجرا می‌شود.
KNOWN_FP = {"chrome", "firefox", "edge", "safari", "360", "qq", "ios",
            "android", "random", "randomized"}


def safe_fp(value: str) -> str:
    fp = (value or "").strip().lower()
    return fp if fp in KNOWN_FP else "chrome"


def _tag(cfg: Config, idx: int) -> str:
    return f"{cfg.protocol}-{cfg.address.replace(':', '_')}-{cfg.port}-{idx}"


def _tls(cfg: Config) -> dict:
    security = (cfg.security or "none").lower()
    if security == "reality":
        return {
            "enabled": True,
            "server_name": cfg.sni or cfg.host or cfg.address,
            "utls": {"enabled": True, "fingerprint": safe_fp(cfg.fp)},
            "reality": {"enabled": True, "public_key": cfg.pbk or "",
                        "short_id": cfg.sid or ""},
        }
    if security in ("tls", "xtls"):
        tls = {
            "enabled": True,
            "server_name": cfg.sni or cfg.host or cfg.address,
            "utls": {"enabled": True, "fingerprint": safe_fp(cfg.fp)},
        }
        if cfg.alpn:
            tls["alpn"] = [a.strip() for a in cfg.alpn.split(",") if a.strip()]
        return tls
    return {}


def _transport(cfg: Config) -> dict | None:
    net = (cfg.network or "tcp").lower()
    if net in ("ws", "websocket"):
        transport: dict = {"type": "ws", "path": cfg.path or "/"}
        if cfg.host:
            transport["headers"] = {"Host": cfg.host}
        return transport
    if net == "grpc":
        return {"type": "grpc", "service_name": cfg.service_name or ""}
    if net in ("http", "h2"):
        return {"type": "http", "host": [cfg.host] if cfg.host else [],
                "path": cfg.path or "/"}
    return None


def singbox_outbound(cfg: Config, tag: str) -> dict | None:
    if cfg.protocol not in SUPPORTED:
        return None
    if (cfg.network or "").lower() == "xhttp":
        return None                       # sing-box ندارد
    out: dict = {"tag": tag}
    tls = _tls(cfg)
    transport = _transport(cfg)

    if cfg.protocol == "vless":
        out.update({"type": "vless", "server": cfg.address,
                    "server_port": int(cfg.port), "uuid": cfg.uuid})
        if cfg.flow:
            out["flow"] = cfg.flow
    elif cfg.protocol == "vmess":
        try:
            alter = int(cfg.aid or 0)
        except ValueError:
            alter = 0
        out.update({"type": "vmess", "server": cfg.address,
                    "server_port": int(cfg.port), "uuid": cfg.uuid,
                    "security": cfg.scy or "auto", "alter_id": alter})
    elif cfg.protocol == "trojan":
        out.update({"type": "trojan", "server": cfg.address,
                    "server_port": int(cfg.port), "password": cfg.uuid})
    else:
        out.update({"type": "shadowsocks", "server": cfg.address,
                    "server_port": int(cfg.port), "method": cfg.method,
                    "password": cfg.uuid})
    if tls:
        out["tls"] = tls
    if transport:
        out["transport"] = transport
    return out


def singbox_config(configs: list[Config], port: int) -> tuple[dict, int]:
    outbounds: list[dict] = []
    tags: list[str] = []
    for idx, cfg in enumerate(configs):
        tag = _tag(cfg, idx)
        out = singbox_outbound(cfg, tag)
        if out:
            outbounds.append(out)
            tags.append(tag)
    if not tags:
        raise SystemExit("هیچ کانفیگ قابل‌استفاده‌ای نبود")
    outbounds.append({"type": "urltest", "tag": "auto", "outbounds": tags,
                      "url": PROBE_URL, "interval": "30s", "tolerance": 50})
    outbounds.append({"type": "direct", "tag": "direct"})
    cfg = {
        "log": {"level": "warn"},
        "inbounds": [{"type": "mixed", "tag": "mixed-in", "listen": "127.0.0.1",
                      "listen_port": port}],
        "outbounds": outbounds,
        "route": {"final": "auto", "auto_detect_interface": True},
    }
    return cfg, len(tags)


def xray_config(configs: list[Config], port: int) -> tuple[dict, int]:
    from tester import _outbound  # noqa: PLC0415  (نیاز به requests دارد)

    outbounds: list[dict] = []
    tags: list[str] = []
    for idx, cfg in enumerate(configs):
        if cfg.protocol not in SUPPORTED:
            continue
        tag = _tag(cfg, idx)
        try:
            out = _outbound(cfg)
        except Exception:                                    # noqa: BLE001
            continue
        out["tag"] = tag
        if cfg.protocol in ("vless", "vmess"):
            out.setdefault("settings", {})["multiplex"] = {
                "enabled": True, "concurrency": 8}
        outbounds.append(out)
        tags.append(tag)
    if not tags:
        raise SystemExit("هیچ کانفیگ قابل‌استفاده‌ای نبود")
    outbounds.append({"tag": "direct", "protocol": "freedom"})
    cfg = {
        "log": {"loglevel": "warning"},
        "inbounds": [
            {"tag": "socks-in", "listen": "127.0.0.1", "port": port,
             "protocol": "socks", "settings": {"auth": "noauth", "udp": True}},
            {"tag": "http-in", "listen": "127.0.0.1", "port": port + 1,
             "protocol": "http", "settings": {}},
        ],
        "outbounds": outbounds,
        "observatory": {"subjectSelector": tags, "probeUrl": PROBE_URL,
                        "probeInterval": "60s", "enableConcurrency": True},
        "routing": {
            "domainStrategy": "AsIs",
            "balancers": [{"tag": "balancer", "selector": tags,
                           "strategy": {"type": "leastPing"}}],
            "rules": [{"type": "field", "network": "tcp,udp",
                       "balancerTag": "balancer"}],
        },
    }
    return cfg, len(tags)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sub", action="append", default=[],
                    help="فایل ساب (چند بار می‌تواند بیاید)")
    ap.add_argument("--limit", type=int, default=60)
    ap.add_argument("--port", type=int, default=10808)
    ap.add_argument("--out-dir", default=str(HERE))
    ap.add_argument("--xray", action="store_true", help="خروجی xray هم بساز")
    args = ap.parse_args()

    subs = args.sub or [str(HERE / "sub_stable.txt")]
    seen: set[tuple] = set()
    configs: list[Config] = []
    for path in subs:
        for cfg in parse_subscription(Path(path).read_text(encoding="utf-8",
                                                          errors="ignore"),
                                      source=path):
            key = (cfg.protocol, cfg.address, cfg.port, cfg.uuid)
            if key in seen:
                continue
            seen.add(key)
            configs.append(cfg)
    configs = configs[: args.limit]
    if not configs:
        raise SystemExit("ساب خالی بود")

    out_dir = Path(args.out_dir)
    sb, n_sb = singbox_config(configs, args.port)
    (out_dir / "resilient_singbox.json").write_text(
        json.dumps(sb, indent=2, ensure_ascii=False))
    print(f"sing-box: {n_sb} سرور → {out_dir / 'resilient_singbox.json'}")

    if args.xray:
        xr, n_xr = xray_config(configs, args.port)
        (out_dir / "resilient_xray.json").write_text(
            json.dumps(xr, indent=2, ensure_ascii=False))
        print(f"xray:     {n_xr} سرور → {out_dir / 'resilient_xray.json'}")

    print(f"ورودی: {len(configs)} کانفیگ | پورت محلی: {args.port} (socks)"
          + (f" و {args.port + 1} (http)" if args.xray else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
