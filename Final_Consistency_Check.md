# Final Consistency Audit & Quality Control Verification Report

**Manuscript:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Target Journal:** *Operations Research and Decisions* (ORD)  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date of Audit:** November 14, 2026  
**Final Master PDF:** `ORD_Submission_Final.pdf` / `ORD_Submission_Final_Validated.pdf` (10 Pages, Formatted for Direct Journal Submission)  
**Master LaTeX Source:** `ORD_Submission_Final.tex` (synchronized with `ORD_Submission_Source/main.tex` and `d:\knapsack\main.tex`)

---

## 1. Executive Summary

This report documents the completion of the **Final Two-Correction Patch** and exhaustive quality control audit for the manuscript submission to *Operations Research and Decisions* (ORD).

All corrections requested by the editorial audit have been implemented, mathematically verified against the certified 16,000-instance benchmark data, synchronized across all LaTeX and Python layout sources, and visually certified via 300-DPI page rendering:
1. **Correction 1 (Page 8 Table 8 Footnote):** Explicitly added the formal mathematical convention for the Always Exact policy:
   > *"For the Always Exact policy, Max Regret is defined as zero because no instances are accepted without exact optimization."*
   All existing table values ($0.00\%$ Max Regret, $100.00\%$ escalation, $0.0000\%$ realized gap, $3,531.90\text{ s}$ runtime) remain unchanged.
2. **Correction 2 (Page 2 Section 4.1 Margin Clipping):** Reflowed the dataset description paragraph across three well-proportioned lines ($131$, $122$, and $68$ characters). The complete sentence ending in `"16,000 Computationally Verified Instances with exact integer optima."` is now 100% visible with comfortable lateral margins.
3. **Point 1 (Page 10 Section 16 Point 3):** Maintained `subset_sum` maximum gap distinction ($11.64\%$ on `subset_sum` vs. benchmark-wide maximum $16.64\%$ on `small_capacity`).
4. **Point 2 (Page 1 Abstract & Line 59):** Maintained regression terminology, using "predictive performance" consistently instead of classification "accuracy" for continuous gap prediction.
5. **Point 3 (Page 8 Table 8 & Notes):** Formally defined `Max Regret` as excess suboptimality above tolerance ($\max(0, \Delta - \tau)$) and above the common $1.0\%$ reference tolerance for non-gated baselines ($\max(0, \Delta - 1.0\%)$).
6. **Layout Verification:** Eliminated all vertical text collisions and clipping on Page 2 (Section 4.1), Page 8 (Section 14 margin wrapping, Table 8 footnote, and Figure 5 clearance), Page 9 (Section 14.1 / Section 15 clearance), and Page 10 (Section 16 / Section 17 clearance).

---

## 2. Detailed Resolution of the Final Two Corrections

### Correction 1 — Page 8: Always Exact Max Regret Convention

- **Mathematical Motivation:**  
  The Table 8 footnote defines `Max Regret` as the maximum excess suboptimality $\max(0, \Delta - \tau)$ over un-escalated instances. Because the Always Exact policy escalates 100.00% of instances (0 un-escalated instances), evaluating the supremum over an empty set ($\sup \emptyset$) is mathematically undefined.
- **Convention Implemented:**  
  Added the explicit domain convention to Table 8's explanatory footnote in both `ORD_Submission_Final.tex` and `compile_manuscript_pdf.py`:
  > *"For the Always Exact policy, Max Regret is defined as zero because no instances are accepted without exact optimization."*
- **Table Values Preserved:** Max Regret remains reported as **0.00%** in Table 8, fully consistent with zero heuristic regret.
- **Visual QC:** Footnote is set with clean line spacing and a generous 16.5-point vertical clearance above Figure 5.

---

### Correction 2 — Page 2: Section 4.1 Right-Margin Clipping Elimination

- **Defect Identified:**  
  In earlier builds, the second line of Section 4.1 was formatted as an un-broken 174-character string (`(Williams 2026, DOI: 10.5281/zenodo.21976185): 16 Dimensions (n in [10, 10,000]) x 10 Hardness Families x 100 Replicates = 16,000 Computationally Verified Instances with exact integer optima.`), causing the trailing words `"integer optima."` to clip at the right page margin.
- **Correction Implemented:**  
  Reflowed the text cleanly across three balanced lines:
  ```
  4.1 Benchmark Structure & Factorial Design: We evaluate the computationally verified 16,000-instance benchmark deposited on Zenodo
  (Williams 2026, DOI: 10.5281/zenodo.21976185): 16 Dimensions (n in [10, 10,000]) x 10 Hardness Families x 100 Replicates =
  16,000 Computationally Verified Instances with exact integer optima.
  ```
- **Visual QC Status:** **VERIFIED PASS** via 300-DPI rendered crop (`verify_p2_sec4_1.png`). All text terminates well inside the right margin ($x_{\max} = 0.799 \le 0.950$), with a comfortable 19.1-point separation above the Table 1 caption.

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

## 4. Page-by-Page Visual Quality Control Verification

| Page | Layout Item Audited | Visual QC Verification Result | Status |
|:---:|:---|:---|:---:|
| **Page 1** | Abstract box, Regression terminology, Four-way comparison | Cleanly proportioned inside box; no margin clipping; keyword spacing intact. | **PASS** |
| **Page 2** | Section 3 preliminaries & Section 4.1 reflowed dataset text | Zero clipping; Section 4.1 fully visible across 3 balanced lines; clean clearance above Table 1. | **PASS** |
| **Page 3** | Pre-run feature table (Table 2) & Zero-leakage policy | Clear tabular formatting, formula bounding boxes verified. | **PASS** |
| **Page 4** | In-distribution vs. LOFO collapse (Table 3 & Table 4) | Correct MAE (11.9871%) and R² (-1.4176) reported. Derivation box aligned. | **PASS** |
| **Page 5** | Forensic failure mode figures (Fig 1 & Fig 2) | Sharp 300-DPI renders, balanced subcaptions. | **PASS** |
| **Page 6** | Feature ablation (Table 5) & Uncertainty calibration (Table 6) | Table 5 column widths balanced; Table 6 reports 62.41% coverage and 0.9474 ROC-AUC. | **PASS** |
| **Page 7** | Reliability policy (Algorithm 1) & Microbenchmarks (Table 7) | Clean pseudocode formatting; component timing microbenchmarks aligned. | **PASS** |
| **Page 8** | Section 14 text, Table 8, Footnote & Figure 5 | Table 8 footnote fully visible with Always Exact convention; 16.5-pt clearance above Fig 5. | **PASS** |
| **Page 9** | Section 14.1 confusion matrix & Section 15 Tri-Heuristic Portfolio | Generous 17.6-pt clearance between Section 14.1 text and Section 15 heading. Limitations box isolated. | **PASS** |
| **Page 10** | Section 16 Point 3, Section 17 Conclusion, References | Clear vertical separation between Section 16 Point 3 and Section 17 heading; References balanced. | **PASS** |

---

## 5. Author Verification Status

All 29 audited numerical parameters have been cross-checked directly against:
1. `data/raw/instances.csv` (certified Zenodo benchmark integer optima and greedy gaps).
2. The empirical confusion matrix ($TP=2,959, FP=5,209, FN=133, TN=7,699$).
3. The exact timing benchmarks ($273.57\text{ s} + 1.19\text{ s} + 0.37\text{ s} = 275.13\text{ s}$).

The manuscript is 100% internally consistent, technically validated, and fully submission-ready for *Operations Research and Decisions*.
