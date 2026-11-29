#!/usr/bin/env python3
"""Feed all Markdown notes from wiki/ into Cognee (hybrid graph + vector memory)
and run a multi-hop query for Track B evaluation.

Prerequisites:
    uv sync --extra graph
    export LLM_API_KEY="your-key"
"""

from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
WIKI_DIR = REPO_ROOT / "wiki"


async def run_cognee_lab(query: str, skip_ingest: bool) -> None:
    try:
        import cognee  # type: ignore
    except ImportError:
        print(
            "Cognee is not installed. Run from repo root:\n\n    uv sync --extra graph\n",
            file=sys.stderr,
        )
        raise SystemExit(1)

    if not skip_ingest:
        notes = sorted(
            p for p in WIKI_DIR.rglob("*.md")
            if not p.name.startswith("_") and p.name not in {"index.md", "log.md"}
        )
        if not notes:
            print("No notes found in wiki/. Ingest a few sources first.")
            return

        print(f"Adding {len(notes)} notes from wiki/ into Cognee...")
        for note in notes:
            rel = note.relative_to(WIKI_DIR).as_posix()
            text = f"Source file: wiki/{rel}\n\n" + note.read_text(encoding="utf-8")
            await cognee.add(text, dataset_name="nps_cx_kb")

        print("Running cognee.cognify() to build knowledge graph + vector index...")
        await cognee.cognify(datasets=["nps_cx_kb"])

    print(f"\nQuerying Cognee: {query}\n")
    results = await cognee.search(query_text=query)
    for idx, item in enumerate(results, start=1):
        print(f"--- Result {idx} ---")
        print(item)


def main() -> int:
    ap = argparse.ArgumentParser(description="Ingest wiki/ into Cognee and query it.")
    ap.add_argument(
        "--query",
        default="What are the core open research questions connecting NPS methodology to retail banking churn?",
        help="Question to ask the Cognee graph",
    )
    ap.add_argument(
        "--skip-ingest",
        action="store_true",
        help="Skip add/cognify and query the existing local Cognee store",
    )
    args = ap.parse_args()
    asyncio.run(run_cognee_lab(args.query, args.skip_ingest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
