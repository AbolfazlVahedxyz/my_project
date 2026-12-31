"""Tests for the Cloudflare Worker helper scripts.

The strongest guarantee we can offer offline: build_cf_profile's UUID
derivation is byte-for-byte identical to the worker itself. When node is
available we literally extract effectiveUuid() from _worker.js and compare.
"""
import re
import shutil
import subprocess
import unittest

import _support  # noqa: F401

from derive_uuid import derive
import verdict

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent
WORKER_JS = ROOT / "v2ray_agent" / "cf_worker" / "_worker.js"
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-a[0-9a-f]{3}-[0-9a-f]{12}$")


class DeriveShapeTests(unittest.TestCase):
    def test_uuid_shape(self):
        self.assertRegex(derive("myworker.myname.workers.dev", "/"), UUID_RE)

    def test_deterministic(self):
        self.assertEqual(derive("a.b.workers.dev", "/"), derive("a.b.workers.dev", "/"))

    def test_path_changes_uuid(self):
        self.assertNotEqual(derive("a.b.workers.dev", "/"), derive("a.b.workers.dev", "/two"))


@unittest.skipUnless(shutil.which("node"), "node not available")
class DeriveMatchesWorkerTests(unittest.TestCase):
    def test_byte_for_byte(self):
        source = WORKER_JS.read_text(encoding="utf-8")
        m = re.search(r"(async function effectiveUuid.*?\n}\n)", source, re.S)
        self.assertIsNotNone(m, "effectiveUuid not found in _worker.js")
        body = m.group(1)
        harness = (
            "const enc = new TextEncoder();\n"
            + body
            + "\neffectiveUuid({UUID: '', PATH: '/'}, {url: 'https://myworker.myname.workers.dev/'})"
              ".then(u => process.stdout.write(u));\n"
        )
        out = subprocess.run(["node", "-e", harness], capture_output=True,
                             text=True, check=True).stdout.strip()
        self.assertEqual(derive("myworker.myname.workers.dev", "/"), out)


class VerdictTests(unittest.TestCase):
    def test_grab_finds_value(self):
        text = "== generate_204 ==\n204\n== tiktok ==\n512000 B\n"
        self.assertEqual(verdict.grab(text, "generate_204"), "204")
        self.assertEqual(verdict.grab(text, "tiktok"), "512000")

    def test_grab_missing_returns_dash(self):
        self.assertEqual(verdict.grab("nothing here", "google"), "—")


if __name__ == "__main__":
    unittest.main()
