#!/usr/bin/env python3
"""Capture a web page into raw/web/ as clean Markdown with provenance frontmatter.

Uses Crawl4AI when installed (`uv sync --extra ingest`), and falls back to a
lightweight stdlib HTML extractor so it works out of the box.
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_WEB_DIR = REPO_ROOT / "raw" / "web"


class _SimpleHTMLTextExtractor(HTMLParser):
    """Fallback HTML text/title extractor when Crawl4AI is not installed."""

    SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer"}

    def __init__(self) -> None:
        super().__init__()
        self._skip_depth = 0
        self._in_title = False
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
        elif tag == "title":
            self._in_title = True
        elif tag in {"h1", "h2", "h3", "p", "li", "br"} and self._skip_depth == 0:
            self.text_parts.append("\n")
            if tag == "h1":
                self.text_parts.append("# ")
            elif tag == "h2":
                self.text_parts.append("## ")
            elif tag == "h3":
                self.text_parts.append("### ")
            elif tag == "li":
                self.text_parts.append("- ")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data.strip())
        elif self._skip_depth == 0:
            cleaned = re.sub(r"\s+", " ", data)
            if cleaned.strip():
                self.text_parts.append(cleaned)


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:70] or "article"


async def fetch_with_crawl4ai(url: str) -> tuple[str, str, str]:
    from crawl4ai import AsyncWebCrawler  # type: ignore

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url)
        if not result.success:
            raise RuntimeError(f"Crawl4AI failed: {result.error_message}")
        title = (result.metadata or {}).get("title") or urlparse(url).netloc
        markdown = result.markdown or ""
        return title.strip(), markdown.strip(), "crawl4ai"


def fetch_with_stdlib(url: str) -> tuple[str, str, str]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; NPS-CX-Research-KB/0.1)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        html = resp.read().decode(charset, errors="replace")

    parser = _SimpleHTMLTextExtractor()
    parser.feed(html)
    title = " ".join(parser.title_parts).strip() or urlparse(url).netloc
    body = re.sub(r"\n{3,}", "\n\n", "".join(parser.text_parts)).strip()
    return title, body, "stdlib-fallback"


def main() -> int:
    ap = argparse.ArgumentParser(description="Capture a URL into raw/web/ as Markdown.")
    ap.add_argument("url", help="Target article or blog post URL")
    ap.add_argument("--slug", help="Optional custom filename slug")
    args = ap.parse_args()

    try:
        title, content, engine = asyncio.run(fetch_with_crawl4ai(args.url))
    except ImportError:
        title, content, engine = fetch_with_stdlib(args.url)

    today = dt.date.today().isoformat()
    slug = slugify(args.slug or title)
    RAW_WEB_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_WEB_DIR / f"{today}-{slug}.md"

    frontmatter = (
        "---\n"
        f'title: "{title.replace(chr(34), chr(39))}"\n'
        f'source_url: "{args.url}"\n'
        f"captured_date: {today}\n"
        f"extractor: {engine}\n"
        "---\n\n"
    )
    out_path.write_text(frontmatter + content + "\n", encoding="utf-8")

    rel = out_path.relative_to(REPO_ROOT).as_posix()
    print(f"Captured ({engine}): {rel}")
    print(f"Chars: {len(content)}")
    print("\nNext step in Orca.dev / Claude Code:")
    print(f'  "Use the ingest-source skill to synthesize {rel} into wiki/."')
    return 0


if __name__ == "__main__":
    sys.exit(main())
