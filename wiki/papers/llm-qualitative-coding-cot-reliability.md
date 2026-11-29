---
title: "Scalable Qualitative Coding with LLMs: Chain-of-Thought Reasoning Matches Human Performance in Some Hermeneutic Tasks"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2024-01-26
authors: ["Zackary Okun Dunivin"]
venue: "arXiv:2401.15170"
source_url: "https://arxiv.org/abs/2401.15170"
raw_file: "raw/pdfs/2026-11-29-llm-qualitative-coding-cot-reliability.md"
tags: [nlp, llm, qualitative-coding, inter-rater-reliability, cohens-kappa, verbatims]
---

# Scalable Qualitative Coding with LLMs: Chain-of-Thought Reasoning Matches Human Performance in Some Hermeneutic Tasks

## One-Paragraph Executive Takeaway
Dunivin tests deductive qualitative coding of dense, multi-sentence text passages using zero-shot `GPT-4` and `GPT-3.5`, finding that frontier-class reasoning (`GPT-4`) reaches substantial-to-excellent human inter-rater reliability ($\kappa \ge 0.60$ on 8/9 codes; $\kappa \ge 0.79$ on 3/9) when paired with **Chain-of-Thought (CoT) justification before code assignment**, **one-code-per-prompt task decomposition**, and **explicit LLM-adapted codebooks**—while `GPT-3.5` fails across every code ($\text{mean } \kappa = 0.34$). For regulated customer feedback pipelines, the paper demonstrates that human-written codebooks contain implicit assumptions that must be made explicit through iterative rationale inspection, and that decomposing multi-label codebooks yields higher reliability than monolithic prompts.

## Study Design & Data
- **Sample / Industry:** 232 multi-sentence passages (mean 94 words, $\sigma = 70$; mean 3.75 sentences) extracted from *New York Times* articles (1970–2023) mentioning W.E.B. Du Bois, evaluated against a hidden human-coded gold standard of **111 test passages** across **9 non-mutually-exclusive socio-historical codes** (in 3 categories: Characterization, General Themes, Canonization Processes).
- **Timeframe:** Preprint posted 2024-01-26 (arXiv:2401.15170; code/data released on OSF `k4fg9`).
- **Methodology / Statistical Model:**
  - Zero-shot system-prompt evaluation (`temperature=0`, `top_p=1`) testing a $2 \times 2$ ablation on `GPT-4` (**Per Code** vs. **Full Codebook**, **CoT Justification** vs. **No CoT**) alongside `GPT-3.5` Per Code baselines.
  - 4-part CoT prompt sequence: (1) Role assignment, (2) Code definition (adapted iteratively on training passages by reading LLM rationales), (3) Justification step requiring written evidence before labeling, (4) Delimited machine-readable decision tag with prohibition on trailing prose.
  - Primary evaluation metric: **Cohen's $\kappa$** against the held-out human gold standard (explicitly rejecting Gwet's AC1 because AC1 inflates agreement on imbalanced negative codings).

## Key Claims & Quantitative Findings
1. **Substantial-to-Excellent Reliability Requires Frontier Models + CoT + Per-Code Decomposition:**
   - **GPT-4 Per Code + CoT** achieved the highest reliability: **mean $\kappa = 0.68$**, hitting substantial agreement ($\kappa \ge 0.60$) on **8 of 9 codes** and human-equivalent/excellent agreement on **3 of 9** (*Monumental Memorialization* $\kappa = 1.00$, *Activist* $\kappa = 0.81$, *Collective Synecdoche* $\kappa = 0.79$).
   - **Removing CoT** dropped GPT-4 Per Code mean $\kappa$ from **0.68 to 0.59** (and Full Codebook mean $\kappa$ from **0.60 to 0.46**; e.g., *Coalition Building* plunged from 0.43 to 0.13 without CoT).
   - **Bundling all 9 codes into a single Full Codebook prompt** dropped GPT-4+CoT mean $\kappa$ from **0.68 to 0.60** (e.g., *Mention of Scholarly Work* fell from 0.71 to 0.52; *Monumental Memorialization* fell from 1.00 to 0.75).
   - **`GPT-3.5` failed across all 9 codes** (Per Code + CoT mean $\kappa = 0.34$, max $\kappa = 0.55$; No CoT mean $\kappa = 0.29$), proving smaller/older zero-shot models cannot substitute without task-specific tuning or distillation.
2. **Codebooks Written for Humans Must Be Re-Engineered for LLMs:** Human annotators share unwritten oral context from codebook workshops; LLMs see only literal text. Reading LLM CoT rationales exposed hidden ambiguities—renaming `"Academic Repute"` to `"Out of the Mouth of Academics"` and `"Social/Political Activism"` to `"Social/Political Advocacy"` improved fidelity immediately, even before rewriting definitions.
3. **Directive Engineering Matters:** Positive mandates (`"do"`) outperformed negative prohibitions (`"do not"`); clauses placed earlier in a definition were followed more faithfully; explicit scope cues (`"explicitly noted"` vs. `"clearly implied"`) calibrated sensitivity; and zero-shot beat few-shot on dense multi-clause passages where illustrative examples leaked unrelated concepts into coding decisions.
4. **Exception Handling & Edge-Case Failure:** One implicit/subtle code (*Out of the Mouth of Activists*, $n=11$) scored poorly across every setup ($\kappa = 0.30$ Per Code CoT; $\kappa = 0.34$ Full Codebook CoT), motivating hybrid workflows where uncertain/edge passages are routed to a critic pass or human-in-the-loop review.

## Limitations & Caveats
- **Small Test Sample & Single Domain:** Only 111 gold-standard passages from *New York Times* articles on a single historical figure; some codes had very low positive counts ($n=9$ to $n=13$), widening confidence intervals on $\kappa$.
- **Cost/Latency of Per-Code Decomposition:** Running 9 separate LLM calls per document multiplies token cost and latency $9\times$ compared to single-pass multi-label classification, making pure Per-Code GPT-4 costly for millions of verbatims unless distilled into a student classifier or triggered selectively.
- **No Human-vs-Human Baseline $\kappa$ Reported in Table 2:** While the paper states human intercoder reliability was high before testing, per-code human-vs-human $\kappa$ values are not tabulated alongside GPT-4's numbers.

## Relevance to Retail Banking & Practical Application
- **Golden-Set IRR Protocol:** Directly validates using **Cohen's $\kappa$** (not raw % agreement or Gwet's AC1) on held-out double-annotated banking verbatims, targeting $\kappa \ge 0.60\text{–}0.79+$ per root-cause code before production deployment.
- **Codebook Adaptation & Auditability:** Storing CoT justification *before* the classification label both raises $\kappa$ (+0.09 to +0.14 mean gain) and creates human-auditable rationales for compliance reviews; splitting ambiguous or high-stakes binary gates (e.g., regulatory threat / complaint eligibility) into dedicated prompts boosts fidelity.

## Linked Topics
- [[topics/verbatim-nlp-and-llm-coding]]
