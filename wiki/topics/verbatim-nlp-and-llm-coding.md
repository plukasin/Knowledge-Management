---
title: "Verbatim NLP & LLM Coding for Customer Feedback"
type: topic
status: active
created: 2026-11-29
updated: 2026-11-29
tags: [nlp, llm, verbatims, topic-modeling, sentiment, taxonomy]
---

# Verbatim NLP & LLM Coding for Customer Feedback

## Scope
Covers practical and research-backed methods for turning unstructured open-ended customer feedback (NPS verbatims, call transcripts, chat logs, app store reviews) into reliable, actionable root-cause taxonomies and driver models.

## Open Research Questions
- How do **LLM-based zero/few-shot taxonomy classifiers** compare against BERTopic + fine-tuned encoders on cost, stability over time, and multi-label accuracy?
- What evaluation protocols (inter-rater reliability / Cohen's kappa, golden test sets, drift checks) are best practice before deploying LLM verbatim coding in regulated financial services?
- How should analysts separate **sentiment polarity** from **root-cause topic** and **effort/urgency** when modeling Detractor drivers?
- What prompt & schema techniques prevent taxonomy bloat when continuously discovering emerging customer pain points (e.g., mobile app release regressions or fee disputes)?

## Key Synthesized Insights

### 1. Zero/Few-Shot LLMs vs. BERTopic & Fine-Tuned Encoders (Cost, Accuracy, Temporal Stability)
- **LLM Taxonomy Induction Outperforms BERTopic & LDA on Human Alignment:** In [[papers/topicgpt-prompt-based-topic-modeling]], prompting `GPT-4` on a ~1,000-document sample to induce and refine natural-language topics outperformed BERTopic, LDA, and SeededLDA across all metrics on Wikipedia (`P1 = 0.74, ARI = 0.60, NMI = 0.70` vs. BERTopic `0.58 / 0.28 / 0.50` and LDA `0.64 / 0.52 / 0.67`) and Congressional Bills (`0.57 / 0.40 / 0.49` vs. BERTopic `0.39 / 0.12 / 0.34`), while guided BERTopic lagged far behind (`P1 = 0.26`). Crucially, TopicGPT emits human-readable definitions plus supporting verbatim quotes instead of "tea-leaf" keyword bags.
- **Asymmetric Cost & Reliability Across LLM Tiers:** Frontier models are required for zero-shot taxonomy induction and subtle deductive reasoning, whereas smaller/cheaper models struggle without supervision. In [[papers/topicgpt-prompt-based-topic-modeling]], `Mistral-7B-Instruct` generated 1,418 malformed/over-specific topics (vs. `GPT-4` refined `k=22–24`), though it performed adequately at *assignment* (`P1 = 0.51`, ~6pp below `GPT-3.5-turbo`). In [[papers/llm-qualitative-coding-cot-reliability]], `GPT-4` achieved human-equivalent reliability on complex deductive codes (`mean κ = 0.68`, up to `1.00`), whereas `GPT-3.5` failed every code (`mean κ = 0.34`, `max = 0.55`). Even with `temperature=0`, API-served LLMs show minor non-determinism (TopicGPT two-run `P1 = 0.95, ARI = 0.92`) and recurring per-token costs ($88–$155 per 14k–33k docs).
- **Hybrid Production Consensus — LLM Teacher -> Fine-Tuned Compact Encoder:** Both [[papers/arctic-absa-reasoning-infused-llms]] and [[sources/eugene-yan-llm-evaluators-guide]] converge on separating *development/discovery* (prompted frontier LLMs) from *high-volume production inference* (compact fine-tuned encoders). In [[papers/arctic-absa-reasoning-infused-llms]], a **395M ModernBERT-large encoder** (and 8B LoRA Llama 3.1 decoder) trained on public + CoT-enriched synthetic data beat zero/few-shot `GPT-4o` and `Claude 3.5 Sonnet` by **+9–19 percentage points** on multi-domain `ABSA-mix` (`91.28%` / `93.03%` vs. `82.15%` / `83.65%`) and customer reviews `FABSA` (`96.45%` / `97.17%` vs. `77.35%` / `82.01%`), and by **+7–10pp** on financial text `SENTFIN` (`90.98%` / `91.53%` vs. `81.20%` / `84.02%`)—while delivering deterministic outputs, millisecond latency, and immunity to external API drift. Note the architectural trade-off: the 8B decoder scores all aspects in a single JSON pass, whereas the 395M encoder runs one `[CLS] text [SEP] aspect` forward pass per candidate category.

### 2. Evaluation Protocols & Governance for Regulated Banking
- **Chance-Corrected IRR & Classification Metrics Over Percent Agreement or Likert Scales:** Both [[papers/llm-qualitative-coding-cot-reliability]] and [[sources/eugene-yan-llm-evaluators-guide]] stress that raw agreement and rank correlations (`Spearman ρ`, `Kendall τ`) conceal class-imbalance failure and over-reasoning, and that Gwet's AC1 inflates agreement on sparse positive labels. Analysts should evaluate categorical/binary labels on a held-out, double-annotated golden test set using **Cohen's $\kappa$** alongside **per-class precision, recall, and F1**—comparing LLM-human $\kappa$ against the human-human $\kappa$ ceiling (e.g., GPT-4 $\kappa = 0.84$ vs. human $\kappa = 0.97$ in *Judging the Judges* cited by [[sources/eugene-yan-llm-evaluators-guide]], and $\kappa \ge 0.60\text{–}0.79+$ for substantial-to-excellent coding in [[papers/llm-qualitative-coding-cot-reliability]]).
- **Iterative Codebook Re-Engineering ("Criteria Drift"):** Human qualitative codebooks rely on tacit team conventions; LLMs interpret instructions literally. [[papers/llm-qualitative-coding-cot-reliability]] and [[sources/eugene-yan-llm-evaluators-guide]] (citing EvalGen) recommend inspecting $\ge 20$ real traces first, iterating definitions by reading model rationales, replacing ambiguous labels (e.g., renaming `"Academic Repute"` to `"Out of the Mouth of Academics"`), preferring positive `"do"` rules over `"do not"` prohibitions, and decomposing difficult binary gates into single-task prompts (**Per Code** lifted `GPT-4+CoT` mean $\kappa$ from `0.60` to `0.68`).
- **Auditable CoT Rationales, PII Scrubbing, and HITL Gates:** Under FINRA Rule 4530, CFPB, Fed Reg AA (15 business days), FDIC (14/60 days), UK FCA DISP, and Canada FCAC (56 days), institutions must prove *why* a complaint was classified and routed ([[sources/aws-financial-complaint-classification-agents]]). Best practice requires: (1) PII redaction upstream of LLM inference while retaining restricted originals for compliance audit, (2) generating **Chain-of-Thought rationale + verbatim evidence span before the discrete label** (which raised `GPT-4` Per Code $\kappa$ from `0.59` to `0.68` in [[papers/llm-qualitative-coding-cot-reliability]] and produces CloudWatch-loggable audit trails in [[sources/aws-financial-complaint-classification-agents]]), (3) automated regex/schema checks plus self-correction retries, and (4) mandatory human-in-the-loop (HITL) sign-off on high-severity cases, regulatory escalations, and financial remediations such as fee reversals.

### 3. Decoupling Sentiment Polarity from Root-Cause Topic and Effort/Urgency
- **Why Single Polarity Fails Detractor Modeling:** Overall verbatim sentiment conflates distinct product drivers and misses mixed experiences (e.g., praising a branch advisor while condemning mobile check-deposit failures). [[papers/arctic-absa-reasoning-infused-llms]] demonstrates that modeling **5-class aspect-level polarity (`positive`, `negative`, `neutral`, `mixed`, `unknown`)** jointly with overall text sentiment avoids false positives on absent categories (`unknown` sampled across 25% of training instances and validated against implicit mentions) and resolves aspect-specific `mixed` feedback when generated with CoT reasoning.
- **Separating Root Cause, Operational Urgency/Severity, and Customer Effort:** [[sources/aws-financial-complaint-classification-agents]] operationalizes complaint triage by separating **what failed** (`category`: e.g., `fee_dispute`, `unauthorized_transaction`, `service_degradation`, `account_access`, `regulatory_escalation`) from **operational severity/urgency** (`critical`, `high`, `medium`, `low`—derived from financial impact, regulatory deadline proximity, sentiment intensity, and recurrence). A repeat overdraft fee complaint citing regulatory escalation becomes `critical` even when another customer's first-time fee inquiry is `medium`/`low`. Adding an explicit **customer effort / friction** dimension (e.g., repeated contacts, unresolved handoffs, multi-day delays) lets NPS/CX driver regressions distinguish *high-prevalence minor annoyances* from *high-effort, high-urgency churn and compliance triggers*.
- **Grounding Banking Taxonomies in Empirical Churn & Friction Drivers:** Banking retention research confirms why taxonomies must explicitly separate *pricing/fee dissatisfaction* and *high-stakes episode friction* from generic sentiment: [[papers/hubner-2024-customer-recovery-retail-banking]] finds **48.0%** of retail bank defectors exited primarily over pricing/fees despite moderate baseline relationship satisfaction (`3.76/5`, with **60.0%** closing silently), while [[papers/bain-2012-customer-loyalty-retail-banking]] shows high-stakes digital moments—onboarding/account opening, resolving fraud, lost card replacement, and complaints—annoy customers more than they delight. Furthermore, structured root-cause, effort, and urgency labels from uncoached complaints and app reviews serve two cross-cutting roles: (1) providing an independent audit channel to detect frontline NPS gaming ([[sources/ipsos-gaming-the-score]]), and (2) enriching sparse survey telemetry for Predictive NPS ([[papers/kannan-2022-predicting-tnps-ml]]) and downstream intervention-uplift targeting rather than naive risk scoring ([[papers/ascarza-2018-retention-futility]]).

### 4. Preventing Taxonomy Bloat While Detecting Emerging Pain Points
- **Separate Live Closed-Set Tagging from Offline Discovery:** Letting production prompts invent new tags per record causes dashboard sprawl (`Mistral-7B` spawned 1,418 topics in [[papers/topicgpt-prompt-based-topic-modeling]]). Instead, production classifiers must enforce a **closed, versioned enum**—preferably externalized in a Knowledge Base or YAML codebook decoupled from application code ([[sources/aws-financial-complaint-classification-agents]])—and route novel pain points to an explicit `unmapped_other` bucket paired with a short candidate-issue summary.
- **Embedding-Guided Refinement & Self-Correction:** [[papers/topicgpt-prompt-based-topic-modeling]] prevents bloat offline by: (1) capping few-shot seed examples at 2–3 crisp categories (5+ examples *hurt* `P1` and inflated `k` from 79 to 123), (2) computing Sentence-Transformer cosine similarity ($\ge 0.5$) across candidate topics and prompting an LLM to merge paraphrases, (3) pruning low-frequency micro-topics, and (4) running a parser-backed self-correction retry loop on hallucinated labels. Using this workflow reduced repeated topics to `0.0%` and cut total topic misalignment from `62.4%` (LDA) / `39.8%` (unrefined) to `30.3%` on Wiki and `31.9%` on Bills.
- **Guarding Against Pruning Rare Regressions:** Because aggressive frequency thresholds can erase genuine low-volume pain points (e.g., TopicGPT pruned `"Culture"` at 23/32,661 documents), teams should monitor weekly spikes in `unmapped_other` volume, high-severity residuals, and human audit disagreement ([[sources/eugene-yan-llm-evaluators-guide]]; [[papers/topicgpt-prompt-based-topic-modeling]]), clustering only the `unmapped_other` stream periodically (via BERTopic or TopicGPT Stage 1) to propose vetted taxonomy additions.

### 5. Caveats, Trade-offs & Open Gaps
- **Vendor Claims vs. Audited Banking Benchmarks:** [[sources/aws-financial-complaint-classification-agents]] reports 97.5% complaint detection (2.5% FNR) and 18-second triage vs. 5–9 minutes manual review, but only on **50 synthetic transcripts** without multi-class F1, Cohen's $\kappa$, or real CFPB/call-log noise.
- **Evaluator Biases & Overfitting Risks:** [[sources/eugene-yan-llm-evaluators-guide]] documents position bias (50–70%), verbosity bias (>90%), self-enhancement (+10–25%), and domain-overfitting in fine-tuned judge models when moved from pairwise to direct scoring; furthermore, [[papers/arctic-absa-reasoning-infused-llms]] shows that merging incompatible external datasets (`MAMS` + `SemEval`) can degrade encoder accuracy due to `neutral` boundary drift.
- **Unverified Banking Effort Lexicons:** None of the ingested academic papers directly benchmark an LLM *customer effort score (CES) / friction* schema on retail banking verbatims, making empirical validation on CFPB narratives and bank app reviews a priority for `experiments/`.

## Analytical Patterns for `experiments/`

### 1. Structured Output Schema (Pydantic v2) for Regulated Verbatim Coding
Enforces CoT `rationale` *before* discrete classification, closed root-cause enums with `unmapped_other` overflow, decoupled 5-class aspect sentiment, and separate urgency/effort signals:

```python
from typing import Literal, Optional
from pydantic import BaseModel, Field, model_validator

RootCauseCategory = Literal[
    "fee_dispute",
    "unauthorized_transaction",
    "account_access_and_auth",
    "mobile_app_bug_or_crash",
    "transfer_or_payment_delay",
    "card_decline_or_freeze",
    "customer_service_quality",
    "disclosure_or_policy_confusion",
    "regulatory_escalation",
    "positive_experience_or_praise",
    "unmapped_other",
]

class AspectSentiment(BaseModel):
    aspect: str = Field(..., description="Normalized product/journey aspect, e.g. 'mobile_check_deposit'.")
    polarity: Literal["positive", "negative", "neutral", "mixed", "unknown"]
    evidence_span: str = Field(..., description="Exact verbatim quote supporting this aspect polarity.")

class VerbatimCodingRecord(BaseModel):
    # Rationale FIRST: implements CoT-before-label (+0.09 to +0.14 Cohen's kappa in Dunivin 2024)
    rationale: str = Field(..., min_length=15, description="Step-by-step reasoning grounded in text.")
    is_complaint: bool = Field(..., description="True if interaction alleges product/service failure or harm.")
    primary_root_cause: RootCauseCategory
    secondary_root_causes: list[RootCauseCategory] = Field(default_factory=list, max_length=2)
    candidate_emerging_theme: Optional[str] = Field(
        default=None,
        description="Short 2-5 word label ONLY when primary_root_cause == 'unmapped_other'.",
    )
    aspect_sentiments: list[AspectSentiment] = Field(default_factory=list)
    overall_sentiment: Literal["positive", "negative", "neutral", "mixed"]
    urgency_severity: Literal["low", "medium", "high", "critical"] = Field(
        ...,
        description="Based on financial harm, regulatory deadline/threat, recurrence, and emotional intensity.",
    )
    effort_friction_level: Literal["low", "moderate", "high"] = Field(
        ...,
        description="High if customer reports repeated contacts, broken self-service, or prolonged resolution.",
    )
    regulatory_flags: list[
        Literal[
            "cfpb_or_regulator_threat",
            "unauthorized_transaction",
            "repeat_unresolved_contact",
            "direct_financial_loss",
        ]
    ] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_overflow(self) -> "VerbatimCodingRecord":
        if self.primary_root_cause != "unmapped_other" and self.candidate_emerging_theme is not None:
            raise ValueError("candidate_emerging_theme must be None unless primary_root_cause is unmapped_other.")
        if self.primary_root_cause == "unmapped_other" and not self.candidate_emerging_theme:
            raise ValueError("Provide candidate_emerging_theme when using unmapped_other.")
        return self
```

### 2. Prompt Guardrails for Zero/Few-Shot & Teacher Labeling
1. **PII Scrubbing Before Inference:** Run NER/regex masking (account numbers, SSNs, card numbers, emails) before sending verbatims to external LLM APIs; store SHA-256 input hash + redacted payload + raw rationale for auditability.
2. **Codebook Precision Over Brevity:** Define every enum label with explicit *inclusion criteria* (`"Apply when..."`), *exclusion boundaries* (`"Do not apply merely for..."`), and explicit scope (`"Restrict to explicitly stated or directly implied facts"`), keeping few-shot examples to **2–3 high-contrast exemplars**.
3. **Closed-Enum + Evidence Grounding:** Instruct the model: *"Assign only labels from the enum; never invent category names. If no category fits, choose `unmapped_other` and propose a concise `candidate_emerging_theme`. Every `evidence_span` must be a verbatim substring of the input."*
4. **Task Decomposition for High-Stakes Gates:** Run a dedicated binary prompt for high-compliance routing gates (e.g., `is_complaint` / `regulatory_escalation`) rather than bundling 10+ regulatory rules into a single monolithic prompt.
5. **Determinism & Retry Validation:** Pin exact model snapshots, set `temperature=0`, validate outputs against `VerbatimCodingRecord`, and run a bounded parser-triggered self-correction retry (max 2–3 retries) on schema or quote-substring failures.

### 3. Evaluation & Drift Monitoring Pattern
Evaluate every prompt revision, model upgrade, or distilled student encoder against a **blind, double-annotated golden set** ($N \ge 200\text{–}400$ stratified across products and rare classes) before production promotion:

```python
from collections import Counter
from sklearn.metrics import classification_report, cohen_kappa_score, f1_score

def evaluate_coding_run(
    y_true: list[str],
    y_pred: list[str],
    y_pred_repeat: list[str],
    human_human_kappa: float | None = None,
    other_label: str = "unmapped_other",
) -> dict:
    """Compute IRR, stability, class F1, and taxonomy drift metrics."""
    kappa_vs_gold = cohen_kappa_score(y_true, y_pred)
    stability_kappa = cohen_kappa_score(y_pred, y_pred_repeat)
    macro_f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)
    micro_f1 = f1_score(y_true, y_pred, average="micro", zero_division=0)
    other_rate = Counter(y_pred)[other_label] / max(len(y_pred), 1)

    passes_gate = kappa_vs_gold >= 0.70 and stability_kappa >= 0.85 and other_rate <= 0.10
    if human_human_kappa is not None:
        passes_gate = passes_gate and (kappa_vs_gold >= 0.90 * human_human_kappa)

    return {
        "cohen_kappa_vs_gold": round(kappa_vs_gold, 4),
        "self_consistency_kappa": round(stability_kappa, 4),
        "macro_f1": round(macro_f1, 4),
        "micro_f1": round(micro_f1, 4),
        "unmapped_other_rate": round(other_rate, 4),
        "passes_promotion_gate": passes_gate,
        "per_class_report": classification_report(y_true, y_pred, zero_division=0, output_dict=True),
    }
```

**Production Drift Checks (Weekly):**
- Alert if `unmapped_other` share exceeds `8–10%` or spikes $>2\sigma$ week-over-week; cluster `unmapped_other` + `candidate_emerging_theme` offline via Sentence-Transformer similarity ($\ge 0.5$ merge check) to propose new taxonomy nodes without mutating historical definitions silently.
- Audit 50–100 stratified live predictions weekly via blind human re-labeling; trigger rollback or recalibration if weekly audit $\kappa$ drops $>0.05$ below golden-set baseline.

### 4. Concrete Starter Experiments for `experiments/`
1. **CFPB Retail Banking Complaints Benchmark (`BERTopic` vs. CoT LLM vs. Distilled Encoder):**
   - Sample 5,000 public CFPB narrative complaints across Checking/Savings, Credit Card, and Mortgage (`Issue` + `Sub-issue` mapped to `RootCauseCategory`, plus `Company response` / `Timely response?` as urgency proxies).
   - Compare (a) `BERTopic` (`c-TF-IDF` + `all-MiniLM-L6-v2`), (b) zero/few-shot CoT LLM using `VerbatimCodingRecord`, and (c) a compact ModernBERT/DeBERTa student trained on 1,000 LLM-labeled + CoT-verified records. Report Cohen's $\kappa$, Macro-F1, `P1`/`ARI`/`NMI`, two-run consistency $\kappa$, and estimated cost per 10k complaints.
2. **Public Bank App Reviews Detractor & Release-Regression Driver Model:**
   - Use public mobile banking app store reviews (1–5 stars, timestamped by app version) to test whether decoupled `(primary_root_cause, aspect_sentiments, effort_friction_level, urgency_severity)` explains 1–2 star ("Detractor proxy") variance and surfaces post-release regressions (e.g., crash or login spikes via `unmapped_other` clustering) faster and with higher precision than overall document-level sentiment alone.

## Related Topics
- [[topics/nps-methodology-and-critiques]]
- [[topics/cx-to-business-outcomes-banking]]

## Cited Sources
- [[papers/topicgpt-prompt-based-topic-modeling]] — Pham et al. (2023/NAACL 2024): prompt-based topic induction, embedding-assisted refinement/anti-bloat, quote-grounded assignment, and BERTopic/LDA comparison.
- [[papers/llm-qualitative-coding-cot-reliability]] — Dunivin (2024): deductive coding reliability ($\kappa$), Chain-of-Thought rationale gains, per-code task decomposition, and codebook re-engineering.
- [[papers/arctic-absa-reasoning-infused-llms]] — Liskowski & Jankowski (2026): 395M encoder & 8B decoder beating GPT-4o/Claude 3.5 Sonnet on 5-class ABSA (`FABSA`, `SENTFIN`, `ABSA-mix`) via CoT injection and upside-down synthetic data.
- [[sources/aws-financial-complaint-classification-agents]] — Ferguson et al. (AWS for Industries, 2026): regulated financial complaint triage (FINRA/CFPB/FCA), externalized taxonomy KB, severity/urgency decoupling, PII redaction, and HITL gates.
- [[sources/eugene-yan-llm-evaluators-guide]] — Yan (2024): practical synthesis of ~24 LLM-evaluator studies covering Cohen's $\kappa$, binary vs. Likert scoring, criteria drift, judge biases, and distillation to small encoders.

### Cross-Topic Sources Referenced
- [[papers/hubner-2024-customer-recovery-retail-banking]] — Shows fee dissatisfaction drives 48.0% of retail bank closures alongside 60.0% silent exit, motivating explicit `fee_dispute` and urgency coding (2024).
- [[papers/bain-2012-customer-loyalty-retail-banking]] — Distinguishes routine digital delighters from friction-prone moments (onboarding, fraud, lost card, complaints) requiring dedicated taxonomy nodes (2012).
- [[sources/ipsos-gaming-the-score]] — Prescribes auditing internal survey NPS against uncoached complaint logs and app store review NLP streams to detect frontline score gaming (2026).
- [[papers/kannan-2022-predicting-tnps-ml]] — Demonstrates 2.6% survey response rates and why operational complaint/service telemetry must augment missing tNPS labels (2022).
- [[papers/ascarza-2018-retention-futility]] — Establishes why verbatim-derived churn signals should feed `LIFT` / `Value-LIFT` intervention models rather than naive high-risk outreach (2018).
