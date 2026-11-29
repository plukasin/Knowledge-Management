---
title: "Large-Scale Aspect-Based Sentiment Analysis with Reasoning-Infused LLMs"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2026-01-07
authors: ["Paweł Liskowski", "Krzysztof Jankowski"]
venue: "arXiv:2601.03940 (Snowflake Inc.)"
source_url: "https://arxiv.org/abs/2601.03940"
raw_file: "raw/pdfs/2026-11-29-arctic-absa-reasoning-infused-llms.md"
tags: [nlp, llm, absa, sentiment, fine-tuned-encoders, verbatims]
---

# Large-Scale Aspect-Based Sentiment Analysis with Reasoning-Infused LLMs

## One-Paragraph Executive Takeaway
Liskowski and Jankowski introduce Arctic-ABSA, demonstrating that task-adapted compact models—a **395M-parameter ModernBERT-large encoder** and an **8B LoRA fine-tuned Llama 3.1 decoder**—decisively outperform zero/few-shot frontier LLMs (GPT-4o, Claude 3.5 Sonnet, Llama-3.1-405B) on fine-grained aspect-based sentiment analysis (ABSA), achieving up to ~10–19 percentage points higher accuracy across multi-domain customer review (FABSA) and financial (SENTFIN) benchmarks. Crucially for verbatim analytics, the authors expand polarity from 3 classes to **5 classes (`positive`, `negative`, `neutral`, `mixed`, `unknown`)** alongside joint overall text sentiment, use LLM-generated "upside-down" synthetic data + STaR-style Chain-of-Thought (CoT) reasoning injection during pretraining to generalize across 92 domains and 6 languages, and show how compact encoders unlock deterministic, low-cost production scoring.

## Study Design & Data
- **Sample / Industry:** **ABSA-mix** aggregates **17 public ABSA datasets across 92 domains** (`ABSA-public`: 63,013 samples, 21,819 unique aspects, including `FABSA` user/customer reviews [7,573 samples], `SENTFIN` financial entity sentiment [8,554 samples], app store reviews [2,082], SemEval14/15/16, OATS, MAMS) augmented with **`ABSA-synth`** (19,503 synthetic samples across 46 domains, 1,638 aspects, 3,463 descriptive keywords, 18 style personas) and `SemEval14-synth` (3,368 samples)—over $20\times$ the size of SemEval14 (3,421 samples). Also evaluated on **Overalls** (600 sampled points from IMDB, SST-2, MSAD) and 6-language machine-translated splits (EN, FR, DE, ES, IT, PL).
- **Timeframe:** Preprint posted 2026-01-07 (arXiv:2601.03940).
- **Methodology / Statistical Model:**
  - **Five-Class Aspect Polarity + Overall Sentiment:** Expands standard `{positive, negative, neutral}` to `{positive, negative, neutral, mixed, unknown}`, plus an `<overall sentiment>` target aspect. In 25% of records, 2–4 absent aspects are sampled as `unknown` and verified via an LLM-as-a-Judge filter to exclude implicit mentions.
  - **Upside-Down Synthetic Data Generation (UPSD):** Instead of mining texts and labeling afterward, starts from controlled `(aspect, target_sentiment)` tuples (specifically targeting `mixed` aspect polarity and `neutral` edge cases) and prompts an LLM with CoT examples and personas to synthesize realistic texts.
  - **Reasoning Injection (Encoder & Decoder):** Uses a two-stage STaR-style CoT pipeline (generate rationale + refine against ground truth, discarding invalid traces). For the **8B decoder** (`Llama3.1-8B` LoRA $r=64, \alpha=128$), prepends `<thoughts>` during pretraining then masks reasoning at inference/fine-tuning. For the **395M encoder** (`ModernBERT-large`), pretrains via Masked Language Modeling on `<input text> <input aspects> <intermediate reasoning> <output sentiments>` with targeted 30% masking guaranteeing all sentiment tokens are masked, then attaches a 5-class `[CLS]` classification head per `text [SEP] aspect` pair.
  - **Baselines:** Zero-shot (plus 3-shot/CoT ablation) `GPT-4o`, `Claude 3.5 Sonnet`, `Mistral Large 2`, `Llama3.1-405B/70B/8B`, `Llama3.2-3B` (via `vLLM` + `Outlines` for smaller models), and SemEval14 specialists (`LSAE-X-DeBERTa 418M`, `Flan-T5+RVISAg 11B`, `Instruct-ABSA-2 200M`).

## Key Claims & Quantitative Findings
1. **Small Fine-Tuned Encoders & 8B Decoders Beat Frontier Prompted LLMs by Wide Margins (Table 1):**
   - On **ABSA-mix** (all 5 classes), `Arctic-ABSA Decoder (8B)` hits **93.03%** and `Encoder (395M)` hits **91.28%**, compared to **83.65%** (`Claude 3.5 Sonnet`), **83.08%** (`Llama3.1-405B`), and **82.15%** (`GPT-4o`).
   - On **FABSA (customer reviews)**, `Decoder-thinking` achieves **97.17%** and `Encoder` achieves **96.45%** vs. **82.01%** (`Claude 3.5 Sonnet`) and **77.35%** (`GPT-4o`).
   - On **SENTFIN (financial texts)**, `Decoder` reaches **91.53%** and `Encoder-thinking` reaches **91.12%** vs. **84.02%** (`Claude 3.5 Sonnet`) and **81.20%** (`GPT-4o`).
   - On **Overalls (document-level sentiment)**, `Decoder-thinking` reaches **90.00%** and `Encoder` reaches **88.17%** vs. **73.00%** (`GPT-4o`) and **71.83%** (`Claude 3.5 Sonnet`).
2. **CoT Reasoning Pretraining Improves Generalization & Low-Data Accuracy:** On SemEval14-only training, `Encoder-thinking + synth` lifted Rest14 from **88.35% to 90.05%** and Lapt14 from **83.83% to 85.42%**, while `Decoder (8B)` set SOTA at **91.76% (Rest14)** and **87.16% (Lapt14)**. Reasoning injection pretraining also yielded substantially lower and smoother validation loss on ABSA-mix (Figure 2), even when final top-line ABSA-mix accuracy was already saturated (~91.2–93.0%).
3. **CoT Was Essential for Generating Aspect-Specific Mixed Sentiment:** When synthesizing training data, prompting without CoT caused the generator LLM to produce `mixed` sentiment at the *overall document* level rather than for an *individual aspect*; adding CoT reasoning chains resolved this failure mode.
4. **Multilingual Encoder Maintains Cross-Lingual Parity Without English Loss:** A single multilingual `Encoder` trained on 6 languages achieved **91.2% (EN)**, **89.4% (FR)**, **88.7% (DE)**, **89.3% (ES)**, **89.0% (IT)**, and **87.6% (PL)**—matching the English-only baseline (`91.3%`) while jumping +20 to +47 percentage points on non-English splits.
5. **Architectural Trade-Off Between Encoder and Decoder Inference:** The `8B Decoder` predicts all target aspects and overall sentiment in a single JSON forward pass, whereas the `395M Encoder` requires one forward pass per target aspect (`text [SEP] aspect`), trading higher aspect-count passes for tiny model footprint.

## Limitations & Caveats
- **Assumes Target Aspects Are Known or Extracted Upstream:** Unlike joint open-ended topic discovery, Arctic-ABSA's encoder and Table 1 evaluation assume candidate aspects (`A = {a1, ..., an}`) are supplied as input; it solves *aspect polarity classification* (including rejecting unmentioned aspects via `unknown`), not root-cause taxonomy induction.
- **Short Sequence Bound & Text-Only Scope:** Longest training examples were ~2,048 tokens; performance on long multi-turn call transcripts is unverified.
- **Dataset-Specific Label Drift (`neutral` Ambiguity & MAMS Conflict):** Annotators inconsistently distinguish `neutral` from weak `positive`/`negative` on short texts, and merging incompatible annotation schemes (e.g., `MAMS`) degraded encoder accuracy on SemEval14 Restaurants (requiring exclusion of MAMS from encoder training).
- **Multilingual Splits via Translation:** Cross-lingual evaluations relied on translated `ABSA-mix` rather than native non-English customer reviews.

## Relevance to Retail Banking & Practical Application
- **Decoupling Aspect Sentiment from Overall Rating/NPS:** Directly informs how `experiments/` should handle multi-topic retail banking feedback (e.g., *"Branch staff were super helpful [positive], but mobile check deposit crashed twice [negative]"* or mixed-polarity fee experiences), pairing a taxonomy classifier/extractor with a 5-class aspect polarity head (`unknown` cleanly handles absent taxonomy nodes without hallucinating polarity).
- **Hybrid LLM-to-Encoder Cost Architecture:** Demonstrates quantitatively that distilling LLM-synthesized/CoT-enriched training data into a **395M fine-tuned encoder** beats GPT-4o and Claude 3.5 Sonnet by **+10–19pp** on customer reviews (`FABSA`) and financial text (`SENTFIN`) while eliminating per-call API fees and API drift.

## Linked Topics
- [[topics/verbatim-nlp-and-llm-coding]]
- [[topics/cx-to-business-outcomes-banking]]
- [[topics/nps-methodology-and-critiques]]
