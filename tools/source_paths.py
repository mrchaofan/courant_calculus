"""Paths used by the scan tools and the editable chapter Markdown."""

from pathlib import Path
import os
import re


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "source"


def scan_file(language, name):
    """Reuse the original asset location; create new crops in the shared collection."""
    shared = SOURCES / "scans" / name
    local = SOURCES / language / "scans" / name
    return local if not shared.is_file() and local.is_file() else shared


def scan_href(language, path):
    return Path(os.path.relpath(path, SOURCES / language / "markdown")).as_posix()


def normalize_source_links(content, language):
    """Rebase archived scan plans and page cross-references to the source layout."""
    def replace(match):
        start, url = match.groups()
        scan = re.fullmatch(r"(?:\.\./){1,2}scans/([^?#]+)(.*)", url)
        if scan:
            target = scan_file(language, scan[1])
            if not target.is_file():
                raise FileNotFoundError(target)
            return start + scan_href(language, target) + scan[2]
        chapter = re.fullmatch(r"\.\./([\w-]+)\.html((?:#.*)?)", url)
        if chapter:
            return start + chapter[1] + ".md" + chapter[2]
        return match[0]

    return re.sub(r'(\]\(|\b(?:src|href)=")([^")\s]+)', replace, content)
