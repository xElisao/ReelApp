"""Offline-Regression fuer die kostenbegrenzte, entwicklerinterne KI-Probe."""

from __future__ import annotations

import ast
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ai_trial_guard import (
    AITrialLimitError, ProcessLocalTrialGate, validate_trial_inputs,
)

STAGING = Path(__file__).resolve().parents[1] / "staging_app.py"


class AITrialGuardTests(unittest.TestCase):
    def test_one_video_30_seconds_without_refinement(self):
        validate_trial_inputs(
            video_sizes=[12_000_000], duration_seconds=29.99,
            instruction="Zeige die besten Ansichten", refine=False,
        )

    def test_bad_inputs_rejected_before_api(self):
        good = dict(video_sizes=[4_000_000], duration_seconds=20,
                    instruction="Beste Momente", refine=False)
        cases = [
            {"video_sizes": []},
            {"video_sizes": [1_000_000, 1_000_000]},
            {"video_sizes": [0]},
            {"video_sizes": [31 * 1024 * 1024]},
            {"duration_seconds": 0},
            {"duration_seconds": 30.1},
            {"instruction": ""},
            {"instruction": " "},
            {"instruction": "X" * 241},
            {"refine": True},
        ]
        for change in cases:
            with self.subTest(change=change), self.assertRaises(AITrialLimitError):
                validate_trial_inputs(**{**good, **change})

    def test_one_attempt_per_process_even_concurrently(self):
        gate = ProcessLocalTrialGate()
        with ThreadPoolExecutor(max_workers=10) as pool:
            result = list(pool.map(lambda _: gate.reserve(), range(100)))
        self.assertEqual(sum(result), 1)
        self.assertFalse(gate.reserve())

    def test_gate_is_explicitly_not_persistent(self):
        first = ProcessLocalTrialGate()
        self.assertTrue(first.reserve())
        second = ProcessLocalTrialGate()
        self.assertTrue(second.reserve())

    def test_staging_keeps_pilot_paid_ai_separation(self):
        source = STAGING.read_text(encoding="utf-8")
        ast.parse(source, filename=str(STAGING))
        self.assertIn(
            'if not is_pilot and st.button("🤖 Inhalt und Wunsch analysieren", type="primary"):',
            source,
        )
        self.assertIn("STAGING_AI_SMOKE_TEST_ENABLED", source)
        self.assertIn("ai_smoke_unlocked", source)
        self.assertIn("ai_spend_limit_confirmed", source)
        self.assertIn("validate_trial_inputs(", source)
        self.assertIn("if not _get_ai_trial_gate().reserve():", source)
        self.assertIn("OpenAI(api_key=api_key, timeout=60.0, max_retries=0)", source)
        self.assertIn("refine=False,", source)
        self.assertIn("access_role.startswith(\"pilot:\")", source)
        self.assertIn("Neue KI-Auswertungen sind in diesem Zugang gesperrt.", source)


if __name__ == "__main__":
    unittest.main()
