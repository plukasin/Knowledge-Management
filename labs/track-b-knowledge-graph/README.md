# Lab — Track B: Hybrid & Temporal Knowledge Graphs (Cognee & Graphiti)

**Best for:** Learning **GraphRAG**, entity/relationship extraction, multi-hop cross-paper synthesis, and **temporal knowledge tracking** (how claims and benchmarks evolve over time).

You can explore **two** complementary open-source engines here on the *exact same* `wiki/` Markdown files you built in Track A.

---

## Experiment B1: Cognee (Local Python Hybrid Graph + Vector Engine)

Cognee runs locally in Python (`add` → `cognify` → `search`) without needing Docker first.

### 1. Install Graph Extras & Set API Key
```bash
cd ../..
uv sync --extra graph
export LLM_API_KEY="your-openai-or-anthropic-key"
```

### 2. Ingest `wiki/` and Run Multi-Hop Queries
```bash
uv run --extra graph python3 labs/track-b-knowledge-graph/ingest_to_cognee.py \
  --query "What statistical criticisms apply to NPS in retail banking and how do they connect to verbatim NLP coding?"
```

---

## Experiment B2: Graphiti (Temporal Knowledge Graph + MCP Server)

Graphiti (by Zep) maintains a bi-temporal graph in Neo4j/FalkorDB, recording *when* facts became valid or were superseded — ideal for tracking how NPS/CX consensus shifts from 2003 → 2026.

### 1. Create `.env` in this folder
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY (or configure Ollama per Graphiti docs)
```

### 2. Start Neo4j + Graphiti MCP Server
```bash
docker compose up -d
docker compose logs -f graphiti-mcp
```
- **Neo4j Browser UI:** `http://localhost:7474` (login `neo4j` / password from `.env`) — visually inspect your NPS entity & relationship graph!
- **Graphiti MCP SSE endpoint:** `http://localhost:8020/sse`

### 3. Connect to Orca.dev / Claude Code
Copy `../../mcp/track-b-graph.mcp.json` into your local `.mcp.json` (or register the SSE server via `claude mcp add --transport sse graphiti http://localhost:8020/sse`).

Then ask your agent in Orca.dev:
> *"Read each file in `wiki/papers/` and `wiki/sources/` and ingest them as dated episodes into Graphiti using `add_episode` (group_id=`nps-cx-kb`), preserving each source's `published_date`."*

### 4. Compare Against Track A
Run the 5 benchmark questions (`python3 ../../scripts/compare_tracks.py --list`) — pay special attention to **Q2 (multi-hop)** and **Q3 (temporal shift)**!
