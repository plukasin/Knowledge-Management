# Lab — Track A: Git-Native Markdown "LLM Wiki" + MCP

**Best for:** Maximum synergy with **Orca.dev**, transparent Git diffs, zero vendor lock-in, and mastering context engineering + Agent Skills.

## Stack Components
- **Storage & Versioning:** Plain Markdown in `../../wiki/` tracked in Git
- **MCP Knowledge Graph (Read/Write):** [Basic Memory](https://github.com/basicmachines-co/basic-memory) (`uvx basic-memory mcp`)
- **MCP Local Hybrid Search (BM25 + Vector + Rerank):** [QMD](https://github.com/tobi/qmd) (`qmd mcp`)
- **Ingestion:** `scripts/ingest_url.py` (Crawl4AI) & `scripts/ingest_pdf.py` (Docling)
- **Human Browsing UI:** Obsidian or Logseq opened on `wiki/`

## Setup Steps

### 1. Install Local MCP Tools
```bash
# Basic Memory (plain Markdown <-> local semantic graph over MCP)
uv tool install basic-memory
basic-memory project add nps-cx-kb "$(cd ../.. && pwd)/wiki" --default

# QMD (all-local hybrid BM25 + embeddings + reranking over MCP)
bun install -g https://github.com/tobi/qmd
qmd collection add "$(cd ../.. && pwd)/wiki" --name nps-cx-wiki
qmd embed
```

### 2. Verify `.mcp.json` in Orca.dev
The repository root `.mcp.json` already registers both `basic-memory` and `qmd`. When you launch a Claude Code or Codex session inside an Orca.dev worktree, both servers will be available over stdio MCP.

### 3. Run Your First Ingestion Sprint
1. Capture an article or paper:
   ```bash
   python3 ../../scripts/ingest_url.py "https://example.com/your-cx-article"
   # Or for a PDF paper:
   uv run --extra ingest python3 ../../scripts/ingest_pdf.py path/to/nps-paper.pdf
   ```
2. In Orca.dev, tell your agent:
   > *"Use the `ingest-source` skill to synthesize the latest file in `raw/` into `wiki/` and update the relevant NPS topic page."*
3. Refresh QMD's local index:
   ```bash
   qmd update && qmd embed
   ```
4. Review the agent's changes via `git diff` in Orca.dev, run `python3 ../../scripts/kb_health.py`, and merge!

## What to Evaluate (Compare Against Track B & C)
Run the 5 benchmark questions in `python3 ../../scripts/compare_tracks.py --list` against your Orca agent using `qmd` + `basic-memory` and record scores in `labs/track_comparison_scorecard.json`.
