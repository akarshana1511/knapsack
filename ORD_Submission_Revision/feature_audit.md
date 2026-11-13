# Feature Engineering and Data Leakage Audit

**Project:** Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families  
**Target Journal:** Operations Research and Decisions (ORD)  
**Scope:** 13 Baseline Features + 2 Domain-Informed Bottleneck Extensions  

---

## 1. Zero-Leakage Policy & Pre-Run Availability Criteria

In computational algorithm selection and predictive heuristic gating, an algorithm selection model must make routing decisions **strictly before** executing either the heuristic or an exact solver.

To guarantee zero data leakage:
1. **Forbidden Variables:**
   - Any optimal solver quantities: $OPT(I)$, optimal total weight, solver runtimes, DP state transition counts, solver status flags, LP relaxation bounds.
   - Any heuristic execution outputs: greedy density objective $G_d(I)$, greedy profit objective $G_p(I)$, greedy weight objective $G_w(I)$, solution bitstrings $x$, number of packed items, remaining knapsack capacity after packing, greedy execution runtimes.
   - Any target-derived metrics: $\Delta(I)$, $LP\text{-gap}$, solution density of the packed knapsack.
2. **Permissible Variables:**
   - Only structural properties extractable directly from the raw problem tuple $I = \langle n, C, \mathbf{w}, \mathbf{p} \rangle$ where $\mathbf{w} \in (\mathbb{Z}^+)^n$, $\mathbf{p} \in (\mathbb{Z}^+)^n$, and $C \in \mathbb{Z}^+$.

---

## 2. Systematic Audit of the 13 Baseline Input Features

The table below audits every candidate feature used by the baseline models in `run_zenodo_experiments.py`:

| # | Feature Name | Mathematical Definition | Computational Cost | Pre-Run Available? | Leakage Risk Assessment | Operational Justification in 0/1 KP |
|---|:---|:---|:---:|:---:|:---:|:---|
| 1 | `n` | Item count $n = |\mathbf{w}|$ | $O(1)$ | **YES** | **Zero Leakage** | Determines problem scale, DP table dimensions $n \times C$, and sorting time $O(n \log n)$. |
| 2 | `capacity` | Integer capacity $C$ | $O(1)$ | **YES** | **Zero Leakage** | Direct constraint boundary; dictates pseudo-polynomial dynamic programming memory and table breadth. |
| 3 | `capacity_ratio` | $\rho_C = \frac{C}{\sum_{i=1}^n w_i}$ | $O(n)$ | **YES** | **Zero Leakage** | Measures global knapsack tightness. As $\rho_C \to 1.0$, instances become unconstrained; as $\rho_C \to 0.0$, instances become tightly bottlenecked. |
| 4 | `total_weight` | $W = \sum_{i=1}^n w_i$ | $O(n)$ | **YES** | **Zero Leakage** | Sum of all item weights; scale parameter. |
| 5 | `total_profit` | $P = \sum_{i=1}^n p_i$ | $O(n)$ | **YES** | **Zero Leakage** | Upper bound on any feasible objective value; baseline instance value scale. |
| 6 | `average_weight` | $\mu_w = \frac{1}{n} \sum_{i=1}^n w_i$ | $O(n)$ | **YES** | **Zero Leakage** | Central tendency of item weights; key denominator for expected number of packable items. |
| 7 | `average_profit` | $\mu_p = \frac{1}{n} \sum_{i=1}^n p_i$ | $O(n)$ | **YES** | **Zero Leakage** | Central tendency of item profits; normalizer for expected item contribution. |
| 8 | `maximum_weight` | $w_{\max} = \max_{1 \le i \le n} w_i$ | $O(n)$ | **YES** | **Zero Leakage** | Upper support limit of weight distribution. If $w_{\max} > C$, heavy items cannot fit. |
| 9 | `maximum_profit` | $p_{\max} = \max_{1 \le i \le n} p_i$ | $O(n)$ | **YES** | **Zero Leakage** | Upper support limit of profit distribution. Identifies extreme single-item values. |
| 10 | `profit_weight_correlation` | $\rho_{w, p} = \frac{\sum (w_i - \mu_w)(p_i - \mu_p)}{\sqrt{\sum (w_i - \mu_w)^2 \sum (p_i - \mu_p)^2}}$ | $O(n)$ | **YES** | **Zero Leakage** | Governs operations research hardness (Pisinger, 2005). Imputed to $0.0$ when vector variance is zero (e.g. constant items). |
| 11 | `ratio_mean` | $\bar{r} = \frac{\sum p_i}{\sum w_i} = \frac{P}{W}$ | $O(n)$ | **YES** | **Zero Leakage** | Aggregate profit density across all items; provides a global benchmark for item densities $p_i / w_i$. |
| 12 | `profit_max_to_mean` | $\lambda_p = \frac{p_{\max}}{\mu_p}$ | $O(n)$ | **YES** | **Zero Leakage** | Upper-tail profit dispersion / outlier index. Detects whether an instance contains dominant high-value items. |
| 13 | `weight_max_to_mean` | $\lambda_w = \frac{w_{\max}}{\mu_w}$ | $O(n)$ | **YES** | **Zero Leakage** | Upper-tail weight dispersion. Detects whether certain items consume disproportionate capacity. |

### Conclusion on Baseline Features:
- **Zero target leakage confirmed:** All 13 features are strictly computable in $O(n)$ time using only the input tuple $\langle n, C, \mathbf{w}, \mathbf{p} \rangle$.
- **No post-run information is leaked.**

---

## 3. Forensic Vulnerability of the Baseline Feature Set

While the 13 features contain zero target leakage, our audit identified an **inductive vulnerability**:
- Random Forest feature importance analysis shows that `profit_max_to_mean` ($\lambda_p$) accounts for **94.17% of total Gini split importance**.
- **The Failure Mechanism:** In `greedy_trap` instances, an adversarial item with high profit produces a large $\lambda_p$. However, in `small_capacity` instances, where capacity is small relative to the population, the ratio of maximum item profit to mean profit is also high.
- Because the baseline feature set lacked a direct indicator of **how many items physically fit into the capacity**, the decision trees conflated `small_capacity` instances with `greedy_trap` instances, triggering an out-of-distribution prediction error of **$49.32\%$**.

---

## 4. Domain-Informed Capacity-Bottleneck Feature Extension

To resolve this vulnerability without violating the zero-leakage protocol, we introduce two physically motivated capacity-starvation ratios:

### Feature 14: Average Item Capacity Fit Ratio ($\kappa_{\text{avg}}$)
$$\kappa_{\text{avg}} = \frac{C}{\mu_w} = \frac{n \cdot C}{\sum_{i=1}^n w_i} = n \cdot \rho_C$$
- **Physical Meaning:** Estimates the expected maximum number of average-sized items that can physically fit into the knapsack.
- **Operational Value:** When $\kappa_{\text{avg}} \in [1, 5]$, the problem is severely discrete-constrained (a small error in greedy item choice leaves substantial empty space). When $\kappa_{\text{avg}} \gg 100$, the discrete boundary effect is negligible.
- **Leakage Status:** Purely derived from $C$ and $\mathbf{w}$ in $O(n)$ time. Zero leakage.

### Feature 15: Maximum Item Capacity Fit Ratio ($\kappa_{\text{max}}$)
$$\kappa_{\text{max}} = \frac{C}{w_{\max}} = \frac{C}{\max_{1 \le i \le n} w_i}$$
- **Physical Meaning:** Quantifies how many of the heaviest items can fit in the knapsack.
- **Operational Value:** If $\kappa_{\text{max}} < 1.0$, the heaviest items cannot be packed, immediately separating adversarial trap items (which require $w_{\text{trap}} \le C$) from general capacity starvation.
- **Leakage Status:** Computed strictly from $C$ and $\max w_i$ in $O(n)$ time. Zero leakage.

---

## 5. Summary and Feature Set Definition for Revision

The revised experimental evaluation will evaluate two feature sets:
1. **$\mathcal{F}_{\text{base}}$ (13 features):** Standard pre-run scale, moment, dispersion, and correlation statistics.
2. **$\mathcal{F}_{\text{opt}}$ (15 features):** $\mathcal{F}_{\text{base}} \cup \{\kappa_{\text{avg}}, \kappa_{\text{max}}\}$, incorporating direct physical capacity-starvation estimators.

Both feature sets are mathematically sound, have $O(n)$ extraction complexity, and adhere strictly to the zero-leakage operational mandate.

