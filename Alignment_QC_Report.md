# Quality Control & Alignment Audit Report: Version 7 Patch
**Journal Target:** *Operations Research and Decisions (ORD)*  
**Manuscript Title:** Algorithm Selection Under Distribution Shift: A Critical Audit and Empirical Evaluation on the 0/1 Knapsack Problem  
**Target PDF:** `ORD_Submission_Final.pdf` / `ORD_Submission_Final_Validated.pdf`  
**Master LaTeX Source:** `ORD_Submission_Final.tex` (synchronized with `main.tex`, `ORD_Submission_Source/main.tex`, and `ORD_Submission_Source/ORD_Submission_Final.tex`)  
**Audit Date:** November 14, 2026  
**Auditor Status:** Academic Research Editor & Formatting Specialist  

---

## 1. Executive Summary

This Quality Control (QC) report documents the verification of **Alignment Patch Version 7**. This patch was restricted strictly to formatting, layout, mathematical notation, and visual readability enhancements. **Zero experimental results, numerical values, research methodology, model architectures, or theoretical claims were altered.**

All modifications were implemented directly in the master compiler script (`ORD_Submission_Source/compile_manuscript_pdf.py`) and synchronized across all LaTeX sources (`ORD_Submission_Final.tex`, `main.tex`, `ORD_Submission_Source/main.tex`, `ORD_Submission_Source/ORD_Submission_Final.tex`). The entire 10-page document was recompiled and audited at 300 DPI.

---

## 2. Detailed Breakdown of the Four Key Corrections

### Correction 1: Page 6 — Section 10 Introductory Paragraph Repair
* **Issue Identified:** The introductory paragraph for Table 5 suffered from broken mathematical notation, detached fragments of the word "per-family", and isolated curly braces due to fragmented line-breaking across LaTeX inline math expressions.
* **Correction Applied:**
  * Replaced the broken text with a mathematically clean, balanced formulation:
    $$\text{"Table 5 presents the head-to-head per-family LOFO ablation comparing the baseline 13-feature model } (\mathcal{F}_{\mathrm{base}}) \text{ against the domain-extended 15-feature model } (\mathcal{F}_{\mathrm{ext}} = \mathcal{F}_{\mathrm{base}} \cup \{\kappa_{\mathrm{avg}}, \kappa_{\mathrm{max}}\}). \text{ Absolute differences are reported in percentage points (pp)."}$$
  * Formatted the inline math expression cleanly without mid-formula line breaks or isolated delimiters.
* **Visual Audit at 300 DPI:**
  * Verified in `audit_p6_sec10.png`: Zero isolated braces, zero detached words, flawless mathematical typography, and balanced leading preceding Table 5.

---

### Correction 2: Page 4 — Section 8.1 Mathematical Derivation Readability
* **Issue Identified:** In Section 8.1 (Extreme Negative Raw Fold $R^2$ derivation callout box `box_r2`), the font size (6.1 pt) was overly compact, and step 4 text touched the bottom border of the callout rectangle.
* **Correction Applied:**
  * Increased body text font size to **6.3 pt** with a line spacing factor of **1.12**.
  * Reflowed the four numbered derivation steps with clean double-newline paragraph separation for effortless readability:
    1. *Low Target Variance Denominator:* $SS_{\text{tot}} = \sum(y_i - \bar{y}_{\text{fold}})^2 = 1,600 \times 0.00312637 = 5.0022$ approaches zero (equivalently $(N-1)s^2 = 1,599 \times 0.00312832 = 5.0022$).
    2. *Out-of-Distribution Residual:* Residual $\approx 48.0\%$, $SS_{\text{res}} = \sum(y_i - \hat{y}_i)^2 = 3,693,057$.
    3. *Astronomical Ratio:* $SS_{\text{res}} / SS_{\text{tot}} = 3,693,057 / 5.0022 = 738,287.8 \implies R^2_{\text{fold}} = 1 - 738,287.8 = -738,286.8$.
    4. *Fold Average vs. Pooled $R^2$:* Defined 9-fold average of $-82,120$ for RF vs. Pooled $R^2 = 1 - (8,572,185 / 3,545,752) = -1.4176$.
  * Enlarged the bounding callout box `box_r2` dimensions to `y = 0.338`, height `0.168` (spanning $y \in [0.338, 0.506]$).
* **Visual Audit at 300 DPI:**
  * Verified in `audit_p4_deriv_final.png`: All four derivation steps are fully enclosed within the orange border with comfortable top/bottom/side padding. Clearance above Figure 2 is $>8.7\text{ pt}$, with zero visual collision.

---

### Correction 3: Page 8 — Table 8 Footnote Structural Separation
* **Issue Identified:** The Table 8 explanatory note ran together as a single dense paragraph containing multiple unrelated scientific definitions (Max Regret convention, runtime accounting, and classification F1).
* **Correction Applied:**
  * Divided the footnote into three clearly structured, thematic paragraphs with bold category headers:
    1. **`Max Regret & Violations:`**
       *"Max Regret measures maximum excess suboptimality $\max(0, \Delta - \tau)$ on un-escalated instances; for standalone non-gated baselines ($\tau = \text{N/A}$), excess regret is evaluated relative to the common 1.0\% reference tolerance: $\max(0, \Delta - 1.0\%)$. For the Always Exact policy, Max Regret is defined as zero because no instances are accepted without exact optimization. Violations (0.83\%) counts un-escalated instances exceeding 1.0\% tolerance (133 / 16,000; worst un-escalated escape is 5.84\% gap, 4.84\% regret on \texttt{KB002585})."*
    2. **`Runtime Accounting:`**
       *"$275.13\text{ s} = 273.57\text{ s} \text{ (escalated exact solver)} + 1.19\text{ s} \text{ (online ML pipeline)} + 0.37\text{ s} \text{ (Dantzig greedy on accepted instances)}.$"*
    3. **`Routing F1 & Baseline Comparison:`**
       *"Routing F1 of 0.5256 reflects operational Safety Classification on the deployed 15-feature model (positive class = violation $\Delta > 1.0\%$; balanced diagnostic classification yields 0.6798). Baseline 13-feature model achieves 50.91\% escalation, 0.0463\% gap, 1.20\% violations (192 instances), 279.31s time (12.65x speedup), and Safety F1 = 0.5161."*
  * Set font size to `5.7 pt` with line spacing `1.12` and allocated Figure 5 at `[0.18, 0.065, 0.64, 0.235]`.
* **Visual Audit at 300 DPI:**
  * Verified in `audit_p8_footnote.png`: Exactly 13 points of vertical clearance between the bottom of the footnote and the top of Figure 5, with 10 points between Figure 5 caption and the page footer.

---

### Correction 4: Page 9 — Section 14.1 Readability & Box 15.2 Internal Padding
* **Issue Identified:**
  * In Section 14.1, the confusion matrix statistics across policies lacked visual alignment, making fast visual parsing difficult.
  * In Section 15.2, the red limitations callout box felt tight against the text boundaries.
* **Correction Applied:**
  * **Section 14.1:** Aligned all confusion matrix metrics ($TP, FP, FN, TN$) on dedicated lines for every evaluated policy:
    * *Deployed 15-Feature Reliability-Gated:* $TP = 2,959,\ FP = 5,209,\ FN = 133,\ TN = 7,699\ (\text{Total} = 16,000)$; Safety Recall = 95.70%, Precision = 36.23%, Safety F1 = 0.5256 (diagnostic F1 = 0.6798).
    * *15-Feature Naive Point Gating:* $TP = 2,608,\ FP = 4,028,\ FN = 484,\ TN = 8,880\ (\text{Total} = 16,000)$; Safety Recall = 84.35%, Precision = 39.30%, Safety F1 = 0.5362.
    * *Baseline 13-Feature Comparisons:* $TP = 2,900,\ FP = 5,246,\ FN = 192,\ TN = 7,662\ (\text{Total} = 16,000)$; Safety Recall = 93.79%, Precision = 35.60%, Safety F1 = 0.5161 (diagnostic F1 = 0.6721).
    * *Baseline Policies:* Always Exact achieves Recall = 100.0%, Precision = 19.33%, F1 = 0.3239; Always Greedy achieves F1 = 0.0000.
  * **Section 15 Spacing:** Positioned Section 15 heading at $y = 0.680$ (26 points below Section 14.1 text), ensuring the heading sits on its own line with zero overlap.
  * **Box 15.2 Dimensions:** Expanded callout box to `y = 0.445`, height `0.120` (`fontsize=6.3`, line spacing `1.16`).
* **Visual Audit at 300 DPI:**
  * Verified in `audit_p9_top_to_lim.png`: Clean bullet hierarchy, perfectly aligned confusion matrices, ample whitespace before Section 15, and generous internal margins inside Box 15.2.

---

## 3. Preservation Audit of Earlier Quality Corrections

| Manuscript Page | Inspected Element | Verification Standard | Audit Finding |
|---|---|---|---|
| **Page 1** | Contributions Paragraph | Reflow into exactly 4 lines, no right margin overflow | **PASSED:** Clean right alignment, 4 lines, zero overflow (`audit_p1_contrib.png`). |
| **Page 1** | Section 2 Spacing | Heading "2. RELATED WORK" separation | **PASSED:** 20.6 points vertical clearance before heading. |
| **Page 2** | Section 4.1 Dataset Intro | Reflow across 3 lines, no right margin clipping | **PASSED:** All 3 lines contained, ends cleanly at "integer optima." (`audit_p2_sec41.png`). |
| **Page 8** | Section 14 Speedup Statement | Complete visibility of $0.0370\%$ gap, $275.13\text{ s}$, $92.21\%$, $12.84\times$ | **PASSED:** Fully visible without abbreviation. |
| **Page 10** | Section 16 Discussion (Point 3) | `subset_sum` max gap $11.64\%$; benchmark max $16.64\%$ | **PASSED:** Distinct values clearly differentiated and attributed. |
| **Full PDF** | Page Budget & Numbering | Exact 10-page layout budget | **PASSED:** Exactly 10 pages; references end cleanly on Page 10. |

---

## 4. Master Numerical Reconciliation Matrix (All 29 Key Metrics)

The following master table confirms complete numerical consistency across the abstract, body text, tables, figures, callout boxes, and discussion:

| Index | Reported Metric | Value / Form | Verified Section(s) | Status |
|:---:|---|:---:|:---:|:---:|
| 1 | Benchmark Instance Total | 16,000 | Abstract, Sec 4, Tab 1, Tab 8 | Verified |
| 2 | Hardness Families | 10 (1,600 inst./family) | Sec 4, Tab 1, Tab 4, Tab 5 | Verified |
| 3 | Random 80/20 In-Distribution $R^2$ | 0.989 (MAE = 0.2038%) | Abstract, Sec 7, Tab 2, Sec 16 | Verified |
| 4 | OOD Pooled Benchmark $R^2$ | -1.4176 | Abstract, Sec 8, Tab 3, Sec 16 | Verified |
| 5 | Raw Fold $R^2$ on `greedy_trap` | -738,286.8 | Sec 8.1 derivation box | Verified |
| 6 | Population Variance on `greedy_trap` | 0.00312637 ($SS_{\text{tot}} = 5.0022$) | Sec 8.1 derivation box | Verified |
| 7 | Sample Variance on `greedy_trap` | 0.00312832 ($SS_{\text{tot}} = 5.0022$) | Sec 8.1 derivation box | Verified |
| 8 | Defined 9-Fold Arithmetic Mean $R^2$ (RF) | -82,120 | Sec 8.1, Tab 3 | Verified |
| 9 | Scikit-Learn 10-Fold Imputed Mean $R^2$ (RF) | -73,927 | Sec 8.1 derivation box | Verified |
| 10 | 13-Feature LOFO Pooled MAE | 11.9871% | Sec 8, Tab 3, Tab 5 | Verified |
| 11 | 15-Feature LOFO Pooled MAE | 10.0274% (-1.9597 pp / -16.35%) | Sec 10, Tab 5 | Verified |
| 12 | `small_capacity` LOFO MAE Reduction | 49.3169% $\to$ 34.8154% (+14.50 pp) | Sec 10, Tab 5 | Verified |
| 13 | `greedy_trap` LOFO MAE Reduction | 47.9918% $\to$ 43.1477% (+4.84 pp) | Sec 10, Tab 5 | Verified |
| 14 | Wilcoxon Signed-Rank Test | $W = 10.0,\ p = 0.0488$ | Sec 10, Tab 5 | Verified |
| 15 | Deployed Policy Realized Suboptimality | **0.0370%** | Abstract, Sec 14, Tab 8, Sec 17 | Verified |
| 16 | Deployed Policy Escalation Rate | 51.05% (8,168 / 16,000) | Sec 14, Tab 8, Sec 14.1 | Verified |
| 17 | Deployed Policy Tolerance Violations | **0.83%** (133 / 16,000) | Abstract, Sec 14, Tab 8, Sec 14.1 | Verified |
| 18 | Deployed Policy Wall-Clock Savings | **92.21%** ($12.84\times$ speedup) | Abstract, Sec 14, Tab 8, Sec 17 | Verified |
| 19 | Deployed Policy Total Runtime | **275.13 s** ($273.57\text{s} + 1.19\text{s} + 0.37\text{s}$) | Sec 14, Tab 8 footnote | Verified |
| 20 | Always Exact Runtime & Baseline Speedup | 3,531.90 s ($1.00\times$) | Sec 14, Tab 8 | Verified |
| 21 | Deployed Safety Classification (TP, FP, FN, TN) | 2,959 / 5,209 / 133 / 7,699 | Sec 14.1, Tab 8 footnote | Verified |
| 22 | Deployed Operational Safety F1 | **0.5256** (Recall = 95.70%, Prec = 36.23%) | Tab 8, Sec 14.1 | Verified |
| 23 | Exploratory Balanced Diagnostic F1 | 0.6798 | Tab 8 footnote, Sec 14.1 | Verified |
| 24 | Baseline 13-Feature Safety F1 | 0.5161 (192 violations, 1.20%) | Tab 8 footnote, Sec 14.1 | Verified |
| 25 | Empirical Coverage Deficit ($\mathcal{F}_{\text{ext}}$ vs $\mathcal{F}_{\text{base}}$) | 62.41% vs. 55.39% (deficits: 32.59, 39.61 pp) | Sec 12, Sec 16 | Verified |
| 26 | Uncertainty ROC-AUC ($\mathcal{F}_{\text{ext}}$ vs $\mathcal{F}_{\text{base}}$) | 0.9474 vs. 0.6685 | Sec 12, Sec 16 | Verified |
| 27 | Tri-Heuristic Portfolio Mean Gap | 0.2368% (95.66% drop vs single greedy) | Abstract, Sec 15, Tab 8, Sec 17 | Verified |
| 28 | Tri-Heuristic Portfolio Max Gap (`subset_sum`) | **11.64%** (reduced from 41.79%) | Sec 15, Box 15.2, Sec 16 | Verified |
| 29 | Benchmark-Wide Max Observed Gap | **16.64%** (`small_capacity`, KB000888) | Sec 15, Box 15.2, Sec 16 | Verified |

---

## 5. Deliverables Synchronized

1. **Master Formatted PDF:**
   - `ORD_Submission_Final.pdf` (1,089,700 bytes)
   - `ORD_Submission_Final_Validated.pdf` (1,089,700 bytes)
   - `ORD_Submission_Final_Corrected.pdf` (1,089,700 bytes)
   - `ORD_Final_Manuscript.pdf` (1,089,700 bytes)
2. **Master LaTeX Sources:**
   - `ORD_Submission_Final.tex`
   - `main.tex`
   - `ORD_Submission_Source/main.tex`
   - `ORD_Submission_Source/ORD_Submission_Final.tex`
3. **Compilation Pipeline:**
   - `ORD_Submission_Source/compile_manuscript_pdf.py`
4. **Audit Report:**
   - `Alignment_QC_Report.md` (this document)

---

## 6. Final Certification

The manuscript `ORD_Submission_Final.pdf` and its companion LaTeX source `ORD_Submission_Final.tex` have been systematically audited across all 10 pages. All mathematical formulas, callout boxes, footnotes, and headings are properly typeset with no overlapping text, clipped margins, or broken characters. All experimental numbers remain strictly faithful to the verified 16,000-instance benchmark dataset. The manuscript is fully ready for formal submission to *Operations Research and Decisions (ORD)*.

