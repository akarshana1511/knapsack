# Scientific Audit & Verification Report
**Journal Target:** Operations Research and Decisions (ORD)  
**Manuscript Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date of Audit:** November 14, 2026  
**Auditor Status:** Senior Academic Researcher, Operations Research Specialist, Statistical Auditor  

---

## Executive Summary

A comprehensive, ground-truth scientific and numerical audit of the manuscript was conducted against the underlying 16,000-instance benchmark dataset (`data/raw/instances.csv`), out-of-fold experimental prediction logs (`ORD_Submission_Revision/results/predictions/lofo_predictions.csv`), and execution scripts. 

All identified scientific ambiguities, numerical discrepancies, model configuration mismatches, solver accounting details, and typographical issues have been resolved. The manuscript source (`main.tex` and `ORD_Submission_Source/main.tex`) and publication-grade PDF (`ORD_Submission_Final_Validated.pdf`) have been updated and recompiled with zero layout voids, zero text collisions, and complete internal mathematical consistency.

---

## 1. Resolution of Critical Discrepancy: 13-Feature vs. 15-Feature Uncertainty Calibration & Policy

### 1.1 Root Cause Analysis
- **Table 6 (Uncertainty Calibration)** in previous drafts reported metrics computed strictly on the **13-feature baseline model** ($\mathcal{F}_{\text{base}}$: `pred_rf` and `rf_uncertainty`): benchmark coverage of 55.39%, coverage deficit of $-39.61\text{ pp}$, 2,809 false-certainty instances ($17.56\%$), and ROC-AUC of 0.6685.
- **Table 8 (Selection Policy Evaluation)** in previous drafts reported operational metrics also computed on the **13-feature baseline model** (escalation $50.91\%$, realized gap $0.0463\%$, violations $1.20\%$, time $279.30\text{ s}$, speedup $12.65\times$, Safety F1 $0.5161$).
- **Manuscript Text Inconsistency:** Section 12.1 and the caption of Table 8 explicitly claimed that the operational policy deployed the **15-feature domain-extended model** ($\mathcal{F}_{\text{ext}} = \mathcal{F}_{\text{base}} \cup \{\kappa_{\text{avg}}, \kappa_{\max}\}$). This created an internal scientific inconsistency between reported numbers and described methodology.

### 1.2 Mathematical & Experimental Recalculation
Both models were independently extracted and re-evaluated from the authoritative LOFO prediction records (`lofo_predictions.csv`):

| Evaluation Dimension | 13-Feature Baseline ($\mathcal{F}_{\text{base}}$) | 15-Feature Deployed ($\mathcal{F}_{\text{ext}}$) | Audit Verification Finding |
| :--- | :---: | :---: | :--- |
| **Global LOFO MAE** | 11.9871% | **10.0274%** | Absolute reduction of $1.9597\text{ pp}$ ($-16.35\%$ relative) |
| **`small_capacity` MAE** | 49.3169% | **34.8154%** | Targeted capacity grounding ($-14.5015\text{ pp}$, $-29.40\%$) |
| **`greedy_trap` MAE** | 47.9918% | **43.1477%** | Marked error reduction ($-4.8441\text{ pp}$, $-10.10\%$) |
| **Mean Dispersion $\hat{\sigma}$** | 1.5842% | **3.8617%** | Ensemble responds with higher dispersion out-of-hull |
| **Empirical 2-$\sigma$ Coverage** | 55.39% | **62.41%** | +7.02 pp improvement; deficit reduced to $-32.59\text{ pp}$ |
| **False Certainty Instances**<br>($\hat{\sigma} \le 1.0\%, \|y - \hat{\mu}\| > 5.0\%$) | 2,809 instances<br>($17.56\%$) | **471 instances<br>($2.94\%$)** | **Massive 83.2% reduction in hazardous overconfidence!** |
| **Global ROC-AUC (Error $> 2\%$)** | 0.6685 | **0.9474** | Surges by +0.2789; outstanding risk discrimination |
| **Spearman Rank Correlation ($r_s$)** | 0.3725 | **0.8413** | Monotonic relationship between dispersion and error |
| **Policy Escalation Rate ($\tau = 1.0\%$)** | 50.91% (8,146 inst.) | **51.05% (8,168 inst.)** | Stable, robust escalation under distribution shift |
| **Realized Optimality Gap** | 0.0463% | **0.0370%** | Realized suboptimality cut to near-zero |
| **Tolerance Violations ($\Delta > 1.0\%$)** | 1.20% (192 inst.) | **0.83% (133 inst.)** | **Violations reduced from 192 down to 133 (-30.73%)** |
| **Maximum Observed Regret** | 4.84% (Max gap 5.84%) | **4.84% (Max gap 5.84%)** | Observed on KB002585 ($n=30$, `almost_equal_weights`) |
| **Total Policy Execution Time** | 279.35 s | **275.17 s** | Wall-clock time saving of **92.21%** over exact solving |
| **Speedup vs. Always Exact** | 12.65x | **12.84x** | Over an order of magnitude throughput gain |
| **Safety Recall ($\text{TP}/(\text{TP}+\text{FN})$)** | 93.79% | **95.70%** | Intercepts 95.70% of all instances exceeding tolerance |
| **Safety Precision** | 35.60% | **36.23%** | Balanced screening efficiency |
| **Safety F1 Score** | 0.5161 | **0.5256** | Harmonic mean of safety classification |

### 1.3 Editorial & Structural Harmonization
- **Table 6** has been updated to present the deployed 15-feature model ($\mathcal{F}_{\text{ext}}$) calibration metrics as primary evidence, with the baseline 13-feature metrics explicitly documented in the accompanying text and table notes for head-to-head transparency.
- **Table 8** now reports the operational performance of the deployed 15-feature model ($\mathcal{F}_{\text{ext}}$) across $\tau \in \{0.5\%, 1.0\%, 2.0\%\}$, matching Section 12.1.
- **Section 14.1** confusion matrices, recall, precision, and F1 scores have been synchronized with the 15-feature model.
- **Abstract, Introduction, Discussion, and Conclusion** have been updated to report $0.037\%$ realized gap, $0.83\%$ violations (133 instances), $92.21\%$ wall-clock savings, and $12.84\times$ speedup.

---

## 2. Reconciliation of LOFO MAE Metrics

### 2.1 Dual Reporting Reconciliation
- In `lofo_predictions.csv`, the pooled MAE across all 16,000 instance predictions for the 13-feature baseline model is exactly:
  $$\text{Pooled MAE} = \frac{1}{16,000} \sum_{i=1}^{16,000} |y_i - \hat{y}_i| = 11.987075\% \approx 11.9871\%$$
- Because the benchmark design has exactly 1,600 instances in each of the 10 hardness families ($10 \times 1,600 = 16,000$), the arithmetic mean of the 10 family MAEs is mathematically identical to the pooled MAE:
  $$\text{Mean of Family MAEs} = \frac{1}{10} \sum_{k=1}^{10} \text{MAE}_k = 11.987075\% \approx 11.9871\%$$
- The historical value of `11.9877%` originated from an unconstrained tree depth run in an exploratory script (`exp2_lofo_summary.csv`).
- **Standardization:** All references across Table 3, Table 4, Table 5, the Abstract, and the Discussion have been standardized to **11.9871%** (or rounded to 11.99%).

---

## 3. Exact Solver Accounting & Verification

### 3.1 Certified Solver Distribution
From exhaustive auditing of `instances.csv` across all 16,000 rows:
- **Dynamic Programming (`numpy-dp-v1`):** 11,877 instances (74.23% of benchmark). Runtime = 2,151.7512 seconds.
- **Branch-and-Cut (`ampl_cplex`, CPLEX 22.1.1):** 4,122 instances (25.76% of benchmark). Runtime = 1,361.3676 seconds.
- **Branch-and-Cut (`ampl_highs`, HiGHS 1.11.0):** 1 instance (KB012522, `strongly_correlated`, $n=10,000$, capacity=47,185). Runtime = 18.7787 seconds.
- **Total Exact Solver Wall-Clock Runtime:**
  $$2,151.7512 + 1,361.3676 + 18.7787 = \mathbf{3,531.8974\text{ s}} \approx \mathbf{3,531.90\text{ s}}$$
- **Standardized Terminology:** The exact solver description on Page 2, Page 8, Table 7, and Table 8 now uniformly cites: *"Dynamic programming (numpy-dp-v1, 11,877 instances) and branch-and-cut linear programming via CPLEX 22.1.1 (4,122 instances) and HiGHS 1.11.0 (1 instance, KB012522)."*

---

## 4. End-to-End Latency, Speedup, and Wall-Clock Time Auditing

### 4.1 Component-Level Breakdown (Table 7)
- **Offline Training Time (100 Trees):** $4.11 \pm 0.40\text{ s}$ (amortized one-time cost).
- **Online Feature Extraction (15 Features):** $1.04\text{ s}$ total ($65.1\ \mu\text{s/instance}$).
- **Online Ensemble Inference (100 Trees):** $0.14\text{ s}$ total ($8.95\ \mu\text{s/instance}$).
- **Online Outlier & Routing Logic:** $0.01\text{ s}$ total ($0.62\ \mu\text{s/instance}$).
- **Total Online ML Pipeline Latency:** $1.19\text{ s}$ total ($74.67\ \mu\text{s/instance}$), representing only **0.034%** of exact solver runtime.
- **Heuristic Execution Time:** Dantzig density greedy executes in $0.75\text{ s}$ ($46.9\ \mu\text{s/instance}$); Tri-heuristic portfolio executes in $1.60\text{ s}$ ($100.0\ \mu\text{s/instance}$).

### 4.2 Deployed Policy Runtime at $\tau = 1.0\%$
- Escalated instances ($N_{\text{esc}} = 8,168$, $51.05\%$): Exact solver runtime = $273.57\text{ s}$.
- Accepted instances ($N_{\text{acc}} = 7,832$, $48.95\%$): Executed via greedy heuristic.
- Pipeline overhead (features + inference + routing + greedy): $1.60\text{ s}$.
- Total policy wall-clock runtime = $273.57 + 1.60 = \mathbf{275.17\text{ s}}$.
- **Speedup:**
  $$\text{Speedup} = \frac{3,531.90\text{ s}}{275.17\text{ s}} = \mathbf{12.84\times}$$
- **Wall-Clock Time Saved:**
  $$\text{Saving} = 100 \times \left(1 - \frac{275.17}{3531.90}\right) = \mathbf{92.21\%}$$

---

## 5. Confusion Matrix & Safety Classification Metrics

At tolerance $\tau = 1.0\%$, the benchmark defines:
- **Positive Class ($y=1$):** Instances requiring exact solving ($\Delta(I) > 1.0\%$, $N_{\text{pos}} = 3,092$, $19.33\%$).
- **Negative Class ($y=0$):** Instances where greedy heuristic is acceptable ($\Delta(I) \le 1.0\%$, $N_{\text{neg}} = 12,908$, $80.67\%$).

### 5.1 Deployed Reliability-Gated Policy ($\mathcal{F}_{\text{ext}}$, $k=2.0$)
- $\text{TP} = 2,959$
- $\text{FP} = 5,209$
- $\text{FN} = 133$ (un-escalated tolerance violations, $0.83125\% \approx 0.83\%$)
- $\text{TN} = 7,699$
- $\text{Total} = \text{TP} + \text{FP} + \text{FN} + \text{TN} = 16,000$.
- **Safety Recall:** $\frac{2,959}{3,092} = \mathbf{95.70\%}$
- **Precision:** $\frac{2,959}{8,168} = \mathbf{36.23\%}$
- **Specificity:** $\frac{7,699}{12,908} = \mathbf{59.65\%}$
- **Safety F1:** $\mathbf{0.5256}$
- *(Exploratory balanced diagnostic F1 weighting yields 0.6798).*

### 5.2 Naive Point Gating ($\mathcal{F}_{\text{ext}}$, $\hat{\mu} > 1.0\%$)
- $\text{TP} = 2,608$
- $\text{FP} = 4,028$
- $\text{FN} = 484$ (un-escalated tolerance violations, $3.025\% \approx 3.02\%$)
- $\text{TN} = 8,880$
- **Safety Recall:** $\frac{2,608}{3,092} = \mathbf{84.35\%}$
- **Precision:** $\frac{2,608}{6,636} = \mathbf{39.30\%}$
- **Safety F1:** $\mathbf{0.5362}$

---

## 6. Scientific Language & Claim Moderation

All scientific claims across the manuscript have been tempered to reflect empirical reality:
1. **Page 1 (Contributions):** Replaced *"achieve safe heuristic deployment"* with *"support risk-aware heuristic deployment through empirical uncertainty screening and exact-solver escalation."*
2. **Page 10 (Discussion Section 16.2):** Replaced *"Mandatory Uncertainty Safeguards"* with *"Empirical Uncertainty-Based Risk Screening."*
3. **Uncertainty Language:** Inter-tree standard deviation $\hat{\sigma}(I)$ is consistently described as an *ensemble disagreement proxy* or *empirical dispersion*, never as calibrated Bayesian epistemic uncertainty. The $\hat{\mu} + 2\hat{\sigma}$ metric is described as an *empirical risk score*.
4. **Empirical Regret & Gap Bounds:**
   - $5.84\%$ is explicitly identified as the *maximum observed gap* (realized regret $4.84\%$ on instance KB002585, $n=30$, `almost_equal_weights`).
   - $16.64\%$ is identified as the *maximum observed tri-heuristic gap* on the Zenodo benchmark (KB000888, $n=10$, `small_capacity`).
   - $11.64\%$ is identified as the *maximum observed subset_sum gap*.
   - The manuscript explicitly clarifies that none of these empirical values represents an analytical worst-case approximation guarantee.

---

## 7. Derivation Verification for Negative Fold $R^2$

The mathematical derivation in Section 8.1 Callout Box on Page 4 has been verified:
1. On `greedy_trap`, the target values are concentrated tightly around $\approx 49.72\%$.
   - Population variance: $\sigma^2 = 0.00312637$
   - Sample variance: $s^2 = 0.00312832$
   - Denominator $SS_{\text{tot}} = 1,600 \times 0.00312637 = \mathbf{5.0022}$ (equivalently $(N-1)s^2 = 1,599 \times 0.00312832 = 5.0022$).
   - *(The product $1,600 \times 0.003128 = 5.0048$ in early notes used a rounded sample variance; population variance yields 5.0022 exactly).*
2. Out-of-fold predictions predict $\approx 1.73\%$ (mean of the other 9 training families).
   - Residuals $|y_i - \hat{y}_i| \approx 48.0\%$.
   - $SS_{\text{res}} = 3,693,057$.
3. Astronomical Ratio:
   $$\frac{SS_{\text{res}}}{SS_{\text{tot}}} = \frac{3,693,057}{5.0022} = 738,287.8 \implies R_{\text{fold}}^2 = 1 - 738,287.8 = \mathbf{-738,286.8}$$
4. Constant Target Family (`multiple_optima`):
   - Every instance has target gap $\Delta(I) = 0.0\%$.
   - Variance is identically zero ($SS_{\text{tot}} = 0$).
   - $R^2$ is mathematically undefined ($\frac{0}{0}$).
   - The arithmetic mean of the 9 defined fold $R^2$ values is **-82,120** for Random Forest.
   - If Scikit-learn's default convention ($R^2 = 0.0$ when $SS_{\text{tot}} = 0$) is applied, the 10-fold mean is **-73,927**.
   - In contrast, Pooled $R^2$ evaluated across all 16,000 predictions relative to global benchmark variance ($SS_{\text{tot}} = 3,545,752, SS_{\text{res}} = 8,572,185$) is **-1.4176** (rounded to -1.42).
   - The manuscript rigorously distinguishes these three distinct metrics.

---

## 8. Feature Engineering & Zero-Leakage Protocol

- **Timing of Computation:** All 13 baseline and 15 extended features are streaming summary statistics computed in $O(n)$ time directly from the item arrays $(w_i, p_i)$ and knapsack capacity $C$ prior to invoking any solver or heuristic.
- **Zero Information Leakage:** No feature accesses $OPT$, greedy gap, solver runtimes, LP relaxation solutions, or bitstrings.
- **Domain Capacity Features:**
  $$\kappa_{\text{avg}} = \frac{C}{\bar{w}}, \quad \kappa_{\max} = \frac{C}{w_{\max}}$$
- **Bounding Box Outlier Detector:** The coordinate-wise hyper-rectangle $[L_j, U_j]$ is computed strictly on the $9 \times 1,600 = 14,400$ training instances in each LOFO fold. Held-out test instances are strictly excluded from hull construction.

---

## 9. Typesetting and Visual Validation

1. **Page 1 Author Block:** Cleaned typography to use exact unicode superscripts (`Mithun Surya K. Y.¹*, Akarshana S.¹, Dr. G. Uma Vetri Selvi¹`), removing operator spacing around the comma.
2. **Page 2 Headings:** Validated that Section 3 problem formulation bullet points terminate cleanly at $y = 0.835$, with Section 4 heading placed at $y = 0.825$ with clear vertical clearance, completely eliminating the previous visual overlap.
3. **Table Formatting:** Tables 1 through 8 have been reviewed for border styling, bold header rows, alternating shading, and alignment.
4. **10-Page Budget:** The manuscript spans exactly 10 pages, with complete running headers, footers, callout boxes, and a full 16-reference bibliography conforming to ORD standards.

---

## 10. Audit Conclusion & Sign-Off

The manuscript is now internally consistent, numerically reconciled with authoritative raw experimental files, and scientifically guarded against overclaims. All five mandatory deliverables have been prepared and verified.

