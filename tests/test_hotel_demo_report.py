"""Offline-Regression: manuelle Hoteldemo darf nicht als KI-Auswahl gelten."""

from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from preview_clips import pick_suggestions, render_report_previews
from video_probe import VideoMetadata

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo" / "hotel_pexels_5498751.json"
STAGING = ROOT / "staging_app.py"


class HotelDemoReportTests(unittest.TestCase):
    def test_report_contains_two_valid_non_ai_windows(self):
        report = json.loads(DEMO.read_text(encoding="utf-8"))
        self.assertEqual(report["mode"], "manual_demo_time_windows_no_ai")
        self.assertEqual(report["video_count"], 1)
        self.assertEqual(report["source_video"]["video_id"], "5498751")
        self.assertEqual(len(pick_suggestions(report)), 2)
        windows = pick_suggestions(report)
        for window in windows:
            self.assertEqual(window["source_id"], "video-1")
            self.assertTrue(0 <= window["start_seconds"] < window["end_seconds"] < 8.5)
            self.assertLessEqual(window["end_seconds"] - window["start_seconds"], 10)
            self.assertNotIn("score", window)
        self.assertLess(windows[0]["end_seconds"], windows[1]["start_seconds"])

    @patch("preview_clips.detect_hard_cuts", return_value=())
    @patch("preview_clips._render_mp4", return_value=b"synthetic-video-mock")
    @patch("preview_clips.probe_video")
    def test_preview_pipeline_accepts_demo_report_without_api(self, probe, render, detect):
        probe.return_value = VideoMetadata(
            source_id="video-1",
            path="/tmp/dummy-hotel.mp4",
            duration_seconds=9.0,
            width=1920, height=1080, fps=25, has_audio=False,
            video_codec="h264",
        )
        report = json.loads(DEMO.read_text(encoding="utf-8"))
        result = render_report_previews([Path("/tmp/dummy-hotel.mp4")], report)
        self.assertEqual(len(result), 2)
        self.assertEqual(render.call_count, 2)
        self.assertEqual(result[0].start_seconds, 0.30)
        self.assertEqual(result[1].end_seconds, 7.60)
        self.assertIsNone(result[0].score)

    def test_staging_ui_explicitly_marks_manually_selected_demo(self):
        source = STAGING.read_text(encoding="utf-8")
        ast.parse(source, filename=str(STAGING))
        self.assertIn('LAB_BUILD = "Hoteldemo 2 | 2026-12-25"', source)
        self.assertIn('manual_demo=(report.get("mode") == "manual_demo_time_windows_no_ai")', source)
        self.assertIn('st.session_state["velocut_preview_manual_demo"] = manual_demo', source)
        self.assertIn('"Diese zwei Demo-Szenen wurden manuell für die Bedienprüfung "', source)
        self.assertIn("'Manuelle Demo-Vorschau' if manual_demo else 'Original-KI-Vorschau'", source)


    def test_verified_source_metadata_and_checksum(self):
        report = json.loads(DEMO.read_text(encoding="utf-8"))
        source = report["source_video"]
        self.assertEqual(source["verified_width"], 2560)
        self.assertEqual(source["verified_height"], 1440)
        self.assertEqual(source["verified_fps"], 25)
        self.assertAlmostEqual(source["verified_duration_seconds"], 9.13)
        self.assertEqual(len(source["sha256"]), 64)

    def test_checksum_guard_prevents_wrong_video_without_ai(self):
        import hashlib
        from hotel_demo import validate_hotel_demo_video
        from preview_clips import PreviewError

        class Uploaded:
            def __init__(self, value):
                self.value = value
            def getbuffer(self):
                return memoryview(self.value)

        report = json.loads(DEMO.read_text(encoding="utf-8"))
        good = b"synthetic-payload"
        fake = dict(report, source_video={
            **report["source_video"],
            "sha256": hashlib.sha256(good).hexdigest(),
        })
        validate_hotel_demo_video(fake, [Uploaded(good)])
        with self.assertRaisesRegex(PreviewError, "passen nicht zusammen"):
            validate_hotel_demo_video(fake, [Uploaded(b"other-video")])
        with self.assertRaisesRegex(PreviewError, "genau ein"):
            validate_hotel_demo_video(fake, [])
        with self.assertRaisesRegex(PreviewError, "Fingerabdruck"):
            validate_hotel_demo_video(dict(fake, source_video={}), [Uploaded(good)])
        # Normale KI-Berichte bleiben unberuehrt
        validate_hotel_demo_video({"mode": "cached_static_frame_visual_observations_no_audio"}, [Uploaded(b"other-video")])

    def test_staging_verifies_manual_source_before_preview(self):
        source = STAGING.read_text(encoding="utf-8")
        # In der App gibt es zwei Aufrufe der Vorschaufunktion:
        # einen beim Entwickler-Analysepfad und einen beim JSON-Import.
        # Für die Pilot-Quelle zählt ausschließlich der Importzweig.
        import_flow = source.split(
            'if st.button("🎞️ Vorschau aus gespeichertem Ergebnis erstellen"', 1
        )[1].split('clips_to_show = st.session_state.get(', 1)[0]
        self.assertIn("validate_hotel_demo_video(report, uploads)", import_flow)
        self.assertLess(
            import_flow.index("validate_hotel_demo_video(report, uploads)"),
            import_flow.index("clips = render_report_previews(paths, report)"),
        )


if __name__ == "__main__":
    unittest.main()
