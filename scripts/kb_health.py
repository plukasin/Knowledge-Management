#!/usr/bin/env python3
"""Validate knowledge base integrity under wiki/.

Checks:
- Required YAML frontmatter fields on every non-template Markdown note
- Broken Obsidian-style [[wikilinks]]
- Duplicate source_url entries across papers/ and sources/
- Summary counts by note type

Uses Python standard library only so agents can run it immediately anywhere.
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

WIKI_DIR = Path(__file__).resolve().parent.parent / "wiki"
REQUIRED_FIELDS = {"title", "type", "status", "created", "updated", "tags"}
SOURCE_TYPES = {"paper", "source"}
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]+)?\]\]")


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal YAML frontmatter parser using stdlib only."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    block = text[4:end]
    meta: dict[str, str] = {}
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta


def main() -> int:
    if not WIKI_DIR.exists():
        print(f"ERROR: wiki directory not found at {WIKI_DIR}")
        return 1

    md_files = sorted(
        p for p in WIKI_DIR.rglob("*.md") if not p.name.startswith("_")
    )

    # Build lookup sets for Obsidian-style resolution (relative stem or basename stem)
    rel_stems: set[str] = set()
    base_stems: set[str] = set()
    for p in md_files:
        rel = p.relative_to(WIKI_DIR).with_suffix("").as_posix()
        rel_stems.add(rel)
        base_stems.add(p.stem)

    errors: list[str] = []
    warnings: list[str] = []
    counts: dict[str, int] = defaultdict(int)
    urls_seen: dict[str, list[str]] = defaultdict(list)
    total_links = 0

    for p in md_files:
        rel_path = p.relative_to(WIKI_DIR).as_posix()
        text = p.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)

        if not meta:
            errors.append(f"{rel_path}: missing YAML frontmatter block")
            continue

        missing = REQUIRED_FIELDS - set(meta.keys())
        if missing:
            errors.append(
                f"{rel_path}: missing required frontmatter fields: {sorted(missing)}"
            )

        note_type = meta.get("type", "unknown")
        counts[note_type] += 1

        if note_type in SOURCE_TYPES:
            url = meta.get("source_url", "")
            if not url or url.startswith("<"):
                errors.append(f"{rel_path}: '{note_type}' note missing valid source_url")
            else:
                urls_seen[url].append(rel_path)

        # Strip fenced code blocks before scanning for wikilinks
        cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in WIKILINK_RE.finditer(cleaned):
            target = match.group(1).strip()
            total_links += 1
            if target not in rel_stems and target not in base_stems:
                errors.append(f"{rel_path}: broken wikilink [[{target}]]")

    for url, files in urls_seen.items():
        if len(files) > 1:
            warnings.append(f"Duplicate source_url '{url}' in: {', '.join(files)}")

    print("=== NPS/CX Knowledge Base Health Check ===")
    print(f"Notes scanned : {len(md_files)}")
    for k, v in sorted(counts.items()):
        print(f"  - {k:<10}: {v}")
    print(f"Wikilinks     : {total_links}")
    print(f"Warnings      : {len(warnings)}")
    print(f"Errors        : {len(errors)}")

    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print("\nErrors:")
        for e in errors:
            print(f"  [ERR]  {e}")
        return 1

    print("\nStatus: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
