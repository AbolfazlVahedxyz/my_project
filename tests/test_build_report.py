"""Tests for the vpn_merge report builder (pure HTML/markdown parsing)."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_report", ROOT / "vpn_merge" / "build_report.py")
br = importlib.util.module_from_spec(spec)
spec.loader.exec_module(br)


class PartsTests(unittest.TestCase):
    def test_parses_vless_line(self):
        line = ("vless://11111111-2222-3333-4444-555555555555@1.2.3.4:443?type=tcp"
                "#[IR%2088ms%20IG%E2%9C%93]%20NL%20%F0%9F%87%B3%F0%9F%87%B1%20%7C%20CODE12")
        p = br.parts(line)
        self.assertEqual(p["proto"], "vless")
        self.assertEqual(p["host"], "1.2.3.4")
        self.assertEqual(p["port"], "443")
        self.assertEqual(p["ping"], 88)
        self.assertEqual(p["ig"], "✓")

    def test_line_without_fragment(self):
        p = br.parts("ss://method:pw@5.6.7.8:8388")
        self.assertEqual(p["host"], "5.6.7.8")
        self.assertEqual(p["ping"], None)


if __name__ == "__main__":
    unittest.main()
