"""Kostenlose technische Staging-Video-Prüfung ohne OpenAI-API."""

import unittest
from pathlib import Path
from unittest.mock import patch

from staging_preflight import VideoPreflightError, inspect_videos
from candidate_windows import generate_analysis_windows
from video_probe import VideoMetadata


def fake_metadata(source_id="video-1", duration=9.4):
    return VideoMetadata(
        source_id=source_id,
        path="/tmp/example.mp4",
        duration_seconds=duration,
        width=1920, height=1080,
        fps=30.0, has_audio=False, video_codec="h264",
    )


class PreflightTests(unittest.TestCase):
    @patch("staging_preflight.probe_video")
    def test_short_video_reports_duration(self, probe):
        probe.return_value = fake_metadata(duration=9.4)
        result = inspect_videos([Path("source.mp4")])
        self.assertEqual(result[0].duration_seconds, 9.4)
        probe.assert_called_once_with(Path("source.mp4"), source_id="video-1")

    @patch("staging_preflight.probe_video")
    def test_long_video_explains_60_second_limit(self, probe):
        probe.return_value = fake_metadata(duration=85.6)
        with self.assertRaisesRegex(VideoPreflightError, "85.6 Sekunden"):
            inspect_videos([Path("source.mp4")])

    @patch("staging_preflight.probe_video")
    def test_two_videos_keep_correct_source_numbers(self, probe):
        def make_metadata(path, source_id):
            return fake_metadata(source_id=source_id, duration=9.4)
        probe.side_effect = make_metadata
        result = inspect_videos([Path("a.mp4"), Path("b.mp4")])
        self.assertEqual([x.source_id for x in result], ["video-1", "video-2"])

    @patch("staging_preflight.probe_video")
    def test_three_full_minute_videos_fit_exactly_in_24_windows(self, probe):
        def make_metadata(path, source_id):
            return fake_metadata(source_id=source_id, duration=60.0)
        probe.side_effect = make_metadata
        infos = inspect_videos([Path("1.mp4"), Path("2.mp4"), Path("3.mp4")])
        self.assertEqual(len(infos), 3)
        plans = [
            generate_analysis_windows(x.source_id, x.duration_seconds, video_count=3)
            for x in infos
        ]
        self.assertEqual([len(x) for x in plans], [8, 8, 8])
        self.assertEqual(sum(map(len, plans)), 24)
        for plan in plans:
            self.assertEqual(plan[0].start_seconds, 0)
            self.assertEqual(plan[-1].end_seconds, 60)
            for first, second in zip(plan, plan[1:]):
                self.assertLessEqual(
                    second.start_seconds, first.end_seconds,
                    "Der gesamte Videoinhalt muss ohne Zeitluecken abgedeckt sein",
                )

    @patch("staging_preflight.probe_video")
    def test_long_video_is_rejected_without_api(self, probe):
        probe.return_value = fake_metadata(duration=61.0)
        with self.assertRaises(VideoPreflightError):
            inspect_videos([Path("over.mp4")])

    @patch("staging_preflight.probe_video")
    def test_zero_uploaded_videos_rejected(self, probe):
        with self.assertRaisesRegex(VideoPreflightError, "1 bis 3"):
            inspect_videos([])
        probe.assert_not_called()


if __name__ == "__main__":
    unittest.main()
