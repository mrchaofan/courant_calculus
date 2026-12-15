"""Reassemble the English pages with individually reviewed prose and displays."""

import re

from PIL import Image, ImageDraw

from source_paths import ROOT, SOURCES

# Coordinates in upright proof images of these widths, in original reading order.
# The Fourier captions share vertical space with an axis or a curve outside
# the caption rectangle. Erase only the transcribed caption inside those crops.
CROPS = {
    227: {"difference": (153, 699, 815, 824)},
    228: {"product": (199, 178, 721, 369), "sum": (241, 407, 725, 473),
          "second": (296, 584, 661, 776), "leibnitz": (168, 888, 799, 1016)},
    229: {"difference": (168, 588, 808, 776), "power": (214, 1177, 739, 1243)},
    230: {"higher": (335, 292, 641, 451), "polynomial": (210, 655, 753, 695)},
    234: {"parabola": (241, 164, 599, 585), "cubical": (671, 130, 944, 585)},
    260: {"sector": (283, 109, 578, 584), "functions": (659, 161, 935, 583)},
    603: {"vibrations": (162, 138, 985, 598)},
    604: {"vibrations": (157, 113, 1004, 577)},
    605: {"vibrations": (217, 118, 983, 624)},
}
SIDEWAYS = {234, 260, 603, 604, 605}
CAPTION_MASKS = {603: (250, 589, 911, 617), 605: (649, 317, 980, 471)}
STARRED = {
    "chapter-03-s8", "chapter-03-s17", "chapter-04-s7", "chapter-04-s8",
    "chapter-04-s11", "chapter-04-s12", "chapter-05-s11", "chapter-05-s13",
    "chapter-06-s5", "chapter-07-s9", "chapter-07-s11", "chapter-07-s12",
    "chapter-08-s7", "chapter-08-s9", "chapter-08-s10", "chapter-08-s11",
    "chapter-08-s13",
}
PRINT_TITLES = {
    "chapter-01-s7": "1.7 Discussion of the Concept of Limit",
    "chapter-01-s9": "Supplement",
    "chapter-02-s10": "Supplement. The Existence of the Definite Integral of a Continuous Function",
}
HEADING = re.compile(r'^### \[!\[([^\]]+)\]\([^)]+\)\]\([^)]+\) \{#([\w-]+)\}$', re.M)


def text_headings(chapter):
    def replace(match):
        title, anchor = match.groups()
        title = PRINT_TITLES.get(anchor, title)
        star = "∗ " if anchor in STARRED else ""
        return f"### {star}{title} {{#{anchor}}}"
    return HEADING.sub(replace, chapter)


def reviewed_pages():
    pages = {}
    for filename in ("en_reviewed_pages.md", "en_contents_pages.md"):
        source = (ROOT / "tools" / filename).read_text(encoding="utf-8")
        parts = re.split(r"^<!-- page (\d+) -->$", source, flags=re.M)
        pages.update({n: body.strip() for n, body in zip(parts[1::2], parts[2::2])})
    return pages


def crop_reviewed():
    target = SOURCES / "en/scans/reviewed"
    target.mkdir(parents=True, exist_ok=True)
    for page, boxes in CROPS.items():
        with Image.open(SOURCES / f"scans/p{page:04d}.png") as original:
            upright = original.transpose(Image.Transpose.ROTATE_270) if page in SIDEWAYS else original
            proof_width = 1110 if page in SIDEWAYS else 956
            scale = upright.width / proof_width

            def pixels(box):
                return tuple(round(v * scale) for v in box)

            if page in CAPTION_MASKS:
                ImageDraw.Draw(upright).rectangle(pixels(CAPTION_MASKS[page]), fill="white")
            for name, box in boxes.items():
                upright.crop(pixels(box)).save(target / f"{page}-{name}.png")
