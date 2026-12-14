"""Turn each scan into reflowable Markdown without interpreting mathematical glyphs."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import difflib
import json
from pathlib import Path
import re
import tempfile

import fitz
import numpy as np
from PIL import Image

from prose import Run, page_lines, starts_paragraph
from source_paths import ROOT, SOURCES, scan_file, scan_href

SCANS = SOURCES / "scans"
BOOK = json.loads((ROOT / "tools/book_contents.json").read_text())
FIGURES = json.loads((ROOT / "tools/figure_guards.json").read_text())
SOURCE = SOURCES / "Introduction to Calculus and Analysis I.pdf"
CACHE = Path(tempfile.gettempdir()) / "courant-english-edition-pages"
PDF = None


def file_stem(number):
    return f"p{number:04d}"


def print_label(number):
    if number <= 3:
        return ["C1", "N1", "N2"][number - 1]
    if number <= 25:
        front = "i ii iii iv v vi vii ix x xi xii xiii xiv xv xvi xvii xviii xix xx xxi xxii xxiii".split()
        return front[number - 4]
    return str(number - (25 if number <= 676 else 24))


def part_for(number):
    return next(p for p in BOOK["parts"] if p["start_pdf"] <= number <= p["end_pdf"])


def section_title(section):
    return " ".join(filter(None, (section.get("number"), section["title"])))


def norm(string):
    return re.sub(r"[^a-z0-9]+", "", string.lower())


def section_id(part, index):
    return f'{part["id"]}-s{index + 1}'


class PageImage:
    def __init__(self, page, number):
        self.name = file_stem(number)
        self.number = number
        self.label = print_label(number)
        xref = page.get_images()[0][0]
        rect, _ = page.get_image_rects(xref, transform=True)[0]
        pix = fitz.Pixmap(page.parent, xref)
        self.sx, self.sy = pix.width / rect.width, pix.height / rect.height
        self.ox, self.oy = rect.x0, rect.y0
        if pix.n == 3:
            self.image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            self.ink = None
        else:
            values = np.frombuffer(pix.samples_mv, dtype=np.uint8).reshape(pix.height, pix.width)
            self.ink = (values > 127) if pix.alpha else (values < 128)
            # Keep the original bitmap at its embedded resolution.
            self.image = Image.fromarray(~self.ink)
            self.rows = self.ink.any(axis=1)
        self.inline_count = 0
        self.band_count = 0
        self.bounds = (0, self.image.width)
        self.path = SCANS / (self.name + (".jpg" if pix.n == 3 else ".png"))
        if not self.path.exists():
            if pix.n == 3:
                # The cover is a single embedded JPEG.
                self.path.write_bytes(page.parent.extract_image(xref)["image"])
            else:
                self.image.save(self.path, compress_level=6)

    def x(self, pt):
        return round((pt - self.ox) * self.sx)

    def y(self, pt):
        return round((pt - self.oy) * self.sy)

    @staticmethod
    def gap(occupied, target, lo, hi, minimum):
        """Choose a blank run at a proposed boundary, or leave the region intact."""
        lo, hi = max(0, int(lo)), min(len(occupied), int(hi) + 1)
        if lo >= hi:
            return None
        intervals = np.flatnonzero(np.diff(np.r_[False, ~occupied[lo:hi], False])).reshape(-1, 2)
        choices = [(lo + (a + b) // 2) for a, b in intervals if b - a >= minimum]
        return min(choices, key=lambda x: abs(x - target)) if choices else None

    def horizontal_gap(self, pt, radius=3.1):
        return self.gap(self.rows, self.y(pt), self.y(pt-radius), self.y(pt+radius), 4)

    def line_area(self, line, others, optical=False):
        x0, y0, x1, y1 = line.bbox
        if not (7 <= line.size <= 13 and line.words):
            return None
        if x0 > 123 or x1 < 100:
            # Centered lines are frequently formulas or figure labels.
            return None
        if re.match(r"^(figure|fig\.)\s*[\dIl]", line.text, re.I):
            return None
        if any(a is not line and abs(a.baseline - line.baseline) < line.size * .61 for a in others):
            return None
        top = self.horizontal_gap(y0 + .7)
        bottom = self.horizontal_gap(y1 + 1.0)
        if top is None or bottom is None or bottom <= top:
            return None
        slab = self.ink[top:bottom]
        occupied = slab.any(axis=0)
        ys = np.flatnonzero(self.rows[top:bottom])
        if ys.size == 0 or not .42 * line.size <= (ys[-1] - ys[0]) / self.sy <= 1.34 * line.size:
            return None
        outside = occupied.copy()
        for word in line.words:
            left = max(0, self.x(word.x0 - 1.1))
            right = min(len(outside), self.x(word.x1 + 1.15))
            outside[left:right] = False
        if outside.any():
            # Only an optical line can preserve ink between recognized words.
            if not optical:
                return None
            extents = np.flatnonzero(occupied)
            if extents[0] < self.x(line.words[0].x0 - 2.25) or extents[-1] > self.x(line.words[-1].x1 + 2.25):
                return None
        if line.simple_mixed or optical:
            # A separated exponent, fraction denominator or bound can lie on
            # the far side of a white row. Retain the surrounding scan when a
            # small component sits close to a prospective inline expression.
            unsafe = ([(self.x(x0), self.x(x1))] if optical else
                      [(self.x(r.x0-1), self.x(r.x1+1)) for r in line.runs if r.kind == "scan"])
            for a, b in [(max(0, top - self.y_dist(5.8)), top),
                         (bottom, min(self.image.height, bottom + self.y_dist(5.8)))]:
                nearby = self.ink[a:b].any(axis=0)
                if nearby.sum() > self.sx * 40:
                    continue
                if any(nearby[max(0, x):y].any() for x, y in unsafe):
                    return None
            for other in others:
                if other is line or len(other.text) > 14 or abs(other.baseline-line.baseline) > line.size * 1.55:
                    continue
                if any(self.x(other.bbox[0]) < y and self.x(other.bbox[2]) > x for x, y in unsafe):
                    return None
        return top, bottom, occupied

    def y_dist(self, distance):
        return round(distance * self.sy)

    def optical_runs(self, line, occupied):
        # For a prose line with a dubious transcription, retain every pixel.
        # Let it wrap only at a word space between two ordinary English words.
        w = line.words
        if len(w) < 3 or sum(word.lexical and word.regular_glyphs for word in w) < 3:
            return []
        begin = 0
        groups = []
        for i in range(len(w) - 1):
            left, right = w[i:i+2]
            if left.x1-w[begin].x0 < line.size*5 or i+1 == len(w)-1:
                continue
            if not (left.lexical and right.lexical and left.regular_glyphs and right.regular_glyphs):
                continue
            if len(left.text.strip(".,:;")) < 2 or len(right.text.strip(".,:;")) < 2:
                continue
            cut = self.gap(occupied, self.x((left.x1+right.x0)/2), self.x(left.x1-.6), self.x(right.x0+.6), 6)
            if cut is not None:
                groups.append(w[begin:i+1])
                begin = i+1
        groups.append(w[begin:])
        if any(group[-1].x1-group[0].x0 > line.size*14.5 for group in groups):
            return []
        return [Run("scan", "", group[0].x0, group[-1].x1) for group in groups]

    def save_crop(self, target, box, sideways=False):
        target.parent.mkdir(parents=True, exist_ok=True)
        crop = self.image.crop(box)
        if sideways:
            crop = crop.transpose(Image.Transpose.ROTATE_270)
        crop.save(target)
        return crop.width, crop.height

    def inline(self, line, top, bottom, occupied, runs=None):
        optical = runs is not None
        runs = runs or line.runs
        boundaries = [0]
        for a, b in zip(runs, runs[1:]):
            target = self.x((a.x1 + b.x0) / 2)
            cut = self.gap(occupied, target, self.x(a.x1 - .8), self.x(b.x0 + .8), 5)
            if cut is None or cut <= boundaries[-1]:
                return None
            boundaries.append(cut)
        boundaries.append(self.image.width)
        fragments = []
        for i, run in enumerate(runs):
            if run.kind == "text":
                fragments.append(run.text)
                continue
            left, right = boundaries[i:i+2]
            region = self.ink[top:bottom, left:right]
            xs, ys = np.flatnonzero(region.any(0)), np.flatnonzero(region.any(1))
            if not xs.size:
                return None
            box = (left + int(xs[0]) - 1, top + int(ys[0]) - 1,
                   left + int(xs[-1]) + 2, top + int(ys[-1]) + 2)
            fragments.append(box)
        pieces = []
        for piece in fragments:
            if isinstance(piece, str):
                pieces.append(piece)
                continue
            self.inline_count += 1
            filename = f"{self.name}/i{self.inline_count:03d}.png"
            target = scan_file("en", filename)
            crop_width, crop_height = self.save_crop(target, piece)
            width = crop_width / self.sx / line.size
            offset = (self.y(line.baseline) - piece[3]) / self.sy / line.size
            alt = "Original printed text" if optical else "Original inline notation"
            url = scan_href("en", target)
            pieces.append(f'<img class="inline-scan" src="{url}" alt="{alt}, page {self.label}" width="{crop_width}" height="{crop_height}" style="width:{width:.3f}em;height:auto;vertical-align:{offset:.3f}em">')
        return " ".join(pieces)

    def band(self, top, bottom, lines, compact=True):
        if top >= bottom:
            return ""
        active = np.flatnonzero(self.rows[top:bottom])
        if not len(active):
            return ""
        # Preserve the same horizontal measure throughout the original page.
        top2 = max(top, top + int(active[0]) - round(self.sy * 2))
        bottom2 = min(bottom, top + int(active[-1]) + 1 + round(self.sy * 2))
        self.band_count += 1
        filename = f"{self.name}/b{self.band_count:03d}.png"
        target = scan_file("en", filename)
        left, right = self.bounds
        if compact:
            contents = np.flatnonzero(self.ink[top2:bottom2].any(axis=0))
            first, last = int(contents[0]), int(contents[-1])+1
            width = right-left
            if last-first < width*.82 and abs((last+first)-(right+left)) < width*.22:
                # Narrow, centered equations retain their print size on phones.
                left, right = max(left, first-18), min(right, last+18)
        # The original page link retains the printed orientation.
        self.save_crop(target, (left, top2, right, bottom2),
                       sideways=self.number in (234, 260, 603, 604, 605))
        here = " ".join(l.text for l in lines if top2 <= self.y(l.baseline) <= bottom2)
        numbers = list(dict.fromkeys(re.findall(r"Figure\s+(\d+\.\d+)\b", here)))
        extra = ", including " + ", ".join("Figure " + n for n in numbers) if numbers else ""
        alt = f"Original typesetting on page {self.label}, passage {self.band_count}{extra}"
        url = scan_href("en", target)
        return f"[![{alt}]({url})]({url})"


def match_headings(lines, sections, top, bottom, scan):
    found = []
    stream = [l for l in lines if top < scan.y(l.baseline) < bottom]
    for ix, sec in sections:
        wanted = norm(" ".join(filter(None, (sec.get("number"), sec.get("body_title", sec["title"])))) )
        best = (.0, None)
        for i, line in enumerate(stream):
            starts_with_number = bool(re.match(r"^[*\s]*(?:[0-9AS]+[.,][A-Za-z0-9.]+|Part\b|Appendix\b|Supplement)", line.text, re.I))
            if not (starts_with_number or any(w.bold for w in line.words) or line.size > 11.5
                    or norm(line.text) in ("appendix", "supplement", "supplements", "problems")):
                continue
            for count in range(1, min(5, len(stream)-i) + 1):
                chunk = stream[i:i+count]
                if any(b.baseline-a.baseline > 23 for a,b in zip(chunk, chunk[1:])):
                    break
                raw = norm(" ".join(l.text for l in chunk))
                if len(raw) > len(wanted) * 1.36:
                    break
                score = difflib.SequenceMatcher(None, raw, wanted).ratio()
                if score > best[0]:
                    best = score, chunk
        if best[0] < .86:
            continue
        chunk = best[1]
        y0 = scan.horizontal_gap(min(l.bbox[1] for l in chunk) + .6)
        y1 = scan.horizontal_gap(max(l.bbox[3] for l in chunk) + .9)
        if y0 is None or y1 is None or any(not (b <= y0 or a >= y1) for a,b,_,_ in found):
            continue
        # Keep the printed form when the contents and body titles differ,
        # or when an asterisk, equation or other ornament is present.
        printed = " ".join(l.text for l in chunk)
        safe_title = (norm(printed) == wanted
                      and re.fullmatch(r"[A-Za-z0-9 ,.'’():–-]+", printed) is not None
                      and all(scan.line_area(l, lines) is not None for l in chunk))
        found.append((y0, y1, ix, (sec, safe_title)))
    return sorted(found)


def body_bounds(scan, lines, part):
    top, bottom = 0, scan.image.height
    if scan.number == part["start_pdf"]:
        titles = [l for l in lines if l.size > 15 and 105 < l.baseline < 195]
        if titles:
            top = scan.horizontal_gap(max(l.bbox[3] for l in titles) + 3, 5) or top
        folio = [l for l in lines if l.text == scan.label and l.baseline > 570]
        if folio:
            bottom = scan.horizontal_gap(folio[-1].bbox[1] - 1, 2) or bottom
    else:
        running = [l for l in lines if 45 < l.baseline < 61 and l.size <= 12]
        if running:
            top = scan.horizontal_gap(max(l.bbox[3] for l in running) + 1.3, 2.6) or top
    return top, bottom


def append_line(paragraph, previous, line, text):
    if previous and previous.soft_hyphen:
        a, b = re.search(r"-(\**)$", paragraph), re.match(r"^(\**)", text)
        if a and a[1] == b[1]:
            return paragraph[:a.start()] + text[b.end():]
    return (paragraph + " " + text).strip()


def extract_page(number, image_type=PageImage, cache_dir=CACHE):
    global PDF
    if PDF is None:
        PDF = fitz.open(SOURCE)
    part = part_for(number)
    page = PDF[number - 1]
    scan = image_type(page, number)
    if part["kind"] != "chapter":
        return number, 0, 0
    lines = page_lines(page)
    body0, body1 = body_bounds(scan, lines, part)
    used = np.flatnonzero(scan.ink[body0:body1].any(axis=0))
    if used.size:
        scan.bounds = (max(0, min(int(used[0]), scan.x(70)) - 12),
                       min(scan.image.width, max(int(used[-1]) + 1, scan.x(374)) + 12))
    sections = [(i,s) for i,s in enumerate(part["sections"]) if s["pdf_page"] == number]
    figures = [(scan.y(a), scan.y(b)) for a,b in FIGURES.get(str(number), [])]
    headings = [h for h in match_headings(lines, sections, body0, body1, scan)
                if not any(h[0] < b and h[1] > a for a,b in figures)]
    blocks = [(a,b,"heading",(i,s)) for a,b,i,s in headings]
    for line in lines:
        if not body0 < scan.y(line.baseline) < body1:
            continue
        area = scan.line_area(line, lines) if line.trusted or line.simple_mixed else None
        optical = None
        if not area:
            if len(line.words) < 3 or sum(w.lexical for w in line.words) < 3:
                continue
            area = scan.line_area(line, lines, optical=True)
            if not area:
                continue
            optical = scan.optical_runs(line, area[2])
            if not optical:
                continue
        a,b,columns = area
        if (a < body0 or b > body1 or any(a < y and b > x for x,y,_,_ in headings)
                or any(a < y and b > x for x,y in figures)):
            continue
        # Blank rows can be shared by adjacent lines. Normalize those below.
        blocks.append((a,b,"line",(line,columns,optical)))
    blocks.sort(key=lambda block: (block[0], block[1]))
    accepted, cursor = [], body0
    for y0, y1, kind, data in blocks:
        if y0 < cursor and scan.rows[y0:cursor].any():
            continue
        y0 = max(cursor, y0)
        if y0 >= y1:
            continue
        if kind == "line":
            line, columns, optical = data
            if optical is not None:
                rendering = scan.inline(line, y0, y1, columns, runs=optical)
            else:
                rendering = line.markdown if line.trusted else scan.inline(line, y0, y1, columns)
            if not rendering:
                continue
            data = (line, rendering)
        accepted.append((y0, y1, kind, data))
        cursor = y1

    # Keep both halves of a printed hyphenated word in the same format.
    # If one of its lines is a facsimile, retain the other with it.
    keep = {id(data[0]) for _, _, kind, data in accepted if kind == "line"}
    physical = [line for line in lines if len(line.words) >= 2]
    for _ in range(2):
        for left, right in zip(physical, physical[1:]):
            if not re.search(r"[a-z]{2,}-$", left.text, re.I):
                continue
            if not (0.5*left.size < right.baseline-left.baseline < 1.8*left.size):
                continue
            if (id(left) in keep) != (id(right) in keep):
                keep.discard(id(left))
                keep.discard(id(right))

    result, paragraph, previous, cursor = [], "", None, body0
    for i, (y0, y1, kind, data) in enumerate(accepted):
        if kind == "line":
            line, rendering = data
            if id(line) not in keep:
                continue
            if re.search(r"[a-z]{2,}-\**$", rendering, re.I):
                following = accepted[i+1][0] if i+1 < len(accepted) else body1
                if scan.rows[y1:following].any():
                    continue
        between = scan.band(cursor, y0, lines)
        if between or kind == "heading":
            if paragraph:
                result.append(paragraph)
                paragraph = ""
            previous = None
        if between:
            result.append(between)
        if kind == "heading":
            i, (s, safe_title) = data
            if safe_title:
                title = " ".join(filter(None, (s.get("number"), s.get("body_title", s["title"]))))
            else:
                title = scan.band(y0, y1, lines, compact=False)
                title = re.sub(r"(?<=!\[)[^\]]+", lambda _: section_title(s), title, count=1)
            result.append(f"### {title} {{#{section_id(part, i)}}}")
        else:
            footnote = (line.words[0].size < line.size*.78 and line.size < 9.5
                        and line.baseline > 455 and line.words[0].text in ("1","2","3","•","*"))
            if previous and (footnote or starts_paragraph(previous, line)):
                result.append(paragraph)
                paragraph, previous = "", None
            paragraph = append_line(paragraph, previous, line, rendering)
            previous = line
        cursor = y1
    if paragraph:
        result.append(paragraph)
    last = scan.band(cursor, body1, lines)
    if last:
        result.append(last)
    page_markdown = "\n\n".join(result)
    if number == 129:
        # The text layer reads the italic imaginary unit as punctuation.
        page_markdown = page_markdown.replace("powers of; higher", "powers of *i* higher")
    (cache_dir / f"{number}.md").write_text(page_markdown, encoding="utf-8")
    return number, scan.inline_count, scan.band_count


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", nargs="+", type=int)
    parser.add_argument("--workers", type=int, default=5)
    args = parser.parse_args()
    SCANS.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    pages = args.pages or list(range(1, BOOK["page_count"]+1))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for n, (page, inlines, bands) in enumerate(pool.map(extract_page, pages), 1):
            if n % 50 == 0 or len(pages) < 30 or n == len(pages):
                print(f"{n}/{len(pages)} pages processed (PDF page {page})", flush=True)


if __name__ == "__main__":
    run()
