# Pre-Supervisor Sign-Off Verification Checklist

**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India  
**Date of Checklist:** November 14, 2026  
**Final Status Determination:** **STATUS A: READY FOR SUPERVISOR REVIEW.**

---

## 1. Mandatory Audit Criteria Checklist

| # | Scientific / Editorial Verification Criterion | Target Standard | Final Audit Status |
| :-: | :--- | :--- | :---: |
| **1** | **Dataset Integrity** | 16,000 certified instances, 16 dimensions, 10 families, zero modification of raw data | **VERIFIED** |
| **2** | **Zero-Optimum Audit** | Instance `KB000838` audited; $\text{OPT} = G_d = 0$, Absolute Regret $= \$0$, $\Delta = 0.0\%$; sensitivity $< 0.00035\%$ | **VERIFIED** |
| **3** | **Fold $R^2$ Derivation** | Single-fold $R^2 = -738,287$ on `greedy_trap`, 10-fold average fold $R^2 = -73,927$, and Pooled $R^2 = -1.4178$ mathematically derived | **VERIFIED** |
| **4** | **Unit of Analysis** | 10 fixed designed families treated as structural stress tests; no pseudoreplication; exact Wilcoxon tests | **VERIFIED** |
| **5** | **Feature Ablation Improvements** | Reported in absolute percentage points (+14.50 pp `small_capacity`, +4.84 pp `greedy_trap`, +1.96 pp pooled) alongside relative percentages | **VERIFIED** |
| **6** | **Uncertainty Calibration** | Labelled as Calibration Status; undercoverage and overcoverage documented; 2,809 false certainty cases; ROC-AUC Undefined* on single-class folds | **VERIFIED** |
| **7** | **Outlier Check Terminology** | Defined as coordinate-wise feature-range bounding-box check; explicitly noted as not a multidimensional convex hull | **VERIFIED** |
| **8** | **Risk Score Terminology** | Renamed from "upper confidence bound" to "heuristic risk score" $R_2(I) = \hat{\mu} + 2\hat{\sigma}$ | **VERIFIED** |
| **9** | **Heuristic Portfolios** | Corrected phrase "orthogonal polynomial heuristics" to "complementary greedy heuristics" | **VERIFIED** |
| **10** | **Portfolio Worst-Case Limits** | Max gap of 16.64% (`KB000888`) and 5.63% violation rate reported; empirical strength distinguished from mathematical guarantee | **VERIFIED** |
| **11** | **Runtime Claims** | 92.09% net wall-clock saving independently reproduced; ML pipeline consumes 74.67 $\mu$s/instance (0.034% of exact solver) | **VERIFIED** |
| **12** | **Routing F1 Reconciled** | Safety Classification F1 $= 0.5161$ ($\text{Recall} = 93.79\%$) and exploratory balanced F1 $= 0.6721$ fully derived with confusion matrix | **VERIFIED** |
| **13** | **Abstract & Keywords** | Abstract is exactly 147 words (~150 words); keywords strictly limited to 5 | **VERIFIED** |
| **14** | **Figure Vector Format** | All 6 figures verified as valid EPS vector files in `figures/eps/` | **VERIFIED** |
| **15** | **Bibliography Verification** | All 16 references verified with active DOIs and in-text citations | **VERIFIED** |
| **16** | **Page Count & Visual Balance** | Exactly 10 numbered pages; zero overlapping text, captions, or table cells | **VERIFIED** |
| **17** | **Authorship & Affiliation** | Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi, PSG College of Technology preserved | **VERIFIED** |
| **18** | **Strict Non-Submission** | Manuscript is NOT submitted to ORD; halted at internal supervisor review | **VERIFIED** |

---

## 2. Inventory of Final Deliverables

All supervisor-ready artifacts are archived in `ORD_Submission_Revision/final_review_package/`:
1. `FINAL_REVISED_MANUSCRIPT.pdf` (Complete 10-page supervisor-ready PDF, 978,938 bytes)
2. `FINAL_REVISED_MANUSCRIPT.tex` (Master LaTeX source synchronized with all audited results)
3. `references.bib` (Complete 16-reference BibTeX database)
4. `FINAL_NUMERICAL_AUDIT.md` (Exhaustive numerical audit and provenance report)
5. `FINAL_REFERENCE_VERIFICATION.md` (Verification of all 16 references against ORD standards)
6. `ORD_COMPLIANCE_REPORT.md` (Author instructions compliance checklist)
7. `PAGE_BY_PAGE_VISUAL_REVIEW.md` (Page-by-page visual inspection of all 10 pages)
8. `FINAL_CHANGELOG.md` (Itemized changelog of all scientific and formatting enhancements)
9. `FINAL_REPRODUCIBILITY_REPORT.md` (Full reproducibility log from raw data to paper tables)
10. `FINAL_PRE_SUPERVISOR_CHECKLIST.md` (This pre-supervisor sign-off verification checklist)

---

## 3. Final Decision Status

**STATUS A: READY FOR SUPERVISOR REVIEW.**

The research manuscript and reproducibility bundle meet all scientific, statistical, and typesetting requirements for submission to Operations Research and Decisions, subject to final review and approval by the research supervisor.
