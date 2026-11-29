---
title: "What's Wrong with Net-Promoter Score?"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2018-06-12
authors: ["Nicholas I. Fisher", "Raymond E. Kordupleski"]
venue: "arXiv preprint (arXiv:1806.10452)"
source_url: "https://arxiv.org/abs/1806.10452"
raw_file: "raw/pdfs/2026-11-29-fisher-kordupleski-2018-critical-review-nps.md"
tags: [nps, psychometrics, survey-design, customer-value-management, retail-banking, critique]
---

# What's Wrong with Net-Promoter Score?

## One-Paragraph Executive Takeaway
Fisher (a statistician) and Kordupleski (former AT&T Customer Satisfaction Director) deliver a foundational methodological critique of Net Promoter Score (NPS), arguing that while NPS is cheap and ubiquitous, it violates the core statistical and managerial requirements of customer perception measurement—most notably in retail banking, where Australia's four largest banks touted strong NPS while facing the 2018 Royal Commission into Misconduct. By collapsing 0–10 ratings into three buckets, ignoring 7–8 "Passives," sampling transactional end-users rather than calibrated market decision-makers, and omitting competitor/price context, NPS answers "how are we doing?" poorly and contributes nothing toward "what should we do?"

## Study Design & Data
- **Sample / Industry:** Conceptual and methodological evaluation grounded in AT&T's 1980s Customer Value Management (CVM) empirical program (60,000+ customer surveys/month over 3 years across 9 B2B/B2C business units, plus an illustrative automotive CVM value-tree case study with $R^2$ 81%–89%) and contemporary enterprise/banking cases (specifically the 2018 Australian Banking Royal Commission).
- **Timeframe:** Draws on AT&T's 1986–1989 empirical market-research transformation through 2018 corporate/banking NPS deployments.
- **Methodology / Statistical Model:** Evaluates NPS against five formal survey-research criteria (attribute completeness & statistical validity, linkage to higher-level business drivers, drill-down actionability, prioritization of ROI-maximizing improvements, and competitive benchmarking) and contrasts it with hierarchical regression modeling on 1–10 attribute scales within a Customer Value Tree (`Value = f(Quality, Price)`).

## Key Claims & Quantitative Findings
1. **Information Loss from Trichotomization & Ignored Passives:** Grouping 0–10 ratings into Detractors (0–6), Passives (7–8), and Promoters (9–10) conflates near-certain churners (0–4) with potentially convertible customers (5–6) and discards all Passives (7–8), destroying diagnostic discrimination. The authors draw a direct historical parallel to AT&T's mid-1980s failure: AT&T reported **95% satisfaction** by combining "Good" and "Excellent" into one bucket while losing **6% market share** (1% = $600M), because ~**40%** of "Good" respondents were shopping for alternatives whereas almost all "Excellent" respondents were willing to repurchase.
2. **Sampling Bias (End-User Transaction vs. Decision-Maker Relationship):** Transactional NPS surveys triggered at login/call completion capture a convenience/observational sample of operational *users* venting transient friction (e.g., call-hold irritation), often missing demographic controls, sampling probabilities, and actual *purchasing decision-makers* (fatal in B2B and household-finance decisions).
3. **Lack of Actionability & Root-Cause Drill-Down:** Single-item NPS fails all five survey criteria—it provides no statistically defensible way to rank improvement priorities or confirm omitted attributes. By contrast, CVM hierarchical regression on 1–10 full-scale means ($\pm 0.2$ standard error) explains high variance ($R^2 = 81\%$ for Value from Quality [51% weight] and Price [35% weight]; $R^2 = 89\%$ for Quality; $R^2 = 86\%$ for Delivery process) and pinpoints exact sub-process bottlenecks (e.g., Billing at 6.1 vs. 7.5 competitor mean, 40% impact weight).
4. **Uncalibrated by Competition or Value (Price vs. Quality):** Without competitive benchmarking against non-customers and competitor customers, internal-only NPS cannot explain market-share changes. AT&T's turnaround (+7 market-share points in 1.5 years) required Customer Value Added (CVA = relative Quality/Price perception), not internal-only loyalty scores.
5. **Shifting Executive Accountability onto Frontline Staff:** The authors warn that executives use single-number NPS "to pass on the responsibility for satisfying customer needs to a coal-face employee" who lacks both diagnostic insight and authority over product pricing/systemic design—citing Australia's four largest banks boasting NPS before the 2018 Royal Commission into Misconduct in Banking, Superannuation and Financial Services.

## Limitations & Caveats
- **Conceptual / Case-Based Critique (Not a Formal Power Simulation):** While grounded in AT&T's historical datasets and an illustrative Value Tree, the paper does not run a direct Monte Carlo power calculation or empirical regression comparing trichotomized NPS variance against 0–10 mean scores on a shared modern retail-banking dataset.
- **Advocacy for Proprietary/Established CVM Framework:** Both authors are closely associated with CVM (Kordupleski pioneered it at AT&T; Fisher leads ValueMetrics Australia) and argue strongly in favor of full CVM market surveys, which carry higher survey length, cost, and respondent burden than single-item pulse checks.
- **Preprint Status of Captured Version:** The captured arXiv preprint (June 2018) predates the final 2019 journal copy-edit (*Applied Stochastic Models in Business and Industry*) and cites Kordupleski (2018) as "To appear."

## Relevance to Retail Banking & Practical Application
- **Banking Governance Red Flag:** Directly documents why retail banks (specifically Australia's Big Four banks prior to the 2018 Royal Commission) can report reassuring headline NPS while systemic conduct, pricing, and fee failures accumulate outside the surveyed transactional bubble.
- **Metric Architecture for `experiments/`:** Motivates separating **Value/Relationship** decision-maker surveys (random in time and market-calibrated across Quality and Price) from **Transaction** surveys (targeted at users for operational root-cause drill-down), and testing full-scale 0–10 means/top-box distributions against trichotomized NPS.

## Linked Topics
- [[topics/nps-methodology-and-critiques]]
- [[topics/cx-to-business-outcomes-banking]]
