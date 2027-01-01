"""Mirror-aware downloader.

Inside Iran ``raw.githubusercontent.com`` is blocked most of the time, so every
file is tried through a chain of mirrors until one answers:

    1. raw.githubusercontent.com   (correct, fast, usually blocked in IR)
    2. cdn.jsdelivr.net/gh         (free CDN, sometimes reachable)
    3. raw.gitmirror.com           (community mirror)
    4. ghproxy.net / gh-proxy.com  (community mirrors, usually reachable in IR)
    5. api.github.com/contents     (base64 JSON, slow but a solid last resort)

The GitHub token (``GITHUB_TOKEN`` / ``GH_TOKEN``) is used when present so the
API path is not rate limited.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Tuple

from . import paths
from .httpx import HttpError, Response, request, request_follow

DEFAULT_TTL = 900          # seconds a cached source file stays valid
API = "https://api.github.com"


@dataclass
class FetchResult:
    text: str
    url: str
    cached: bool = False
    bytes: int = 0


class FetchError(RuntimeError):
    pass


def token() -> str:
    return (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
            or os.environ.get("FREEVPN_GITHUB_TOKEN") or "").strip()


def _cache_path(repo: str, path: str, ref: str) -> Path:
    digest = hashlib.sha256(f"{repo}/{ref}/{path}".encode()).hexdigest()[:16]
    safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in f"{repo}_{path}")[-60:]
    return paths.cache_dir() / f"{safe}_{digest}.txt"


def mirror_urls(repo: str, path: str, ref: str) -> List[str]:
    """Candidate URLs, best (and least blocked) first."""
    raw = f"https://raw.githubusercontent.com/{repo}/{ref}/{path}"
    return [
        raw,
        f"https://cdn.jsdelivr.net/gh/{repo}@{ref}/{path}",
        f"https://raw.gitmirror.com/{repo}/{ref}/{path}",
        f"https://ghproxy.net/{raw}",
        f"https://gh-proxy.com/{raw}",
        f"https://github.moeyy.xyz/{raw}",
    ]


def _cache_valid(path: Path, ttl: int) -> bool:
    try:
        return path.is_file() and (time.time() - path.stat().st_mtime) < ttl
    except OSError:
        return False


def _decode(raw: bytes) -> str:
    for enc in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "replace")


def http_text(url: str, timeout: float = 25.0, max_bytes: int = 6_000_000,
              insecure: bool = False) -> str:
    resp: Response = request_follow(url, timeout=timeout, max_bytes=max_bytes,
                                    insecure=insecure)
    if resp.status != 200:
        raise FetchError(f"HTTP {resp.status} for {url}")
    return _decode(resp.body)


def github_contents(repo: str, path: str, ref: str, timeout: float = 25.0,
                    max_bytes: int = 6_000_000, insecure: bool = False) -> str:
    """Read one file through the official contents API (JSON + base64)."""
    url = f"{API}/repos/{repo}/contents/{path}?ref={ref}"
    headers = {"Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28"}
    if token():
        headers["Authorization"] = f"Bearer {token()}"
    resp = request(url, timeout=timeout, max_bytes=max_bytes * 2,
                   insecure=insecure, headers=headers)
    if resp.status != 200:
        raise FetchError(f"contents API HTTP {resp.status} for {repo}/{path}")
    try:
        payload = json.loads(resp.text)
    except json.JSONDecodeError as exc:
        raise FetchError(f"bad JSON from contents API: {exc}")
    if isinstance(payload, list):
        raise FetchError(f"{repo}/{path} is a directory")
    if payload.get("size", 0) > max_bytes:
        raise FetchError(f"{repo}/{path} is too large ({payload.get('size')} bytes)")
    content = payload.get("content") or ""
    if content.strip():
        try:
            return _decode(base64.b64decode(content))
        except Exception as exc:
            raise FetchError(f"cannot decode contents API payload: {exc}")

    # Files larger than ~1 MB come back with an empty "content" field; ask for
    # the raw media type instead of the JSON wrapper.
    raw_headers = dict(headers)
    raw_headers["Accept"] = "application/vnd.github.raw"
    raw = request(url, timeout=timeout, max_bytes=max_bytes,
                  insecure=insecure, headers=raw_headers)
    if raw.status != 200:
        raise FetchError(f"raw contents HTTP {raw.status} for {repo}/{path}")
    return _decode(raw.body)


def fetch_repo_file(repo: str, path: str, ref: str = "main",
                    max_bytes: int = 6_000_000, ttl: int = DEFAULT_TTL,
                    timeout: float = 25.0, insecure: bool = False,
                    use_cache: bool = True,
                    logger=None) -> FetchResult:
    """Fetch a repository file, trying the mirror chain and the disk cache."""
    cache = _cache_path(repo, path, ref)
    if use_cache and _cache_valid(cache, ttl):
        try:
            text = cache.read_text(encoding="utf-8", errors="replace")
            if text.strip():
                return FetchResult(text=text, url=f"cache://{cache.name}",
                                   cached=True, bytes=len(text))
        except OSError:
            pass

    errors = []
    for url in mirror_urls(repo, path, ref):
        try:
            text = http_text(url, timeout=timeout, max_bytes=max_bytes,
                             insecure=insecure)
            if not text.strip():
                raise FetchError("empty body")
            if use_cache:
                try:
                    cache.write_text(text, encoding="utf-8")
                except OSError:
                    pass
            return FetchResult(text=text, url=url, cached=False, bytes=len(text))
        except (FetchError, HttpError, OSError) as exc:
            errors.append(f"{url.split('/')[2]}: {exc}")
            if logger:
                logger(f"    · {url.split('/')[2]} -> {exc}")

    try:
        text = github_contents(repo, path, ref, timeout=timeout,
                               max_bytes=max_bytes, insecure=insecure)
        if use_cache:
            try:
                cache.write_text(text, encoding="utf-8")
            except OSError:
                pass
        return FetchResult(text=text, url=f"{API}:contents", cached=False,
                           bytes=len(text))
    except (FetchError, HttpError, OSError) as exc:
        errors.append(f"api: {exc}")

    raise FetchError("all mirrors failed: " + " | ".join(errors[-3:]))


def probe_hosts(hosts: Iterable[Tuple[str, str]], timeout: float = 6.0) -> List[Tuple[str, bool, str]]:
    """Check reachability of ``[(label, url), ...]`` — used by ``doctor``."""
    out = []
    for label, url in hosts:
        try:
            resp = request(url, timeout=timeout, max_bytes=2048)
            out.append((label, resp.ok, f"HTTP {resp.status} in {resp.elapsed_ms:.0f} ms"))
        except Exception as exc:
            out.append((label, False, str(exc)[:90]))
    return out
