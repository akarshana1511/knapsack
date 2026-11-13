# Research Methodology: Reliability-Aware Algorithm Selection for 0/1 Knapsack

**Target Journal:** Operations Research and Decisions (ORD)  
**Authors:** Research Team  
**Focus:** Computational Intelligence, Algorithm Selection, and Decision Support Systems  

---

## 1. Problem Formulation and Mathematical Framework

### 1.1 The Single-Objective 0/1 Knapsack Problem (0/1 KP)
The 0/1 Knapsack Problem is an archetypal NP-hard challenge in discrete optimization and integer linear programming. Given:
- A set of $n$ discrete items $\{1, \dots, n\}$;
- Strictly positive integer weights $\mathbf{w} = (w_1, \dots, w_n) \in (\mathbb{Z}^+)^n$;
- Strictly positive integer profits $\mathbf{p} = (p_1, \dots, p_n) \in (\mathbb{Z}^+)^n$;
- A knapsack with maximum weight capacity $C \in \mathbb{Z}^+$;

The mathematical programming formulation is:
$$\max \sum_{i=1}^n p_i x_i \quad \text{subject to} \quad \sum_{i=1}^n w_i x_i \le C, \quad x_i \in \{0, 1\} \quad \forall i \in \{1, \dots, n\}$$

### 1.2 Algorithmic Baselines

#### 1. Exact Solvers ($OPT(I)$)
Global optimality is certified via exact dynamic programming (Bellman's recursion) with time complexity $O(nC)$ and memory complexity $O(C)$, or branch-and-cut integer linear programming (e.g. CPLEX/HiGHS). When capacity $C$ scales into large ranges (e.g. $C > 10^7$) or on dense, highly correlated instances, dynamic programming memory demands become unsustainable and branch-and-bound trees expand exponentially.

#### 2. Dantzig Efficiency-Ordered Greedy Heuristic ($G_d(I)$)
The classic polynomial-time heuristic sorts all items by descending profit-to-weight density ratios:
$$r_i = \frac{p_i}{w_i}, \quad \text{with permutation } \pi \text{ such that } r_{\pi(1)} \ge r_{\pi(2)} \ge \dots \ge r_{\pi(n)}$$
Items are accumulated greedily in $O(n \log n)$ time until capacity is reached:
$$x_{\pi(j)} = 1 \iff \sum_{k=1}^j w_{\pi(k)} \le C$$
While this heuristic solves the continuous linear programming relaxation to exact optimality, it provides no worst-case integer optimality guarantee.

#### 3. Continuous Optimality Gap ($\Delta(I)$)
For any instance $I$, the target percentage suboptimality gap is defined as:
$$\Delta(I) = \begin{cases} 
0.0, & \text{if } OPT(I) = 0 \\
100 \times \frac{OPT(I) - G_d(I)}{OPT(I)}, & \text{if } OPT(I) > 0 
\end{cases}$$

---

## 2. Zero-Leakage Pre-Run Feature Space

To ensure that algorithm selection decisions occur strictly prior to executing expensive solvers, we extract an explicit, lightweight feature vector $\mathbf{x}(I)$ in $O(n)$ time directly from the problem specification tuple $\langle n, C, \mathbf{w}, \mathbf{p} \rangle$.

### 2.1 Baseline Feature Set ($\mathcal{F}_{\text{base}}$)
1. **Problem Scale:** Item count $n$, raw knapsack capacity $C$, total weight $\sum_{i=1}^n w_i$, total profit $\sum_{i=1}^n p_i$.
2. **Constraint Tightness:** Knapsack capacity ratio $\rho_C = \frac{C}{\sum w_i}$.
3. **First Moments:** Mean item weight $\mu_w = \frac{1}{n} \sum w_i$, mean item profit $\mu_p = \frac{1}{n} \sum p_i$.
4. **Extreme Values & Dispersion:** Maximum weight $\max w_i$, maximum profit $\max p_i$, maximum-to-mean profit ratio $\lambda_p = \frac{\max p_i}{\mu_p}$, maximum-to-mean weight ratio $\lambda_w = \frac{\max w_i}{\mu_w}$.
5. **Efficiency & Correlation:** Aggregate profit density $\bar{r} = \frac{\sum p_i}{\sum w_i}$, Pearson sample correlation $\rho_{w, p}$ (imputed to $0.0$ when vector variance is zero).

### 2.2 Domain-Informed Capacity-Bottleneck Features ($\mathcal{F}_{\text{opt}}$)
To resolve the feature vulnerability where decision trees conflate `small_capacity` instances with `greedy_trap` instances, we engineer two physical packing ratios:
$$\kappa_{\text{avg}} = \frac{C}{\mu_w} = \frac{n \cdot C}{\sum w_i}, \qquad \kappa_{\text{max}} = \frac{C}{\max w_i}$$
These estimators provide direct visibility into discrete capacity starvation without violating pre-run zero-leakage requirements.

---

## 3. Supervised Model Architectures

We benchmark five candidate architectures:
1. **DummyRegressor:** Empirical training set mean $\bar{y}_{\text{train}}$.
2. **Linear Regression (OLS):** Parametric linear hyperplane.
3. **Decision Tree Regressor:** CART tree depth-constrained to $\text{max\_depth} = 12$.
4. **Random Forest Regressor:** Bagged ensemble of 100 decorrelated trees with $\text{max\_depth} = 16$.
5. **HistGradientBoostingRegressor:** Histogram-binned boosted trees with $\text{max\_depth} = 10$.

---

## 4. The Reliability-Aware Decision Support Framework

```
                       [Incoming Knapsack Problem I]
                                     │
                     (Extract 13-15 Pre-Run Features)
                                     │
                                     ▼
                   [Random Forest Predictive Ensemble]
                    ├── Point Prediction:  μ(I)
                    └── Uncertainty (Std): σ(I)
                                     │
                 Compute Risk Upper Bound: U(I) = μ(I) + k·σ(I)
                                     │
                                     ▼
                     Is U(I) ≤ Tolerance Threshold τ?
                                     │
                    ┌────────────────┴────────────────┐
                    ▼ (YES)                           ▼ (NO: High Gap or High Uncertainty)
            [RECOMMEND GREEDY]                [RECOMMEND EXACT SOLVER]
            - Execute in O(n log n)           - Execute DP / Branch-and-Cut
            - Runtime ≈ 0 seconds             - Runtime = T_exact
            - Gap = Δ(I)                      - Gap = 0.00% (Guaranteed Optimal)
```

### 4.1 Ensemble Epistemic Uncertainty Estimation
In a Random Forest consisting of $B$ bagged estimators, each individual tree $b \in \{1, \dots, B\}$ outputs an independent leaf prediction $t_b(\mathbf{x})$.
- The ensemble point prediction is the sample mean across trees:
  $$\hat{\mu}(I) = \frac{1}{B} \sum_{b=1}^B t_b(\mathbf{x})$$
- The predictive uncertainty (epistemic disagreement among trees) is the standard deviation:
  $$\hat{\sigma}(I) = \sqrt{\frac{1}{B-1} \sum_{b=1}^B \left( t_b(\mathbf{x}) - \hat{\mu}(I) \right)^2}$$

### 4.2 Uncertainty-Gated Selection Rule
Given a user-defined suboptimality tolerance $\tau \in \mathbb{R}^+$ (e.g. $\tau = 1.0\%$ acceptable suboptimality):
A risk-averse decision maker formulates an upper prediction bound:
$$U_k(I) = \hat{\mu}(I) + k \cdot \hat{\sigma}(I)$$
where $k \ge 0$ parameterizes risk sensitivity (e.g. $k=1.0$ or $k=2.0$).

The routing decision policy $\delta(I)$ is:
$$\delta(I) = \begin{cases} 
\text{GREEDY}, & \text{if } U_k(I) \le \tau \\
\text{EXACT}, & \text{if } U_k(I) > \tau 
\end{cases}$$

### 4.3 Why This Prevents Catastrophic Regret Under Distribution Shift
Under naive point prediction ($\hat{\mu}(I) \le \tau$), an out-of-distribution instance belonging to an adversarial family (`greedy_trap`) produces an artificially deflated prediction ($\hat{\mu} \approx 1.7\%$). If the user sets $\tau = 2.0\%$, naive gating falsely runs the greedy heuristic and forfeits half the profit ($\Delta \approx 49.7\%$).

Under reliability-aware gating, out-of-distribution instances activate high tree variance ($\hat{\sigma}$ surges). Because $U_k(I) > \tau$, the system detects that the prediction cannot be trusted and routes the problem to the exact solver, neutralizing the adversarial trap.

---

## 5. The Algorithmic Alternative: $O(n \log n)$ Tri-Heuristic Portfolio

For extreme latency environments where no exact solver invocations are permissible, we formulate a multi-criteria heuristic portfolio:
$$G_{\text{portfolio}}(I) = \max \left( G_{\text{density}}(I), \, G_{\text{profit}}(I), \, G_{\text{weight}}(I) \right)$$
where:
1. $G_{\text{density}}$ sorts items by $p_i / w_i$ descending (Dantzig efficiency).
2. $G_{\text{profit}}$ sorts items by $p_i$ descending (high-value prioritization).
3. $G_{\text{weight}}$ sorts items by $w_i$ ascending (dense item packing).

Since all three strategies require $O(n \log n)$ sorting and a single linear accumulation scan, the portfolio incurs zero asymptotic overhead while achieving robust heuristic diversification.

