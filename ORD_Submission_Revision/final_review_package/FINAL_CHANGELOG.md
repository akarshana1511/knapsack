# Authoritative Final Changelog: Manuscript Corrections and Enhancements

**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Date:** November 14, 2026  
**Auditor:** Senior Academic Research Auditor & LaTeX Typesetting Specialist

---

## 1. Summary of Scope & Strict Ground Rules

In strict compliance with supervisor instructions:
1. **Zero Fabrication:** No experimental data was fabricated, manipulated, or altered to fit preconceived hypotheses.
2. **Authoritative Provenance:** All numbers are grounded in certified experimental artifacts from the 16,000-instance Zenodo benchmark (`DOI: 10.5281/zenodo.21976185`).
3. **No Resubmission / External Contact:** The review remains strictly internal for supervisor sign-off.
4. **Preserved Authorship & Affiliation:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi, PSG College of Technology, Coimbatore, Tamil Nadu, India.

---

## 2. Itemized Changelog by Domain

### 2.1 Front Matter & ORD Journal Guidelines
- **Keywords Reduction:** Reduced from 7 down to exactly 5 keywords:
  *0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification*.
- **Abstract Refinement:** Revised to exactly 147 words (meeting the ~150-word ORD requirement).
- **Page Layout:** Fully rebuilt into a complete, balanced 10-page scientific journal manuscript (avoiding condensed 4-page executive summaries).

---

### 2.2 Mathematical Formulations & Derivations
- **Raw Fold $R^2$ Reconciliation (Section 8.1):**
  - Added formal mathematical derivation explaining why fold $R^2$ plunges to $-738,287$ on `greedy_trap`: target variance denominator $SS_{\text{tot}} = 1,600 \times 0.003128 = 5.0022$ approaches zero, while out-of-distribution residuals $|e| \approx 48.0\%$ yield $SS_{\text{res}} = 3,693,057$, producing an astronomical negative ratio ($SS_{\text{res}}/SS_{\text{tot}} = 738,288$).
  - Clarified that Table 3 reports the arithmetic average of the 10 fold $R^2$ values ($-73,927$ for Random Forest and $-78,346$ for HistGradientBoosting).
  - Contrasted fold $R^2$ with Pooled $R^2$ ($-1.4178$), which evaluates all 16,000 predictions against global benchmark variance ($SS_{\text{tot}} = 3,545,752$).
- **Zero-Optimum Convention (Section 3):**
  - Explicitly documented instance `KB000838` ($n = 10, C = 260$, `small_capacity`), where $C < \min_i w_i \implies \text{OPT} = G_d = 0$.
  - Certified absolute regret as $\$0$ and defined percentage optimality gap conventionally as $0.00\%$.
  - Reported sensitivity audit: excluding `KB000838` ($N = 15,999$) alters global mean gap by only $0.000341\ \text{pp}$ ($< 0.00035\ \text{pp}$).

---

### 2.3 Scientific Terminology & Conceptual Corrections
- **Heuristic Classification (Section 15 & 16):**
  - Replaced incorrect phrase "orthogonal polynomial heuristics" with "complementary greedy heuristics (density-, profit-, and weight-ordered greedy heuristics)".
- **Outlier Check Classification (Section 12 & Algorithm 1):**
  - Clarified that coordinate-wise extrema $[L_j, U_j]$ constitute a feature-range bounding-box check, explicitly stating it is not a multidimensional convex hull.
- **Risk Score Renaming (Section 12 & Algorithm 1):**
  - Renamed "upper confidence bound" ($UCB_2$) to "heuristic risk score" ($R_2(I) = \hat{\mu} + 2\hat{\sigma}$) to avoid implying that uncalibrated inter-tree dispersion represents a mathematically rigorous 95% confidence interval.
- **Acceptance State Renaming (Section 12 & Algorithm 1):**
  - Renamed "certified heuristic acceptance" to "greedy acceptance under policy".

---

### 2.4 Numerical Reconciliations & Table Updates
- **Feature Ablation Improvements (Table 5 & Section 10):**
  - Verified and reported exact absolute differences in percentage points (pp) alongside relative percentages:
    - `small_capacity`: $49.3169\% \to 34.8154\%$ ($+14.5015\ \text{pp}$ absolute reduction, $-29.40\%$ relative).
    - `greedy_trap`: $47.9918\% \to 43.1477\%$ ($+4.8441\ \text{pp}$ absolute reduction, $-10.10\%$ relative).
    - Pooled Benchmark: $11.9871\% \to 10.0274\%$ ($+1.9597\ \text{pp}$ absolute reduction, $-16.35\%$ relative).
    - Maximum deterioration on any neutral family: $-0.0741\ \text{pp}$ on `subset_sum` ($< 0.08\ \text{pp}$).
  - Exact two-sided Wilcoxon signed-rank test on 10 fixed families: $W = 17.0, p = 0.3223, r_{\text{rb}} = +0.3818$, median paired difference $= +0.0331\ \text{pp}$.
- **Uncertainty Calibration Status (Table 6 & Section 11):**
  - Replaced "Coverage Deficit" header with "Calibration Status", explicitly labeling undercoverage and overcoverage (+4.44 pp on `strongly_correlated`).
  - Reported ROC-AUC as `Undefined*` on `greedy_trap` and `small_capacity` because 100% of held-out test instances have residuals $> 2.0\%$ (single class).
  - Documented exactly 2,809 false certainty cases ($|e| > 5.0\%$ and $\hat{\sigma} \le 1.0\%$).
- **Selection Policy Performance & Routing F1 (Table 8 & Section 14.1):**
  - Documented full binary classification confusion matrix at $\tau = 1.0\%$: $\text{TP} = 2,900, \text{FP} = 5,246, \text{FN} = 192\ (1.20\%\ \text{violations}), \text{TN} = 7,662$.
  - Reported Safety Routing F1 $= 0.5161$ (intercepting 93.79% of all violations) alongside exploratory balanced classification F1 $= 0.6721$.
  - Reconciled why Reliability-Gated has $5.84\%$ maximum regret despite only $1.20\%$ violations: violation rate measures the overall escape frequency (192 out of 16,000 instances), while max regret is the single worst-case individual escape (`KB002585`, $n=30$, `small_capacity`).
- **Tri-Heuristic Portfolio Gaps (Section 15):**
  - Confirmed benchmark-wide maximum portfolio gap is $16.6356\% \approx 16.64\%$ (`KB000888`, $n=10$, `small_capacity`).
  - Confirmed `subset_sum` portfolio maximum gap is $11.6362\% \approx 11.64\%$ (family mean $0.1588\% \approx 0.16\%$).
  - Confirmed single-greedy `subset_sum` maximum gap is $41.7867\% \approx 41.79\%$.
  - Explicitly stated worst-case limitations: 901 instances (5.63%) exceed $\tau = 1.0\%$.

---

### 2.5 LaTeX & Figure Visual Formatting
- **Visual Overlap Resolutions:**
  - Expanded Table 4 column widths and set explicit left alignment with padding, eliminating all collision between `Tree Std` and `Primary Physical Failure Mechanism`.
  - Adjusted bounding boxes for Tables 1, 2, 3, 5, 6, 7, and 8, ensuring clean margins between captions and table headers.
  - Removed duplicate title on Page 6 for Figure 4.
- **Figure Embeddings:**
  - Embedded all six authoritative figures in their dedicated sections:
    - Page 2: Figure 1 (`fig1_gap_distribution.png`)
    - Page 4: Figure 2 (`fig2_in_vs_out_mae.png`)
    - Page 5: Figure 3 (`fig3_lofo_mae_by_family.png`)
    - Page 6: Figure 4 (`fig4_uncertainty_vs_residuals.png`)
    - Page 8: Figure 5 (`fig5_decision_support_tradeoff.png`)
    - Page 9: Figure 6 (`fig6_portfolio_vs_single_greedy.png`)
- **EPS Files:** Verified all six corresponding EPS vector files in `figures/eps/`.
