"""Offline-Tests: Keine vertraulichen OpenAI-Ausnahmen im Browser ausgeben."""

from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

from ai_error_diagnostics import safe_goal_error_diagnosis


STAGING = Path(__file__).resolve().parents[1] / "staging_app.py"


class FakeAPIError(Exception):
    def __init__(self, status_code: int | None, message: str):
        self.status_code = status_code
        super().__init__(message)


def wrapped(cause: BaseException) -> Exception:
    outer = RuntimeError("Vertraulicher Prompt darf nicht angezeigt werden")
    outer.__cause__ = cause
    return outer


class AIErrorDiagnosisTests(unittest.TestCase):
    def test_api_statuses_distinguish_root_causes(self):
        for status, expected in (
            (400, "Anfrageformat"),
            (401, "API-Schluessel"),
            (403, "Berechtigung"),
            (404, "Modell"),
            (429, "Ausgabenlimit"),
            (500, "API-Dienst"),
            (502, "Gateway"),
        ):
            with self.subTest(status=status):
                desc = safe_goal_error_diagnosis(wrapped(
                    FakeAPIError(status, "TOP_SECRET_API_KEY sk-proj-xxxx")
                ))
                self.assertIn(f"HTTP {status}", desc)
                self.assertIn(expected, desc)
                self.assertNotIn("TOP_SECRET", desc)
                self.assertNotIn("sk-proj", desc)

    def test_bad_json_is_distinct_from_authentication(self):
        error = json.JSONDecodeError("sensitive prompt", "secret", 0)
        desc = safe_goal_error_diagnosis(wrapped(error))
        self.assertIn("JSON", desc)
        self.assertNotIn("secret", desc)
        self.assertNotIn("401", desc)

    def test_missing_required_goal_field(self):
        desc = safe_goal_error_diagnosis(wrapped(KeyError("private_user")))
        self.assertIn("JSON", desc)
        self.assertNotIn("private_user", desc)

    def test_unknown_exception_is_safe(self):
        desc = safe_goal_error_diagnosis(wrapped(RuntimeError("DO_NOT_LEAK")))
        self.assertIn("nicht eindeutig", desc)
        self.assertNotIn("DO_NOT_LEAK", desc)

    def test_untrusted_status_is_not_reflected(self):
        class StrangeError(Exception):
            status_code = "Bearer SECRET"
        desc = safe_goal_error_diagnosis(wrapped(StrangeError("DO_NOT_LEAK")))
        self.assertNotIn("SECRET", desc)
        self.assertNotIn("DO_NOT_LEAK", desc)

    def test_source_has_specific_catch_and_no_raw_provider_details(self):
        src = STAGING.read_text(encoding="utf-8")
        ast.parse(src, filename=str(STAGING))
        self.assertIn("from user_goals import GoalParsingError", src)
        self.assertIn("safe_goal_error_diagnosis(exc)", src)
        self.assertIn("except GoalParsingError as exc:", src)
        self.assertIn(
            'if not is_pilot and st.button("🤖 Inhalt und Wunsch analysieren", type="primary"):',
            src,
        )
        self.assertIn("STAGING_AI_SMOKE_TEST_ENABLED", src)
        self.assertIn("if not _get_ai_trial_gate().reserve():", src)


if __name__ == "__main__":
    unittest.main()
