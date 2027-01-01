"""Bridge to the mature config builder in ``v2ray_agent/tester.py``.

``tester.py`` imports ``requests`` at module level, which FreeVPN must not
depend on, so the import happens here inside a guard and only the pure
config-building helpers are used.
"""
from __future__ import annotations

import sys
from pathlib import Path

_AGENT_DIR = Path(__file__).resolve().parents[2] / "v2ray_agent"
if str(_AGENT_DIR) not in sys.path:
    sys.path.insert(0, str(_AGENT_DIR))

try:
    from tester import build_xray_config, _outbound, _stream_settings  # type: ignore  # noqa: F401,E501
except Exception as exc:  # pragma: no cover
    raise SystemExit(
        f"FreeVPN needs v2ray_agent/tester.py next to it (looked in {_AGENT_DIR}): {exc}"
    )

__all__ = ["build_xray_config", "_outbound", "_stream_settings"]
