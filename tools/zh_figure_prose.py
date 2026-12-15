"""Use reviewed figure and equation regions in the Chinese edition.

Run this module to recreate the lossless PNG crops from the shared scan bands.
Coordinates in zh_figure_regions.json are pixels of the original band. For an
inset caption alongside a graph, a separate rectangle clears only its typeset
text, which is retained in the Chinese reading.
"""

import json
from pathlib import Path
import re

from PIL import Image, ImageOps

from source_paths import SOURCES, scan_file


REGIONS = json.loads(Path(__file__).with_name("zh_figure_regions.json").read_text())
DIRECT_SCAN = re.compile(
    r'^\[!\[[^\]]*\]\((?:\.\./){1,2}scans/p(\d+)/b(\d+)\.png\)\]'
    r'\((?:\.\./){1,2}scans/p\1/b\2\.png\)$'
)
DIRECTORY = "scans/zh-reviewed/figures"


def crop_name(key, index):
    return f"{key}-{index + 1}.png"


def rebuild_crops():
    destination = SOURCES / "zh" / DIRECTORY
    destination.mkdir(parents=True, exist_ok=True)
    for key, entry in REGIONS.items():
        page, band = key.split("-")
        original = scan_file("zh", f"p{page}/b{band}.png")
        with Image.open(original) as source:
            for index, region in enumerate(entry["regions"]):
                crop = source.crop(region["box"])
                for rectangle in region.get("clear", []):
                    left, top, _, _ = region["box"]
                    crop.paste("white", (
                        rectangle[0] - left, rectangle[1] - top,
                        rectangle[2] - left, rectangle[3] - top,
                    ))
                # A white frame keeps image edges clear at arbitrary zoom.
                crop = ImageOps.expand(crop, border=6, fill="white")
                crop.save(destination / crop_name(key, index), compress_level=9)


def apply_figure_prose(chapter: str) -> str:
    """Replace entire scan-band paragraphs, leaving original-page links intact."""
    paragraphs = chapter.split("\n\n")
    result = []
    index = 0
    while index < len(paragraphs):
        paragraph = paragraphs[index]
        index += 1
        scan = DIRECT_SCAN.fullmatch(paragraph.strip())
        key = "-".join(scan.groups()) if scan else ""
        if key not in REGIONS:
            result.append(paragraph)
            continue

        entry = REGIONS[key]
        images = []
        for number, region in enumerate(entry["regions"]):
            path = f"../{DIRECTORY}/{crop_name(key, number)}"
            images.append(f'[![{region["alt"]}]({path})]({path})')
        if "reading" not in entry:
            result.extend(images)
            continue

        # The reviewed order may alternate an equation, its explanation, a
        # diagram, and another equation within what used to be a single PNG.
        starts = entry["after"]
        following = paragraphs[index:index + len(starts)]
        if len(starts) != len(following) or not all(
            text.startswith(start) for text, start in zip(following, starts)
        ):
            raise ValueError(f"Translation around plate {key} has changed")
        for item in entry["reading"]:
            if isinstance(item, int):
                result.append(images[item - 1])
            elif item.startswith("$"):
                result.append(following[int(item[1:]) - 1])
            else:
                result.append(item)
        index += len(starts)

    return "\n\n".join(result)


if __name__ == "__main__":
    rebuild_crops()
