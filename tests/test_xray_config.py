"""Offline tests for the xray outbound/config builder (v2ray_agent/tester.py).

xray itself is not required — ``ss_outbound_shape`` is pinned via SS_SHAPE so
the tests never spawn a binary.
"""
import os
import unittest

import _support  # noqa: F401

os.environ.setdefault("SS_SHAPE", "flat")

try:
    from tester import build_xray_config, _stream_settings
except ModuleNotFoundError:  # requests not installed
    build_xray_config = None
    _stream_settings = None

from parser import Config


def _cfg(**kw):
    base = dict(protocol="vless", name="t", address="1.2.3.4", port=443,
                uuid="11111111-2222-3333-4444-555555555555",
                network="tcp", security="none")
    base.update(kw)
    return Config(**base)


@unittest.skipIf(build_xray_config is None, "requests not installed")
class StreamSettingsTests(unittest.TestCase):
    def test_reality_settings(self):
        stream = _stream_settings(_cfg(security="reality", sni="www.cloudflare.com",
                                       pbk="PBK", sid="SID", fp="chrome"))
        self.assertEqual(stream["security"], "reality")
        self.assertEqual(stream["realitySettings"]["publicKey"], "PBK")
        self.assertEqual(stream["realitySettings"]["serverName"], "www.cloudflare.com")
        self.assertEqual(stream["realitySettings"]["shortId"], "SID")

    def test_tls_alpn_split(self):
        stream = _stream_settings(_cfg(security="tls", alpn="h2,http/1.1", sni="s"))
        self.assertEqual(stream["tlsSettings"]["alpn"], ["h2", "http/1.1"])
        self.assertFalse(stream["tlsSettings"]["allowInsecure"])

    def test_ws_headers(self):
        stream = _stream_settings(_cfg(network="ws", host="cdn.example", path="/p"))
        self.assertEqual(stream["wsSettings"]["headers"]["Host"], "cdn.example")
        self.assertEqual(stream["wsSettings"]["path"], "/p")

    def test_grpc_service_name(self):
        stream = _stream_settings(_cfg(network="grpc", service_name="svc"))
        self.assertEqual(stream["grpcSettings"]["serviceName"], "svc")


@unittest.skipIf(build_xray_config is None, "requests not installed")
class OutboundTests(unittest.TestCase):
    def test_vless_flow(self):
        out = build_xray_config(_cfg(flow="xtls-rprx-vision"), 10808)["outbounds"][0]
        self.assertEqual(out["protocol"], "vless")
        self.assertEqual(out["settings"]["flow"], "xtls-rprx-vision")
        self.assertEqual(out["settings"]["encryption"], "none")

    def test_vmess_alter_id_coercion(self):
        out = build_xray_config(_cfg(protocol="vmess", aid="not-a-number"),
                                10808)["outbounds"][0]
        self.assertEqual(out["settings"]["alterId"], 0)

    def test_trojan_password(self):
        out = build_xray_config(_cfg(protocol="trojan", uuid="pw"),
                                10808)["outbounds"][0]
        self.assertEqual(out["settings"]["password"], "pw")

    def test_shadowsocks_flat_shape(self):
        out = build_xray_config(_cfg(protocol="ss", method="aes-256-gcm",
                                     uuid="pw"),
                                10808)["outbounds"][0]
        self.assertEqual(out["settings"]["method"], "aes-256-gcm")
        self.assertNotIn("servers", out["settings"])

    def test_unknown_protocol_raises(self):
        with self.assertRaises(ValueError):
            build_xray_config(_cfg(protocol="bogus"), 10808)

    def test_inbound_is_localhost_socks(self):
        inbound = build_xray_config(_cfg(), 10808)["inbounds"][0]
        self.assertEqual(inbound["listen"], "127.0.0.1")
        self.assertEqual(inbound["port"], 10808)
        self.assertEqual(inbound["protocol"], "socks")


if __name__ == "__main__":
    unittest.main()
