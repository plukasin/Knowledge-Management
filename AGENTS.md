# Agent Instructions — NPS & Customer Satisfaction Research KB

You are collaborating inside a **compounding Markdown knowledge base** focused on Customer Satisfaction, Net Promoter Score (NPS), user interaction, and retail banking CX.

## Core Principles

1. **Public / Synthetic Data Only:** Never request, store, or process proprietary company or customer PII data.
2. **Evidence & Provenance First:** Every factual claim, benchmark, or methodological recommendation added to `wiki/` must link to a captured source note (`[[papers/...]]` or `[[sources/...]]`) with a verified URL or DOI/arXiv ID. Never fabricate citations, URLs, or statistics.
3. **Compile, Don't Dump:** Raw captures live in `raw/`. The `wiki/` folder contains *synthesized, structured, interlinked* notes. When new evidence contradicts an older claim, **preserve both** with publication dates and mark the shift explicitly.
4. **Update Existing Pages Before Creating New Ones:** Check `wiki/index.md` first. Prefer enriching an existing topic page in `wiki/topics/` over spawning fragmented duplicate files.
5. **Always Update the Log:** Every ingestion, deep-dive synthesis, or newsletter generation must append a dated entry to `wiki/log.md`.

## Folder Contracts

- `raw/web/` and `raw/pdfs/` — Immutable snapshots captured via `scripts/ingest_url.py` or `scripts/ingest_pdf.py`. Do not manually edit raw captures.
- `wiki/papers/` — One note per academic paper or formal industry benchmark report (follow `wiki/papers/_template.md`).
- `wiki/sources/` — One note per blog post, practitioner essay, or podcast/talk summary (follow `wiki/sources/_template.md`).
- `wiki/topics/` — Living synthesis pages organized by domain concept (e.g., `nps-methodology-and-critiques.md`).
- `wiki/index.md` — Keep synchronized whenever a new topic, paper, or source note is added.
- `wiki/log.md` — Append-only chronological record (`YYYY-MM-DD | action | title | source_url | files_touched`).

## Required YAML Frontmatter for `wiki/` Notes

Every note in `wiki/papers/`, `wiki/sources/`, and `wiki/topics/` MUST include:
```yaml
---
title: "Concise descriptive title"
type: topic | paper | source
status: seed | active | evergreen | superseded
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [nps, retail-banking]
source_url: "https://..."   # Required for paper and source notes
published_date: YYYY-MM-DD  # Best-known publication date for temporal tracking
---
```

## Orca.dev Git Worktree Hygiene

- Assume you are running in an isolated Git worktree for a specific research or analysis task.
- Before finishing a KB update, always run:
  ```bash
  python3 scripts/kb_health.py
  ```
  and fix any broken `[[wikilinks]]`, missing frontmatter, or duplicate source URLs before asking the user to review the diff.

## Available Skills

Check `.claude/skills/` for structured workflows:
- `ingest-source` — Ingest a URL or PDF into `raw/` and compile insights into `wiki/`.
- `topic-deep-dive` — Conduct a multi-source literature/web sprint on a specific CX/NPS question.
- `analyze-with-kb` — Retrieve relevant methodologies from `wiki/` before writing data-analysis code in `experiments/`.
- `newsletter-digest` — Generate a deduplicated, link-verified newsletter issue and feed items back into `wiki/`.
