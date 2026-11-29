# Experiments — Applying KB Insights to Public & Synthetic CX Data

Use this workspace to test analytical methods documented in `wiki/topics/` against **public or synthetic** customer satisfaction datasets — never proprietary bank data.

## Suggested Public Datasets to Try
- **CFPB Consumer Complaint Database** (public US retail banking & credit card complaint narratives — ideal for testing LLM root-cause taxonomy coding and drift checks).
- **Public Mobile Banking App Store Reviews** (e.g., Kaggle banking app review datasets — great for testing rating-vs-verbatim sentiment divergence).
- **Synthetic Retail Banking NPS Dataset** (generate realistic 0–10 scores, segment attributes, channel touchpoints, and verbatims to prototype driver regressions and Detractor recovery uplift models).

## Workflow with Orca.dev
Invoke the `.claude/skills/analyze-with-kb/SKILL.md` skill so your data-analysis agent queries `wiki/` via MCP (`qmd` / `basic-memory` / `graphiti`) **before** writing code, citing the exact KB notes that informed its methodology.
