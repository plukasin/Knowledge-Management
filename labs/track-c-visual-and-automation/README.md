# Lab — Track C: Visual Research Notebook & Workflow Automation

**Best for:** A self-hosted NotebookLM-style UI (**Open Notebook**), private metasearch (**SearXNG**), and visual scheduled pipelines (**n8n**) — great for hands-free weekly topic monitoring and upgrading your AI newsletter workflow.

All three services are wired into `docker-compose.yml` using **Docker Compose profiles** so you can start one tool at a time or all together.

## Setup

### 1. Create `.env`
```bash
cp .env.example .env
# Generate a random encryption key for Open Notebook:
openssl rand -hex 32
# Paste it as OPEN_NOTEBOOK_ENCRYPTION_KEY in .env
```

### 2. Launch Any Profile You Want to Explore

```bash
# Visual NotebookLM alternative (UI on :8502, API on :5055)
docker compose --profile notebook up -d

# Visual workflow automation with native AI Agent & MCP nodes (UI on :5678)
docker compose --profile automation up -d

# Private self-hosted metasearch engine with JSON API (UI on :8080)
docker compose --profile search up -d

# Or launch all three together:
docker compose --profile notebook --profile automation --profile search up -d
```

## Suggested Experiments

1. **Open Notebook (`http://localhost:8502`):**
   - Create a notebook called `NPS & Retail Banking CX`.
   - Upload the exact same 5–10 PDFs/Markdown captures from `../../raw/` that you used in Track A and Track B.
   - Run the 5 benchmark questions (`python3 ../../scripts/compare_tracks.py --list`) and score Open Notebook's citation grounding and synthesis quality.
2. **n8n (`http://localhost:5678`):**
   - Prototype an automated version of your **weekly AI newsletter**:
     1. *Schedule Trigger* (weekly)
     2. *HTTP Request* to SearXNG (`http://searxng:8080/search?q=retail+banking+NPS+AI&format=json`) or RSS feeds
     3. *AI Agent Node* (with MCP or structured JSON output) to deduplicate against `wiki/log.md` and select 6 stories
     4. *HTTP Request* link-validator + *HTML* template builder + *Email* send node
3. **Optional Alternative — SurfSense:**
   - If you also want to compare **SurfSense** (open-source NotebookLM + Perplexity hybrid with browser extension), follow its official compose file at [github.com/MODSetter/SurfSense](https://github.com/MODSetter/SurfSense).
