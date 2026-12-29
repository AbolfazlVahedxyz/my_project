"""Live probing: does this config actually give me the internet?

A config is *healthy* only when a real HTTPS request through it returns a
successful status.  A TCP connect or a TLS handshake is not enough: many
blackholed Iranian configs complete the handshake and then silently drop
traffic (that is what the DPI boxes are good at).
"""
from __future__ import annotations

import re
import statistics
import time
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from . import xraycore
from .httpx import HttpError, request
from .links import Config

# 204 endpoints are tiny and served by every CDN, they are the least likely
# thing to be blocked individually.
TEST_URLS: Tuple[str, ...] = (
    "https://www.gstatic.com/generate_204",
    "https://cp.cloudflare.com/generate_204",
    "https://www.google.com/generate_204",
    "https://connectivitycheck.gstatic.com/generate_204",
)

# Where we ask "what is my exit IP / country" — Cloudflare answers with a tiny
# plain-text trace and works over plain HTTP (less DPI friction).
TRACE_URLS: Tuple[str, ...] = (
    "http://1.1.1.1/cdn-cgi/trace",
    "https://www.cloudflare.com/cdn-cgi/trace",
    "http://cp.cloudflare.com/cdn-cgi/trace",
)

_TRACE_RE = re.compile(r"^(ip|loc)=(.+)$", re.M)


@dataclass
class Probe:
    ok: bool
    latency_ms: Optional[float] = None
    exit_ip: str = ""
    exit_country: str = ""
    url: str = ""
    attempts: int = 0
    error: str = ""

    def as_dict(self) -> dict:
        return {"ok": self.ok, "latency_ms": self.latency_ms,
                "exit_ip": self.exit_ip, "exit_country": self.exit_country,
                "url": self.url, "attempts": self.attempts, "error": self.error}


def _trace(proxy: Optional[Tuple[str, int]], timeout: float,
           insecure: bool) -> Tuple[str, str]:
    for url in TRACE_URLS:
        try:
            resp = request(url, proxy=proxy, timeout=timeout, insecure=insecure,
                           max_bytes=4096)
            if resp.status != 200:
                continue
            found = dict(_TRACE_RE.findall(resp.text))
            ip = found.get("ip", "").strip()
            loc = found.get("loc", "").strip()
            if ip:
                return ip, loc.upper()
        except (HttpError, OSError):
            continue
    return "", ""


def probe_proxy(proxy: Tuple[str, int], timeout: float = 10.0,
                attempts: int = 2, urls: Sequence[str] = TEST_URLS,
                trace: bool = True, insecure: bool = False) -> Probe:
    """Probe an already running HTTP proxy (``127.0.0.1:port``)."""
    samples: List[float] = []
    last_error = ""
    used_url = ""
    for _ in range(max(1, attempts)):
        for url in urls:
            try:
                resp = request(url, proxy=proxy, timeout=timeout,
                               insecure=insecure, max_bytes=8192)
                if resp.ok:
                    samples.append(resp.elapsed_ms)
                    used_url = url
                    break
                last_error = f"HTTP {resp.status}"
            except (HttpError, OSError) as exc:
                last_error = str(exc)[:160]
        if samples:
            break

    if not samples:
        return Probe(ok=False, error=last_error or "no response",
                     attempts=attempts, url=used_url)

    ip, country = _trace(proxy, timeout, insecure) if trace else ("", "")
    return Probe(ok=True, latency_ms=statistics.median(samples),
                 exit_ip=ip, exit_country=country, url=used_url,
                 attempts=attempts)


def probe_config(bin_path: str, cfg: Config, timeout: float = 10.0,
                 attempts: int = 2, urls: Sequence[str] = TEST_URLS,
                 trace: bool = True, insecure: bool = False,
                 loglevel: str = "warning") -> Probe:
    """Start xray for one config, probe it, tear it down."""
    socks_port = xraycore.free_port()
    http_port = xraycore.free_port()
    conf = xraycore.build_client_config(cfg, socks_port, http_port,
                                        loglevel=loglevel)
    workdir = xraycore.paths.ensure(xraycore.paths.home() / "run")
    config_path = workdir / "probe.json"
    config_path.write_text(__import__("json").dumps(conf, indent=2), encoding="utf-8")

    proc = xraycore.popen(bin_path, config_path)
    try:
        if not xraycore.wait_port(http_port, timeout=8.0):
            return Probe(ok=False, error="xray did not start", attempts=0)
        return probe_proxy((("127.0.0.1"), http_port), timeout=timeout,
                           attempts=attempts, urls=urls, trace=trace,
                           insecure=insecure)
    finally:
        xraycore.terminate(proc)


def probe_many(bin_path: str, configs: Sequence[Config], timeout: float = 10.0,
               attempts: int = 2, urls: Sequence[str] = TEST_URLS,
               logger=None, progress=None) -> List[Probe]:
    results: List[Probe] = []
    total = len(configs)
    for index, cfg in enumerate(configs, 1):
        started = time.time()
        try:
            probe = probe_config(bin_path, cfg, timeout=timeout,
                                 attempts=attempts, urls=urls)
        except Exception as exc:  # never let one bad config kill the sweep
            probe = Probe(ok=False, error=str(exc)[:160])
        results.append(probe)
        if progress:
            progress(index, total)
        if logger:
            mark = "✓" if probe.ok else "✗"
            ping = f"{probe.latency_ms:.0f}ms" if probe.latency_ms else "-"
            extra = f"{probe.exit_country} {probe.exit_ip}".strip()
            logger(f"  {mark} [{index}/{total}] {cfg.protocol:9s} "
                   f"{cfg.address}:{cfg.port} {ping} {extra} "
                   f"{'' if probe.ok else probe.error}"
                   f"  ({(time.time() - started):.1f}s)")
    return results
