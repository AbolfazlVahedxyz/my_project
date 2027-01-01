"""Tiny HTTP/S client (direct or through a proxy) built on socket + ssl.

Why not urllib?  urllib silently bypasses the proxy for the ``localhost``
address family in some builds, which breaks the loopback self-test, and it
gives us no control over the read timeout while streaming.  100 lines of
sockets is easier to reason about and has zero dependencies.

Supported:
    * ``http://``  direct, or absolute-form through an HTTP proxy
    * ``https://`` direct, or tunnelled with ``CONNECT`` through an HTTP proxy
"""
from __future__ import annotations

import socket
import ssl
import time
from dataclasses import dataclass
from typing import Optional, Tuple
from urllib.parse import urlsplit

from . import paths


@dataclass
class Response:
    status: int
    body: bytes
    elapsed_ms: float
    url: str
    headers: dict

    @property
    def ok(self) -> bool:
        return 200 <= self.status < 400

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", "replace")


class HttpError(RuntimeError):
    pass


def _ssl_context(insecure: bool) -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ca = os_environ_ca()
    if ca:
        try:
            ctx.load_verify_locations(cafile=ca)
        except Exception:
            pass
    if insecure:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def os_environ_ca() -> str:
    import os
    return (os.environ.get("FREEVPN_CA_BUNDLE")
            or os.environ.get("REQUESTS_CA_BUNDLE")
            or os.environ.get("SSL_CERT_FILE")
            or "")


def _read_headers(sock: socket.socket, timeout: float) -> Tuple[bytes, bytes]:
    """Read up to the end of the header block; return (headers, leftover)."""
    sock.settimeout(timeout)
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            break
        buf += chunk
        if len(buf) > 65536:
            raise HttpError("header block too large")
    head, _, rest = buf.partition(b"\r\n\r\n")
    return head, rest


def _status_from_headers(head: bytes) -> int:
    lines = head.split(b"\r\n")
    if not lines:
        raise HttpError("empty response")
    parts = lines[0].split()
    if len(parts) < 2:
        raise HttpError(f"bad status line: {lines[0][:60]!r}")
    try:
        return int(parts[1])
    except ValueError:
        raise HttpError(f"bad status code: {parts[1]!r}")


def _parse_headers(head: bytes) -> dict:
    out = {}
    for line in head.split(b"\r\n")[1:]:
        if b":" in line:
            k, v = line.split(b":", 1)
            out[k.decode("latin-1").strip().lower()] = v.decode("latin-1").strip()
    return out


def _read_body(sock: socket.socket, head: bytes, leftover: bytes,
               timeout: float, max_bytes: int) -> bytes:
    headers = _parse_headers(head)
    sock.settimeout(timeout)
    body = leftover
    if "content-length" in headers:
        want = int(headers["content-length"] or 0)
        want = min(want, max_bytes)
        while len(body) < want:
            chunk = sock.recv(min(65536, want - len(body)))
            if not chunk:
                break
            body += chunk
        return body[:max_bytes]
    # chunked?
    if headers.get("transfer-encoding", "").lower() == "chunked":
        return _dechunk(body, sock, timeout, max_bytes)
    while len(body) < max_bytes:
        try:
            chunk = sock.recv(65536)
        except socket.timeout:
            break
        if not chunk:
            break
        body += chunk
    return body[:max_bytes]


def _dechunk(initial: bytes, sock: socket.socket, timeout: float, max_bytes: int) -> bytes:
    buf = initial
    out = b""
    closed = False
    while len(out) < max_bytes:
        while b"\r\n" not in buf:
            if closed:
                return out
            chunk = sock.recv(65536)
            if not chunk:
                closed = True
                return out
            buf += chunk
        size_line, _, buf = buf.partition(b"\r\n")
        try:
            size = int(size_line.strip().split(b";")[0] or b"0", 16)
        except ValueError:
            return out
        if size == 0:
            return out
        while len(buf) < size + 2:
            if closed:
                return out
            chunk = sock.recv(65536)
            if not chunk:
                closed = True
                return out + buf[:size]
            buf += chunk
        out += buf[:size]
        buf = buf[size + 2:]
    return out[:max_bytes]


def request(url: str,
            proxy: Optional[Tuple[str, int]] = None,
            timeout: float = 10.0,
            insecure: bool = False,
            max_bytes: int = 262144,
            headers: Optional[dict] = None,
            method: str = "GET") -> Response:
    """Perform one HTTP request, optionally through an HTTP proxy."""
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https"):
        raise HttpError(f"unsupported scheme: {parts.scheme!r}")
    host = parts.hostname or ""
    if not host:
        raise HttpError("url has no host")
    port = parts.port or (443 if parts.scheme == "https" else 80)
    path = parts.path or "/"
    if parts.query:
        path += "?" + parts.query
    host_header = host if port in (80, 443) else f"{host}:{port}"

    req_headers = {
        "Host": host_header,
        "User-Agent": paths.user_agent(),
        "Accept": "*/*",
        "Connection": "close",
    }
    if headers:
        req_headers.update(headers)

    started = time.time()
    if proxy:
        sock = socket.create_connection((proxy[0], proxy[1]), timeout=timeout)
    else:
        sock = socket.create_connection((host, port), timeout=timeout)

    try:
        if proxy and parts.scheme == "https":
            connect = (f"CONNECT {host}:{port} HTTP/1.1\r\n"
                       f"Host: {host}:{port}\r\n\r\n").encode()
            sock.sendall(connect)
            head, _ = _read_headers(sock, timeout)
            status = _status_from_headers(head)
            if status != 200:
                raise HttpError(f"proxy CONNECT failed: {status}")
            sock = _ssl_context(insecure).wrap_socket(sock, server_hostname=host)
            target = path
        elif proxy:
            target = url  # absolute-form for plain proxying
        else:
            target = path
            if parts.scheme == "https":
                sock = _ssl_context(insecure).wrap_socket(sock, server_hostname=host)

        lines = [f"{method} {target} HTTP/1.1"]
        lines += [f"{k}: {v}" for k, v in req_headers.items()]
        lines.append("")
        lines.append("")
        sock.sendall("\r\n".join(lines).encode("latin-1"))

        head, leftover = _read_headers(sock, timeout)
        status = _status_from_headers(head)
        body = _read_body(sock, head, leftover, timeout, max_bytes)
        elapsed = (time.time() - started) * 1000.0
        return Response(status=status, body=body, elapsed_ms=elapsed,
                        url=url, headers=_parse_headers(head))
    finally:
        try:
            sock.close()
        except Exception:
            pass


def tcp_ping(host: str, port: int, timeout: float = 3.0) -> Optional[float]:
    """Return connect time in ms, or None when unreachable."""
    started = time.time()
    try:
        with socket.create_connection((host, int(port)), timeout=timeout):
            return (time.time() - started) * 1000.0
    except OSError:
        return None


def request_follow(url: str, max_redirects: int = 4,
                   proxy: Optional[Tuple[str, int]] = None,
                   **kwargs) -> Response:
    """``request`` that follows 3xx redirects (mirrors love to redirect)."""
    current = url
    resp = None
    for _ in range(max_redirects + 1):
        resp = request(current, proxy=proxy, **kwargs)
        if resp.status in (301, 302, 303, 307, 308):
            target = resp.headers.get("location", "")
            if not target:
                return resp
            if target.startswith("//"):
                target = "https:" + target
            elif target.startswith("/"):
                from urllib.parse import urlsplit as _split
                parts = _split(current)
                target = f"{parts.scheme}://{parts.netloc}{target}"
            current = target
            continue
        return resp
    return resp  # type: ignore[return-value]
