"""Restore Chinese prose around the book's displayed mathematics.

Each manifest key names an original page band. Rectangles are pixel coordinates
in that band, in reading order. Strings supply missed Chinese text. Empty
lists remove redundant scans of text already present in the translation.
"""

import json
from pathlib import Path
import re

from source_paths import SOURCES, scan_file


MANIFEST = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
OUTPUT = SOURCES / "zh/scans/zh-display"
BAND = re.compile(
    r'^\[!\[原书图文，第 ([^\]]+) 页\]\(((?:\.\./){1,2}scans/(p\d{4}/b\d+)\.png)\)\]\(\2\)$(\n\n)?',
    re.M,
)
MARKUP = re.compile(r'<[^>]+>|!\[[^\]]*\]\([^)]+\)')


def crop_filename(key, index):
    return f"{key.replace('/', '-')}-{index + 1}.png"


def apply_bands(chapter: str) -> str:
    """Replace generic scan blocks while preserving page markers and original links."""
    def replace(match):
        page, original, key, separator = match.groups()
        if key not in MANIFEST:
            return match[0]

        before = chapter[max(0, match.start() - 8_000):match.start()].rstrip().rsplit("\n\n", 1)[-1]
        after = chapter[match.end():match.end() + 8_000].lstrip().split("\n\n", 1)[0]
        nearby = MARKUP.sub("", before)[-45:] + " " + MARKUP.sub("", after)[:45]
        parts = []
        for index, item in enumerate(MANIFEST[key]):
            if isinstance(item, str):
                # A translation unit can already include an OCR line ending carried
                # over into the next scan (for example the last word of a sentence).
                fragment = item.strip("：，。；、 ")
                if fragment and fragment not in nearby:
                    parts.append(item)
            elif isinstance(item, list):
                image = "../scans/zh-display/" + crop_filename(key, index)
                parts.append(f"[![原书公式，第 {page} 页]({image})]({image})")
            else:
                focus = ",".join(f"{coord:.5f}" for coord in item["at"])
                parts.append(
                    f'<a class="formula-context" data-focus="{focus}" href="{original}" '
                    'aria-label="查看完整原式">查看完整原式</a>'
                )
        return "\n\n".join(parts) + (separator or "") if parts else ""

    return BAND.sub(replace, chapter)


def materialize():
    """Reproduce the displayed plates using only original source pixels."""
    from PIL import Image

    OUTPUT.mkdir(parents=True, exist_ok=True)
    count = 0
    for key, items in MANIFEST.items():
        crops = [(index, item) for index, item in enumerate(items) if isinstance(item, list)]
        if not crops:
            continue
        with Image.open(scan_file("zh", key + ".png")) as original:
            for index, (x0, y0, x1, y1) in crops:
                if not (0 <= x0 < x1 <= original.width and 0 <= y0 < y1 <= original.height):
                    raise ValueError(f"Invalid source rectangle for {key}")
                original.crop((x0, y0, x1, y1)).save(OUTPUT / crop_filename(key, index))
                count += 1
    return count


if __name__ == "__main__":
    print(f"Materialized {materialize()} Chinese mathematical plates.")
