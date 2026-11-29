# CLAUDE.md

Read and follow [AGENTS.md](./AGENTS.md) for all knowledge base conventions, YAML frontmatter requirements, citation rules, and Git worktree verification steps.

## Quick Reminders for Claude Code / Orca.dev Sessions

- Prefer calling MCP tools (`basic-memory` and `qmd` when connected) to search existing notes before doing new web searches.
- Use `.claude/skills/` workflows (`ingest-source`, `topic-deep-dive`, `analyze-with-kb`, `newsletter-digest`) whenever a task matches.
- Always run `python3 scripts/kb_health.py` after modifying files under `wiki/`.
