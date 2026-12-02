# NPS & Customer Satisfaction Research KB (AI Agent Lab)

A modular, open-source research repository and learning lab built for **Orca.dev** (and CLI coding agents like Claude Code / Codex).

Its goal is twofold:
1. **Domain depth:** Build a compounding, citation-backed knowledge base on **Net Promoter Score (NPS), Customer Satisfaction (CSAT/CES), customer interaction analytics, and retail banking CX**.
2. **AI engineering growth:** Hands-on exploration of **all three** modern open-source knowledge & agent paradigms on the *same* source corpus:
   - **Track A (Core — active Day 1):** Git-native Markdown "LLM Wiki" + **Basic Memory** & **QMD** over MCP
   - **Track B (Graph Lab):** Hybrid & Temporal Knowledge Graphs (**Cognee** & **Graphiti**)
   - **Track C (Visual & Automation Lab):** Self-hosted Notebook UI (**Open Notebook**), private search (**SearXNG**), and visual workflows (**n8n**)

---

## Repository Map

```text
Knowledge-Management/
├── AGENTS.md / CLAUDE.md       # Agent rules, citation standards, and KB conventions
├── .mcp.json                   # Track A MCP servers (Basic Memory + QMD)
├── .claude/skills/             # Reusable Agent Skills for Orca.dev / Claude Code / Codex
│   ├── ingest-source/          # Parse URL/PDF -> structured note -> update topic wiki
│   ├── topic-deep-dive/        # Multi-source research sprint on a CX/NPS sub-topic
│   ├── analyze-with-kb/        # Ground data analysis scripts in KB methodologies
│   └── newsletter-digest/      # Upgraded, KB-backed AI newsletter workflow
├── raw/                        # Immutable captured sources (Crawl4AI web + Docling PDFs)
├── wiki/                       # Compiled, interlinked Markdown knowledge base
│   ├── index.md                # Master map of content
│   ├── log.md                  # Chronological ingestion & newsletter dedup log
│   ├── topics/                 # Living synthesis pages (NPS methodology, verbatims, ROI)
│   ├── papers/                 # Structured academic paper & benchmark report notes
│   └── sources/                # Structured blog posts & practitioner articles
├── scripts/                    # Python CLI utilities (ingestion, KB health check, track eval)
├── labs/                       # Modular labs to explore Track A, Track B, and Track C
│   ├── track-a-markdown-wiki/
│   ├── track-b-knowledge-graph/
│   └── track-c-visual-and-automation/
├── docs/explainer.html         # Interactive offline-ready KM explainer & review workbench
├── mcp/                        # Additional MCP config templates
└── experiments/                # Data analysis notebooks/scripts on public/synthetic CX data
```

---

## Quickstart (Day 1 — Track A + Orca.dev)

### 1. Open in Orca.dev
Point **Orca.dev** at this repository. Because the knowledge base is plain Markdown in Git, every research task you run in Orca gets its own **Git worktree** — letting you review agent-authored insights via `git diff` before merging into `main`.

### 2. Set up the local Python environment & KB check
```bash
uv sync                       # Core tools (pydantic, httpx, pyyaml, jinja2)
uv run python scripts/kb_health.py
```

Optional extras as you grow:
```bash
uv sync --extra ingest        # Adds Crawl4AI (web) + Docling (PDF/DOCX parsing)
uv sync --extra graph         # Adds Cognee + Graphiti client for Track B
```

### 3. Enable Track A MCP Tools (Optional but Recommended)
```bash
# 1. Basic Memory (local Markdown knowledge graph over MCP)
uv tool install basic-memory
basic-memory project add nps-cx-kb "$(pwd)/wiki" --default

# 2. QMD (local hybrid BM25 + vector + rerank search over MCP)
bun install -g https://github.com/tobi/qmd
qmd collection add "$(pwd)/wiki" --name nps-cx-wiki
qmd embed
```
Your `.mcp.json` is already pre-configured for both servers.

### 4. Open `wiki/` in Obsidian or Logseq
Open the `wiki/` folder as a vault in **Obsidian** or **Logseq** to browse backlinks, inspect the concept graph, and manually refine notes alongside your agents.

---

## Exploring All Three Tracks Side-by-Side

Once you have ingested 5–10 papers and blog posts into `raw/` and `wiki/`, run through the labs in order and score them using `scripts/compare_tracks.py`:

1. **[Track A — Markdown LLM Wiki + MCP](labs/track-a-markdown-wiki/README.md):** Zero lock-in, Git-diffable, highest synergy with Orca.dev.
2. **[Track B — Knowledge Graphs (Cognee & Graphiti)](labs/track-b-knowledge-graph/README.md):** Ingest the exact same `wiki/` corpus into a hybrid/temporal graph to compare multi-hop reasoning and time-aware trend queries.
3. **[Track C — Visual Notebook & Automation (Open Notebook + n8n + SearXNG)](labs/track-c-visual-and-automation/README.md):** Spin up Docker profiles for a NotebookLM-style browser UI and scheduled news/newsletter automation.

---

## Privacy & Retail Banking Hygiene

> **Important:** Keep this hobby repository strictly **public or synthetic data only**. Never commit proprietary bank customer records, internal NPS dashboards, or non-public survey verbatims. Use public datasets (e.g., CFPB consumer complaints, public app-store bank reviews, or synthetic verbatims) in `experiments/`.
