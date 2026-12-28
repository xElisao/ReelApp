"""Regression: Mehrvideo-Analyse deckt drei Minuten ohne zeitliche Luecken ab."""

from __future__ import annotations

import unittest
from pathlib import Path

from candidate_windows import (
    ANALYSIS_MAX_WINDOWS, ANALYSIS_WINDOW_SECONDS,
    generate_analysis_windows,
)


class MultipleVideoCoverageTests(unittest.TestCase):
    def test_three_one_minute_sources_are_fully_covered(self):
        plans = [
            generate_analysis_windows(f"video-{i}", 60.0, video_count=3)
            for i in range(1, 4)
        ]
        self.assertEqual(sum(map(len, plans)), 24)
        self.assertEqual(ANALYSIS_MAX_WINDOWS, 24)
        self.assertEqual(ANALYSIS_WINDOW_SECONDS, 8.0)
        for i, windows in enumerate(plans, 1):
            self.assertEqual(len(windows), 8)
            self.assertEqual(windows[0].start_seconds, 0)
            self.assertEqual(windows[-1].end_seconds, 60.0)
            self.assertTrue(all(w.source_id == f"video-{i}" for w in windows))
            self.assertTrue(all(w.end_seconds - w.start_seconds <= 8 for w in windows))
            for a, b in zip(windows, windows[1:]):
                self.assertLessEqual(b.start_seconds, a.end_seconds)

    def test_mixed_durations_remain_continuous(self):
        for durations in ((12, 35, 54), (59.8, 41, 12)):
            total = 0
            for idx, duration in enumerate(durations, 1):
                windows = generate_analysis_windows(
                    f"video-{idx}", duration, video_count=3,
                )
                total += len(windows)
                self.assertEqual(windows[0].start_seconds, 0)
                self.assertEqual(windows[-1].end_seconds, duration)
                self.assertTrue(all(
                    next_one.start_seconds <= prev.end_seconds
                    for prev, next_one in zip(windows, windows[1:])
                ))
            self.assertLessEqual(total, 24)

    def test_single_and_two_video_quality_keeps_overlapping_windows(self):
        for count in (1, 2):
            windows = generate_analysis_windows("video-1", 60, video_count=count)
            self.assertGreater(len(windows), 8)
            self.assertEqual(windows[-1].end_seconds, 60)
            self.assertTrue(all(
                a.end_seconds > b.start_seconds
                for a, b in zip(windows, windows[1:])
            ))

    def test_reject_invalid_source_count(self):
        for count in (0, 4, True):
            with self.subTest(count=count), self.assertRaises(ValueError):
                generate_analysis_windows("video-1", 30, video_count=count)

    def test_preflight_and_paid_pipeline_share_identical_window_plan(self):
        root = Path(__file__).resolve().parents[1]
        preflight = (root / "staging_preflight.py").read_text(encoding="utf-8")
        pipeline = (root / "prototype_intent.py").read_text(encoding="utf-8")
        self.assertIn("generate_analysis_windows(", preflight)
        self.assertIn("generate_analysis_windows(", pipeline)
        self.assertIn("video_count=len(metadata)", preflight)
        self.assertIn("video_count=len(metadata)", pipeline)


if __name__ == "__main__":
    unittest.main()
