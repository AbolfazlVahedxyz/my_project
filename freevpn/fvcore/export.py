"""Turn ranked entries into every format a client might want.

Outputs (written into ``out_dir``):

    links.txt            plain share links, one per line
    sub.txt              base64 subscription (v2rayNG, Hiddify, Streisand, ...)
    clash.yaml           mihomo / Clash.Meta profile
    singbox.json         sing-box profile (ready to `sing-box run -c`)
    telegram_proxies.txt tg://proxy links (works when nothing else does)
    report.md            human readable ranking
    index.html           RTL page served by `freevpn sub` (phone import)
    profiles.json        machine state used by `freevpn up`
"""
from __future__ import annotations

import base64
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Sequence

from .collect import Collection, Entry
from .links import MtProxy

MAX_SUB_ITEMS = 200

# Transports that Clash.Meta / sing-box can actually build.  Anything else
# (xhttp/splithttp, quic, ...) stays in sub.txt for the clients that do
# support it, but must not appear in clash.yaml / singbox.json where it would
# silently produce a dead proxy.
CLASH_TRANSPORTS = {"tcp", "ws", "grpc", "h2", "http", "raw", ""}


def clash_capable(entry: Entry) -> bool:
    cfg = entry.config
    if cfg.protocol in ("hysteria2", "tuic"):
        return True
    return (cfg.network or "tcp").lower() in CLASH_TRANSPORTS


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean_name(text: str, fallback: str = "config") -> str:
    """Clash/sing-box friendly, single line, no emoji soup."""
    text = (text or "").replace("\n", " ").replace("\r", " ").strip()
    text = "".join(ch for ch in text if ch.isprintable())
    return (text or fallback)[:64]


def share_links(entries: Sequence[Entry]) -> List[str]:
    return [e.config.raw for e in entries if e.config.raw]


def subscription_b64(links: Sequence[str]) -> str:
    blob = "\n".join(links).encode("utf-8")
    return base64.b64encode(blob).decode("ascii")


def _unique_names(entries: Sequence[Entry]) -> List[str]:
    names: List[str] = []
    used: Dict[str, int] = {}
    for entry in entries:
        base = clean_name(entry.name, f"{entry.config.protocol} "
                                      f"{entry.config.address}")
        count = used.get(base, 0) + 1
        used[base] = count
        names.append(base if count == 1 else f"{base} #{count}")
    return names


def _yaml_str(value: str) -> str:
    # JSON strings are valid YAML double-quoted scalars.
    return json.dumps(value, ensure_ascii=False)


def clash_proxy(entry: Entry, name: str) -> dict:
    cfg = entry.config
    proto = cfg.protocol
    net = (cfg.network or "tcp").lower()
    out: dict = {"name": name, "type": "ss" if proto == "ss" else proto,
                 "server": cfg.address, "port": int(cfg.port), "udp": True}

    if proto in ("vless", "vmess"):
        out["uuid"] = cfg.uuid
        if proto == "vmess":
            try:
                out["alterId"] = int(cfg.aid or 0)
            except ValueError:
                out["alterId"] = 0
            out["cipher"] = cfg.scy or "auto"
    elif proto in ("trojan", "hysteria2"):
        out["password"] = cfg.uuid
    elif proto == "ss":
        out["cipher"] = cfg.method
        out["password"] = cfg.uuid
    elif proto == "tuic":
        out["uuid"] = cfg.uuid
        out["password"] = cfg.extra.get("password", "")

    if proto in ("hysteria2", "tuic"):
        if cfg.sni:
            out["sni"] = cfg.sni
        out["skip-cert-verify"] = False
        if cfg.alpn:
            out["alpn"] = [a for a in cfg.alpn.split(",") if a]
        return out

    tls = cfg.security in ("tls", "reality")
    out["tls"] = tls
    if cfg.sni and cfg.sni != cfg.address:
        out["servername"] = cfg.sni
    if cfg.fp:
        out["client-fingerprint"] = cfg.fp
    if cfg.flow:
        out["flow"] = cfg.flow
    if cfg.security == "reality":
        out["reality-opts"] = {"public-key": cfg.pbk}
        if cfg.sid:
            out["reality-opts"]["short-id"] = cfg.sid
    if cfg.alpn and tls:
        out["alpn"] = [a for a in cfg.alpn.split(",") if a]

    if net in ("ws", "httpupgrade"):
        opts = {"path": cfg.path or "/"}
        if cfg.host:
            opts["headers"] = {"Host": cfg.host}
        out["network"] = "ws"
        out["ws-opts"] = opts
    elif net == "grpc":
        out["network"] = "grpc"
        out["grpc-opts"] = {"grpc-service-name": cfg.service_name or ""}
    elif net in ("h2", "http"):
        out["network"] = "h2"
        out["h2-opts"] = {"host": [h for h in (cfg.host or cfg.sni).split(",") if h],
                          "path": cfg.path or "/"}
    else:
        out["network"] = "tcp"
    return out


def clash_yaml(entries: Sequence[Entry], meta: dict) -> str:
    entries = [e for e in entries if clash_capable(e)]
    names = _unique_names(entries)
    lines: List[str] = [
        "mixed-port: 7890",
        "allow-lan: true",
        "mode: rule",
        "log-level: warning",
        "ipv6: false",
        f"# generated by FreeVPN at {meta.get('generated_at', now_iso())}",
        "proxies:",
    ]
    if not entries:
        lines.append("  []")
    for entry, name in zip(entries, names):
        proxy = clash_proxy(entry, name)
        first = True
        for key, value in proxy.items():
            prefix = "  - " if first else "    "
            first = False
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                for sub_key, sub_value in value.items():
                    if isinstance(sub_value, dict):
                        lines.append(f"      {sub_key}:")
                        for deep_key, deep_value in sub_value.items():
                            lines.append(f"        {deep_key}: {_yaml_scalar(deep_value)}")
                    else:
                        lines.append(f"      {sub_key}: {_yaml_scalar(sub_value)}")
            elif isinstance(value, list):
                lines.append(f"{prefix}{key}:")
                for item in value:
                    lines.append(f"      - {_yaml_scalar(item)}")
            else:
                lines.append(f"{prefix}{key}: {_yaml_scalar(value)}")

    group_names = [f"✈ {name}" for name in names] or ["DIRECT"]
    lines += [
        "proxy-groups:",
        "  - name: PROXY",
        "    type: url-test",
        "    url: http://cp.cloudflare.com/generate_204",
        "    interval: 120",
        "    tolerance: 80",
        "    proxies:",
    ]
    for name in names:
        lines.append(f"      - {_yaml_str(name)}")
    lines += [
        "  - name: MANUAL",
        "    type: select",
        "    proxies:",
        "      - PROXY",
    ]
    for name in names:
        lines.append(f"      - {_yaml_str(name)}")
    lines += [
        "rules:",
        "  - GEOIP,IR,DIRECT",
        "  - MATCH,PROXY",
        "",
    ]
    return "\n".join(lines)


def _yaml_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return _yaml_str(str(value))


def singbox_outbound(entry: Entry, tag: str) -> dict:
    cfg = entry.config
    proto = cfg.protocol
    out: dict = {"tag": tag, "server": cfg.address,
                 "server_port": int(cfg.port)}
    net = (cfg.network or "tcp").lower()

    if proto == "vless":
        out["type"] = "vless"
        out["uuid"] = cfg.uuid
        if cfg.flow:
            out["flow"] = cfg.flow
    elif proto == "vmess":
        out["type"] = "vmess"
        out["uuid"] = cfg.uuid
        out["security"] = "auto"
        out["alter_id"] = int(cfg.aid or 0) if str(cfg.aid or "0").isdigit() else 0
    elif proto == "trojan":
        out["type"] = "trojan"
        out["password"] = cfg.uuid
    elif proto == "ss":
        out["type"] = "shadowsocks"
        out["method"] = cfg.method
        out["password"] = cfg.uuid
    elif proto == "hysteria2":
        out["type"] = "hysteria2"
        out["password"] = cfg.uuid
    elif proto == "tuic":
        out["type"] = "tuic"
        out["uuid"] = cfg.uuid
        out["password"] = cfg.extra.get("password", "")
    else:
        out["type"] = "direct"

    if proto in ("hysteria2", "tuic"):
        tls = {"enabled": True, "insecure": False}
        if cfg.sni:
            tls["server_name"] = cfg.sni
        out["tls"] = tls
        return out

    if cfg.security in ("tls", "reality"):
        tls = {"enabled": True, "insecure": False}
        if cfg.sni:
            tls["server_name"] = cfg.sni
        if cfg.fp:
            tls["utls"] = {"enabled": True, "fingerprint": cfg.fp}
        if cfg.alpn:
            tls["alpn"] = [a for a in cfg.alpn.split(",") if a]
        if cfg.security == "reality":
            tls["reality"] = {"enabled": True, "public_key": cfg.pbk,
                              "short_id": cfg.sid or ""}
            tls.pop("alpn", None)
        out["tls"] = tls

    if net in ("ws", "httpupgrade"):
        transport = {"type": "ws", "path": cfg.path or "/"}
        if cfg.host:
            transport["headers"] = {"Host": cfg.host}
        out["transport"] = transport
    elif net == "grpc":
        out["transport"] = {"type": "grpc",
                            "service_name": cfg.service_name or ""}
    elif net in ("h2", "http"):
        out["transport"] = {"type": "http", "path": cfg.path or "/"}
        if cfg.host:
            out["transport"]["host"] = [h for h in cfg.host.split(",") if h]
    return out


def singbox_config(entries: Sequence[Entry], socks_port: int = 2080) -> dict:
    entries = [e for e in entries if clash_capable(e)]
    tags = [f"proxy-{i}" for i in range(1, len(entries) + 1)]
    outbounds = [{"type": "selector", "tag": "proxy",
                  "outbounds": tags + ["direct"], "default": tags[0] if tags else "direct"}]
    outbounds += [singbox_outbound(entry, tag) for entry, tag in zip(entries, tags)]
    outbounds += [{"type": "direct", "tag": "direct"}]
    return {
        "log": {"level": "warn", "timestamp": True},
        "inbounds": [{
            "type": "mixed", "tag": "mixed-in", "listen": "127.0.0.1",
            "listen_port": socks_port, "sniff": True,
        }],
        "outbounds": outbounds,
        "route": {"final": "proxy" if tags else "direct",
                  "rules": [{"ip_is_private": True, "outbound": "direct"},
                            {"geoip": ["ir"], "outbound": "direct"}]},
    }


def telegram_links(proxies: Sequence[MtProxy], limit: int = 60) -> List[str]:
    return [p.link for p in proxies[:limit]]


def report_md(entries: Sequence[Entry], collection: Collection, meta: dict) -> str:
    lines = [
        "# FreeVPN — گزارش کانفیگ‌های سالم",
        "",
        f"- زمان ساخت: `{meta.get('generated_at', now_iso())}`",
        f"- منابع موفق: **{collection.ok_sources}/{len(collection.stats)}**",
        f"- کانفیگ یکتا: **{len(collection.entries)}**",
        f"- کانفیگ تست‌شده و سالم: **{sum(1 for e in entries if e.healthy)}**",
        f"- پروکسی تلگرام: **{len(collection.mtproxies)}**",
        f"- موتور تست: `{meta.get('engine', 'xray-core')}`",
        "",
        "| # | نام | پروتکل | سرور | پینگ | خروج | منبع |",
        "|---|-----|--------|------|------|------|------|",
    ]
    for index, entry in enumerate(entries[:60], 1):
        ping = f"{entry.latency_ms:.0f}ms" if entry.latency_ms else "—"
        lines.append(
            f"| {index} | {clean_name(entry.name)[:38]} | {entry.config.protocol} | "
            f"`{entry.config.address}:{entry.config.port}` | {ping} | "
            f"{entry.exit_country or '—'} | {', '.join(entry.sources[:2])} |"
        )
    lines += ["", "## منابع", ""]
    for stat in collection.stats:
        state = "✓" if stat.ok else "✗"
        detail = f"{stat.configs} مورد" if stat.ok else stat.error[:60]
        lines.append(f"- {state} `{stat.id}` — {detail}"
                     f"{' via ' + stat.via if stat.ok else ''}")
    return "\n".join(lines) + "\n"


def index_html(entries: Sequence[Entry], collection: Collection, meta: dict) -> str:
    rows = []
    for index, entry in enumerate(entries[:40], 1):
        cfg = entry.config
        ping = f"{entry.latency_ms:.0f} ms" if entry.latency_ms else "—"
        rows.append(
            f"<tr><td>{index}</td><td>{clean_name(entry.name)}</td>"
            f"<td><code>{cfg.protocol}</code></td>"
            f"<td><code>{cfg.address}:{cfg.port}</code></td>"
            f"<td>{ping}</td><td>{entry.exit_country or '—'}</td>"
            f"<td>{'🇮🇷' if entry.iran else ''}</td></tr>"
        )
    tg = "".join(
        f'<li><a href="{p.web_link}">{p.server}:{p.port}</a></li>'
        for p in collection.mtproxies[:10]
    ) or "<li>—</li>"
    return f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FreeVPN — اشتراک آماده</title>
<style>
:root{{color-scheme:dark}}
body{{font-family:system-ui,Tahoma,sans-serif;background:#0f1115;color:#e8eaed;margin:0;padding:20px}}
h1{{font-size:20px;margin:0 0 6px}}
p.meta{{color:#9aa0a6;font-size:13px;margin:4px 0 18px}}
.card{{background:#171a21;border:1px solid #232733;border-radius:14px;padding:14px;margin-bottom:14px}}
a.btn{{display:block;background:#2563eb;color:#fff;text-align:center;padding:12px;
border-radius:10px;text-decoration:none;font-weight:700;margin:8px 0}}
a.btn.alt{{background:#374151}}
code{{direction:ltr;display:inline-block;font-size:12px}}
table{{border-collapse:collapse;width:100%;font-size:13px}}
th,td{{border-bottom:1px solid #232733;padding:7px 6px;text-align:right}}
th{{color:#9aa0a6;font-weight:600}}
ul{{padding-inline-start:18px}}
</style></head><body>
<h1>FreeVPN — اشتراک آماده</h1>
<p class="meta">ساخته‌شده: {meta.get('generated_at', now_iso())} ·
{sum(1 for e in entries if e.healthy)} کانفیگ سالم از {len(collection.entries)} کانفیگ ·
{len(collection.mtproxies)} پروکسی تلگرام</p>

<div class="card">
  <b>افزودن اشتراک در v2rayNG / Hiddify / NekoBox</b>
  <p class="meta">دکمهٔ زیر را در همان گوشی/کامپیوتری که این صفحه را می‌بیند باز کنید،
  یا لینک را کپی کنید و در برنامه «Import from URL» بزنید.</p>
  <a class="btn" href="/sub">افزودن اشتراک (sub)</a>
  <a class="btn alt" href="/clash.yaml">دانلود پروفایل Clash</a>
  <a class="btn alt" href="/singbox.json">دانلود پروفایل sing-box</a>
  <a class="btn alt" href="/telegram_proxies.txt">پروکسی‌های تلگرام</a>
</div>

<div class="card">
  <b>پروکسی تلگرام (وقتی هیچ چیز دیگری کار نمی‌کند)</b>
  <ul>{tg}</ul>
</div>

<div class="card">
  <b>۴۰ کانفیگ برتر</b>
  <table>
    <tr><th>#</th><th>نام</th><th>پروتکل</th><th>سرور</th><th>پینگ</th><th>خروج</th><th>IR</th></tr>
    {''.join(rows)}
  </table>
</div>
</body></html>
"""


def write_all(collection: Collection, entries: Sequence[Entry], out_dir: Path,
              meta: dict, tg_limit: int = 80,
              write_configs: bool = True) -> Dict[str, str]:
    """Write every export.

    ``write_configs=False`` (a Telegram-only refresh) leaves the existing
    subscription/profile files untouched instead of replacing them with an
    empty list.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    selected = list(entries)[:MAX_SUB_ITEMS] if write_configs else []
    paths: Dict[str, str] = {}

    (out_dir / "telegram_proxies.txt").write_text(
        "\n".join(telegram_links(collection.mtproxies, tg_limit)) + "\n",
        encoding="utf-8")
    paths["telegram_proxies.txt"] = str(out_dir / "telegram_proxies.txt")
    if not write_configs:
        return paths

    links = share_links(selected)
    (out_dir / "links.txt").write_text("\n".join(links) + "\n", encoding="utf-8")
    (out_dir / "sub.txt").write_text(subscription_b64(links), encoding="utf-8")
    (out_dir / "clash.yaml").write_text(clash_yaml(selected, meta), encoding="utf-8")
    (out_dir / "singbox.json").write_text(
        json.dumps(singbox_config(selected), indent=2, ensure_ascii=False),
        encoding="utf-8")
    (out_dir / "report.md").write_text(report_md(selected, collection, meta),
                                       encoding="utf-8")
    (out_dir / "index.html").write_text(index_html(selected, collection, meta),
                                        encoding="utf-8")
    (out_dir / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False),
                                       encoding="utf-8")
    (out_dir / "profiles.json").write_text(
        json.dumps([e.as_dict() for e in selected], indent=2, ensure_ascii=False),
        encoding="utf-8")
    for name in ("links.txt", "sub.txt", "clash.yaml", "singbox.json",
                 "telegram_proxies.txt", "profiles.json", "index.html"):
        paths[name] = str(out_dir / name)
    return paths
