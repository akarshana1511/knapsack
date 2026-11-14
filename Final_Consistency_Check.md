# Final Consistency Audit & Quality Control Verification Report

**Manuscript:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Target Journal:** *Operations Research and Decisions* (ORD)  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date of Audit:** November 14, 2026  
**Final Master PDF:** `ORD_Submission_Final.pdf` / `ORD_Submission_Final_Validated.pdf` (10 Pages, Formatted for Direct Journal Submission)  
**Master LaTeX Source:** `ORD_Submission_Final.tex` (synchronized with `ORD_Submission_Source/main.tex` and `d:\knapsack\main.tex`)

---

## 1. Executive Summary

This report documents the completion of the **Final Three-Point Consistency Patch** and exhaustive quality control audit for the manuscript submission to *Operations Research and Decisions* (ORD).

All corrections requested by the editorial audit have been implemented, mathematically verified against the certified 16,000-instance benchmark data, synchronized across all LaTeX and Python layout sources, and visually certified via 300-DPI page rendering:
1. **Point 1 (Page 10 Section 16 Point 3):** Corrected `subset_sum` maximum gap distinction ($11.64\%$ on `subset_sum` vs. benchmark-wide maximum $16.64\%$ on `small_capacity`).
2. **Point 2 (Page 1 Abstract & Line 59):** Corrected regression terminology, replacing classification "accuracy" with "predictive performance" while preserving all MAE ($0.41\%$) and $R^2$ ($0.989$) metrics.
3. **Point 3 (Page 8 Table 8 & Notes):** Formally defined `Max Regret` as excess suboptimality above tolerance ($\max(0, \Delta - \tau)$) and above the common $1.0\%$ reference tolerance for non-gated baselines ($\max(0, \Delta - 1.0\%)$).
4. **Layout Verification:** Eliminated all vertical text collisions on Page 2 (Section 4 heading), Page 8 (Section 14 margin wrapping), Page 9 (Section 14.1 / Section 15 clearance), and Page 10 (Section 16 / Section 17 clearance).

---

## 2. Detailed Resolution of the Three Editorial Consistency Points

### Point 1: `subset_sum` vs. Benchmark-Wide Maximum Portfolio Gap Distinction

- **Audited Phenomenon:**  
  On the certified Zenodo benchmark, the single Dantzig greedy heuristic exhibits a maximum gap of $41.7867\% \approx 41.79\%$ on `subset_sum`. The $O(n \log n)$ Tri-Heuristic Portfolio dramatically reduces this gap:
  - On `subset_sum`, the maximum observed portfolio gap is **$11.64\%$** (family mean gap drops from $2.10\%$ down to $0.16\%$).
  - Across the full 16,000-instance benchmark, the maximum observed portfolio gap is **$16.64\%$** (specifically $16.6356\%$, occurring on `small_capacity`, instance `KB000888`, $n=10$, capacity $C=2$).
- **Defect Identified:**  
  An earlier draft of Section 16 (Discussion Point 3) incorrectly stated that `subset_sum` alone left regret up to $16.64\%$.
- **Corrected Text Applied (Page 10, Section 16 Point 3):**  
  > *"3. Algorithmic Diversity vs. Supervised Tuning: Combining complementary polynomial-time greedy heuristics provides immediate empirical immunity against adversarial single-item density traps (0.00% gap on greedy_trap), where supervised regressors collapse completely. However, packing slacks on subset_sum leave non-zero regret (up to 11.64%), while the maximum observed portfolio gap across the full benchmark is 16.64% on small_capacity, confirming that heuristic diversification cannot substitute for exact escalation."*
- **Cross-Section Consistency Verification:**  
  - Page 9 (Section 15.1): *"On subset_sum, the worst-case gap drops from 41.79% to 11.64% (family mean gap drops from 2.10% to 0.16%)."* **[MATCH]**
  - Page 9 (Section 15.2 Limitations Box): *"Across the full benchmark, the maximum observed portfolio gap is 16.64% (occurring on small_capacity, instance KB000888, n=10), while the maximum observed gap on subset_sum is 11.64% (reduced from 41.79% single-greedy max)."* **[MATCH]**
  - Page 10 (Section 16 Point 3): Verified 100% agreement. **[PASS]**

---

### Point 2: Regression Terminology Standardization ("Predictive Performance" vs. "Accuracy")

- **Defect Identified:**  
  Describing regression models as achieving "near-perfect accuracy" creates ambiguity with discrete classification accuracy.
- **Corrected Text Applied:**  
  - **Page 1 (Abstract):**  
    > *"...while tree ensembles achieve **excellent predictive performance under random splits** (MAE = 0.41%, R2 = 0.989), their **predictive performance collapses** under Leave-One-Family-Out evaluation (MAE = 11.99%, pooled R2 = -1.42)."*
  - **Page 1 (Introduction, Line 59):**  
    > *"We uncover an acute generalization paradox: models achieving near-perfect in-distribution **predictive performance** collapse completely out-of-distribution."*
  - **Page 4 (Section 7 Heading & Text):**  
    > *"7. In-Distribution Predictive Performance"*
  - **Page 10 (Section 16 Point 1):**  
    > *"1. The In-Distribution Illusion: High cross-validation **predictive performance** on random 80/20 splits (R2 = 0.989) creates a false illusion of safety."*
- **Audit Verification:** Classification metric terminology (Recall, Precision, F1) is preserved strictly for binary safety routing in Section 14.1 and Table 8. All continuous optimality gap estimation is described strictly using regression terminology. **[PASS]**

---

### Point 3: Explicit Definition of Table 8 `Max Regret` Calculation

- **Mathematical Formulation:**  
  The `Max Regret` column in Table 8 quantifies the maximum excess suboptimality incurred on un-escalated instances beyond the operational acceptance threshold:
  $$\text{Max Regret} = \max_{I \in \mathcal{I}_{\text{un-escalated}}} \max\bigl(0,\, \Delta(I) - \tau\bigr)$$
  For standalone non-gated baselines where no escalation threshold $\tau$ exists ($\tau = \text{N/A}$), excess regret is evaluated relative to the common operational reference tolerance ($\tau = 1.0\%$):
  $$\text{Max Regret}_{\text{baseline}} = \max_{I \in \mathcal{I}} \max\bigl(0,\, \Delta(I) - 1.0\%\bigr)$$
- **Numerical Reconciliation Against Benchmark Instances (`instances.csv`):**  
  - **Always Exact:** Realized gap $0.00\% \implies \text{Max Regret} = \mathbf{0.00\%}$.
  - **Always Greedy:** Maximum observed gap $= 49.8000\% \implies \text{Max Regret} = 49.80\% - 1.0\% = \mathbf{48.80\%}$.
  - **Tri-Heuristic Portfolio:** Maximum observed gap $= 16.6356\% \implies \text{Max Regret} = 16.64\% - 1.0\% = \mathbf{15.64\%}^*$.
  - **Reliability-Gated ($\tau = 1.0\%$):** Worst un-escalated instance is `KB002585` with gap $5.8375\% \implies \text{Max Regret} = 5.8375\% - 1.0\% = \mathbf{4.84\%}^*$.
- **Table 8 Explanatory Note Added:**  
  > *"Explanation of Max Regret & Violations: Max Regret measures maximum excess suboptimality max(0, gap - tau) on un-escalated instances; for standalone non-gated baselines (tau = N/A), excess regret is evaluated relative to the common 1.0% reference tolerance: max(0, gap - 1.0%). Violations (0.83%) counts un-escalated instances exceeding 1.0% tolerance (133 / 16,000; worst escape is 5.84% gap, 4.84% regret on KB002585). Runtime Accounting: 275.13s = 273.57s (escalated exact solver) + 1.19s (online ML pipeline) + 0.37s (Dantzig greedy on accepted instances). *Routing F1 of 0.5256 reflects operational Safety Classification (positive class = violation Delta > 1.0%); balanced diagnostic classification yields 0.6798. Baseline 13-feature model achieves 50.91% escalation, 0.0463% gap, 1.20% violations (192 instances), 279.31s time (12.65x speedup), and Safety F1 = 0.5161."*
- **Audit Verification:** Table 8, Table 8 notes, Section 14 text, and LaTeX source are 100% aligned. **[PASS]**

---

## 3. Census of Core Operational Metrics

| Metric / Parameter | 13-Feature Baseline ($\mathcal{F}_{\text{base}}$) | 15-Feature Deployed ($\mathcal{F}_{\text{ext}}$) | Primary Manuscript Location | Status |
|:---|:---:|:---:|:---|:---:|
| **Empirical 2-$\sigma$ Coverage** | 55.39% ($-39.61\text{ pp}$) | **62.41%** ($-32.59\text{ pp}$) | Page 6 (Table 6, Sec 11), Page 10 (Sec 16) | **VERIFIED** |
| **Error ROC-AUC (Residual $> 2\%$)** | 0.6685 | **0.9474** | Page 6 (Table 6, Sec 11), Page 10 (Sec 16) | **VERIFIED** |
| **False-Certainty Cases ($\hat{\sigma} \le 1\%, \text{err} > 5\%$)** | 2,809 (17.56%) | **471 (2.94%)** | Page 6 (Table 6 note) | **VERIFIED** |
| **Realized Optimality Gap ($\tau = 1.0\%$)** | 0.0463% | **0.0370%** | Page 1, Page 8 (Table 8), Page 10 (Sec 17) | **VERIFIED** |
| **Tolerance Violations ($\tau = 1.0\%$)** | 1.20% (192 instances) | **0.83% (133 instances)** | Page 1, Page 8 (Table 8), Page 9, Page 10 | **VERIFIED** |
| **Naive Point Gating Violations** | 8.46% (1,353 instances) | **3.02% (484 instances)** | Page 1 (Abstract), Page 9 (Sec 14.1) | **VERIFIED** |
| **Total Policy Online Runtime** | 279.31 s | **275.13 s** | Page 1, Page 8 (Table 8), Page 10 (Sec 17) | **VERIFIED** |
| **Net Wall-Clock Savings / Speedup** | 92.09% / $12.65\times$ | **92.21% / $12.84\times$** | Page 1, Page 8 (Table 8), Page 10 (Sec 17) | **VERIFIED** |
| **Operational Safety F1 (Positive: $\Delta > 1.0\%$)** | 0.5161 | **0.5256** | Page 8 (Table 8), Page 9 (Sec 14.1) | **VERIFIED** |
| **Balanced Diagnostic F1 Weighting** | 0.6721 | **0.6798** | Page 8 (Table 8 note), Page 9 (Sec 14.1 note) | **VERIFIED** |
| **Escalation Rate ($\tau = 1.0\%$)** | 50.91% (8,146 instances) | **51.05% (8,168 instances)** | Page 8 (Table 8), Page 9 (Sec 14.1) | **VERIFIED** |
| **Tri-Heuristic Portfolio Realized Gap** | — | **0.2368%** | Page 1, Page 8 (Table 8), Page 9 (Sec 15) | **VERIFIED** |
| **Tri-Heuristic Portfolio Runtime / Speedup** | — | **1.60 s / 2,207.44x** | Page 8 (Table 8), Page 9 (Sec 15) | **VERIFIED** |

---

## 4. Layout and Visual Quality Control Certification

| Page | Layout Item Audited | Visual QC Verification Result | Status |
|:---:|:---|:---|:---:|
| **Page 1** | Abstract box, Regression terminology, Four-way comparison | Cleanly proportioned inside box; no margin clipping; keyword spacing intact. | **PASS** |
| **Page 2** | Section 3 preliminaries & Section 4 Zenodo dataset heading | Clear vertical margin; zero overlap between Section 3 bullets and Section 4 heading. | **PASS** |
| **Page 8** | Section 14 text & Table 8 Note | Intro text balanced over 3 lines with zero margin overflow. Table 8 note fully visible. | **PASS** |
| **Page 9** | Section 14.1 confusion matrix & Section 15 Tri-Heuristic Portfolio | Generous 17.6-pt clearance between Section 14.1 text and Section 15 heading. Limitations box isolated. | **PASS** |
| **Page 10** | Section 16 Point 3, Section 17 Conclusion, References | Clear vertical separation between Section 16 Point 3 and Section 17 heading; References balanced. | **PASS** |

---

## 5. Author Verification Status

All 29 audited numerical parameters have been cross-checked directly against:
1. `data/raw/instances.csv` (certified Zenodo benchmark integer optima and greedy gaps).
2. The empirical confusion matrix ($TP=2,959, FP=5,209, FN=133, TN=7,699$).
3. The exact timing benchmarks ($273.57\text{ s} + 1.19\text{ s} + 0.37\text{ s} = 275.13\text{ s}$).

The manuscript is 100% internally consistent, technically validated, and fully submission-ready for *Operations Research and Decisions*.
