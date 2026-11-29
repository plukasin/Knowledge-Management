---
title: "Knowledge Base Activity & Ingestion Log"
type: topic
status: active
created: 2026-11-29
updated: 2026-11-29
tags: [log, audit, newsletter-dedup]
---

# Knowledge Base Activity Log

Append-only record of ingested sources, topic deep dives, and newsletter editions. Agents read this file before generating newsletters or starting new research to avoid duplicating already-covered material.

Format: `YYYY-MM-DD | action | title | source_url | files_touched`

## Entries

- `2026-11-29 | scaffold | Initialized NPS & CX Research KB | N/A | wiki/index.md, wiki/topics/nps-methodology-and-critiques.md, wiki/topics/verbatim-nlp-and-llm-coding.md, wiki/topics/cx-to-business-outcomes-banking.md`
- `2026-11-29 | ingest | A Longitudinal Examination of Net Promoter and Firm Revenue Growth | https://www.deep-insight.com/wp-content/uploads/2018/12/Longitudinal-Examination-of-Net-Promoter-Journal-of-Marketing-Jul-2007.pdf | raw/pdfs/2026-11-29-keiningham-2007-longitudinal-nps.md, wiki/papers/keiningham-2007-longitudinal-nps.md`
- `2026-11-29 | ingest | What's Wrong with Net-Promoter Score? | https://arxiv.org/abs/1806.10452 | raw/pdfs/2026-11-29-fisher-kordupleski-2018-critical-review-nps.md, wiki/papers/fisher-kordupleski-2018-critical-review-nps.md`
- `2026-11-29 | ingest | Prediction of Customer Transactional Net Promoter Score (tNPS) Using Machine Learning: A Telecommunication Company Case Study | https://www.atlantis-press.com/article/125980111 | raw/pdfs/2026-11-29-kannan-2022-predicting-tnps-ml.md, wiki/papers/kannan-2022-predicting-tnps-ml.md`
- `2026-11-29 | ingest | Three Types of Net Promoter Scores | https://www.netpromotersystem.com/about/three-types-of-net-promoter-scores/ | raw/web/2026-11-29-bain-three-types-of-nps.md, wiki/sources/bain-three-types-of-nps.md`
- `2026-11-29 | ingest | Gaming the Score: When Feedback Becomes Fiction | https://www.ipsos.com/en/gaming-score-when-feedback-becomes-fiction | raw/web/2026-11-29-ipsos-gaming-the-score.md, wiki/sources/ipsos-gaming-the-score.md`
- `2026-11-29 | deep-dive | NPS Methodology, Psychometrics & Critiques | N/A | wiki/topics/nps-methodology-and-critiques.md, wiki/papers/keiningham-2007-longitudinal-nps.md, wiki/papers/fisher-kordupleski-2018-critical-review-nps.md, wiki/papers/kannan-2022-predicting-tnps-ml.md, wiki/sources/bain-three-types-of-nps.md, wiki/sources/ipsos-gaming-the-score.md`
- `2026-11-29 | ingest | TopicGPT: A Prompt-based Topic Modeling Framework | https://arxiv.org/abs/2311.01449 | raw/pdfs/2026-11-29-topicgpt-prompt-based-topic-modeling.md, wiki/papers/topicgpt-prompt-based-topic-modeling.md`
- `2026-11-29 | ingest | Scalable Qualitative Coding with LLMs: Chain-of-Thought Reasoning Matches Human Performance in Some Hermeneutic Tasks | https://arxiv.org/abs/2401.15170 | raw/pdfs/2026-11-29-llm-qualitative-coding-cot-reliability.md, wiki/papers/llm-qualitative-coding-cot-reliability.md`
- `2026-11-29 | ingest | Large-Scale Aspect-Based Sentiment Analysis with Reasoning-Infused LLMs | https://arxiv.org/abs/2601.03940 | raw/pdfs/2026-11-29-arctic-absa-reasoning-infused-llms.md, wiki/papers/arctic-absa-reasoning-infused-llms.md`
- `2026-11-29 | ingest | Automate customer complaint classification with AI agents on AWS | https://aws.amazon.com/blogs/industries/automate-customer-complaint-classification-with-ai-agents-on-aws/ | raw/web/2026-11-29-aws-financial-complaint-classification-agents.md, wiki/sources/aws-financial-complaint-classification-agents.md`
- `2026-11-29 | ingest | Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge) | https://eugeneyan.com/writing/llm-evaluators/ | raw/web/2026-11-29-eugene-yan-llm-evaluators-guide.md, wiki/sources/eugene-yan-llm-evaluators-guide.md`
- `2026-11-29 | deep-dive | Verbatim NLP & LLM Coding for Customer Feedback | N/A | wiki/topics/verbatim-nlp-and-llm-coding.md`
- `2026-11-29 | ingest | The predictive ability of different customer feedback metrics for retention | https://pure.rug.nl/ws/files/17052354/In_press_version_IJRM.pdf | raw/pdfs/2026-11-29-de-haan-2015-customer-feedback-metrics-retention.md, wiki/papers/de-haan-2015-customer-feedback-metrics-retention.md`
- `2026-11-29 | ingest | Retention Futility: Targeting High-Risk Customers Might Be Ineffective | https://www.hbs.edu/ris/Publication%20Files/ascarza_jmr_18_783d54d4-e548-41ed-b1d7-8a180f1ae85a.pdf | raw/pdfs/2026-11-29-ascarza-2018-retention-futility.md, wiki/papers/ascarza-2018-retention-futility.md`
- `2026-11-29 | ingest | Determinants of customer recovery in retail banking—lessons from a German banking case study | https://extern.fis.uni-bamberg.de/files/01d0fb82-c296-48f4-ae9c-d74908642195/fisba108282.pdf | raw/pdfs/2026-11-29-hubner-2024-customer-recovery-retail-banking.md, wiki/papers/hubner-2024-customer-recovery-retail-banking.md`
- `2026-11-29 | ingest | Customer Loyalty in Retail Banking: Global Edition 2012 | https://media.bain.com/Images/BAIN_REPORT_Customer_loyalty_in_retail_banking.pdf | raw/pdfs/2026-11-29-bain-2012-customer-loyalty-retail-banking.md, wiki/papers/bain-2012-customer-loyalty-retail-banking.md`
- `2026-11-29 | ingest | NPS: Most Industries Should Focus On Eliminating Detractors To Boost Growth | https://www.forrester.com/blogs/nps-most-industries-should-focus-on-eliminating-detractors-to-boost-growth/ | raw/web/2026-11-29-forrester-2025-nps-eliminating-detractors.md, wiki/sources/forrester-2025-nps-eliminating-detractors.md`
- `2026-11-29 | deep-dive | Linking CX & NPS to Business Outcomes in Retail Banking | N/A | wiki/topics/cx-to-business-outcomes-banking.md`
- `2026-11-29 | reconcile | Integrated 3-agent deep dive (15 sources, 3 topics, cross-topic links) | N/A | wiki/index.md, wiki/log.md, wiki/topics/nps-methodology-and-critiques.md, wiki/topics/verbatim-nlp-and-llm-coding.md, wiki/topics/cx-to-business-outcomes-banking.md`
