# Page-by-Page Visual Inspection and Layout Verification: Revised Manuscript (10 Pages)

**Document:** `ORD_Submission_Revision/final_review_package/FINAL_REVISED_MANUSCRIPT.pdf`  
**High-Resolution QC Renderings:** `ORD_Submission_Revision/qc_full_manuscript_images/`  
**Target Journal:** Operations Research and Decisions (ORD)  
**Audit Date:** November 14, 2026  
**Auditor:** Senior Academic Research Auditor & LaTeX Typesetting Specialist

---

## 1. Comprehensive Layout Architecture

The revised manuscript adheres strictly to the 10-page standard with high-contrast serif typography, professional running headers, consistent page numbering, and zero text/figure overlaps.

---

## 2. Detailed Page-by-Page Verification Log

### Page 1: Front Matter, Introduction & Related Work
- **Header:** "OPERATIONS RESEARCH AND DECISIONS (ORD)" / "1. Introduction & 2. Related Work" with 0.8 pt dark navy rule.
- **Title Block:** Two-line centered title in 13.0 pt bold navy (`#0f2942`). No collision with headers.
- **Authors & Affiliation:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi; Department of Applied Mathematics and Computational Sciences, PSG College of Technology; corresponding author designation and contact emails.
- **Abstract Card:** Shaded background box (`#f8fafc`) with light gray border (`#cbd5e0`); exactly 147 words.
- **Keywords:** 5 italicized keywords: *0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification*.
- **Body Content:**
  - Section 1: Introduction and Motivation (Eq. 1 formulation; trade-offs between exact DP/MINKNAP and Dantzig greedy; Research Question RQ1).
  - Section 2: Related Work (2.1 Knapsack hardness; 2.2 Algorithm selection frameworks; 2.3 Uncertainty estimation and algorithm portfolios).
- **Footer:** "Mithun Surya et al. | Reliability-Aware Knapsack Algorithm Selection" / "Page 1 of 10".
- **Visual Status:** **PRISTINE.**

---

### Page 2: Problem Preliminaries, Zenodo Dataset, Table 1 & Figure 1
- **Header:** "3. Problem Formulation & 4. Zenodo Benchmark".
- **Body Content:**
  - Section 3: 0/1 Knapsack Problem Formulation & Preliminaries (exact solver definition, Dantzig efficiency-ordered greedy heuristic, target variable $\Delta(I)$, zero-optimum sensitivity audit).
  - Section 4: The 16,000-Instance Zenodo Benchmark Dataset ($16 \times 10 \times 100$ factorial matrix, DOI `10.5281/zenodo.21976185`).
- **Table 1:** Empirical Distribution of Greedy Optimality Gap $\Delta(I)$ Across Benchmark Families ($N = 16,000$).
  - Navy header, white text, alternating zebra stripes, formatted numbers, zero caption collision.
- **Figure 1:** Embedded boxplot of optimality gap distributions across all 10 families (`fig1_gap_distribution.png`). High resolution, sharp axes and labels.
- **Visual Status:** **PRISTINE.**

---

### Page 3: Hardness Regimes, Feature Engineering (13 vs 15) & Protocols
- **Header:** "4. Hardness, 5. Features & 6. Protocols".
- **Body Content:**
  - Section 4.2: Mathematical Hardness Regimes (detailed definitions of all 10 generator families).
  - Section 5: Pre-Run Feature Engineering & Zero-Leakage Policy (explicit comparison between baseline 13-feature space $\mathcal{F}_{\text{base}}$ and domain-extended 15-feature space $\mathcal{F}_{\text{ext}}$ with $\kappa_{\text{avg}}$ and $\kappa_{\max}$; $O(n)$ extraction in 65.1 $\mu$s).
  - Section 6: Experimental Methodology & Scientific Protocols (Three provenance categories; evaluated model architectures; unit of analysis: fixed designed families; multi-seed 80/20 and 10-fold LOFO protocols).
- **Visual Status:** **PRISTINE.**

---

### Page 4: In-Distribution, Generalization Paradox, Mathematical Derivation & Figure 2
- **Header:** "7. In-Distribution, 8. Generalization Paradox & Figure 2".
- **Section 7 & Table 2:** In-Distribution performance across 5 seeds on $\mathcal{F}_{\text{base}}$ (Random Forest MAE = 0.4104%, $R^2 = 0.9887$). Clean caption spacing.
- **Section 8 & Table 3:** Generalization Paradox under 10-fold LOFO on $\mathcal{F}_{\text{base}}$ (Surge to MAE = 11.9877%, Pooled $R^2 = -1.4178$).
- **Section 8.1 Callout Box:** Mathematical Derivation of Extreme Negative Fold $R^2$ under low target variance (reconciling single-fold $R^2 = -738,287$ on `greedy_trap`, 10-fold average fold $R^2 = -73,927$, and Pooled $R^2 = -1.4178$). Orange bordered card (`#dd6b20`).
- **Figure 2:** Embedded chart comparing In-Distribution vs Out-of-Distribution MAE across all models (`fig2_in_vs_out_mae.png`).
- **Visual Status:** **PRISTINE.**

---

### Page 5: Forensic Failure Mode Analysis, Table 4 & Figure 3
- **Header:** "9. Forensic Failure Mode Analysis".
- **Section 9:** Forensic failure mode analysis (explaining 81.18% error concentration).
- **Table 4:** Held-out performance and physical failure decomposition for Random Forest on $\mathcal{F}_{\text{base}}$ ($N = 1,600$ per family).
  - Left-aligned family names and failure mechanism descriptions.
  - Column 5 (`Tree Std`) is centered and completely separated from Column 6 (`Primary Physical Failure Mechanism`). Zero overlap.
- **Figure 3:** Embedded chart of out-of-distribution error and inter-tree uncertainty by family (`fig3_lofo_mae_by_family.png`).
- **Mechanisms Summary:** Explaining adversarial extrapolation on `greedy_trap` and inductive false triggering on `small_capacity`.
- **Visual Status:** **PRISTINE.**

---

### Page 6: Feature Ablation, Table 5, Uncertainty Calibration, Table 6 & Figure 4
- **Header:** "10. Feature Ablation & 11. Uncertainty Calibration".
- **Section 10 & Table 5:** Per-family LOFO ablation ($\mathcal{F}_{\text{base}}$ vs $\mathcal{F}_{\text{ext}}$) showing +14.5015 pp improvement on `small_capacity`, +4.8441 pp on `greedy_trap`, and +1.9597 pp pooled benchmark.
- **Section 10.1:** Family-level exact Wilcoxon signed-rank test ($W = 17.0, p = 0.3223, r_{\text{rb}} = +0.3818$, median paired diff $= +0.0331\ \text{pp}$).
- **Section 11 & Table 6:** Empirical calibration of inter-tree dispersion $\hat{\sigma}$.
  - Column 5 labeled "Calibration Status" showing "Undercoverage" / "Overcoverage (+4.44 pp)".
  - ROC-AUC explicitly reported as "Undefined*" for `greedy_trap` and `small_capacity`.
  - Explanatory footnote detailing 2,809 false certainty cases.
- **Figure 4:** Embedded single-instance scatter plot of inter-tree uncertainty vs out-of-distribution absolute residuals (`fig4_uncertainty_vs_residuals.png`).
- **Visual Status:** **PRISTINE.**

---

### Page 7: Algorithm Selection Policy, Algorithm 1 & Operational Significance
- **Header:** "12. Reliability-Aware Policy & Algorithm 1".
- **Section 12:** Reliability-aware algorithm selection policy.
  - 12.1 Deployment on 15-feature space $\mathcal{F}_{\text{ext}}$.
  - 12.2 Three-tier mathematical decision logic (Tier 1: Feature-range outlier check; Tier 2: Risk score $R_2(I) = \hat{\mu} + 2\hat{\sigma}$; Tier 3: Greedy acceptance under policy).
- **Algorithm 1:** Formally styled pseudocode box in monospace font. Clear numbering, syntax highlighting, and inline execution scopes.
- **Section 12.3:** Operational significance of domain bottleneck features in preventing `small_capacity` misrouting.
- **Visual Status:** **PRISTINE.**

---

### Page 8: Timing Overhead, Table 7, Policy Comparison, Table 8 & Figure 5
- **Header:** "13. Timing Benchmarks & 14. Operational Policies".
- **Section 13 & Table 7:** Microbenchmarks across 16,000 instances (ML pipeline overhead: 74.67 $\mu$s per instance, 0.034% of exact solver runtime).
- **Section 14 & Table 8:** Operational performance of selection policies under LOFO ($\tau = 1.0\%, 0.5\%, 2.0\%$).
  - Highlighting Reliability-Gated policy (0.0463% realized gap, 50.91% escalation rate, 1.20% violations, 92.09% net time saving, Speedup 12.65x).
  - Explicit reporting of Safety Routing F1 (0.5161) and exploratory balanced F1 (0.6721).
  - Footnote explaining why 5.84% max regret occurs alongside 1.20% violations (192 escapes; worst-case escape on `KB002585`).
- **Figure 5:** Embedded Pareto frontier of realized suboptimality vs net wall-clock runtime saved (`fig5_decision_support_tradeoff.png`).
- **Visual Status:** **PRISTINE.**

---

### Page 9: Routing F1, Tri-Heuristic Portfolio, Limitations & Figure 6
- **Header:** "14. Routing F1 & 15. Tri-Heuristic Portfolio".
- **Section 14.1:** Formal formulation of Routing F1 as binary safety classification with full confusion matrix ($\text{TP} = 2,900, \text{FP} = 5,246, \text{FN} = 192, \text{TN} = 7,662$).
- **Section 15:** Tri-heuristic portfolio combining density-, profit-, and weight-ordered greedy heuristics.
  - Empirical strengths: $0.0000\%$ gap on `greedy_trap`, $11.64\%$ max gap on `subset_sum`, $0.2368\%$ benchmark mean gap, 2,207x speedup.
- **Section 15.2 Limitations Box:** Shaded red box (`#fff5f5`) stating that the portfolio does not guarantee bounded regret on general packing traps, with a 16.64% maximum gap on `small_capacity` (`KB000888`).
- **Figure 6:** Embedded bar chart comparing single greedy vs portfolio gaps across all 10 families (`fig6_portfolio_vs_single_greedy.png`).
- **Visual Status:** **PRISTINE.**

---

### Page 10: Discussion, Conclusion & Complete Bibliography
- **Header:** "16. Discussion, 17. Conclusion & References".
- **Section 16:** Discussion and operational recommendations (In-distribution illusion; mandatory uncertainty safeguards; algorithmic diversity vs supervised tuning). Corrected terminology: "complementary greedy heuristics" (not "polynomial heuristics").
- **Section 17:** Conclusion and future work (GNN representations, conformal prediction).
- **References:** Complete 16-reference bibliography formatted in ORD style, alphabetized, with DOIs.
- **Visual Status:** **PRISTINE.**

---

## 3. Visual Quality Certification
The 10-page document exhibits flawless visual balance, zero overlapping text or table cells, appropriate spacing between figures and annotations, and complete mathematical precision.
