"""Unit tests for the Iran+Instagram gates (no network required).

Run:  python3 -m unittest discover -s tests -v
"""
import base64
import json
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from check_sites import _interleave_by_source
from iran_check import IranChecker
from parser import Config, parse_share_link
from refresh_personal import labelled_link


def cfg(source: str, addr: str) -> Config:
    return Config(protocol="vless", name=addr, address=addr, port=443,
                  uuid="00000000-0000-0000-0000-000000000000",
                  source=source, raw=f"vless://u@{addr}:443#{addr}")


class InterleaveTest(unittest.TestCase):
    def test_every_source_gets_representation(self):
        # radikal-fast alone has 3000 configs; a flat [:10] slice would be
        # 100% radikal-fast and caa-iran would never be Iran-tested.
        configs = ([cfg("penvpn-top", f"a{i}") for i in range(3)]
                   + [cfg("radikal-fast", f"b{i}") for i in range(3000)]
                   + [cfg("caa-iran", f"c{i}") for i in range(3)])
        picked = _interleave_by_source(configs, 10)
        sources = [c.source for c in picked]
        self.assertIn("penvpn-top", sources)
        self.assertIn("caa-iran", sources)
        self.assertLessEqual(sources.count("radikal-fast"), 4)
        self.assertEqual(len(picked), 10)

    def test_priority_order_preserved_within_rounds(self):
        configs = [cfg("s1", "a"), cfg("s1", "b"), cfg("s2", "c")]
        picked = _interleave_by_source(configs, 3)
        self.assertEqual([c.address for c in picked], ["a", "c", "b"])


class IranParseTest(unittest.TestCase):
    def test_tcp_ok_payload(self):
        parsed = IranChecker._parse([{"time": 0.085}])
        self.assertTrue(parsed["ok"])
        self.assertAlmostEqual(parsed["time"], 0.085)

    def test_tcp_error_payload(self):
        parsed = IranChecker._parse([{"error": "Connection timed out"}])
        self.assertFalse(parsed["ok"])

    def test_still_running_is_none(self):
        self.assertIsNone(IranChecker._parse(None))
        self.assertIsNone(IranChecker._parse([]))


class LabelledLinkTest(unittest.TestCase):
    def test_vless_fragment_gets_ir_prefix(self):
        link = ("vless://00000000-0000-0000-0000-000000000000@1.2.3.4:443"
                "?security=reality&pbk=x#DE%20test")
        c = parse_share_link(link)
        out = labelled_link(c, 85.4)
        self.assertIn("#", out)
        frag = unquote(out.split("#", 1)[1])
        self.assertTrue(frag.startswith("[IR 85ms IG✓] DE test"), frag)
        # the connection parameters themselves must be untouched
        self.assertEqual(out.split("#")[0], link.split("#")[0])

    def test_vmess_ps_rewritten_and_roundtrips(self):
        body = base64.b64encode(json.dumps({
            "v": "2", "ps": "old name", "add": "1.2.3.4", "port": "443",
            "id": "00000000-0000-0000-0000-000000000000", "aid": "0",
            "scy": "auto", "net": "tcp", "type": "none", "host": "",
            "path": "", "tls": "", "sni": "", "alpn": "", "fp": "",
        }).encode()).decode()
        c = parse_share_link(f"vmess://{body}")
        out = labelled_link(c, 120)
        c2 = parse_share_link(out)
        self.assertIsNotNone(c2)
        self.assertTrue(c2.name.startswith("[IR 120ms IG✓] old name"), c2.name)
        self.assertEqual(c2.address, "1.2.3.4")

    def test_double_labelled_vmess_collapses_to_one_prefix(self):
        body = base64.b64encode(json.dumps({
            "v": "2", "ps": "[IR 162ms IG✓] [IR 167ms IG✓] CA test",
            "add": "1.2.3.4", "port": "18000",
            "id": "00000000-0000-0000-0000-000000000000", "aid": "0",
            "scy": "auto", "net": "tcp", "type": "none", "host": "",
            "path": "", "tls": "", "sni": "", "alpn": "", "fp": "",
        }).encode()).decode()
        c = parse_share_link(f"vmess://{body}")
        out = labelled_link(c, 100)
        self.assertEqual(parse_share_link(out).name, "[IR 100ms IG✓] CA test")

    def test_already_labelled_prefix_is_replaced_not_stacked(self):
        link = "vless://u@1.2.3.4:443#%5BIR%2085ms%20IG%E2%9C%93%5D%20x"
        c = parse_share_link(link)
        out = labelled_link(c, 42)
        frag = unquote(out.split("#", 1)[1])
        self.assertEqual(frag, "[IR 42ms IG✓] x")


if __name__ == "__main__":
    unittest.main()
