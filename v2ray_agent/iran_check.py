#!/usr/bin/env python3
"""Reachability checks from *inside Iran* using check-host.net nodes.

Why this module exists
----------------------
The functional tests run on a GitHub Actions runner (US/EU).  A server that
answers in 160 ms from Virginia may be filtered, throttled or simply
unreachable from an Iranian ISP (MCI / MTN / Irancell).  check-host.net
publishes eight nodes located in Iran (Tehran, Isfahan, Shiraz, Qom), so a
plain TCP connect from those nodes tells us whether the server is reachable
*from Iranian networks* — the only vantage point that matters for a user in
Karaj — and how long the handshake takes from there.

API docs: https://check-host.net/about/api

TCP check result payload (one entry per node):

    {"ir1.node.check-host.net": [{"time": 0.03, "address": "1.2.3.4"}]}
    {"ir1.node.check-host.net": [{"error": "Connection timed out"}]}
    {"ir1.node.check-host.net": null}          # still running
"""
from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor
from typing import Optional

import requests

API = "https://check-host.net"

#: Iranian check-host nodes.  Tehran nodes are closest to Karaj.
IR_NODES = [
    "ir1.node.check-host.net",   # Tehran
    "ir5.node.check-host.net",   # Tehran
    "ir7.node.check-host.net",   # Tehran
    "ir8.node.check-host.net",   # Tehran
    "ir2.node.check-host.net",   # Isfahan
    "ir6.node.check-host.net",   # Qom
]

HEADERS = {
    "Accept": "application/json",
    "User-Agent": "v2ray-config-agent/2.0 (+github)",
}


class IranChecker:
    """Batch TCP-connect checks executed from nodes inside Iran."""

    def __init__(self, nodes: Optional[list[str]] = None, logger=print,
                 timeout: int = 20, max_workers: int = 3,
                 poll_timeout: int = 75):
        self.nodes = list(nodes or IR_NODES)
        self.logger = logger
        self.timeout = timeout
        self.max_workers = max_workers
        self.poll_timeout = poll_timeout

    # ------------------------------------------------------------------ #
    def _submit(self, host: str) -> Optional[str]:
        params = [("host", host)]
        for node in self.nodes:
            params.append(("node", node))
        try:
            r = requests.get(f"{API}/check-tcp", params=params, headers=HEADERS,
                             timeout=self.timeout)
            r.raise_for_status()
            data = r.json()
        except Exception as exc:
            self.logger(f"  ! check-host submit failed for {host}: {exc}")
            return None
        if not data.get("ok") or not data.get("request_id"):
            return None
        return str(data["request_id"])

    def _fetch(self, request_id: str) -> dict:
        try:
            r = requests.get(f"{API}/check-result/{request_id}", headers=HEADERS,
                             timeout=self.timeout)
            r.raise_for_status()
            return r.json()
        except Exception:
            return {}

    @staticmethod
    def _parse(payload) -> Optional[dict]:
        """Parse one node's result.  ``None`` means "still running"."""
        if payload is None:
            return None
        if isinstance(payload, list):
            if not payload:
                return None
            first = payload[0]
            if isinstance(first, dict):
                if "time" in first:
                    try:
                        return {"ok": True, "time": float(first["time"])}
                    except (TypeError, ValueError):
                        return {"ok": True, "time": None}
                if "error" in first:
                    return {"ok": False, "time": None}
            if isinstance(first, list):  # legacy ping-style payload
                status = str(first[0]).upper()
                t = first[1] if len(first) > 1 else None
                if status == "OK":
                    try:
                        return {"ok": True, "time": float(t)}
                    except (TypeError, ValueError):
                        return {"ok": True, "time": None}
                return {"ok": False, "time": None}
            return None
        if isinstance(payload, dict):
            if "time" in payload:
                try:
                    return {"ok": True, "time": float(payload["time"])}
                except (TypeError, ValueError):
                    return {"ok": True, "time": None}
            if "error" in payload:
                return {"ok": False, "time": None}
        return None

    # ------------------------------------------------------------------ #
    def check_many(self, targets: list[tuple[str, int]]) -> dict[str, dict]:
        """Check ``[(ip, port), ...]``; returns ``{"ip:port": {...}}``."""
        results: dict[str, dict] = {}
        if not targets:
            return results

        pending: dict[str, tuple[str, int]] = {}
        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            futures = {pool.submit(self._submit, f"{ip}:{int(port)}"): (ip, int(port))
                       for ip, port in targets}
            for fut, key in futures.items():
                rid = fut.result()
                if rid:
                    pending[rid] = key
                else:
                    results[f"{key[0]}:{key[1]}"] = {
                        "reachable": False, "ok": 0, "total": 0,
                        "rtt_ms": None, "checked": False}

        deadline = time.time() + self.poll_timeout
        while pending and time.time() < deadline:
            time.sleep(3)
            for rid in list(pending):
                payload = self._fetch(rid)
                if not payload:
                    continue
                per_node: dict[str, dict] = {}
                done = True
                for node, val in payload.items():
                    parsed = self._parse(val)
                    if parsed is None:
                        done = False
                        continue
                    per_node[node] = parsed
                if not done or not per_node:
                    continue
                ip, port = pending.pop(rid)
                oks = [p for p in per_node.values() if p.get("ok")]
                times = [p["time"] for p in oks if p.get("time") is not None]
                results[f"{ip}:{port}"] = {
                    "reachable": bool(oks),
                    "ok": len(oks),
                    "total": len(per_node),
                    "rtt_ms": round(min(times) * 1000, 1) if times else None,
                    "checked": True,
                }

        for rid, (ip, port) in list(pending.items()):
            results.setdefault(f"{ip}:{port}", {
                "reachable": False, "ok": 0, "total": len(self.nodes),
                "rtt_ms": None, "checked": False})
        return results
