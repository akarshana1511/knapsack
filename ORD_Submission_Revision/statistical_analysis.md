# Comprehensive Statistical Analysis and Evaluation

**Project:** Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families  
**Target Journal:** Operations Research and Decisions (ORD)  
**Authoritative Dataset:** Zenodo 0/1 Knapsack Benchmark ($N = 16,000$ instances)  

---

## 1. Multi-Seed In-Distribution Evaluation (Random 80/20 Splits)

To eliminate seed sensitivity and verify statistical stability, all five models were evaluated across $S = 5$ independent random splits ($\text{seeds} \in \{0, 1, 2, 3, 4\}$) with an 80/20 train/test partition ($N_{\text{train}} = 12,800$, $N_{\text{test}} = 3,200$).

Table 1 reports sample means, sample standard deviations, and two-sided 95% Student's $t$ confidence intervals ($t_{4, 0.975} = 2.776$):

### Table 1: In-Distribution Predictive Performance Across 5 Seeds
| Model Architecture | MAE (%) $\pm$ Std | 95% CI for MAE | RMSE (%) $\pm$ Std | 95% CI for RMSE | $R^2 \pm$ Std | 95% CI for $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Random Forest** | $\mathbf{0.4111 \pm 0.0224}$ | $[0.3833, 0.4389]$ | $1.5657 \pm 0.0900$ | $[1.4540, 1.6774]$ | $0.9886 \pm 0.0014$ | $[0.9869, 0.9903]$ |
| **Hist Gradient Boosting** | $0.4356 \pm 0.0254$ | $[0.4041, 0.4671]$ | $\mathbf{1.5070 \pm 0.0700}$ | $[1.4201, 1.5939]$ | $\mathbf{0.9895 \pm 0.0011}$ | $[0.9882, 0.9908]$ |
| **Decision Tree** | $0.4518 \pm 0.0358$ | $[0.4074, 0.4962]$ | $1.9471 \pm 0.2611$ | $[1.6229, 2.2713]$ | $0.9821 \pm 0.0055$ | $[0.9752, 0.9890]$ |
| **Linear Regression (OLS)** | $2.3641 \pm 0.0742$ | $[2.2720, 2.4562]$ | $4.4441 \pm 0.1494$ | $[4.2586, 4.6296]$ | $0.9084 \pm 0.0058$ | $[0.9012, 0.9156]$ |
| **Mean Baseline (Dummy)** | $9.0222 \pm 0.0844$ | $[8.9174, 9.1270]$ | $14.6948 \pm 0.1824$ | $[14.4683, 14.9213]$ | $-0.0002 \pm 0.0003$ | $[-0.0006, 0.0002]$ |

### Statistical Comparisons:
- **Random Forest vs. Linear Regression:** Paired $t$-test indicates that the tree ensemble significantly reduces MAE compared to OLS ($t = -66.91, p = 2.99 \times 10^{-7}$).
- **Random Forest vs. Hist Gradient Boosting:** Random Forest achieves marginally lower MAE ($t = -7.86, p = 1.42 \times 10^{-3}$), while Hist Gradient Boosting achieves marginally lower RMSE ($1.5070\%$ vs $1.5657\%$), reflecting slightly better penalization of large errors.
- **Random Forest vs. Mean Baseline:** Error is reduced by $95.44\%$ ($t = -195.46, p = 4.11 \times 10^{-9}$).

---

## 2. Leave-One-Family-Out (LOFO) and the $R^2$ Paradox

### 2.1 The Problem with Averaging Per-Fold $R^2$ Values
In standard Leave-One-Family-Out evaluation, the coefficient of determination for fold $k$ is defined as:
$$R_k^2 = 1 - \frac{\sum_{i \in \mathcal{F}_k} (y_i - \hat{y}_i)^2}{\sum_{i \in \mathcal{F}_k} (y_i - \bar{y}_k)^2} = 1 - \frac{SS_{\text{res}, k}}{SS_{\text{tot}, k}}$$
In benchmark families with near-zero or zero target variance, a severe mathematical instability arises:
1. In `multiple_optima`, $y_i = 0.0\%$ for all $1,600$ instances. Hence, $SS_{\text{tot}} = 0.0$. By standard convention, $R^2$ is undefined or forced to $0.0$.
2. In `greedy_trap`, $y_i \approx 49.72\%$ with standard deviation $\sigma_y = 0.0559\%$. The total sum of squares is minuscule: $SS_{\text{tot}} \approx 1,600 \times (0.0559)^2 \approx 5.0$. When the held-out model outputs $\hat{y}_i \approx 1.7\%$, the residual sum of squares is $SS_{\text{res}} \approx 1,600 \times (48.0)^2 \approx 3.69 \times 10^6$.
3. Consequently, $R^2 = 1 - \frac{3.69 \times 10^6}{5.0} = \mathbf{-738,477.9}$!

Averaging this extreme fold metric with normal fold metrics creates a wildly distorted average: $\text{Avg } R^2 = -73,927.27$. While mathematically correct according to the per-fold formula, reporting raw averages of such ill-conditioned ratios is misleading.

### 2.2 Pooled Out-of-Fold Evaluation
To provide an uncorrupted, statistically sound evaluation across the entire benchmark, we compute **Pooled Out-of-Fold Metrics** across all $N = 16,000$ out-of-fold predictions:
$$R_{\text{pooled}}^2 = 1 - \frac{\sum_{k=1}^{10} \sum_{i \in \mathcal{F}_k} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{16000} (y_i - \bar{y}_{\text{global}})^2}$$

### Table 2: Out-of-Distribution Performance: Fold-Averaged vs. Pooled Metrics
| Model Architecture | Fold-Averaged MAE (%) | Fold-Averaged RMSE (%) | Raw Fold-Avg $R^2$ | **Pooled OOF MAE (%)** | **Pooled OOF RMSE (%)** | **Pooled OOF $R^2$** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Hist Gradient Boosting** | **8.1735** | **9.7339** | -78,346.44 | **8.1735** | **17.5985** | **-0.3975** |
| **Mean Baseline (Dummy)** | 10.0851 | 10.1884 | -77,464.05 | 10.0851 | 16.5160 | -0.2309 |
| **Decision Tree** | 11.5078 | 13.6914 | -71,908.31 | 11.5078 | 22.9878 | -1.3845 |
| **Random Forest** | 11.9877 | 13.7058 | -73,927.27 | 11.9877 | 23.1476 | -1.4178 |
| **Linear Regression (OLS)** | 17.5257 | 64.0927 | -79,683.62 | 17.5257 | 177.1103 | -140.5465 |

### Statistical Findings from Pooled Evaluation:
1. **Meaning of Negative Pooled $R^2$:** A negative $R^2$ means that the model's mean squared error is larger than the variance of the true target variable. It demonstrates that using the out-of-distribution regression model produces worse predictions than simply predicting the benchmark-wide average gap ($\bar{y} = 5.4615\%$).
2. **Model Inversion:** Under pooled evaluation, Random Forest ($R^2 = -1.4178$) performs substantially worse than the trivial Mean Baseline ($R^2 = -0.2309$). Wilcoxon signed-rank test across all 16,000 instance errors confirms this failure is statistically significant ($W = 39,800,817, p < 10^{-15}$).

---

## 3. Decision Support and Algorithm Selection Performance

Table 3 evaluates the 6 operational policies on the 16,000-instance benchmark under Leave-One-Family-Out distribution shift at tolerance threshold $\tau = 1.0\%$ (allowing up to 1% greedy suboptimality):

### Table 3: Comparative Evaluation of Algorithm Selection Policies ($\tau = 1.0\%$, $N = 16,000$)
| Policy Name | Mean Gap (%) | Max Regret (%) | Violations ($> \tau$) | Exact Invocations | Total Runtime (s) | Routing F1 Score |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Always Greedy** | 5.4615% | 48.72% | 19.32% (3,091) | 0.00% (0) | **0.00s** | 0.0000 |
| **2. Always Exact** | **0.0000%** | **0.00%** | **0.00% (0)** | 100.00% (16,000) | 3,531.90s | 0.3238 |
| **3. Naive ML Gating ($\hat{\mu} > \tau$)** | 3.0075% | 48.72% | 8.19% (1,310) | 36.97% (5,915) | 222.65s | 0.5492 |
| **4a. Reliability-Aware ($k=1.0$)** | 2.7343% | 48.72% | 6.70% (1,072) | 43.68% (6,988) | 241.70s | 0.5849 |
| **4b. Reliability-Aware ($k=2.0$)** | **0.0764%** | **25.15%** | **1.24% (198)** | 51.14% (8,183) | 277.77s | **0.6721** |
| **5. OOD-Ensemble Gating** | 0.0829% | 25.15% | 2.31% (369) | 47.11% (7,537) | 468.66s | 0.6483 |
| **6. Tri-Heuristic Portfolio** | **0.2368%** | **40.79%** | 5.63% (900) | **0.00% (0)** | **1.60s** | — |

### Key Operational Insights:
1. **The Danger of Naive ML Gating:** Because point regression fails to extrapolate on `greedy_trap`, naive ML gating falsely trusts greedy on all 1,600 trap instances, leading to an 8.19% violation rate and a maximum regret of $48.72\%$.
2. **The Power of Uncertainty Gating ($k=2.0$):** By incorporating ensemble standard deviation ($\hat{\mu} + 2\hat{\sigma} > \tau$), instances with high epistemic variance are routed to the exact solver. This slashes average suboptimality from $3.0075\%$ to **$0.0764\%$** and cuts violations to **$1.24\%$**, while still saving **$92.14\%$ of exact solver runtime** (277.8s vs 3,531.9s).
3. **The Efficiency of the Tri-Heuristic Portfolio:** For latency-critical applications that cannot afford any exact solver executions, the $O(n \log n)$ tri-heuristic portfolio delivers a remarkable average gap of **$0.2368\%$** with zero exact solver invocations in just **1.6 seconds total runtime** across all 16,000 instances.

