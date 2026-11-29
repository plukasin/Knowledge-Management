---
title: "Automate customer complaint classification with AI agents on AWS"
type: source
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2026-08-06
author: "Angus Ferguson, Natalie Rabinovich, Omkar Deshmane, and Tsega Tefera (AWS for Industries)"
source_url: "https://aws.amazon.com/blogs/industries/automate-customer-complaint-classification-with-ai-agents-on-aws/"
raw_file: "raw/web/2026-11-29-aws-financial-complaint-classification-agents.md"
tags: [retail-banking, complaints, llm, taxonomy, compliance, urgency, verbatims]
---

# Automate customer complaint classification with AI agents on AWS

## Summary
This AWS for Industries engineering walkthrough presents a multi-agent reference architecture for classifying, scoring severity on, and routing financial-services customer complaints from call-center transcripts in near real time. It separates complaint detection from domain categorization and urgency assessment, stores taxonomy definitions and classification rubrics outside application code in an Amazon Bedrock Knowledge Base, redacts PII prior to classification, and enforces a human-in-the-loop (HITL) approval gate before executing downstream CRM or fee-reversal actions.

## Key Insights
- **Regulatory Defensibility Requires Auditable Rationales, Not Just Labels:** Financial institutions face strict statutory clocks and audit rules across jurisdictions—including FINRA Rule 4530 (quarterly complaint reporting with classification rationale), Federal Reserve Regulation AA (15 business days acknowledgment), FDIC (14-day acknowledgment, generally 60-day final response), UK FCA DISP rules, and Canada's FCAC (56-day resolution timeline). Misrouted or missed complaints risk missed regulatory deadlines and examination findings.
- **Two-Stage Agent Separation (Intake Triage vs. Complaint Coding):** A *Supervisor Agent* first separates genuine complaints from routine service inquiries (e.g., balance checks), routing non-complaints out in under 5 seconds on average so compliance queues are not flooded. Confirmed complaints pass to a specialized *Complaints Agent* that outputs structured JSON containing `is_complaint`, `summary`, `matched_criteria`, `category`, `severity`, `routing_group`, `actions_taken`, and `next_steps`.
- **Decoupled Severity / Urgency from Root-Cause Category:** Root-cause categories (`fee_dispute`, `unauthorized_transaction`, `service_degradation`, `account_access`, `regulatory_escalation`) are evaluated separately from four-tier `severity` (`critical`, `high`, `medium`, `low`). Severity combines **financial impact, regulatory deadline proximity, customer sentiment intensity, and complaint recurrence** (e.g., a repeat billing issue with an explicit regulatory threat is `critical`, while a first-time minor issue is `low`).
- **Taxonomy Governance via Externalized Knowledge Base:** Classification criteria, category definitions, and routing rules live in a managed knowledge base rather than hardcoded prompt text or model weights, allowing compliance/operations teams to refine rubrics without code deployments. On `fee_dispute`, adding detailed rubric specificity pushed category accuracy from general baseline levels to 100% in the authors' 50-transcript synthetic test.
- **PII Scrubbing and Human-in-the-Loop Controls:** PII detection (`Amazon Comprehend`) strips account numbers and national IDs from transcripts before agent classification while retaining restricted-access originals for audit. Before any remediation action executes, a UI approval gate displays the streamed agent reasoning, proposed severity, and routing group for human sign-off.
- **Synthetic Benchmark Speed and Recall:** On a synthetic evaluation set of 50 call transcripts across 5 complaint categories and routine calls, the system reported 97.5% complaint-identification accuracy (2.5% false negative rate) and reduced end-to-end complaint triage from 5–10 minutes (5–9 minutes cited in test section) of manual work to ~18 seconds on average.

## Concrete Techniques / Tools Mentioned
- **Architecture & Orchestration:** Amazon Bedrock AgentCore (Runtime, Identity, Gateway via `/mcp`), Strands Agents SDK, AWS CDK, Amazon Transcribe Streaming, Streamlit local HITL demo app.
- **Taxonomy & Guardrails:** Externalized Amazon Bedrock Knowledge Base taxonomy (`fee_dispute`, `unauthorized_transaction`, `service_degradation`, `account_access`, `regulatory_escalation`) + structured JSON response contract with explicit `matched_criteria` and `summary` rationale.
- **Privacy & Auditability:** `Amazon Comprehend` PII redaction prior to LLM runtime, TLS 1.2 in transit, KMS customer-managed keys at rest, CloudTrail API logging, and CloudWatch logging of input hashes, confidence scores, and classification rationales.
- **Channel & Sentiment Extensions:** Proposed expansion to email/chat/mobile channels and real-time `Amazon Comprehend` sentiment tracking to trigger supervisor alerts on escalating frustration.

## Critical Evaluation
- **Strengths:** Directly addresses regulated retail banking realities—auditable rationales, strict SLA urgency tiers, PII masking upstream of the LLM, externalized rubrics to avoid prompt sprawl, and mandatory HITL review on financial actions like fee reversals.
- **Gaps / Vendor Bias:** Heavily tied to AWS-managed services (Bedrock AgentCore, Strands SDK, Comprehend, CloudWatch). Empirical validation is limited to a small **50-transcript synthetic dataset** rather than real noisy production calls or CFPB narratives, and the post reports overall identification accuracy (97.5%) and FNR (2.5%) without publishing multi-class F1, inter-rater reliability ($\kappa$), calibration metrics, or cost per 1,000 transcripts.

## Linked Topics
- [[topics/verbatim-nlp-and-llm-coding]]
- [[topics/cx-to-business-outcomes-banking]]
