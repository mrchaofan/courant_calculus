"""Conservative extraction of English text from this edition's hidden OCR layer.

All coordinates are in original PDF page points. Confidence here describes the
text layer only; the caller checks for unaccounted scan ink before replacing
any portion of an original page with text.
"""

from dataclasses import dataclass, field
from itertools import groupby
from pathlib import Path
import re
from statistics import median
from typing import List, NamedTuple, Tuple

import fitz


# English word forms occurring in this volume, checked against an English
# spelling dictionary and supplemented with names and mathematical terms.
WORDS = frozenset(Path(__file__).with_name("ocr_words.txt").read_text().split())
LIGATURES = str.maketrans({"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "’": "'"})
TOKEN_PATTERN = re.compile(r"""^[("'“‘]*([A-Za-z]+(?:[-'][A-Za-z]+)*-?)[.,;:!?)"'”’]*$""")
SHORT_WORDS = {"a", "am", "an", "as", "at", "be", "by", "do", "go", "he", "if",
               "in", "is", "it", "me", "my", "no", "of", "on", "or", "so", "to",
               "up", "us", "we"}
# Short, letter-only OCR of a product or subscript can also be a real word.
# These three-letter forms are used as ordinary English in the book.
THREE_LETTERS = frozenset("""
act add age aid aim air all and any are arm art ask bar but can car cut day did
die dot due end etc far few fig fit fix for gas get had has him his how ill
its key law lay led let lie lot low man map may men met new nor not now odd
off old one our out own pay pen per put ray rim rod run saw say see set six
son sum sun ten the too top try two use via was way who why yes yet you
""".split())
MATH_FUNCTIONS = {"sin", "cos", "tan", "cot", "log", "ln", "lim", "sup", "inf",
                  "min", "max", "exp", "arc", "sec", "sgn", "sinh", "cosh", "tanh",
                  "arctan", "ins", "nth", "ith"}
Box = Tuple[float, float, float, float]


@dataclass
class Word:
    text: str
    bbox: Box
    baseline: float
    size: float
    italic: bool
    bold: bool
    regular_glyphs: bool
    lexical: bool = False

    @property
    def x0(self):
        return self.bbox[0]

    @property
    def x1(self):
        return self.bbox[2]


class Run(NamedTuple):
    kind: str
    text: str
    x0: float
    x1: float


@dataclass
class Line:
    bbox: Box
    text: str
    size: float
    baseline: float
    italic: bool
    words: List[Word]
    indented: bool = False
    soft_hyphen: bool = False
    trusted: bool = False
    markdown: str = ""
    runs: List[Run] = field(default_factory=list)

    @property
    def simple_mixed(self):
        return bool(self.runs)


def _lexical_word(word):
    m = TOKEN_PATTERN.fullmatch(word.text)
    if not m:
        return False
    spelling = m.group(1)
    lower = spelling.lower().rstrip("-")
    if not lower or spelling not in {spelling.lower(), spelling.capitalize()}:
        return False
    if len(lower) < 3:
        return lower in SHORT_WORDS and not (word.italic and lower == "a")
    if len(lower) == 3 and lower not in THREE_LETTERS:
        return False
    if lower in MATH_FUNCTIONS or re.search(r'[.,][a-zA-Z]', word.text):
        return False
    parts = lower.split("-")
    return all(len(part) > 1 and part.split("'")[0] in WORDS and
               ("'" not in part or re.fullmatch(r"[a-z]+'(?:s|t|re|ll|d|ve)", part))
               for part in parts)


def _word(glyphs):
    chars = [char for char, _ in glyphs]
    spans = [span for char, span in glyphs if char["c"].isalpha()] or [s for _, s in glyphs]
    styles = {s["flags"] & (1 | 2 | 16) for s in spans}
    sizes = [s["size"] for _, s in glyphs]
    size = median(sizes)
    boxes = [c["bbox"] for c in chars]
    regular = (len(styles) == 1 and not any(s["flags"] & 1 for _, s in glyphs)
               and all(s["font"].startswith(("Times", "Helvetica")) for _, s in glyphs)
               and min(sizes) > size * .80 and max(sizes) < size * 1.25)
    w = Word(
        "".join(c["c"] for c in chars).translate(LIGATURES),
        (min(b[0] for b in boxes), min(b[1] for b in boxes),
         max(b[2] for b in boxes), max(b[3] for b in boxes)),
        median(c["origin"][1] for c in chars), size,
        bool(spans[0]["flags"] & 2), bool(spans[0]["flags"] & 16), regular,
    )
    w.lexical = _lexical_word(w)
    return w


def _read_line(raw_line):
    words, chunk = [], []
    for span in raw_line["spans"]:
        for char in span["chars"]:
            if char["c"].isspace():
                if chunk:
                    words.append(_word(chunk))
                    chunk = []
            else:
                chunk.append((char, span))
    if chunk:
        words.append(_word(chunk))
    if not words:
        return None
    ordinary = [w for w in words if w.regular_glyphs and w.lexical] or words
    return Line(tuple(raw_line["bbox"]), " ".join(w.text for w in words),
                median(w.size for w in ordinary), median(w.baseline for w in ordinary),
                all(w.italic for w in words), words)


def _markdown(words):
    parts = []
    for (italic, bold), group in groupby(words, key=lambda w: (w.italic, w.bold)):
        mark = ("**" if bold else "") + ("*" if italic else "")
        parts.append(mark + " ".join(w.text for w in group) + mark)
    return " ".join(parts)


def _word_wrap(left, right):
    end = left.words[-1]
    start = right.words[0]
    if not end.text.endswith("-") or not re.fullmatch(r"[A-Za-z]+-", end.text):
        return
    m = re.match(r"^([a-z]+)(?:$|[.,;:!?'”)])", start.text)
    if not m or (end.text[:-1] + m[1]).lower() not in WORDS:
        return
    if not (0.55 * left.size < right.baseline - left.baseline < 1.75 * left.size):
        return
    if abs(end.size - start.size) > 1.6 or end.italic != start.italic:
        return
    left.soft_hyphen = True
    end.lexical = start.lexical = True


def _classify(line):
    words = line.words
    ok = [w.regular_glyphs and w.lexical and .83 * line.size <= w.size <= 1.20 * line.size
          and abs(w.baseline - line.baseline) < max(2., line.size * .20) for w in words]
    for i, word in enumerate(words):
        core = re.sub("[^A-Za-z]", "", word.text)
        if not word.italic or len(core) > 3:
            continue
        # An isolated italic "am" between symbols may really be a with a
        # subscript m. Short italics embedded in emphasized prose are fine.
        if not any(words[j].italic and ok[j] and len(words[j].text.strip('.,;:()')) > 3
                   for j in (i - 1, i + 1) if 0 <= j < len(words)):
            ok[i] = False
    # A wide missing interval inside a line may contain unrecognized symbols.
    if any(b.x0 - a.x1 > 1.5 * line.size or b.x0 < a.x0 - 1
           for a, b in zip(words, words[1:])):
        return
    if len(words) == 1 and (len(words[0].text) <= 3 or not words[0].text.isalpha()):
        return
    if all(ok):
        line.trusted = True
        line.markdown = _markdown(words)
        return
    if not (7.0 <= line.size <= 13.0 and len(words) >= 5 and sum(ok) >= 3):
        return
    # Never introduce text breaks inside an expression just because OCR called
    # one variable "a" or mistook a group of letters for an English word.
    groups = []
    for safe, items in groupby(zip(words, ok), key=lambda pair: pair[1]):
        run_words = [w for w, _ in items]
        keep = safe and (len(run_words) >= 2 and
                         any(len(re.sub(r"[^A-Za-z]", "", w.text)) >= 3 for w in run_words))
        if groups and groups[-1][0] == keep:
            groups[-1][1].extend(run_words)
        else:
            groups.append((keep, run_words))
    safe_words = [w for safe, run_words in groups if safe for w in run_words]
    if len(safe_words) < 3 or sum(len(w.text) for w in safe_words) < 14 or len(groups) > 7:
        return
    if any((run[-1].x1 - run[0].x0) > 113 for safe, run in groups if not safe):
        return
    line.runs = [Run("text" if safe else "scan", _markdown(run) if safe else
                     " ".join(w.text for w in run), run[0].x0, run[-1].x1)
                 for safe, run in groups]


def page_lines(page):
    """Read the hidden OCR, retaining uncertain lines and glyph positions."""
    flags = fitz.TEXTFLAGS_RAWDICT & ~fitz.TEXT_PRESERVE_IMAGES
    lines = []
    for block in page.get_text("rawdict", flags=flags)["blocks"]:
        for record in block.get("lines", []):
            line = _read_line(record)
            if line:
                lines.append(line)
    lines.sort(key=lambda line: (line.baseline, line.bbox[0]))
    long_lefts = [l.bbox[0] for l in lines if l.bbox[2] - l.bbox[0] > page.rect.width * .47]
    left = min(long_lefts) if len(long_lefts) < 4 and long_lefts else None
    if len(long_lefts) >= 4:
        left = sorted(long_lefts)[len(long_lefts) // 4]
    for i, line in enumerate(lines):
        if left is not None:
            line.indented = left + 5.5 <= line.bbox[0] < left + 30
        if i + 1 < len(lines):
            _word_wrap(line, lines[i + 1])
    for line in lines:
        _classify(line)
    return lines


def mixed_runs(line):
    """Return source-glyph x extents of alternating prose and inline scans."""
    return line.runs


def starts_paragraph(previous, current):
    if previous is None:
        return True
    return (current.indented and current.bbox[0] > previous.bbox[0] + 4
            or current.baseline - previous.baseline > 1.68 * max(current.size, previous.size)
            or abs(current.size - previous.size) > 1.7
            or (previous.italic != current.italic and
                (previous.italic and len(previous.words) <= 6 or
                 current.italic and len(current.words) <= 6)))


def paragraphs(lines):
    """Reflow a consecutive run of *trusted* OCR lines in Markdown."""
    result = []
    previous = None
    for line in lines:
        if not line.trusted:
            raise ValueError("paragraphs() requires trusted lines")
        if starts_paragraph(previous, line):
            result.append(line.markdown)
        elif previous.soft_hyphen:
            a = re.search(r"-(\**)$", result[-1])
            b = re.match(r"^(\**)", line.markdown)
            if a and a[1] == b[1]:
                result[-1] = result[-1][:a.start()] + line.markdown[b.end():]
            else:
                result[-1] = re.sub(r"-(\**)$", r"\1", result[-1]) + line.markdown
        else:
            result[-1] += " " + line.markdown
        previous = line
    return result
