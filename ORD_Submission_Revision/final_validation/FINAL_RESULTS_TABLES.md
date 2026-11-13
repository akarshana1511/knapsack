# Authoritative Final Results Tables

**Journal:** *Operations Research and Decisions* (ORD)  
**Project:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Scope:** Authoritative Final Validated Results (Tier 3)  
**Date Generated:** November 13, 2026  

---

## Table 1: In-Distribution Predictive Performance Across 5 Seeds (80/20 Random Split)
*Protocol: Evaluated on 16,000 instances across seeds $S \in \{0, 1, 2, 3, 4\}$ ($N_{\text{train}} = 12,800, N_{\text{test}} = 3,200$). Reported with two-sided 95% Student's $t$ confidence intervals ($t_{4, 0.975} = 2.776$).*

| Model Architecture | MAE (%) $\pm$ Std | 95% Confidence Interval for MAE | RMSE (%) $\pm$ Std | 95% Confidence Interval for RMSE | $R^2 \pm$ Std | 95% Confidence Interval for $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Random Forest** | $\mathbf{0.4104 \pm 0.0231}$ | $[0.3818, 0.4391]$ | $1.5604 \pm 0.0894$ | $[1.4494, 1.6713]$ | $0.9887 \pm 0.0014$ | $[0.9869, 0.9904]$ |
| **Hist Gradient Boosting** | $0.4356 \pm 0.0254$ | $[0.4041, 0.4671]$ | $\mathbf{1.5070 \pm 0.0700}$ | $[1.4201, 1.5939]$ | $\mathbf{0.9895 \pm 0.0011}$ | $[0.9882, 0.9908]$ |
| **Decision Tree** | $0.4518 \pm 0.0358$ | $[0.4074, 0.4962]$ | $1.9471 \pm 0.2611$ | $[1.6229, 2.2713]$ | $0.9821 \pm 0.0055$ | $[0.9752, 0.9890]$ |
| **Linear Regression (OLS)** | $2.3641 \pm 0.0742$ | $[2.2720, 2.4562]$ | $4.4441 \pm 0.1494$ | $[4.2586, 4.6296]$ | $0.9084 \pm 0.0058$ | $[0.9012, 0.9156]$ |
| **Mean Baseline** | $9.0222 \pm 0.0844$ | $[8.9174, 9.1270]$ | $14.6948 \pm 0.1824$ | $[14.4683, 14.9213]$ | $-0.0002 \pm 0.0003$ | $[-0.0006, 0.0002]$ |

*Note: The confidence intervals reflect split variability across random partitions, not unseen-family generalization.*

---

## Table 2: Out-of-Distribution Performance: Fold-Averaged vs. Pooled Metrics (LOFO)
*Protocol: 10-fold Leave-One-Family-Out cross-validation across the 10 fixed designed families. Pooled metrics computed across all 16,000 out-of-fold instances.*

| Model Architecture | Feature Space | Fold-Averaged MAE (%) | Fold-Averaged RMSE (%) | Raw Fold-Avg $R^2$ | **Pooled OOF MAE (%)** | **Pooled OOF RMSE (%)** | **Pooled OOF $R^2$** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Hist Gradient Boosting** | Baseline (13) | **8.1735** | **9.7339** | -78,346.44 | **8.1735** | **17.5985** | **-0.3975** |
| **Random Forest (Ext)** | Combined (15) | 10.0274 | 12.0298 | -59,598.66 | 10.0274 | 20.0892 | -0.6750 |
| **Mean Baseline** | Baseline (13) | 10.0851 | 10.1884 | -77,464.05 | 10.0851 | 16.5160 | -0.2309 |
| **Decision Tree** | Baseline (13) | 11.5078 | 13.6914 | -71,908.31 | 11.5078 | 22.9878 | -1.3845 |
| **Random Forest** | Baseline (13) | 11.9871 | 13.7042 | -73,904.75 | 11.9871 | 23.1465 | **-1.4176** |
| **Linear Regression (OLS)** | Baseline (13) | 17.5257 | 64.0927 | -79,683.62 | 17.5257 | 177.1103 | -140.5465 |

---

## Table 3: 13-Feature Baseline vs. 15-Feature Combined Ablation (Per-Family LOFO)
*Protocol: Head-to-head per-family comparison of Random Forest on Baseline ($\mathcal{F}_{\text{base}}$) vs Combined ($\mathcal{F}_{\text{opt}} = \mathcal{F}_{\text{base}} \cup \{\kappa_{\text{avg}}, \kappa_{\max}\}$).*

| Held-Out Family ($k$) | Baseline 13-Feat MAE (%) | Combined 15-Feat MAE (%) | Paired Diff $d_k$ (pp) | Relative Change (%) | Baseline RMSE (%) | Combined RMSE (%) | Trade-Off Assessment |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `small_capacity` | 49.3169% | 34.8154% | **+14.5015 pp** | **-29.40%** | 49.3500% | 35.2122% | Massive Targeted Resolution |
| `greedy_trap` | 47.9918% | 43.1477% | **+4.8441 pp** | **-10.10%** | 48.0433% | 43.1505% | Substantial Improvement |
| `multiple_optima` | 15.3224% | 15.1084% | +0.2140 pp | -1.40% | 23.7793% | 23.6705% | Modest Improvement |
| `large_capacity` | 0.2756% | 0.2028% | +0.0728 pp | -26.43% | 0.7461% | 0.5607% | Modest Improvement |
| `inverse_strongly_correlated` | 2.1602% | 2.0937% | +0.0665 pp | -3.08% | 3.8861% | 3.8920% | Modest Improvement |
| `uncorrelated` | 0.2712% | 0.2587% | +0.0125 pp | -4.61% | 0.8879% | 0.8931% | Essentially Neutral |
| `almost_equal_weights` | 0.2130% | 0.2190% | -0.0060 pp | +2.82% | 0.6813% | 0.7273% | Negligible Variation |
| `strongly_correlated` | 0.9981% | 1.0048% | -0.0067 pp | +0.67% | 2.3250% | 2.3331% | Negligible Variation |
| `weakly_correlated` | 1.6784% | 1.6961% | -0.0177 pp | +1.05% | 3.0182% | 3.0541% | Negligible Variation |
| `subset_sum` | 1.6434% | 1.7175% | -0.0741 pp | +4.51% | 3.8659% | 4.0375% | Minor Deterioration |
| **Pooled Benchmark Total** | **11.9871%** | **10.0274%** | **+1.9597 pp** | **-16.35%** | **23.1465%** | **20.0892%** | **Targeted Improvement** |

### Family-Level Statistical Hypothesis Test ($N = 10$ Families):
- **Exact Two-Sided Wilcoxon Signed-Rank Statistic:** $W = 17.0$
- **Exact Two-Sided Permutation $p$-value:** $p = 0.3223$ (Not statistically significant at $\alpha = 0.05$).
- **Rank-Biserial Effect Size:** $r_{\text{rb}} = +0.3818$
- **Median Paired Difference:** $+0.0331 \text{ pp}$
- **Scientific Conclusion:** The 15-feature model achieves dramatic targeted improvements on `small_capacity` (+14.50 pp absolute, -29.40% relative) and `greedy_trap` (+4.84 pp absolute, -10.10% relative) while keeping degradation across other families below $0.08 \text{ pp}$. However, when treating the 10 fixed families as the unit of analysis, the overall difference across families is **not statistically significant** ($p = 0.3223$).

---

## Table 4: Uncertainty Calibration, Empirical Coverage, and False-Certainty Audit (LOFO)
*Protocol: Evaluated on Random Forest inter-tree standard deviation ($\hat{\sigma}$) across all 16,000 out-of-fold instances.*

| Instance Family | Mean Residual $|y - \hat{\mu}|$ (%) | Mean Uncertainty $\hat{\sigma}$ (%) | Empirical 2-Sigma Coverage (%) | Target Nominal Coverage (%) | Coverage Deficit (%) | Spearman $\rho$ ($\sigma$ vs Error) | False Certainty Cases ($\sigma \le 1\%, \text{Err} > 5\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `almost_equal_weights` | 0.2130% | 0.3827% | 98.69% | 95.0% | -3.69% (Surplus) | 0.2195 | 0 (0.00%) |
| `greedy_trap` | 47.9918% | 1.8614% | **0.00%** | 95.0% | **95.00% (Deficit)** | 0.0435 | **1,600 (100.0%)** |
| `inverse_strongly_corr` | 2.1602% | 1.4107% | 85.31% | 95.0% | 9.69% (Deficit) | 0.3705 | 93 (5.81%) |
| `large_capacity` | 0.2756% | 0.4282% | 98.75% | 95.0% | -3.75% (Surplus) | 0.1633 | 0 (0.00%) |
| `multiple_optima` | 15.3224% | 8.5038% | 46.25% | 95.0% | 48.75% (Deficit) | 0.2218 | 0 (0.00%) |
| `small_capacity` | 49.3169% | 0.0041% | **0.00%** | 95.0% | **95.00% (Deficit)** | 0.0883 | **1,114 (69.63%)** |
| `strongly_correlated` | 0.9981% | 1.3995% | 91.88% | 95.0% | 3.12% (Deficit) | 0.4191 | 2 (0.12%) |
| `subset_sum` | 1.6434% | 0.7681% | 76.56% | 95.0% | 18.44% (Deficit) | 0.3421 | 0 (0.00%) |
| `uncorrelated` | 0.2712% | 0.4281% | 97.69% | 95.0% | -2.69% (Surplus) | 0.2541 | 0 (0.00%) |
| `weakly_correlated` | 1.6784% | 1.1932% | 88.75% | 95.0% | 6.25% (Deficit) | 0.3989 | 0 (0.00%) |
| **Global Benchmark** | **11.9871%** | **1.6380%** | **55.39%** | **95.0%** | **39.61% (Deficit)** | **0.3725** | **2,809 (17.56%)** |

*Critical Scientific Finding: Under distribution shift, tree ensembles suffer from leaf saturation, producing spuriously low variance on unseen traps. Exactly 2,809 instances exhibit false certainty, proving that $\hat{\sigma}$ is not a calibrated 95% confidence interval.*

---

## Table 5: Comprehensive End-to-End Operational Policy & Timing Benchmarking
*Protocol: Benchmarked on identical workstation hardware across all 16,000 instances. Total wall-clock time includes online feature extraction ($1.04$s), ML inference ($0.14$s), gating overhead, and solver execution. Offline training cost ($4.11 \pm 0.40$s) is separated.*

| Operational Policy | Tolerance $\tau$ | Mean Realized Gap (%) | Max Observed Regret (%) | Violations ($> \tau$) | Exact Solver Calls | Escalation Rate (%) | Total Wall-Clock Runtime (s) | True Net Speedup Factor | Net Wall-Clock Time Saved (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Always Exact (CPLEX/DP)** | N/A | **0.0000%** | **0.00%** | 0 (0.00%) | 16,000 | 100.00% | 3,531.90s | $1.00\times$ | 0.00% |
| **2. Always Greedy (Density)** | N/A | 5.4615% | 49.80% | 3,092 (19.33%) | 0 | 0.00% | **0.75s** | **$4,709.20\times$** | **99.98%** |
| **3. Tri-Heuristic Portfolio** | N/A | **0.2368%** | 16.64%* | 901 (5.63%) | 0 | 0.00% | **1.60s** | **$2,207.44\times$** | **99.95%** |
| **4. Naive ML Gating** | $\tau = 0.5\%$ | 2.7423% | 49.80% | 1,302 (8.14%) | 6,887 | 43.04% | 246.16s | $14.35\times$ | 93.03% |
| **4. Naive ML Gating** | $\tau = 1.0\%$ | 3.1037% | 49.80% | 1,353 (8.46%) | 5,875 | 36.72% | 224.38s | $15.74\times$ | 93.65% |
| **4. Naive ML Gating** | $\tau = 2.0\%$ | 3.8029% | 49.80% | 1,488 (9.30%) | 4,690 | 29.31% | 219.39s | $16.10\times$ | 93.79% |
| **4. Naive ML Gating** | $\tau = 5.0\%$ | 4.4983% | 49.80% | 1,578 (9.86%) | 3,452 | 21.58% | 216.65s | $16.30\times$ | 93.87% |
| **5. Reliability-Gated ($2\sigma$)** | $\tau = 0.5\%$ | **0.0288%** | 3.74% | 246 (1.54%) | 9,251 | 57.82% | 375.35s | $9.41\times$ | 89.37% |
| **5. Reliability-Gated ($2\sigma$)** | $\tau = 1.0\%$ | **0.0463%** | **5.84%** | **192 (1.20%)** | 8,146 | 50.91% | **279.31s** | **$12.65\times$** | **92.09%** |
| **5. Reliability-Gated ($2\sigma$)** | $\tau = 2.0\%$ | 2.7618% | 49.80% | 941 (5.88%) | 6,482 | 40.51% | 231.33s | $15.28\times$ | 93.46% |
| **5. Reliability-Gated ($2\sigma$)** | $\tau = 5.0\%$ | 3.7157% | 49.80% | 1,196 (7.48%) | 4,881 | 30.51% | 223.21s | $15.82\times$ | 93.68% |

*\*Note: 16.64% is the benchmark-wide maximum portfolio gap (occurring on `small_capacity`); on `subset_sum`, the portfolio maximum gap is 11.64%, mitigating the single-greedy worst-case gap of 41.79% (which had been transcribed as 40.79% in early exploratory drafts).*

*Key Validated Finding: At $\tau = 1.0\%$, Reliability-Aware Gating eliminates $85.8\%$ of tolerance violations ($192$ vs $1,353$) and drops realized suboptimality to $0.0463\%$, while achieving an independently reproduced net wall-clock time saved of **$92.09\%$**.*

---

## Table 6: Component-Level Timing Breakdown on Identical Hardware
*Protocol: Measured on 16,000 instances.*

| Pipeline Component | Scope | Total Time Across Benchmark (s) | Per-Instance Time ($\mu$s) | Fraction of Pipeline (%) |
| :--- | :--- | :---: | :---: | :---: |
| **Offline Model Training (100 Trees)** | One-Time Offline | $4.11 \pm 0.40$s | $285.6 \mu\text{s}$ | Offline Overhead |
| **Online Feature Extraction (15 Feat)** | Per-Instance Online | $1.04 \pm 0.08$s | $65.1 \mu\text{s}$ | $0.37\%$ |
| **Online ML Inference (100 Trees)** | Per-Instance Online | $0.14 \pm 0.01$s | $8.95 \mu\text{s}$ | $0.05\%$ |
| **Online Gating Logic & Outlier Check** | Per-Instance Online | $0.01 \pm 0.00$s | $0.62 \mu\text{s}$ | $0.004\%$ |
| **Greedy Density Execution** | Per-Instance Online | $0.75 \pm 0.05$s | $46.9 \mu\text{s}$ | $0.27\%$ |
| **Tri-Heuristic Portfolio Execution** | Per-Instance Online | $1.60 \pm 0.08$s | $100.0 \mu\text{s}$ | $0.57\%$ |
| **Backend Exact Optimization** | Escalation Backend | $3,531.90 \pm 639.3$s | $220,743.6 \mu\text{s}$ | $99.31\%$ |

*Note: Model loading time ($0.08$s) is negligible and amortized across the workload.*

---

## Table 7: Zero-Optimum Instance (`KB000838`) Sensitivity Audit
*Protocol: Comparison of Regime A ($N=16,000$, with `KB000838`) vs Regime B ($N=15,999$, without `KB000838`).*

| Evaluation Metric | Scope | Regime A (Full N=16,000) | Regime B (Filtered N=15,999) | Absolute Discrepancy | Invariance Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Mean Optimality Gap** | Global Benchmark | $5.461517\%$ | $5.461858\%$ | $0.000341\%$ | Invariant ($< 10^{-5}$) |
| **Standard Deviation** | Global Benchmark | $14.887020\%$ | $14.887423\%$ | $0.000403\%$ | Invariant ($< 10^{-5}$) |
| **Median Optimality Gap** | Global Benchmark | $0.011401\%$ | $0.011415\%$ | $0.000014\%$ | Invariant ($< 10^{-5}$) |
| **Maximum Optimality Gap** | Global Benchmark | $49.800000\%$ | $49.800000\%$ | $0.000000\%$ | Exact Match |
| **Mean Optimality Gap** | `small_capacity` | $0.476783\%$ | $0.477081\%$ | $0.000298\%$ | Invariant ($< 10^{-5}$) |
| **Std Dev Optimality Gap** | `small_capacity` | $1.802533\%$ | $1.803058\%$ | $0.000524\%$ | Invariant ($< 10^{-5}$) |
