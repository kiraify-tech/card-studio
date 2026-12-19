"""Deterministic subject selection, V2 material scope and printable fallbacks."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import card_finishes
from PIL import Image, ImageDraw
from subject_layout import direction, portrait_crop


class OpticalTests(unittest.TestCase):
    def test_theme_title_geometry_priority_and_classic_match(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "source.png"
            art = Image.new("RGBA", (160, 300))
            ImageDraw.Draw(art).ellipse((32, 10, 115, 279), "red")
            art.save(source)
            info = direction(source, None, {})
            self.assertEqual(info["grammar"], "moonlit_scroll")
            profile = {"title": "电台主播"}
            self.assertEqual(direction(source, None, profile)["grammar"], "vinyl_sleeve")
            self.assertEqual(direction(source, "棱镜", profile)["grammar"], "prismatic_light")
            self.assertEqual(direction(source, "花房", profile)["grammar"], "botanical_window")
            self.assertEqual(
                direction(source, "日系杂志", profile, general=True)["grammar"], "japanese_editorial"
            )
            box, how = portrait_crop(
                (art, {"crop": [0, 0, 160, 300], "sourceSize": art.size}), dict(info, faces=[])
            )
            self.assertEqual(how, "upper_silhouette")
            self.assertTrue(0 <= box[0] < box[2] <= 160 and 0 <= box[1] < box[3] <= 300)

    def test_material_mask_and_zero_tilt(self):
        art = Image.new("RGBA", (136, 90))
        ImageDraw.Draw(art).rectangle((9, 8, 127, 81), "#47495c")
        for name in card_finishes.FINISHES:
            entry = {"depth": 0.36, "effect": {"id": name, "params": {"strength": 0.85}}}
            depths, effects = card_finishes.normalize({"cutout": entry, "legacy": 0.1})
            self.assertEqual(depths, {"cutout": 0.36, "legacy": 0.1})
            self.assertEqual(effects, {"cutout": entry["effect"]})
            self.assertIs(card_finishes.apply(art, effects["cutout"], 0, 0, 1), art)
            moved = card_finishes.apply(art, effects["cutout"], 0.8, -0.2, 1)
            self.assertNotEqual(art.tobytes(), moved.tobytes())
            self.assertEqual(moved.getpixel((0, 0)), (0, 0, 0, 0))
            if name != "depth_blur":
                self.assertEqual(moved.getchannel("A").tobytes(), art.getchannel("A").tobytes())

    def test_reject_unbounded_and_malformed_finishes(self):
        for strength in (-0.1, 1.01, float("nan"), False, None, "bright"):
            with self.assertRaises(ValueError):
                card_finishes.normalize(
                    {"x": {"depth": 0.1, "effect": {"id": "glass", "params": {"strength": strength}}}}
                )
        for effect in (
            "glass",
            {"id": "unknown"},
            {"id": "glass", "params": []},
            {"id": "glass", "params": {"x": 1}},
        ):
            with self.assertRaises(ValueError):
                card_finishes.normalize({"x": {"depth": 0.1, "effect": effect}})
