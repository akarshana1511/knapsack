# Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families

This repository contains the complete experimental pipeline, datasets, evaluation results, figures, and manuscripts for the empirical research study:

> **"Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families: An Empirical Study on the 16,000-Instance Zenodo Benchmark"**

---

## 📌 Research Overview & Primary Question

- **Central Research Question (RQ1):** *Can pre-run instance features predict the relative optimality gap of a greedy 0/1 Knapsack heuristic on problem instance families that were not used for model training?*
- **Problem Formulation:** Given a 0/1 Knapsack problem instance $I = (w, p, C)$, the relative percentage optimality gap is:
  $$\Delta(I) = 100 \times \frac{OPT(I) - G(I)}{OPT(I)}$$
  where $OPT(I)$ is certified exact dynamic programming optimum and $G(I)$ is the ratio-ordered greedy heuristic solution.
- **Strict Anti-Leakage Protocol:** All features are extracted *strictly prior* to running any solver (no runtime, solution densities, or DP state information).

---

## 📊 Benchmark Dataset

The study evaluates the official **16,000-instance 0/1 Knapsack Benchmark Dataset** deposited on Zenodo:
- **DOI:** [10.5281/zenodo.21976185](https://doi.org/10.5281/zenodo.21976185)
- **Author:** Aled Williams (Royal Holloway University of London, 2026)
- **10 Hardness Families:** `uncorrelated`, `weakly_correlated`, `strongly_correlated`, `subset_sum`, `inverse_strongly_correlated`, `almost_equal_weights`, `multiple_optima`, `greedy_trap`, `small_capacity`, `large_capacity`.
- **16 Problem Dimensions ($n$):** 10, 20, 30, 50, 75, 100, 150, 250, 400, 650, 1000, 1600, 2500, 4000, 6500, 10000.
- **Replicates:** 100 per family-dimension pair ($10 \times 16 \times 100 = 16,000$).

Important: the local generator output in `knapsack_dataset.csv` is a small synthetic exploratory dataset and is excluded from the main benchmark analysis and publication claims. All reported benchmark results in this project are computed from `data/raw/instances.csv`.

---

## 🚀 Quickstart & Reproduction

### 1. Environment Setup

```bash
pip install -r requirements.txt
```

### 2. Run the Full Zenodo Experimental Pipeline

```bash
python run_zenodo_experiments.py
```

This single command will:
1. Validate dataset integrity and verify label arithmetic ($OPT$, $G$, $\Delta(I)$).
2. Train and evaluate 5 models on standard **80/20 Random Split (In-Distribution)**.
3. Perform **Leave-One-Family-Out (LOFO / Out-of-Distribution cross-validation)** across all 10 families.
4. Measure scale sensitivity across problem dimensions $n \in [10, 10000]$.
5. Compute Gini feature importances.
6. Generate 5 publication-ready figures (300 DPI) in `results/zenodo/figures/` and `paper/figures/`.

---

## 📈 Key Results Summary

### In-Distribution (Random Split) vs. Out-of-Distribution (LOFO)

| Model Architecture | In-Dist MAE (%) | In-Dist $R^2$ | Out-of-Dist (LOFO) MAE (%) | Out-of-Dist $R^2$ | Generalization Gap |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Hist Gradient Boosting** | 0.4070% | 0.9890 | **8.1735%** | -78,346.44 | +7.7665% |
| **Mean Baseline** | 9.0498% | -0.0001 | 10.0851% | -77,464.05 | +1.0353% |
| **Decision Tree Regressor** | 0.4139% | 0.9876 | 11.5078% | -71,908.31 | +11.0939% |
| **Random Forest Regressor** | **0.3899%** | **0.9890** | 11.9877% | -73,927.27 | **+11.5978%** |
| **Linear Regression (OLS)** | 2.3527% | 0.9080 | 17.5257% | -79,683.62 | +15.1730% |

### Core Scientific Findings:

1. **In-Distribution Competence is Misleading:** Tree-based ensembles achieve an impressive $R^2 = 0.9890$ and $\text{MAE} = 0.3899\%$ in-distribution, cutting baseline error by over 95%.
2. **Out-of-Distribution Collapse:** Under Leave-One-Family-Out cross validation, Random Forest error surges **30-fold** to $11.9877\%$, performing worse than the naive empirical mean ($10.0851\%$).
3. **Hardness Asymmetry:** Generalization failure is intensely localized in structurally deceptive families (`greedy_trap` $\text{MAE} = 48.00\%$, `small_capacity` $\text{MAE} = 49.32\%$), whereas classic uncorrelated families transfer with low error ($\text{MAE} < 0.28\%$).

---

## 📂 Repository Structure

```text
├── data/
│   └── raw/
│       ├── instances.csv                  # Full 16,000-instance Zenodo benchmark dataset
│       └── README.md                      # Dataset documentation
├── results/
│   └── zenodo/
│       ├── figures/                       # Publication plots (300 DPI)
│       │   ├── zenodo_fig1_gap_distribution.png
│       │   ├── zenodo_fig2_in_vs_out_mae.png
│       │   ├── zenodo_fig3_lofo_mae_by_family.png
│       │   ├── zenodo_fig4_dimension_scaling.png
│       │   └── zenodo_fig5_feature_importance.png
│       ├── zenodo_family_summary.csv      # Gap distribution across families
│       ├── zenodo_results_random.csv      # In-distribution 80/20 test metrics
│       ├── zenodo_results_heldout_rf.csv  # Leave-One-Family-Out metrics per family
│       └── zenodo_lofo_model_comparison.csv # LOFO summary across all 5 models
├── paper/
│   ├── figures/                           # Embedded manuscript figures
│   ├── manuscript.tex                     # Complete IEEEtran LaTeX submission manuscript
│   ├── references.bib                     # BibTeX bibliography
│   └── RESEARCH_PAPER.md                  # Comprehensive markdown paper
├── run_zenodo_experiments.py              # Main experimental runner
├── requirements.txt                       # Python dependencies
└── README.md                              # This documentation
```

---

## 📝 Citation & Contact

If using this research pipeline or dataset analysis:
```bibtex
@article{knapsack_gap_generalization_2026,
  title={Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families: An Empirical Study on the 16,000-Instance Zenodo Benchmark},
  author={Anonymous Authors},
  journal={IEEE Transactions on Knowledge and Data Engineering / ACM JEA},
  year={2026}
}
```
