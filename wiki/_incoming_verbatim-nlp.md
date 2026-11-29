# Incoming KB Updates — Verbatim NLP & LLM Coding (`research/verbatim-nlp`)

Proposed additions generated during the `topic-deep-dive` on `wiki/topics/verbatim-nlp-and-llm-coding.md`. Merge manually into `wiki/index.md` and `wiki/log.md` during branch integration.

## Proposed wiki/index.md Entries

### Academic Papers & Benchmark Reports
- [[papers/topicgpt-prompt-based-topic-modeling]] — Prompt-based LLM topic induction, embedding-guided deduplication/pruning, and quote-grounded assignment outperforming BERTopic and LDA on human alignment (2023)
- [[papers/llm-qualitative-coding-cot-reliability]] — Deductive qualitative coding study showing GPT-4 with CoT rationales and per-code decomposition reaches substantial-to-excellent Cohen's kappa ($\kappa = 0.60\text{–}1.00$) while GPT-3.5 fails (2024)
- [[papers/arctic-absa-reasoning-infused-llms]] — 395M ModernBERT encoder and 8B Llama 3.1 decoder trained with CoT injection and upside-down synthetic data, beating GPT-4o and Claude 3.5 Sonnet on 5-class ABSA across reviews (`FABSA`) and financial text (`SENTFIN`) (2026)

### Practitioner Sources & Articles
- [[sources/aws-financial-complaint-classification-agents]] — AWS reference architecture for FINRA/CFPB/FCA complaint triage separating complaint detection, externalized taxonomy KB, multi-factor severity/urgency, PII redaction, and HITL approval gates (2026)
- [[sources/eugene-yan-llm-evaluators-guide]] — Comprehensive synthesis of ~24 LLM-as-a-Judge studies covering Cohen's kappa, binary vs. Likert scoring, criteria drift, systematic biases, and distilling evaluators into small encoders (2024)

## Proposed wiki/log.md Entries
- `2026-11-29 | ingest | TopicGPT: A Prompt-based Topic Modeling Framework | https://arxiv.org/abs/2311.01449 | raw/pdfs/2026-11-29-topicgpt-prompt-based-topic-modeling.md, wiki/papers/topicgpt-prompt-based-topic-modeling.md`
- `2026-11-29 | ingest | Scalable Qualitative Coding with LLMs: Chain-of-Thought Reasoning Matches Human Performance in Some Hermeneutic Tasks | https://arxiv.org/abs/2401.15170 | raw/pdfs/2026-11-29-llm-qualitative-coding-cot-reliability.md, wiki/papers/llm-qualitative-coding-cot-reliability.md`
- `2026-11-29 | ingest | Large-Scale Aspect-Based Sentiment Analysis with Reasoning-Infused LLMs | https://arxiv.org/abs/2601.03940 | raw/pdfs/2026-11-29-arctic-absa-reasoning-infused-llms.md, wiki/papers/arctic-absa-reasoning-infused-llms.md`
- `2026-11-29 | ingest | Automate customer complaint classification with AI agents on AWS | https://aws.amazon.com/blogs/industries/automate-customer-complaint-classification-with-ai-agents-on-aws/ | raw/web/2026-11-29-aws-financial-complaint-classification-agents.md, wiki/sources/aws-financial-complaint-classification-agents.md`
- `2026-11-29 | ingest | Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge) | https://eugeneyan.com/writing/llm-evaluators/ | raw/web/2026-11-29-eugene-yan-llm-evaluators-guide.md, wiki/sources/eugene-yan-llm-evaluators-guide.md`
- `2026-11-29 | deep-dive | Verbatim NLP & LLM Coding for Customer Feedback | N/A | wiki/topics/verbatim-nlp-and-llm-coding.md`
