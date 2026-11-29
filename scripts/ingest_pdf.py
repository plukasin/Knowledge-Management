#!/usr/bin/env python3
"""Convert academic PDFs or industry reports into table-preserving Markdown via Docling.

Install Docling first:
    uv sync --extra ingest
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_PDF_DIR = REPO_ROOT / "raw" / "pdfs"


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:70] or "document"


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Convert a local PDF/DOCX/PPTX or PDF URL into raw/pdfs/ Markdown via Docling."
    )
    ap.add_argument("source", help="Path to local PDF/DOCX/PPTX or remote PDF URL")
    ap.add_argument("--slug", help="Optional custom output filename slug")
    ap.add_argument("--source-url", default="", help="Canonical URL or DOI for provenance")
    args = ap.parse_args()

    try:
        from docling.document_converter import DocumentConverter  # type: ignore
    except ImportError:
        print(
            "Docling is not installed yet. Run:\n\n    uv sync --extra ingest\n",
            file=sys.stderr,
        )
        return 1

    converter = DocumentConverter()
    result = converter.convert(args.source)
    markdown = result.document.export_to_markdown()

    today = dt.date.today().isoformat()
    stem = Path(args.source).stem if not args.source.startswith("http") else args.source.rsplit("/", 1)[-1]
    slug = slugify(args.slug or stem)
    RAW_PDF_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_PDF_DIR / f"{today}-{slug}.md"

    frontmatter = (
        "---\n"
        f'title: "{stem}"\n'
        f'source_origin: "{args.source}"\n'
        f'source_url: "{args.source_url or args.source}"\n'
        f"captured_date: {today}\n"
        "extractor: docling\n"
        "---\n\n"
    )
    out_path.write_text(frontmatter + markdown + "\n", encoding="utf-8")

    rel = out_path.relative_to(REPO_ROOT).as_posix()
    print(f"Converted via Docling: {rel}")
    print(f"Chars: {len(markdown)}")
    print("\nNext step in Orca.dev / Claude Code:")
    print(f'  "Use the ingest-source skill to synthesize {rel} into wiki/papers/ and wiki/topics/."')
    return 0


if __name__ == "__main__":
    sys.exit(main())
