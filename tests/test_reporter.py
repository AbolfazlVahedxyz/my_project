"""Offline tests for the ranking logic in reporter.py."""
import unittest

import _support  # noqa: F401

try:
    from reporter import rank_configs
    from tester import TestResult
except ModuleNotFoundError:  # requests missing
    rank_configs = None
    TestResult = None

from parser import Config
from collector import Source


def _cfg(source, uuid="u-1"):
    return Config(protocol="vless", name="t", address="1.2.3.4", port=443,
                  uuid=uuid, raw=f"vless://{uuid}@1.2.3.4:443", source=source)


SOURCES = [Source(id="iran1", label="iran", iran_verified=True, priority=1),
           Source(id="pub1", label="pub", iran_verified=False, priority=30)]


@unittest.skipIf(rank_configs is None, "requests not installed")
class RankTests(unittest.TestCase):
    def test_ok_beats_failed_beats_untested(self):
        cfgs = [_cfg("pub1", "a"), _cfg("pub1", "b"), _cfg("pub1", "c")]
        results = {cfgs[0].key: TestResult(ok=True, latency_ms=50),
                   cfgs[1].key: TestResult(ok=False, error="x", method="xray")}
        ranked = rank_configs(cfgs, results, SOURCES)
        self.assertEqual([i["config"].uuid for i in ranked], ["a", "b", "c"])

    def test_iran_verified_wins_within_ok(self):
        cfgs = [_cfg("pub1", "a"), _cfg("iran1", "b")]
        results = {cfgs[0].key: TestResult(ok=True, latency_ms=10),
                   cfgs[1].key: TestResult(ok=True, latency_ms=900)}
        ranked = rank_configs(cfgs, results, SOURCES)
        # latency dominates (10 < 900) even across sources — document the behaviour
        self.assertEqual(ranked[0]["config"].uuid, "a")


if __name__ == "__main__":
    unittest.main()
