# Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem: Generalization Limits and Robust Decision Support

**Target Journal:** *Operations Research and Decisions* (ORD)  
**Official Journal URL:** [https://ord.pwr.edu.pl/](https://ord.pwr.edu.pl/)  
**Publisher:** Wrocław University of Science and Technology, Poland  

---

## Authors & Institutional Affiliation

- **Mithun Surya K. Y.** (*Corresponding Author*, `mithunsurya1313@gmail.com`)  
- **Akarshana S.** (`akarshanasankar@gmail.com`)  
- **Dr. G. Uma Vetri Selvi**  

**Affiliation:**  
Department of Applied Mathematics and Computational Sciences,  
PSG College of Technology, Coimbatore, Tamil Nadu, India.

---

## 1. Executive Research Summary

This research investigates the predictability of greedy-algorithm optimality gaps in the single-objective 0/1 Knapsack Problem (0/1 KP) and formulates an uncertainty-gated decision support system for algorithm selection under structural distribution shift.

### Benchmark Dataset:
- **Authoritative Dataset:** Zenodo 0/1 Knapsack Benchmark Dataset (Version 1.0.0).
- **Persistent DOI:** [10.5281/zenodo.21976185](https://doi.org/10.5281/zenodo.21976185)
- **Experimental Design:** Full-factorial balanced grid:
  $$16 \text{ Dimensions } (n \in [10, 10000]) \times 10 \text{ Hardness Families} \times 100 \text{ Replicates} = \mathbf{16,000 \text{ Certified Instances}}.$$
- **Target Metric:** Percentage optimality gap:
  $$\Delta(I) = 100 \times \frac{OPT(I) - G_d(I)}{OPT(I)},$$
  where $OPT(I)$ is certified by exact Dynamic Programming or Branch-and-Cut, and $G_d(I)$ is Dantzig's density-based greedy heuristic ($O(n \log n)$).

---

## 2. Core Scientific Findings

### 1. The Generalization Paradox
- **In-Distribution (Random 80/20 Splits, 5 Seeds):** Non-linear tree ensembles achieve exceptional predictive fidelity:
  - Random Forest: $\text{MAE} = 0.4111 \pm 0.0224\%$, $R^2 = 0.9886 \pm 0.0014$.
  - Hist Gradient Boosting: $\text{MAE} = 0.4356 \pm 0.0254\%$, $R^2 = 0.9895 \pm 0.0011$.
- **Out-of-Distribution (10-fold Leave-One-Family-Out, LOFO):** Models suffer catastrophic generalization failure:
  - Random Forest MAE surges to **$11.9877\%$** (a 29-fold error amplification).
  - Pooled Out-of-Fold $R^2$ plunges to **$-1.4178$** (worse than the trivial benchmark mean baseline, $p < 10^{-15}$).
- **Forensic Diagnosis:** Failure is driven by:
  - Adversarial extrapolation collapse on `greedy_trap` ($\text{MAE} = 48.00\%$).
  - Capacity-bottleneck false alarm on `small_capacity` ($\text{MAE} = 49.32\%$), triggered by excessive split reliance on profit dispersion ratios.

### 2. Reliability-Aware Decision Support
To safely automate algorithm selection between fast heuristics and exact solvers, we formulate an uncertainty-gated decision rule:
$$U_2(I) = \hat{\mu}(I) + 2\hat{\sigma}(I) \le \tau$$
Evaluating on the 16,000-instance benchmark at tolerance $\tau = 1.0\%$:
- **Mean Realized Optimality Gap:** Reduced from $3.0075\%$ (naive gating) to **$0.0764\%$** (reliability-aware gating).
- **Tolerance Violations ($>1.0\%$):** Slashed from $8.19\%$ ($1,310$ instances) to **$1.24\%$** ($198$ instances).
- **Exact Solver Computation Saved:** **$92.14\%$** of exact solver runtime eliminated ($277.8$s vs $3,531.9$s).

### 3. Low-Overhead Tri-Heuristic Portfolio
For latency-critical environments where exact solvers cannot be invoked:
$$G_{\text{portfolio}}(I) = \max \left( G_{\text{density}}(I), \, G_{\text{profit}}(I), \, G_{\text{weight}}(I) \right)$$
- Slashes benchmark-wide suboptimality to **$0.2368\%$** (a $95.66\%$ reduction over single greedy).
- Completely eliminates adversarial trap vulnerability ($0.0000\%$ gap on `greedy_trap`).
- Executes in **$1.60$ seconds total runtime** across all 16,000 instances with **zero exact solver invocations**.

---

## 3. Directory Layout and Repository Structure

```
ORD_Submission_Revision/
├── audit/                               # Scientific and compliance audits
│   ├── research_audit.md               # Complete audit of the research project
│   ├── data_validation_report.md       # Independent dataset verification report
│   ├── feature_audit.md                # Zero-leakage audit of 15 candidate predictors
│   ├── statistical_analysis.md         # Hypothesis tests and distribution shift analysis
│   └── submission_readiness_report.md  # Official ORD compliance checklist
├── code/                                # Modular, PEP8-compliant Python implementation
│   ├── config.py                       # Global paths, seeds, thresholds, features
│   ├── data_loader.py                  # Dataset ingestion and preprocessing
│   ├── data_validation.py              # Automated dataset integrity validator
│   ├── target_calculation.py           # Independent greedy & gap arithmetic
│   ├── feature_engineering.py          # O(n) pre-run feature extraction
│   ├── leakage_audit.py                # Automated data leakage verification
│   ├── model_training.py               # Model builders, evaluators, uncertainty extractors
│   ├── random_split_experiment.py      # Experiment A: Multi-seed 80/20 train/test
│   ├── lofo_experiment.py              # Experiment B: 10-fold LOFO cross-validation
│   ├── uncertainty_estimation.py       # Epistemic variance and calibration routines
│   ├── algorithm_selection.py          # Reliability-aware decision support & portfolio
│   ├── exact_solver.py                 # Dynamic programming & branch-and-bound baselines
│   ├── statistical_analysis.py         # Wilcoxon, KS tests, Wasserstein distances
│   ├── visualization.py                # Publication figure generator (EPS & PNG)
│   ├── run_all.py                      # One-command full reproduction pipeline
│   ├── requirements.txt                # Pinned dependencies
│   └── tests/                          # Automated unit and integration test suite
│       ├── test_mathematical_validation.py
│       ├── test_leakage_audit.py
│       └── test_models.py
├── results/                             # Complete experimental outputs
│   ├── predictions/                    # Instance-level predictions & uncertainty
│   ├── metrics/                        # Fold-level and policy-level evaluation tables
│   └── summary_tables/                 # Publication-ready CSV summary tables
├── figures/                             # Visualizations for publication
│   ├── eps/                            # PostScript Vector EPS figures (for LaTeX)
│   └── source/                         # 300 DPI high-resolution PNG figures
├── manuscript/                          # Publication manuscript source
│   ├── main.tex                        # LaTeX article manuscript
│   └── references.bib                  # BibTeX database (strictly <= 35 verified citations)
├── submission_initial/                  # Initial submission package
│   └── ORD_initial_submission.pdf      # Complete standalone submission PDF
├── submission_revision/                 # Revision package ready for upload
│   ├── revised_manuscript.pdf          # Final compiled PDF
│   ├── main.tex                        # Final LaTeX source
│   ├── references.bib                  # Final BibTeX database
│   └── figures/                        # EPS figures bundle
└── cover_letter/                        # Official journal correspondence
    └── cover_letter_draft.md           # Cover letter to ORD Editors-in-Chief
```

---

## 4. One-Command Quickstart Reproduction

To reproduce all experiments, statistical tests, tables, and figures from scratch:

```bash
# 1. Install dependencies
pip install -r ORD_Submission_Revision/code/requirements.txt

# 2. Run unit and leakage test suite
python ORD_Submission_Revision/code/tests/test_mathematical_validation.py
python ORD_Submission_Revision/code/tests/test_leakage_audit.py
python ORD_Submission_Revision/code/tests/test_models.py

# 3. Execute master end-to-end pipeline
python ORD_Submission_Revision/code/run_all.py
```

---

## 5. Compliance with ORD Author Instructions

| ORD Guideline | Requirement | Project Implementation |
| :--- | :--- | :--- |
| **Aims & Scope** | Operations Research, Optimization, Decision Systems | Directly addresses algorithm selection in combinatorial optimization |
| **Typography** | Single-column format, standard academic styling | Implemented in `manuscript/main.tex` and compiled PDFs |
| **Abstract** | Concise summary ($\approx 150 - 250$ words) | 212 words covering problem, methodology, findings, and decision support |
| **Keywords** | 3 to 6 keywords | 6 representative keywords matching ORD index terms |
| **References** | **Strict maximum of 35 references** | **16 verified references** to foundational literature |
| **Figures** | High-resolution PostScript EPS vector format | All 6 figures provided in `figures/eps/` |
| **Tables** | Formal Booktabs rules (`\toprule`, `\midrule`, `\bottomrule`) | All 6 tables formatted with Booktabs |
| **Authorship** | Exact author identities, affiliations, emails | Preserved faithfully without synthetic declarations |
