"""
Collect V2Ray share links from the registered sources.

Supported source kinds:
    github_contents : a file inside a GitHub repository (via the contents API,
                      with a raw.githubusercontent.com fallback)
    http            : any web page / raw subscription URL
    github_search   : search GitHub for fresh config repositories and pull the
                      most promising files out of them

Results are de-duplicated by :attr:`Config.key`, keeping the first occurrence
(sources are processed in ``priority`` order, so Iran-tested sources win).
"""
from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

import requests

from parser import Config, parse_share_link, parse_subscription

USER_AGENT = "Mozilla/5.0 (compatible; v2ray-config-agent/1.0)"


@dataclass
class Source:
    id: str
    label: str
    kind: str = "github_contents"      # github_contents | http | github_search
    repo: str = ""
    path: str = ""
    branch: str = "main"
    url: str = ""
    query: str = ""
    max_repos: int = 5
    max_files_per_repo: int = 6
    iran_verified: bool = False
    fast: bool = False                   # source only publishes low-latency configs
    priority: int = 100
    enabled: bool = True
    timeout: int = 30
    extra: dict = field(default_factory=dict)


# ---------------------------------------------------------------------- #
# low level fetching
# ---------------------------------------------------------------------- #
def _gh_token() -> str:
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""


def _headers(token: str = "", raw: bool = False) -> dict:
    h = {"User-Agent": USER_AGENT}
    if raw:
        h["Accept"] = "application/vnd.github.raw"
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _ca_verify():
    """CA bundle for requests.

    Some sandboxes / corporate networks intercept TLS with a custom certificate
    that is present in the system bundle but not in certifi's.  Preferring the
    system bundle when it exists keeps the agent working in both worlds.
    """
    env = os.environ.get("REQUESTS_CA_BUNDLE") or os.environ.get("CURL_CA_BUNDLE")
    if env:
        return env
    system_bundle = "/etc/ssl/certs/ca-certificates.crt"
    if os.path.exists(system_bundle):
        return system_bundle
    return True


def _get(url: str, headers: dict, params: Optional[dict] = None,
         timeout: int = 30, retries: int = 2) -> requests.Response:
    last_exc: Optional[Exception] = None
    for attempt in range(retries + 1):
        try:
            r = requests.get(url, headers=headers, params=params, timeout=timeout,
                             verify=_ca_verify())
            if r.status_code == 403 and "rate limit" in r.text.lower():
                raise RuntimeError(f"GitHub API rate limit reached for {url}")
            r.raise_for_status()
            return r
        except requests.RequestException as exc:  # pragma: no cover - network
            last_exc = exc
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET failed: {url} ({last_exc})")


def _fetch_github_contents(repo: str, path: str, branch: str = "main",
                           token: str = "", timeout: int = 30) -> str:
    """Fetch a file from a GitHub repo, preferring raw content."""
    params = {"ref": branch} if branch else None
    url = f"https://api.github.com/repos/{repo}/contents/{path}"
    try:
        r = _get(url, _headers(token, raw=True), params=params, timeout=timeout)
        return r.text
    except Exception:
        # fallback to raw.githubusercontent.com
        raw_url = f"https://raw.githubusercontent.com/{repo}/{branch}/{path}"
        r = _get(raw_url, {"User-Agent": USER_AGENT}, timeout=timeout)
        return r.text


def _fetch_http(url: str, timeout: int = 30) -> str:
    r = _get(url, {"User-Agent": USER_AGENT}, timeout=timeout)
    return r.text


def _fetch_github_search(query: str, max_repos: int = 5, max_files: int = 6,
                         token: str = "", timeout: int = 30,
                         logger: Callable = print) -> list[tuple[str, str]]:
    """Search GitHub for fresh config repositories and pull candidate files."""
    out: list[tuple[str, str]] = []
    search_url = "https://api.github.com/search/repositories"
    params = {"q": query, "sort": "updated", "order": "desc", "per_page": max_repos}
    try:
        r = _get(search_url, _headers(token), params=params, timeout=timeout)
        items = r.json().get("items", [])
    except Exception as exc:
        logger(f"  ! github search failed: {exc}")
        return out

    candidate_re = re.compile(r"\.(txt|json|md|yaml|yml|conf|sub)$", re.I)
    for repo_meta in items:
        full_name = repo_meta.get("full_name", "")
        branch = repo_meta.get("default_branch", "main")
        if not full_name:
            continue
        try:
            tree_url = f"https://api.github.com/repos/{full_name}/git/trees/{branch}"
            tr = _get(tree_url, _headers(token), params={"recursive": "1"}, timeout=timeout)
            tree = tr.json().get("tree", [])
        except Exception:
            continue
        blobs = [t for t in tree
                 if t.get("type") == "blob" and candidate_re.search(t.get("path", ""))
                 and t.get("size", 0) and t.get("size", 0) < 3_000_000]
        # prefer files that look like config lists
        blobs.sort(key=lambda t: (0 if re.search(r"config|sub|server|v2ray|vless|vmess|proxy|free", t.get("path", ""), re.I) else 1,
                                  t.get("size", 0)))
        for blob in blobs[:max_files]:
            path = blob["path"]
            try:
                text = _fetch_github_contents(full_name, path, branch, token, timeout)
            except Exception:
                continue
            if "://" in text:
                out.append((text, f"{full_name}/{path}"))
    return out


# ---------------------------------------------------------------------- #
# caching
# ---------------------------------------------------------------------- #
def _cache_path(cache_dir: Path, source_id: str, suffix: str = "") -> Path:
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", source_id)
    return cache_dir / f"{safe}{suffix}.txt"


def _cache_valid(path: Path, max_age: int) -> bool:
    return path.exists() and (time.time() - path.stat().st_mtime) < max_age


def fetch_source_texts(src: Source, token: str = "", cache_dir: Optional[Path] = None,
                       max_age: int = 1800,
                       logger: Callable = print) -> list[tuple[str, str]]:
    """Return a list of ``(text, origin_label)`` for a source, using cache."""
    texts: list[tuple[str, str]] = []

    if cache_dir is not None and _cache_valid(_cache_path(cache_dir, src.id), max_age):
        cached = _cache_path(cache_dir, src.id)
        try:
            texts.append((cached.read_text(encoding="utf-8", errors="ignore"), f"{src.id} (cache)"))
            return texts
        except OSError:
            pass

    if src.kind == "github_contents":
        text = _fetch_github_contents(src.repo, src.path, src.branch, token, src.timeout)
        texts.append((text, src.id))

    elif src.kind == "http":
        text = _fetch_http(src.url, src.timeout)
        texts.append((text, src.id))

    elif src.kind == "github_search":
        texts.extend(_fetch_github_search(
            src.query, src.max_repos, src.max_files_per_repo, token, src.timeout, logger))

    else:
        raise ValueError(f"unknown source kind: {src.kind}")

    if cache_dir is not None:
        cache_dir.mkdir(parents=True, exist_ok=True)
        try:
            _cache_path(cache_dir, src.id).write_text(
                "\n".join(t for t, _ in texts), encoding="utf-8")
        except OSError:
            pass
    return texts


# ---------------------------------------------------------------------- #
# public API
# ---------------------------------------------------------------------- #
def collect(sources: list[Source], token: str = "",
            cache_dir: Optional[Path] = None, max_age: int = 1800,
            logger: Callable = print) -> tuple[list[Config], list[dict]]:
    """Collect, parse and de-duplicate configs from all enabled sources."""
    configs: list[Config] = []
    seen: dict[str, Config] = {}
    stats: list[dict] = []

    for src in sorted(sources, key=lambda s: s.priority):
        if not src.enabled:
            continue
        try:
            texts = fetch_source_texts(src, token, cache_dir, max_age, logger)
        except Exception as exc:
            logger(f"  ! source {src.id} failed: {exc}")
            stats.append({"source": src.id, "added": 0, "error": str(exc)})
            continue

        added = 0
        for text, origin in texts:
            for cfg in parse_subscription(text, source=src.id):
                existing = seen.get(cfg.key)
                if existing is not None:
                    # the same config published by another source -> confidence up
                    sources_seen = existing.extra.setdefault("sources", [existing.source])
                    if src.id not in sources_seen:
                        sources_seen.append(src.id)
                    continue
                cfg.extra.setdefault("sources", [src.id])
                seen[cfg.key] = cfg
                configs.append(cfg)
                added += 1
        stats.append({"source": src.id, "label": src.label, "added": added,
                      "iran_verified": src.iran_verified, "fast": src.fast,
                      "priority": src.priority})
        logger(f"  + {src.id}: {added} new configs")
    return configs, stats
