"""Fetch, parse, de-duplicate and rank configs."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence

from . import net, sources as sources_mod
from .links import (Config, MtProxy, parse_mtproto, parse_subscription,
                    plausible, protocol_rank)


@dataclass
class Entry:
    """A config plus everything we learned about it while collecting."""

    config: Config
    sources: List[str] = field(default_factory=list)
    iran: bool = False
    priority: int = 99
    latency_ms: Optional[float] = None
    exit_country: str = ""
    exit_ip: str = ""
    healthy: Optional[bool] = None       # None = not tested yet
    error: str = ""

    @property
    def key(self) -> str:
        return self.config.key

    @property
    def name(self) -> str:
        return self.config.display_name

    def score(self) -> tuple:
        """Sort key: best first."""
        healthy = 0 if self.healthy else 1
        latency = self.latency_ms if self.latency_ms is not None else 99999
        return (healthy, 0 if self.iran else 1, protocol_rank(self.config),
                -len(self.sources), latency, self.priority)

    def as_dict(self) -> dict:
        row = self.config.to_dict()
        row.update({
            "sources": list(self.sources),
            "iran": self.iran,
            "priority": self.priority,
            "healthy": self.healthy,
            "latency_ms": round(self.latency_ms, 1) if self.latency_ms else None,
            "exit_country": self.exit_country,
            "exit_ip": self.exit_ip,
            "error": self.error,
        })
        return row


@dataclass
class SourceStat:
    id: str
    ok: bool
    configs: int = 0
    bytes: int = 0
    ms: int = 0
    via: str = ""
    error: str = ""


@dataclass
class Collection:
    entries: List[Entry]
    mtproxies: List[MtProxy]
    stats: List[SourceStat]
    started_at: float = field(default_factory=time.time)

    @property
    def ok_sources(self) -> int:
        return sum(1 for s in self.stats if s.ok)

    def top(self, limit: int = 0) -> List[Entry]:
        entries = sorted(self.entries, key=lambda e: e.score())
        return entries[:limit] if limit else entries


def collect(source_list: Sequence[sources_mod.Source],
            ttl: int = net.DEFAULT_TTL,
            max_bytes_override: int = 0,
            use_cache: bool = True,
            logger=print) -> Collection:
    """Fetch every source, parse, de-duplicate."""
    merged: Dict[str, Entry] = {}
    mtproxies: List[MtProxy] = []
    stats: List[SourceStat] = []

    for src in source_list:
        started = time.time()
        limit = max_bytes_override or src.max_bytes
        try:
            fetched = net.fetch_repo_file(src.repo, src.path, ref=src.ref,
                                          max_bytes=limit, ttl=ttl,
                                          use_cache=use_cache,
                                          logger=None)
        except Exception as exc:
            stats.append(SourceStat(src.id, False, error=str(exc)[:160]))
            logger(f"  ✗ {src.id:22s} {str(exc)[:70]}")
            continue

        ms = int((time.time() - started) * 1000)
        if src.kind == "mtproto":
            found = parse_mtproto(fetched.text)
            mtproxies.extend(found)
            stats.append(SourceStat(src.id, True, configs=len(found),
                                    bytes=fetched.bytes, ms=ms,
                                    via=fetched.url.split("/")[2]))
            logger(f"  ✓ {src.id:22s} {len(found):5d} MTProto  {ms:5d}ms  {fetched.url.split('/')[2]}")
            continue

        parsed = parse_subscription(fetched.text, source=src.id)
        good = [c for c in parsed if plausible(c)]
        new = 0
        for cfg in good:
            entry = merged.get(cfg.key)
            if entry is None:
                merged[cfg.key] = Entry(config=cfg, sources=[src.id],
                                        iran=src.iran, priority=src.priority)
                new += 1
            else:
                if src.id not in entry.sources:
                    entry.sources.append(src.id)
                entry.iran = entry.iran or src.iran
                entry.priority = min(entry.priority, src.priority)
        stats.append(SourceStat(src.id, True, configs=len(good),
                                bytes=fetched.bytes, ms=ms,
                                via=fetched.url.split("/")[2]))
        logger(f"  ✓ {src.id:22s} {len(good):5d} valid ({new:4d} new) "
               f"{ms:5d}ms  {fetched.url.split('/')[2]}")

    # de-duplicate Telegram proxies by secret, prefer the ones published
    # alongside Iran-tested config lists (they come first in source order)
    unique_mt: List[MtProxy] = []
    seen = set()
    for proxy in mtproxies:
        key = proxy.secret.lower()
        if key in seen:
            continue
        seen.add(key)
        unique_mt.append(proxy)

    return Collection(entries=list(merged.values()), mtproxies=unique_mt,
                      stats=stats)


def pick_candidates(collection: Collection, limit: int = 60) -> List[Entry]:
    """Which entries to live-test: most promising first."""
    ordered = sorted(collection.entries, key=lambda e: e.score())
    return ordered[:limit] if limit and limit > 0 else ordered
