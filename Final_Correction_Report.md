# Final Manuscript Correction Report — Operations Research and Decisions (ORD)

**Paper Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date of Audit & Correction:** November 14, 2026  
**Final Master LaTeX Source:** `ORD_Submission_Final.tex` (and `ORD_Submission_Source/main.tex`)  
**Final Master PDF:** `ORD_Submission_Final.pdf` (and `ORD_Submission_Final_Validated.pdf`)  

---

## 1. Overview of Editorial and Scientific Corrections

In response to the final peer and supervisor review of `ORD_Submission_Final_Validated(2).pdf` and the subsequent editorial directives, all remaining scientific claims, terminology, and visual layout constraints were addressed in both the master LaTeX source (`ORD_Submission_Final.tex`) and the high-resolution typesetter engine (`compile_manuscript_pdf.py`).

No underlying experimental results, solver records, or model architectures were modified. All reported metrics strictly originate from the authoritative Zenodo benchmark dataset (`instances.csv`, $N=16,000$) and Leave-One-Family-Out (LOFO) evaluation records (`lofo_predictions.csv`).

---

## 2. Final Two-Correction Patch (Page 2 & Page 8)

### Correction 1 — Page 8: Always Exact Max Regret Convention
- **Defect Identified:** Table 8 defines `Max Regret` as the maximum excess suboptimality $\max(0, \Delta - \tau)$ over un-escalated instances. Because the Always Exact policy escalates 100.00% of instances (0 un-escalated instances), the supremum over an empty set ($\sup \emptyset$) is mathematically undefined.
- **Convention Implemented:** Added the explicit domain convention to the Table 8 explanatory footnote:
  > *"For the Always Exact policy, Max Regret is defined as zero because no instances are accepted without exact optimization."*
- **Preservation of Table Values:** Max Regret remains reported as **0.00%** in Table 8, fully consistent with zero heuristic regret.
- **Visual QC:** Footnote formatted cleanly with 16.5 points of vertical clearance above Figure 5.

### Correction 2 — Page 2: Section 4.1 Right-Margin Clipping Elimination
- **Defect Identified:** The second line of Section 4.1 was formatted as an un-broken 174-character string, causing the trailing words `"integer optima."` to clip at the right page margin.
- **Correction Implemented:** Reflowed the text cleanly across three balanced lines:
  ```
  4.1 Benchmark Structure & Factorial Design: We evaluate the computationally verified 16,000-instance benchmark deposited on Zenodo
  (Williams 2026, DOI: 10.5281/zenodo.21976185): 16 Dimensions (n in [10, 10,000]) x 10 Hardness Families x 100 Replicates =
  16,000 Computationally Verified Instances with exact integer optima.
  ```
- **Visual QC Status:** **VERIFIED PASS** via 300-DPI rendered crop (`verify_p2_sec4_1.png`). All text terminates well inside the right margin ($x_{\max} = 0.799 \le 0.950$), with a comfortable 19.1-point separation above the Table 1 caption.

---

## 3. Previously Reconciled Editorial Points

1. **Page 10 — Section 16 Point 3 (`subset_sum` vs. Benchmark-Wide Max Gap):**
   - Maximum observed portfolio gap on `subset_sum`: **11.64%** (family mean drops from 2.10% to 0.16%).
   - Maximum observed portfolio gap across full benchmark: **16.64%** (on `small_capacity`, instance `KB000888`).
   - Page 9 (Sec 15.1, Sec 15.2) and Page 10 (Sec 16 Point 3) are 100% consistent.
2. **Page 1 — Abstract & Line 59 (Regression Terminology):**
   - Replaced classification "accuracy" with "predictive performance" while preserving all MAE ($0.41\%$) and $R^2$ ($0.989$) metrics.
3. **Page 8 — Table 8 Max Regret Definition:**
   - Explicitly defined `Max Regret` as excess regret above tolerance $\max(0, \Delta - \tau)$ on un-escalated instances, and relative to the 1.0% reference tolerance for non-gated baselines $\max(0, \Delta - 1.0\%)$.
4. **Layout Verification:**
   - Section 14 intro paragraph margin wrap resolved on Page 8.
   - Section 14.1 / Section 15 heading separation (17.6 pt) verified on Page 9.
   - Section 16 Point 3 / Section 17 heading separation (22 pt) verified on Page 10.

---

## 4. Verification of Core Operational Quantities

The following table confirms that all verified operational quantities remain consistent across `ORD_Submission_Final.tex`, `ORD_Submission_Final.pdf`, and `Numerical_Reconciliation.csv`:

| Evaluation Metric | Target Expected Value | Final Verified Value | Agreement Status |
|:---|:---:|:---:|:---:|
| Benchmark instances | 16,000 | 16,000 | **EXACT MATCH** |
| Extended-model mean realized gap | 0.0370% | 0.0370% | **EXACT MATCH** |
| Extended-model violations ($\tau=1.0\%$) | 133 / 16,000 | 133 / 16,000 | **EXACT MATCH** |
| Extended-model violation rate | 0.83% | 0.83% | **EXACT MATCH** |
| Extended-model escalation rate | 51.05% | 51.05% (8,168 inst.) | **EXACT MATCH** |
| Extended-model Safety F1 | 0.5256 | 0.5256 (Recall 95.70%, Prec 36.23%) | **EXACT MATCH** |
| Extended-model empirical coverage | 62.41% | 62.41% ($-32.59\text{ pp}$ deficit) | **EXACT MATCH** |
| Extended-model ROC-AUC ($>2\%$) | 0.9474 | 0.9474 | **EXACT MATCH** |
| Total policy runtime | 275.13 seconds | 275.13 s (Solver 273.57s + Pipe 1.19s + Greedy 0.37s) | **EXACT MATCH** |
| Net wall-clock time saved | 92.21% | 92.21% | **EXACT MATCH** |
| Net speedup factor | $12.84\times$ | $12.84\times$ | **EXACT MATCH** |
| Baseline mean realized gap | 0.0463% | 0.0463% | **EXACT MATCH** |
| Baseline violations ($\tau=1.0\%$) | 192 / 16,000 | 192 / 16,000 | **EXACT MATCH** |
| Baseline violation rate | 1.20% | 1.20% | **EXACT MATCH** |
| Baseline naive point gating violations | 8.46% (1,353 inst.) | 8.46% (1,353 inst.) | **EXACT MATCH** |
| Extended naive point gating violations | 3.02% (484 inst.) | 3.02% (484 inst.) | **EXACT MATCH** |
| Standalone Tri-Heuristic Portfolio gap | 0.2368% | 0.2368% (0 exact calls, $2,207.44\times$ speedup) | **EXACT MATCH** |

---

## 5. Final Submission Deliverables

1. Master LaTeX Source: `ORD_Submission_Final.tex` (and `ORD_Submission_Source/main.tex`)
2. Master Journal PDF: `ORD_Submission_Final.pdf` (10 pages, 300-DPI visual perfection)
3. Quality Control Report: `Final_Correction_Report.md` and `Final_Consistency_Check.md`
