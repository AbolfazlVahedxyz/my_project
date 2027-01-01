"""Self-test: prove the whole chain works without touching the internet.

Starts a throw-away xray VLESS server on loopback plus a local HTTP server,
then probes the local xray *client* through its HTTP inbound.  If this passes,
the config builder, the process handling and the probe path are all correct —
only the public configs themselves are left to chance.
"""
from __future__ import annotations

import http.server
import json
import socket
import tempfile
import threading
import uuid as uuidlib
from pathlib import Path

from . import xraycore
from .health import probe_config
from .links import Config


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class _Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        body = b"ok"
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # silence
        return


def run(bin_path: str, logger=print) -> bool:
    server_port = _free_port()
    client_uid = str(uuidlib.uuid4())
    server_conf = {
        "log": {"loglevel": "warning"},
        "inbounds": [{
            "listen": "127.0.0.1", "port": server_port, "protocol": "vless",
            "settings": {"clients": [{"id": client_uid}], "decryption": "none"},
            "streamSettings": {"network": "tcp", "security": "none"},
        }],
        # xray's freedom outbound blocks loopback/private targets by default
        # ("target blocked by a finalrule"); the self-test *wants* loopback.
        "outbounds": [{"protocol": "freedom", "settings": {
            "finalRules": [{"action": "allow", "network": "tcp,udp",
                            "ip": ["0.0.0.0/0", "::/0"]}]}}],
    }

    http_port = _free_port()
    web = http.server.ThreadingHTTPServer(("127.0.0.1", http_port), _Handler)
    threading.Thread(target=web.serve_forever, daemon=True).start()

    tmpdir = Path(tempfile.mkdtemp(prefix="freevpn-selftest-"))
    conf_path = tmpdir / "server.json"
    conf_path.write_text(json.dumps(server_conf), encoding="utf-8")
    proc = xraycore.popen(bin_path, conf_path)
    try:
        if not xraycore.wait_port(server_port, timeout=8):
            logger("  ✗ local xray server did not start")
            return False
        cfg = Config(protocol="vless", name="selftest", address="127.0.0.1",
                     port=server_port, uuid=client_uid, network="tcp",
                     security="none")
        probe = probe_config(bin_path, cfg, timeout=8, attempts=1, trace=False,
                             urls=(f"http://127.0.0.1:{http_port}/",))
        if probe.ok:
            logger(f"  ✓ selftest OK — {probe.latency_ms:.0f} ms through the "
                   f"local xray tunnel")
            return True
        logger(f"  ✗ selftest failed: {probe.error}")
        return False
    finally:
        xraycore.terminate(proc)
        web.shutdown()
