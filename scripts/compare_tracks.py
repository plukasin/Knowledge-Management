#!/usr/bin/env python3
"""Benchmark harness to compare Track A (Markdown/QMD/Basic Memory),
Track B (Cognee/Graphiti), and Track C (Open Notebook/SurfSense) on the SAME
ingested NPS & Customer Satisfaction corpus.

Usage:
    python3 scripts/compare_tracks.py --list
    python3 scripts/compare_tracks.py --init-scorecard
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCORECARD_PATH = REPO_ROOT / "labs" / "track_comparison_scorecard.json"

BENCHMARK_QUERIES = [
    {
        "id": "Q1_fact_lookup",
        "category": "Single-source factual recall",
        "query": "What specific statistical criticisms are raised against trichotomizing 0-10 NPS scores into Detractors/Passives/Promoters, and which papers document them?",
        "expected_strength": "Track A (QMD/Basic Memory) & Track C (Open Notebook) should excel with exact citations.",
    },
    {
        "id": "Q2_multi_hop",
        "category": "Multi-hop cross-document synthesis",
        "query": "Which verbatim NLP coding techniques best isolate drivers of retail banking Detractor churn without suffering from taxonomy drift?",
        "expected_strength": "Track B (Cognee / Graphiti) and well-linked Track A LLM Wiki topic pages should outperform chunk-only RAG.",
    },
    {
        "id": "Q3_temporal_shift",
        "category": "Temporal / evolving consensus",
        "query": "How have industry and academic recommendations around survey-only NPS versus behavioral / predictive CX metrics evolved over time in our corpus?",
        "expected_strength": "Track B (Graphiti temporal graph) shines at tracking what changed and when.",
    },
    {
        "id": "Q4_contradiction",
        "category": "Contradiction detection",
        "query": "Where do our ingested academic papers and consulting/vendor articles disagree on the ROI of improving NPS in retail banking?",
        "expected_strength": "Tests whether the KB preserves conflicting claims instead of averaging them away.",
    },
    {
        "id": "Q5_agent_coding",
        "category": "Actionable agent retrieval for data analysis",
        "query": "Before writing Python code to classify synthetic banking NPS verbatims, retrieve the recommended evaluation protocol (metrics, sampling, prompt guardrails) from our KB.",
        "expected_strength": "Tests MCP ergonomics inside Orca.dev during real analytical coding tasks.",
    },
]


def main() -> int:
    ap = argparse.ArgumentParser(description="Multi-track KB evaluation benchmark.")
    ap.add_argument("--list", action="store_true", help="Print the 5 benchmark questions")
    ap.add_argument(
        "--init-scorecard",
        action="store_true",
        help="Create labs/track_comparison_scorecard.json for logging 1-5 scores",
    )
    args = ap.parse_args()

    if args.list or not args.init_scorecard:
        print("=== NPS/CX Multi-Track KB Evaluation Benchmark ===\n")
        for item in BENCHMARK_QUERIES:
            print(f"[{item['id']}] ({item['category']})")
            print(f"  Prompt : {item['query']}")
            print(f"  Focus  : {item['expected_strength']}\n")

    if args.init_scorecard:
        SCORECARD_PATH.parent.mkdir(parents=True, exist_ok=True)
        template = {
            "instructions": "Score each track 1-5 on accuracy, citation_grounding, synthesis_depth, and orca_ergonomics after ingesting the same 5-10 NPS/CX sources.",
            "tracks": ["track_a_markdown_mcp", "track_b_graph", "track_c_visual_notebook"],
            "results": [
                {
                    "id": q["id"],
                    "category": q["category"],
                    "query": q["query"],
                    "scores": {
                        "track_a_markdown_mcp": {"accuracy": None, "citations": None, "synthesis": None, "notes": ""},
                        "track_b_graph": {"accuracy": None, "citations": None, "synthesis": None, "notes": ""},
                        "track_c_visual_notebook": {"accuracy": None, "citations": None, "synthesis": None, "notes": ""},
                    },
                }
                for q in BENCHMARK_QUERIES
            ],
        }
        SCORECARD_PATH.write_text(json.dumps(template, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote scorecard template to {SCORECARD_PATH.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
