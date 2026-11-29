"""Originalvideo-Export ohne neue KI-Analyse: Validierung und echte MP4s."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from manual_editor import ClipEdit, EditorError, validate_original_export_edits
from reel_export import ReelExportError, ReelSegment, render_test_reel

# Bewusst keine abspielbare Datei: Ein erfolgreicher Originalexport beweist,
# dass nicht versehentlich die 720px-Vorschauclip-Bytes als Quelle dienen.
FAKE_MP4 = bytes((0, 0, 0, 24)) + b"ftypisom0000"


def scenes(first=(0.5, 1.5), second=(1.75, 2.75)):
    return [
        ReelSegment("video-1", first[0], first[1], FAKE_MP4),
        ReelSegment("video-1", second[0], second[1], FAKE_MP4),
    ]


class OriginalExportPreflightTests(unittest.TestCase):
    @patch("reel_export.subprocess.run")
    def test_bad_path_list_rejected_before_ffmpeg(self, run):
        for value in ([], [Path("/not-a-file.mp4")], "a.mp4", True, {}):
            with self.subTest(value=repr(value)):
                with self.assertRaises(ReelExportError):
                    render_test_reel(scenes(), original_video_paths=value)
        run.assert_not_called()

    def test_preview_mode_uses_existing_default(self):
        from inspect import signature
        self.assertIsNone(signature(render_test_reel).parameters[
            "original_video_paths"
        ].default)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "FFmpeg/FFprobe erforderlich")
class OriginalExportFFmpegTests(unittest.TestCase):
    def make_source(self, folder, *, audio=False, resolution="1280x720"):
        file = folder / ("camera_with_sound.mp4" if audio else "camera.mp4")
        cmd = [
            shutil.which("ffmpeg"), "-hide_banner", "-nostdin",
            "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", f"testsrc2=s={resolution}:r=24:d=3",
        ]
        if audio:
            cmd += [
                "-f", "lavfi", "-i",
                "sine=frequency=440:sample_rate=48000:duration=3",
            ]
        cmd += ["-c:v", "mpeg4", "-q:v", "4", "-threads", "2"]
        cmd += ["-c:a", "aac"] if audio else ["-an"]
        cmd.append(str(file))
        made = subprocess.run(cmd, capture_output=True, timeout=50, check=False)
        self.assertEqual(made.returncode, 0, made.stderr)
        return file

    def inspect(self, path):
        probe = subprocess.run(
            [shutil.which("ffprobe"), "-v", "error",
             "-show_entries",
             "stream=codec_type,width,height,nb_frames:format=duration",
             "-of", "json", str(path)],
            capture_output=True, text=True, timeout=20, check=False,
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        return json.loads(probe.stdout)

    def test_direct_1080p_cut_from_source_preserves_timestamps(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path = self.make_source(folder)
            out = folder / "result.mp4"
            out.write_bytes(render_test_reel(
                scenes(), original_video_paths=[path],
                output_resolution="full_hd", background_mode="black",
                title_text="Berge", cta_text="Mehr",
                design_template="modern", safe_area_mode="social",
                timeout_seconds=240,
            ))
            data = self.inspect(out)
            self.assertEqual(
                (data["streams"][0]["width"], data["streams"][0]["height"]),
                (1080, 1920),
            )
            self.assertAlmostEqual(float(data["format"]["duration"]), 2, delta=0.1)
            self.assertEqual(int(data["streams"][0]["nb_frames"]), 48)
            done = subprocess.run(
                [shutil.which("ffmpeg"), "-hide_banner", "-nostdin",
                 "-loglevel", "error", "-xerror", "-i", str(out),
                 "-f", "null", "-"],
                capture_output=True, timeout=60, check=False,
            )
            self.assertEqual(done.returncode, 0, done.stderr)

    def test_original_audio_cut_and_fade(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path = self.make_source(folder, audio=True, resolution="640x360")
            out = folder / "audio_result.mp4"
            out.write_bytes(render_test_reel(
                scenes(), original_video_paths=[path],
                output_resolution="standard", background_mode="black",
                transition_mode="fade", fade_duration_seconds=0.5,
                audio_mode="original", timeout_seconds=150,
            ))
            data = self.inspect(out)
            self.assertAlmostEqual(float(data["format"]["duration"]), 1.5, delta=0.1)
            self.assertEqual(
                [stream["codec_type"] for stream in data["streams"]],
                ["video", "audio"],
            )

    def test_wrong_source_id_and_out_of_bounds_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_source(Path(directory), resolution="640x360")
            with self.assertRaisesRegex(ReelExportError, "Reihenfolge"):
                render_test_reel(
                    [ReelSegment("video-2", .1, 1.1, FAKE_MP4),
                     ReelSegment("video-2", 1.5, 2.5, FAKE_MP4)],
                    original_video_paths=[path],
                )
            with self.assertRaisesRegex(ReelExportError, "außerhalb"):
                render_test_reel(
                    scenes(second=(2.5, 3.5)), original_video_paths=[path],
                )

    def test_changed_edit_requires_shot_boundary_check_without_preview_transcode(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_source(Path(directory), resolution="640x360")
            edits = [
                ClipEdit("video-1", .5, 1.5, .5, 1.5, FAKE_MP4),
                ClipEdit("video-1", 1.8, 2.8, 1.75, 2.75, FAKE_MP4),
            ]
            with patch("manual_editor.detect_hard_cuts", return_value=(2.1,)):
                with self.assertRaisesRegex(EditorError, "harten Bildwechsel"):
                    validate_original_export_edits(edits, [path])
            with (
                patch("manual_editor.detect_hard_cuts", return_value=()),
                patch("manual_editor._render_mp4") as old_preview,
            ):
                validate_original_export_edits(edits, [path])
                old_preview.assert_not_called()


class OriginalExportStagingContractTests(unittest.TestCase):
    def test_safeguards_cache_and_button(self):
        app = (Path(__file__).resolve().parents[1] / "staging_app.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("Originalvideos (mehr Bilddetails, Test)", app)
        self.assertIn("originals_match = _uploads_still_match_preview(uploads)", app)
        self.assertIn("or not originals_match", app)
        self.assertIn('"invalid_originals" if reel_from_original else "preview"', app)
        self.assertIn("original_video_paths=original_paths", app)
        self.assertIn("validate_original_export_edits(edits_for_reel, original_paths)", app)
        self.assertIn("'_original' if reel_from_original else ''", app)
        self.assertIn("for edit in edits_for_reel", app)


if __name__ == "__main__":
    unittest.main()
