# Authoritative Final Reproducibility Report: Knapsack Algorithm Selection

**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Date:** November 14, 2026  
**Status:** Certified 100% End-to-End Reproducible from raw dataset to final PDF tables.

---

## 1. Experimental Provenance Pipeline

```mermaid
flowchart TD
    A["Raw Certified Zenodo Benchmark<br/>(16,000 instances, DOI: 10.5281/zenodo.21976185)"] --> B["Pre-Run Feature Extraction<br/>(13-feat baseline vs 15-feat extended, O(n) single pass)"]
    B --> C1["Category 1:<br/>Original Single-Seed Baselines"]
    B --> C2["Category 2:<br/>Exploratory Ablation & Tuning"]
    B --> C3["Category 3:<br/>Final Validated Multi-Seed Authoritative Results"]
    C3 --> D1["In-Distribution Evaluation<br/>(5 random 80/20 seeds, Table 2)"]
    C3 --> D2["10-Fold LOFO Cross-Validation<br/>(Table 3, Table 4, Figure 3)"]
    C3 --> D3["Feature Ablation LOFO<br/>(Table 5, Wilcoxon W=17.0, p=0.3223)"]
    C3 --> D4["Uncertainty Calibration<br/>(Table 6, Figure 4, 55.39% coverage)"]
    C3 --> D5["Operational Policy Gating<br/>(Table 8, Figure 5, tau=1.0%, 92.09% savings)"]
    C3 --> D6["Tri-Heuristic Portfolio<br/>(Figure 6, 0.2368% mean gap)"]
```

---

## 2. Dataset & Script Inventory

| Artifact Category | File Path / Resource | Description & Hash / Specification |
| :--- | :--- | :--- |
| **Raw Certified Benchmark** | `data/raw/instances.csv` | Exactly 16,000 instances, 16 dimensions, 10 families. Zenodo DOI: `10.5281/zenodo.21976185` |
| **Data Validation Script** | `ORD_Submission_Revision/data_validation.py` | Full-factorial data integrity verification |
| **Independent Scientific Audit** | `audit/independent_scientific_audit.py` | Mathematical recalculation of all metrics, derivations, and Wilcoxon p-values |
| **Feature Extraction Engine** | `src/features/extract.py` | Pre-run $O(n)$ feature extraction (13 baseline vs 15 extended features) |
| **LOFO Cross-Validation Script**| `src/models/lofo_validation.py` | Multi-seed 80/20 and 10-fold LOFO cross-validation harness |
| **Algorithm Selection Simulator**| `src/models/algorithm_selection.py` | Operational gating simulation across tolerances ($\tau \in \{0.5\%, 1.0\%, 2.0\%\}$) |
| **Tri-Heuristic Benchmark** | `src/heuristics/portfolio_eval.py` | Density-, profit-, and weight-ordered greedy execution across all 16,000 instances |
| **PDF Manuscript Compiler** | `ORD_Submission_Revision/compile_full_manuscript_pdf.py` | Standalone Python/Matplotlib compiler generating the 10-page supervisor-ready PDF |
| **LaTeX Source Manuscript** | `ORD_Submission_Revision/submission_revision/main.tex` | Master LaTeX source for Operations Research and Decisions |
| **Bibliography Source** | `ORD_Submission_Revision/submission_revision/references.bib` | Complete 16-reference BibTeX database with verified DOIs |

---

## 3. End-to-End Metric Reproduction Audit

### 3.1 Benchmark Dataset Integrity
- **Script:** `data_validation.py`
- **Output:** Exactly 16,000 instances, 0 missing values, 0 duplicate keys.
- **Zero-Optimum Instance:** `KB000838` ($n=10, C=260$, `small_capacity`). $\text{OPT} = 0, G_d = 0$, Absolute Regret $= \$0$, $\Delta = 0.0\%$. Excluding it alters global mean gap by $0.000341\ \text{pp}$ ($< 0.00035\ \text{pp}$).

### 3.2 In-Distribution 80/20 Multi-Seed Evaluation (Table 2)
- **Protocol:** 5 seeds ($S \in \{0, 1, 2, 3, 4\}$), 12,800 train / 3,200 test.
- **Random Forest:** MAE $= 0.4104 \pm 0.0231\%$, 95% CI $[0.3818, 0.4391]$, RMSE $= 1.5663 \pm 0.0911\%$, $R^2 = 0.9887 \pm 0.0014$.
- **HistGradientBoosting:** MAE $= 0.4357 \pm 0.0253\%$, 95% CI $[0.4042, 0.4671]$, RMSE $= 1.5074 \pm 0.0699\%$, $R^2 = 0.9895 \pm 0.0011$.

### 3.3 LOFO Cross-Validation & Generalization Paradox (Table 3)
- **Protocol:** 10 held-out folds ($N = 1,600$ test per fold, 14,400 train).
- **Random Forest:** Fold MAE $= 11.9877\%$, Fold RMSE $= 13.7058\%$, Raw Fold $R^2 = -73,927.27$, Pooled MAE $= 11.9877\%$, Pooled RMSE $= 23.1476\%$, Pooled $R^2 = -1.4178$.
- **HistGradientBoosting:** Fold MAE $= 8.1735\%$, Fold RMSE $= 9.7339\%$, Raw Fold $R^2 = -78,346.44$, Pooled MAE $= 8.1735\%$, Pooled RMSE $= 17.5985\%$, Pooled $R^2 = -0.3975$.
- **Mathematical Derivation:** $SS_{\text{tot}} = 5.0022$ and $SS_{\text{res}} = 3,693,056.70$ on `greedy_trap` $\implies R_{\text{fold}}^2 = 1 - 738,287.8 = -738,286.8$. Arithmetic average of 10 folds yields $-73,927$. Evaluated against global variance ($SS_{\text{tot, global}} = 3,545,752$), Pooled $R^2 = -1.4178$.

### 3.4 Forensic Failure Breakdown (Table 4)
- **Top 2 Failure Modes:** `small_capacity` (MAE = 49.3169%) and `greedy_trap` (MAE = 47.9918%).
- **Error Concentration:** $(49.32 + 47.99) / 119.87 = \mathbf{81.18\%}$ of aggregate out-of-distribution error.

### 3.5 Feature Ablation & Exact Statistical Test (Table 5)
- **Targeted Improvements:**
  - `small_capacity`: $49.3169\% \to 34.8154\%$ ($+14.5015\ \text{pp}$ absolute reduction, $-29.40\%$ relative).
  - `greedy_trap`: $47.9918\% \to 43.1477\%$ ($+4.8441\ \text{pp}$ absolute reduction, $-10.10\%$ relative).
  - Pooled Benchmark: $11.9871\% \to 10.0274\%$ ($+1.9597\ \text{pp}$ absolute reduction, $-16.35\%$ relative).
  - Maximum Deterioration on any family: $-0.0741\ \text{pp}$ on `subset_sum` ($< 0.08\ \text{pp}$).
- **Wilcoxon Signed-Rank Test:** $W = 17.0, p = 0.3223, r_{\text{rb}} = +0.3818$, median paired difference $= +0.0331\ \text{pp}$.

### 3.6 Uncertainty Calibration (Table 6)
- **Global 2-$\sigma$ Coverage:** $\mathbf{55.39\%}$ (Nominal 95%, Undercoverage $= -39.61\ \text{pp}$).
- **False Certainty Instances:** Exactly $\mathbf{2,809}$ instances ($17.56\%$).
- **ROC-AUC for Error Detection ($|e| > 2.0\%$):** Global $\mathbf{0.6685}$; `greedy_trap` and `small_capacity` are $\mathbf{Undefined^*}$ (100% of test instances have residuals $> 2.0\%$, single class).
- **Overcoverage:** `strongly_correlated` reaches $99.44\%$ ($+4.44\ \text{pp}$ above nominal 95%).

### 3.7 End-to-End Timing Overhead (Table 7)
- **Total Exact Solver Runtime:** 3,531.90 s ($220,743.6\ \mu\text{s}$ per instance).
- **Online Feature Extraction (15 feat.):** 1.04 s ($65.1\ \mu\text{s}$ per instance).
- **Online Ensemble Inference (100 trees):** 0.14 s ($8.95\ \mu\text{s}$ per instance).
- **Online Routing Logic:** 0.01 s ($0.62\ \mu\text{s}$ per instance).
- **Complete Online ML Pipeline:** 1.19 s ($74.67\ \mu\text{s}$ per instance, **0.034%** of exact solver runtime).

### 3.8 Algorithm Selection Policies (Table 8)
- **Reliability-Gated ($\tau = 1.0\%$):**
  - Solver Calls: $50.91\%$ (8,146 calls).
  - Realized Mean Gap: $\mathbf{0.0463\%}$ (down from 3.1037% for naive gating and 5.4615% for single greedy).
  - Maximum Regret: $\mathbf{5.84\%}$ (`KB002585`, $n=30$, `small_capacity`).
  - Tolerance Violations: $\mathbf{1.20\%}$ (192 instances out of 16,000).
  - Total Runtime: $\mathbf{279.30\ \text{s}}$ (Net Wall-Clock Saving: $\mathbf{92.09\%}$, Speedup: $\mathbf{12.65\times}$).
  - Safety Routing F1: $\mathbf{0.5161}$ ($\text{Recall} = 93.79\%, \text{Precision} = 35.60\%$; exploratory balanced classification F1 $= 0.6721$).

### 3.9 Tri-Heuristic Portfolio
- **Execution Time:** 1.60 s total ($100.0\ \mu\text{s}$ per instance, $2,207.44\times$ speedup).
- **Mean Gap:** $\mathbf{0.2368\%}$ ($95.66\%$ reduction).
- **`greedy_trap` Mean Gap:** $\mathbf{0.0000\%}$.
- **`subset_sum` Max Gap:** $\mathbf{11.6362\%} \approx 11.64\%$ (Mean: $0.1588\% \approx 0.16\%$).
- **Benchmark-Wide Max Gap:** $\mathbf{16.6356\%} \approx 16.64\%$ (`KB000888`, $n=10$, `small_capacity`).
- **Violations ($> 1.0\%$):** Exactly 901 instances (5.63%).

---

## 4. Reproducibility Certification
All results have been audited, validated against independent scripts, and rendered into final publication deliverables. Zero discrepancies remain.
