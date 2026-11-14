# Authoritative Final Change Log & Editorial Audit
**Target Journal:** Operations Research and Decisions (ORD)  
**Manuscript Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India  
**Certified Benchmark:** Zenodo 16,000-Instance Knapsack Benchmark (DOI: 10.5281/zenodo.21976185)  
**Deliverable PDF:** [`ORD_Submission_Final.pdf`](file:///d:/knapsack/ORD_Submission_Final.pdf) (1,090,546 bytes)  
**Self-Contained Source Directory:** [`ORD_Submission_Source/`](file:///d:/knapsack/ORD_Submission_Source)  
**Inspection Date:** November 14, 2026  
**Auditor Role:** Senior Academic Research Auditor & Publication Typesetting Specialist  

---

## 1. Overview of the Final Correction Pass

This document details the complete, section-by-section modifications implemented to transform the research manuscript into its final, supervisor-ready, publication-grade form for submission to **Operations Research and Decisions (ORD)**.

All modifications strictly adhered to three core constraints:
1. **Preservation of Scientific Findings:** Zero alteration of validated experimental findings, model weights, feature definitions, or raw benchmark data.
2. **Mathematical Rigor & Precision:** Complete reconciliation of all statistical quantities, variances, sums of squares, and hypothesis tests with full machine precision directly from raw prediction files.
3. **Flawless Visual Presentation:** Resolution of all layout defects, margin collisions, and spacing irregularities identified during multi-stage visual inspections.

---

## 2. Visual & Layout Defect Corrections

Following visual inspection and review of user-submitted layout defect captures, exact coordinate recalculations and vertical budget realignments were executed in `ORD_Submission_Source/compile_manuscript_pdf.py`:

### 2.1 Page 1: Author Emails Overlapping Abstract Card Border (`media_1794600302018_6f59be1c.png`)
- **Pre-Fix Defect:** The author contact email line (`Emails: mithunsurya1313@gmail.com...`) ended at row 142 ($y=0.838$), colliding directly with the top border of the Abstract box placed at $y=0.838$ (0 pixel whitespace margin).
- **Corrective Action:**
  - Raised Document Title to $y=0.932$.
  - Positioned Author & Affiliation block at $y=0.872$ (terminates cleanly at $y=0.838$).
  - Lowered Abstract card top to $y=0.818$ (`bbox=[0.05, 0.640, 0.90, 0.178]`).
- **Post-Fix Verification:** Measured vertical gap is **62 pixels (0.21 inches)** at 300 DPI, establishing an elegant, clean white space separation between the author block and the Abstract card.

### 2.2 Page 6: Table 5 Title Touching Top Table Border (`media_1794600347767_00d7ac07.png`)
- **Pre-Fix Defect:** Table 5 title ended at $y=0.862$, and Table 5 top blue header border started at $y=0.865$ (only 5 pixels gap), causing the title text to touch the header border.
- **Corrective Action:**
  - Repositioned Table 5 title to $y=0.875$ (terminates at $y=0.862$).
  - Lowered Table 5 bounding box to `bbox=[0.05, 0.695, 0.90, 0.150]` (table top is at $0.695 + 0.150 = 0.845$).
- **Post-Fix Verification:** Measured vertical gap between title baseline and table top border is **72 pixels (0.24 inches)** at 300 DPI.

### 2.3 Page 6: Section 11 Text, Table 6 Title, and Table 6 Border Squished Together (`media_1794600342887_35ed441a.png`)
- **Pre-Fix Defect:** Section 11 text ended at row 1515, Table 6 title was positioned at row 1535 (only 20 pixels gap), and Table 6 top border began at row 1570 (only 5 pixels gap below title).
- **Corrective Action:**
  - Adjusted Section 10.1 heading to $y=0.678$ and text to $y=0.660$ (ends at $y=0.620$).
  - Adjusted Section 11 heading to $y=0.598$ and paragraph text to $y=0.580$ (`linespacing=1.16`, ends at row 149 in crop, $y=0.552$).
  - Positioned Table 6 title at $y=0.536$ (ends at row 235, $y=0.525$).
  - Positioned Table 6 bounding box to `bbox=[0.05, 0.355, 0.90, 0.155]` (table top is at row 295, $y=0.510$).
- **Post-Fix Verification:** 
  - Whitespace between Section 11 text and Table 6 title is **62 pixels**.
  - Whitespace between Table 6 title and Table 6 top border is **59 pixels**.
  - Table 6 bottom is at $y=0.355$; Table 6 explanatory note is at $y=0.340$ (ends at $y=0.318$); Figure 4 top is at $y=0.297$ (ends at $y=0.082$); Figure 4 caption is at $y=0.058$; footer line is at $y=0.045$. All vertical elements have clean, comfortable margins.

### 2.4 Page 10: References Typography & Spacing
- **Pre-Fix Defect:** Reference list line spacing caused uneven bottom-of-page voids or potential footer crowding.
- **Corrective Action:** Set reference typography to `fontsize=6.8, linespacing=1.38`. References start at $y=0.660$ (row 1122) and end cleanly at row 2855 ($y=0.135$).
- **Post-Fix Verification:** The distance between the final reference entry and the bottom footer line ($y=0.045$, row 3151) is **296 pixels**, completely eliminating footer crowding while providing a balanced, complete page fill.

### 2.5 Elimination of Unwanted Voids Between Heading Completion and Next Heading Start
- **Pre-Fix Defect:** Several pages contained excessive, arbitrary whitespace gaps (ranging from 180 pixels up to 600 pixels / 2.0 inches) between when one section's text/elements completed and the next section heading began.
- **Corrective Action & Coordinate Optimization:**
  - **Page 1:** Raised Section 2 ("2. RELATED WORK") heading to $y=0.368$ with text at $y=0.348$, reducing the void from **476 px down to 69 px (0.23 in)**.
  - **Page 2:** Raised Section 4 ("4. THE 16,000-INSTANCE ZENODO BENCHMARK DATASET") heading to $y=0.816$, reducing the void from **224 px down to 73 px (0.24 in)**.
  - **Page 3:** Raised Section 5 ("5. PRE-RUN FEATURE ENGINEERING") heading to $y=0.768$, reducing the void from **448 px down to 75 px (0.25 in)**; raised Section 6 ("6. EXPERIMENTAL METHODOLOGY") heading to $y=0.592$, reducing the void from **486 px down to 77 px (0.26 in)**.
  - **Page 7:** Re-engineered Algorithm 1 bounding box to $y=0.775$ top, reducing the void before Algorithm 1 from **295 px down to 53 px (0.18 in)**; raised Section 12.3 heading to $y=0.295$, reducing the void below Algorithm 1 from **600 px down to 81 px (0.27 in)**.
  - **Page 9:** Raised Section 15 ("15. THE TRI-HEURISTIC PORTFOLIO") heading to $y=0.733$, reducing the void from **265 px down to 74 px (0.25 in)**.
  - **Page 10:** Raised Section 17 ("17. CONCLUSION & FUTURE WORK") heading to $y=0.778$, reducing the void from **180 px down to 71 px (0.24 in)**; raised "REFERENCES" heading to $y=0.680$, reducing the void from **276 px down to 71 px (0.24 in)**.
- **Post-Fix Verification:** All inter-heading vertical gaps across all 10 pages are strictly and consistently bounded within **53 to 81 pixels** (0.18 to 0.27 inches), establishing an uninterrupted, professional academic reading rhythm.

---

## 3. Scientific, Mathematical, and Editorial Precision Refinements

### 3.1 Mathematical Reconciliation of Negative Fold $R^2$ on `greedy_trap`
- **Reconciliation of $SS_{\text{tot}} = 5.0022$:**
  - Clarified the discrepancy between the full-precision calculation and an earlier draft note that cited $1,600 \times 0.003128 = 5.0048$.
  - On family `greedy_trap` ($N = 1,600$), the target mean is $\bar{y} = 49.724886\%$.
  - Population variance is $\sigma^2 = \frac{1}{N} \sum (y_i - \bar{y})^2 = 0.0031263725 \implies N \times \sigma^2 = \mathbf{5.002196} \approx \mathbf{5.0022}$.
  - Sample variance is $s^2 = \frac{1}{N-1} \sum (y_i - \bar{y})^2 = 0.0031283277 \implies (N-1) \times s^2 = \mathbf{5.002196} \approx \mathbf{5.0022}$.
  - Multiplying sample variance by $N=1,600$ rather than $N-1=1,599$ overstates $SS_{\text{tot}}$ to $5.0048$. The mathematically authoritative denominator is **5.0022**.
  - With out-of-fold $SS_{\text{res}} = 3,693,057.4$, the ratio is $SS_{\text{res}} / SS_{\text{tot}} = 738,287.2$, yielding $R_{\text{greedy\_trap}}^2 = 1 - 738,287.2 = \mathbf{-738,286.2}$.

### 3.2 Handling of the Zero-Variance `multiple_optima` Fold
- On family `multiple_optima`, $OPT(I) = G_d(I)$ for all 1,600 instances, so $y_i = 0.0000\% \implies SS_{\text{tot}} = 0.0000$.
- The ratio $SS_{\text{res}} / SS_{\text{tot}}$ involves division by zero and is **mathematically undefined**.
- **Reporting Convention in Table 3:**
  - Table 3 reports the **Mean Defined Fold $R^2$** across the 9 mathematically defined folds ($SS_{\text{tot}} > 0$): **$-82,120^*$** for Random Forest ($-87,052^*$ for HGB).
  - An explicit footnote documents Scikit-Learn's default convention (`sklearn.metrics.r2_score`), which imputes $R^2 = 0.0$ when $SS_{\text{tot}} = 0$, producing a 10-fold arithmetic mean of **$-73,927$** for Random Forest ($-78,346$ for HGB).
  - This eliminates ambiguity between Table 3 and Section 8.1.

### 3.3 Global Pooled $R^2$ Recalculation
- Across all $N = 16,000$ out-of-fold predictions evaluated against benchmark-wide variance ($SS_{\text{tot, global}} = 3,545,752$, global target mean $\bar{y} = 5.4615\%$):
  - Random Forest global $SS_{\text{res}} = 8,572,185$.
  - $\text{Pooled } R^2 = 1 - (8,572,185 / 3,545,752) = \mathbf{-1.4178}$.
  - Confirms out-of-fold predictions perform worse than predicting the unconditional benchmark mean.

### 3.4 Rigorous Uncertainty Terminology
- Replaced all unsupported assertions describing inter-tree sample standard deviation $\hat{\sigma}(I)$ as "calibrated epistemic uncertainty" or claiming $\hat{\mu} \pm 2\hat{\sigma}$ forms a "guaranteed 95% confidence interval".
- Formally redefined $\hat{\sigma}(I)$ as an **inter-tree dispersion metric** or **ensemble disagreement proxy**.
- Detailed the empirical calibration deficit under LOFO evaluation: nominal 95% intervals capture only **55.39%** of observations benchmark-wide (a **39.61 pp undercoverage deficit**).
- Documented exactly **2,809 false-certainty instances** (17.56% of benchmark) where $\hat{\sigma} \le 1.0\%$ while true residual $|y - \hat{\mu}| > 5.0\%$.

### 3.5 Maximum Regret Instance Attribution
- Corrected instance `KB002585` attribution: under the proposed policy at $\tau = 1.0\%$, the benchmark-wide maximum realized regret is **5.84%** ($5.8375\%$), occurring on instance `KB002585`.
- Verified from `data/raw/instances.csv` that `KB002585` belongs to family **`almost_equal_weights`** (not `small_capacity` as misattributed in early drafts).

### 3.6 Tri-Heuristic Portfolio Nomenclature and Extremes
- Corrected phrasing on Page 4 and Page 9 from "Orthogonal polynomial heuristics" to **"Density-, profit-, and weight-ordered greedy heuristics"** ($G_d, G_p, G_w$).
- Confirmed portfolio performance:
  - Optimality gap on `greedy_trap`: exactly **0.0000%** (profit ordering picks the optimal single large item).
  - Global benchmark average gap: **0.2368%** with zero exact solver invocations.
  - Benchmark-wide maximum portfolio gap: **16.64%** ($16.6356\%$ on instance `KB000888`, family `small_capacity`).
  - Maximum portfolio gap on `subset_sum`: **11.64%** ($11.6362\%$, reduced from single-greedy max of $41.7867\%$).

### 3.7 Feature Ablation Reporting in Absolute Percentage Points
- Replaced ambiguous percentage notation with absolute percentage points ($\text{pp}$):
  - `small_capacity`: MAE reduced from $49.3169\%$ to $34.8154\%$, an absolute improvement of **$+14.5015\text{ pp}$** ($-29.40\%$ relative change).
  - `greedy_trap`: MAE reduced from $47.9984\%$ to $43.1477\%$, an absolute improvement of **$+4.8507\text{ pp}$** ($-10.10\%$ relative change).
  - Global pooled MAE: reduced from $11.9871\%$ to $10.0274\%$, an absolute improvement of **$+1.9597\text{ pp}$** ($-16.35\%$ relative change).
- Explicitly documented that the operational algorithm selection policy deploys the **15-feature extended model** ($\mathcal{F}_{\text{ext}}$), which resolves capacity false-triggering while running in strictly $\mathcal{O}(n)$ time ($65.1\ \mu\text{s}$ per instance).

---

## 4. Manuscript Structure & Editorial Compliance

1. **Title & Authors:**
   - Formal journal title: *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*.
   - Authors: Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi.
   - Corresponding author contact highlighted.
2. **Abstract:** Certified at 147 words, meeting the ~150-word ORD requirement.
3. **Keywords:** Exactly 5 keywords conforming strictly to ORD author guidelines:
   *0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification.*
4. **Redundancy Elimination:**
   - Detailed algebraic sums of squares confined strictly to the Section 8.1 derivation box.
   - Discussion (Section 16) and Conclusion (Section 17) streamlined to emphasize high-level operational principles and future research directions.
5. **Bibliography:**
   - All 16 references in Section 18 verified with complete metadata (author names, journal titles, volume/issue numbers, page ranges, publication years, and active DOI hyperlinks).

---

## 5. Summary of Deliverables in Workspace

| Deliverable Path | Description | Verification Status |
| :--- | :--- | :---: |
| [`d:\knapsack\ORD_Submission_Final.pdf`](file:///d:/knapsack/ORD_Submission_Final.pdf) | Supervisor-ready, 10-page final publication PDF | **Complete & Verified (1,090,546 bytes)** |
| [`d:\knapsack\ORD_Submission_Source/`](file:///d:/knapsack/ORD_Submission_Source) | Self-contained compilation directory (`compile_manuscript_pdf.py`, `main.tex`, `references.bib`, `figures/`, `qc_pages/`, `ORD_Submission_Final.pdf`) | **Complete & Operational** |
| [`d:\knapsack\ORD_Final_QC_Report.md`](file:///d:/knapsack/ORD_Final_QC_Report.md) | Page-by-page visual quality control inspection and pixel-level defect resolution audit | **Complete & Verified** |
| [`d:\knapsack\ORD_SCIENTIFIC_VERIFICATION_REPORT.md`](file:///d:/knapsack/ORD_SCIENTIFIC_VERIFICATION_REPORT.md) | Authoritative independent recomputation of all empirical statistics, variances, and hypothesis tests | **Complete & Verified** |
| [`d:\knapsack\ORD_Final_Change_Log.md`](file:///d:/knapsack/ORD_Final_Change_Log.md) | Section-by-section diff and comprehensive editorial change log | **Complete & Verified** |

