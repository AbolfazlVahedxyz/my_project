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

The public API is rate limited (HTTP 429), so this module:
  * submits checks one at a time with a configurable pause in between,
  * retries with exponential backoff when it is throttled,
  * caches every result on disk for ``CACHE_TTL`` hours, because the
    reachability of a server does not change minute to minute.

TCP check result payload (one entry per node):

    {"ir1.node.check-host.net": [{"time": 0.03, "address": "1.2.3.4"}]}
    {"ir1.node.check-host.net": [{"error": "Connection timed out"}]}
    {"ir1.node.check-host.net": null}          # still running
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Optional

import requests

API = "https://check-host.net"

#: Iranian check-host nodes.  Tehran nodes are closest to Karaj.
IR_NODES = [
    "ir1.node.check-host.net",   # Tehran
    "ir5.node.check-host.net",   # Tehran
    "ir7.node.check-host.net",   # Tehran
    "ir8.node.check-host.net",   # Tehran
]

HEADERS = {
    "Accept": "application/json",
    "User-Agent": "v2ray-config-agent/2.0 (+github)",
}


class IranChecker:
    """Batch TCP-connect checks executed from nodes inside Iran."""

    def __init__(self, nodes: Optional[list[str]] = None, logger=print,
                 timeout: int = 20, min_interval: float = 1.5,
                 poll_timeout: int = 75, cache_path: Optional[Path] = None,
                 cache_ttl: int = 24 * 3600, max_failures: int = 8,
                 chunk_size: int = 25):
        #: targets are submitted/polled in chunks of this size — see check_many
        self.chunk_size = max(1, int(chunk_size))
        self.nodes = list(nodes or IR_NODES)
        self.logger = logger
        self.timeout = timeout
        self.min_interval = min_interval
        self.poll_timeout = poll_timeout
        self.cache_path = cache_path
        self.cache_ttl = cache_ttl
        self._last_submit = 0.0
        self.available = True
        self.max_failures = max_failures
        self._failures = 0
        self._base_interval = min_interval
        self._successes = 0

    # ------------------------------------------------------------------ #
    # cache
    # ------------------------------------------------------------------ #
    def _load_cache(self) -> dict:
        if not self.cache_path or not self.cache_path.exists():
            return {}
        try:
            data = json.loads(self.cache_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        now = time.time()
        return {k: v for k, v in data.get("results", {}).items()
                if now - float(v.get("ts", 0)) < self.cache_ttl}

    def _save_cache(self, cache: dict) -> None:
        if not self.cache_path:
            return
        # keep the cache small: drop the oldest entries
        if len(cache) > 2000:
            ordered = sorted(cache.items(), key=lambda kv: kv[1].get("ts", 0))
            cache = dict(ordered[-1500:])
        try:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            self.cache_path.write_text(
                json.dumps({"results": cache}, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass

    # ------------------------------------------------------------------ #
    # API
    # ------------------------------------------------------------------ #
    def _submit(self, host: str) -> Optional[str]:
        """Submit one check, honouring the API rate limit."""
        params = [("host", host)]
        for node in self.nodes:
            params.append(("node", node))
        delay = 5.0
        for attempt in range(4):
            if self._failures >= self.max_failures:
                self.logger("  ! too many check-host failures — stopping the "
                            "Iran phase (results stay 'unknown')")
                self.available = False
                return None
            gap = time.time() - self._last_submit
            if gap < self.min_interval:
                time.sleep(self.min_interval - gap)
            self._last_submit = time.time()
            try:
                r = requests.get(f"{API}/check-tcp", params=params, headers=HEADERS,
                                 timeout=self.timeout)
                if r.status_code == 429:
                    self._failures += 1
                    self._successes = 0
                    # slow down: the public API tolerates only a few requests
                    # per minute from a shared cloud IP
                    self.min_interval = min(self.min_interval * 1.5, 12.0)
                    wait = min(5 * self._failures, 30)
                    self.logger(f"  ! check-host throttled (429), waiting "
                                f"{wait:.0f}s (now every {self.min_interval:.1f}s)")
                    time.sleep(wait)
                    continue
                r.raise_for_status()
                data = r.json()
                self._failures = 0
                self._successes += 1
                if self._successes >= 20 and self.min_interval > self._base_interval:
                    self.min_interval = max(self._base_interval,
                                            self.min_interval * 0.8)
            except Exception as exc:
                self._failures += 1
                self._successes = 0
                self.logger(f"  ! check-host submit failed for {host}: {exc}")
                time.sleep(min(5 * self._failures, 30))
                continue
            if not data.get("ok") or not data.get("request_id"):
                return None
            return str(data["request_id"])
        self.available = False
        return None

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
    def _poll_chunk(self, pending: dict, deadline: float) -> dict:
        """Poll one submitted chunk until every request resolves or time out."""
        done: dict[str, dict] = {}
        while pending and time.time() < deadline:
            time.sleep(2)
            for rid in list(pending):
                payload = self._fetch(rid)
                if not payload:
                    continue
                per_node: dict[str, dict] = {}
                complete = True
                for node, val in payload.items():
                    parsed = self._parse(val)
                    if parsed is None:
                        complete = False
                        continue
                    per_node[node] = parsed
                if not complete or not per_node:
                    continue
                ip, port = pending.pop(rid)
                oks = [q for q in per_node.values() if q.get("ok")]
                times = [q["time"] for q in oks if q.get("time") is not None]
                done[f"{ip}:{port}"] = {
                    "reachable": bool(oks),
                    "ok": len(oks),
                    "total": len(per_node),
                    "rtt_ms": round(min(times) * 1000, 1) if times else None,
                    "checked": True,
                    "ts": time.time(),
                }
        for rid, (ip, port) in pending.items():
            done.setdefault(f"{ip}:{port}", {
                "reachable": False, "ok": 0, "total": len(self.nodes),
                "rtt_ms": None, "checked": False})
        return done

    # ------------------------------------------------------------------ #
    def check_many(self, targets: list[tuple[str, int]]) -> dict[str, dict]:
        """Check ``[(ip, port), ...]``; returns ``{"ip:port": {...}}``.

        Targets are submitted and polled in small chunks.  The previous
        implementation submitted *every* target first (400+ submissions at
        >=1.3 s apart = 9+ minutes) and only then started polling, by
        which time check-host had already dropped the earliest results —
        so a chunk of the run silently came back ``checked=False``
        ("unknown") even though the nodes had answered.
        """
        results: dict[str, dict] = {}
        if not targets:
            return results

        cache = self._load_cache()
        todo: list[tuple[str, int]] = []
        seen_keys: set[str] = set()
        for ip, port in targets:
            key = f"{ip}:{int(port)}"
            if key in seen_keys:
                continue
            seen_keys.add(key)
            if key in cache:
                entry = dict(cache[key])
                entry["cached"] = True
                results[key] = entry
            else:
                todo.append((str(ip), int(port)))

        if todo:
            self.logger(f"  checking {len(todo)} server(s) from "
                        f"{len(self.nodes)} Iranian node(s) "
                        f"({self.min_interval:.1f}s apart), in "
                        f"{self.chunk_size}-sized chunks ...")

        for start in range(0, len(todo), self.chunk_size):
            chunk = todo[start:start + self.chunk_size]
            pending: dict[str, tuple[str, int]] = {}
            for ip, port in chunk:
                rid = self._submit(f"{ip}:{port}")
                if rid:
                    pending[rid] = (ip, port)
                else:
                    results[f"{ip}:{port}"] = {
                        "reachable": False, "ok": 0,
                        "total": len(self.nodes), "rtt_ms": None,
                        "checked": False}
            if pending:
                chunk_results = self._poll_chunk(
                    pending, time.time() + self.poll_timeout)
                for key, entry in chunk_results.items():
                    results[key] = entry
                    if entry.get("checked"):
                        cache[key] = entry
                self._save_cache(cache)
            if not self.available:
                # API is throttling us hard: mark the rest unknown instead
                # of burning the whole run sleeping between 429s.
                for ip, port in todo[start + self.chunk_size:]:
                    results.setdefault(f"{ip}:{port}", {
                        "reachable": False, "ok": 0, "total": len(self.nodes),
                        "rtt_ms": None, "checked": False})
                break
        self._save_cache(cache)
        return results
