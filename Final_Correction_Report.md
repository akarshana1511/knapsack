# Final Manuscript Correction Report — Operations Research and Decisions (ORD)

**Paper Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date of Audit & Correction:** November 14, 2026  
**Final Master LaTeX Source:** `ORD_Submission_Final.tex` (and `ORD_Submission_Source/main.tex`)  
**Final Master PDF:** `ORD_Submission_Final.pdf` (and `ORD_Submission_Final_Validated.pdf`)  

---

## 1. Overview of Editorial and Scientific Corrections

In response to the final peer and supervisor review of `ORD_Submission_Final_Validated(2).pdf`, all remaining scientific claims, terminology, and visual layout constraints were addressed in both the master LaTeX source (`ORD_Submission_Final.tex`) and the high-resolution typesetter engine (`compile_manuscript_pdf.py`).

No underlying experimental results, solver records, or model architectures were modified. All reported metrics strictly originate from the authoritative Zenodo benchmark dataset (`instances.csv`, $N=16,000$) and Leave-One-Family-Out (LOFO) evaluation records (`lofo_predictions.csv`).

---

## 2. Item-by-Item Detailed Change Log

### Page 1 — Abstract: Readability & 4-Way Configuration Delineation
- **Previous Issue:** The comparison sentence was overly complex, merging four distinct operational configurations and runtime savings into a single nested clause.
- **Correction Applied:** Completely restructured the sentence into distinct, grammatically clear clauses separating the two reliability-gated policies, the two naive point-gating policies, and policy runtimes:
  > *"To establish risk-averse operational deployment, we formulate an empirical reliability-aware selection policy combining pre-run features, ensemble dispersion uncertainty, and feature-range outlier checks. While empirical dispersion provides no theoretical safety guarantees, at a 1.0% tolerance, the deployed 15-feature policy achieves a 0.0370% mean realized gap with 0.83% tolerance violations (133 / 16,000 instances), outperforming the 13-feature baseline policy (0.0463% gap, 1.20% violations). In comparison, naive point gating yields 3.02% violations with 15 features and 8.46% with 13 features. The deployed policy saves 92.21% of wall-clock time over exact solving (12.84x speedup, 275.13s runtime). Concurrently, an O(n log n) tri-heuristic portfolio achieves a 0.24% average gap with zero exact calls."*
- **Visual QC:** Abstract fits completely inside the shaded bounding box with 15 points of vertical clearance above the Keywords line.

### Page 1 — Research Question: Scientific Terminology
- **Previous Issue:** Research Question 1 used the phrase *"safe algorithm selection"*, which implied theoretical guarantees that tree ensemble dispersion cannot provide under severe distribution shift.
- **Correction Applied:** Revised the research question to use scientifically cautious, empirical terminology:
  > *"Research Question (RQ1): Can pre-run instance features reliably predict greedy heuristic optimality gaps on 0/1 knapsack families excluded from training, and can predictive uncertainty support risk-aware algorithm selection under distribution shift?"*
- **Scope Alignment:** Introduction and Section 1 contributions were aligned to emphasize *"risk-aware heuristic deployment through empirical uncertainty screening"*.

### Page 2 & Benchmark Description — Dataset Provenance Terminology
- **Previous Issue:** The manuscript repeatedly characterized the benchmark as *"certified"*, potentially implying external endorsement by an independent certification agency.
- **Correction Applied:** Systematically replaced *"certified benchmark"* with *"computationally verified benchmark"* or *"exactly solved and computationally verified benchmark"* across all sections:
  - Page 1 Abstract & Intro: *"exactly solved and computationally verified 16,000-instance Zenodo benchmark"*.
  - Page 2 Section 3.1: *"Exact benchmark solutions are computationally verified by dynamic programming (11,877 instances) and branch-and-cut linear programming via CPLEX 22.1.1 (4,122 instances) and HiGHS 1.11.0 (1 instance)"*.
  - Page 2 Section 4.1: *"16,000 Computationally Verified Instances with exact integer optima"*.
  - Page 3 Section 6.1: *"multi-seed replicated results on computationally verified benchmark data"*.
  - Page 7 Section 12.2: Decision formula acceptance label updated from `(Certified Acceptance)` to `(Heuristic Acceptance)`.

### Page 3 — Section 5: Data Leakage Statement
- **Previous Issue:** The claim *"Correlation audits against the target variable confirm certified zero data leakage across all candidate descriptors"* was overly strong, as correlation alone cannot prove the absence of data leakage.
- **Audit of Implementation:** Audited `ORD_Submission_Revision/code/feature_engineering.py`. Confirmed that `compute_instance_features(weights, profits, capacity)` strictly computes descriptors from raw problem inputs $(n, C, \mathbf{w}, \mathbf{p})$ in $O(n)$ streaming time without invoking heuristics, solvers, or accessing solution bitstrings.
- **Correction Applied:** Replaced the claim with exact technical description:
  > *"No target-derived variables or solver-dependent information are used in feature construction. All features are extracted from the unsolved instance before heuristic or exact optimization."*
- **Visual QC:** Wrapped across two balanced lines to ensure zero right-margin overflow.

### Page 8 — Section 14: Introductory Paragraph Margin Wrapping
- **Previous Issue:** The speedup and runtime summary sentence was formatted as a single 184-character string without internal breaks, clipping the right margin.
- **Correction Applied:** Wrapped the paragraph across three well-proportioned lines ($103$, $114$, and $67$ characters). All four verified operational quantities ($0.0370\%$ gap, $275.13\text{ s}$ runtime, $92.21\%$ wall-clock saving, $12.84\times$ speedup) are completely legible inside page margins.

### Page 9 — Section 14.1 / Section 15: Heading Collision Elimination
- **Previous Issue:** The Section 15 heading (*"15. THE TRI-HEURISTIC PORTFOLIO: EMPIRICAL PERFORMANCE & EXPLICIT LIMITATIONS"*) previously collided with the last line of Section 14.1 due to vertical text expansion.
- **Correction Applied:**
  - Standardized Section 14.1 text formatting to `fontsize=6.4` and `linespacing=1.14` at $y = 0.906$, terminating at $y = 0.7402$.
  - Anchored Section 15 heading at $y = 0.718$, creating an uninterrupted **17.6-point clean vertical white-space gap**.
  - Positioned Section 15 text at $y = 0.698$, terminating at $y = 0.6237$, providing a **41-point clearance** above the red limitations callout box ($y = [0.472, 0.579]$).
- **Visual QC:** Confirmed via 300-DPI render (`verify_p9_sec15.png`). Heading 15 appears isolated on its own line with clear margins and zero collision.

### Page 10 — Section 16 Point 2: Uncertainty-Based Risk Screening Wording
- **Previous Issue:** Overly prescriptive phrasing: *"Algorithm selectors must never deploy standalone point predictions without dispersion gating."*
- **Correction Applied:** Replaced with cautious academic phrasing:
  > *"2. Empirical Uncertainty-Based Risk Screening: The results suggest that standalone point predictions should be supplemented by uncertainty-based risk screening when deploying algorithm selectors under structural distribution shift. While inter-tree dispersion sigma_hat exhibits an empirical coverage deficit (62.41% on F_ext vs. 55.39% on F_base, deficits of 32.59 pp and 39.61 pp below nominal 95%), it provides an effective relative risk filter (ROC-AUC = 0.9474 on F_ext, 0.6685 on F_base) that mitigates catastrophic regret by escalating uncertain instances. Dispersion signals relative risk but provides no theoretical coverage guarantee."*
- **Visual QC:** Wrapped lines to ensure zero right-margin overflow.

---

## 3. Verification of Core Operational Quantities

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

## 4. Final Submission Deliverables

1. Master LaTeX Source: `ORD_Submission_Final.tex` (and `ORD_Submission_Source/main.tex`)
2. Master Journal PDF: `ORD_Submission_Final.pdf` (10 pages, 300-DPI visual perfection)
3. Quality Control Report: `Final_Correction_Report.md`
4. Author Verification Brief: `Author_Verification_Required.md`

