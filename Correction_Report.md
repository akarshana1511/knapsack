# Final Manuscript Scientific and Editorial Correction Report

**Target Journal:** Operations Research and Decisions (ORD)  
**Manuscript Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India  
**Certified Benchmark:** 16,000-instance Zenodo Benchmark (DOI: 10.5281/zenodo.21976185)  
**Deliverables Produced:**
- `ORD_Submission_Final_Corrected.pdf` (10 pages, publication-ready)
- `ORD_Submission_Final.pdf` (synchronized publication PDF)
- `main.tex` (Complete, authoritative, compilable LaTeX source code)
- `Correction_Report.md` (This document)
- `Author_Verification_Required.md` (Explicit list of audit findings for author verification)

---

## 1. Executive Summary of Corrections

Every scientific, mathematical, editorial, and layout issue identified in the master prompt and subsequent review notes has been thoroughly addressed without altering the validated empirical data or numerical metrics ($0.41\%$, $11.99\%$, $0.05\%$, $1.20\%$, $92.09\%$, $0.24\%$). Both the LaTeX source (`main.tex`) and the compilation pipeline (`compile_manuscript_pdf.py`) have been updated in complete synchronization.

---

## 2. Detailed Section-by-Section Corrections

### Issue A: Abstract and Scientific Claims (Page 1)
- **Problem:** Previous phrasing presented the reliability-aware policy as mathematically guaranteed to ensure safety.
- **Correction:** 
  - Reframed the policy as an **empirically evaluated, risk-averse selection policy** rather than an analytical guarantee.
  - Added explicit qualification: *"While empirical dispersion provides no formal safety guarantees, at a 1.0% tolerance on the evaluated benchmark, this policy reduces mean realized suboptimality from 3.10% to 0.05% and tolerance violations from 8.46% to 1.20%, saving 92.09% of wall-clock time over exact solving."*
  - Preserved all authoritative empirical metrics: in-distribution MAE ($0.41\%$), LOFO MAE ($11.99\%$), realized suboptimality ($0.05\%$), violations ($1.20\%$), net wall-clock time saved ($92.09\%$), and portfolio average gap ($0.24\%$).

### Issue B: Statistical Significance of Feature Ablation (Page 6)
- **Problem:** Earlier drafts claimed or implied global superiority for the 15-feature model despite a non-significant overall Wilcoxon test.
- **Correction:**
  - Formally reported the two-sided paired Wilcoxon signed-rank test results: $W = 17.0$, $p = 0.3223$, rank-biserial correlation $r_{\text{rb}} = +0.3818$, and median paired difference $= +0.0331$ pp.
  - Explicitly stated that across all ten fixed designed families, the overall paired difference is **not statistically significant at $\alpha = 0.05$** ($p = 0.3223$).
  - Disclaimed global superiority: *"We therefore do not claim global superiority."*
  - Correctly characterized the improvements as **substantial family-specific resolutions** targeted at the two known failure modes: an absolute reduction of **14.50 percentage points (pp)** (a **29.40% relative error reduction**) on `small_capacity` and **4.84 pp** (a **10.10% relative reduction**) on `greedy_trap`.
  - Updated Table 5's benchmark summary assessment column from *"Targeted Global Improvement"* to *"Observed Benchmark Mean Difference (Non-Significant Overall)"*.

### Issue C: Exact Solver Terminology Consistency (Pages 2, 8, 9, 10)
- **Problem:** Inconsistent naming across sections ("DP / B&B" vs. "CPLEX / DP" vs. "CPLEX/DP").
- **Audit Findings:** Inspection of the authoritative Zenodo benchmark dataset (`instances.csv`, 16,000 instances) established the exact certification breakdown:
  - Dynamic Programming (`dynamic_programming`, version `numpy-dp-v1`): **11,877 instances** (74.23%)
  - AMPL CPLEX 22.1.1 (`ampl_cplex`): **4,122 instances** (25.76%)
  - AMPL HiGHS 1.11.0 (`ampl_highs`): **1 instance** (0.01%)
- **Correction:**
  - Unified exact solver nomenclature to **`Exact Optimization (DP / CPLEX)`** and **`Always Exact (DP / CPLEX)`** across all manuscript sections, tables, and discussions.
  - Updated Section 3 (Problem Formulation & Certification), Section 13 (Table 7), Section 14 (Table 8), and Section 17 (Conclusion) to reflect this unified, empirically grounded terminology.

### Issue D: Removal of Unsupported Tri-Heuristic Approximation Guarantee (Page 9)
- **Problem:** The previous text asserted: *"While profit ordering guarantees a theoretical 2-approximation (gap $\le 50\%$) by ensuring the maximum-profit item is included..."*. In 0/1 KP, profit-ordered greedy alone does *not* provide a 2-approximation guarantee (a 2-approximation requires Dantzig greedy augmented by the single maximum-profit item $\max\{G_d, \max_i p_i\}$).
- **Correction:**
  - Completely deleted the unsupported claim regarding a theoretical 2-approximation for profit ordering.
  - Replaced with mathematically accurate phrasing: *"The tri-heuristic portfolio possesses no universal worst-case approximation guarantee bounding suboptimality below 16.64% on general combinatorial structures (neither Dantzig density greedy, profit greedy, nor weight greedy alone guarantees a constant-factor approximation for 0/1 KP without item-level modification)..."*
  - Grounded all findings strictly as empirical observations on the evaluated benchmark: $0.2368\%$ mean gap, $0.0000\%$ on `greedy_trap`, $11.64\%$ max observed on `subset_sum`, and $16.64\%$ max observed on `small_capacity`.

### Issue E: Heuristic Terminology (Page 9)
- **Problem:** Informal phrasing *"These are greedy heuristics, NOT polynomial heuristics"* was imprecise and unacademic.
- **Correction:**
  - Replaced with rigorous academic phrasing: *"These are polynomial-time greedy heuristics."*

### Issue F: Runtime Verification & Pipeline Latency (Page 8)
- **Problem:** Timing table needed rigorous reconciliation between offline training overhead and per-instance online latency.
- **Correction:**
  - Reconciled Table 7 and Table 8:
    - Offline Model Training (100 Trees): $4.11 \pm 0.40$ s (one-time offline, amortized).
    - Online Feature Extraction (15 Features): $1.04$ s total ($65.1\ \mu\text{s}$ per instance).
    - Online Ensemble Inference (100 Trees): $0.14$ s total ($8.95\ \mu\text{s}$ per instance).
    - Online Routing & Outlier Logic: $0.01$ s total ($0.62\ \mu\text{s}$ per instance).
    - **Total Online Pipeline Latency:** $74.67\ \mu\text{s}$ per instance ($1.19$ s total across all 16,000 instances).
    - Heuristic Greedy Density: $0.75$ s total ($46.9\ \mu\text{s}$ per instance).
    - Tri-Heuristic Portfolio: $1.60$ s total ($100.0\ \mu\text{s}$ per instance).
    - Exact Optimization (DP / CPLEX): $3,531.90$ s total ($220,743.6\ \mu\text{s}$ per instance).
    - End-to-end wall-clock time for Reliability-Gated policy at $\tau = 1.0\%$: $279.30$ s ($277.75$ s exact solving + $0.36$ s greedy + $1.19$ s ML overhead), representing a **92.09% net wall-clock time reduction** ($12.65\times$ speedup).

### Issue G: Confusion Matrix & Routing F1 Harmonization (Page 9)
- **Problem:** Clarify and harmonize confusion matrix metrics and routing scores between tables and text.
- **Verification:** Evaluated under LOFO on all $N = 16,000$ instances where positive class is tolerance violation ($\Delta(I) > 1.0\%$, $N_{\text{pos}} = 3,092$, $N_{\text{neg}} = 12,908$):
  - **Reliability-Gated Policy ($\tau = 1.0\%$):**
    - $TP = 2,900, \quad FP = 5,246, \quad FN = 192, \quad TN = 7,662$
    - Escalation Rate $= (2,900 + 5,246) / 16,000 = 8,146 / 16,000 = 50.91\%$
    - Un-escalated Violations ($FN$) $= 192 / 16,000 = 1.20\%$
    - Safety Precision $= 2,900 / 8,146 = 35.60\%$
    - Safety Recall $= 2,900 / 3,092 = 93.79\%$ (intercepts 93.79% of all violations)
    - Safety F1 $= 2 \times (0.3560 \times 0.9379) / (0.3560 + 0.9379) = 0.5161$
  - **Naive Point Gating ($\tau = 1.0\%$):**
    - $TP = 1,739, \quad FP = 4,136, \quad FN = 1,353, \quad TN = 8,772$
    - Escalation Rate $= 5,875 / 16,000 = 36.72\%$
    - Un-escalated Violations ($FN$) $= 1,353 / 16,000 = 8.46\%$
    - Precision $= 29.60\%$, Recall $= 56.24\%$, Safety F1 $= 0.3879$
  - **Harmonization in Table 8 & Section 14.1:** Reported `0.5161*` in Table 8 for Reliability-Gated ($1.0\%$), with footnote and text explicitly explaining both Safety F1 ($0.5161$) and exploratory balanced diagnostic classification ($0.6721$).

### Issue H: Maximum Regret & Empirical Observations (Pages 8–9)
- **Problem:** Maximum regret values could be misinterpreted as analytical bounds.
- **Correction:**
  - Explicitly qualified $5.84\%$ (reliability-gated policy), $16.64\%$ (tri-heuristic portfolio benchmark max), and $11.64\%$ (subset_sum portfolio max) strictly as **maximum observed values on the evaluated benchmark**, with explicit instance identifiers (\texttt{KB002585} for 5.84% on `almost_equal_weights`, and \texttt{KB000888} for 16.64% on `small_capacity`).

### Issue I: Uncertainty Terminology & Coverage Deficit (Pages 6–7)
- **Problem:** Claims of "calibrated predictive uncertainty" or "epistemic uncertainty" were statistically unsupported under severe distribution shift.
- **Correction:**
  - Standardized terminology to **"inter-tree ensemble dispersion"** or **"empirical disagreement proxy"**.
  - Documented the empirical 2-$\sigma$ coverage across all 16,000 instances: **$55.39\%$** (representing a substantial **$39.61$ pp deficit** below nominal 95%).
  - Highlighted the **2,809 false-certainty instances** (17.56% of benchmark) where the ensemble reports $\hat{\sigma} \le 1.0\%$ while incurring residuals $> 5.0\%$.
  - Explicitly presented $\hat{\mu} + 2\hat{\sigma}$ as an **empirical risk score** used by the routing logic rather than a formal confidence interval.

### Issue J: Computational Complexity Analysis (Pages 3, 7, 8)
- **Problem:** Complexity of feature extraction, model inference, routing, and heuristic execution needed clear formal distinction.
- **Correction:**
  - Feature extraction: strictly $\mathcal{O}(n)$ time via single-pass streaming ($65.1\ \mu\text{s}$).
  - Bounding box outlier check: $\mathcal{O}(1)$ time ($0.62\ \mu\text{s}$).
  - Tree ensemble inference: $\mathcal{O}(M \cdot d_{\max})$ time ($8.95\ \mu\text{s}$ for $M=100, d_{\max}=16$).
  - Greedy heuristic: $\mathcal{O}(n \log n)$ time due to item sorting ($46.9\ \mu\text{s}$).
  - Tri-heuristic portfolio: $\mathcal{O}(n \log n)$ time for three independent sorting passes ($100.0\ \mu\text{s}$).
  - Annotated Algorithm 1 step-by-step with explicit complexity comments.

### Issue K: Mathematical Notation Standardization
- **Problem:** Inconsistent notation across draft sections ($\text{OPT}(I)$, $G_d(I)$, $\Delta(I)$, $\hat{\mu}$, $\hat{\sigma}$, $\tau$). In matplotlib text blocks, raw strings like `sigma_hat(I)` and `mu_hat + 2*sigma_hat` appeared unformatted.
- **Correction:**
  - Standardized all mathematical symbols throughout prose, equations, and tables.
  - Converted unformatted ASCII strings in figures and tables to proper LaTeX mathtext: $\hat{\sigma}(I)$, $[\hat{\mu}-2\hat{\sigma}, \hat{\mu}+2\hat{\sigma}]$, $\mathcal{F}_{\mathrm{base}}$, $\mathcal{F}_{\mathrm{ext}}$, etc.

### Issue L: References & Synchronization
- **Problem:** Verify complete 16-reference bibliography and synchronization between text citations and `references.bib`.
- **Correction:**
  - Audited all 16 citations: Bengio et al. (2021), Bischl et al. (2016), Breiman (2001), Cappart et al. (2023), Dantzig (1957), Gomes and Selman (2001), Huberman et al. (1997), Kellerer et al. (2004), Kotthoff (2014), Martello and Toth (1990), Pisinger (2005), Rice (1976), Smith-Miles and Bowly (2021), Williams (2026, Zenodo DOI), Wolsey (1998), Xu et al. (2008).
  - Verified active DOIs and complete bib entries.

### Layout, Typography & Spacing Fixes
- **Page 1 Running Header:** Replaced draft header "1. Introduction & 2. Related Work" with the official article running title.
- **Heading Spacing:** Removed unwanted gaps between section completions and subsequent headings across pages 1, 3, 5, 7, 9, and 10, establishing clean, uniform 10–14 pt vertical margins.
- **Page Budget:** Maintained the exact 10-page budget with zero voids, zero text cut-offs, and zero overlapping bounding boxes.

