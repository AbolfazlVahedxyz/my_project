"""Share-link handling.

Parsing is re-used from ``v2ray_agent/parser.py`` (the mature, tested parser in
this repository) so the two tools always agree on what a config means.  This
module adds the Iran-specific sanity filters and the MTProto (Telegram proxy)
parser used by FreeVPN.
"""
from __future__ import annotations

import ipaddress
import re
import sys
from pathlib import Path
from typing import Iterable, List, Optional
from urllib.parse import parse_qs, unquote, urlparse

_AGENT_DIR = Path(__file__).resolve().parents[2] / "v2ray_agent"
if str(_AGENT_DIR) not in sys.path:
    sys.path.insert(0, str(_AGENT_DIR))

try:  # pragma: no cover - import guard
    import parser as _parser  # type: ignore
except Exception as exc:  # pragma: no cover
    raise SystemExit(
        f"FreeVPN needs v2ray_agent/parser.py next to it (looked in {_AGENT_DIR}): {exc}"
    )

Config = _parser.Config
parse_share_link = _parser.parse_share_link
parse_subscription = _parser.parse_subscription

# Protocols xray-core can actually run from a share link, most censorship
# resistant first (this order also drives the default ranking).
PROTOCOL_ORDER = {
    "vless": 0,      # reality / vision / ws+tls — the workhorse in Iran
    "trojan": 1,
    "hysteria2": 2,
    "tuic": 3,
    "vmess": 4,
    "ss": 5,
}

_PLACEHOLDER_HOSTS = {
    "", "0.0.0.0", "127.0.0.1", "::1", "localhost", "example.com",
    "localhost.localdomain",
}


def _is_private_ip(host: str) -> bool:
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        return False
    return (addr.is_private or addr.is_loopback or addr.is_link_local
            or addr.is_reserved or addr.is_multicast or addr.is_unspecified)


def plausible(cfg: Config) -> bool:
    """Drop placeholders and nonsense before we spend time on them."""
    host = (cfg.address or "").strip().strip("[]").lower()
    if host in _PLACEHOLDER_HOSTS:
        return False
    if host.endswith(".local") or host.endswith(".invalid"):
        return False
    if _is_private_ip(host):
        return False
    if not (0 < int(cfg.port) < 65536):
        return False
    if cfg.protocol not in PROTOCOL_ORDER:
        return False
    if cfg.protocol in ("vless", "vmess") and not cfg.uuid:
        return False
    if cfg.protocol in ("trojan", "hysteria2") and not cfg.uuid:
        return False
    if cfg.protocol == "ss" and not (cfg.uuid and cfg.method):
        return False
    if cfg.security == "reality" and not cfg.pbk:
        return False
    if len(cfg.address) > 253:
        return False
    return True


def protocol_rank(cfg: Config) -> int:
    return PROTOCOL_ORDER.get(cfg.protocol, 99)


# ---------------------------------------------------------------------- #
# Telegram MTProto proxies
# ---------------------------------------------------------------------- #
_TG_LINK = re.compile(
    r"(?:tg://proxy|https?://t\.me/proxy)\?[^\s\"'<>)]+", re.I
)


class MtProxy:
    """A Telegram MTProto proxy (``tg://proxy?...``)."""

    __slots__ = ("server", "port", "secret", "name")

    def __init__(self, server: str, port: int, secret: str, name: str = ""):
        self.server = server
        self.port = port
        self.secret = secret
        self.name = name

    @property
    def link(self) -> str:
        return f"tg://proxy?server={self.server}&port={self.port}&secret={self.secret}"

    @property
    def web_link(self) -> str:
        return f"https://t.me/proxy?server={self.server}&port={self.port}&secret={self.secret}"

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"MtProxy({self.server}:{self.port})"


def parse_mtproto(text: str) -> List[MtProxy]:
    """Extract every tg:// / t.me proxy link from a document."""
    out: List[MtProxy] = []
    seen = set()
    for match in _TG_LINK.finditer(text or ""):
        link = match.group(0)
        try:
            query = parse_qs(urlparse(link.replace("tg://proxy", "https://tg.local/proxy")).query)
            server = (query.get("server") or [""])[0].strip()
            port_raw = (query.get("port") or ["0"])[0].strip()
            secret = unquote((query.get("secret") or [""])[0].strip())
        except Exception:
            continue
        try:
            port = int(port_raw)
        except ValueError:
            continue
        if not server or not (0 < port < 65536) or len(secret) < 16:
            continue
        if secret.lower() in seen:
            continue
        seen.add(secret.lower())
        out.append(MtProxy(server=server, port=port, secret=secret))
    return out
