"""Unit tests for the share-link parser (v2ray_agent/parser.py).

Everything here is offline and deterministic.
"""
import base64
import unittest

import _support  # noqa: F401  (path setup)

from parser import _b64decode, _split_hostport, parse_share_link, parse_subscription


def b64(text: str) -> str:
    return base64.b64encode(text.encode()).decode()


class SplitHostPortTests(unittest.TestCase):
    def test_ipv4(self):
        self.assertEqual(_split_hostport("1.2.3.4:443"), ("1.2.3.4", 443))

    def test_ipv6_bracketed(self):
        self.assertEqual(_split_hostport("[::1]:443"), ("::1", 443))

    def test_ipv6_bracketed_no_port(self):
        self.assertEqual(_split_hostport("[::1]"), ("::1", 0))

    def test_hostname(self):
        self.assertEqual(_split_hostport("example.com:8080"), ("example.com", 8080))


class VlessTests(unittest.TestCase):
    def test_full_reality(self):
        link = ("vless://11111111-2222-3333-4444-555555555555@example.com:443"
                "?security=reality&type=tcp&flow=xtls-rprx-vision&sni=www.cloudflare.com"
                "&pbk=PBKKEY&sid=AB12&fp=chrome#%5BIR%2076ms%5D%20test")
        cfg = parse_share_link(link)
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg.protocol, "vless")
        self.assertEqual(cfg.address, "example.com")
        self.assertEqual(cfg.port, 443)
        self.assertEqual(cfg.uuid, "11111111-2222-3333-4444-555555555555")
        self.assertEqual(cfg.security, "reality")
        self.assertEqual(cfg.flow, "xtls-rprx-vision")
        self.assertEqual(cfg.sni, "www.cloudflare.com")
        self.assertEqual(cfg.pbk, "PBKKEY")
        self.assertEqual(cfg.sid, "AB12")
        self.assertIn("test", cfg.name)

    def test_ws_tls(self):
        link = ("vless://uuid@h.example:8443?security=tls&type=ws&path=%2Fws"
                "&host=cdn.example&sni=cdn.example#x")
        cfg = parse_share_link(link)
        self.assertEqual((cfg.network, cfg.security, cfg.path, cfg.host),
                         ("ws", "tls", "/ws", "cdn.example"))

    def test_missing_host_is_rejected(self):
        self.assertIsNone(parse_share_link("vless://uuid@:443?type=tcp"))

    def test_zero_port_is_rejected(self):
        self.assertIsNone(parse_share_link("vless://uuid@h.example:0?type=tcp"))


class VmessTests(unittest.TestCase):
    def test_roundtrip(self):
        payload = ('{"add":"1.2.3.4","aid":"0","id":"u-1","net":"ws","path":"/p",'
                   '"port":"443","ps":"probe","tls":"tls","host":"h.com","sni":"s.com"}')
        cfg = parse_share_link("vmess://" + b64(payload))
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg.protocol, "vmess")
        self.assertEqual(cfg.address, "1.2.3.4")
        self.assertEqual(cfg.port, 443)
        self.assertEqual(cfg.network, "ws")
        self.assertEqual(cfg.security, "tls")
        self.assertEqual(cfg.path, "/p")

    def test_garbage_payload_rejected(self):
        self.assertIsNone(parse_share_link("vmess://bm90LXZhYQ=="))


class ShadowsocksTests(unittest.TestCase):
    def test_sip002(self):
        cfg = parse_share_link("ss://" + b64("aes-256-gcm:s3cret@1.2.3.4:443") + "#node")
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg.method, "aes-256-gcm")
        self.assertEqual(cfg.uuid, "s3cret")
        self.assertEqual((cfg.address, cfg.port), ("1.2.3.4", 443))

    def test_userinfo_base64_form(self):
        cfg = parse_share_link(
            "ss://" + b64("chacha20-ietf-poly1305:pw") + "@5.6.7.8:8388?type=ws#w")
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg.method, "chacha20-ietf-poly1305")
        self.assertEqual(cfg.network, "ws")
        self.assertEqual((cfg.address, cfg.port), ("5.6.7.8", 8388))

    def test_bad_base64_rejected(self):
        self.assertIsNone(parse_share_link("ss://@@@not-base64@@@:443"))


class TrojanHy2TuicTests(unittest.TestCase):
    def test_trojan(self):
        cfg = parse_share_link("trojan://pw@example.com:443?sni=t.example#tj")
        self.assertEqual(cfg.protocol, "trojan")
        self.assertEqual(cfg.uuid, "pw")
        self.assertEqual(cfg.sni, "t.example")

    def test_hysteria2_scheme_and_alias(self):
        for scheme in ("hysteria2", "hy2"):
            cfg = parse_share_link(f"{scheme}://pw@example.com:443?sni=h.example#h")
            self.assertEqual(cfg.protocol, "hysteria2")
            self.assertEqual(cfg.network, "hysteria2")
            self.assertEqual(cfg.sni, "h.example")

    def test_tuic(self):
        cfg = parse_share_link("tuic://uuid:pw@example.com:443?congestion_control=bbr#t")
        self.assertEqual(cfg.protocol, "tuic")
        self.assertEqual(cfg.uuid, "uuid")
        self.assertEqual(cfg.extra.get("password"), "pw")


class TransportAliasTests(unittest.TestCase):
    def test_raw_maps_to_tcp(self):
        cfg = parse_share_link("vless://u@h.example:443?type=raw&security=none#x")
        self.assertEqual(cfg.network, "tcp")

    def test_splithttp_maps_to_xhttp(self):
        cfg = parse_share_link("vless://u@h.example:443?type=splithttp&security=none#x")
        self.assertEqual(cfg.network, "xhttp")


class SubscriptionTests(unittest.TestCase):
    def test_plain_list(self):
        text = ("vless://11111111-2222-3333-4444-555555555555@a.com:443?type=tcp\n"
                "\n"
                "# comment line\n"
                "ss://" + b64("aes-256-gcm:pw@b.com:80") + "\n")
        cfgs = parse_subscription(text)
        self.assertEqual(len(cfgs), 2)

    def test_base64_blob(self):
        blob = b64("vless://11111111-2222-3333-4444-555555555555@a.com:443?type=tcp\n")
        cfgs = parse_subscription(blob)
        self.assertEqual(len(cfgs), 1)

    def test_glued_html_links(self):
        html = ('<p>see <a href="x">vless://11111111-2222-3333-4444-555555555555'
                '@a.com:443?type=tcp#one</a> and ss://' + b64("aes-256-gcm:pw@b.com:80") + "#two</p>")
        cfgs = parse_subscription(html)
        self.assertEqual(len(cfgs), 2)


class KeyStabilityTests(unittest.TestCase):
    def test_same_link_same_key(self):
        link = "vless://11111111-2222-3333-4444-555555555555@a.com:443?type=tcp#x"
        a = parse_share_link(link)
        b = parse_share_link(link)
        self.assertEqual(a.key, b.key)

    def test_different_port_different_key(self):
        a = parse_share_link("vless://u-1@a.com:443?type=tcp")
        b = parse_share_link("vless://u-1@a.com:8443?type=tcp")
        self.assertNotEqual(a.key, b.key)


class Base64HelperTests(unittest.TestCase):
    def test_urlsafe_and_padding(self):
        raw = b"\xfb\xff binary \x00 payload"
        std = base64.b64encode(raw).decode()
        urlsafe = std.replace("+", "-").replace("/", "_").rstrip("=")
        self.assertEqual(_b64decode(urlsafe), raw)


if __name__ == "__main__":
    unittest.main()
