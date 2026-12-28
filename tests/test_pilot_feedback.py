"""Offline-Regressionstests für die freiwillige Marktpilot-Rückmeldung."""

from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

from pilot_feedback import (
    PILOT_GROUPS, PRICE_BANDS, PAID_TRIAL_CHOICES,
    MAX_NOTE_LENGTH, build_pilot_feedback,
)

APP = Path(__file__).resolve().parents[1] / "staging_app.py"


def valid(**changes):
    values = dict(
        group=PILOT_GROUPS[0],
        completion="Ohne Hilfe abgeschlossen",
        usefulness=5,
        scene_quality=4,
        simplicity=4,
        paid_trial="Vielleicht",
        monthly_price="10–19 €",
        note="Die Titel waren verständlich.",
    )
    values.update(changes)
    return values


class PilotFeedbackTests(unittest.TestCase):
    def test_roundtrip_contains_no_video_identifier_or_contact_field(self):
        feedback = build_pilot_feedback(**valid())
        self.assertEqual(feedback["schema_version"], 1)
        self.assertEqual(feedback["pilot_group"], PILOT_GROUPS[0])
        self.assertEqual(feedback["ratings_1_to_5"]["scene_selection"], 4)
        self.assertEqual(feedback["would_consider_paid_trial"], "Vielleicht")
        decoded = json.loads(json.dumps(feedback, ensure_ascii=False))
        self.assertEqual(decoded, feedback)
        self.assertFalse(any(
            any(secret in key for secret in ("email", "video", "hash", "session", "filename", "ip"))
            for key in feedback
        ))

    def test_invalid_ratings_rejected_including_boolean(self):
        for field in ("usefulness", "scene_quality", "simplicity"):
            for value in (0, 6, True, 2.5, None, "5", -1):
                with self.subTest(field=field, value=value):
                    with self.assertRaises(ValueError):
                        build_pilot_feedback(**valid(**{field: value}))

    def test_invalid_group_completion_payment_price_rejected(self):
        cases = [
            ("group", "Agentur"),
            ("completion", "Vielleicht"),
            ("paid_trial", "Ich habe schon bezahlt"),
            ("monthly_price", "1.000 €"),
        ]
        for key, value in cases:
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    build_pilot_feedback(**valid(**{key: value}))

    def test_notes_are_optional_trimmed_and_bounded(self):
        self.assertEqual(build_pilot_feedback(**valid(note=""))["optional_note"], "")
        self.assertEqual(build_pilot_feedback(**valid(note="  Gut  "))["optional_note"], "Gut")
        self.assertIn("Keine Angabe", PRICE_BANDS)
        self.assertIn("Ja", PAID_TRIAL_CHOICES)
        with self.assertRaises(ValueError):
            build_pilot_feedback(**valid(note="A" * (MAX_NOTE_LENGTH + 1)))
        with self.assertRaises(ValueError):
            build_pilot_feedback(**valid(note=None))

    def test_ui_only_after_completed_export_and_without_new_api_call(self):
        source = APP.read_text(encoding="utf-8")
        ast.parse(source, filename=str(APP))
        export_guard = 'st.session_state.get("velocut_reel_signature") == reel_signature'
        feedback_title = 'with st.expander("🧪 Freiwilliger Markttest (ca. 2 Minuten)")'
        self.assertLess(source.index(export_guard), source.index(feedback_title))
        self.assertIn("disabled=not pilot_complete", source)
        self.assertIn("data=feedback_json", source)
        self.assertIn('file_name="velocut_pilot_feedback.json"', source)
        self.assertIn("build_pilot_feedback(", source)
        self.assertNotIn("OpenAI(", source[source.index(feedback_title):])


if __name__ == "__main__":
    unittest.main()
