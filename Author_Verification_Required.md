# Author Verification Required Before Direct Submission

**Target Journal:** Operations Research and Decisions (ORD)  
**Paper Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date:** November 14, 2026  
**Final Submission Master Files:**
- Master LaTeX Source: `ORD_Submission_Final.tex` (mirrored to `main.tex` and `ORD_Submission_Source/main.tex`)
- Master Journal PDF: `ORD_Submission_Final.pdf` (mirrored to `ORD_Submission_Final_Validated.pdf`)

---

## 1. Scope and Purpose

This document provides a formal accounting of all experimental data, claims, and editorial refinements made during the final pre-submission audit. It highlights specific technical items, empirical boundary conditions, and solver details that require the authors' final review and sign-off prior to transmission to *Operations Research and Decisions* (ORD).

*Disclaimer:* This review confirms mathematical internal consistency, typographic compliance, and numerical reconciliation against raw experimental data. It does not constitute external acceptance or third-party accreditation.

---

## 2. Items Requiring Final Author Verification and Sign-Off

### Item A — Dataset Provenance and Solver Verification Terminology
- **Details:** The 16,000 instances deposited on Zenodo (DOI: `10.5281/zenodo.21976185`) were generated across 10 designed hardness families and 16 dimensions $n \in [10, 10000]$. Optima were computationally verified using dynamic programming (`numpy-dp-v1`, 11,877 instances), branch-and-cut linear programming via CPLEX 22.1.1 (4,122 instances), and HiGHS 1.11.0 (1 instance: `KB012522`, $n=10,000$, capacity=47,185, `strongly_correlated`). Total solver time across the benchmark is exactly $3,531.90\text{ s}$.
- **Editorial Change:** The manuscript previously characterized this dataset as "certified". This has been refined to **"computationally verified"** or **"exactly solved and computationally verified"** to accurately describe solver certification without implying accreditation by an external statutory authority.
- **Author Sign-off Action:** Verify that the description of computational verification and the exact solver breakdown accurately represent the computational history of the benchmark.

---

### Item B — Feature Pre-Run Extraction and Zero-Leakage Confirmation
- **Details:** The manuscript states:
  > *"No target-derived variables or solver-dependent information are used in feature construction. All features are extracted from the unsolved instance before heuristic or exact optimization."*
- **Verification Performed:** Independent code audit of `compute_instance_features(weights, profits, capacity)` in `ORD_Submission_Revision/code/feature_engineering.py` confirms that all 15 features are strictly computed from the instance tuple $(n, C, \mathbf{w}, \mathbf{p})$ in $O(n)$ time (average latency $65.1\ \mu\text{s}$ per instance). No heuristic outputs, objective values, or solver runtimes are accessed.
- **Author Sign-off Action:** Confirm that the deployed software pipeline in your production or test environment uses only these pre-run descriptors.

---

### Item C — Uncertainty Quantification Limitations (No Theoretical Guarantees)
- **Details:** The manuscript evaluates inter-tree sample standard deviation $\hat{\sigma}(I)$ across $M=100$ CART trees in the Random Forest. Under Leave-One-Family-Out (LOFO) evaluation:
  - Deployed 15-feature model empirical 2-$\sigma$ coverage is **62.41%** (a **32.59 percentage-point deficit** below nominal 95%).
  - Baseline 13-feature model coverage is **55.39%** (a **39.61 percentage-point deficit**).
  - ROC-AUC for detecting residuals $> 2.0\%$ is **0.9474** (deployed) versus **0.6685** (baseline).
- **Editorial Change:** Replaced any phrasing suggesting "safe selection" or "calibrated confidence intervals" with **"risk-aware selection"**, **"empirical disagreement proxy"**, and **"empirical risk score ($\hat{\mu} + 2\hat{\sigma}$)"**. Section 16 Point 2 was updated to:
  > *"The results suggest that standalone point predictions should be supplemented by uncertainty-based risk screening when deploying algorithm selectors under structural distribution shift."*
- **Author Sign-off Action:** Confirm that the paper clearly presents inter-tree dispersion as an empirical heuristic filter rather than a mathematically guaranteed safety bound.

---

### Item D — Runtime Accounting Reconciliation ($275.13\text{ s}$ Total Runtime)
- **Details:** Across all 16,000 benchmark instances under LOFO at tolerance $\tau = 1.0\%$:
  - **Escalated Exact Solvers (8,168 instances, 51.05% escalation):** $273.5717\text{ s} \approx \mathbf{273.57\text{ s}}$.
  - **Online ML Pipeline Overhead (all 16,000 instances):** $1.04\text{ s}$ (feature extraction) $+ 0.14\text{ s}$ (RF inference) $+ 0.01\text{ s}$ (gating logic) $= \mathbf{1.19\text{ s}}$.
  - **Dantzig Efficiency Greedy on Accepted Instances (7,832 instances):** $7,832 \times 46.875\ \mu\text{s} = 0.3671\text{ s} \approx \mathbf{0.37\text{ s}}$.
  - **True Total Policy Runtime:** $273.5717 + 1.19 + 0.3671 = \mathbf{275.13\text{ s}}$.
  - **Net Wall-Clock Savings:** $(3,531.8974 - 275.13) / 3,531.8974 = \mathbf{92.21\%}$.
  - **Net Speedup Factor:** $3,531.8974 / 275.13 = \mathbf{12.84\times}$.
  - **Historical Pre-Audit Baseline (13-feature):** $279.31\text{ s}$ ($12.65\times$ speedup, $92.09\%$ time saved).
  - *Standalone Tri-Heuristic Portfolio:* Runs in $1.60\text{ s}$ total across 16,000 instances ($100.0\ \mu\text{s}$/instance), achieving a $0.2368\%$ average gap ($2,207.44\times$ speedup) with zero exact calls. It is evaluated as an independent zero-exact-solver budget alternative and is **not** executed by the primary gating policy.
- **Author Sign-off Action:** Verify that the $275.13\text{ s}$ end-to-end accounting and the role of the tri-heuristic portfolio match your experimental records.

---

### Item E — Classification Framing: Primary Safety F1 vs. Diagnostic F1
- **Details:** At tolerance $\tau = 1.0\%$, the positive class represents instances requiring exact solver escalation ($\Delta(I) > 1.0\%$, $N_{\text{pos}} = 3,092$, 19.33% of the benchmark).
  - **Deployed 15-Feature Policy:** $\text{TP} = 2,959, \; \text{FP} = 5,209, \; \text{FN} = 133, \; \text{TN} = 7,699$.
    - $\text{Safety Recall} = 2,959 / 3,092 = \mathbf{95.70\%}$ (intercepts 95.70% of all dangerous instances).
    - $\text{Safety Precision} = 2,959 / 8,168 = \mathbf{36.23\%}$.
    - $\mathbf{\text{Safety F1} = 0.5256}$.
  - **Baseline 13-Feature Policy:** $\text{TP} = 2,900, \; \text{FP} = 5,246, \; \text{FN} = 192, \; \text{TN} = 7,662$.
    - $\text{Safety Recall} = 93.79\%, \; \text{Safety Precision} = 35.60\%, \; \mathbf{\text{Safety F1} = 0.5161}$.
  - **Exploratory Balanced Diagnostic F1:** In early diagnostic evaluations where false alarms and safety escapes were given equal artificial weighting, the models achieved $\mathbf{0.6798}$ (15-feature deployed) and $\mathbf{0.6721}$ (13-feature baseline).
- **Author Sign-off Action:** Confirm approval of designating Safety F1 ($0.5256$) as the primary operational metric in Table 8 and Section 14.1, with balanced diagnostic F1 ($0.6798$) documented in the text note.

---

### Item F — Author Metadata & Affiliations
- **Corresponding Author:** Mithun Surya K. Y.* (`mithunsurya1313@gmail.com`)
- **Co-Authors:** Akarshana S. (`akarshanasankar@gmail.com`), Dr. G. Uma Vetri Selvi
- **Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India.
- **Author Sign-off Action:** Confirm author list, email addresses, and departmental affiliation on Page 1.
