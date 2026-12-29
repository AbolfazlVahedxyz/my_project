"""Console helpers: colour, progress, and bilingual (fa/en) messages."""
from __future__ import annotations

import os
import sys

_FA = {
    "title": "FreeVPN — فیلترشکن رایگان برای کاربران داخل ایران",
    "collect": "در حال جمع‌آوری کانفیگ از منابع عمومی",
    "collected": "کانفیگ یکتا جمع‌آوری شد",
    "testing": "در حال تست زنده با موتور xray-core",
    "tested": "کانفیگ سالم پیدا شد",
    "binding": "پروکسی محلی بالا آمد",
    "switched": "کانفیگ قبلی افتاد؛ کانفیگ بعدی فعال شد",
    "no_xray": "xray-core پیدا نشد؛ تلاش برای دانلود",
    "verdict": "نتیجه",
}

_EN = {
    "title": "FreeVPN — free tunnel for users inside Iran",
    "collect": "collecting configs from public sources",
    "collected": "unique configs collected",
    "testing": "live testing with xray-core",
    "tested": "healthy configs found",
    "binding": "local proxy is up",
    "switched": "current config died, switched to the next one",
    "no_xray": "xray-core not found, trying to download it",
    "verdict": "verdict",
}


def lang() -> str:
    value = (os.environ.get("FREEVPN_LANG") or "fa").strip().lower()
    return "en" if value.startswith("en") else "fa"


def t(key: str) -> str:
    table = _EN if lang() == "en" else _FA
    return table.get(key, key)


def _supports_colour() -> bool:
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FREEVPN_PLAIN"):
        return False
    try:
        return sys.stdout.isatty()
    except Exception:
        return False


_COLOURS = {"red": "31", "green": "32", "yellow": "33", "blue": "34",
            "magenta": "35", "cyan": "36", "grey": "90", "bold": "1"}


def paint(text: str, colour: str = "") -> str:
    if not colour or not _supports_colour():
        return text
    code = _COLOURS.get(colour, "")
    if not code:
        return text
    return f"\033[{code}m{text}\033[0m"


def _write(line: str) -> None:
    try:
        print(line, flush=True)
    except UnicodeEncodeError:
        # very old Windows console: fall back to a lossy but non-crashing print
        enc = getattr(sys.stdout, "encoding", "utf-8") or "utf-8"
        print(line.encode(enc, "replace").decode(enc, "replace"), flush=True)


def say(message: str) -> None:
    _write(message)


def step(message: str) -> None:
    _write(f"{paint('→', 'cyan')} {message}")


def ok(message: str) -> None:
    _write(f"{paint('✓', 'green')} {message}")


def warn(message: str) -> None:
    _write(f"{paint('!', 'yellow')} {message}")


def err(message: str) -> None:
    _write(f"{paint('✗', 'red')} {message}")


def info(message: str) -> None:
    _write(f"{paint('·', 'grey')} {message}")


def rule(char: str = "─", width: int = 66) -> None:
    _write(paint(char * width, "grey"))


def banner(version: str = "") -> None:
    rule("═")
    say(paint(t("title"), "bold"))
    if version:
        info(f"version {version}")
    rule("═")


def progress(index: int, total: int, label: str = "", width: int = 22) -> None:
    total = max(total, 1)
    filled = int(width * index / total)
    bar = "█" * filled + "░" * (width - filled)
    pct = int(100 * index / total)
    suffix = f" {label}" if label else ""
    _write(f"\r  [{bar}] {pct:3d}%{suffix}")
    if index >= total:
        _write("")
