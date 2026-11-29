---
title: "Retention Futility: Targeting High-Risk Customers Might Be Ineffective"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2018-02-01
authors: ["Eva Ascarza"]
venue: "Journal of Marketing Research (Vol. 55, No. 1, pp. 80–98)"
source_url: "https://www.hbs.edu/ris/Publication%20Files/ascarza_jmr_18_783d54d4-e548-41ed-b1d7-8a180f1ae85a.pdf"
raw_file: "raw/pdfs/2026-11-29-ascarza-2018-retention-futility.md"
tags: [uplift-modeling, causal-inference, churn, retention, field-experiments, heterogeneous-treatment-effects]
---

# Retention Futility: Targeting High-Risk Customers Might Be Ineffective

## One-Paragraph Executive Takeaway
Using two randomized field experiments combined with nonparametric uplift random forests, Ascarza (2018) proves that **churn risk is fundamentally distinct from treatment sensitivity**: customers in the highest predicted churn-risk deciles are frequently *unresponsive*—and sometimes harmed ("sleeping dogs" whose churn increases)—when targeted with proactive retention campaigns. Across both field experiments, targeting customers by predicted **LIFT** (Conditional Average Treatment Effect, `P(churn | X, T=0) - P(churn | X, T=1)`) instead of baseline **RISK** delivered an additional **4.1 to 8.7 percentage points** of churn reduction at the 40% targeting threshold, establishing randomized pilot A/B testing + heterogeneous treatment effect (HTE) modeling as the causal gold standard for retention ROI.

## Study Design & Data
- **Sample / Industry:** Two randomized field experiments in contractual/subscription settings:
  1. **Study 1 (Middle East Wireless Provider):** `N = 12,137` active prepaid customers (8,280 treatment / 3,857 control; 37 covariates covering tenure, recharge recency/amount, voice/SMS/data logs, plan/location dummies). Treatment: SMS bonus-credit offer for recharging within 3 days; outcome: active vs. inactive 30 days post-experiment.
  2. **Study 2 (North American Membership Organization):** `N = 2,100` randomly sampled annual subscribers up for renewal across 5 months (1,044 treatment / 1,057 control; 50 covariates covering tenure, first-year renewal flag, event attendance, online login/download activity, US state). Treatment: thank-you gift enclosed with renewal letter; outcome: annual renewal vs. churn.
- **Timeframe:** Field experiments conducted prior to 2017; published February 2018 (DOI `10.1509/jmr.16.0163`).
- **Methodology / Statistical Model:** 1,000 bootstrap 50/50 calibration/validation splits. On calibration data: (1) **RISK model** trained on control group using LASSO logistic regression (robustness-checked with random forests); (2) **LIFT model** (nonparametric CATE / uplift random forest via Guelman, Guillén, & Pérez-Marín 2015, R `Uplift` package, cross-checked against Athey & Imbens 2016 honest causal trees). Evaluated model-free on validation deciles (`R1`–`R10` vs. `L1`–`L10`) using actual experimental control-minus-treatment differences.

## Key Claims & Quantitative Findings
1. **Risk and treatment sensitivity are virtually orthogonal (~random overlap):** In Study 1, only **16%** of the top-10% RISK decile also fell in the top-10% LIFT decile (52% overlap at top 50%). In Study 2, overlap was *worse than random*: only **6%** of top-10% RISK fell in top-10% LIFT (and **40%** at the 50th percentile, consistent with a negative correlation `≈ -0.2`).
2. **Large incremental churn reduction from LIFT vs. RISK targeting:** At the 40% targeting cutoff, RISK targeting reduced churn by only **1.9 pp** in Study 1 whereas LIFT targeting reduced churn by **6.0 pp** (a **+4.1 pp** advantage). In Study 2, RISK targeting *increased* churn by **4.4 pp** (`ICR40% = -0.044`), whereas LIFT targeting reduced churn by **4.3 pp**—an **8.7 percentage-point** swing.
3. **Proactive retention can backfire ("negative LIFT" / sleeping-dog effects):** In Study 1, treatment *increased* churn in several risk deciles (worst in `R3`: **11.9%** treatment vs. **9.1%** control, `+2.8 pp` harm). In Study 2, the *highest-risk* decile (`R10`) experienced the worst backfire (**82.7%** treatment vs. **79.4%** control churn, `+3.3 pp` harm), particularly among first-year members—confirming that outreach can break customer inertia or trigger latent cancellation decisions.
4. **Different observed drivers predict RISK vs. LIFT:** Usage-inactivity variables (e.g., `days no recharge`) strongly predicted churn RISK in Study 1 but were nearly flat across LIFT deciles; low-data users had *high RISK* yet *negative LIFT*. Thus, targeting solely on churn-risk drivers wastes ~50% of retention spend or actively destroys value.
5. **Extension to Value-LIFT (CLV) and silent/noncontractual churn:** Formulates `Value-LIFT = CLV(X, T=1) - CLV(X, T=0)` for multi-product revenue-generating industries like **financial services / retail banking**, where retention interventions can also shift consumption/share-of-wallet (`l_it`), and shows how to adapt `Y_i` to transaction-activity thresholds in noncontractual or multi-banked settings.

## Limitations & Caveats
- **Academic Rigor vs. Consulting/Vendor Bias:** Very high peer-reviewed academic rigor (*Journal of Marketing Research*), grounded in randomized controlled field experiments, nonparametric uplift trees, 1,000-split bootstrap validation, and explicit counterfactual causal notation—completely free of CX vendor bias.
- **Sector & horizon gap for retail banking:** Empirical trials are in Middle East wireless prepaid and North American annual memberships with a **30-day** (Study 1) or single annual renewal (Study 2) outcome window, NOT retail banking deposit accounts or 6–12 month closed-loop Detractor callbacks.
- **No attitudinal survey/NPS covariates or competitor rate shocks:** The tested covariates `X_i` are behavioral CRM/usage logs rather than NPS/CSAT scores or exogenous market interest-rate spreads; Ascarza explicitly notes the method does not isolate competitor poaching offers from intrinsic treatment sensitivity.

## Relevance to Retail Banking & Practical Application
- **Direct critique of naive Detractor callback rules:** Warns banks not to assume that every 0–6 Detractor or highest-churn-propensity depositor will respond positively to a retention callback or promotional rate offer—some segments are unpersuadable ("lost causes") or "sleeping dogs" prompted to close dormant/secondary accounts upon contact.
- **Blueprints for `experiments/`:** Directly motivates testing uplift forests / causal forests (`econml`, `causalml`, or R `uplift`) vs. standard churn-risk LASSO/XGBoost classifiers on synthetic or randomized banking retention pilots, optimizing `Value-LIFT` (deposit retention + cross-sell margin net of callback/rate cost).

## Linked Topics
- [[topics/cx-to-business-outcomes-banking]]
- [[topics/nps-methodology-and-critiques]]
