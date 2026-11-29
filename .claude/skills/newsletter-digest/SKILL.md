---
name: newsletter-digest
description: Generate a deduplicated, link-verified 6-item AI/CX newsletter digest from recent sources, render HTML, and feed selected articles back into the knowledge base.
---

# Skill: KB-Backed Newsletter Digest

Upgrades a manual prompt → JSON → Streamlit HTML newsletter workflow into an automated, KB-integrated skill.

## Steps

1. **Read deduplication history:**
   - Inspect `wiki/log.md` (last 60 days of `newsletter` and `ingest` entries) to collect previously covered topics and URLs so nothing is repeated.
2. **Discover and select 6 fresh items:**
   - Search for high-signal recent papers, essays, and releases relevant to the newsletter theme (AI, analytics, CX/NPS).
   - Verify every candidate URL returns HTTP 200 (never invent or guess URLs).
3. **Produce structured JSON output:**
   - Emit a validated JSON file under `newsletters/YYYY-MM-DD.json` containing `{date, edition_title, items: [{title, url, source, published_date, summary, why_it_matters, tags}]}`.
4. **Render HTML & ingest highlights into the KB:**
   - Render the HTML digest to `newsletters/YYYY-MM-DD.html` (or feed into your Streamlit previewer).
   - For the 1–2 deepest articles/papers in the edition, also run `ingest-source` so your newsletter continuously enriches `wiki/`.
5. **Log the edition:**
   - Append a `newsletter` entry with all 6 URLs to `wiki/log.md` and run `python3 scripts/kb_health.py`.
