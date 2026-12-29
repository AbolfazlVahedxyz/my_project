"""Loading and saving the ranked profile list."""
from __future__ import annotations

import json
from pathlib import Path
from typing import List, Optional

from . import paths
from .collect import Entry
from .links import parse_share_link


def load_entries(out_dir: Optional[Path] = None) -> List[Entry]:
    out_dir = out_dir or paths.out_dir()
    path = Path(out_dir) / "profiles.json"
    try:
        rows = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    entries: List[Entry] = []
    for row in rows:
        cfg = parse_share_link(row.get("raw", "") or "")
        if cfg is None:
            continue
        entry = Entry(config=cfg,
                      sources=list(row.get("sources") or []),
                      iran=bool(row.get("iran")),
                      priority=int(row.get("priority") or 99))
        entry.healthy = row.get("healthy")
        entry.latency_ms = row.get("latency_ms")
        entry.exit_country = row.get("exit_country") or ""
        entry.exit_ip = row.get("exit_ip") or ""
        entry.error = row.get("error") or ""
        entries.append(entry)
    return sorted(entries, key=lambda e: e.score())


def out_age_seconds(out_dir: Optional[Path] = None) -> Optional[float]:
    import time
    out_dir = out_dir or paths.out_dir()
    path = Path(out_dir) / "profiles.json"
    try:
        return time.time() - path.stat().st_mtime
    except OSError:
        return None
