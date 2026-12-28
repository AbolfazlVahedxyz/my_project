"""
Parse V2Ray / Xray / sing-box share links into a normalized Config object.

Supported schemes:
    vmess://   (base64 encoded JSON)
    vless://
    trojan://
    ss://      (shadowsocks, both sip002 and legacy forms)
    hysteria2:// , hy2://
    tuic://

Also handles base64 encoded subscription blobs (either one big blob or a
newline separated list of share links) and ignores `#` comment headers that
many subscription files start with.
"""
from __future__ import annotations

import base64
import json
import re
from dataclasses import dataclass, field
from typing import Any, Optional
from urllib.parse import parse_qs, unquote, urlparse

# Fallback used for HTML / markdown pages where several share links are glued
# together on one line (e.g. "...#name@ss://...vless://...").
_LINK_RE = re.compile(
    r"(?:vmess|vless|trojan|ss|hysteria2|hy2|tuic)://[^\s<>\"'`]+", re.I
)


@dataclass
class Config:
    """Normalized proxy configuration."""

    protocol: str                 # vmess | vless | trojan | ss | hysteria2 | tuic
    name: str                     # human label from the link fragment
    address: str                  # server host / IP
    port: int
    uuid: str = ""                # vless/vmess/tuic uuid, trojan/hy2 password
    method: str = ""              # shadowsocks method
    network: str = "tcp"          # tcp | ws | grpc | h2 | http | xhttp | quic | hysteria2 | tuic
    security: str = "none"        # none | tls | reality
    flow: str = ""                # vless flow (e.g. xtls-rprx-vision)
    sni: str = ""
    host: str = ""                # ws/http header host
    path: str = ""
    fp: str = ""                  # fingerprint (chrome, firefox, random, ...)
    alpn: str = ""
    pbk: str = ""                 # reality public key
    sid: str = ""                 # reality short id
    spx: str = ""                 # reality spider x
    header_type: str = ""
    service_name: str = ""        # grpc service name
    mode: str = ""
    authority: str = ""
    aid: str = "0"                # vmess alterId
    scy: str = "auto"             # vmess cipher
    raw: str = ""                 # original share link
    source: str = ""              # source id it was collected from
    extra: dict = field(default_factory=dict)

    # ------------------------------------------------------------------ #
    @property
    def key(self) -> str:
        """Stable identity used for de-duplication."""
        parts = [
            self.protocol,
            (self.address or "").lower(),
            str(self.port),
            (self.uuid or "").lower(),
            (self.method or "").lower(),
            (self.network or "").lower(),
            (self.security or "").lower(),
            (self.sni or "").lower(),
            (self.host or "").lower(),
            self.path or "",
            (self.flow or "").lower(),
            (self.pbk or "").lower(),
            (self.sid or "").lower(),
            (self.header_type or "").lower(),
            (self.service_name or "").lower(),
            (self.mode or "").lower(),
        ]
        return "|".join(parts)

    @property
    def display_name(self) -> str:
        return self.name or f"{self.protocol} {self.address}:{self.port}"

    def to_dict(self) -> dict:
        return {
            "protocol": self.protocol,
            "name": self.name,
            "address": self.address,
            "port": self.port,
            "uuid": self.uuid,
            "method": self.method,
            "network": self.network,
            "security": self.security,
            "flow": self.flow,
            "sni": self.sni,
            "host": self.host,
            "path": self.path,
            "fp": self.fp,
            "alpn": self.alpn,
            "pbk": self.pbk,
            "sid": self.sid,
            "spx": self.spx,
            "header_type": self.header_type,
            "service_name": self.service_name,
            "mode": self.mode,
            "authority": self.authority,
            "aid": self.aid,
            "scy": self.scy,
            "raw": self.raw,
            "source": self.source,
            "sources": list(self.extra.get("sources", [])),
        }


# ---------------------------------------------------------------------- #
# helpers
# ---------------------------------------------------------------------- #
def _b64decode(text: str) -> bytes:
    """Base64 decode tolerant of url-safe alphabet and missing padding."""
    s = text.strip().replace("-", "+").replace("_", "/")
    s += "=" * (-len(s) % 4)
    return base64.b64decode(s)


def _b64encode(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _first(params: dict, key: str, default: str = "") -> str:
    val = params.get(key)
    if isinstance(val, list):
        return str(val[0]) if val else default
    return str(val) if val is not None else default


def _split_hostport(hostport: str) -> tuple[str, int]:
    """Split ``host:port`` handling IPv6 ``[::1]:443``."""
    hostport = hostport.strip()
    if hostport.startswith("["):
        end = hostport.find("]")
        if end == -1:
            return hostport, 0
        host = hostport[1:end]
        rest = hostport[end + 1:]
        if rest.startswith(":"):
            return host, int(rest[1:] or 0)
        return host, 0
    if hostport.count(":") == 1:
        host, port = hostport.rsplit(":", 1)
        try:
            return host, int(port)
        except ValueError:
            return hostport, 0
    return hostport, 0


def _normalise_security(value: str) -> str:
    v = (value or "").strip().lower()
    if v in ("reality",):
        return "reality"
    if v in ("tls", "xtls"):
        return "tls"
    return "none"


def _query_dict(query: str) -> dict:
    return {k: v[0] for k, v in parse_qs(query, keep_blank_values=True).items()}


# ---------------------------------------------------------------------- #
# per-protocol parsers
# ---------------------------------------------------------------------- #
def _parse_vmess(link: str) -> Optional[Config]:
    try:
        data = json.loads(_b64decode(link[len("vmess://"):].strip()))
    except Exception:
        return None
    try:
        port = int(data.get("port", 0))
    except (TypeError, ValueError):
        port = 0
    tls = str(data.get("tls", "") or "").lower()
    return Config(
        protocol="vmess",
        name=str(data.get("ps", "") or ""),
        address=str(data.get("add", "") or ""),
        port=port,
        uuid=str(data.get("id", "") or ""),
        aid=str(data.get("aid", "0") or "0"),
        scy=str(data.get("scy", "auto") or "auto"),
        network=str(data.get("net", "tcp") or "tcp"),
        security=_normalise_security(tls),
        host=str(data.get("host", "") or ""),
        path=str(data.get("path", "") or ""),
        sni=str(data.get("sni", "") or ""),
        fp=str(data.get("fp", "") or ""),
        alpn=str(data.get("alpn", "") or ""),
        header_type=str(data.get("type", "") or ""),
        raw=link,
    )


def _parse_uri_link(link: str, protocol: str) -> Optional[Config]:
    """Generic parser for vless/trojan/hysteria2/tuic style URIs."""
    try:
        parsed = urlparse(link)
    except Exception:
        return None
    if not parsed.hostname:
        return None
    query = _query_dict(parsed.query)
    user = unquote(parsed.username or "")
    password = unquote(parsed.password or "")

    cfg = Config(
        protocol=protocol,
        name=unquote(parsed.fragment or ""),
        address=parsed.hostname,
        port=parsed.port or 0,
        network=query.get("type", "tcp"),
        security=_normalise_security(query.get("security", "")),
        flow=query.get("flow", ""),
        sni=query.get("sni", "") or query.get("peer", ""),
        host=query.get("host", ""),
        path=query.get("path", ""),
        fp=query.get("fp", "") or query.get("fingerprint", ""),
        alpn=query.get("alpn", ""),
        pbk=query.get("pbk", "") or query.get("publicKey", ""),
        sid=query.get("sid", "") or query.get("shortId", ""),
        spx=query.get("spx", "") or query.get("spiderX", ""),
        header_type=query.get("headerType", ""),
        service_name=query.get("serviceName", ""),
        mode=query.get("mode", ""),
        authority=query.get("authority", ""),
        raw=link,
    )

    if protocol == "vless":
        cfg.uuid = user
    elif protocol == "trojan":
        cfg.uuid = user or password
    elif protocol == "hysteria2":
        cfg.uuid = user or password or query.get("auth", "")
        cfg.network = "hysteria2"
        if query.get("obfs"):
            cfg.extra["obfs"] = query["obfs"]
        if query.get("obfs-password"):
            cfg.extra["obfs-password"] = query["obfs-password"]
        if query.get("pinSHA256"):
            cfg.extra["pinSHA256"] = query["pinSHA256"]
    elif protocol == "tuic":
        cfg.uuid = user
        cfg.extra["password"] = password
        cfg.network = "tuic"
        if query.get("congestion_control"):
            cfg.extra["congestion_control"] = query["congestion_control"]
        if query.get("udp_relay_mode"):
            cfg.extra["udp_relay_mode"] = query["udp_relay_mode"]
        if query.get("allow_insecure"):
            cfg.extra["allow_insecure"] = query["allow_insecure"]
    return cfg


_SS_NETWORKS = {"tcp", "ws", "grpc", "h2", "http", "xhttp", "quic",
                "httpupgrade", "raw", "hysteria2", "tuic"}


def _parse_ss(link: str) -> Optional[Config]:
    body = link[len("ss://"):]
    name = ""
    if "#" in body:
        body, name = body.split("#", 1)
    query: dict = {}
    if "?" in body:
        body, q = body.split("?", 1)
        query = _query_dict(q)

    host = port = ""
    method = password = ""
    try:
        if "@" not in body:
            # legacy: ss://BASE64(method:password@host:port)
            decoded = _b64decode(body).decode("utf-8", "ignore")
            userinfo, hostport = decoded.rsplit("@", 1)
            host, port = _split_hostport(hostport)
        else:
            userinfo, hostport = body.rsplit("@", 1)
            host, port = _split_hostport(hostport)

        if ":" in userinfo:
            method, password = userinfo.split(":", 1)
        else:
            try:
                decoded = _b64decode(userinfo).decode("utf-8", "ignore")
                method, password = decoded.split(":", 1)
            except Exception:
                # newer publishers use ss://UUID@host:port?encryption=METHOD&...
                password = userinfo
                method = query.get("encryption", "") or ""
    except Exception:
        return None

    if not host or port <= 0:
        return None

    network = "tcp"
    plugin = query.get("plugin", "")
    qtype = query.get("type", "").lower()
    if qtype in _SS_NETWORKS:
        network = qtype
    elif "ws" in plugin.lower() or "websocket" in plugin.lower():
        network = "ws"

    return Config(
        protocol="ss",
        name=unquote(name),
        address=host,
        port=port,
        uuid=password,
        method=method,
        network=network,
        security=_normalise_security(query.get("security", "")),
        host=query.get("host", ""),
        path=query.get("path", ""),
        sni=query.get("sni", ""),
        fp=query.get("fp", ""),
        pbk=query.get("pbk", ""),
        sid=query.get("sid", ""),
        alpn=query.get("alpn", ""),
        raw=link,
        extra={"plugin": plugin, "encryption": query.get("encryption", "")},
    )


# Transport aliases used by some publishers.
_NETWORK_MAP = {"raw": "tcp", "http": "h2", "splithttp": "xhttp"}


_SCHEME_HANDLERS = {
    "vmess://": _parse_vmess,
    "vless://": lambda l: _parse_uri_link(l, "vless"),
    "trojan://": lambda l: _parse_uri_link(l, "trojan"),
    "hysteria2://": lambda l: _parse_uri_link(l, "hysteria2"),
    "hy2://": lambda l: _parse_uri_link(l, "hysteria2"),
    "tuic://": lambda l: _parse_uri_link(l, "tuic"),
    "ss://": _parse_ss,
}


def parse_share_link(line: str, source: str = "") -> Optional[Config]:
    """Parse a single share link. Returns None when it is not recognised."""
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    # some publishers escape underscores
    line = line.replace("\\_", "_")
    lower = line.lower()
    for scheme, handler in _SCHEME_HANDLERS.items():
        if lower.startswith(scheme):
            try:
                cfg = handler(line)
            except Exception:
                return None
            if cfg is None:
                return None
            if not cfg.address or cfg.port <= 0:
                return None
            cfg.network = _NETWORK_MAP.get((cfg.network or "").lower(), cfg.network)
            cfg.source = source
            if not cfg.raw:
                cfg.raw = line
            return cfg
    return None


def parse_subscription(text: str, source: str = "") -> list[Config]:
    """Parse a whole subscription document (plain list or base64 blob)."""
    if not text:
        return []
    text = text.strip()
    if not text:
        return []

    # Single base64 blob (no scheme on the surface) -> decode first.
    if "://" not in text:
        try:
            decoded = _b64decode(text).decode("utf-8", "ignore")
            if "://" in decoded:
                text = decoded
        except Exception:
            pass

    configs: list[Config] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cfg = parse_share_link(line, source=source)
        if cfg:
            configs.append(cfg)
            continue
        # fallback: pull embedded links out of HTML / markdown / glued lines
        for match in _LINK_RE.finditer(line):
            candidate = match.group(0).rstrip(").,;]}")
            cfg = parse_share_link(candidate, source=source)
            if cfg:
                configs.append(cfg)
    return configs
