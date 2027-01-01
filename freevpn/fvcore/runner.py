"""Long-lived local proxy with automatic failover.

``freevpn up`` keeps one xray process alive behind a stable local
SOCKS+HTTP endpoint.  A supervisor loop re-probes that endpoint every
``interval`` seconds; when a config dies (Iranian ISPs kill individual
configs all day long) the runner switches to the next healthy one within a
few seconds, so the browser/Telegram never has to be reconfigured.
"""
from __future__ import annotations

import json
import signal
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from . import paths, xraycore
from .collect import Entry
from .health import Probe, probe_proxy

FAST_URLS = ("https://cp.cloudflare.com/generate_204",
             "https://www.gstatic.com/generate_204")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Runner:
    def __init__(self, bin_path: str, entries: Sequence[Entry],
                 socks_port: int = 10808, http_port: int = 10809,
                 interval: float = 45.0, probe_timeout: float = 8.0,
                 state_path: Optional[Path] = None, logger=print,
                 check_urls: Sequence[str] = FAST_URLS):
        if not entries:
            raise ValueError("no configs to run")
        self.bin_path = bin_path
        self.entries: List[Entry] = list(entries)
        self.socks_port = socks_port
        self.http_port = http_port
        self.interval = max(1.0, interval)
        self.probe_timeout = probe_timeout
        self.state_path = state_path or paths.state_file()
        self.logger = logger
        self.check_urls = tuple(check_urls)

        self._proc = None
        self._current: Optional[Entry] = None
        self._stop = threading.Event()
        self._config_path = paths.ensure(paths.home() / "run") / "client.json"
        self._started_at = 0.0
        self._switches = 0
        self._last_probe: Optional[Probe] = None
        self._dead: Dict[str, float] = {}

    # ------------------------------------------------------------------ #
    @property
    def current(self) -> Optional[Entry]:
        return self._current

    def _write_state(self, healthy: bool) -> None:
        payload = {
            "updated_at": now_iso(),
            "healthy": healthy,
            "socks": self.socks_port,
            "http": self.http_port,
            "switches": self._switches,
            "profile": None,
            "latency_ms": None,
            "exit_country": "",
            "exit_ip": "",
            "sources": [],
            "since": None,
        }
        if self._current:
            entry = self._current
            payload.update({
                "profile": entry.name,
                "protocol": entry.config.protocol,
                "server": f"{entry.config.address}:{entry.config.port}",
                "latency_ms": round(entry.latency_ms, 1) if entry.latency_ms else None,
                "exit_country": entry.exit_country,
                "exit_ip": entry.exit_ip,
                "sources": list(entry.sources),
                "since": datetime.fromtimestamp(
                    self._started_at, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            })
        try:
            self.state_path.write_text(json.dumps(payload, indent=2,
                                                  ensure_ascii=False),
                                       encoding="utf-8")
        except OSError:
            pass

    # ------------------------------------------------------------------ #
    def _stop_proc(self) -> None:
        proc = self._proc
        self._proc = None
        if proc:
            xraycore.terminate(proc)

    def _start(self, entry: Entry) -> bool:
        self._stop_proc()
        conf = xraycore.build_client_config(entry.config, self.socks_port,
                                            self.http_port)
        self._config_path.write_text(json.dumps(conf, indent=2), encoding="utf-8")
        try:
            self._proc = xraycore.popen(self.bin_path, self._config_path)
        except Exception as exc:
            self.logger(f"  ✗ cannot start xray: {exc}")
            return False
        if not (xraycore.wait_port(self.socks_port, 8.0)
                and xraycore.wait_port(self.http_port, 8.0)):
            self.logger("  ✗ xray did not open the local ports")
            self._stop_proc()
            return False
        self._current = entry
        self._started_at = time.time()
        return True

    def check(self, fast: bool = True) -> Probe:
        probe = probe_proxy(("127.0.0.1", self.http_port),
                            timeout=self.probe_timeout, attempts=2,
                            urls=self.check_urls if fast else self.check_urls[:1],
                            trace=not fast)
        self._last_probe = probe
        return probe

    def _candidates(self) -> List[Entry]:
        now = time.time()
        alive = [e for e in self.entries if now - self._dead.get(e.key, 0) > 180]
        return alive or self.entries

    def activate_next(self) -> bool:
        candidates = self._candidates()
        if self._current is not None:
            try:
                index = candidates.index(self._current)
            except ValueError:
                index = -1
            ordered = candidates[index + 1:] + candidates[:max(0, index + 1)]
        else:
            ordered = candidates
        for entry in ordered:
            if self._start(entry):
                probe = self.check(fast=False)
                if probe.ok:
                    entry.healthy = True
                    entry.latency_ms = probe.latency_ms
                    entry.exit_country = probe.exit_country or entry.exit_country
                    entry.exit_ip = probe.exit_ip or entry.exit_ip
                    self._switches += 1
                    self._write_state(True)
                    return True
                entry.healthy = False
                entry.error = probe.error
                self._dead[entry.key] = time.time()
                self.logger(f"  ✗ {entry.config.protocol} "
                            f"{entry.config.address}:{entry.config.port} — "
                            f"{probe.error or 'dead'}")
                self._stop_proc()
        self._current = None
        self._write_state(False)
        return False

    def run(self, max_cycles: Optional[int] = None) -> int:
        self._install_signals()
        if not self.activate_next():
            self.logger("✗ هیچ کانفیگ سالمی پیدا نشد. یک بار دیگر "
                        "`freevpn refresh` را اجرا کنید.")
            return 2
        entry = self._current
        self.logger(f"✓ متصل شد: {entry.name if entry else '?'} "
                    f"({entry.config.protocol} {entry.config.address}:{entry.config.port}) "
                    f"| خروج: {entry.exit_country or '?'}")
        return self._loop(max_cycles)

    def _loop(self, max_cycles: Optional[int]) -> int:
        cycle = 0
        while not self._stop.is_set():
            cycle += 1
            time.sleep(min(self.interval, 5.0))
            if self._stop.is_set():
                break
            if cycle % max(1, int(self.interval / 5.0)) == 0 or cycle == 1:
                probe = self.check(fast=True)
                entry = self._current
                if entry is not None:
                    entry.healthy = probe.ok
                    entry.latency_ms = probe.latency_ms or entry.latency_ms
                    self._write_state(probe.ok)
                if not probe.ok:
                    self.logger(f"! {probe.error or 'timeout'} — سوییچ به کانفیگ بعدی")
                    self._switches += 1
                    if entry is not None:
                        self._dead[entry.key] = time.time()
                    if not self.activate_next():
                        self._sleep(5)
                        continue
            if max_cycles and cycle >= max_cycles:
                break
        self._stop_proc()
        self._write_state(False)
        return 0

    def _sleep(self, seconds: float) -> None:
        self._stop.wait(seconds)

    def _install_signals(self) -> None:
        def handler(signum, frame):
            self.logger("\n→ در حال بستن پروکسی ...")
            self._stop.set()

        for sig in (signal.SIGINT, signal.SIGTERM):
            try:
                signal.signal(sig, handler)
            except (ValueError, OSError):
                pass

    def stop(self) -> None:
        self._stop.set()
        self._stop_proc()


def read_state(path: Optional[Path] = None) -> dict:
    path = path or paths.state_file()
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
