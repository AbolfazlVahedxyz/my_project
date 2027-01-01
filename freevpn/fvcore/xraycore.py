"""xray-core: locate, download (through mirrors) and configure."""
from __future__ import annotations

import json
import os
import platform
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path
from typing import List, Optional

from . import paths
from .httpx import request_follow
from .links import Config

REPO = "XTLS/Xray-core"
PINNED_TAGS = ("v26.12.22", "v26.11.9", "v26.10.31")

# Mirrors that proxy github.com release downloads; inside Iran the official
# host is usually unreachable, one of these normally is not.
_MIRROR_TEMPLATES = (
    "{url}",
    "https://ghproxy.net/{url}",
    "https://ghfast.top/{url}",
    "https://gh-proxy.com/{url}",
    "https://github.moeyy.xyz/{url}",
    "https://ghproxy.cc/{url}",
)


def asset_name() -> str:
    system = platform.system().lower()
    machine = (platform.machine() or "").lower()
    arm = machine in ("arm64", "aarch64")
    if system == "windows":
        return "Xray-windows-arm64-v8a.zip" if arm else "Xray-windows-64.zip"
    if system == "darwin":
        return "Xray-macos-arm64-v8a.zip" if arm else "Xray-macos-64.zip"
    if machine in ("armv7l", "armv6l", "armv8l"):
        return "Xray-linux-arm32-v7a.zip"
    if arm:
        return "Xray-linux-arm64-v8a.zip"
    if machine in ("i386", "i686", "x86"):
        return "Xray-linux-32.zip"
    return "Xray-linux-64.zip"


def binary_path() -> Optional[str]:
    """Return a usable xray binary path or None."""
    candidates: List[str] = []
    explicit = os.environ.get("FREEVPN_XRAY", "").strip()
    if explicit:
        candidates.append(explicit)
    candidates.append(str(paths.bin_dir() / paths.xray_name()))
    found = shutil.which("xray")
    if found:
        candidates.append(found)
    for cand in candidates:
        if cand and Path(cand).is_file() and os.access(cand, os.X_OK):
            return str(Path(cand))
    return None


def version(bin_path: str) -> str:
    try:
        out = subprocess.run([bin_path, "version"], capture_output=True,
                             text=True, timeout=20)
        first = (out.stdout or out.stderr or "").strip().splitlines()
        return first[0] if first else "unknown"
    except Exception:
        return "unknown"


def latest_tag(timeout: float = 15.0) -> Optional[str]:
    try:
        resp = request(f"https://api.github.com/repos/{REPO}/releases/latest",
                       timeout=timeout, max_bytes=65536,
                       headers={"Accept": "application/vnd.github+json"})
        if resp.status == 200:
            data = json.loads(resp.text)
            tag = data.get("tag_name")
            if tag:
                return str(tag)
    except Exception:
        pass
    return None


def _download_zip(tag: str, logger=print) -> Optional[Path]:
    asset = asset_name()
    official = f"https://github.com/{REPO}/releases/download/{tag}/{asset}"
    for template in _MIRROR_TEMPLATES:
        url = template.format(url=official)
        host = url.split("/")[2]
        try:
            logger(f"    trying {host} ...")
            resp = request_follow(url, timeout=120, max_bytes=80_000_000,
                                  headers={"Accept": "application/octet-stream"})
            if resp.status != 200 or not resp.body.startswith(b"PK"):
                raise RuntimeError(f"HTTP {resp.status}, {len(resp.body)} bytes")
            tmp = Path(tempfile.mkstemp(suffix=".zip")[1])
            tmp.write_bytes(resp.body)
            return tmp
        except Exception as exc:
            logger(f"    ✗ {host}: {str(exc)[:90]}")
    return None


# The npm registry is reachable from many networks where GitHub releases are
# not (and it is a different CDN stack, so it also survives github-only blocks).
_NPM_PACKAGES = {
    "linux-64": "prxgateway-xray-linux-x64",
    "linux-arm64": "prxgateway-xray-linux-arm64",
}


def _npm_fallback(logger=print) -> Optional[Path]:
    package = _NPM_PACKAGES.get(_asset_pattern())
    if not package:
        return None
    try:
        logger(f"    trying npm registry ({package}) ...")
        meta = request_follow(f"https://registry.npmjs.org/{package}/latest",
                              timeout=30, max_bytes=1_000_000)
        if meta.status != 200:
            raise RuntimeError(f"HTTP {meta.status}")
        tarball = json.loads(meta.text)["dist"]["tarball"]
        blob = request_follow(tarball, timeout=180, max_bytes=80_000_000)
        if blob.status != 200:
            raise RuntimeError(f"HTTP {blob.status}")
        import tarfile
        import io
        with tarfile.open(fileobj=io.BytesIO(blob.body), mode="r:gz") as tar:
            member = next((m for m in tar.getmembers()
                           if m.isfile() and Path(m.name).name == "xray"), None)
            if not member:
                raise RuntimeError("no xray binary in tarball")
            data = tar.extractfile(member).read()  # type: ignore[union-attr]
        tmp = Path(tempfile.mkstemp(suffix=".bin")[1])
        tmp.write_bytes(data)
        return tmp
    except Exception as exc:
        logger(f"    ✗ npm: {str(exc)[:90]}")
        return None


def _asset_pattern() -> str:
    """Short platform tag used for the npm fallback map."""
    system = platform.system().lower()
    machine = (platform.machine() or "").lower()
    if system != "linux":
        return f"{system}-{machine}"
    if machine in ("arm64", "aarch64"):
        return "linux-arm64"
    return "linux-64"


def download(logger=print, force: bool = False) -> Optional[str]:
    """Download xray-core into ``~/.freevpn/bin`` and return its path."""
    existing = binary_path()
    if existing and not force:
        return existing

    tags: List[str] = []
    latest = latest_tag()
    if latest:
        tags.append(latest)
    tags.extend(t for t in PINNED_TAGS if t not in tags)

    target = paths.bin_dir() / paths.xray_name()
    for tag in tags[:2]:
        logger(f"  xray-core {tag} ({asset_name()})")
        archive = _download_zip(tag, logger=logger)
        if not archive:
            continue
        try:
            with zipfile.ZipFile(archive) as zf:
                member = next((n for n in zf.namelist()
                               if Path(n).name in ("xray", "xray.exe")), None)
                if not member:
                    raise RuntimeError("zip has no xray binary")
                with zf.open(member) as src, open(target, "wb") as out:
                    shutil.copyfileobj(src, out)
        except Exception as exc:
            logger(f"    ✗ unzip failed: {exc}")
            continue
        finally:
            try:
                archive.unlink()
            except OSError:
                pass
        try:
            target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        except OSError:
            pass
        if validate_binary(str(target)):
            logger(f"  ✓ xray-core installed: {target} ({version(str(target))})")
            return str(target)

    # last resort: the npm registry mirror of the same binary
    staged = _npm_fallback(logger=logger)
    if staged:
        try:
            shutil.copyfile(staged, target)
            try:
                staged.unlink()
            except OSError:
                pass
            target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP
                         | stat.S_IXOTH)
            if validate_binary(str(target)):
                logger(f"  ✓ xray-core installed: {target} ({version(str(target))})")
                return str(target)
        except OSError as exc:
            logger(f"    ✗ could not install from npm: {exc}")

    logger("  ✗ could not install xray-core automatically")
    return None


def validate_binary(bin_path: str) -> bool:
    try:
        out = subprocess.run([bin_path, "version"], capture_output=True,
                             text=True, timeout=20)
        return out.returncode == 0
    except Exception:
        return False


# ---------------------------------------------------------------------- #
# configuration
# ---------------------------------------------------------------------- #
def build_client_config(cfg: Config, socks_port: int, http_port: int = 0,
                        loglevel: str = "warning") -> dict:
    """SOCKS + HTTP inbound, one proxy outbound, everything else direct."""
    from .v2ray_bridge import build_xray_config

    conf = build_xray_config(cfg, socks_port)
    conf.setdefault("log", {})["loglevel"] = loglevel
    if http_port:
        conf["inbounds"].append({
            "tag": "http-in",
            "listen": "127.0.0.1",
            "port": http_port,
            "protocol": "http",
            "settings": {"allowTransparent": False, "timeout": 300},
        })
    conf["outbounds"].append({"tag": "block", "protocol": "blackhole"})
    return conf


def write_config(conf: dict, directory: Optional[Path] = None) -> Path:
    directory = directory or paths.ensure(paths.home() / "run")
    path = directory / "client.json"
    path.write_text(json.dumps(conf, indent=2, ensure_ascii=False),
                    encoding="utf-8")
    return path


def test_config(bin_path: str, conf: dict) -> tuple:
    """Ask xray itself whether the config is valid. Returns (ok, message)."""
    with tempfile.TemporaryDirectory(prefix="freevpn-test-") as tmp:
        path = Path(tmp) / "c.json"
        path.write_text(json.dumps(conf), encoding="utf-8")
        try:
            out = subprocess.run([bin_path, "run", "-test", "-c", str(path)],
                                 capture_output=True, text=True, timeout=25)
        except Exception as exc:
            return False, str(exc)[:200]
        message = ((out.stdout or "") + (out.stderr or "")).strip()
        return out.returncode == 0, message[:400]


def free_port() -> int:
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def wait_port(port: int, timeout: float = 10.0) -> bool:
    import socket as _socket
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with _socket.create_connection(("127.0.0.1", port), timeout=0.4):
                return True
        except OSError:
            time.sleep(0.08)
    return False


def popen(bin_path: str, config_path: Path):
    """Start xray with its log going to ~/.freevpn/xray.log.

    Using a file (instead of a pipe nobody drains) means a long running proxy
    can never block on a full pipe buffer, and the log is available when
    something goes wrong.
    """
    kwargs = {}
    if paths.is_windows():
        kwargs["creationflags"] = 0x08000000  # CREATE_NO_WINDOW
    paths.ensure(paths.home())
    handle = open(paths.home() / "xray.log", "ab", buffering=0)
    try:
        proc = subprocess.Popen([bin_path, "run", "-c", str(config_path)],
                                stdout=subprocess.DEVNULL, stderr=handle,
                                **kwargs)
    except Exception:
        handle.close()
        raise
    proc.freevpn_log = handle  # type: ignore[attr-defined]
    return proc


def terminate(proc, timeout: float = 4.0) -> None:
    """Stop an xray process started by :func:`popen` and close its log."""
    if proc is None:
        return
    try:
        if proc.poll() is None:
            proc.terminate()
        proc.wait(timeout=timeout)
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass
    handle = getattr(proc, "freevpn_log", None)
    if handle is not None:
        try:
            handle.close()
        except Exception:
            pass


def python_exe() -> str:
    return sys.executable or "python3"
