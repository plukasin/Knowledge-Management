---
name: ingest-source
description: Capture a web article or academic PDF into raw/, distill key claims into a structured wiki/ note, update relevant topic synthesis pages, and log the ingestion.
---

# Skill: Ingest Source into the NPS/CX Knowledge Base

Use this skill whenever the user supplies a URL, PDF path, or paper reference to add to the knowledge base.

## Steps

1. **Check for duplicates first:**
   - Search `wiki/log.md` and `wiki/` (or call `qmd` / `basic-memory` MCP search) to verify this URL/DOI hasn't already been ingested.
2. **Capture raw source:**
   - For a URL: run `python3 scripts/ingest_url.py "<URL>"` to save clean Markdown in `raw/web/`.
   - For a PDF/DOCX: run `python3 scripts/ingest_pdf.py "<PATH>"` to convert via Docling into `raw/pdfs/`.
3. **Create a structured source note:**
   - Academic paper or benchmark report → create `wiki/papers/<slug>.md` following `wiki/papers/_template.md`.
   - Blog post, essay, or practitioner guide → create `wiki/sources/<slug>.md` following `wiki/sources/_template.md`.
   - Include exact `source_url`, `published_date`, `raw_file`, quantitative findings, limitations, and retail banking relevance.
4. **Update topic synthesis pages (`wiki/topics/`):**
   - Identify 1–2 relevant pages in `wiki/topics/` (check `wiki/index.md`).
   - Add concise, cited bullet points linking back to `[[papers/<slug>]]` or `[[sources/<slug>]]`.
   - If the new source contradicts an existing claim, explicitly note the disagreement and publication dates under **Contradictions & Evolution Over Time**.
5. **Update index and log:**
   - Add the new note link to `wiki/index.md`.
   - Append a dated line to `wiki/log.md`.
6. **Verify KB integrity:**
   - Run `python3 scripts/kb_health.py` and resolve any warnings/errors.
   - If QMD is installed locally, remind the user (or run `qmd update && qmd embed`) to refresh the local hybrid search index.
