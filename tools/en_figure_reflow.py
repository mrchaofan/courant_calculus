"""Rebuild illustrated English passages from reviewed prose and original scan regions."""

from functools import lru_cache
import json
from pathlib import Path
import re

from PIL import Image, ImageOps

from source_paths import SOURCES, scan_file


MANIFEST = Path(__file__).with_name("en_figure_regions.json")
DESTINATION = SOURCES / "en" / "scans" / "reflow-figures"
BAND = re.compile(
    r'^\[!\[Original typesetting on page [^\]]+\]\('
    r'(?P<url>(?:\.\./){1,2}scans/p(?P<page>\d{4})/b(?P<band>\d+)\.png)\)\]\((?P=url)\)$'
)


@lru_cache(maxsize=1)
def plan():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def image_name(key, number):
    return f"{key}-{number:02}.png"


def rebuild_crops():
    """Reproduce each figure or equation at the original pixel resolution."""
    DESTINATION.mkdir(parents=True, exist_ok=True)
    for key, passage in plan().items():
        page, band = key.split("-")
        with Image.open(scan_file("en", f"p{page}/b{band}.png")) as original:
            for number, region in enumerate(passage["regions"], 1):
                left, top, right, bottom = region["box"]
                tile = original.crop((left, top, right, bottom)).convert("L")
                for x0, y0, x1, y1 in region.get("clear", []):
                    # A nearby baseline can share vertical space with the diagram.
                    tile.paste(255, (x0 - left, y0 - top, x1 - left, y1 - top))
                ImageOps.expand(tile, border=6, fill=255).save(DESTINATION / image_name(key, number))


def passage_blocks(key, entry):
    blocks = []
    for item in entry["reading"]:
        if isinstance(item, str):
            blocks.append(item)
        else:
            url = "../scans/reflow-figures/" + image_name(key, item)
            label = entry["regions"][item - 1]["alt"]
            blocks.append(f"[![{label}]({url})]({url})")
    return blocks


def figure_material(block):
    return block.startswith(("[![Figure", "**Figure "))


def prose(block):
    if not block or block.startswith(("#", "[", "<a ", ">", "**Figure ")):
        return False
    # A separate italic subheading cannot continue a sentence.
    return re.fullmatch(r"\*[^*]+\*", block.strip()) is None


def connect(output, following):
    """Move any interposed figure and its caption out of a continuing sentence."""
    left = len(output) - 1
    while left >= 0 and figure_material(output[left]):
        left -= 1
    right = 0
    while right < len(following) and figure_material(following[right]):
        right += 1
    if left < 0 or right == len(following) or not prose(output[left]) or not prose(following[right]):
        return False
    previous = output[left]
    continuation = following[right]
    if re.search(r'[.!?:][”’)*]*$', previous):
        return False
    if previous.endswith("-"):
        full = previous[:-1] + continuation
    else:
        full = previous + " " + continuation
    # Keep the illustration on its own side of the joined paragraph when possible.
    prefix = following[:right]
    output[left:left + 1] = [*prefix, full]
    del following[:right + 1]
    return True


def apply_figures(chapter: str) -> str:
    """Replace standalone figure bands while retaining the original page landmarks."""
    output = []
    join_after = False
    skip_section = False
    for paragraph in chapter.split("\n\n"):
        if skip_section:
            # Page 208's complete critical-point discussion follows its first figure.
            if not paragraph.startswith('<a id="page-'):
                continue
            skip_section = False
        match = BAND.fullmatch(paragraph)
        key = f"{match['page']}-{match['band']}" if match else None
        entry = plan().get(key)
        blocks = passage_blocks(key, entry) if entry else [paragraph]
        if join_after or (entry and entry.get("join_before")):
            connect(output, blocks)
        output.extend(blocks)
        join_after = bool(entry and entry.get("join_after"))
        if entry and entry.get("section"):
            output.extend(entry["section"].split("\n\n"))
            skip_section = True
    return "\n\n".join(output)


if __name__ == "__main__":
    rebuild_crops()
