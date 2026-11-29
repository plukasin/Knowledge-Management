---
name: topic-deep-dive
description: Execute a structured multi-source research sprint on a specific NPS, customer satisfaction, or retail banking CX question and compile findings into wiki/topics/.
---

# Skill: Topic Deep Dive

Use this skill when exploring a new sub-topic or answering an open research question inside `wiki/topics/`.

## Steps

1. **Audit existing KB knowledge first:**
   - Query `qmd` / `basic-memory` (or read `wiki/index.md` and `wiki/topics/`) to list what the KB already knows and which Open Research Questions remain unanswered.
2. **Acquire 3–6 high-signal sources:**
   - Aim for a balanced mix: at least 1–2 peer-reviewed papers (arXiv, Semantic Scholar, Google Scholar) and 2–4 practitioner/industry sources (avoid thin SEO listicles).
   - Capture each selected source with `scripts/ingest_url.py` or `scripts/ingest_pdf.py` so every citation is backed by a verified local capture in `raw/`.
3. **Create individual paper/source notes:**
   - Follow `wiki/papers/_template.md` and `wiki/sources/_template.md` for each captured source.
4. **Synthesize into the topic page:**
   - Update (or create) the target page in `wiki/topics/<topic>.md`:
     - Summarize consensus findings with inline `[[wikilinks]]`.
     - Highlight methodological caveats, sample biases, and disagreements across sources.
     - Propose 1–2 concrete experiments to run in `experiments/` on public/synthetic data.
5. **Update `wiki/index.md` & `wiki/log.md` and run `python3 scripts/kb_health.py`.**
6. **Summarize the Git diff** concisely for review in Orca.dev, calling out any claims that merit domain-expert scrutiny.
