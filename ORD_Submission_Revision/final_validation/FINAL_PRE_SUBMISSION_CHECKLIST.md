# Final Pre-Submission Checklist: Operations Research and Decisions (ORD)

**Manuscript Title:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India  
**Target Journal:** *Operations Research and Decisions* (ORD), Faculty of Management, Wrocław University of Science and Technology  
**Audit & Verification Date:** November 2026  
**Final Status:** **VERIFIED & READY FOR SUPERVISOR REVIEW** (Submission on hold pending author sign-off)

---

## 1. Scientific & Mathematical Rigor

| Item # | Verification Criteria | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **A.1** | **Target Formulation Agreement:** Target percentage optimality gap $\Delta(I) = 100 \times (OPT(I) - G(I)) / OPT(I)$ verified against certified dataset values. | **PASSED** | Arithmetic agreement confirmed to $< 5 \times 10^{-11}$ across all 16,000 instances (`test_mathematical_validation.py`). |
| **A.2** | **Zero-Optimum Instance Handling:** Instance `KB000838` ($OPT=0, G=0$) explicitly documented with $R=0$ and $\Delta=0.0\%$. | **PASSED** | Documented in Section 3.3 of manuscript and `audit/data_validation_report.md`. |
| **A.3** | **Regime Sensitivity Invariance:** Sensitivity analysis comparing Regime A ($N=16,000$) and Regime B ($N=15,999$) evaluated. | **PASSED** | Discrepancy $< 0.00035\%$ across all metrics; confirmed invariant (`zero_opt_sensitivity.csv`). |
| **A.4** | **Avoidance of Pseudoreplication:** Avoid treating all 16,000 synthetic instances as independent replications. | **PASSED** | Section 6.1 explicitly identifies the $K=10$ fixed designed families as the primary unit of statistical analysis. |
| **A.5** | **Exact Family-Level Non-Parametric Tests:** Paired comparisons evaluated using exact non-parametric tests rather than large-$N$ asymptotic tests. | **PASSED** | Exact two-sided Wilcoxon signed-rank test reported: $W=17.0, p=0.3223$, rank-biserial $r_{\text{rb}}=+0.3818$ (`family_level_paired_tests.csv`). |
| **A.6** | **Honest Ablation Reporting:** Scientific acknowledgment that overall 10-family ablation difference is not statistically significant at $\alpha=0.05$. | **PASSED** | Section 10 explicitly reports $p=0.3223$, highlighting that gains are localized to `small_capacity` (+14.50 pp absolute, -29.40% relative) and `greedy_trap` (+4.84 pp absolute, -10.10% relative) without general degradation. |

---

## 2. Feature Integrity & Zero Data Leakage

| Item # | Verification Criteria | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **B.1** | **Pre-Run Feature Availability:** All 15 features extractable strictly in $O(n)$ time prior to heuristic or solver execution. | **PASSED** | Verified in `code/feature_engineering.py` and `code/leakage_audit.py`. |
| **B.2** | **Automated Leakage Certification:** Automated scanner certifies zero target, solver, or post-run variable leakage. | **PASSED** | Certified 0 forbidden identifier matches and 0 suspicious correlations ($|r| > 0.95$) with target (`audit/feature_audit.md`). |
| **B.3** | **Outlier Check Nomenclature:** Coordinate-wise $[\min, \max]$ check strictly named as "Feature-Range Outlier Check" (bounding-box). | **PASSED** | Corrected throughout text, code, and methodology documents; no false claims of multidimensional convex hull. |
| **B.4** | **No Test Information in Preprocessing:** Quantiles, standardizations, and bounds calculated strictly on training folds. | **PASSED** | Certified zero test-fold contamination in all cross-validation loops (`lofo_experiment.py`, `random_split_experiment.py`). |

---

## 3. Computational Reproducibility & Multi-Seed Validation

| Item # | Verification Criteria | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **C.1** | **Three-Tier Provenance Tracking:** Distinction maintained between Original Manuscript, Exploratory, and Final Validated results. | **PASSED** | Partitioned and documented in `FINAL_RESULTS_TABLES.md` and `random_split_provenance_comparison.csv`. |
| **C.2** | **Multi-Seed In-Distribution Evaluation:** 5 independent random splits ($S=0,1,2,3,4$) with Student's $t$ 95% confidence intervals. | **PASSED** | RF MAE: $0.4104 \pm 0.0231\%$, CI $[0.3818, 0.4391]$, $R^2 = 0.9887 \pm 0.0014$ (`random_split_summary.csv`). |
| **C.3** | **Individual Prediction Preservation:** Every prediction across all seeds and folds persisted to disk. | **PASSED** | Preserved in `results/predictions/random_split_predictions.csv` and `lofo_predictions.csv`. |
| **C.4** | **End-to-End Timing Overhead Measurement:** Full pipeline microbenchmarked on identical hardware. | **PASSED** | Measured: Offline training $4.11$s, Feature extraction $65.1\ \mu\text{s}$, ML inference $8.95\ \mu\text{s}$, Routing $0.62\ \mu\text{s}$ (`timing_microbenchmark.csv`). |
| **C.5** | **Net Wall-Clock Savings Verification:** Distinguish net wall-clock time saved from theoretical solver-only time saved. | **PASSED** | Independently confirmed: Net wall-clock time saved is **$92.09\%$** ($12.65\times$ speedup); theoretical solver time saved is **$92.14\%$**. |

---

## 4. Uncertainty Calibration & Decision Support Integrity

| Item # | Verification Criteria | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **D.1** | **Empirical Uncertainty Coverage Evaluation:** Inter-tree standard deviation evaluated for empirical 2-sigma coverage under LOFO. | **PASSED** | Empirical coverage is **$55.39\%$** (coverage deficit **$39.61\%$** vs. nominal 95% target) (`uncertainty_calibration_summary.csv`). |
| **D.2** | **False Certainty Case Auditing:** Severe underestimation cases where $\hat{\sigma} \le 1.0\%$ but error $> 5.0\%$ logged. | **PASSED** | Exactly **2,809 instances (17.56%)** cataloged and analyzed in Section 11 and `false_certainty_cases.csv`. |
| **D.3** | **Uncertainty Error Detection ROC-AUC:** Error detection discriminative ability assessed. | **PASSED** | Global ROC-AUC is **$0.6685$** (exceeds $0.96$ on non-adversarial families). |
| **D.4** | **Operational Gating Verification:** Decision logic evaluated at $\tau = 1.0\%$ across all 16,000 instances. | **PASSED** | Escalation rate: 50.91%, Mean realized gap: 0.0463%, Violations: 1.20% (192 instances) (`algorithm_selection_summary.csv`). |
| **D.5** | **Tri-Heuristic Portfolio Limitations:** Explicit reporting of worst-case regret on combinatorial structures. | **PASSED** | Neutralizes single-item greedy traps ($0.0\%$ gap); benchmark-wide maximum gap is **$16.64\%$** (on `small_capacity`); reduces `subset_sum` single-greedy maximum gap from **$41.79\%$** to **$11.64\%$**; reported honestly in Section 14. |

---

## 5. Journal Formatting & ORD Author Instructions Compliance

| Item # | Verification Criteria | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **E.1** | **Authorship & Affiliation Preservation:** Exact authors, affiliations, and contact emails preserved without alterations or synthetic IDs. | **PASSED** | Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi, PSG College of Technology (`manuscript/main.tex`). |
| **E.2** | **Aims & Scope Alignment:** Problem formulation, algorithm selection, and heuristic evaluation aligned with ORD's scope. | **PASSED** | Rigorous focus on operational decision support, mathematical programming, and computational discrete optimization. |
| **E.3** | **Manuscript Structure:** Comprehensive 16-section structure covering formulation, dataset, feature audit, experiments, ablation, timing, and discussions. | **PASSED** | Cleanly formatted in `manuscript/main.tex` and synchronized to `submission_revision/main.tex`. |
| **E.4** | **Standalone PDF Compilation:** PDFs compile cleanly without external compiler crashes or missing dependencies. | **PASSED** | Compiled via `compile_manuscript_pdf.py` to `submission_revision/revised_manuscript.pdf` and `submission_initial/ORD_initial_submission.pdf`. |
| **E.5** | **Figure & Table Cross-Referencing:** All 6 figures and 8 tables properly labeled, numbered, and cited in text. | **PASSED** | All figures and tables cross-referenced in LaTeX and listed in project documentation. |
| **E.6** | **Reference Verification:** All cited references are verified, accurately formatted, and capped at $\le 35$ entries. | **PASSED** | 15 verified, classic and contemporary citations in `references.bib`. |

---

## 6. Pre-Submission Package Inventory

The complete submission package is organized in `ORD_Submission_Revision/`:

```
ORD_Submission_Revision/
├── manuscript/
│   ├── main.tex                    # Authoritative 16-section LaTeX manuscript source
│   └── references.bib              # Clean, verified BibTeX bibliography
├── submission_revision/
│   ├── main.tex                    # Synchronized submission-ready LaTeX source
│   ├── references.bib              # Synchronized BibTeX references
│   ├── revised_manuscript.pdf      # High-resolution compiled publication PDF
│   └── figures/                    # Publication figures (.eps, .pdf, .png)
├── submission_initial/
│   └── ORD_initial_submission.pdf  # Archival initial PDF package
├── figures/                        # High-resolution vector & raster figures (300 DPI)
├── code/                           # 100% reproducible Python experimental codebase
│   ├── config.py
│   ├── data_loader.py
│   ├── target_calculation.py
│   ├── feature_engineering.py
│   ├── exact_solver.py
│   ├── model_training.py
│   ├── random_split_experiment.py
│   ├── lofo_experiment.py
│   ├── statistical_analysis.py
│   ├── uncertainty_estimation.py
│   ├── algorithm_selection.py
│   ├── visualization.py
│   ├── leakage_audit.py
│   ├── run_all.py
│   └── tests/                      # Automated validation test suite (100% pass)
├── results/                        # Authoritative raw metrics, predictions & summary tables
├── audit/                          # Scientific audit reports & validation plans
└── final_validation/               # Authoritative deliverables for supervisor sign-off
    ├── FINAL_REPRODUCIBILITY_REPORT.md
    ├── FINAL_RESULTS_TABLES.md
    ├── ALGORITHM_SELECTION_METHODOLOGY.md
    └── FINAL_PRE_SUBMISSION_CHECKLIST.md
```

---

## 7. Supervisor Review and Sign-Off Status

- **Codebase and Data Audit:** **COMPLETE & CERTIFIED**
- **Statistical and Experimental Validation:** **COMPLETE & CERTIFIED**
- **Manuscript Text and Tables:** **UPDATED & SYNCHRONIZED**
- **PDF Compilation:** **SUCCESSFUL**
- **Action Taken:** **SUBMISSION HALTED**. The project is placed in a finalized, verified state ready for supervisor review. No submission to the journal portal will occur without explicit, separate authorization.
