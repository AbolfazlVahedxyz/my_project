"""Integrity checks for the source registry — no network required."""
import unittest

import _support  # noqa: F401

try:
    from sources import SOURCES
except ModuleNotFoundError:  # requests missing
    SOURCES = None

VALID_KINDS = {"github_contents", "http", "github_search"}


@unittest.skipIf(SOURCES is None, "requests not installed")
class RegistryTests(unittest.TestCase):
    def test_ids_are_unique(self):
        ids = [s.id for s in SOURCES]
        self.assertEqual(len(ids), len(set(ids)), "duplicate source ids: %s" %
                         [i for i in ids if ids.count(i) > 1])

    def test_kinds_and_required_fields(self):
        for s in SOURCES:
            self.assertIn(s.kind, VALID_KINDS, s.id)
            if s.kind in ("github_contents",):
                self.assertTrue(s.repo and s.path, s.id)
            elif s.kind == "http":
                self.assertTrue(s.url.startswith("http"), s.id)
            elif s.kind == "github_search":
                self.assertTrue(s.query, s.id)
            self.assertIsInstance(s.priority, int, s.id)
            self.assertIsInstance(s.enabled, bool, s.id)

    def test_at_least_one_iran_verified_source(self):
        self.assertTrue(any(s.iran_verified and s.enabled for s in SOURCES))

    def test_at_least_one_enabled_source(self):
        self.assertTrue(any(s.enabled for s in SOURCES))


if __name__ == "__main__":
    unittest.main()
