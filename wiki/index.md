---
title: "NPS & Customer Satisfaction Knowledge Base Index"
type: topic
status: active
created: 2026-11-29
updated: 2026-11-29
tags: [index, moc, nps, cx, retail-banking]
---

# NPS & Customer Satisfaction Knowledge Base

Master Map of Content (MOC). Keep this file updated whenever new topics, papers, or sources are added.

## Core Research Topics

- [[topics/nps-methodology-and-critiques]] — Validity, psychometric debates, survey fatigue, gaming/Goodhart's Law, and alternatives (CSAT, CES, behavioral metrics).
- [[topics/verbatim-nlp-and-llm-coding]] — Extracting root causes, sentiment, and emotion from open-ended survey responses and interaction logs using LLMs and topic modeling.
- [[topics/cx-to-business-outcomes-banking]] — Linking NPS/CX metrics to retail banking retention, churn, cross-sell, digital adoption, and cost-to-serve.

## Academic Papers & Benchmark Reports

- [[papers/keiningham-2007-longitudinal-nps]] — Longitudinal test of NPS vs. 10 loyalty/satisfaction metrics (including Banking) and ACSI across 21 firms; finds no NPS superiority (2007)
- [[papers/bain-2012-customer-loyalty-retail-banking]] — Global 14-country retail banking NPS survey (`n = 150,100`) detailing affluent cross-sell multiples, 24h closed-loop callbacks, and digital delighters vs. friction-prone moments of truth (2012)
- [[papers/de-haan-2015-customer-feedback-metrics-retention]] — Multi-level probit panel across 93 firms in 18 industries (incl. retail banks) showing Top-2-Box CSAT and official NPS outperform linear scales and CES, while multi-CFM dashboards maximize churn lift (2015)
- [[papers/ascarza-2018-retention-futility]] — Field experiments and uplift random forests proving high churn risk ≠ intervention sensitivity (+4.1 to +8.7 pp lift over risk targeting, sleeping-dog backfire, Value-LIFT framework) (2018)
- [[papers/fisher-kordupleski-2018-critical-review-nps]] — Statisticians' critique of NPS trichotomization, observational transactional sampling, and lack of competitive Value/Price calibration vs. CVM (2018)
- [[papers/kannan-2022-predicting-tnps-ml]] — Empirical ML benchmark predicting transactional NPS from 287,729 telecom service requests (2.6% response rate; exposes Low-tNPS F1 collapse under class imbalance) (2022)
- [[papers/topicgpt-prompt-based-topic-modeling]] — Prompt-based LLM topic induction, embedding-guided deduplication/pruning, and quote-grounded assignment outperforming BERTopic and LDA on human alignment (2023)
- [[papers/llm-qualitative-coding-cot-reliability]] — Deductive qualitative coding study showing GPT-4 with CoT rationales and per-code decomposition reaches substantial-to-excellent Cohen's kappa (0.60–1.00) while GPT-3.5 fails (2024)
- [[papers/hubner-2024-customer-recovery-retail-banking]] — Empirical German retail bank closure study (`n = 275`) showing fee dissatisfaction drives 48.0% of churn, 60.0% exit silently, and post-churn recovery willingness is low (2.28/5) (2024)
- [[papers/arctic-absa-reasoning-infused-llms]] — 395M ModernBERT encoder and 8B Llama 3.1 decoder trained with CoT injection and upside-down synthetic data, beating GPT-4o and Claude 3.5 Sonnet on 5-class ABSA across reviews (`FABSA`) and financial text (`SENTFIN`) (2026)

## Practitioner Sources & Articles

- [[sources/bain-three-types-of-nps]] — Bain framework separating Competitive Benchmark, Relationship, and Experience/Transactional NPS with 90-day solicitation caps and Predictive NPS (2021)
- [[sources/eugene-yan-llm-evaluators-guide]] — Comprehensive synthesis of ~24 LLM-as-a-Judge studies covering Cohen's kappa, binary vs. Likert scoring, criteria drift, systematic biases, and distilling evaluators into small encoders (2024)
- [[sources/forrester-2025-nps-eliminating-detractors]] — Forrester 7-scenario NPS Monetary-Impact analysis (2022–2024 CX benchmarks) showing multichannel banking gains most from Detractor → Passive and least from moderate → strong Promoter (2025)
- [[sources/ipsos-gaming-the-score]] — Ipsos guide to Goodhart's Law in CX, cataloging seven frontline survey-gaming mechanisms and a three-pillar audit, analytics, and incentive-reform framework (2026)
- [[sources/aws-financial-complaint-classification-agents]] — AWS reference architecture for FINRA/CFPB/FCA complaint triage separating complaint detection, externalized taxonomy KB, multi-factor severity/urgency, PII redaction, and HITL approval gates (2026)

## Operations & Maintenance

- [[log]] — Chronological log of ingested sources, deep dives, and sent newsletters.
- Templates: `wiki/papers/_template.md`, `wiki/sources/_template.md`
