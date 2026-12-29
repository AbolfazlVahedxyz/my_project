"""Tests for personal_agent gates + server + installer (no network)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import check_sites
from parser import parse_share_link


LINK = ("vless://00000000-0000-0000-0000-000000000000@1.2.3.4:443"
        "?security=reality&sni=www.microsoft.com&fp=chrome"
        "&pbk=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA&sid=01"
        "&type=tcp#test")


class FakeProc:
    def terminate(self):
        pass

    def wait(self, timeout=None):
        return 0

    def kill(self):
        pass


def _run_ig(check_results):
    cfg = parse_share_link(LINK)
    ok = {"ok": True, "code": 200, "ms": 300, "bytes": 100000, "marker": True}
    bad = {"ok": False, "code": 403, "ms": 300, "bytes": 900, "marker": False}
    seq = [ok if r else bad for r in check_results]
    with mock.patch.object(check_sites.subprocess, "Popen",
                           return_value=FakeProc()), \
         mock.patch.object(check_sites, "_wait_port", return_value=True), \
         mock.patch.object(check_sites, "_latency", return_value=(120, 10)), \
         mock.patch.object(check_sites, "_exit_country",
                           return_value=("DE", "5.6.7.8")), \
         mock.patch.object(check_sites, "_check_site", side_effect=seq):
        return check_sites.test_config_instagram(
            "xray-stub", cfg, timeout=5, confirmations=2)


class DoubleConfirmTest(unittest.TestCase):
    def test_both_instagram_fetches_must_pass(self):
        res, reason = _run_ig([True, True])
        self.assertIsNotNone(res, reason)
        self.assertEqual(len(res["sites"]["instagram_attempts"]), 2)
        self.assertEqual(res["exit_country"], "DE")

    def test_second_fetch_failure_rejects(self):
        res, reason = _run_ig([True, False])
        self.assertIsNone(res)
        self.assertEqual(reason, "site:instagram")

    def test_first_fetch_failure_rejects_immediately(self):
        res, reason = _run_ig([False, True])
        self.assertIsNone(res)
        self.assertEqual(reason, "site:instagram")


class ServeSmokeTest(unittest.TestCase):
    def test_health_and_index_and_sub(self):
        import personal_agent
        from http.server import ThreadingHTTPServer
        server = ThreadingHTTPServer(("127.0.0.1", 0), personal_agent.make_handler())
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/health.json", timeout=5) as r:
                health = json.loads(r.read().decode("utf-8"))
            self.assertTrue(health["ok"])
            self.assertGreaterEqual(health["count"], 1)
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/", timeout=5) as r:
                page = r.read().decode("utf-8")
            self.assertIn("/sub.txt", page)
            self.assertIn("کانفیگ اختصاصی", page)
        finally:
            server.shutdown()


@unittest.skipUnless(shutil.which("bash"), "bash required")
class SetupShTest(unittest.TestCase):
    def test_dry_run_builds_parseable_config_and_sub(self):
        root = Path(__file__).resolve().parent.parent
        setup = root / "personal_server" / "setup.sh"
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            stub = td / "xray"
            stub.write_text(
                "#!/bin/sh\n"
                "case \"$1\" in\n"
                " uuid) echo 11111111-2222-3333-4444-555555555555 ;;\n"
                " x25519) printf 'PrivateKey: PRIVKEYSTUB\\nPublicKey: PUBKEYSTUB\\n' ;;\n"
                " version) echo 'Xray stub' ;;\n"
                " *) exit 1 ;;\n"
                "esac\n")
            stub.chmod(0o755)
            env = dict(os.environ)
            env.update({
                "STATE_DIR": str(td / "state"),
                "SUB_DIR": str(td / "sub"),
                "XRAY_BIN": str(stub),
                "SERVER_IP": "203.0.113.9",
                "DRY_RUN": "1",
            })
            script = (
                f'source "{setup}" && '
                'mkdir -p "$STATE_DIR" "$SUB_DIR" && '
                'gen_credentials "$(xray_bin)" && '
                'write_config && write_sub "$(server_ip)"'
            )
            r = subprocess.run(["bash", "-c", script], env=env,
                               capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            cfg = json.loads((td / "state" / "config.json").read_text())
            self.assertEqual(
                cfg["inbounds"][0]["settings"]["clients"][0]["id"],
                "11111111-2222-3333-4444-555555555555")
            links = (td / "sub" / "sub.txt").read_text().splitlines()
            self.assertEqual(len(links), 2)
            for ln in links:
                self.assertIsNotNone(parse_share_link(ln), ln)


if __name__ == "__main__":
    unittest.main()
