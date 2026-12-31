"""Shared path setup for the offline test suite.

The agent modules are plain scripts that import each other as top-level
modules, so v2ray_agent/ (and vpn_merge/) are put on sys.path here.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for sub in ("v2ray_agent", "v2ray_agent/cf_worker", "vpn_merge"):
    p = str(ROOT / sub)
    if p not in sys.path:
        sys.path.insert(0, p)
