"""Offline tests for vpn_merge / merge_configs.py pure helpers."""
import unittest

import _support  # noqa: F401

import merge_configs as mc


class Base64Tests(unittest.TestCase):
    def test_b64pad(self):
        self.assertEqual(mc.b64pad("abc"), "abc=")
        self.assertEqual(mc.b64pad("abcd"), "abcd")

    def test_decode_any_roundtrip(self):
        import base64
        raw = b"\xfb\xff\x00binary"
        urlsafe = base64.urlsafe_b64encode(raw).decode().rstrip("=")
        self.assertEqual(mc.b64decode_any(urlsafe), raw)


class PortTests(unittest.TestCase):
    def test_valid_ports(self):
        self.assertTrue(mc.ok_port(443))
        self.assertTrue(mc.ok_port("8080"))

    def test_invalid_ports(self):
        self.assertFalse(mc.ok_port(0))
        self.assertFalse(mc.ok_port(65536))
        self.assertFalse(mc.ok_port("nope"))


class RemarkTests(unittest.TestCase):
    def test_sanitize_remark_replaces_garbage(self):
        remark = mc.sanitize_remark("!!!", "example.com", 443, "vless")
        self.assertIn("example.com", remark)

    def test_remark_from_uses_flag(self):
        remark = mc.remark_from("1.2.3.4", 443, "vless", "🇺🇸")
        self.assertIn("🇺🇸", remark)


class ParseUriTests(unittest.TestCase):
    def test_vless_parse_and_key(self):
        cfg = mc.parse_uri(
            "vless://11111111-2222-3333-4444-555555555555@1.2.3.4:443"
            "?type=tcp&security=reality&pbk=PBK&sid=SID&sni=www.cloudflare.com#n")
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg.proto, "vless")
        self.assertEqual(cfg.host, "1.2.3.4")
        self.assertEqual(cfg.port, 443)

    def test_garbage_returns_none(self):
        self.assertIsNone(mc.parse_uri("vless://"))
        self.assertIsNone(mc.parse_uri("not-a-link"))


if __name__ == "__main__":
    unittest.main()
