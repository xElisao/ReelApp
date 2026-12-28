"""Hotel-Praxis: gemischte visuelle Motive aus verschiedenen Quellen."""

from __future__ import annotations

import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from candidate_windows import CandidateWindow
from content_understanding import SceneObservation, VISUAL_TAGS
from intent_ranking import rank_for_goal
from user_goals import understand_user_goal


def fake_goal_reply(goal):
    client = Mock()
    client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(
            content=json.dumps(goal), refusal=None,
        ))]
    )
    return client


def observation(source, start, tags, impact=4):
    return SceneObservation(
        CandidateWindow(source, start, start + 8),
        ("general",), tuple(tags),
        "Beispielszene", "In der Testaufnahme sichtbar",
        impact, 4,
    )


class HospitalityMultiVideoTests(unittest.TestCase):
    def test_new_hospitality_tags_are_in_validated_vocabulary(self):
        self.assertTrue({
            "pool", "garden", "terrace", "building", "kitchen", "bathroom",
        }.issubset(VISUAL_TAGS))

    def test_preference_for_varied_hotel_motifs_is_recovered_if_missing(self):
        instruction = (
            "Zeige abwechslungsreiche Ansichten einer Ferienunterkunft "
            "mit Hotelzimmer, Pool und Garten."
        )
        client = fake_goal_reply({
            "style": "scenic", "focus_tags": [], "required_tags": [],
            "excluded_tags": [], "deemphasized_tags": [],
            "uncheckable_requests": [],
        })
        result = understand_user_goal(client, instruction)
        self.assertIn("bedroom", result.focus_tags)
        self.assertIn("pool", result.focus_tags)
        self.assertIn("garden", result.focus_tags)
        self.assertEqual(client.chat.completions.create.call_count, 1)

    def test_real_evidence_across_different_sources_can_be_ranked(self):
        client = fake_goal_reply({
            "style": "scenic",
            "focus_tags": ["bedroom", "pool", "garden"],
            "required_tags": [], "excluded_tags": [],
            "deemphasized_tags": [], "uncheckable_requests": [],
        })
        goal = understand_user_goal(
            client, "Zeige Zimmer, Garten und Pool einer Ferienunterkunft."
        )
        observations = [
            observation("video-1", 0, ("bedroom", "interior", "bed")),
            observation("video-2", 7, ("pool", "water")),
            observation("video-3", 15, ("garden", "terrace")),
            observation("video-3", 31, ("food",), impact=5),
        ]
        ranked = rank_for_goal(observations, goal, max_results=3)
        sources = {x.observation.window.source_id for x in ranked.ranked_scenes}
        self.assertEqual(sources, {"video-1", "video-2", "video-3"})
        self.assertEqual(len(ranked.ranked_scenes), 3)
        self.assertTrue(all(x.matched_tags for x in ranked.ranked_scenes))


if __name__ == "__main__":
    unittest.main()
