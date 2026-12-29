"""
Source registry for the V2Ray config agent.

Each source is collected, parsed and de-duplicated.  Sources with
``iran_verified = True`` are published by projects that test their configs
from inside Iran (Tehran / Karaj / etc.) before publishing, so they are the
best match for "works from Karaj".

Add your own sources here (GitHub repositories, raw subscription links or any
web page that publishes share links).
"""
from __future__ import annotations

from collector import Source

SOURCES = [
    # ------------------------------------------------------------------ #
    # 1) Iran-tested, sorted by ping (highest priority)
    # ------------------------------------------------------------------ #
    Source(
        id="penvpn-top",
        label="PenVPN — تست‌شده از داخل ایران، مرتب‌شده بر اساس پینگ",
        kind="github_contents",
        repo="penij/v2ray",
        path="PenVPN.txt",
        branch="main",
        iran_verified=True,
        priority=1,
    ),
    # morpheusadam: every 3 hours, scored by real user reports +
    # reachability measured from inside Iran (verified-iran bundle).
    Source(
        id="morpheus-iran",
        label="morpheusadam — verified-iran (تست از داخل ایران + گزارش کاربران)",
        kind="github_contents",
        repo="morpheusadam/v2ray-config",
        path="subs/bundles/verified-iran.txt",
        branch="main",
        iran_verified=True,
        priority=2,
    ),
    Source(
        id="radikal-iran",
        label="Raydikal — IRAN READY (TCP reachable + 500KB transfer from Iran)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="iran/configs.txt",
        branch="main",
        iran_verified=True,
        priority=3,
    ),
    Source(
        id="caa-iran",
        label="CAA_V2ray — لیست تأییدشده برای ایران",
        kind="github_contents",
        repo="CAA-Family/CAA_V2ray",
        path="splitted/iran-verified.txt",
        branch="main",
        iran_verified=True,
        priority=4,
    ),
    Source(
        id="mahsafree-mtn",
        label="MahsaFreeConfig — کانفیگ رایگان ایران (MTN)",
        kind="github_contents",
        repo="mahsanet/MahsaFreeConfig",
        path="mtn/sub_1.txt",
        branch="main",
        iran_verified=True,
        priority=5,
    ),
    Source(
        id="mahsafree-mci",
        label="MahsaFreeConfig — کانفیگ رایگان ایران (همراه اول)",
        kind="github_contents",
        repo="mahsanet/MahsaFreeConfig",
        path="mci/sub_1.txt",
        branch="main",
        iran_verified=True,
        priority=6,
    ),
    # Abol-Ghasem: daily 08:00 Tehran, top_ir / top_100 / top_ai bundles
    # ranked by measured latency (published with speed labels).
    Source(
        id="abol-iran",
        label="Abol-Ghasem — لیست روزانه top_ir (مرتب بر اساس سرعت)",
        kind="github_contents",
        repo="Abol-Ghasem/v2ray-sub",
        path="all.txt",
        branch="main",
        iran_verified=True,
        priority=7,
    ),
    # ------------------------------------------------------------------ #
    # 2) Verified globally (real proxied request succeeded)
    #    NOTE: these are deliberately AFTER every iran_verified source.
    #    radikal-fast alone publishes ~3400 configs; when it sat at
    #    priority 3 it filled the whole Iran-check budget and the
    #    published list ended up being 100% public Raydikal configs.
    # ------------------------------------------------------------------ #
    Source(
        id="radikal-fast",
        label="Raydikal — FAST (median delay < 800ms در ۳ اجرا)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="fast/configs.txt",
        branch="main",
        iran_verified=False,
        fast=True,
        priority=8,
    ),
    Source(
        id="radikal-verified",
        label="Raydikal — VERIFIED (real proxied request succeeded)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="verified/configs.txt",
        branch="main",
        iran_verified=False,
        priority=9,
    ),
    Source(
        id="penvpn-all",
        label="PenVPN — همه کانفیگ‌های برتر",
        kind="github_contents",
        repo="penij/v2ray",
        path="PenVPNAll.txt",
        branch="main",
        iran_verified=False,
        priority=10,
    ),
    # ------------------------------------------------------------------ #
    # 3) Big public collectors (mixed sources, still useful as a fallback)
    # ------------------------------------------------------------------ #
    Source(
        id="collector-vless",
        label="V2ray-Collector — VLESS",
        kind="github_contents",
        repo="MohammadBahemmat/V2ray-Collector",
        path="servers/vless_servers.txt",
        branch="main",
        iran_verified=False,
        priority=11,
    ),
    Source(
        id="collector-vmess",
        label="V2ray-Collector — VMess",
        kind="github_contents",
        repo="MohammadBahemmat/V2ray-Collector",
        path="servers/vmess_servers.txt",
        branch="main",
        iran_verified=False,
        priority=12,
    ),
    Source(
        id="collector-ss",
        label="V2ray-Collector — Shadowsocks",
        kind="github_contents",
        repo="MohammadBahemmat/V2ray-Collector",
        path="servers/ss_servers.txt",
        branch="main",
        iran_verified=False,
        priority=13,
    ),
    # ------------------------------------------------------------------ #
    # 4) Web pages (fetched over HTTP)
    # ------------------------------------------------------------------ #
    Source(
        id="configfree-web",
        label="Configfree — کانفیگ رایگان (آپدیت هر ۲ ساعت)",
        kind="http",
        url="https://configfree.github.io/Configfree/",
        iran_verified=True,
        priority=14,
    ),
    Source(
        id="tconfig-web",
        label="tconfig — گردآوری از کانال‌های تلگرام",
        kind="http",
        url="https://ircfspace.github.io/tconfig",
        iran_verified=False,
        priority=15,
    ),
    # ------------------------------------------------------------------ #
    # 5) Live GitHub search fallback ("search the whole internet")
    # ------------------------------------------------------------------ #
    Source(
        id="github-search",
        label="GitHub search — مخازن v2ray config تازه",
        kind="github_search",
        query="v2ray config subscription",
        max_repos=5,
        iran_verified=False,
        priority=20,
    ),
    Source(
        id="github-search-iran",
        label="GitHub search — کانفیگ ایران",
        kind="github_search",
        query="کانفیگ v2ray ایران",
        max_repos=5,
        iran_verified=False,
        priority=21,
    ),
]
