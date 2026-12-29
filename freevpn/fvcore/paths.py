"""Filesystem layout for FreeVPN.

Everything the tool writes lives in one directory so it can be copied,
backed up or deleted as a unit:

    ~/.freevpn/
        bin/            xray binary (auto downloaded)
        cache/          downloaded source files (TTL based)
        out/            subscription + exports (sub.txt, clash.yaml, ...)
        state.json      what the runner is doing right now
        freevpn.log     log file used by the background service
"""
from __future__ import annotations

import os
import sys
from pathlib import Path


def home() -> Path:
    """Root data directory (override with ``FREEVPN_HOME``)."""
    env = os.environ.get("FREEVPN_HOME", "").strip()
    base = Path(env).expanduser() if env else Path.home() / ".freevpn"
    return base


def ensure(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def bin_dir() -> Path:
    return ensure(home() / "bin")


def cache_dir() -> Path:
    return ensure(home() / "cache")


def out_dir() -> Path:
    return ensure(home() / "out")


def state_file() -> Path:
    return home() / "state.json"


def log_file() -> Path:
    return home() / "freevpn.log"


def profiles_file() -> Path:
    return home() / "profiles.json"


def xray_name() -> str:
    return "xray.exe" if is_windows() else "xray"


def is_windows() -> bool:
    return os.name == "nt"


def is_macos() -> bool:
    return sys.platform == "darwin"


def user_agent() -> str:
    return "Mozilla/5.0 (FreeVPN/1.0; +https://github.com/AbolfazlVahedxyz/my_project)"
