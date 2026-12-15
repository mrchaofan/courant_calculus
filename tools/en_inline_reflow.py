"""Replace scanned English words and preserve adjacent notation from the original scan."""

from functools import lru_cache
import json
from pathlib import Path
import re

from source_paths import SOURCES, scan_file


PLAN = Path(__file__).with_suffix(".json")
DESTINATION = SOURCES / "en/scans/reflow-inline"
TAG = re.compile(
    r'<img class="inline-scan" src="(?:\.\./){1,2}scans/(?P<key>p\d{4}/i\d+)\.png" '
    r'alt="(?P<alt>[^"]*)" width="(?P<width>\d+)" height="(?P<height>\d+)" '
    r'style="width:(?P<em>[\d.]+)em;height:auto;vertical-align:(?P<align>[-\d.]+)em">'
)


@lru_cache(maxsize=1)
def read_plan():
    """Strings are editable text; coordinate pairs are half-open pixel intervals."""
    return json.loads(PLAN.read_text(encoding="utf-8"))


def crop_name(key, index):
    return f"{key}-{index + 1}.png"


def apply_inline(chapter: str) -> str:
    """Apply the reviewed word and notation boundaries to editable English Markdown."""
    plan = read_plan()

    def replace(match):
        key = match["key"]
        pieces = plan.get(key)
        if pieces is None:
            return match[0]
        if isinstance(pieces, str):
            return pieces

        result = []
        for index, part in enumerate(pieces):
            if isinstance(part, str):
                result.append(part)
                continue
            left, right = part
            width = right - left
            em = float(match["em"]) * width / int(match["width"])
            url = "../scans/reflow-inline/" + crop_name(key, index)
            result.append(
                f'<img class="inline-scan" src="{url}" alt="{match["alt"]}" '
                f'width="{width}" height="{match["height"]}" '
                f'style="width:{em:.3f}em;height:auto;vertical-align:{match["align"]}em">'
            )
        return " ".join(result)

    return TAG.sub(replace, chapter)


def write_crops():
    """Regenerate the committed lossless crops with the full height and original baseline."""
    from PIL import Image

    for key, pieces in read_plan().items():
        if isinstance(pieces, str):
            continue
        with Image.open(scan_file("en", key + ".png")) as original:
            for index, part in enumerate(pieces):
                if isinstance(part, str):
                    continue
                left, right = part
                if not 0 <= left < right <= original.width:
                    raise ValueError(f"Invalid inline crop {key} {part}")
                crop = original.crop((left, 0, right, original.height))
                for x in (0, crop.width - 1):
                    column = crop.crop((x, 0, x + 1, crop.height)).convert("L")
                    if column.getextrema()[0] < 128:
                        raise ValueError(f"Inline crop cuts ink at {key} {part}")
                target = DESTINATION / crop_name(key, index)
                target.parent.mkdir(parents=True, exist_ok=True)
                crop.save(target)


if __name__ == "__main__":
    write_crops()
