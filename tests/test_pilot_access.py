"""Regression: Pilot-Zugänge dürfen weder Entwicklerrolle noch KI-API erhalten."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

from pilot_access import (
    MAX_PILOT_SLOTS, MIN_PILOT_SECRET_LENGTH,
    allowed_pilot_passwords, authorize_access, auth_fingerprint,
)

STAGING = Path(__file__).resolve().parents[1] / "staging_app.py"
ADMIN = "a-lab-developer-password-with-32-chars"
PILOT1 = "pilot-test-password-01-strong-xxxxx"
PILOT2 = "pilot-test-password-02-strong-yyyyy"


class PilotCredentialTests(unittest.TestCase):
    def test_strong_unique_secrets_allow_three_distinct_slots(self):
        accepted = allowed_pilot_passwords(ADMIN, (PILOT1, PILOT2, ""))
        self.assertEqual(accepted, {1: PILOT1, 2: PILOT2})
        self.assertEqual(authorize_access(PILOT1, ADMIN, accepted), "pilot:1")
        self.assertEqual(authorize_access(PILOT2, ADMIN, accepted), "pilot:2")
        self.assertEqual(MAX_PILOT_SLOTS, 3)
        self.assertEqual(MIN_PILOT_SECRET_LENGTH, 20)

    def test_developer_password_never_grants_pilot_role(self):
        accepted = allowed_pilot_passwords(ADMIN, (PILOT1, "", ""))
        self.assertEqual(authorize_access(ADMIN, ADMIN, accepted), "developer")
        self.assertIsNone(authorize_access("incorrect", ADMIN, accepted))
        self.assertIsNone(authorize_access("", ADMIN, accepted))
        self.assertIsNone(authorize_access(None, ADMIN, accepted))

    def test_pilot_secrets_fail_closed_if_weak_duplicate_or_developer(self):
        candidate = allowed_pilot_passwords(
            ADMIN, (ADMIN, "short", PILOT1)
        )
        self.assertEqual(candidate, {3: PILOT1})
        self.assertEqual(allowed_pilot_passwords(
            ADMIN, (PILOT1, PILOT1, "")
        ), {})
        self.assertEqual(allowed_pilot_passwords(ADMIN, ()), {})
        self.assertEqual(allowed_pilot_passwords(ADMIN, ("a" * 19,)), {})
        self.assertEqual(allowed_pilot_passwords("short", (PILOT1,)), {})
        self.assertEqual(allowed_pilot_passwords(ADMIN, ("a" * 32,) * 4), {})

    def test_role_fingerprint_invalidated_on_rotation(self):
        a = allowed_pilot_passwords(ADMIN, (PILOT1, PILOT2, ""))
        fp1 = auth_fingerprint("pilot:1", ADMIN, a)
        self.assertEqual(len(fp1), 64)
        self.assertNotEqual(fp1, PILOT1)
        b = allowed_pilot_passwords(ADMIN, ("new-password-with-20-or-more-chars", PILOT2, ""))
        self.assertNotEqual(auth_fingerprint("pilot:1", ADMIN, b), fp1)
        self.assertEqual(auth_fingerprint("pilot:2", ADMIN, b),
                         auth_fingerprint("pilot:2", ADMIN, a))
        self.assertIsNone(auth_fingerprint("pilot:4", ADMIN, b))
        self.assertIsNone(auth_fingerprint("not-a-role", ADMIN, b))

    def test_unconfigured_pilot_login_is_disabled(self):
        self.assertIsNone(authorize_access(PILOT1, ADMIN, {}))
        self.assertIsNone(auth_fingerprint("pilot:1", ADMIN, {}))
        self.assertEqual(authorize_access(ADMIN, ADMIN, {}), "developer")


class PilotStagingSafetyTests(unittest.TestCase):
    def test_staging_source_compiles(self):
        ast.parse(STAGING.read_text(encoding="utf-8"), filename=str(STAGING))

    def test_pilot_cannot_start_paid_ai_analysis(self):
        code = STAGING.read_text(encoding="utf-8")
        self.assertIn(
            'if not is_pilot and st.button("🤖 Inhalt und Wunsch analysieren", type="primary"):',
            code,
        )
        self.assertIn('if not is_pilot:\n    instruction = st.text_area(', code)
        self.assertIn('if not is_pilot and not api_key:', code)
        self.assertIn('Neue KI-Auswertungen sind in diesem Zugang gesperrt.', code)

    def test_dev_password_not_shared_with_testers_or_committed(self):
        code = STAGING.read_text(encoding="utf-8")
        self.assertIn('STAGING_ACCESS_PASSWORD', code)
        self.assertIn('STAGING_PILOT_PASSWORD_', code)
        self.assertIn('st.session_state.clear()\n    access_role = None', code)
        self.assertNotIn('st.session_state.get("velocut_lab_authenticated"', code)
        self.assertIn('elif access_role is None and "velocut_lab_authenticated" in st.session_state:', code)
        self.assertIn("if access_role is not None and (", code)
        self.assertIn('authorize_access(entered, access_password, pilot_passwords)', code)
        self.assertIn('auth_fingerprint(', code)


if __name__ == "__main__":
    unittest.main()
