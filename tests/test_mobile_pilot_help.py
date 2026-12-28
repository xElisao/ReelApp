"""Offline-Regression: mobile Pilot-Kurzanleitung ist sichtbar und sicher."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path


STAGING = Path(__file__).resolve().parents[1] / "staging_app.py"


class MobilePilotGuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.code = STAGING.read_text(encoding="utf-8")

    def test_streamlit_staging_source_compiles(self):
        ast.parse(self.code, filename=str(STAGING))

    def test_guide_shown_after_access_gate_and_before_video_upload(self):
        password_guard = self.code.index('if access_role is None:')
        guide = self.code.index('with st.expander(\n    "📱 Erste Schritte am Handy')
        upload = self.code.index('uploads = st.file_uploader(')
        self.assertLess(password_guard, guide)
        self.assertLess(guide, upload)
        self.assertIn('expanded=is_pilot', self.code[guide:upload])
        self.assertIn('LAB_BUILD = "KI-Fehlerdiagnose 1 | 2026-12-28"', self.code)

    def test_guide_mentions_files_zip_json_and_manual_demo(self):
        guide = self.code.split('with st.expander(\n    "📱 Erste Schritte am Handy', 1)[1]
        guide = guide.split('uploads = st.file_uploader(', 1)[0]
        for phrase in (
            "manuell gewählte Ausschnitte", "Dateien sichern",
            "Dateien", "Durchsuchen", "nicht aus Fotos",
            "Szenen-Vorschau ohne neue KI-Analyse",
            "Vorschau aus gespeichertem Ergebnis erstellen",
            "9:16", "Originalvideo", "Freiwilliger Markttest",
            "keine OpenAI-API-Kosten",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, guide)
        self.assertNotIn("analyze_files(", guide)
        self.assertNotIn("OpenAI()", guide)

    def test_mismatch_error_has_mobile_specific_hint(self):
        block = self.code.split(
            'except (ValueError, PreviewError, UnicodeError, json.JSONDecodeError) as exc:', 1
        )[1].split('except Exception as exc:', 1)[0]
        self.assertIn('isinstance(exc, PreviewError)', block)
        self.assertIn('Video und Demo-JSON passen nicht zusammen', block)
        self.assertIn("entpackten Ordner", block)
        self.assertIn("Fotomediathek", block)
        self.assertIn("st.info(", block)

    def test_no_bypass_of_security_or_paid_api_gate(self):
        self.assertIn(
            'if not is_pilot and st.button("🤖 Inhalt und Wunsch analysieren", type="primary"):',
            self.code,
        )
        self.assertIn("validate_hotel_demo_video(report, uploads)", self.code)
        self.assertIn("if access_role is None:", self.code)
        self.assertIn("st.stop()\n\nif st.sidebar.button", self.code)


if __name__ == "__main__":
    unittest.main()
