---
name: analyze-with-kb
description: Ground data analysis scripts and notebooks in methodologies, pitfalls, and evaluation protocols documented in the knowledge base before writing code.
---

# Skill: Analyze CX Data Grounded in the Knowledge Base

Use this skill whenever performing exploratory data analysis, NLP verbatim coding, or driver modeling inside `experiments/`.

## Steps

1. **Retrieve domain guidance before coding:**
   - Query the knowledge base (`qmd` / `basic-memory` / `graphiti` MCP or `wiki/topics/`) for:
     - Metric definitions and statistical pitfalls (e.g., NPS trichotomization, response bias)
     - Recommended modeling / NLP evaluation protocols (e.g., inter-rater agreement, golden test sets)
     - Retail banking context (e.g., Detractor vs. Passive asymmetry)
2. **Write an analysis plan header:**
   - State the public/synthetic dataset being used (confirm zero proprietary/PII data).
   - Explicitly cite the `[[topics/...]]` and `[[papers/...]]` notes informing the methodology.
3. **Implement and run the experiment under `experiments/<experiment-name>/`:**
   - Keep code reproducible with clear seeds, train/eval splits, and concise markdown output summaries.
4. **Feed learnings back into the KB:**
   - If the experiment surfaces a practical nuance, edge case, or benchmark result worth remembering, append a short **Empirical Note** to the relevant `wiki/topics/` page linking to the experiment script.
