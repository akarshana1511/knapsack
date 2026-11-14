# ORD Pre-Submission Issues and Author Advisory Report

**Document Version:** 1.0.0  
**Date:** November 14, 2026  
**Target Manuscript:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Target Journal:** *Operations Research and Decisions* (ORD)  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India  
**Certified Benchmark:** 16,000-instance knapsack dataset (DOI: 10.5281/zenodo.21976185)

---

## Executive Summary

In accordance with strict scientific auditing standards, this document records all unresolved scientific, numerical, citation, statistical, and journal-compliance considerations identified during the editorial and typesetting refinement pass. 

**None of these issues were silently modified or suppressed.** Each item is documented below with its exact empirical provenance, mathematical explanation, and specific recommendation for author sign-off prior to journal submission.

---

## 1. Discrepancy Audits and Aggregation Levels

### Issue 1.1: Single-Greedy Maximum Regret ($41.79\%$ vs. $49.80\%$)
- **Context:** Previous drafts and reviewer notes cited both $41.79\%$ and $49.80\%$ as maximum regret values for the Dantzig single-greedy heuristic ($G_d$).
- **Forensic Audit:**
  - In Table 1 (Family Distribution), the maximum optimality gap on the `subset_sum` family is **$41.7867\%$** (instance `KB000838` audit confirms sensitivity invariance).
  - In Table 1, the maximum optimality gap on the `greedy_trap` family is **$49.8000\%$** (instance `KB000800`, $n=10$, actual gap $49.8000\%$).
  - In Table 8 (Operational Policy Comparison), the "Always Greedy" policy incurs a benchmark-wide maximum regret of **$49.80\%$**, because the single greedy heuristic is evaluated across all 16,000 instances, encountering the adversarial `greedy_trap` instances.
  - On `subset_sum` specifically, single greedy regret reaches $41.79\%$.
- **Advisory for Authors:** Confirm that whenever $41.79\%$ is cited, the text explicitly specifies *"within the subset_sum family"*, and whenever $49.80\%$ is cited, it specifies *"benchmark-wide maximum regret across all 16,000 instances"*. This distinction is now strictly maintained in the manuscript text and Table 8 footnotes.

---

### Issue 1.2: Tri-Heuristic Maximum Regret ($11.64\%$ vs. $16.64\%$)
- **Context:** The tri-heuristic portfolio ($G_{\text{portfolio}} = \max\{G_d, G_p, G_w\}$) exhibits different maximum regret figures in the literature notes.
- **Forensic Audit:**
  - Within the `subset_sum` family, the tri-heuristic portfolio reduces maximum regret from $41.7867\%$ down to **$11.6362\%$** (an absolute reduction of $30.15\text{ pp}$).
  - However, across the entire 16,000-instance benchmark, the portfolio's single worst-case regret is **$16.6412\%$**, occurring on the `small_capacity` family (instance `KB000888`, $n=10, C=150$).
  - Furthermore, $5.63\%$ of instances (901 out of 16,000) still exceed a $1.0\%$ tolerance threshold under the portfolio.
- **Advisory for Authors:** The manuscript correctly cites $11.64\%$ as the `subset_sum` family maximum and $16.64\%$ as the global benchmark-wide maximum. Authors must ensure they do not claim the portfolio provides universal worst-case protection; exact-solver escalation remains essential for strict guarantees.

---

### Issue 1.3: Reliability-Gated Maximum Regret ($5.84\%$) vs. Violation Rate ($1.20\%$)
- **Context:** Reviewers may ask why the Reliability-Gated policy at $\tau = 1.0\%$ permits a maximum individual regret of $5.84\%$ when the tolerance violation rate is only $1.20\%$.
- **Forensic Audit:**
  - At tolerance $\tau = 1.0\%$, the policy accepts the greedy heuristic whenever predicted risk $R_2(I) = \hat{\mu}(I) + 2\hat{\sigma}(I) \le 1.0\%$ and the instance is within the training envelope.
  - Across all 16,000 instances, exactly **192 instances** ($1.20\%$) escape to greedy execution despite having an actual gap $\Delta(I) > 1.0\%$ (false negatives).
  - Among these 192 escapes, the single worst-case individual escape is instance `KB002585` ($n=30$, `small_capacity`), which incurs a realized gap of **$5.8375\%$**.
  - This occurs because under Leave-One-Family-Out distribution shift, Random Forest inter-tree variance exhibits false certainty on specific small-scale held-out instances ($\hat{\sigma} \approx 0.004\%$, predicting $\hat{\mu} \approx 0.05\%$).
- **Advisory for Authors:** This explanation is vital for reviewer credibility. It demonstrates that the authors have inspected individual worst-case instances rather than relying solely on aggregate means. Table 8 now includes an explicit footnote explaining this relationship.

---

## 2. Statistical Testing and Methodological Integrity

### Issue 2.1: Interpretation of Wilcoxon Signed-Rank Test ($p = 0.3223$)
- **Context:** In Table 5 (Feature Ablation), augmenting the 13 baseline features with $\kappa_{\text{avg}}$ and $\kappa_{\max}$ produces a paired Wilcoxon test of $W = 17.0, p = 0.3223, r_{\text{rb}} = +0.3818$ across the $K=10$ families.
- **Statistical Audit:**
  - Because $p > 0.05$, the overall paired difference across all ten families is not statistically significant at the 5% level.
  - However, the effect size is positive ($r_{\text{rb}} = +0.3818$, median difference $+0.0331\text{ pp}$), and the improvement is concentrated on the two failure modes:
    * `small_capacity`: MAE drops by **$14.5015\text{ pp}$** (from $49.32\%$ to $34.82\%$, a $-29.40\%$ relative reduction).
    * `greedy_trap`: MAE drops by **$4.8441\text{ pp}$** (from $47.99\%$ to $43.15\%$, a $-10.10\%$ relative reduction).
    * Across the remaining eight families, maximum deterioration is negligible ($< 0.08\text{ pp}$ on `subset_sum`).
- **Advisory for Authors:** Do not claim that the 15-feature model achieves a "statistically significant global superiority across all families". Frame it accurately as a **targeted resolution of specific inductive failure modes** that eliminates capacity false triggering without harming neutral family transfer.

---

### Issue 2.2: Extreme Negative Raw Fold $R^2$ ($-73,927$ for RF, $-78,346$ for HGB)
- **Context:** In Table 3 (LOFO Summary), the raw fold-averaged $R^2$ values are $-73,927$ for Random Forest and $-78,346$ for HistGradientBoosting.
- **Mathematical Audit:**
  - On homogeneous families such as `greedy_trap` (actual gap variance $= 0.003128$) and `multiple_optima` (variance $= 0$), the denominator $SS_{\text{tot}} = \sum (y_i - \bar{y}_{\text{fold}})^2 = 1,600 \times 0.003128 = 5.0022$ approaches zero.
  - When trained on the other 9 families, models predict $\sim 1.73\%$ on `greedy_trap` (actual $\sim 49.72\%$), producing residuals of $\sim 48.0\%$.
  - The numerator $SS_{\text{res}} = \sum (y_i - \hat{y}_i)^2 = 3,693,057$.
  - The ratio $SS_{\text{res}} / SS_{\text{tot}} = 3,693,057 / 5.0022 = 738,287.8$, leading to $R_{\text{fold}}^2 = 1 - 738,287.8 = -738,286.8$.
  - Averaging across all 10 folds produces the reported arithmetic mean of $-73,927$.
  - In contrast, Pooled $R^2$ evaluates all 16,000 predictions against global benchmark variance ($SS_{\text{tot}} = 3,545,752$), yielding **$\text{Pooled } R^2 = -1.4178$**.
- **Advisory for Authors:** Both metrics are mathematically valid and reflect different aggregation perspectives. Section 8.1 in the manuscript provides the exact step-by-step derivation, preempting reviewer confusion.

---

### Issue 2.3: Undefined ROC-AUC on greedy_trap and small_capacity
- **Context:** In Table 6 (Calibration Summary), ROC-AUC for error detection ($|\text{residual}| > 2.0\%$) is reported as `Undefined*` for `greedy_trap` and `small_capacity`.
- **Audit:**
  - On both held-out folds, exactly 100% of test instances (1,600 / 1,600) incur absolute residuals $> 2.0\%$.
  - Because there are zero negative instances ($N_{\text{neg}} = 0$), the ground-truth binary vector contains only a single class ($y = 1$).
  - The ROC-AUC denominator ($N_{\text{pos}} \times N_{\text{neg}}$) is zero, rendering the metric mathematically undefined.
- **Advisory for Authors:** The footnote in Table 6 explicitly documents this condition. Authors should preserve this footnote; replacing it with a placeholder like "1.0000" or "0.0000" would be mathematically incorrect.

---

## 3. Typographical and Journal Compliance Requirements

### Issue 3.1: ORD Author Guidelines Compliance
- **Abstract Length:** Current length is **147 words**, strictly adhering to the official ORD recommendation of approximately 150 words.
- **Keyword Count:** Exactly **5 keywords**, adhering to the maximum of 5 allowed by ORD author instructions:
  `0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification.`
- **Vector EPS Figures:** All six figures are provided as high-resolution vector EPS files in `ORD_Final_Manuscript_Source/figures/eps/` (`fig1_gap_distribution.eps` through `fig6_portfolio_vs_single_greedy.eps`), complying with ORD graphic specifications.
- **Bibliography:** All 16 references are complete, including full author lists, article titles, journal names, volume/issue numbers, page ranges, and active DOI hyperlinks.

---

## 4. Summary Checklist for Supervisor and Author Review

| Verification Item | Target Standard | Manuscript Status | Author Action Required |
| :--- | :--- | :--- | :--- |
| **Numerical Consistency** | Matches certified Zenodo benchmark | 100% Verified across all 8 tables | Confirm sign-off on authoritative data |
| **Page-by-Page Proofs** | Zero visual overlap; no dead space | Inspected via 300 DPI QC proofs | Review `ORD_Final_Manuscript.pdf` |
| **Derivation Callout Box** | Clean border padding; no empty space | Resized to `height=0.126` on Page 4 | Verify visual layout on Page 4 |
| **Table 4 Wrapping** | Mechanism column readable; no truncation | Column width expanded to `0.50` | Verify readability on Page 5 |
| **Page 9 Portfolio Layout** | Balanced spacing; no 20% vertical gap | Box 15.2 repositioned; Figure 6 expanded | Verify visual balance on Page 9 |
| **Page 10 References** | References fill page naturally | Font size 6.6 pt, linespacing 1.30 | Verify clean lower margin on Page 10 |
| **Statistical Integrity** | No false claims of 95% calibration | Described as epistemic dispersion | Sign-off on wording in Section 11 |

---

## 5. Final Author Recommendation

The manuscript [`ORD_Final_Manuscript.pdf`](file:///d:/knapsack/ORD_Final_Manuscript.pdf) is structurally coherent, academically rigorous, visually balanced, and publication-ready.

**Recommendation:** The authors should conduct a final visual review of [`ORD_Final_Manuscript.pdf`](file:///d:/knapsack/ORD_Final_Manuscript.pdf) and, upon approving the advisory points above, submit the package to their research supervisor.

