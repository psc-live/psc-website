#!/usr/bin/env python3
"""Dependency-free structural checks for the PSC static website."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = sorted(ROOT.rglob("*.html"))
IGNORED_DIRS = {".git", ".github"}

class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.h1_count = 0
        self.main_count = 0
        self.skip_link = False
        self.references: list[tuple[str, str]] = []
        self.images_without_alt: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        a = dict(attrs)
        element_id = a.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        if tag == "h1":
            self.h1_count += 1
        if tag == "main":
            self.main_count += 1
        if tag == "a" and a.get("href"):
            self.references.append(("href", a["href"]))
            if a.get("href") == "#main-content":
                self.skip_link = True
        if tag in {"img", "script", "link"}:
            key = "src" if tag == "script" else ("href" if tag == "link" else "src")
            if a.get(key):
                self.references.append((key, a[key]))
        if tag == "img" and "alt" not in a:
            self.images_without_alt.append(self.getpos().__str__())

def resolve_local(page: Path, reference: str) -> tuple[Path | None, str]:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc:
        return None, parsed.fragment
    raw_path = unquote(parsed.path)
    if not raw_path:
        target = page.resolve()
    else:
        target = (page.parent / raw_path).resolve() if not raw_path.startswith("/") else (ROOT / raw_path.lstrip("/")).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target, parsed.fragment

errors: list[str] = []
summaries: list[str] = []
for page in HTML_FILES:
    if any(part in IGNORED_DIRS for part in page.relative_to(ROOT).parts):
        continue
    source = page.read_text(encoding="utf-8")
    # Google Search Console verification files use an .html suffix but are
    # plain-text tokens, not website pages; they are intentionally excluded.
    if "<html" not in source[:1000].lower():
        continue
    parser = PageParser()
    try:
        parser.feed(source)
        parser.close()
    except Exception as exc:
        errors.append(f"{page.relative_to(ROOT)}: HTML parser error: {exc}")
        continue

    rel = page.relative_to(ROOT)
    if parser.h1_count != 1:
        errors.append(f"{rel}: expected exactly one H1, found {parser.h1_count}")
    if parser.main_count != 1:
        errors.append(f"{rel}: expected exactly one main landmark, found {parser.main_count}")
    if not parser.skip_link:
        errors.append(f"{rel}: missing skip-to-main-content link")
    if parser.duplicates:
        errors.append(f"{rel}: duplicate IDs: {', '.join(sorted(parser.duplicates))}")
    if parser.images_without_alt:
        errors.append(f"{rel}: image missing alt attribute at {', '.join(parser.images_without_alt)}")

    for attr, ref in parser.references:
        if ref.startswith(("mailto:", "tel:", "javascript:", "data:")):
            continue
        target, fragment = resolve_local(page, ref)
        if target is None:
            continue
        if not target.exists():
            errors.append(f"{rel}: broken local {attr} reference: {ref}")
            continue
        if fragment and target.suffix.lower() == ".html":
            target_parser = PageParser()
            try:
                target_parser.feed(target.read_text(encoding="utf-8"))
                target_parser.close()
                if fragment not in target_parser.ids:
                    errors.append(f"{rel}: missing fragment #{fragment} in {target.relative_to(ROOT)}")
            except OSError as exc:
                errors.append(f"{rel}: cannot read fragment target {target}: {exc}")
    summaries.append(f"PASS {rel}: H1={parser.h1_count}, main={parser.main_count}, IDs={len(parser.ids)}")

print("\n".join(summaries))
if errors:
    print("\nVALIDATION ERRORS:")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)
print(f"\nPSC site validation passed for {len(summaries)} HTML pages.")
