---
title: "Prediction of Customer Transactional Net Promoter Score (tNPS) Using Machine Learning: A Telecommunication Company Case Study"
type: paper
status: active
created: 2026-11-29
updated: 2026-11-29
published_date: 2022-12-26
authors: ["Rathimala Kannan", "Chee Yoong Yan", "Kannan Ramakrishnan", "Dedy Rahman Wijaya"]
venue: "International Conference on Technology and Innovation Management (ICTIM 2022), Atlantis Press (DOI: 10.2991/978-94-6463-080-0_14)"
source_url: "https://www.atlantis-press.com/article/125980111"
raw_file: "raw/pdfs/2026-11-29-kannan-2022-predicting-tnps-ml.md"
tags: [predictive-nps, tnps, machine-learning, non-response-bias, telemetry, class-imbalance]
---

# Prediction of Customer Transactional Net Promoter Score (tNPS) Using Machine Learning: A Telecommunication Company Case Study

## One-Paragraph Executive Takeaway
Kannan et al. (2022) build a CRISP-DM machine learning pipeline to predict transactional Net Promoter Score (tNPS) from service-request operational telemetry for the vast majority of customers who ignore post-interaction SMS surveys—in their production dataset, **only 7,707 of 287,729 service requests (2.6%)** yielded a survey response. While five classifiers predict the majority "High tNPS" (Promoter 9–10) class with **0.856–0.876 F-measure** (led by Multilayer Perceptron at 0.876 F-measure and 0.783 accuracy), **minority "Low tNPS" (0–8) F-measure collapses to 0.043–0.213** across every model due to severe class imbalance (~75% Promoters among respondents), providing crucial empirical evidence on both the promise and pitfall of Predictive NPS pipelines.

## Study Design & Data
- **Sample / Industry:** Production service-request and SMS-triggered tNPS logs from a Malaysian telecommunications provider (segments: 85% consumer, 14% SME, 1% enterprise; 99.99% phone complaints [7,704] vs. 1 social media).
- **Timeframe:** April 2021 (1-month production snapshot; 287,729 total service requests, 10,715 raw tNPS rows, reduced to 7,707 valid merged rows after cleaning/matching by `SR_Num`).
- **Methodology / Statistical Model:**
  - Followed CRISP-DM across 12 retained features: `Segment_Group`, `Type` (56% fault reports, 27% enquiries, 9% complaints, 6% customer request, 2% account maintenance), `Category`, `Sub_Category`, `Res_24Hrs` (resolution aging: most <=24h, 13% 24–48h, 14% >48h), `Source`, `Closed_Code` (technician/agent close codes), `State`, and tNPS target/comments (`Nes response`).
  - Formulated binary classification: **High tNPS (Promoters: 9–10)** vs. **Low tNPS (Passives + Detractors: 0–8)**.
  - Evaluated 5 algorithms across 6 train/test splits (50:50 to 90:10): Decision Tree (Gini / Gain Ratio), Random Forest, Gradient Boosted Tree, Multilayer Perceptron (MLP with Min-Max and Z-Score normalization), and Logistic Regression (SAG / IRLS).

## Key Claims & Quantitative Findings
1. **Extreme Non-Response Blind Spot (97.4% Missing):** Although the authors cite typical support-interaction NPS response rates of 15–20% from prior literature, their own production dataset received usable SMS URL responses for only **7,707 of 287,729 service requests (2.6%)**—meaning traditional survey-only tNPS missed **97.4%** of service interactions.
2. **Severe Respondent Skew Toward Promoters:** Among respondents, **48%** (3,711) gave 10 and **27%** gave 9 (~75% Promoters combined), with **16%** (1,235) Passive and **683** (~8.9%) Detractors; 55% (4,268) left no verbatim comment while 45% (3,437) added text comments.
3. **High-tNPS Performance vs. Low-tNPS Collapse (Table 7 Best Models):**
   - **Neural Network (MLP, 90:10, Z-Score):** High tNPS F-measure **0.876**, Accuracy **0.783**, Low tNPS F-measure **0.126**.
   - **Gradient Boosted Tree (90:10):** High tNPS F-measure **0.872**, Accuracy **0.780**, Low tNPS F-measure **0.213** (highest minority-class F-score).
   - **Random Forest (70:30, Info Gain Ratio):** High tNPS F-measure **0.870**, Accuracy **0.775**, Low tNPS F-measure **0.158**.
   - **Decision Tree (50:50, Gain Ratio):** High tNPS F-measure **0.856**, Accuracy **0.756**, Low tNPS F-measure **0.207**.
   - **Logistic Regression (85:15):** High tNPS F-measure **0.869**, Accuracy **0.769**, Low tNPS F-measure **0.043** (`NA` at 90:10).
4. **Comparison to Prior Work:** Authors report exceeding the 54% NPS prediction accuracy benchmark of Vélez et al. (2020), though the target framing differs (binary High vs. Low tNPS here).

## Limitations & Caveats
- **Severe Unmitigated Class Imbalance:** Because ~75% of labeled respondents were Promoters (9–10), optimizing accuracy/majority F-score produced models that effectively fail to recall unhappy customers (Low tNPS F-measure 0.043–0.213). The authors explicitly recognize this as a primary limitation requiring oversampling/undersampling (e.g., SMOTE or class-weighted loss) in future work.
- **Label Selection Bias (MNAR Extrapolation Risk):** Models are trained solely on the 2.6% who clicked an SMS link—mostly satisfied Promoters—without propensity weighting or Missing-Not-At-Random (MNAR) correction when scoring the silent 97.4%.
- **Potential Target Leakage / Feature & Reporting Ambiguities:** Table 1 lists `Nes response` (customer comment) and `Nes category` alongside operational ticket features, though Section 3.2 emphasizes operational service-request attributes; additionally, the paper contains minor text/OCR inconsistencies (e.g., total requests written as `28,7729`, reporting passive band as "scores 6 and 7" instead of 7–8, and writing `2976` for 27% of ~7,705 where $3{,}711 + 2{,}076 + 1{,}235 + 683 = 7{,}705$).
- **Telecom vs. Banking Domain Transfer:** Conducted on telecom fault/support tickets rather than retail banking, though service-request telemetry (`Type`, `Res_24Hrs`, `Closed_Code`, escalation source) maps directly onto banking contact-center and dispute workflows.

## Relevance to Retail Banking & Practical Application
- **Warning Against Naive "Accuracy" in Predictive NPS:** Banking teams building Predictive NPS on contact-center or app-telemetry logs must evaluate **Detractor recall / macro-F1 / PR-AUC** rather than headline accuracy or Promoter F1; otherwise a 78%-accuracy MLP model misses nearly all hidden detractors (`F1 = 0.126`).
- **Blueprint for `experiments/`:** Directly motivates Experiment 2—generating synthetic banking interaction telemetry (branch wait times, mobile error loops, FCR failures, fee disputes) with simulated MNAR non-response bias and testing SMOTE/class-weighted GBDT vs. calibrated probabilities for recovering true latent Detractor rates.

## Linked Topics
- [[topics/nps-methodology-and-critiques]]
- [[topics/verbatim-nlp-and-llm-coding]]
- [[topics/cx-to-business-outcomes-banking]]
