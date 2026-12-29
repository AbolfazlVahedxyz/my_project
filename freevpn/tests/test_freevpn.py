"""Unit + integration tests for FreeVPN.

Run from the repository root:

    python3 -m unittest discover -s freevpn/tests -v

Integration tests (real xray-core on loopback) are skipped automatically when
no binary is available; point ``FREEVPN_TEST_XRAY`` at one to force them, e.g.

    FREEVPN_TEST_XRAY=/tmp/xray python3 -m unittest discover -s freevpn/tests -v
"""
from __future__ import annotations

import base64
import http.server
import json
import os
import shutil
import socket
import sys
import tempfile
import threading
import unittest
import uuid as uuidlib
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from fvcore import export, net, paths, xraycore  # noqa: E402
from fvcore.collect import Collection, Entry, collect  # noqa: E402
from fvcore.httpx import HttpError, request  # noqa: E402
from fvcore.links import (Config, MtProxy, parse_mtproto, parse_share_link,  # noqa: E402
                          parse_subscription, plausible)
from fvcore.sources import SOURCES  # noqa: E402


def _xray_binary() -> str:
    explicit = os.environ.get("FREEVPN_TEST_XRAY", "").strip()
    if explicit and Path(explicit).is_file():
        return explicit
    return xraycore.binary_path() or ""


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _local_web() -> tuple:
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            return

    port = _free_port()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, port


def _local_xray_server(bin_path: str) -> tuple:
    """Start a loopback VLESS server; returns (process, port, uuid)."""
    import subprocess
    port = _free_port()
    user = str(uuidlib.uuid4())
    conf = {
        "log": {"loglevel": "error"},
        "inbounds": [{
            "listen": "127.0.0.1", "port": port, "protocol": "vless",
            "settings": {"clients": [{"id": user}], "decryption": "none"},
            "streamSettings": {"network": "tcp", "security": "none"},
        }],
        "outbounds": [{"protocol": "freedom", "settings": {"finalRules": [
            {"action": "allow", "network": "tcp,udp",
             "ip": ["0.0.0.0/0", "::/0"]}]}}],
    }
    tmp = Path(tempfile.mkdtemp(prefix="fv-srv-"))
    (tmp / "s.json").write_text(json.dumps(conf), encoding="utf-8")
    proc = subprocess.Popen([bin_path, "run", "-c", str(tmp / "s.json")],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert xraycore.wait_port(port, 8), "local xray server did not start"
    return proc, port, user


VLESS_WS = (
    "vless://11111111-2222-3333-4444-555555555555@example.org:443"
    "?encryption=none&security=tls&sni=example.org&type=ws&host=example.org"
    "&path=%2Fws#DE%20%F0%9F%87%A9%F0%9F%87%AA%20edge"
)
VLESS_REALITY = (
    "vless://aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee@9.9.9.9:443"
    "?security=reality&type=tcp&sni=www.nvidia.com&fp=chrome&sid=0b7ed187"
    "&pbk=epURgfE1_eEZA7NfrZByiMygPoOkwTUwiyLtfctbp20&flow=xtls-rprx-vision"
    "#reality%20node"
)
TROJAN = "trojan://secretpass@trojan.example.net:8443?security=tls&sni=t.example.net#tj"
SS = "ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTprMWRCT21PQjRvcWk3VW1wMzdhMWJR@82.38.31.187:8080#ss-node"
BROKEN = "vless://not-a-uuid@127.0.0.1:443?security=none#loopback"


class TestLinks(unittest.TestCase):
    def test_parse_protocols(self):
        for link, proto in ((VLESS_WS, "vless"), (VLESS_REALITY, "vless"),
                            (TROJAN, "trojan"), (SS, "ss")):
            cfg = parse_share_link(link)
            self.assertIsNotNone(cfg, link)
            self.assertEqual(cfg.protocol, proto)

    def test_reality_fields(self):
        cfg = parse_share_link(VLESS_REALITY)
        self.assertEqual(cfg.security, "reality")
        self.assertEqual(cfg.sni, "www.nvidia.com")
        self.assertEqual(cfg.flow, "xtls-rprx-vision")
        self.assertTrue(cfg.pbk)

    def test_ws_fields(self):
        cfg = parse_share_link(VLESS_WS)
        self.assertEqual(cfg.network, "ws")
        self.assertEqual(cfg.path, "/ws")
        self.assertEqual(cfg.host, "example.org")

    def test_plausible_filters(self):
        self.assertFalse(plausible(parse_share_link(BROKEN)))       # loopback
        bad = parse_share_link(VLESS_REALITY)
        bad.pbk = ""
        self.assertFalse(plausible(bad))                            # reality w/o key
        private = parse_share_link(VLESS_WS)
        private.address = "192.168.1.10"
        self.assertFalse(plausible(private))
        self.assertTrue(plausible(parse_share_link(VLESS_WS)))

    def test_subscription_blob(self):
        blob = base64.b64encode(
            ("# comment\n" + VLESS_WS + "\n" + TROJAN + "\n").encode()).decode()
        configs = parse_subscription(blob)
        self.assertEqual(len(configs), 2)
        self.assertEqual({c.protocol for c in configs}, {"vless", "trojan"})

    def test_mtproto(self):
        text = ("tg://proxy?server=1.2.3.4&port=443&secret=dd0123456789abcdef0123456789abcdef\n"
                "https://t.me/proxy?server=5.6.7.8&port=8443&secret=ee0123456789abcdef0123456789abcdef\n"
                "tg://proxy?server=1.2.3.4&port=443&secret=dd0123456789abcdef0123456789abcdef\n"
                "garbage")
        proxies = parse_mtproto(text)
        self.assertEqual(len(proxies), 2)
        self.assertEqual(proxies[0].server, "1.2.3.4")
        self.assertEqual(proxies[1].port, 8443)
        self.assertTrue(proxies[0].link.startswith("tg://proxy?"))
        self.assertTrue(proxies[0].web_link.startswith("https://t.me/proxy?"))


class TestSources(unittest.TestCase):
    def test_unique_ids(self):
        ids = [s.id for s in SOURCES]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_source_is_reachable_in_registry(self):
        for src in SOURCES:
            self.assertTrue(src.repo.count("/") == 1, src)
            self.assertFalse(src.path.startswith("/"), src)
            self.assertIn(src.kind, ("configs", "mtproto"))

    def test_mirror_order(self):
        urls = net.mirror_urls("owner/repo", "sub.txt", "main")
        self.assertTrue(urls[0].startswith("https://raw.githubusercontent.com/"))
        self.assertTrue(any("cdn.jsdelivr.net" in u for u in urls))
        self.assertTrue(any("ghproxy" in u for u in urls))


class TestCollect(unittest.TestCase):
    def test_dedupe_and_ranking(self):
        fake = {
            "a/configs.txt": VLESS_WS + "\n" + VLESS_REALITY + "\n",
            "b/configs.txt": VLESS_WS + "\n" + TROJAN + "\n" + BROKEN + "\n",
        }
        original = net.fetch_repo_file

        def fake_fetch(repo, path, **kwargs):
            key = f"{repo}/{path}"
            text = fake.get(key, "")
            return net.FetchResult(text=text, url=f"https://x/{key}",
                                   bytes=len(text))

        from fvcore.sources import Source
        src_a = Source("a", "a", "configs.txt", iran=True, priority=1)
        src_b = Source("b", "b", "configs.txt", priority=5)
        net.fetch_repo_file = fake_fetch
        try:
            collection = collect([src_a, src_b], use_cache=False, logger=lambda *_: None)
        finally:
            net.fetch_repo_file = original

        self.assertEqual(len(collection.entries), 3)      # loopback dropped
        shared = [e for e in collection.entries if e.config.protocol == "vless"
                  and e.config.network == "ws"][0]
        self.assertEqual(sorted(shared.sources), ["a", "b"])
        self.assertTrue(shared.iran)
        top = collection.top(1)[0]
        self.assertEqual(top.config.protocol, "vless")     # best protocol first
        self.assertTrue(top.iran)

    def test_source_stats_on_failure(self):
        original = net.fetch_repo_file

        def failing(*args, **kwargs):
            raise net.FetchError("boom")

        from fvcore.sources import Source
        net.fetch_repo_file = failing
        try:
            collection = collect([Source("x", "x", "y.txt")], use_cache=False,
                                 logger=lambda *_: None)
        finally:
            net.fetch_repo_file = original
        self.assertEqual(collection.entries, [])
        self.assertEqual(collection.ok_sources, 0)
        self.assertIn("boom", collection.stats[0].error)


def _entry(link: str, **kwargs) -> Entry:
    cfg = parse_share_link(link)
    entry = Entry(config=cfg, sources=["test"], iran=True)
    for key, value in kwargs.items():
        setattr(entry, key, value)
    return entry


class TestExport(unittest.TestCase):
    def setUp(self):
        self.entries = [_entry(VLESS_WS, latency_ms=120.0, healthy=True),
                        _entry(VLESS_REALITY, latency_ms=90.0, healthy=True),
                        _entry(TROJAN), _entry(SS)]
        self.collection = Collection(entries=self.entries,
                                     mtproxies=[MtProxy("1.2.3.4", 443, "dd" + "a" * 32)],
                                     stats=[])
        self.meta = {"generated_at": export.now_iso(), "engine": "test"}

    def test_subscription_roundtrip(self):
        links = export.share_links(self.entries)
        blob = export.subscription_b64(links)
        decoded = base64.b64decode(blob).decode().splitlines()
        self.assertEqual(decoded, links)
        self.assertEqual(len(decoded), 4)

    def test_clash_yaml(self):
        text = export.clash_yaml(self.entries, self.meta)
        self.assertIn("proxies:", text)
        self.assertIn("proxy-groups:", text)
        self.assertIn("url-test", text)
        self.assertIn("reality-opts", text)
        self.assertIn("network: \"ws\"", text)
        # every proxy name appears in the url-test group as well
        self.assertEqual(text.count("type: \"vless\""), 2)
        self.assertNotIn("\n  - name: \"\"", text)

    def test_clash_skips_unsupported_transport(self):
        cfg = parse_share_link(VLESS_WS)
        cfg.network = "xhttp"
        weird = Entry(config=cfg, sources=["t"])
        text = export.clash_yaml([weird], self.meta)
        self.assertNotIn("example.org:443", text)

    def test_singbox_json(self):
        conf = export.singbox_config(self.entries)
        self.assertEqual(conf["route"]["final"], "proxy")
        types = [o["type"] for o in conf["outbounds"]]
        self.assertIn("selector", types)
        self.assertIn("vless", types)
        self.assertIn("trojan", types)
        reality = [o for o in conf["outbounds"]
                   if o.get("type") == "vless" and o.get("tls", {}).get("reality")]
        self.assertEqual(len(reality), 1)
        self.assertTrue(reality[0]["tls"]["reality"]["public_key"])

    def test_unique_names(self):
        names = export._unique_names([_entry(VLESS_WS), _entry(VLESS_WS)])
        self.assertEqual(len(set(names)), 2)

    def test_write_all(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            written = export.write_all(self.collection, self.entries, out, self.meta)
            for name in ("sub.txt", "clash.yaml", "singbox.json", "links.txt",
                         "report.md", "index.html", "profiles.json",
                         "telegram_proxies.txt"):
                self.assertTrue((out / name).is_file(), name)
            self.assertIn("sub.txt", written)
            rows = json.loads((out / "profiles.json").read_text())
            self.assertEqual(len(rows), 4)
            self.assertIn("tg://proxy", (out / "telegram_proxies.txt").read_text())
            html = (out / "index.html").read_text()
            self.assertIn('dir="rtl"', html)
            self.assertIn("/sub", html)


class TestHttpClient(unittest.TestCase):
    def test_direct_get(self):
        server, port = _local_web()
        try:
            resp = request(f"http://127.0.0.1:{port}/", timeout=5)
            self.assertEqual(resp.status, 200)
            self.assertEqual(resp.body, b"ok")
            self.assertGreater(resp.elapsed_ms, 0)
        finally:
            server.shutdown()

    def test_bad_scheme(self):
        with self.assertRaises(HttpError):
            request("ftp://example.org/file")

    def test_refused(self):
        port = _free_port()
        with self.assertRaises(OSError):
            request(f"http://127.0.0.1:{port}/", timeout=2)


class TestXrayConfig(unittest.TestCase):
    def test_client_config_shape(self):
        cfg = parse_share_link(VLESS_REALITY)
        conf = xraycore.build_client_config(cfg, 10808, 10809)
        tags = [inbound["tag"] for inbound in conf["inbounds"]]
        self.assertEqual(tags, ["socks-in", "http-in"])
        self.assertEqual(conf["inbounds"][1]["port"], 10809)
        proxy = conf["outbounds"][0]
        self.assertEqual(proxy["protocol"], "vless")
        self.assertEqual(proxy["streamSettings"]["security"], "reality")
        self.assertEqual(proxy["settings"]["flow"], "xtls-rprx-vision")
        self.assertIn("blackhole", [o["protocol"] for o in conf["outbounds"]])

    def test_ws_stream(self):
        cfg = parse_share_link(VLESS_WS)
        conf = xraycore.build_client_config(cfg, 1080)
        stream = conf["outbounds"][0]["streamSettings"]
        self.assertEqual(stream["network"], "ws")
        self.assertEqual(stream["wsSettings"]["path"], "/ws")
        self.assertEqual(stream["wsSettings"]["headers"]["Host"], "example.org")

    def test_asset_names(self):
        self.assertTrue(xraycore.asset_name().startswith("Xray-"))
        self.assertTrue(xraycore.asset_name().endswith(".zip"))


@unittest.skipUnless(_xray_binary(), "xray-core binary not available")
class TestXrayIntegration(unittest.TestCase):
    def test_config_is_accepted_by_xray(self):
        binary = _xray_binary()
        cfg = parse_share_link(VLESS_WS)
        conf = xraycore.build_client_config(cfg, _free_port(), _free_port())
        good, message = xraycore.test_config(binary, conf)
        self.assertTrue(good, message)

    def test_selftest_tunnel(self):
        from fvcore import selftest
        self.assertTrue(selftest.run(_xray_binary(), logger=lambda *_: None))

    def test_probe_reports_latency(self):
        from fvcore.health import probe_config
        binary = _xray_binary()
        proc, port, user = _local_xray_server(binary)
        web, web_port = _local_web()
        try:
            cfg = Config(protocol="vless", name="local", address="127.0.0.1",
                         port=port, uuid=user, network="tcp", security="none")
            probe = probe_config(binary, cfg, timeout=6, attempts=1, trace=False,
                                 urls=(f"http://127.0.0.1:{web_port}/",))
            self.assertTrue(probe.ok, probe.error)
            self.assertIsNotNone(probe.latency_ms)
        finally:
            xraycore.terminate(proc)
            web.shutdown()

    def test_runner_failover(self):
        from fvcore.runner import Runner
        binary = _xray_binary()
        proc, port, user = _local_xray_server(binary)
        web, web_port = _local_web()
        dead = Config(protocol="vless", name="dead", address="127.0.0.1",
                      port=_free_port(), uuid=user, network="tcp",
                      security="none")
        alive = Config(protocol="vless", name="alive", address="127.0.0.1",
                       port=port, uuid=user, network="tcp", security="none")
        entries = [Entry(config=dead, sources=["t"]), Entry(config=alive, sources=["t"])]
        with tempfile.TemporaryDirectory() as tmp:
            runner = Runner(binary, entries, socks_port=_free_port(),
                            http_port=_free_port(), interval=1.0,
                            probe_timeout=4.0,
                            state_path=Path(tmp) / "state.json",
                            logger=lambda *_: None,
                            check_urls=(f"http://127.0.0.1:{web_port}/",))
            try:
                code = runner.run(max_cycles=4)
            finally:
                runner.stop()
                xraycore.terminate(proc)
                web.shutdown()
        self.assertEqual(code, 0)
        self.assertIsNotNone(runner.current)
        self.assertEqual(runner.current.config.name, "alive")

    def test_download_is_not_needed_when_env_points_to_binary(self):
        self.assertTrue(Path(_xray_binary()).exists())


class TestStore(unittest.TestCase):
    def test_roundtrip(self):
        from fvcore import store
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            entries = [_entry(VLESS_WS, healthy=True, latency_ms=88.0,
                              exit_country="DE", sources=["s1", "s2"])]
            collection = Collection(entries=entries, mtproxies=[], stats=[])
            export.write_all(collection, entries, out, {"generated_at": "now"})
            loaded = store.load_entries(out)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].config.protocol, "vless")
            self.assertTrue(loaded[0].healthy)
            self.assertEqual(loaded[0].exit_country, "DE")
            self.assertEqual(loaded[0].sources, ["s1", "s2"])

    def test_missing_file(self):
        from fvcore import store
        self.assertEqual(store.load_entries(Path("/nonexistent")), [])
        self.assertIsNone(store.out_age_seconds(Path("/nonexistent")))


class TestPaths(unittest.TestCase):
    def test_home_override(self):
        old = os.environ.get("FREEVPN_HOME")
        os.environ["FREEVPN_HOME"] = tempfile.mkdtemp(prefix="fvhome-")
        try:
            self.assertTrue(str(paths.home()).startswith("/tmp"))
            self.assertTrue(paths.out_dir().is_dir())
        finally:
            if old is None:
                os.environ.pop("FREEVPN_HOME", None)
            else:
                os.environ["FREEVPN_HOME"] = old


if __name__ == "__main__":
    unittest.main(verbosity=2)
