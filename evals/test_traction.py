#!/usr/bin/env python3
"""Synthetic fixtures only. No real account data or network."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from traction import analyze

def row(post, **overrides):
    item = dict(account="example", post_id=str(post), format="carousel", distribution="organic",
                cohort="baseline", published_at="2026-01-01T00:00:00+00:00",
                observed_at="2026-01-03T00:00:00+00:00", reach="100",
                likes="10", shares="2", saves="0", follows="", non_follower_reach="50")
    item.update(overrides)
    return item

class TractionTest(unittest.TestCase):
    def test_unknown_not_zero_and_real_zero_kept(self):
        m = analyze([row(1), row(2, shares="", saves="2")])["cohorts"][0]["metrics"]
        self.assertEqual(m["shares"], {"n": 1, "median": 2.0})
        self.assertEqual(m["saves"], {"n": 2, "median": 1.0})
        self.assertEqual(m["follows"], {"n": 0, "median": None})

    def test_rate_is_per_post_not_ratio_of_sums(self):
        m = analyze([row(1, reach="100", shares="2"),
                     row(2, reach="1000", shares="5")])["cohorts"][0]["metrics"]
        self.assertEqual(m["shares_per_1000_reach"]["median"], 12.5)

    def test_reach_placeholder_excluded(self):
        out = analyze([row(1, reach="0")])
        self.assertEqual(out["cohorts"][0]["metrics"]["reach"]["n"], 0)
        self.assertEqual(out["cohorts"][0]["metrics"]["shares_per_1000_reach"]["n"], 0)
        self.assertTrue(out["warnings"])

    def test_invalid_non_follower_excluded(self):
        out = analyze([row(1, non_follower_reach="101")])
        self.assertEqual(out["cohorts"][0]["metrics"]["non_follower_reach_pct"]["n"], 0)

    def test_separate_account_format_distribution_and_window(self):
        out = analyze([row(1), row(2, account="other"), row(3, format="reel"),
                       row(4, distribution="collab"), row(5, observed_at="2026-01-08T00:00:00+00:00"),
                       row(6, observed_at="2026-02-01T00:00:00+00:00"), row(7, cohort="test")])
        self.assertEqual(len(out["cohorts"]), 7)

    def test_small_samples_and_historical_not_comparable(self):
        self.assertNotIn("reach", analyze([row(i) for i in range(4)])["cohorts"][0]["comparable_metrics"])
        c = analyze([row(i) for i in range(5)])["cohorts"][0]
        self.assertIn("reach", c["comparable_metrics"])
        self.assertNotIn("follows", c["comparable_metrics"])
        old = analyze([row(i, observed_at="2026-02-01T00:00:00+00:00") for i in range(5)])
        self.assertEqual(old["cohorts"][0]["comparable_metrics"], [])

    def test_duplicate_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplikat"):
            analyze([row(1), row(1)])

    def test_bad_metric_rejected(self):
        with self.assertRaisesRegex(ValueError, "baris 2"):
            analyze([row(1, shares="-1")])
        with self.assertRaisesRegex(ValueError, "baris 2"):
            analyze([row(1, reach="nan")])

    def test_wrong_dates_rejected(self):
        with self.assertRaisesRegex(ValueError, "zona waktu"):
            analyze([row(1, observed_at="2026-01-03T00:00:00")])
        with self.assertRaisesRegex(ValueError, "mendahului"):
            analyze([row(1, observed_at="2025-12-31T00:00:00Z")])

if __name__ == "__main__":
    unittest.main()
