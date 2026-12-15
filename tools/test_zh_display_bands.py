"""Regression tests for the Chinese edition's original-resolution display plates."""

import unittest

from zh_display_bands import MANIFEST, OUTPUT, apply_bands, crop_filename
from source_paths import scan_file


def original(key):
    url = f"../../scans/{key}.png"
    return f"[![原书图文，第 33 页]({url})]({url})"


class DisplayBandTests(unittest.TestCase):
    def test_duplicate_prose_is_removed_without_joining_paragraphs(self):
        key = next(key for key, values in MANIFEST.items() if values == [])
        chapter = f"甲段。\n\n{original(key)}\n\n乙段。"
        self.assertEqual(apply_bands(chapter), "甲段。\n\n乙段。")

    def test_display_links_zoom_the_formula_and_preserve_unmatched_markdown(self):
        key = "p0581/b004"
        chapter = "中文段落。\n\n" + original(key) + "\n\n" + original("p9999/b999")
        result = apply_bands(chapter)
        index = next(i for i, item in enumerate(MANIFEST[key]) if isinstance(item, list))
        asset = "../scans/zh-display/" + crop_filename(key, index)
        self.assertIn(f"]({asset})]({asset})", result)
        self.assertIn(original("p9999/b999"), result)
        self.assertEqual(apply_bands(result), result)

    def test_plates_are_source_pixels_and_have_clear_edges(self):
        from PIL import Image, ImageChops

        for key, records in MANIFEST.items():
            crops = [(index, box) for index, box in enumerate(records) if isinstance(box, list)]
            if not crops:
                continue
            with Image.open(scan_file("zh", key + ".png")) as band:
                for index, box in crops:
                    filename = crop_filename(key, index)
                    with self.subTest(filename=filename), Image.open(OUTPUT / filename) as plate:
                        self.assertEqual(plate.size, (box[2] - box[0], box[3] - box[1]))
                        self.assertEqual(plate.tobytes(), band.crop(box).tobytes())
                        bounds = ImageChops.invert(plate.convert("L")).getbbox()
                        self.assertIsNotNone(bounds)
                        self.assertGreater(min(bounds[:2]), 0)
                        self.assertLess(bounds[2], plate.width)
                        self.assertLess(bounds[3], plate.height)


if __name__ == "__main__":
    unittest.main()
