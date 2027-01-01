"""
Live connectivity tester based on the official Xray-core engine.

For every normalized config the tester:

1. builds a real ``xray run`` configuration (SOCKS inbound + the proxy outbound),
2. starts ``xray`` on a random local port,
3. sends an HTTP request through the SOCKS proxy to a 204 endpoint
   (``https://www.gstatic.com/generate_204`` by default),
4. measures the total round trip time (the "ping"),
5. kills the engine and records the result.

If xray-core is not installed it can download the official binary from the
GitHub releases (needs internet access), or fall back to a plain TCP connect
probe (clearly marked as unverified).
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import socket
import stat
import subprocess
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

try:  # imported lazily-friendly: FreeVPN re-uses the config builder without
    import requests  # type: ignore  # noqa: F401
except Exception:  # pragma: no cover - only needed for downloads
    requests = None  # type: ignore

from parser import Config

DEFAULT_TEST_URL = "https://www.gstatic.com/generate_204"
BACKUP_TEST_URL = "https://cp.cloudflare.com/generate_204"
XRAY_REPO = "XTLS/Xray-core"


@dataclass
class TestResult:
    ok: bool
    latency_ms: Optional[float] = None
    error: str = ""
    method: str = "xray"
    attempts: int = 0
    url: str = ""

    def as_dict(self) -> dict:
        return {"ok": self.ok, "latency_ms": self.latency_ms, "error": self.error,
                "method": self.method, "attempts": self.attempts, "url": self.url}


# ---------------------------------------------------------------------- #
# locating / installing xray-core
# ---------------------------------------------------------------------- #
def find_xray(explicit: str = "") -> Optional[str]:
    """Return the path of an xray binary, or None."""
    candidates: list[str] = []
    if explicit:
        candidates.append(explicit)
    env = os.environ.get("XRAY_BIN")
    if env:
        candidates.append(env)
    candidates.append(str(Path(__file__).resolve().parent / "bin" / "xray"))
    candidates.append(str(Path.home() / ".v2ray-agent" / "xray"))
    found = shutil.which("xray")
    if found:
        candidates.append(found)
    for cand in candidates:
        if cand and Path(cand).is_file() and os.access(cand, os.X_OK):
            return str(Path(cand))
    return None


def _asset_pattern() -> str:
    system = platform.system().lower()
    machine = platform.machine().lower()
    if system == "windows":
        return "windows-64" if machine in ("amd64", "x86_64") else "windows-32"
    if system == "darwin":
        return "darwin-arm64" if machine in ("arm64", "aarch64") else "darwin-64"
    # linux and friends
    if machine in ("arm64", "aarch64"):
        return "linux-arm64"
    if machine in ("armv7l", "armv6l"):
        return "linux-arm32"
    if machine in ("i386", "i686", "x86"):
        return "linux-32"
    return "linux-64"


def download_xray(dest_dir: Optional[str] = None,
                  logger=print) -> Optional[str]:
    """Download and unpack the official xray-core binary. Returns its path."""
    global requests
    if requests is None:  # pragma: no cover
        try:
            import requests as _requests
            requests = _requests
        except Exception as exc:
            logger(f"  ! the 'requests' package is required for downloads: {exc}")
            return None
    dest = Path(dest_dir) if dest_dir else Path(__file__).resolve().parent / "bin"
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / ("xray.exe" if platform.system().lower() == "windows" else "xray")

    api = f"https://api.github.com/repos/{XRAY_REPO}/releases/latest"
    headers = {"User-Agent": "v2ray-config-agent/1.0"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if token:
        headers["Authorization"] = f"Bearer {token}"

    pattern = _asset_pattern()
    download_urls: list[str] = []

    try:
        r = requests.get(api, timeout=30, headers=headers)
        r.raise_for_status()
        release = r.json()
        for item in release.get("assets", []):
            name = item.get("name", "")
            if name.endswith(".zip") and pattern in name:
                download_urls.append(item["browser_download_url"])
                break
        if not download_urls:
            logger(f"  ! no release asset matching {pattern!r}")
    except Exception as exc:
        logger(f"  ! could not read xray release info: {exc}")

    if not download_urls:
        for tag in ("v26.12.22", "v25.9.11", "v25.3.6"):
            download_urls.append(
                f"https://github.com/{XRAY_REPO}/releases/download/{tag}/Xray-{pattern}.zip")

    if not download_urls:
        return None

    for url in download_urls:
        logger(f"  downloading {url.rsplit('/', 1)[-1]}")
        tmp_path = ""
        try:
            for attempt in range(3):
                try:
                    with requests.get(url, stream=True, timeout=180,
                                      headers={"User-Agent": "v2ray-config-agent/1.0",
                                               "Accept": "application/octet-stream"}) as r:
                        r.raise_for_status()
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp:
                            for chunk in r.iter_content(chunk_size=1 << 20):
                                tmp.write(chunk)
                            tmp_path = tmp.name
                    break
                except Exception as exc:
                    logger(f"  ! download attempt {attempt + 1} failed: {exc}")
                    time.sleep(3 * (attempt + 1))
                    if attempt == 2:
                        raise
            if not tmp_path:
                continue
            with zipfile.ZipFile(tmp_path) as zf:
                for member in zf.namelist():
                    if Path(member).name in ("xray", "xray.exe"):
                        with zf.open(member) as src, open(target, "wb") as out:
                            shutil.copyfileobj(out, src)
                        break
            os.unlink(tmp_path)
        except Exception as exc:
            logger(f"  ! download failed: {exc}")
            continue

        try:
            target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        except OSError:
            pass
        logger(f"  xray-core installed at {target}")
        return str(target)

    return None


# ---------------------------------------------------------------------- #
# xray configuration generation
# ---------------------------------------------------------------------- #
def _stream_settings(cfg: Config) -> dict:
    net = (cfg.network or "tcp").lower()
    security = (cfg.security or "none").lower()
    stream: dict = {"network": net}

    if security == "reality":
        reality: dict = {"publicKey": cfg.pbk or "", "fingerprint": cfg.fp or "chrome"}
        if cfg.sid:
            reality["shortId"] = cfg.sid
        if cfg.spx:
            reality["spiderX"] = cfg.spx
        if cfg.sni:
            reality["serverName"] = cfg.sni
        stream["security"] = "reality"
        stream["realitySettings"] = reality
    elif security == "tls":
        tls: dict = {}
        if cfg.sni:
            tls["serverName"] = cfg.sni
        if cfg.fp:
            tls["fingerprint"] = cfg.fp
        if cfg.alpn:
            tls["alpn"] = [a.strip() for a in cfg.alpn.split(",") if a.strip()]
        tls["allowInsecure"] = False
        stream["security"] = "tls"
        stream["tlsSettings"] = tls
    else:
        stream["security"] = "none"

    if net == "ws":
        ws: dict = {"path": cfg.path or "/"}
        if cfg.host:
            ws["headers"] = {"Host": cfg.host}
        stream["wsSettings"] = ws
    elif net in ("grpc",):
        grpc: dict = {}
        if cfg.service_name:
            grpc["serviceName"] = cfg.service_name
        stream["grpcSettings"] = grpc
    elif net in ("h2", "http"):
        http: dict = {}
        if cfg.host:
            http["host"] = [h.strip() for h in cfg.host.split(",") if h.strip()]
        if cfg.path:
            http["path"] = cfg.path
        stream["httpSettings"] = http
    elif net == "xhttp":
        xhttp: dict = {}
        if cfg.path:
            xhttp["path"] = cfg.path
        if cfg.mode:
            xhttp["mode"] = cfg.mode
        stream["xhttpSettings"] = xhttp
    elif net == "quic":
        quic: dict = {}
        if cfg.host:
            quic["security"] = cfg.host
        if cfg.path:
            quic["key"] = cfg.path
        stream["quicSettings"] = quic
    elif net == "tcp" and (cfg.header_type or "").lower() == "http":
        stream["tcpSettings"] = {
            "header": {
                "type": "http",
                "request": {
                    "version": "1.1",
                    "method": "GET",
                    "path": [cfg.path or "/"],
                    "headers": {"Host": [cfg.host] if cfg.host else []},
                },
            }
        }
    return stream


_SS_SHAPE: str | None = None


def ss_outbound_shape(bin_path: str = "") -> str:
    """xray's shadowsocks outbound schema changed over versions:

      <= 25.x : the flat form is rejected, ``settings.servers[]`` is required
      >= 26.x : ``settings.servers`` was *removed*, the flat form is required

    Guessing wrong makes every ss config fail to start, so ask the binary itself
    once (``xray run -test``) and cache the answer.
    """
    global _SS_SHAPE
    if _SS_SHAPE:
        return _SS_SHAPE
    env = os.environ.get("SS_SHAPE", "")
    if env in ("flat", "servers"):
        _SS_SHAPE = env
        return _SS_SHAPE

    binary = bin_path or find_xray(os.environ.get("XRAY_BIN", "")) or ""
    if not binary:
        _SS_SHAPE = "flat"
        return _SS_SHAPE

    base = {"address": "127.0.0.1", "port": 8388,
            "method": "chacha20-ietf-poly1305", "password": "test-password"}
    for shape in ("flat", "servers"):
        settings = dict(base) if shape == "flat" else {"servers": [base]}
        cfg = {
            "log": {"loglevel": "warning"},
            "inbounds": [{"listen": "127.0.0.1", "port": 10809,
                          "protocol": "socks", "settings": {"auth": "noauth"}}],
            "outbounds": [{"tag": "proxy", "protocol": "shadowsocks",
                           "settings": settings},
                          {"protocol": "freedom", "tag": "direct"}],
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(cfg, fh)
            path = fh.name
        try:
            rc = subprocess.run([binary, "run", "-test", "-c", path],
                                capture_output=True).returncode
        finally:
            Path(path).unlink(missing_ok=True)
        if rc == 0:
            _SS_SHAPE = shape
            return _SS_SHAPE
    _SS_SHAPE = "flat"
    return _SS_SHAPE


def _outbound(cfg: Config) -> dict:
    stream = _stream_settings(cfg)
    address, port = cfg.address, int(cfg.port)

    if cfg.protocol == "vmess":
        try:
            alter_id = int(cfg.aid or 0)
        except ValueError:
            alter_id = 0
        return {"tag": "proxy", "protocol": "vmess",
                "settings": {"address": address, "port": port,
                             "id": cfg.uuid, "alterId": alter_id,
                             "security": cfg.scy if cfg.scy and cfg.scy != "auto" else "auto"},
                "streamSettings": stream}

    if cfg.protocol == "vless":
        settings: dict = {"address": address, "port": port,
                          "id": cfg.uuid, "encryption": "none"}
        if cfg.flow:
            settings["flow"] = cfg.flow
        return {"tag": "proxy", "protocol": "vless",
                "settings": settings,
                "streamSettings": stream}

    if cfg.protocol == "trojan":
        return {"tag": "proxy", "protocol": "trojan",
                "settings": {"address": address, "port": port,
                             "password": cfg.uuid},
                "streamSettings": stream}

    if cfg.protocol == "ss":
        # probe_ss_shapes.py on xray 25.9.11: the inline form is rejected for
        # every cipher ("failed to build outbound configuration"), the explicit
        # servers[] list passes for all of them — so always use servers[].
        server = {"address": address, "port": port,
                  "method": cfg.method, "password": cfg.uuid}
        # flat for xray >= 26, servers[] for <= 25 — detected once per run
        settings = dict(server) if ss_outbound_shape() == "flat" else {"servers": [server]}
        return {"tag": "proxy", "protocol": "shadowsocks",
                "settings": settings,
                "streamSettings": stream}

    if cfg.protocol == "hysteria2":
        server = {"address": address, "port": port, "password": cfg.uuid}
        stream = {"network": "hysteria2", "security": "none"}
        if cfg.sni:
            stream["hysteria2Settings"] = {"serverName": cfg.sni}
        return {"tag": "proxy", "protocol": "hysteria2",
                "settings": {"servers": [server]}, "streamSettings": stream}

    if cfg.protocol == "tuic":
        server = {"address": address, "port": port, "uuid": cfg.uuid,
                  "password": cfg.extra.get("password", "")}
        stream = {"network": "tuic", "security": "none"}
        if cfg.alpn:
            stream["tuicSettings"] = {"alpn": [cfg.alpn.split(",")[0]]}
        return {"tag": "proxy", "protocol": "tuic",
                "settings": {"servers": [server]}, "streamSettings": stream}

    raise ValueError(f"unsupported protocol: {cfg.protocol}")


def build_xray_config(cfg: Config, socks_port: int) -> dict:
    return {
        "log": {"loglevel": "warning"},
        "inbounds": [{
            "tag": "socks-in",
            "listen": "127.0.0.1",
            "port": socks_port,
            "protocol": "socks",
            "settings": {"auth": "noauth", "udp": True, "allowTransparent": False},
        }],
        "outbounds": [_outbound(cfg), {"tag": "direct", "protocol": "freedom"}],
    }


# ---------------------------------------------------------------------- #
# probing
# ---------------------------------------------------------------------- #
def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_port(port: int, timeout: float = 10.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.1)
    return False


def _curl_socks(port: int, url: str, timeout: int) -> tuple[float, str]:
    cmd = [
        "curl", "-sS", "-o", "/dev/null", "--max-time", str(timeout),
        "-x", f"socks5h://127.0.0.1:{port}",
        "-w", "%{http_code} %{time_total}",
        url,
    ]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 5)
    parts = (out.stdout or "").strip().split()
    if len(parts) < 2:
        raise RuntimeError((out.stderr or out.stdout or "curl failed").strip()[:200])
    code, total = parts[0], parts[-1]
    return float(total) * 1000.0, code


def _tcp_probe(cfg: Config, timeout: float = 4.0) -> float:
    start = time.time()
    with socket.create_connection((cfg.address, int(cfg.port)), timeout=timeout):
        return (time.time() - start) * 1000.0


class XrayTester:
    def __init__(self, xray_bin: str = "", timeout: int = 12, attempts: int = 3,
                 max_ping_ms: float = 1500.0, test_url: str = DEFAULT_TEST_URL,
                 allow_tcp_fallback: bool = False, logger=print):
        self.xray_bin = find_xray(xray_bin)
        self.timeout = timeout
        self.attempts = attempts
        self.max_ping_ms = max_ping_ms
        self.test_url = test_url
        self.allow_tcp_fallback = allow_tcp_fallback
        self.logger = logger

    @property
    def available(self) -> bool:
        return bool(self.xray_bin)

    # ------------------------------------------------------------------ #
    def test(self, cfg: Config) -> TestResult:
        if not self.xray_bin:
            if self.allow_tcp_fallback:
                return self._tcp_fallback(cfg)
            return TestResult(ok=False, error="xray-core not installed",
                              method="none")

        port = _free_port()
        xray_cfg = build_xray_config(cfg, port)
        with tempfile.TemporaryDirectory(prefix="xraytest-") as tmp:
            conf_path = Path(tmp) / "config.json"
            conf_path.write_text(json.dumps(xray_cfg), encoding="utf-8")
            err_path = Path(tmp) / "xray.err"
            try:
                with open(err_path, "wb") as err_file:
                    proc = subprocess.Popen(
                        [self.xray_bin, "run", "-c", str(conf_path)],
                        stdout=err_file, stderr=err_file,
                    )
            except Exception as exc:
                return TestResult(ok=False, error=f"xray start failed: {exc}",
                                  method="xray")

            def _xray_error() -> str:
                try:
                    raw = err_path.read_text(encoding="utf-8", errors="ignore").strip()
                except OSError:
                    return ""
                lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
                for ln in reversed(lines):
                    if "failed to start" in ln.lower() or "error" in ln.lower():
                        return ln[:500]
                return (lines[-1] if lines else "")[:500]

            try:
                if not _wait_port(port, timeout=8):
                    detail = _xray_error()
                    msg = "socks inbound never opened"
                    if detail:
                        msg += f" :: {detail}"
                    return TestResult(ok=False, error=msg, method="xray")
                samples: list[float] = []
                last_err = ""
                for _ in range(self.attempts):
                    try:
                        ms, code = _curl_socks(port, self.test_url, self.timeout)
                        if code in ("200", "204", "301", "302"):
                            samples.append(ms)
                        else:
                            last_err = f"http {code}"
                    except Exception as exc:
                        last_err = str(exc)
                    time.sleep(0.15)
                if not samples:
                    detail = _xray_error()
                    msg = last_err or "no successful request"
                    if detail:
                        msg += f" :: {detail}"
                    return TestResult(ok=False, error=msg,
                                      method="xray", attempts=self.attempts,
                                      url=self.test_url)
                samples.sort()
                latency = samples[len(samples) // 2]
                ok = latency <= self.max_ping_ms
                return TestResult(ok=ok, latency_ms=round(latency, 1),
                                  error="" if ok else f"ping too high ({latency:.0f} ms)",
                                  method="xray", attempts=self.attempts,
                                  url=self.test_url)
            finally:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()

    def _tcp_fallback(self, cfg: Config) -> TestResult:
        try:
            latency = _tcp_probe(cfg)
        except Exception as exc:
            return TestResult(ok=False, error=f"tcp connect failed: {exc}",
                              method="tcp")
        ok = latency <= self.max_ping_ms
        return TestResult(ok=ok, latency_ms=round(latency, 1),
                          error="" if ok else "tcp too slow",
                          method="tcp", attempts=1)


# ---------------------------------------------------------------------- #
# self test: local xray server + local xray client
# ---------------------------------------------------------------------- #
def selftest(xray_bin: str = "", logger=print) -> bool:
    """Validate the whole harness against a loopback xray server."""
    bin_path = find_xray(xray_bin)
    if not bin_path:
        logger("selftest: xray-core not found")
        return False
    import uuid as _uuid

    server_port = _free_port()
    client_port = _free_port()
    uid = str(_uuid.uuid4())
    server_cfg = {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": server_port, "protocol": "vless",
                      "settings": {"clients": [{"id": uid}], "decryption": "none"},
                      "streamSettings": {"network": "tcp", "security": "none"}}],
        "outbounds": [{"protocol": "freedom"}],
    }
    client_cfg = Config(protocol="vless", name="selftest", address="127.0.0.1",
                        port=server_port, uuid=uid, network="tcp", security="none")
    with tempfile.TemporaryDirectory(prefix="xrayself-") as tmp:
        sp = Path(tmp) / "server.json"
        sp.write_text(json.dumps(server_cfg), encoding="utf-8")
        server = subprocess.Popen([bin_path, "run", "-c", str(sp)],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            if not _wait_port(server_port, timeout=8):
                logger("selftest: local server did not start")
                return False
            tester = XrayTester(xray_bin=bin_path, timeout=8, attempts=2,
                                max_ping_ms=5000, logger=logger)
            result = tester.test(client_cfg)
            if result.ok:
                logger(f"selftest: OK (ping {result.latency_ms} ms)")
                return True
            logger(f"selftest: FAILED -> {result.error}")
            return False
        finally:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
