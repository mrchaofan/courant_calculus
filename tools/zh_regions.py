"""Locate the published English crops in the OCR layer for Chinese translation."""

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import re
import tempfile

import extract
from prose import page_lines

WORK = Path(tempfile.gettempdir()) / "courant-zh"
OPENINGS = {p["start_pdf"] for p in extract.BOOK["parts"] if p["kind"] == "chapter"}


class RegionIndex(extract.PageImage):
    def __init__(self, page, number):
        super().__init__(page, number)
        self.regions = {}
        self.ocr = page_lines(page)
        global recorded
        recorded = self

    def save_crop(self, target, box, sideways=False):
        x0, y0, x1, y1 = (int(v) for v in box)
        self.regions[target.name] = (x0, y0, x1, y1)
        return (y1-y0, x1-x0) if sideways else (x1-x0, y1-y0)


def record(n):
    if n in OPENINGS:
        return
    extract.extract_page(n, image_type=RegionIndex, cache_dir=WORK/"replay")
    image = recorded
    def word(w):
        return [w.text, round(w.x0,2), round(w.x1,2), w.lexical, w.regular_glyphs, w.italic, round(w.size,2)]
    lines = [[round(l.baseline,2), [round(v,2) for v in l.bbox], round(l.size,2),
              l.indented, [word(w) for w in l.words]] for l in image.ocr]
    data = [image.regions, [image.ox,image.oy,image.sx,image.sy], lines]
    (WORK/"pages"/f"{n}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",",":")))


if __name__ == "__main__":
    for name in ("pages","replay"):
        (WORK/name).mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(6) as pool:
        for i,_ in enumerate(pool.map(record, range(26,675)),1):
            if i%100==0:
                print(f"Located crops on {i}/649 pages", flush=True)
