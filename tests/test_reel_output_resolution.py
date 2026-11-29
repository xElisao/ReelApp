"""Optionaler 1080x1920-Reel-Export ohne Änderung am Standard."""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

from reel_export import (
    EXPORT_RESOLUTIONS, ReelExportError, ReelSegment,
    _wrap_social_text, render_test_reel,
)

FAKE_MP4 = bytes((0, 0, 0, 24)) + b"ftypisom0000"


def fake_segments():
    return [ReelSegment("one", 0, 1, FAKE_MP4),
            ReelSegment("two", 0, 1, FAKE_MP4)]


def logo_bytes():
    image = Image.new("RGBA", (120, 80), (0, 0, 0, 0))
    ImageDraw.Draw(image).rectangle((10, 10, 110, 70), fill=(255, 255, 0, 255))
    output = io.BytesIO()
    image.save(output, "PNG")
    return output.getvalue()


class ExportResolutionValidationTests(unittest.TestCase):
    def test_strict_whitelist_blocks_ffmpeg_injection_and_invalid_modes(self):
        self.assertEqual(EXPORT_RESOLUTIONS, {
            "standard": (540, 960), "full_hd": (1080, 1920),
        })
        for mode in (None, 1080, False, "", "FULL_HD",
                     "full_hd:scale=9999", {}, []):
            with self.subTest(mode=repr(mode)):
                with patch("reel_export.subprocess.run") as mocked:
                    with self.assertRaisesRegex(ReelExportError, "Exportauflösung"):
                        render_test_reel(fake_segments(), output_resolution=mode)
                    mocked.assert_not_called()

    def test_default_graph_remains_unchanged(self):
        commands = []
        def fake_run(command, *, capture_output, check, timeout):
            commands.append(command)
            Path(command[-1]).write_bytes(FAKE_MP4)
            return subprocess.CompletedProcess(command, 0, b"", b"")
        with (
            patch("reel_export.shutil.which", return_value="/usr/bin/ffmpeg"),
            patch("reel_export.subprocess.run", side_effect=fake_run),
        ):
            render_test_reel(fake_segments(), title_text="Berge",
                             cta_text="Mehr", design_template="modern",
                             safe_area_mode="social")
        graph = commands[0][commands[0].index("-filter_complex") + 1]
        self.assertIn("scale=540:960:force_original_aspect_ratio=increase", graph)
        self.assertIn("x=72:y=355", graph)
        self.assertIn("y=595-text_h", graph)
        self.assertNotIn("reel_scaled_logo", graph)
        self.assertEqual(commands[0][commands[0].index("-crf") + 1], "28")

    def test_hd_graph_scales_scene_text_and_logo_consistently(self):
        commands = []
        def fake_run(command, *, capture_output, check, timeout):
            commands.append(command)
            Path(command[-1]).write_bytes(FAKE_MP4)
            return subprocess.CompletedProcess(command, 0, b"", b"")
        with (
            patch("reel_export.shutil.which", return_value="/usr/bin/ffmpeg"),
            patch("reel_export.subprocess.run", side_effect=fake_run),
        ):
            render_test_reel(fake_segments(), title_text="Berge", cta_text="Mehr",
                             logo_png_bytes=logo_bytes(), brand_color="#245582",
                             design_template="modern", safe_area_mode="social",
                             output_resolution="full_hd")
        cmd = commands[0]
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("scale=1080:1920:force_original_aspect_ratio=increase", graph)
        self.assertIn("crop=1080:1920", graph)
        self.assertIn("fontsize=52", graph)
        self.assertIn("boxborderw=20:line_spacing=10:x=144:y=710", graph)
        self.assertIn("y=1190-text_h", graph)
        self.assertIn("scale=iw*2:ih*2:flags=lanczos[reel_scaled_logo]", graph)
        self.assertIn("overlay=x=144:y=304", graph)
        self.assertEqual(cmd[cmd.index("-crf") + 1], "24")
        self.assertEqual(_wrap_social_text("W" * 56, 52, max_width=560),
                         _wrap_social_text("W" * 56, 26, max_width=280))

    def test_ui_cache_and_download_include_quality_option(self):
        app = (Path(__file__).resolve().parents[1] / "staging_app.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("velocut_reel_quality_{preview_identifier}", app)
        self.assertIn("reel_safe_area_mode, reel_output_resolution", app)
        self.assertIn("output_resolution=reel_output_resolution", app)
        self.assertIn("'_1080p' if reel_output_resolution == 'full_hd'", app)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "FFmpeg/FFprobe erforderlich")
class ExportResolutionFFmpegTests(unittest.TestCase):
    def test_real_hd_mp4_with_social_text_logo_and_brand_color(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            clips = []
            for i, color in enumerate(("red", "blue")):
                source = folder / f"clip{i}.mp4"
                cmd = [shutil.which("ffmpeg"), "-hide_banner", "-nostdin",
                       "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                       f"color=c={color}:s=160x90:r=24:d=1", "-an",
                       "-c:v", "mpeg4", "-q:v", "4", str(source)]
                done = subprocess.run(cmd, capture_output=True, timeout=30,
                                      check=False)
                self.assertEqual(done.returncode, 0, done.stderr)
                clips.append(ReelSegment(f"video{i}", 0, 1, source.read_bytes()))
            target = folder / "test_1080p.mp4"
            target.write_bytes(render_test_reel(
                clips, background_mode="black", title_text="Berge erleben",
                cta_text="Mehr entdecken", logo_png_bytes=logo_bytes(),
                brand_color="#245582", design_template="modern",
                safe_area_mode="social", output_resolution="full_hd",
                timeout_seconds=180,
            ))
            done = subprocess.run([
                shutil.which("ffprobe"), "-v", "error",
                "-show_entries",
                "stream=codec_type,width,height,nb_frames:format=duration",
                "-of", "json", str(target),
            ], capture_output=True, text=True, timeout=30, check=False)
            self.assertEqual(done.returncode, 0, done.stderr)
            meta = json.loads(done.stdout)
            self.assertAlmostEqual(float(meta["format"]["duration"]), 2, delta=0.01)
            self.assertEqual(int(meta["streams"][0]["nb_frames"]), 48)
            self.assertEqual(
                (meta["streams"][0]["width"], meta["streams"][0]["height"]),
                (1080, 1920),
            )
            self.assertEqual(
                [stream["codec_type"] for stream in meta["streams"]],
                ["video"],
            )
            # Farbige Titelbox unter dem scharfen 16:9-Bildrand (y≈656).
            sample = subprocess.run([
                shutil.which("ffmpeg"), "-hide_banner", "-nostdin",
                "-loglevel", "error", "-ss", "0.5", "-i", str(target),
                "-frames:v", "1", "-vf",
                "crop=2:2:130:695,format=rgb24",
                "-f", "rawvideo", "pipe:1",
            ], capture_output=True, timeout=30, check=False)
            self.assertEqual(sample.returncode, 0, sample.stderr)
            self.assertGreaterEqual(len(sample.stdout), 3)
            r, g, b = sample.stdout[:3]
            self.assertLess(r, 85)
            self.assertGreater(b, r)


if __name__ == "__main__":
    unittest.main()
