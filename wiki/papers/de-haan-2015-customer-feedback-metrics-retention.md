---
title: "The predictive ability of different customer feedback metrics for retention"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2015-06-01
authors: ["Evert de Haan", "Peter C. Verhoef", "Thorsten Wiesel"]
venue: "International Journal of Research in Marketing (Vol. 32, No. 2, pp. 195–206)"
source_url: "https://pure.rug.nl/ws/files/17052354/In_press_version_IJRM.pdf"
raw_file: "raw/pdfs/2026-11-29-de-haan-2015-customer-feedback-metrics-retention.md"
tags: [nps, csat, ces, retention, retail-banking, econometrics, non-linear-effects]
---

# The predictive ability of different customer feedback metrics for retention

## One-Paragraph Executive Takeaway
Using a two-year follow-up panel of Dutch consumers across 93 firms in 18 industries (including retail banking), de Haan, Verhoef, and Wiesel (2015) demonstrate that **extreme-focused customer feedback metrics**—specifically **Top-2-Box Customer Satisfaction** (scores 6–7 on a 1–7 scale) and **official NPS** (categorical Promoter/Passive/Detractor transformation of the 0–10 scale)—outperform full-scale metrics and the Customer Effort Score (CES) in predicting actual customer retention. Crucially for retail banking, **within-firm customer management** is best served by Top-2-Box satisfaction (with untransformed NPS value and CES value near-tied in banks), whereas **no single CFM significantly predicts between-bank competitive retention** at the firm level, and combining multiple metrics (e.g., Top-2-Box + official NPS or Top-2-Box + CES) meaningfully improves out-of-sample churn lift.

## Study Design & Data
- **Sample / Industry:** 6,649 Dutch respondents providing 8,924 firm evaluations across 93 firms in 18 B2C industries in wave 1 (September 2010), with a two-year follow-up in November 2012 yielding 1,308 respondents and 1,375 firm evaluations (15.4% follow-up response rate; 73.1% retained vs. 26.9% churned overall). For **Banks** specifically: `n = 74` follow-up evaluations across `5` banks, with a 2-year retention rate of **89.2%**, mean satisfaction **4.82** (1–7), Top-2-Box share **0.47**, mean official NPS **-0.47** (-47 points, on -1 to +1 scale), mean NPS value **5.80**, and 25.7% having contacted the bank with a request (mean CES **2.26** on 1–5).
- **Timeframe:** Wave 1 collected September 2010; retention measured two years later in November 2012 (with an intermediate 2011 panel participation dummy used as an exclusion restriction).
- **Methodology / Statistical Model:** Group-centered three-level (customer, firm, industry) bivariate probit regression with endogenous sample selection (Heckman-style correction via Stata `cmp`, accounting for respondent self-selection in wave 2), clustered standard errors, likelihood-ratio tests, AIC/BIC Akaike weights, and out-of-sample 1/3 holdout validation (Gini coefficient, top-decile lift, hit rate). Industry-specific customer- and firm-level effects were estimated via group-centered logistic regressions (Eq. 7).

## Key Claims & Quantitative Findings
1. **Focus on extremes beats linear full-scale scoring:** Across all 18 industries, Top-2-Box satisfaction (Akaike weight **0.496**, Gini **.167**, hit rate **.651**, top-decile lift **1.801**) and official NPS (Akaike weight **0.491**, Gini **.159**, hit rate **.557**, top-decile lift **2.241**) jointly capture ~98.7% of model-selection probability, vastly outperforming full-scale satisfaction (Akaike weight `.000`), untransformed 0–10 NPS value (`.013`), and CES (`.000`). This supports nonlinear, extreme-experience sensitivity in retention behavior.
2. **Official NPS excels at identifying highest-risk churners (top-decile lift), while Top-2-Box leads overall discrimination:** Official NPS achieves the highest single-metric **top-decile lift (2.241)**, whereas Top-2-Box achieves the highest single-metric **Gini (.167)** and **hit rate (.651)**.
3. **Banking-specific heterogeneity (customer level vs. firm level):** For **within-bank customer management** (Table 10), **Top-2-Box satisfaction** is the top predictor (`1.000`), closely followed by **CES value** (`.985`) and **NPS value** (`.948`), while linear satisfaction and official NPS are not individually significant in the `n = 74` bank subsample. At the **between-bank competitive level** (Table 11), *none* of the CFMs significantly differentiate firm-level retention across the 5 banks—consistent with high switching inertia (89.2% two-year retention in banking vs. 73.1% sample mean).
4. **Multi-metric dashboards beat single-metric dogma:** Combining **Top-2-Box satisfaction + official NPS** yields the highest out-of-sample **Gini coefficient (.186)**, while combining **Top-2-Box satisfaction + CES** yields the highest **top-decile lift (2.274)**—showing that past-episode effort (CES) adds incremental predictive signal only when paired with present-state satisfaction.
5. **Survey panel attrition upward bias in NPS:** Follow-up respondents had significantly higher baseline official NPS (`-0.24` vs. `-0.30`, `p = 0.005`) and NPS value (`6.59` vs. `6.43`, `p = 0.010`) than non-respondents, whereas baseline satisfaction (`p = 0.563`) and Top-2-Box (`p = 0.313`) showed no differential attrition—warning that longitudinal NPS panels drift upward unless reweighted or refreshed.

## Limitations & Caveats
- **Academic Rigor vs. Consulting/Vendor Bias:** High peer-reviewed academic rigor (*International Journal of Research in Marketing*, DOI `10.1016/j.ijresmar.2015.02.004`), independent of Bain/NPS or Qualtrics/Forrester commercial incentives; data supported by Dutch customer performance survey partners (Metrixlab, MICompany, University of Groningen Customer Insights Center).
- **Observational design & omitted drivers:** Non-experimental; omits firm marketing-mix actions, pricing/interest-rate changes, and competitor offers occurring during the two-year gap between 2010 and 2012.
- **Small bank subsample & self-reported retention:** Only `n = 74` observations across 5 Dutch banks in the follow-up wave (with 89.2% retention, leaving ~8 churners), limiting statistical power for banking-specific subgroup inference; retention is self-reported rather than verified against core-banking account closure or balance-runoff logs (which misses silent/partial churn).
- **Temporal & geographic context:** 2010–2012 Dutch consumer sample (pre-PSD2 instant account switching, pre-neobank unbundling, and low-rate era).

## Relevance to Retail Banking & Practical Application
- **Composite dashboard architecture:** Directly warns retail banks against single-metric NPS governance; pairing Top-2-Box CSAT with official NPS (for base-wide discrimination) and episode-level CES (for flagging high-churn-risk service failures) improves churn lift.
- **Panel bias correction for `experiments/`:** Demonstrates how to implement a two-equation selection model (and test for differential response attrition across Promoter/Detractor tiers) before linking survey scores to 24-month retention.

## Linked Topics
- [[topics/cx-to-business-outcomes-banking]]
- [[topics/nps-methodology-and-critiques]]
