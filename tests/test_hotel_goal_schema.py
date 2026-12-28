"""Regression: Hotel-Zielverstaendnis und valides JSON-Schema ohne API-Kosten."""

from __future__ import annotations

import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from candidate_windows import CandidateWindow
from content_understanding import (
    ContentUnderstandingError, SceneObservation, VISUAL_TAGS,
    _scene_response_format, observe_window,
)
from frame_sampler import SampledFrame
from intent_ranking import rank_for_goal
from user_goals import (
    EditingGoal, GoalParsingError, STYLES,
    _goal_response_format, understand_user_goal,
)
from video_probe import VideoMetadata


HOTEL_WISH = (
    "Erstelle ein kurzes Hochkant-Reel mit den schoensten Ansichten "
    "dieses modernen Hotelzimmers. Bevorzuge einen guten Ueberblick "
    "sowie Details von Bett und Fenster."
)


def model_reply(payload: dict):
    client = Mock()
    client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(
            content=json.dumps(payload, ensure_ascii=False), refusal=None,
        ))]
    )
    return client


class HotelGoalSchemaTests(unittest.TestCase):
    def test_strict_schema_requires_all_supported_fields_and_tag_vocab(self):
        fmt = _goal_response_format()
        self.assertEqual(fmt["type"], "json_schema")
        config = fmt["json_schema"]
        self.assertTrue(config["strict"])
        fields = config["schema"]["properties"]
        self.assertEqual(set(fields), set(config["schema"]["required"]))
        self.assertFalse(config["schema"]["additionalProperties"])
        self.assertEqual(set(fields["style"]["enum"]), set(STYLES))
        self.assertEqual(
            set(fields["focus_tags"]["items"]["enum"]), set(VISUAL_TAGS),
        )
        self.assertEqual(
            set(fields["required_tags"]["items"]["enum"]), set(VISUAL_TAGS),
        )

    def test_original_hotel_prompt_produces_valid_visual_preferences(self):
        data = {
            "style": "balanced",
            "focus_tags": ["bedroom", "interior", "bed", "window"],
            "required_tags": [], "excluded_tags": [],
            "deemphasized_tags": [], "uncheckable_requests": [],
        }
        client = model_reply(data)
        goal = understand_user_goal(client, HOTEL_WISH)
        self.assertEqual(goal.style, "balanced")
        self.assertIn("bedroom", goal.focus_tags)
        self.assertIn("bed", goal.focus_tags)
        self.assertIn("window", goal.focus_tags)
        self.assertEqual(goal.required_tags, ())
        fmt = client.chat.completions.create.call_args.kwargs["response_format"]
        self.assertEqual(fmt["type"], "json_schema")
        self.assertTrue(fmt["json_schema"]["strict"])
        self.assertEqual(
            client.chat.completions.create.call_count, 1,
            "Ein Zieltest darf keine versteckten API-Retries ausloesen",
        )

    def test_if_model_omits_focus_obvious_hotel_preferences_recovered(self):
        client = model_reply({
            "style": "balanced",
            "focus_tags": [], "required_tags": [], "excluded_tags": [],
            "deemphasized_tags": [], "uncheckable_requests": [],
        })
        goal = understand_user_goal(client, HOTEL_WISH)
        self.assertIn("bedroom", goal.focus_tags)
        self.assertIn("bed", goal.focus_tags)
        self.assertIn("window", goal.focus_tags)
        self.assertNotIn("hotel_room", goal.focus_tags)

    def test_scenes_only_rank_if_they_really_show_requested_features(self):
        goal = EditingGoal(
            HOTEL_WISH, style="balanced",
            focus_tags=("bedroom", "bed", "window"),
        )
        fitting = SceneObservation(
            CandidateWindow("video-1", 0, 7),
            ("general",), ("bedroom", "interior", "bed", "window"),
            "Zimmer mit Bett und Fenster",
            "Bett und Fenster sind sichtbar", 4, 4,
        )
        irrelevant = SceneObservation(
            CandidateWindow("video-1", 8, 15),
            ("general",), ("food",), "Teller auf Tisch",
            "Nahrung auf Teller sichtbar", 5, 5,
        )
        results = rank_for_goal([fitting, irrelevant], goal)
        self.assertEqual(len(results.ranked_scenes), 1)
        self.assertEqual(results.ranked_scenes[0].observation, fitting)

    def test_unknown_tag_stays_strictly_rejected(self):
        client = model_reply({
            "style": "balanced", "focus_tags": ["imaginary_hotel_logo"],
            "required_tags": [], "excluded_tags": [],
            "deemphasized_tags": [], "uncheckable_requests": [],
        })
        with self.assertRaises(GoalParsingError):
            understand_user_goal(client, HOTEL_WISH)
        self.assertEqual(client.chat.completions.create.call_count, 1)

    def test_invalid_missing_field_fails_instead_of_fabricating_goal(self):
        client = model_reply({
            "style": "balanced", "focus_tags": [],
            "required_tags": [], "excluded_tags": [],
        })
        with self.assertRaises(GoalParsingError):
            understand_user_goal(client, HOTEL_WISH)

    def test_hotel_visual_vision_classification_from_supplied_frame(self):
        video = VideoMetadata(
            source_id="video-1", path="/tmp/dummy.mp4",
            duration_seconds=27.0, width=1280, height=720,
            fps=30, has_audio=False, video_codec="h264",
        )
        client = model_reply({
            "categories": ["general"],
            "visual_tags": ["bedroom", "interior", "bed", "window"],
            "summary": "Bett in einem Zimmer",
            "evidence": "Bett und Fenster sind auf dem Bild zu sehen",
            "impact": 4,
            "technical_quality": 4,
            "prominence": {"bed": 4, "window": 2},
        })
        scene = observe_window(
            client, video, CandidateWindow("video-1", 0, 8),
            frames=[SampledFrame(2, b"example-jpeg")],
        )
        self.assertIn("bed", scene.visual_tags)
        self.assertIn("window", scene.visual_tags)
        self.assertNotIn("hotel_room", scene.visual_tags)


    def test_strict_scene_schema_includes_allowed_categories_and_tags(self):
        fmt = _scene_response_format()
        self.assertEqual(fmt["type"], "json_schema")
        config = fmt["json_schema"]
        self.assertTrue(config["strict"])
        schema = config["schema"]
        self.assertEqual(set(schema["required"]), set(schema["properties"]))
        self.assertFalse(schema["additionalProperties"])
        prominence = schema["properties"]["prominence"]
        self.assertEqual(prominence["type"], "array")
        fields = prominence["items"]["properties"]
        self.assertEqual(set(fields), {"tag", "strength"})
        self.assertEqual(set(fields["tag"]["enum"]), set(VISUAL_TAGS))

    def test_hotel_scene_parses_new_structured_prominence_list(self):
        video = VideoMetadata(
            source_id="video-1", path="/tmp/dummy.mp4",
            duration_seconds=27.0, width=1280, height=720,
            fps=30, has_audio=False, video_codec="h264",
        )
        client = model_reply({
            "categories": ["general"],
            "visual_tags": ["bedroom", "interior", "bed", "window"],
            "summary": "Bett am Fenster",
            "evidence": "Bett und Fenster sind erkennbar",
            "impact": 4,
            "technical_quality": 3,
            "prominence": [
                {"tag": "bed", "strength": 4},
                {"tag": "window", "strength": 2},
            ],
        })
        scene = observe_window(
            client, video, CandidateWindow("video-1", 0, 8),
            frames=[SampledFrame(2, b"example-jpeg")],
        )
        self.assertEqual(scene.prominence_for("bed"), 4)
        self.assertEqual(scene.prominence_for("window"), 2)
        args = client.chat.completions.create.call_args.kwargs
        self.assertEqual(args["response_format"]["type"], "json_schema")
        self.assertEqual(client.chat.completions.create.call_count, 1)

    def test_vision_rejects_prominence_for_unseen_object_without_retries(self):
        video = VideoMetadata(
            source_id="video-1", path="/tmp/dummy.mp4",
            duration_seconds=27.0, width=1280, height=720,
            fps=30, has_audio=False, video_codec="h264",
        )
        client = model_reply({
            "categories": ["general"],
            "visual_tags": ["bed"],
            "summary": "Sichtbares Bett", "evidence": "Bett im Bild",
            "impact": 4, "technical_quality": 4,
            "prominence": [{"tag": "window", "strength": 5}],
        })
        with self.assertRaises(ContentUnderstandingError):
            observe_window(
                client, video, CandidateWindow("video-1", 0, 8),
                frames=[SampledFrame(2, b"example-jpeg")],
            )
        self.assertEqual(client.chat.completions.create.call_count, 1)



if __name__ == "__main__":
    unittest.main()
