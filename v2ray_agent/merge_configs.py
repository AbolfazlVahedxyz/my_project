#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
merge_configs.py — همهٔ لیست‌های پراکندهٔ V2Ray (ایمیل‌ها، لیست‌های ذخیره‌شده،
لیست عمومی) را در یک لیست تمیز یکی می‌کند و ایرادهای هر کانفیگ را تا جایی که
بدون اتصال شبکه ممکن است رفع می‌کند.

کارهایی که انجام می‌دهد:
  1) خواندن همهٔ منابع ورودی (فایل یا پوشه)
  2) پارس و اعتبارسنجی هر URI (vless / vmess / trojan / ss / hysteria2 / tuic)
  3) رفع ایرادهای قابل‌رفع:
       - پدینگ نامعتبر base64 در vmess و ss
       - پارامترهای تکراری یا خالی
       - type=raw → type=tcp  (سازگاری با v2rayNG قدیمی‌تر)
       - نبودِ encryption=none در vless
       - نبود/خرابی remark (برچسب) و تأمین آن از نام دامنه/کشور
       - پورت یا UUID نامعتبر → حذف کانفیگ (نه لیست)
  4) حذف تکراری‌ها بر اساس (پروتکل، میزبان، پورت، اعتبارنامه)
  5) مرج کردن برچسب‌ها: بهترین پینگ ایران بین نسخه‌های تکراری نگه داشته می‌شود
  6) مرتب‌سازی بر اساس پینگ ایران و نوشتن خروجی + گزارش

Usage:
    python3 merge_configs.py --out merged/ [input files or dirs...]
"""
from __future__ import annotations

import argparse
import base64
import binascii
import json
import os
import re
import sys
import urllib.parse
from collections import defaultdict
from dataclasses import dataclass, field

SCHEMES = ("vless", "vmess", "trojan", "ss", "ssr", "hysteria2", "hy2", "hysteria", "tuic")
UUID_RE = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")
PING_RE = re.compile(r"IR\s*(\d{2,5})\s*ms", re.I)
IG_RE = re.compile(r"IG\s*✓", re.I)
FLAG_RE = re.compile(r"[\U0001F1E6-\U0001F1FF]{2}")

VALID_TRANSPORTS = {"tcp", "ws", "grpc", "http", "httpupgrade", "quic", "kcp", "xhttp", "splithttp"}
BEARER_RE = {
    "hysteria2": "hy2", "hy2": "hy2", "hysteria": "hy2",
    "tuic": "tuic", "ssr": "ssr", "ss": "ss", "vmess": "vmess",
    "vless": "vless", "trojan": "trojan",
}


# ---------------------------------------------------------------- helpers
def b64pad(s: str) -> str:
    s = s.strip().replace("-", "+").replace("_", "/")
    s += "=" * (-len(s) % 4)
    return s


def b64decode_any(s: str) -> bytes | None:
    """base64 (استاندارد یا url-safe، با یا بدون پدینگ) → بایت."""
    if not s:
        return None
    for candidate in (s, b64pad(s)):
        try:
            return base64.b64decode(candidate, validate=False)
        except (binascii.Error, ValueError):
            continue
    return None


def b64encode_std(b: bytes) -> str:
    return base64.b64encode(b).decode()


def ok_port(p) -> bool:
    try:
        n = int(str(p).strip())
    except (TypeError, ValueError):
        return False
    return 1 <= n <= 65535


def clean_params(qs: str) -> tuple[str, dict[str, list[str]], list[str]]:
    """پارامترها را تمیز می‌کند: کلید خالی، مقدار خالی، تکرار کلید."""
    fixes: list[str] = []
    pairs = urllib.parse.parse_qsl(qs, keep_blank_values=True)
    seen: dict[str, str] = {}
    dups = 0
    for k, v in pairs:
        k = k.strip()
        if not k:
            continue
        v = v.strip()
        if k in seen:
            dups += 1
            if seen[k] or not v:
                continue  # نسخهٔ پرشده را نگه می‌داریم
        seen[k] = v
    if dups:
        fixes.append("پارامتر تکراری حذف شد")
    # نرمال‌سازی‌های سازگاری
    if seen.get("type") == "raw":
        seen["type"] = "tcp"
        fixes.append("type=raw → tcp")
    t = seen.get("type", "").lower()
    if t and t not in VALID_TRANSPORTS:
        fixes.append(f"type ناشناخته ({t}) نگه داشته شد")
    return urllib.parse.urlencode(list(seen.items()), safe="/:*"), seen, fixes


PROMO_RE = re.compile(
    r"(سرور\s*رایگان|پرسرعت|v2rayvpno|@?[A-Za-z0-9_]{0,3}rayvpn|کانال|join|https?://|t\.me/)",
    re.I,
)


def norm_frag(frag: str) -> str:
    if not frag:
        return ""
    frag = urllib.parse.unquote(frag).strip()
    frag = re.sub(r"\s+", " ", frag)
    return frag


def sanitize_remark(remark: str, host: str, port: int, proto: str) -> str:
    """برچسب‌های تبلیغاتی/آشفته را به یک برچسب تمیز تبدیل می‌کند.

    برچسب‌های استانداردِ همین لیست‌ها («[IR 88ms IG✓] NL 🇳🇱 | @Raydikalx | E338FE»)
    دست‌نخورده می‌مانند، چون منبع و کد یکتا را نشان می‌دهند.
    """
    if not remark:
        return remark_from(host, port, proto)
    if PING_RE.search(remark) and not PROMO_RE.search(PING_RE.sub("", IG_RE.sub("", remark))):
        return remark
    flag = FLAG_RE.search(remark)
    ping = PING_RE.search(remark)
    parts = [proto.upper()]
    if ping:
        parts.append(f"[IR {ping.group(1)}ms]")
    if IG_RE.search(remark):
        parts.append("IG✓")
    parts.append(flag.group(0) if flag else "")
    parts.append(f"{host}:{port}")
    return " ".join(p for p in parts if p).strip()


def enc_frag(frag: str) -> str:
    return urllib.parse.quote(frag, safe="")


# ---------------------------------------------------------------- parsing
@dataclass
class Cfg:
    raw: str
    proto: str
    host: str
    port: int
    cred: str
    remark: str
    ir_ping: int | None
    ig: bool
    fixes: list[str] = field(default_factory=list)
    sources: set[str] = field(default_factory=set)

    @property
    def key(self) -> tuple:
        return (self.proto, self.host.lower(), self.port, self.cred.lower())

    def to_uri(self) -> str:
        raise NotImplementedError


def remark_from(host: str, port: int, proto: str, country_flag: str = "") -> str:
    return f"{proto.upper()} {country_flag} {host}:{port}".strip()


def parse_vless(raw: str) -> Cfg | None:
    fixes = []
    body = raw[len("vless://"):]
    if "#" in body:
        body, frag = body.split("#", 1)
    else:
        frag = ""
    if "?" in body:
        body, qs = body.split("?", 1)
    else:
        qs = ""
    if "@" not in body:
        return None
    cred, hostport = body.rsplit("@", 1)
    if hostport.startswith("["):  # IPv6
        h, _, p = hostport.rpartition("]:")
        host = h.lstrip("[")
        port = p
    else:
        host, _, port = hostport.rpartition(":")
    host = host.strip()
    if not host or not ok_port(port):
        return None
    if not UUID_RE.match(cred.strip()):
        return None
    qs_clean, params, f = clean_params(qs)
    fixes += f
    security = params.get("security", "").lower()
    if not params.get("encryption"):
        params["encryption"] = "none"
        fixes.append("encryption=none اضافه شد")
    if security == "reality" and not params.get("pbk"):
        fixes.append("قالب reality بدون pbk — حذف شد")
        return None
    if security == "tls" and not params.get("sni"):
        fixes.append("tls بدون sni")
    qs_clean, params, _ = clean_params(urllib.parse.urlencode(list(params.items()), safe="/:*"))
    remark = sanitize_remark(norm_frag(frag) or remark_from(host, int(port), "vless"), host, int(port), "vless")
    uri = f"vless://{cred.strip().lower()}@{host}:{int(port)}"
    if qs_clean:
        uri += f"?{qs_clean}"
    uri += f"#{enc_frag(remark)}"
    return Cfg(uri, "vless", host, int(port), cred.strip().lower(), remark, *parse_meta(remark), fixes)


def parse_vmess(raw: str) -> Cfg | None:
    fixes = []
    body = raw[len("vmess://"):].strip()
    payload = urllib.parse.unquote(body)
    data = b64decode_any(payload)
    if not data:
        return None
    try:
        obj = json.loads(data.decode("utf-8", "replace"))
    except json.JSONDecodeError:
        return None
    if not isinstance(obj, dict):
        return None
    add = str(obj.get("add", "")).strip()
    port = obj.get("port", "")
    uid = str(obj.get("id", "")).strip()
    if not add or not uid or not ok_port(port):
        return None
    if obj.get("aid") in (None, ""):
        obj["aid"] = "0"
        fixes.append("aid=0 اضافه شد")
    if str(obj.get("aid")) == "0":
        obj["aid"] = "0"
    if not obj.get("net"):
        obj["net"] = "tcp"
        fixes.append("net=tcp اضافه شد")
    if "v" not in obj:
        obj["v"] = "2"
    obj.setdefault("tls", "")
    obj.setdefault("host", "")
    obj.setdefault("path", "")
    obj.setdefault("scy", "auto")
    remark = sanitize_remark(norm_frag(str(obj.get("ps", ""))) or remark_from(add, int(port), "vmess"), add, int(port), "vmess")
    obj["ps"] = remark
    uri = "vmess://" + b64encode_std(json.dumps(obj, ensure_ascii=False, separators=(", ", ": ")).encode())
    return Cfg(uri, "vmess", add, int(port), uid.lower(), remark, *parse_meta(remark), fixes)


def parse_ss(raw: str) -> Cfg | None:
    fixes = []
    body = raw[len("ss://"):]
    if "#" in body:
        body, frag = body.split("#", 1)
    else:
        frag = ""
    qs = ""
    if "?" in body:
        body, qs = body.split("?", 1)
    if "@" not in body:
        # فرم قدیمی: ss://base64(method:pass@host:port)
        dec = b64decode_any(body)
        if not dec:
            return None
        try:
            body = dec.decode("utf-8", "replace")
        except Exception:
            return None
        if "@" not in body:
            return None
    userinfo, hostport = body.rsplit("@", 1)
    if hostport.startswith("["):
        h, _, p = hostport.rpartition("]:")
        host, port = h.lstrip("["), p
    else:
        host, _, port = hostport.rpartition(":")
    if not host or not ok_port(port):
        return None
    # روش/رمز یا باید base64 باشد یا به‌صورت روشن method:pass
    if ":" in urllib.parse.unquote(userinfo):
        cred_plain = urllib.parse.unquote(userinfo)
    else:
        dec = b64decode_any(userinfo)
        if not dec:
            fixes.append("اعتبارنامهٔ SS قابل خواندن نبود")
            return None
        cred_plain = dec.decode("utf-8", "replace")
        if not userinfo.endswith("=") and "=" in b64encode_std(cred_plain.encode()).rstrip("="):
            fixes.append("پدینگ base64 اصلاح شد")
    if ":" not in cred_plain:
        return None
    method, _, password = cred_plain.partition(":")
    userinfo_b64 = b64encode_std(f"{method}:{password}".encode()).rstrip("=")
    remark = sanitize_remark(norm_frag(frag) or remark_from(host, int(port), "ss"), host, int(port), "ss")
    qs_clean, params, f = clean_params(qs)
    fixes += f
    uri = f"ss://{userinfo_b64}@{host}:{int(port)}"
    if qs_clean:
        uri += f"?{qs_clean}"
    uri += f"#{enc_frag(remark)}"
    return Cfg(uri, "ss", host, int(port), f"{method}:{password}".lower(), remark, *parse_meta(remark), fixes)


def parse_generic(raw: str, proto: str) -> Cfg | None:
    """trojan / hysteria2 / tuic و مشابه‌ها: ساختار URL استاندارد."""
    body = raw[len(proto) + 3:]
    if "#" in body:
        body, frag = body.split("#", 1)
    else:
        frag = ""
    qs = ""
    if "?" in body:
        body, qs = body.split("?", 1)
    if "@" not in body:
        return None
    cred, hostport = body.rsplit("@", 1)
    if hostport.startswith("["):
        h, _, p = hostport.rpartition("]:")
        host, port = h.lstrip("["), p
    else:
        host, _, port = hostport.rpartition(":")
    if not host or not ok_port(port):
        return None
    qs_clean, params, fixes = clean_params(qs)
    remark = sanitize_remark(norm_frag(frag) or remark_from(host, int(port), proto), host, int(port), proto)
    uri = f"{proto}://{cred}@{host}:{int(port)}"
    if qs_clean:
        uri += f"?{qs_clean}"
    uri += f"#{enc_frag(remark)}"
    return Cfg(uri, proto, host, int(port), urllib.parse.unquote(cred).lower(), remark, *parse_meta(remark), fixes)


def parse_meta(remark: str) -> tuple[int | None, bool]:
    m = PING_RE.search(remark)
    ping = int(m.group(1)) if m else None
    return ping, bool(IG_RE.search(remark))


def parse_uri(raw: str) -> Cfg | None:
    raw = raw.strip()
    if not raw or raw.startswith("#"):
        return None
    if "://" not in raw:
        return None
    proto = raw.split("://", 1)[0].lower()
    proto = BEARER_RE.get(proto, proto)
    if proto not in {"vless", "vmess", "ss", "trojan", "hysteria2", "tuic", "ssr"}:
        return None
    try:
        if proto == "vless":
            return parse_vless(raw)
        if proto == "vmess":
            return parse_vmess(raw)
        if proto == "ss":
            return parse_ss(raw)
        return parse_generic(raw, proto)
    except Exception:
        return None


# ---------------------------------------------------------------- io
def iter_files(paths: list[str]) -> list[str]:
    out = []
    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in sorted(files):
                    if f.endswith((".txt", ".conf", ".json")):
                        out.append(os.path.join(root, f))
        elif os.path.isfile(p):
            out.append(p)
    return out


def read_lines(path: str) -> list[str]:
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read().splitlines()
    except OSError:
        return []


# ---------------------------------------------------------------- main
def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="*", default=["."])
    ap.add_argument("--out", default="merged")
    ap.add_argument("--max", type=int, default=0, help="حداکثر تعداد خروجی (۰ = همه)")
    ap.add_argument("--keep-no-ping", action="store_true", help="کانفیگ‌های بدون پینگ ایران هم بمانند")
    args = ap.parse_args(argv)

    files = iter_files(args.inputs or ["."])
    parsed: list[Cfg] = []
    bad = 0
    total = 0
    for f in files:
        for line in read_lines(f):
            s = line.strip()
            if not s or "://" not in s:
                continue
            total += 1
            c = parse_uri(s)
            if c is None:
                bad += 1
                continue
            c.sources.add(os.path.basename(f))
            parsed.append(c)

    # ادغام تکراری‌ها
    groups: dict[tuple, list[Cfg]] = defaultdict(list)
    for c in parsed:
        groups[c.key].append(c)

    merged: list[Cfg] = []
    dup_count = 0
    for _key, items in groups.items():
        if len(items) > 1:
            dup_count += len(items) - 1
        # بهترین نسخه: کمترین پینگ، بعد بیشترین برچسب IG
        best = sorted(items, key=lambda c: (c.ir_ping if c.ir_ping is not None else 10**6, not c.ig))[0]
        best.sources = set().union(*[c.sources for c in items])
        # اگر نسخهٔ دیگری IG✓ داشت، برچسب را کامل کن
        if any(c.ig for c in items) and not best.ig:
            best.ig = True
            best.remark = best.remark.rstrip()
            if "IG" not in best.remark:
                best.remark += " IG✓"
                best.raw = best.raw.split("#")[0] + "#" + enc_frag(best.remark)
        merged.append(best)

    merged.sort(key=lambda c: (c.ir_ping if c.ir_ping is not None else 10**6, -int(c.ig), c.proto, c.host))

    if not args.keep_no_ping:
        with_ping = [c for c in merged if c.ir_ping is not None]
        no_ping = [c for c in merged if c.ir_ping is None]
        merged = with_ping + no_ping  # بدون پینگ‌ها آخر لیست می‌مانند، حذف نمی‌شوند

    if args.max:
        merged = merged[: args.max]

    os.makedirs(args.out, exist_ok=True)
    out_txt = os.path.join(args.out, "merged_v2ray.txt")
    with open(out_txt, "w", encoding="utf-8") as fh:
        for c in merged:
            fh.write(c.raw + "\n")

    # گزارش
    by_proto = defaultdict(int)
    for c in merged:
        by_proto[c.proto] += 1
    fixed = [c for c in merged if c.fixes]
    lines = []
    lines.append("# گزارش ادغام لیست‌های V2Ray\n")
    lines.append(f"- فایل‌های ورودی: **{len(files)}**")
    lines.append(f"- URI خوانده‌شده: **{total}**")
    lines.append(f"- کانفیگ نامعتبر/غیرقابل‌پارس (حذف شد): **{bad}**")
    lines.append(f"- تکراری حذف‌شده: **{dup_count}**")
    lines.append(f"- خروجی نهایی یکتا: **{len(merged)}**")
    lines.append("- ترکیب پروتکل‌ها: " + ", ".join(f"{k}={v}" for k, v in sorted(by_proto.items())))
    lines.append(f"- کانفیگ‌هایی که ایرادشان رفع شد: **{len(fixed)}**\n")
    if fixed:
        lines.append("## اصلاحات انجام‌شده\n")
        for c in fixed[:40]:
            lines.append(f"- `{c.proto} {c.host}:{c.port}` → " + "؛ ".join(sorted(set(c.fixes))))
        if len(fixed) > 40:
            lines.append(f"- … و {len(fixed) - 40} مورد دیگر")
    lines.append("\n## لیست نهایی (به ترتیب پینگ ایران)\n")
    for i, c in enumerate(merged, 1):
        ping = f"{c.ir_ping}ms" if c.ir_ping is not None else "—"
        lines.append(f"{i:>2}. `{ping:>7}` {c.proto:<7} {c.host}:{c.port}  {c.remark}")
    with open(os.path.join(args.out, "merge_report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"files={len(files)} total={total} bad={bad} dup={dup_count} out={len(merged)} -> {out_txt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
