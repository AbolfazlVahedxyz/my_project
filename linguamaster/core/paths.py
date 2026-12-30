"""Cross-platform user data locations (no Qt dependency)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

APP_NAME = "LinguaMaster"


def app_data_dir() -> Path:
    if sys.platform.startswith("win"):
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        path = Path(base) / APP_NAME
    elif sys.platform == "darwin":
        path = Path.home() / "Library" / "Application Support" / APP_NAME
    else:
        base = os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")
        path = Path(base) / APP_NAME
    path.mkdir(parents=True, exist_ok=True)
    return path


def database_path() -> Path:
    override = os.environ.get("LINGUAMASTER_DB")
    if override:
        return Path(override)
    return app_data_dir() / "linguamaster.db"
