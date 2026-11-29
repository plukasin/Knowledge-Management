---
title: "TopicGPT: A Prompt-based Topic Modeling Framework"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2023-11-02
authors: ["Chau Minh Pham", "Alexander Hoyle", "Simeng Sun", "Philip Resnik", "Mohit Iyyer"]
venue: "NAACL 2024 (arXiv:2311.01449)"
source_url: "https://arxiv.org/abs/2311.01449"
raw_file: "raw/pdfs/2026-11-29-topicgpt-prompt-based-topic-modeling.md"
tags: [nlp, llm, topic-modeling, bertopic, taxonomy, verbatims]
---

# TopicGPT: A Prompt-based Topic Modeling Framework

## One-Paragraph Executive Takeaway
TopicGPT replaces bag-of-words topic models (LDA, SeededLDA) and embedding clustering (BERTopic) with a two-stage LLM prompting pipeline—sample-based topic generation with embedding-assisted deduplication/pruning, followed by grounded multi-label assignment with verbatim quotes and parser-driven self-correction. Against human-annotated ground-truth categories on Wikipedia and Congressional Bills, TopicGPT substantially outperforms BERTopic and LDA on topical alignment, cuts topic misalignment roughly in half after refinement, and provides interpretable natural-language labels and evidence quotes—at the trade-off of higher API cost ($88–$155 per dataset) and requiring frontier-class models (GPT-4) for taxonomy induction while cheaper models (GPT-3.5-turbo, Mistral-7B-Instruct) suffice for assignment.

## Study Design & Data
- **Sample / Industry:** Two English benchmark corpora plus one domain case study:
  - **Wiki** (Merity et al., 2018): 14,290 Wikipedia articles (avg. 3,412 tokens/doc; 15 high-level, 45 mid-level, 279 low-level human labels); 1,100 sampled for topic generation, 8,024 held-out test documents.
  - **Bills** (Adler & Wilkerson, 2018 / Hoyle et al., 2022): 32,661 U.S. Congressional bill summaries (avg. 261 tokens/doc; 21 high-level, 114 low-level labels); 1,000 sampled for topic generation, 15,242 held-out test documents.
  - **Reasons to Live (Appendix B):** >16,000 Reddit responses (`r/AskReddit`) compared against 24 expert-curated TOPCAT qualitative categories.
- **Timeframe:** Experiments finalized August–October 2023; arXiv v1 published 2023-11-02; accepted to NAACL 2024 Main Conference.
- **Methodology / Statistical Model:**
  - **Stage 1 (Topic Generation & Refinement):** Iterative zero/few-shot prompting (`GPT-4`, `temperature=0`, `top_p=0`) over a corpus subsample seeded with 2 example topics; stops or saturates once new refined topics plateau (~600 docs). Refinement computes Sentence-Transformer embedding cosine similarity ($\ge 0.5$) to identify candidate duplicate pairs for LLM merging, and prunes infrequent topics below a frequency threshold (5 for Wiki, 10 for Bills). Optional hierarchical second-level subtopic prompt grounded in supporting document IDs.
  - **Stage 2 (Assignment & Self-Correction):** Prompts `GPT-3.5-turbo` (or `Mistral-7B-Instruct`) with the refined topic tree to assign label(s), a document-specific rationale, and an exact supporting quote from the text. A regex/format parser detects hallucinated or invalid outputs (`None`/`Error`) and triggers up to 10 self-correction retries.
  - **Baselines & Metrics:** Compared against MALLET LDA, SeededLDA, BERTopic (default hyperparameters), BERTopic-guided, and Anchored CorEx matched at the same topic count $k$, evaluated via Harmonic Mean Purity ($P_1$), Adjusted Rand Index (ARI), Normalized Mutual Information (NMI), run-to-run stability, and human blind topic mapping (out-of-scope, missing, repeated).

## Key Claims & Quantitative Findings
1. **Substantial Topical Alignment Gains Over BERTopic & LDA:** On Wiki (refined $k=22$), TopicGPT achieves $P_1 = 0.74$, $\text{ARI} = 0.60$, $\text{NMI} = 0.70$, vs. LDA ($0.64 / 0.52 / 0.67$), SeededLDA ($0.62 / 0.51 / 0.65$), and BERTopic ($0.58 / 0.28 / 0.50$). On Bills (refined $k=24$), TopicGPT reaches $P_1 = 0.57$, $\text{ARI} = 0.40$, $\text{NMI} = 0.49$, vs. LDA ($0.52 / 0.32 / 0.46$) and BERTopic ($0.39 / 0.12 / 0.34$). Seeded/guided BERTopic trailed far behind ($P_1 = 0.26$ on Wiki refined and Bills refined).
2. **Taxonomy Refinement & Anti-Bloat Effectiveness:** Without refinement, raw generated topics ballooned (e.g., $k=79$ on Bills, or 1,418 topics when testing Mistral-7B-Instruct for generation and 151 for GPT-3.5-turbo). Embedding-guided merging + frequency pruning cut human-rated topic misalignment from **62.4% (LDA)** and **39.8% (unrefined TopicGPT)** down to **30.3% (refined TopicGPT)** on Wiki, and from **80.2% (LDA)** / **70.1% (unrefined)** to **31.9% (refined)** on Bills (eliminating repeated topics to 0.0% on both datasets). However, aggressive pruning dropped one valid rare topic ("Culture", 23/32,661 Bills docs).
3. **Stability Across Prompts, Sampling Order, and Repeated Runs:** Across two identical runs on Bills ($k=79$), TopicGPT assignments achieved $P_1 = 0.95$, $\text{ARI} = 0.92$, $\text{NMI} = 0.92$ (vs. LDA's 10-run pairwise consistency of $0.64 / 0.55 / 0.71$). Swapping generation samples, shuffling document order, or using out-of-domain Wiki prompts on Bills kept alignment within a tight ~0.05 range ($P_1 = 0.55\text{–}0.57$), whereas adding too many example topics (5 instead of 2–3) *degraded* performance ($P_1 = 0.50$, $k=123$).
4. **Asymmetric Model Capabilities & API Economics:** Frontier models (`GPT-4`) were required for schema-compliant topic generation; open-weights `Mistral-7B-Instruct` failed generation format rules (spawning 1,418 over-specific topics) but worked acceptably for assignment ($P_1 = 0.51$ vs. GPT-3.5's $0.57$ on Bills, still beating LDA $0.39$ and BERTopic $0.42$). Total run cost was **$88** on Bills (32.6k short docs, 261 avg tokens: $30 generation, $10 refinement, $48 assignment) and **$155** on Wiki (14.3k long docs, 3,412 avg tokens).

## Limitations & Caveats
- **API Non-Determinism & Closed Weights:** Even with `temperature=0` and `top_p=0`, OpenAI APIs produced small run-to-run variation ($P_1=0.95$, not $1.00$), and closed-source pretraining data limits transparency (Wiki mappings may partially overlap pretraining data, though Bills labels did not).
- **Context Window Truncation & English-Only Validation:** Longer documents were truncated to 8k/4k tokens, and non-English performance was not tested.
- **Refinement Recall Trade-Off:** Frequency-based pruning removes noisy micro-topics but risks deleting genuine rare emerging issues (e.g., 23/32,661 "Culture" docs) unless thresholds are tuned or residual monitoring is paired with pruning.
- **No Supervised Distilled Classifier Comparison:** Unlike two-phase distillation frameworks, TopicGPT uses an LLM directly for corpus-wide assignment rather than training a lightweight encoder student model on pseudo-labels.

## Relevance to Retail Banking & Practical Application
- **Preventing Taxonomy Bloat on Verbatims:** TopicGPT's `Generate on ~1k sample -> Sentence-Transformer cosine >= 0.5 pair merge -> frequency prune -> grounded quote assignment + self-correction` blueprint maps directly onto CFPB complaint narratives and NPS verbatims, avoiding the runaway tag proliferation typical of zero-shot open coding.
- **Testing in `experiments/`:** On a public CFPB Banking Complaints slice, we can benchmark BERTopic (default and guided) against TopicGPT's two-stage induction + refinement + quote-grounded assignment on Purity/ARI/NMI against CFPB `Issue` labels, while monitoring whether frequency pruning hides rare urgent pain points (e.g., newly introduced mobile auth failures).

## Linked Topics
- [[topics/verbatim-nlp-and-llm-coding]]
- [[topics/nps-methodology-and-critiques]]
