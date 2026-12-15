"""Recover English sentences from the scanned bands in the editable chapters.

OCR is used for ordinary words. Every other mark stays in a source-resolution
image. A potential line or word break must also be a physical gap in the ink.
Figures and typeset section headings are handled separately.
"""

from dataclasses import dataclass
from functools import lru_cache
from html import escape
from itertools import groupby
import json
import re

import fitz
import numpy as np
from PIL import Image

from extract import FIGURES, SOURCE
from prose import WORDS, page_lines, starts_paragraph
from source_paths import SOURCES, scan_file
from zh_regions import WORK, record


BAND = re.compile(
    r"^\[!\[Original typesetting on page [^\]]+\]\(((?:\.\./){1,2}scans/(p(\d{4}))/(b\d+)\.png)\)\]\(\1\)$"
)
DESTINATION = SOURCES / "en/scans/reflow-bands"
# These pages have editorial transcriptions with their own equation boundaries.
REVIEWED = {*range(226, 234), 288}


@lru_cache(maxsize=1)
def book():
    return fitz.open(SOURCE)


@lru_cache(maxsize=3)
def page_data(number):
    path = WORK / "pages" / f"{number}.json"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        (WORK / "replay").mkdir(parents=True, exist_ok=True)
        record(number)
    regions, transform, _ = json.loads(path.read_text(encoding="utf-8"))
    return regions, transform, page_lines(book()[number - 1])


@dataclass
class Piece:
    kind: str
    content: object
    baseline: float = 0
    em: float = 0


def gaps(occupied):
    """Half-open intervals of wholly white rows or columns."""
    return np.flatnonzero(np.diff(np.r_[False, ~occupied, False])).reshape(-1, 2)


def gap_near(intervals, target, lo, hi, minimum):
    # Limit the search to gaps touching the expected interword/interline space.
    i = np.searchsorted(intervals[:, 1], lo, side="left")
    best = None
    for a, b in intervals[i:]:
        if a > hi:
            break
        if b - a < minimum:
            continue
        low, high = max(a + 1, lo), min(b - 1, hi)
        if low > high:
            continue
        x = round(min(high, max(low, (a + b) // 2)))
        if best is None or abs(x - target) < abs(best - target):
            best = x
    return best


def tight(ink, box, padding=2):
    x, y, r, b = box
    tile = ink[y:b, x:r]
    ys = np.flatnonzero(tile.any(axis=1))
    if not ys.size:
        return None
    xs = np.flatnonzero(tile.any(axis=0))
    return (
        max(x, x + int(xs[0]) - padding),
        max(y, y + int(ys[0]) - padding),
        min(r, x + int(xs[-1]) + 1 + padding),
        min(b, y + int(ys[-1]) + 1 + padding),
    )


def exposed_words(words):
    """Avoid reading isolated symbols or OCR approximations as English."""
    ordinary = [w for w in words if w.lexical and w.regular_glyphs]
    letters = sum(len(re.sub("[^A-Za-z]", "", w.text)) for w in ordinary)
    return len(ordinary) >= 2 and letters >= 7 or (len(words) == 1 and letters >= 5)


def word_markup(words):
    result = []
    for (italic, bold), group in groupby(words, lambda w: (w.italic, w.bold)):
        part = escape(" ".join(w.text for w in group), quote=False)
        if italic:
            part = f"<em>{part}</em>"
        if bold:
            part = f"<strong>{part}</strong>"
        result.append(part)
    return " ".join(result)


class Plate:
    def __init__(self, image, box, transform):
        self.image = image
        self.ink = np.asarray(image.convert("1")) == 0
        self.box = box
        self.ox, self.oy, self.sx, self.sy = transform
        self.width, self.height = image.size
        self.rows = self.ink.any(axis=1)
        self.white_rows = gaps(self.rows)

    def x(self, x):
        return (x - self.ox) * self.sx - self.box[0]

    def y(self, y):
        return (y - self.oy) * self.sy - self.box[1]

    def row_bounds(self, baseline, em):
        lo = gap_near(
            self.white_rows, baseline - 0.86 * em, baseline - 1.13 * em, baseline - 0.55 * em, 3
        )
        hi = gap_near(
            self.white_rows, baseline + 0.24 * em, baseline + 0.02 * em, baseline + 0.52 * em, 3
        )
        if lo is None and baseline < 1.22 * em:
            lo = 0
        if hi is None and self.height - baseline < 0.55 * em:
            hi = self.height
        if lo is None or hi is None or hi <= lo:
            return None
        used = np.flatnonzero(self.rows[lo:hi])
        if len(used) and 0.38 * em <= used[-1] - used[0] + 1 <= 1.53 * em:
            return lo, hi
        return None

    def detached_notation(self, top, bottom, chips, em):
        """Check the other side of each cut for detached exponents or limits."""
        if not chips:
            return False
        aligned = np.zeros(self.width, dtype=bool)
        for x, _, r, _ in chips:
            aligned[max(0, x - round(0.2 * em)) : min(self.width, r + round(0.2 * em))] = True
        for a, b in (
            (max(0, top - round(em * 1.25)), top),
            (bottom, min(self.height, bottom + round(em * 1.25))),
        ):
            if a == b:
                continue
            band = self.ink[a:b]
            seen = band.any(axis=0)
            if not seen.any():
                continue
            if not (seen & aligned).any():
                continue
            # An over-arrow or a summation limit can sit in the gap above a
            # prose line. Isolate the nearest ink from the rest of the
            # previous/next row, including when there is more text nearby.
            rows = np.flatnonzero(band.any(axis=1))
            groups = np.split(rows, np.flatnonzero(np.diff(rows) > max(3, 0.06 * em)) + 1)
            nearest = groups[-1] if b == top else groups[0]
            single = band[nearest[0] : nearest[-1] + 1]
            if (
                nearest[-1] - nearest[0] + 1 < 0.51 * em
                and np.count_nonzero(single.any(axis=0) & aligned) > 0.14 * em
            ):
                return True
            # A short, isolated row directly next to a cut might be the
            # other operand of a fraction or a detached summation bound.
            nearby = np.flatnonzero(seen)
            if nearby[-1] - nearby[0] < 6 * em or (seen & ~aligned).sum() < 0.45 * em:
                return True
        return False

    def display_complete(self, box, em):
        x, y, right, bottom = box
        # Original bands can contain detached accents or even isolated scan
        # dust. Keep the whole band when its unassigned ink is ambiguous.
        return (
            bottom - y >= 0.9 * em and np.count_nonzero(self.ink[y:bottom, x:right]) >= (0.22 * em) ** 2
        )

    def read_line(self, line):
        words = line.words
        if not 6.5 <= line.size <= 14.5 or not exposed_words(words):
            return None
        if any(right.x0 < left.x1 - 0.8 for left, right in zip(words, words[1:])):
            return None
        baseline, em = self.y(line.baseline), line.size * self.sy
        bounds = self.row_bounds(baseline, em)
        if not bounds:
            return None
        top, bottom = bounds
        cols = self.ink[top:bottom].any(axis=0)
        seen = np.flatnonzero(cols)
        if not len(seen):
            return None
        if seen[0] < self.x(words[0].x0) - 0.32 * em or seen[-1] > self.x(words[-1].x1) + 0.32 * em:
            return None
        spaces = gaps(cols)
        # A cut inside a word would relabel real glyphs as other characters.
        # Keep both words in the same bitmap when the expected space is absent.
        groups = []
        first, x0 = 0, 0
        for i, (left, right) in enumerate(zip(words, words[1:])):
            l, r = self.x(left.x1), self.x(right.x0)
            cut = gap_near(spaces, (l + r) / 2, l - 0.09 * em, r + 0.09 * em, max(4, 0.075 * em))
            if cut is not None and cut > x0:
                groups.append((x0, cut, words[first : i + 1]))
                first, x0 = i + 1, cut
        groups.append((x0, self.width, words[first:]))
        atoms = []
        for x, r, items in groups:
            box = tight(self.ink, (x, top, r, bottom), padding=0)
            if not box:
                return None
            a, t, c, b = box
            word = items[0]
            safe = (
                len(items) == 1
                and word.lexical
                and word.regular_glyphs
                and abs(word.baseline - line.baseline) < 0.23 * line.size
                and 0.79 * line.size <= word.size <= 1.24 * line.size
                and abs(a - self.x(word.x0)) <= 0.16 * em
                and abs(c - self.x(word.x1)) <= 0.18 * em
                and t >= baseline - 1.04 * em
                and b <= baseline + 0.33 * em
            )
            if "!" in word.text or (word.italic and len(re.sub(r"[^A-Za-z]", "", word.text)) <= 3):
                safe = False
            atoms.append((safe, x, r, items))
        # A lone short dictionary word between mathematical groups can be a
        # variable or product. Keep the original spacing within the expression.
        for i in range(1, len(atoms) - 1):
            safe, x, r, items = atoms[i]
            if (
                safe
                and not atoms[i - 1][0]
                and not atoms[i + 1][0]
                and len(re.sub(r"[^A-Za-z]", "", items[0].text)) <= 3
            ):
                atoms[i] = (False, x, r, items)
        # Without sufficient English in the optically verified portion, keep
        # the complete line attached to the math above and below it.
        if not exposed_words([word for safe, _, _, ws in atoms if safe for word in ws]):
            return None
        parts, chips = [], []
        for safe, run in groupby(atoms, lambda item: item[0]):
            run = list(run)
            if safe:
                parts.append(Piece("text", word_markup([a[3][0] for a in run])))
            else:
                box = tight(self.ink, (run[0][1], top, run[-1][2], bottom))
                if box[2] - box[0] > 16.5 * em:
                    return None
                chips.append(box)
                parts.append(Piece("inline", box, baseline, em))
        if self.detached_notation(top, bottom, chips, em):
            return None
        return top, bottom, line, parts

    def pieces(self, lines):
        candidates = []
        for line in lines:
            base = self.y(line.baseline)
            if not -1 <= base <= self.height + 2:
                continue
            # A fraction, sum or vector can have an extra OCR line for an
            # operand even when most words on its main line are English.
            if any(
                other is not line
                and abs(other.baseline - line.baseline) < 1.45 * line.size
                and not exposed_words(other.words)
                and (
                    other.size < 0.86 * line.size
                    or abs(other.baseline - line.baseline) < 0.79 * line.size
                )
                for other in lines
            ):
                continue
            row = self.read_line(line)
            if row:
                candidates.append(row)
        # Overlapping OCR records can describe a tall equation as several
        # unrelated lines. Retain that entire overlap as a facsimile.
        accepted = [
            row
            for i, row in enumerate(candidates)
            if (i == 0 or candidates[i - 1][1] <= row[0])
            and (i + 1 == len(candidates) or row[1] <= candidates[i + 1][0])
        ]
        if not accepted:
            return []
        output = []
        cursor = 0
        previous = None
        for top, bottom, line, tokens in accepted:
            rest = tight(self.ink, (0, cursor, self.width, top))
            if rest:
                if not self.display_complete(rest, line.size * self.sy):
                    return []
                output.append([Piece("display", rest)])
                previous = None
            if previous is None or starts_paragraph(previous, line):
                output.append(list(tokens))
            else:
                output[-1].extend(tokens)
            cursor, previous = bottom, line
        tail = tight(self.ink, (0, cursor, self.width, self.height))
        if tail:
            if not self.display_complete(tail, previous.size * self.sy):
                return []
            output.append([Piece("display", tail)])
        top, _, first_line, _ = accepted[0]
        _, bottom, last_line, _ = accepted[-1]
        before = next(
            (
                other
                for other in reversed(lines)
                if other.baseline < first_line.baseline - 0.45 * first_line.size
            ),
            None,
        )
        after = next(
            (other for other in lines if other.baseline > last_line.baseline + 0.45 * last_line.size),
            None,
        )
        join_first = not self.rows[:top].any() and continuation(before, first_line)
        join_last = not self.rows[bottom:].any() and continuation(last_line, after)
        return output, join_first, join_last


def continuation(left, right):
    if left is None or right is None or not exposed_words(left.words) or not exposed_words(right.words):
        return False
    distance = right.baseline - left.baseline
    if not 0.65 * right.size < distance < 1.60 * right.size or starts_paragraph(left, right):
        return False
    if re.match(r"^(?:[0-9]+[).]|[a-z]\.|\([a-z0-9]+\)|Rule |Theorem |Lemma |Proof[.:])", right.text):
        return False
    return not (right.words[0].bold and not left.words[-1].bold)


def join_words(left, right):
    if not left:
        return right
    # Only remove a printed end-of-line hyphen when the English compound is
    # known and both fragments have the same emphasis.
    ending = re.search(r"([a-z]+)-((?:</(?:em|strong)>)*)$", left, re.I)
    start = re.match(r"((?:<(?:em|strong)>)*)((?:[a-z])+)", right)
    if ending and start and (ending[1] + start[2]).lower() in WORDS:
        close = ending[2]
        opening = "".join(f"<{tag}>" for tag in reversed(re.findall(r"</(\w+)>", close)))
        if opening == start[1]:
            return left[: ending.start(2) - 1] + right[len(opening) :]
    return left + " " + right


def write_piece(plate, piece, folder, stem, index, label):
    if piece.kind == "text":
        return piece.content
    filename = f"{stem}-{index}.png"
    path = folder / filename
    url = f"../scans/reflow-bands/{folder.name}/{filename}"
    x, y, r, b = piece.content
    folder.mkdir(parents=True, exist_ok=True)
    plate.image.crop(piece.content).save(path)
    if piece.kind == "display":
        alt = f"Original typesetting, page {label}"
        return f"[![{alt}]({url})]({url})"
    em, baseline = piece.em, piece.baseline
    return (
        f'<img class="inline-scan" src="{url}" alt="Printed notation, page {label}" '
        f'width="{r - x}" height="{b - y}" '
        f'style="width:{(r - x) / em:.3f}em;height:auto;vertical-align:{(baseline - b) / em:.3f}em">'
    )


def reflow(match):
    _, page, num, stem = match.groups()
    n = int(num)
    if n in REVIEWED:
        return None
    regions, transform, lines = page_data(n)
    box = regions[stem + ".png"]
    _, oy, _, sy = transform
    if any(lo < box[3] / sy + oy and hi > box[1] / sy + oy for lo, hi in FIGURES.get(str(n), [])):
        return None
    path = scan_file("en", f"{page}/{stem}.png")
    with Image.open(path) as source:
        if source.size != (box[2] - box[0], box[3] - box[1]):
            return None
        plate = Plate(source, box, transform)
        recovered = plate.pieces(lines)
        if not recovered:
            return None
        paragraphs, join_first, join_last = recovered
        result = []
        i = 0
        for parts in paragraphs:
            current = ""
            for part in parts:
                rendered = write_piece(plate, part, DESTINATION / page, stem, i, n - 25)
                i += part.kind != "text"
                current = join_words(current, rendered)
            result.append(current)
        return result, join_first, join_last


def apply_bands(chapter: str) -> str:
    """Write exact crops for recovered lines and return the revised Markdown."""
    output = []
    join_next = False
    for paragraph in chapter.split("\n\n"):
        match = BAND.fullmatch(paragraph)
        changed = reflow(match) if match else None
        if changed is None:
            parts, join_left, join_right = [paragraph], False, False
        else:
            parts, join_left, join_right = changed
        if (
            output
            and parts
            and (join_next or join_left)
            and all(
                not t.startswith(("#", "[![", "[Original page]", "<a id=", ">", "**Figure ")) and t.strip()
                for t in (output[-1], parts[0])
            )
        ):
            output[-1] = join_words(output[-1], parts[0])
            parts = parts[1:]
        output.extend(parts)
        join_next = join_right
    return "\n\n".join(output)
