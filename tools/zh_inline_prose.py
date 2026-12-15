"""Restore Chinese prose and original notation from reviewed mixed-language scans."""
import json
from pathlib import Path
import re


_REPLACEMENTS = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
_PARAGRAPHS = json.loads(
    Path(__file__).with_name("zh_inline_paragraphs.json").read_text(encoding="utf-8")
)
_INLINE_SCAN = re.compile(
    r'<img class="inline-scan" src="[^"]*/(p\d{4}/[^"/]+\.png)"[^>]*>'
)
_INLINE_MARKUP = re.compile(r'<img[^>]+>|<a\b.*?</a>|\[[^\]]+\]\([^)]+\)')
_REPEATED_TERM = re.compile(r"(平面|区间|第|若|的|轴)[ \t]+\1")
_REPEATED_FUNCTION = re.compile(r"函数[ \t]+函数(?=[ \t]+[fghφ])")
_REPEATED_SECTION = re.compile(
    r"(第 [\d.abcd]+ 节[（，][ ]*第 [\d–、]+ 页）?)[ \t]+节"
)


def _restore_paragraph(line: str, entry: dict) -> str:
    # Match the complete sentence before reordering its variables and references.
    # Keep the actual tags so that updated asset paths and dimensions survive.
    markup = []

    def index_tag(match):
        index = len(markup)
        markup.append(match[0])
        return "{" + str(index) + "}"

    if _INLINE_MARKUP.sub(index_tag, line) == entry["original"]:
        return entry["translation"].format(*markup)
    return line


def apply_inline_prose(chapter: str) -> str:
    """Replace visually verified fragments and restore the affected sentence order."""
    lines = chapter.split("\n")
    for index, line in enumerate(lines):
        keys = [match[1] for match in _INLINE_SCAN.finditer(line)]
        if not keys:
            continue
        for key in keys:
            if key in _PARAGRAPHS:
                line = _restore_paragraph(line, _PARAGRAPHS[key])
                break
        restored = _INLINE_SCAN.sub(
            lambda match: _REPLACEMENTS.get(match[1], match[0]), line
        )
        if restored != line:
            restored = _REPEATED_TERM.sub(r"\1", restored)
            restored = _REPEATED_FUNCTION.sub("函数", restored)
            restored = _REPEATED_SECTION.sub(r"\1", restored)
        lines[index] = restored
    return "\n".join(lines)
