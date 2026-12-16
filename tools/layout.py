"""Shared typographic layouts for the English and Chinese offline editions."""

from html import escape


BOOK = "Introduction to Calculus and Analysis"
ZH_BOOK = "微积分和数学分析引论"
UI_ZH = {
    "Classics in Mathematics": "数学经典",
    "Contents": "目录", "Index": "索引", "Book navigation": "全书导航",
    "Skip to content": "跳至正文", "Back to top": "回到顶部", "Reading progress": "本页阅读进度",
    "Courant & John": "柯朗 · 约翰", "Volume I": "第一卷",
    "Original scan": "原始扫描页", "Image zoom": "图像缩放", "Locate expression": "定位原式", "Fit image": "适应窗口",
    "Zoom 2×": "放大两倍", "Actual size": "原始大小", "Close": "关闭",
    "Close image": "关闭图像", "Image viewing area": "图像查看区域",
    "Chapters": "各章目录", "Chapter": "章", "Pages": "页码",
    "Front matter": "卷首", "Back matter": "卷末", "Cover and title pages": "封面与书名页",
    "Preface": "前言", "Printed contents": "原书目录", "Additional contents": "其他内容",
    "With 204 illustrations": "插图 204 幅", "View contents": "浏览目录",
    "Figure 4.3": "图 4.3", "Epicycloid.": "外摆线。",
    "A circle rolling on a fixed circle, tracing the epicycloid through point P.":
        "一个圆沿固定圆滚动，圆周上的点 P 描出一条外摆线。",
    "p. 330": "第 330 页", "View in chapter": "查看正文",
    "Edition": "原书版本", "Reprint of the 1989 edition": "据 1989 年版重印",
    "In this chapter": "本章目录", "In this section": "本节目录",
    "Go to page": "跳至页码", "Choose a page": "选择页码", "Markdown source": "Markdown 源文件",
    "Adjacent chapters": "相邻章节", "Previous": "上一节", "Next": "下一节",
}


def e(value):
    return escape(str(value or ""), quote=True)


def translations(lang):
    return UI_ZH.__getitem__ if lang == "zh-Hans" else str


def _pages_label(pages, lang):
    return f"第 {pages} 页" if lang == "zh-Hans" else f"Pages {pages}"


def _document(title, entries, body, lang, is_home=False, alternate_href=None, asset_prefix="assets/"):
    t = translations(lang)
    contents = "#contents" if is_home else "index.html#contents"
    index = next((entry for entry in entries if entry["href"] == "index-of-terms.html"), None)
    index_link = f'<a href="{e(index["href"])}">{t("Index")}</a>' if index else ""
    language_link = ""
    alternate_link = ""
    if alternate_href:
        other_lang, label = ("en", "English") if lang == "zh-Hans" else ("zh-Hans", "中文")
        language_link = f'<a class="language-switch" href="{e(alternate_href)}" hreflang="{other_lang}" lang="{other_lang}">{label}</a>'
        alternate_link = f'<link rel="alternate" hreflang="{other_lang}" href="{e(alternate_href)}">'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{e(title)}</title>
{alternate_link}
<link rel="stylesheet" href="{e(asset_prefix)}reader.css">
<script src="{e(asset_prefix)}reader.js" defer></script>
</head>
<body id="top">
<progress id="reading-progress" max="100" value="0" aria-label="{t("Reading progress")}" hidden></progress>
<a class="skip" href="#main">{t("Skip to content")}</a>
<header class="masthead frame">
  <a class="masthead-top" href="#top" aria-label="{t("Back to top")}" title="{t("Back to top")}"></a>
  <a class="wordmark" href="index.html"><span class="integral" aria-hidden="true">∫</span><span>{t("Classics in Mathematics")}</span></a>
  <nav aria-label="{t("Book navigation")}"><a href="{contents}">{t("Contents")}</a>{index_link}{language_link}</nav>
</header>
{body}
<footer class="imprint frame"><span>{e(t("Courant & John"))} <i>·</i> {t("Volume I")}</span><a href="#top">{t("Back to top")} <span aria-hidden="true">↑</span></a></footer>
<dialog class="image-viewer" id="image-viewer" aria-labelledby="viewer-title">
  <div class="viewer-bar">
    <span id="viewer-title">{t("Original scan")}</span>
    <div class="viewer-actions"><select id="viewer-size" aria-label="{t("Image zoom")}"><option value="fit">{t("Fit image")}</option><option value="focus" hidden>{t("Locate expression")}</option><option value="double">{t("Zoom 2×")}</option><option value="actual">{t("Actual size")}</option></select><button type="button" id="viewer-close" aria-label="{t("Close image")}">{t("Close")} <span aria-hidden="true">×</span></button></div>
  </div>
  <div class="image-stage" tabindex="0" aria-label="{t("Image viewing area")}"></div>
</dialog>
</body></html>
"""


def _contents_row(entry, lang, chapter=False):
    pages = entry.get("pages", "")
    page_text = f'<span class="range" aria-label="{e(_pages_label(pages, lang))}">{e(pages)}</span>' if pages else ""
    ordinal = ""
    if chapter:
        number = entry.get("number") or entry["label"].split()[-1]
        ordinal = f'<span class="toc-number" aria-label="{e(entry["label"])}">{e(number)}</span>'
    return f'<li><a href="{e(entry["href"])}">{ordinal}<span class="toc-title">{e(entry["title"])}</span>{page_text}<span class="entry-arrow" aria-hidden="true">↗</span></a></li>'


def _secondary_list(title, entries, lang):
    if not entries:
        return ""
    return f'<section class="supplement"><h3>{e(title)}</h3><ul class="supplement-list">{"".join(_contents_row(row, lang) for row in entries)}</ul></section>'


def home_page(entries, hero=None, lang="en", alternate_href=None, asset_prefix="assets/"):
    t = translations(lang)
    zh = lang == "zh-Hans"
    chapters = [entry for entry in entries if entry.get("kind") == "chapter"]
    opening = chapters[0] if chapters else entries[0]
    chapter_pos = entries.index(opening)
    front = [entry for entry in entries[:chapter_pos] if entry not in chapters]
    back = [entry for entry in entries[chapter_pos:] if entry not in chapters]
    if len(front) == 1 and front[0].get("kind") == "front":
        front_href = front[0]["href"]
        front = [
            {"title": t("Cover and title pages"), "href": front_href},
            {"title": t("Preface"), "href": front_href + "#page-8", "pages": "v"},
            {"title": t("Printed contents"), "href": front_href + "#page-11", "pages": "ix"},
        ]
    hero = hero or {
        "src": asset_prefix + "epicycloid.webp",
        "number": t("Figure 4.3"), "caption": t("Epicycloid."),
        "alt": t("A circle rolling on a fixed circle, tracing the epicycloid through point P."),
        "href": chapters[3]["href"] + "#page-355" if len(chapters) > 3 else "",
        "reference": t("p. 330"),
    }
    figlink = ""
    if hero.get("href"):
        figlink = f'<a href="{e(hero["href"])}">{e(hero.get("reference", t("View in chapter")))} <span aria-hidden="true">↗</span></a>'
    enlarge = "放大" if zh else "Enlarge "
    artwork = f"""<figure class="hero-plate">
      <a href="{e(hero["src"])}" class="figure-zoom" aria-label="{enlarge}{e(hero.get("number", ""))}"><img src="{e(hero["src"])}" alt="{e(hero.get("alt", hero.get("caption")))}"></a>
      <figcaption><span><b>{e(hero.get("number", ""))}</b> <i>{e(hero.get("caption", ""))}</i></span>{figlink}</figcaption>
    </figure>"""
    primary = "".join(_contents_row(entry, lang, chapter=True) for entry in chapters)
    label = opening.get("label") or opening["title"]
    read = f'阅读{e(label)}' if zh else f'Read {e(label)}'
    book_heading = '<span>微积分和</span><span>数学分析引论</span>' if zh else '<i>Introduction to</i><span>Calculus and Analysis</span>'
    authors = '理查德·柯朗 <i>与</i> 弗里茨·约翰' if zh else 'Richard Courant <i>&amp;</i> Fritz John'
    body = f"""<main id="main" class="frame home">
<section class="book-cover" aria-labelledby="book-title">
  <div class="cover-type">
    <div class="eyebrow volume-line"><span>{t("Volume I")}</span><span>{t("With 204 illustrations")}</span></div>
    <h1 id="book-title">{book_heading}</h1>
    <p class="byline">{authors}</p>
    <div class="cover-tools"><a class="primary-link" href="{e(opening["href"])}">{read} <span aria-hidden="true">→</span></a><a class="text-link" href="#contents">{t("View contents")} <span aria-hidden="true">↓</span></a></div>
  </div>
  {artwork}
</section>
<section class="contents" id="contents" aria-labelledby="contents-heading">
  <div class="contents-head"><h2 id="contents-heading">{t("Contents")}</h2><span class="eyebrow">{t("Volume I")}</span></div>
  <div class="contents-grid">
    <section class="chapter-list" aria-label="{t("Chapters")}"><div class="list-head"><span>{t("Chapter")}</span><span>{t("Pages")}</span></div><ol class="chapters">{primary}</ol></section>
    <aside class="supplements" aria-label="{t("Additional contents")}">{_secondary_list(t("Front matter"), front, lang)}{_secondary_list(t("Back matter"), back, lang)}<section class="edition"><h3>{t("Edition")}</h3><p>Springer<br><i>{t("Reprint of the 1989 edition")}</i></p></section></aside>
  </div>
</section>
</main>"""
    title = f"{ZH_BOOK}（第一卷）" if zh else f"{BOOK}, Volume I — Courant & John"
    return _document(title, entries, body, lang, is_home=True, alternate_href=alternate_href, asset_prefix=asset_prefix)


def _section_links(sections, summary):
    if not sections:
        return ""
    items = "".join(f'<li><a href="#{e(s["id"])}">{e(s["title"])}</a></li>' for s in sections)
    return f'<nav class="section-nav" aria-label="{e(summary)}"><ul>{items}</ul></nav>'


def _adjacent(entry, direction, lang):
    if not entry:
        return '<span></span>'
    arrow = "← " if direction == "Previous" else ""
    tail = " →" if direction == "Next" else ""
    return f'<a class="turn-{direction.lower()}" href="{e(entry["href"])}"><span class="eyebrow">{arrow}{translations(lang)(direction)}{tail}</span><strong>{e(entry["title"])}</strong></a>'


def chapter_page(entries, index, content_html, sections=(), markdown_href=None, lang="en", alternate_href=None, asset_prefix="assets/"):
    t = translations(lang)
    entry = entries[index]
    title = entry["title"]
    label = entry.get("label") or t("Volume I")
    pages = entry.get("pages")
    page_range = f'<span>{e(_pages_label(pages, lang))}</span>' if pages else ""
    markdown = f'<a class="source-link" href="{e(markdown_href)}">{t("Markdown source")} <span aria-hidden="true">↗</span></a>' if markdown_href else ""
    summary = t("In this chapter" if entry.get("kind") == "chapter" else "In this section")
    body = f"""<main class="frame reader" id="main">
  <header class="chapter-title">
    <a class="return-link" href="index.html#contents"><span aria-hidden="true">←</span> {t("Contents")}</a>
    <div class="eyebrow volume-line"><span>{e(label)}</span>{page_range}</div>
    <h1>{e(title)}</h1>
  </header>
  <div class="reader-layout">
    <aside class="reading-rail"><details class="reading-menu" open><summary>{summary}</summary>
      <div class="rail-body">
        <div class="page-jump" hidden><label for="page-jump">{t("Go to page")}</label><select id="page-jump"><option value="">{t("Choose a page")}</option></select></div>
        {_section_links(sections, summary)}{markdown}
      </div></details></aside>
    <article class="book-text" aria-label="{e(title)}">{content_html}</article>
  </div>
  <nav class="turn-page" aria-label="{t("Adjacent chapters")}">{_adjacent(entries[index - 1] if index > 0 else None, "Previous", lang)}{_adjacent(entries[index + 1] if index + 1 < len(entries) else None, "Next", lang)}</nav>
</main>"""
    window_title = f"{title} — {ZH_BOOK}（第一卷）" if lang == "zh-Hans" else f"{title} — {BOOK}, Volume I"
    return _document(window_title, entries, body, lang, alternate_href=alternate_href, asset_prefix=asset_prefix)
