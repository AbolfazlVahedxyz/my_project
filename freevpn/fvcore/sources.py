"""Registry of public config sources.

Rules for a source to be in this list:

* public on GitHub (no login, no token, no rate-limited API required),
* machine readable — a plain or base64 subscription file, one link per line,
* refreshed automatically by its owner (all of them push at least hourly),
* the repository is alive and the file exists (checked 2026-12-29).

``iran=True`` means the publisher itself validates the configs **from inside
Iran** (Tehran/Karaj/Isfahan), which is exactly what we need: a config that
answers from a German datacentre can still be dead for an Iranian ISP.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Source:
    id: str
    repo: str
    path: str
    ref: str = "main"
    iran: bool = False
    priority: int = 50
    max_bytes: int = 3_000_000
    kind: str = "configs"      # configs | mtproto
    label: str = ""

    @property
    def slug(self) -> str:
        return f"{self.repo}/{self.path}"


SOURCES: List[Source] = [
    # ------------------------------------------------------------------ #
    # 1) validated from inside Iran — highest value
    # ------------------------------------------------------------------ #
    Source("radikal-iran", "0xRadikal/Free-v2ray-Configs", "iran/configs.txt",
           iran=True, priority=1,
           label="Raydikal — IRAN READY (TCP + 500KB from Iran)"),
    Source("penvpn", "penij/v2ray", "PenVPN.txt", iran=True, priority=2,
           max_bytes=2_000_000, label="PenVPN — تست‌شده از ایران، مرتب بر اساس پینگ"),
    Source("caa-iran", "CAA-Family/CAA_V2ray", "splitted/iran-verified.txt",
           iran=True, priority=3, label="CAA_V2ray — لیست ایران‌تأییدشده"),
    Source("mahsa-mtn", "mahsanet/MahsaFreeConfig", "mtn/sub_1.txt",
           iran=True, priority=4, max_bytes=1_500_000, label="MahsaFree — MTN/ایرانسل"),
    Source("mahsa-mci", "mahsanet/MahsaFreeConfig", "mci/sub_1.txt",
           iran=True, priority=5, max_bytes=1_500_000, label="MahsaFree — MCI/همراه اول"),
    Source("radikal-fast", "0xRadikal/Free-v2ray-Configs", "fast/configs.txt",
           iran=False, priority=6, max_bytes=4_000_000, label="Raydikal — FAST (<800ms)"),
    Source("radikal-verified", "0xRadikal/Free-v2ray-Configs", "verified/configs.txt",
           iran=False, priority=7, max_bytes=5_000_000, label="Raydikal — VERIFIED"),
    Source("dukemehdi-lite", "DukeMehdi/FreeList-V2ray-Configs",
           "Configs/Lite-DukeMehdi-Configs.txt", priority=8, max_bytes=1_500_000,
           label="DukeMehdi — curated lite list"),
    Source("bahemmat-tested", "MohammadBahemmat/V2ray-Collector", "Tested.txt",
           priority=9, max_bytes=1_500_000, label="Bahemmat — tested list"),

    # ------------------------------------------------------------------ #
    # 2) big aggregators — volume, cheap to try
    # ------------------------------------------------------------------ #
    Source("solispirit-all", "SoliSpirit/v2ray-configs", "all_configs.txt",
           priority=20, max_bytes=6_000_000, label="SoliSpirit — all protocols"),
    Source("mhditaheri-mix", "MhdiTaheri/V2rayCollector", "sub/mix",
           priority=21, max_bytes=6_000_000, label="MhdiTaheri — Telegram mix"),
    Source("mirrorrepomagic-vless", "mirrorrepomagic/free-v2ray-public-list",
           "vless_configs.txt", priority=22, max_bytes=6_000_000,
           label="EbraSha — VLESS only"),
    Source("aliiilapro", "ALIILAPRO/v2rayNG-Config", "server.txt",
           priority=23, max_bytes=4_000_000, label="ALIILAPRO — v2rayNG file"),
    Source("radikal-vless", "0xRadikal/Free-v2ray-Configs", "protocols/vless.txt",
           priority=24, max_bytes=5_000_000, label="Raydikal — VLESS pool"),
    Source("radikal-hy2", "0xRadikal/Free-v2ray-Configs", "protocols/hysteria2.txt",
           priority=25, max_bytes=1_000_000, label="Raydikal — Hysteria2 pool"),
    Source("radikal-trojan", "0xRadikal/Free-v2ray-Configs", "protocols/trojan.txt",
           priority=26, max_bytes=2_000_000, label="Raydikal — Trojan pool"),
    Source("pawdroid", "Pawdroid/Free-servers", "sub", priority=27,
           max_bytes=500_000, label="Pawdroid — free servers"),

    # ------------------------------------------------------------------ #
    # 3) Telegram MTProto proxies — work when nothing else does
    # ------------------------------------------------------------------ #
    Source("tg-radikal-top", "0xRadikal/Free-Telegram-Proxy", "top50.txt",
           kind="mtproto", iran=True, priority=40, max_bytes=1_000_000,
           label="Raydikal — top 50 MTProto (Iran friendly)"),
    Source("tg-radikal-verified", "0xRadikal/Free-Telegram-Proxy", "verified/tg.txt",
           kind="mtproto", priority=41, max_bytes=2_000_000,
           label="Raydikal — verified MTProto"),
    Source("tg-solispirit", "SoliSpirit/mtproto", "verified.txt", ref="master",
           kind="mtproto", priority=42, max_bytes=2_000_000,
           label="SoliSpirit — verified MTProto"),
    Source("tg-tgmtproxy", "tgmtproxy/telegram-mtproto-proxy-list", "proxies.txt",
           kind="mtproto", priority=43, max_bytes=3_000_000,
           label="tgmtproxy — MTProto list"),
]


def config_sources() -> List[Source]:
    return [s for s in SOURCES if s.kind == "configs"]


def mtproto_sources() -> List[Source]:
    return [s for s in SOURCES if s.kind == "mtproto"]


def by_id() -> dict:
    return {s.id: s for s in SOURCES}
