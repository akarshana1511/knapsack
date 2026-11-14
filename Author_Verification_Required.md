# Author Verification Required Before Direct Submission

**Target Journal:** Operations Research and Decisions (ORD)  
**Paper Title:** Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift  
**Authors:** Mithun Surya K. Y.*, Akarshana S., Dr. G. Uma Vetri Selvi  
**Date:** November 14, 2026  

This document outlines key technical decisions and verified findings requiring the authors' final sign-off prior to submitting the manuscript to *Operations Research and Decisions*.

---

### 1. Model Configuration Harmonization (13-Feature Baseline vs. 15-Feature Deployed Policy)
- **Scientific Audit Finding:**  
  In earlier manuscript revisions:
  - Table 6 (Uncertainty Calibration) evaluated the 13-feature baseline model ($\mathcal{F}_{\text{base}}$), showing 55.39% coverage and 0.6685 ROC-AUC.
  - Section 12.1 stated that the operational policy deployed the 15-feature model ($\mathcal{F}_{\text{ext}} = \mathcal{F}_{\text{base}} \cup \{\kappa_{\text{avg}}, \kappa_{\max}\}$).
  - Table 8 (Operational Performance) reported metrics computed from the 13-feature baseline (50.91% escalation, 0.0463% gap, 1.20% violations [192 instances], 279.30s time).
- **Action Taken in Validated Manuscript:**  
  We have harmonized both Table 6 and Table 8 to evaluate the **deployed 15-feature model ($\mathcal{F}_{\text{ext}}$)**, which is the model actually recommended for production deployment:
  - **Table 6 (15-Feature Calibration):** Global empirical coverage is **62.41%** (a $-32.59\text{ pp}$ deficit below nominal 95%), mean dispersion $\hat{\sigma}$ is **3.86%**, false-certainty instances drop by **83.2%** from 2,809 down to **471 instances (2.94%)**, and ROC-AUC surges to **0.9474**.
  - **Table 8 (15-Feature Policy at $\tau = 1.0\%$):** Escalation rate is **51.05%** (8,168 / 16,000 instances), realized optimality gap is **0.0370%**, tolerance violations drop from 192 down to **133 instances (0.83%)**, total policy runtime is **275.13 s** (**12.84x speedup**, saving **92.21%** of wall-clock time), and Safety F1 is **0.5256** (Safety Recall **95.70%**, Precision **36.23%**).
  - The baseline 13-feature metrics (55.39% coverage, 2,809 false certainty cases, 1.20% violations, 0.5161 F1) are preserved in the text, table notes, and `Numerical_Reconciliation.csv` for head-to-head transparency.
- **Author Verification Action:**  
  Confirm approval of presenting the 15-feature deployed model as primary in Table 6 and Table 8, with the 13-feature baseline documented as an ablation reference.

---

### 2. Exact Solver Accounting & HiGHS Singleton Instance
- **Scientific Audit Finding:**  
  Audit of `data/raw/instances.csv` verified that 11,877 instances were solved via Dynamic Programming (`numpy-dp-v1`), 4,122 instances were solved via AMPL CPLEX 22.1.1, and exactly 1 instance (`KB012522`, $n=10,000$, capacity=47,185, `strongly_correlated`) was solved via AMPL HiGHS 1.11.0. Total solver time is exactly 3,531.90 seconds.
- **Action Taken in Validated Manuscript:**  
  Unified solver descriptions to: *"Dynamic programming (numpy-dp-v1, 11,877 instances) and branch-and-cut linear programming via CPLEX 22.1.1 (4,122 instances) and HiGHS 1.11.0 (1 instance, KB012522)."* Tables 7 and 8 label this as `Exact Optimization (DP / CPLEX / HiGHS)`.
- **Author Verification Action:**  
  Confirm this solver nomenclature.

---

### 3. Classification Framing: Primary Safety F1 vs. Diagnostic F1
- **Scientific Audit Finding:**  
  At tolerance $\tau = 1.0\%$, the positive class represents instances requiring exact escalation ($\Delta(I) > 1.0\%$, $N_{\text{pos}} = 3,092$).
  - For the deployed 15-feature policy: $\text{TP} = 2,959, \text{FP} = 5,209, \text{FN} = 133, \text{TN} = 7,699$.
  - **Safety Recall:** $2,959 / 3,092 = 95.70\%$
  - **Safety Precision:** $2,959 / 8,168 = 36.23\%$
  - **Safety F1:** $0.5256$
  - *(Exploratory balanced/diagnostic classification weighting yields F1 = 0.6798).*
- **Action Taken in Validated Manuscript:**  
  Table 8 and Section 14.1 present Safety F1 ($0.5256$) as primary, with the balanced diagnostic F1 ($0.6798$) documented in the text note.
- **Author Verification Action:**  
  Confirm that Safety F1 ($0.5256$) correctly reflects your intended operational evaluation.

---

### 4. Author Information & Affiliations
- **Corresponding Author:** Mithun Surya K. Y.* (`mithunsurya1313@gmail.com`)
- **Co-Authors:** Akarshana S. (`akarshanasankar@gmail.com`), Dr. G. Uma Vetri Selvi
- **Affiliation:** Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India.
- **Author Verification Action:**  
  Please review the author block on Page 1 of `ORD_Submission_Final_Validated.pdf` to confirm spelling and affiliation details.

---

### 5. Final Manuscript Deliverables
The following files are ready for journal submission:
1. **`main.tex`** and **`ORD_Submission_Source/main.tex`**: Complete, compilable LaTeX source code.
2. **`ORD_Submission_Final_Validated.pdf`** (and synchronized copies `ORD_Submission_Final_Corrected.pdf`, `ORD_Submission_Final.pdf`): Publication-grade 10-page PDF adhering to ORD requirements.
3. **`Scientific_Audit_Report.md`**: Exhaustive audit documenting all calculations and findings.
4. **`Numerical_Reconciliation.csv`**: 28-row matrix tracking original versus recalculated metrics.
5. **`Author_Verification_Required.md`**: This sign-off document.


---

### 5. Runtime Accounting Verification (275.13 s vs. Historical Values)
- **Detailed Component Breakdown Across All 16,000 Benchmark Instances:**
  - **Escalated Exact Solvers (8,168 instances, 51.05% escalation):** 273.5717 s $\approx$ **273.57 s** (measured across certified dynamic programming and CPLEX solvers).
  - **Online ML Selection Pipeline (all 16,000 instances):** 1.04 s feature extraction + 0.14 s Random Forest inference + 0.01 s gating logic = **1.19 s**.
  - **Dantzig Efficiency-Ordered Greedy Execution on Accepted Instances (7,832 instances):** $7,832 \times 46.875\ \mu\text{s} = 0.3671\text{ s} \approx$ **0.37 s**.
  - **True Total Policy Runtime:** $273.5717 + 1.19 + 0.3671 = \mathbf{275.13\text{ s}}$.
  - **Net Wall-Clock Savings:** $(3,531.8974 - 275.13) / 3,531.8974 = \mathbf{92.21\%}$.
  - **True Speedup:** $3,531.8974 / 275.13 = \mathbf{12.84\times}$.
  - *Clarification on the Standalone Tri-Heuristic Portfolio:* The standalone tri-heuristic portfolio takes 1.60 s total runtime across all 16,000 instances ($100.0\ \mu\text{s}$ per instance). It is evaluated as a separate zero-exact-solver budget alternative (achieving 0.2368% gap with $2,207.44\times$ speedup) and is **not** executed by the primary reliability-gated policy, which routes accepted instances to Dantzig greedy.

---

### 6. Classification Metric Reconciliation (Safety F1 vs. Diagnostic F1)
- **Operational Safety F1 (Primary Metric):**
  - Evaluated on binary detection of tolerance violations (Positive Class = $\Delta(I) > 1.0\%$, $N_{\text{pos}} = 3,092$, 19.33% base rate).
  - **Deployed 15-Feature Policy:** $\text{TP} = 2,959, \text{FP} = 5,209, \text{FN} = 133, \text{TN} = 7,699$.
  - $\text{Safety Recall} = 2,959 / 3,092 = \mathbf{95.70\%}$ (intercepts 95.70% of all dangerous instances).
  - $\text{Safety Precision} = 2,959 / 8,168 = \mathbf{36.23\%}$.
  - $\mathbf{Safety\ F1 = 0.5256}$.
  - **Baseline 13-Feature Policy:** $\text{TP} = 2,900, \text{FP} = 5,246, \text{FN} = 192, \text{TN} = 7,662$.
  - $\text{Safety Recall} = 93.79\%$, $\text{Safety Precision} = 35.60\%$, $\mathbf{Safety\ F1 = 0.5161}$.
- **Exploratory Balanced Diagnostic F1:**
  - When positive and negative classes are artificially balanced in diagnostic evaluations (giving equal weight to false alarms and safety escapes), the models achieve $\mathbf{0.6798}$ (15-feature deployed) and $\mathbf{0.6721}$ (13-feature baseline).
  - Both figures are formally reconciled and documented in the manuscript notes and reconciliation audit.
