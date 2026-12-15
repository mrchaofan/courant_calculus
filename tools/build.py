"""Build both Markdown editions into a relocatable static site under output/."""

import argparse
from html import escape
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import quote, unquote, urlsplit

import markdown
from PIL import Image

from layout import chapter_page, home_page
from source_paths import ROOT, SOURCES, normalize_source_links

MD = SOURCES / "en" / "markdown"
BOOK = json.loads((ROOT / "tools/book_contents.json").read_text())
PARTS = BOOK["parts"]
ZH = json.loads((ROOT / "tools/zh_titles.json").read_text())
MARKER = re.compile(r'^<a id="page-(\d+)"></a>\n\n## ([^\n]+)\n\n\[(?:Original page|原始扫描页)\]\(([^)]+)\)\n', re.M)
BAND = re.compile(r'<p>(<a href="[^"]+"><img [^>]*?/?></a>)</p>')
IMAGE = re.compile(r'<img\b[^>]*>')
REFERENCE = re.compile(r'(?P<open>\]\(|\b(?:src|href)=")(?P<url>[^\s)"<>]+)')
HTML_REFERENCE = re.compile(r'\b(src|href)="([^"]+)"')


def labels(part, lang="en"):
    if lang == "zh-Hans":
        return f'第 {part["number"]} 章' if part["kind"] == "chapter" else ("第一卷" if part["kind"] == "front" else "卷末")
    if part["kind"] == "chapter":
        return f'Chapter {part["number"]}'
    if part["kind"] == "front":
        return "Volume I"
    return "Back matter"


def assemble():
    from extract import CACHE, file_stem, print_label
    from en_reviewed import crop_reviewed, reviewed_pages, text_headings
    from en_band_reflow import apply_bands
    from en_inline_reflow import apply_inline, write_crops
    from en_figure_reflow import apply_figures, rebuild_crops

    supplements = json.loads((ROOT / "tools/supplement_pages.json").read_text())
    openings = ROOT / "tools/opening_pages.json"
    if openings.exists():
        supplements.update(json.loads(openings.read_text()))
    supplements.update(reviewed_pages())
    crop_reviewed()
    rebuild_crops()
    write_crops()
    MD.mkdir(parents=True, exist_ok=True)
    for part in PARTS:
        title = part["title"]
        if part["kind"] == "chapter":
            title = f'Chapter {part["number"]}. {title}'
        output = [f"# {title}"]
        for n in range(part["start_pdf"], part["end_pdf"] + 1):
            label = print_label(n)
            leaf_title = {"C1":"Cover", "N1":"Series title", "N2":"Publisher"}.get(label, f"Page {label}")
            name = file_stem(n)
            image_url = f"../scans/{name}" + (".jpg" if n == 1 else ".png")
            output.extend([f'<a id="page-{n}"></a>', f"## {leaf_title}", f"[Original page]({image_url})"])
            if str(n) in supplements:
                if n == 8:
                    output.append("### Preface")
                output.append(supplements[str(n)])
            elif part["kind"] == "chapter":
                output.append((CACHE / f"{n}.md").read_text())
            else:
                output.append(f"[![Original {leaf_title.lower()}]({image_url})]({image_url})")
        chapter = normalize_source_links("\n\n".join(output).rstrip() + "\n", "en")
        if part["kind"] == "chapter":
            chapter = apply_figures(chapter)
            chapter = apply_inline(chapter)
            chapter = apply_bands(chapter)
            chapter = text_headings(chapter)
        (MD / f'{part["id"]}.md').write_text(chapter, encoding="utf-8")
    rows = [f'# {BOOK["title"]}, Volume {BOOK["volume"]}', "Richard Courant and Fritz John", "## Contents"]
    for part in PARTS:
        label = (f'Chapter {part["number"]}. ' if part["kind"] == "chapter" else "") + part["title"]
        rows.append(f'- [{label}]({part["id"]}.md)')
    (MD / "contents.md").write_text("\n\n".join(rows)+"\n", encoding="utf-8")


def enhance_image(match, destination):
    tag = match.group()
    src = re.search(r'\bsrc="([^"]+)"', tag)
    if not src:
        return tag
    if not re.search(r'\bwidth="', tag):
        with Image.open(destination / unquote(urlsplit(src[1]).path)) as original:
            width, height = original.size
        tag = re.sub(r'\s*/?>$', f' width="{width}" height="{height}" />', tag)
    return tag.replace("<img ", '<img loading="lazy" decoding="async" ', 1)


def band_figure(match):
    image_link = match[1]
    width = int(re.search(r'\bwidth="(\d+)"', image_link)[1])
    if width < 2150 and re.search(r'(?:/|href=")scans/(p\d+/b\d+|(?:openings|zh-reviewed|zh-display|reviewed|reflow-bands|reflow-figures)/[^"]+)\.png"', image_link):
        # These are source-resolution crops of centered material, at 600 dpi.
        return f'<figure class="scan-band compact-plate" style="width:{width/83.33:.3f}em">{image_link}</figure>'
    return f'<figure class="scan-band">{image_link}</figure>'


def html_url(url):
    """Resolve a published Markdown reference from its corresponding HTML page."""
    path, marker, anchor = url.partition("#")
    if path.endswith(".md"):
        page = "index.html" if path == "contents.md" else path[:-3] + ".html"
        return page + marker + anchor
    return url.removeprefix("../")


MATH = re.compile(r"(?<!\\)(?P<delimiter>[$][$]?)(?=\S)(?P<tex>[^$\n]+?)(?<!\s)(?P=delimiter)")


def render_markdown(source):
    """Keep TeX editable in Markdown and ship native MathML without client scripts."""
    equations = []

    def reserve(match):
        from latex2mathml.converter import convert
        display = match["delimiter"] == "$$"
        equation = convert(match["tex"], display="block" if display else "inline")
        if display:
            equation = f'<span class="display-equation">{equation}</span>'
        equations.append(equation)
        return f"COURANTMATH{len(equations) - 1}END"

    source = MATH.sub(reserve, source)
    markup = markdown.markdown(source, extensions=["attr_list", "sane_lists"], output_format="html5")
    if equations:
        markup = re.sub(r"COURANTMATH(\d+)END", lambda m: equations[int(m[1])], markup)
    return markup


def render_part(part, destination, lang):
    zh = lang == "zh-Hans"
    source = (destination / "markdown" / (part["id"] + ".md")).read_text(encoding="utf-8")
    markers = list(MARKER.finditer(source))
    expected = list(range(part["start_pdf"], part["end_pdf"] + 1))
    if [int(m[1]) for m in markers] != expected:
        raise ValueError(f'Incomplete page sequence in {part["id"]}')
    contents = []
    letters = []
    for i, m in enumerate(markers):
        end = markers[i+1].start() if i+1 < len(markers) else len(source)
        page_md = source[m.end():end].strip()
        markup = render_markdown(page_md)
        markup = HTML_REFERENCE.sub(lambda match: f'{match[1]}="{html_url(match[2])}"', markup)
        markup = IMAGE.sub(lambda match: enhance_image(match, destination), markup)
        markup = BAND.sub(band_figure, markup)
        if part["id"] == "index-of-terms":
            def letter_heading(match):
                letter = match[1]
                letters.append({"id": "index-" + letter, "title": letter})
                return f'<h4 id="index-{letter}">{letter}</h4>'
            markup = re.sub(r"<h4>([A-Z])</h4>", letter_heading, markup)
        markup = re.sub(r'(<h3 id="[^"]+">)<a (?=href="[^"]+"><img )', r'\1<a class="figure-zoom" ', markup)
        label = escape(m[2])
        url = escape(html_url(m[3]), quote=True)
        original = "原始扫描页" if zh else "Original page"
        scan_label = f"查看原始扫描页，{label}" if zh else f"View original scan, {label.lower()}"
        contents.append(f'<section class="book-page" id="page-{m[1]}" aria-label="{label}">\n<header class="page-marker"><span>{label}</span><a href="{url}" aria-label="{scan_label}">{original} <span aria-hidden="true">↗</span></a></header>\n{markup}\n</section>')

    sections = []
    for i,s in enumerate(part["sections"]):
        anchor = f'{part["id"]}-s{i+1}'
        if f'{{#{anchor}}}' not in source:
            anchor = f'page-{s["pdf_page"]}'
        text = " ".join(filter(None,(s.get("number"),s["title"])))
        if zh:
            text = ZH[part["id"]]["sections"][i]
        sections.append({"id":anchor,"title":text})
    return "\n".join(contents), letters or sections


def relative_url(target, directory):
    return quote(Path(os.path.relpath(target, directory)).as_posix())


def publish_markdown(locale, destination, resources):
    source_root = SOURCES.resolve()
    source_dir = source_root / locale / "markdown"
    markdown_dir = destination / "markdown"
    markdown_dir.mkdir(parents=True, exist_ok=True)

    def resource_link(match):
        url = match["url"]
        parsed = urlsplit(url)
        if not parsed.path or parsed.scheme or parsed.netloc or parsed.path.endswith(".md"):
            return match[0]
        source = (source_dir / unquote(parsed.path)).resolve()
        if not source.is_file():
            raise FileNotFoundError(source)
        name = source.relative_to(source_root)
        if name.parts[0] == "assets":
            name = name.relative_to("assets")
        target = resources / name
        if not target.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        return match["open"] + parsed._replace(path=relative_url(target, markdown_dir)).geturl()

    for source in sorted(source_dir.glob("*.md")):
        text = REFERENCE.sub(resource_link, source.read_text(encoding="utf-8"))
        (markdown_dir / source.name).write_text(text, encoding="utf-8")


def publish_edition(lang, destination, alternate, resources):
    zh = lang == "zh-Hans"
    entries = [{
        "href": p["id"] + ".html",
        "title": ZH[p["id"]]["title"] if zh else p["title"],
        "number": p.get("number"),
        "label": labels(p, lang), "kind": p["kind"],
        "pages": p["start_label"] + "–" + p["end_label"],
    } for p in PARTS]
    asset_prefix = relative_url(resources, destination) + "/"
    for i, part in enumerate(PARTS):
        name = entries[i]["href"]
        rendered, sections = render_part(part, destination, lang)
        href = "markdown/" + part["id"] + ".md"
        html = chapter_page(entries, i, rendered, sections, href, lang,
                            alternate_href=relative_url(alternate / name, destination), asset_prefix=asset_prefix)
        (destination / name).write_text(html, encoding="utf-8")
    home = home_page(entries, lang=lang, alternate_href=relative_url(alternate / "index.html", destination),
                     asset_prefix=asset_prefix)
    (destination / "index.html").write_text(home, encoding="utf-8")


def build_site(site, asset_prefix):
    resources = site / asset_prefix
    ignore = shutil.ignore_patterns(".DS_Store", "._*")
    shutil.copytree(SOURCES / "assets", resources, dirs_exist_ok=True, ignore=ignore)
    for locale, lang, destination, alternate in [
        ("en", "en", site, site / "zh"),
        ("zh", "zh-Hans", site / "zh", site),
    ]:
        publish_markdown(locale, destination, resources)
        publish_edition(lang, destination, alternate, resources)
    (site / ".nojekyll").touch()


def relative_directory(value):
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or any(c in value for c in "\\:#?"):
        raise argparse.ArgumentTypeError("use a relative directory inside output/, such as static/book")
    return path


def publish(asset_prefix):
    # Build beside the destination, so an incomplete build cannot replace the last good site.
    output = ROOT / "output"
    with TemporaryDirectory(dir=ROOT, prefix=".book-build-") as temp:
        site = Path(temp) / "site"
        build_site(site, asset_prefix)
        previous = Path(temp) / "previous"
        if output.exists():
            output.rename(previous)
        try:
            site.rename(output)
        except OSError:
            if previous.exists() and not output.exists():
                previous.rename(output)
            raise
    print(f"Built English and Chinese editions in {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assemble", action="store_true", help="reassemble English Markdown from extraction results first")
    parser.add_argument("--asset-prefix", type=relative_directory, default="assets", metavar="DIR",
                        help="relative directory for published resources, e.g. assets or static/book (default: assets)")
    args = parser.parse_args()
    if args.assemble:
        assemble()
    publish(args.asset_prefix)
