"""
Source registry for the V2Ray config agent.

Each source is collected, parsed and de-duplicated.  Sources with
``iran_verified = True`` are published by projects that test their configs
from inside Iran (Tehran / Karaj / etc.) before publishing, so they are the
best match for "works from Karaj".

Add your own sources here (GitHub repositories, raw subscription links or any
web page that publishes share links).

⚠️ واقعیت اندازه‌گیری‌شده (۲۰۲۶-۱۲-۲۹، ``audit_sources.py``):
   اکثر «منبع»های معروف یک استخر مشترک‌اند — هم‌پوشانی سرورها با
   ``radikal-verified``: Eternity ۹۷٪، CAA ۶۶٪، V2ray-Collector ۳۱٪،
   PenVPN ۰٪ (فقط ۱۹ سرور).  اگر لیست از یک استخر مشترک بیاید، همان سرورها
   توسط میلیون‌ها نفر استفاده و سریع مسدود می‌شوند.  به همین دلیل منابع
   کم‌هم‌پوشانی (ALIILAPRO، EternityAir، PenVPN) اضافه شده‌اند و صحت هر
   کانفیگ باید با **تونل واقعی** (personal_agent.py / check_sites.py) تأیید
   شود، نه با ادعای «تست‌شده از ایران» در README منبع.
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
    Source(
        id="radikal-iran",
        label="Raydikal — IRAN READY (TCP reachable + 500KB transfer from Iran)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="iran/configs.txt",
        branch="main",
        iran_verified=True,
        priority=2,
    ),
    Source(
        id="radikal-fast",
        label="Raydikal — FAST (median delay < 800ms در ۳ اجرا)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="fast/configs.txt",
        branch="main",
        iran_verified=False,
        fast=True,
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
        priority=3,
    ),
    Source(
        id="mahsafree-mtn",
        label="MahsaFreeConfig — کانفیگ رایگان ایران (MTN)",
        kind="github_contents",
        repo="mahsanet/MahsaFreeConfig",
        path="mtn/sub_1.txt",
        branch="main",
        iran_verified=True,
        priority=4,
    ),
    Source(
        id="mahsafree-mci",
        label="MahsaFreeConfig — کانفیگ رایگان ایران (همراه اول)",
        kind="github_contents",
        repo="mahsanet/MahsaFreeConfig",
        path="mci/sub_1.txt",
        branch="main",
        iran_verified=True,
        priority=5,
    ),
    # ------------------------------------------------------------------ #
    # 2) Verified globally (real proxied request succeeded)
    # ------------------------------------------------------------------ #
    Source(
        id="radikal-verified",
        label="Raydikal — VERIFIED (real proxied request succeeded)",
        kind="github_contents",
        repo="0xRadikal/Free-v2ray-Configs",
        path="verified/configs.txt",
        branch="main",
        iran_verified=False,
        priority=30,   # استخر مشترک و بزرگ: فقط به‌عنوان آخرین گزینه
    ),
    Source(
        id="penvpn-all",
        label="PenVPN — همه کانفیگ‌های برتر",
        kind="github_contents",
        repo="penij/v2ray",
        path="PenVPNAll.txt",
        branch="main",
        iran_verified=False,
        priority=7,
    ),
    # ------------------------------------------------------------------ #
    # 2b) منابع کم‌هم‌پوشانی (استخر متفاوت از Radikal)
    #     اندازه‌گیری ۲۰۲۶-۱۲-۲۹: هم‌پوشانی سرور با radikal-verified ↓
    # ------------------------------------------------------------------ #
    Source(
        id="mahdibland-eternityair",
        label="V2RayAggregator — EternityAir (۶۰ سرور، هم‌پوشانی ~۰٪ با استخر رایج)",
        kind="github_contents",
        repo="mahdibland/V2RayAggregator",
        path="EternityAir.txt",
        branch="master",
        iran_verified=False,
        priority=5,
    ),
    Source(
        id="aliilapro-sub",
        label="ALIILAPRO — ساب base64 (۲۹۳ سرور، هم‌پوشانی ~۲۲٪)",
        kind="github_contents",
        repo="ALIILAPRO/v2rayNG-Config",
        path="sub.txt",
        branch="main",
        iran_verified=False,
        priority=6,
    ),
    Source(
        id="mahdibland-eternity",
        label="V2RayAggregator — Eternity (۲۰۰ سرور تست‌شده، هم‌پوشانی ۹۷٪)",
        kind="github_contents",
        repo="mahdibland/V2RayAggregator",
        path="Eternity.txt",
        branch="master",
        iran_verified=False,
        priority=7,
    ),
    # ------------------------------------------------------------------ #
    # 2c) مخازن تازه‌ای که در جست‌وجوی ۲۰۲۶-۱۲-۲۹ پیدا شدند (هر کدام هزاران
    #     کانفیگ تازه، منبع مستقل از استخر Radikal)
    # ------------------------------------------------------------------ #
    Source(
        id="barryfar-all",
        label="barry-far/V2ray-Config — All_Configs_Sub (۲۹۵۰ ستاره، روزانه)",
        kind="github_contents",
        repo="barry-far/V2ray-Config",
        path="All_Configs_Sub.txt",
        branch="main",
        iran_verified=False,
        priority=4,
    ),
    Source(
        id="barryfar-16",
        label="barry-far/V2ray-Config — Sub16 (زیرمجموعهٔ کوچک‌تر)",
        kind="github_contents",
        repo="barry-far/V2ray-Config",
        path="Sub16.txt",
        branch="main",
        iran_verified=False,
        priority=4,
    ),
    Source(
        id="solispirit-all",
        label="SoliSpirit/v2ray-configs — all_configs",
        kind="github_contents",
        repo="SoliSpirit/v2ray-configs",
        path="all_configs.txt",
        branch="main",
        iran_verified=False,
        priority=4,
    ),
    Source(
        id="morpheus-rapo",
        label="morpheusadam/v2ray-config — rapo.txt",
        kind="github_contents",
        repo="morpheusadam/v2ray-config",
        path="rapo.txt",
        branch="main",
        iran_verified=False,
        priority=4,
    ),
    Source(
        id="namiranet",
        label="NamiraNet/V2Configs — results.txt",
        kind="github_contents",
        repo="NamiraNet/V2Configs",
        path="results.txt",
        branch="main",
        iran_verified=False,
        priority=4,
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
        priority=8,
    ),
    Source(
        id="collector-vmess",
        label="V2ray-Collector — VMess",
        kind="github_contents",
        repo="MohammadBahemmat/V2ray-Collector",
        path="servers/vmess_servers.txt",
        branch="main",
        iran_verified=False,
        priority=9,
    ),
    Source(
        id="collector-ss",
        label="V2ray-Collector — Shadowsocks",
        kind="github_contents",
        repo="MohammadBahemmat/V2ray-Collector",
        path="servers/ss_servers.txt",
        branch="main",
        iran_verified=False,
        priority=10,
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
        priority=11,
    ),
    Source(
        id="tconfig-web",
        label="tconfig — گردآوری از کانال‌های تلگرام",
        kind="http",
        url="https://ircfspace.github.io/tconfig",
        iran_verified=False,
        priority=12,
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
    Source(
        id="search-vless",
        label="GitHub search — vless configs (تازه)",
        kind="github_search",
        query="vless configs",
        max_repos=8,
        max_files_per_repo=4,
        iran_verified=False,
        priority=22,
    ),
    Source(
        id="search-sub",
        label="GitHub search — v2ray subscription (تازه)",
        kind="github_search",
        query="v2ray subscription",
        max_repos=8,
        max_files_per_repo=4,
        iran_verified=False,
        priority=22,
    ),
    Source(
        id="search-free-vpn",
        label="GitHub search — free vpn config (تازه)",
        kind="github_search",
        query="free vpn config",
        max_repos=8,
        max_files_per_repo=4,
        iran_verified=False,
        priority=22,
    ),
    Source(
        id="search-tiktok",
        label="GitHub search — tiktok vpn config",
        kind="github_search",
        query="tiktok vpn config",
        max_repos=6,
        max_files_per_repo=4,
        iran_verified=False,
        priority=23,
    ),
    Source(
        id="search-instagram",
        label="GitHub search — instagram vpn config",
        kind="github_search",
        query="instagram vpn config",
        max_repos=6,
        max_files_per_repo=4,
        iran_verified=False,
        priority=23,
    ),
    Source(
        id="search-hysteria",
        label="GitHub search — hysteria2 configs",
        kind="github_search",
        query="hysteria2 configs",
        max_repos=6,
        max_files_per_repo=4,
        iran_verified=False,
        priority=23,
    ),
]
