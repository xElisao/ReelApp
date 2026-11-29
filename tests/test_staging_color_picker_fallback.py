"""Regression: ein fehlender Streamlit-ColorPicker-JS-Chunk blockiert Farbwahl nicht."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

from reel_export import ReelExportError, _brand_text_style, normalize_brand_color


STAGING = Path(__file__).resolve().parents[1] / "staging_app.py"


def staging_tree() -> ast.AST:
    # Streamlit benötigt beim Import laufende UI/Secrets; nur Syntax
    # prüfen, ohne die geschützte Staging-App zu starten.
    return ast.parse(STAGING.read_text(encoding="utf-8"), filename=str(STAGING))


class StagingColorFallbackTests(unittest.TestCase):
    def test_no_dynamically_loaded_color_picker_widget(self):
        tree = staging_tree()
        color_picker_calls = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "color_picker"
        ]
        self.assertEqual(color_picker_calls, [])

    def test_fallback_presets_keep_brand_color_validation(self):
        tree = staging_tree()
        preset_values = [
            ast.literal_eval(node.value)
            for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(
                isinstance(target, ast.Name) and target.id == "brand_color_presets"
                for target in node.targets
            )
        ]
        self.assertEqual(len(preset_values), 1)
        presets = preset_values[0]
        self.assertEqual(presets["Dunkelblau (#245582)"], "#245582")
        self.assertEqual(presets["Rot (#AD2436)"], "#AD2436")
        self.assertIn("Eigene Farbe (HEX-Code)", STAGING.read_text(encoding="utf-8"))
        for color in presets.values():
            with self.subTest(color=color):
                self.assertEqual(normalize_brand_color(color), color)
                box_color, text_color = _brand_text_style(color)
                self.assertEqual(box_color, "0x" + color[1:])
                self.assertIn(text_color, ("black", "white"))
        for bad in ("#12345", "#GG1122", "#000000:drawtext", ""):
            with self.subTest(bad=bad), self.assertRaises(ReelExportError):
                normalize_brand_color(bad)

    def test_invalid_custom_hex_blocks_render_and_invalidates_old_preview(self):
        tree = staging_tree()
        source = STAGING.read_text(encoding="utf-8")
        self.assertIn("reel_brand_color_error is not None", source)
        self.assertIn("reel_brand_color_signature, reel_design_template", source)
        self.assertIn('reel_brand_color_signature = f"invalid:{chosen_color_value}"', source)
        self.assertTrue(any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "text_input"
            for node in ast.walk(tree)
        ))


if __name__ == "__main__":
    unittest.main()
