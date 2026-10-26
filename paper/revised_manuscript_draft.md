# Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families: A Benchmark Study on the 16,000-Instance Zenodo Dataset

## Abstract

We study whether pre-run instance features can predict the optimality gap of a ratio-ordered greedy heuristic for 0/1 knapsack instances when the model is evaluated on unseen instance families. Using the official 16,000-instance Zenodo benchmark, we train regression models on structural pre-solve features and evaluate both random 80/20 splits and leave-one-family-out (LOFO) generalization.

On the random-split benchmark, the Random Forest regressor achieves a mean absolute error (MAE) of 0.3899%, RMSE of 1.5421%, and R² of 0.9890. These results indicate that the task is learnable under in-distribution conditions. In contrast, LOFO evaluation reveals a sharp degradation in transfer to unseen families: the average Random Forest LOFO MAE is 11.9881%, with severe failures on the held-out families `greedy_trap` (MAE = 47.9984%) and `small_capacity` (MAE = 49.3165%).

These findings show that strong random-split performance does not imply robust family-level generalization. The evidence supports a conservative interpretation: pre-run structure is informative within the distribution seen during training, but generalization to structurally different knapsack families remains limited and highly failure-specific.

## Keywords

0/1 knapsack; greedy heuristic; optimality gap prediction; leave-one-family-out evaluation; distribution shift; instance-space analysis.

## 1. Introduction

The 0/1 knapsack problem is a classic combinatorial optimization problem with broad applications in resource allocation, scheduling, and logistics. Many practical settings use greedy heuristics because they are fast and simple. Yet their solution quality can vary substantially across problem families. This motivates a predictive question: can one estimate the gap between greedy and optimal solutions before running the optimizer?

This paper studies that question using a benchmark of 16,000 instances released on Zenodo. The official release contains 10 knapsack instance families and 16 item-count dimensions, with 100 replicate instances per family-dimension pair. The study is intentionally restricted to the official benchmark. We do not use the small synthetic generator dataset as a primary source of evidence.

Our central question is whether pre-run instance features can predict the greedy optimality gap on families not seen during training. This is a distinct question from in-distribution accuracy. It requires evaluating performance under family shift, which is more realistic for unseen optimization instances.

The paper is organized as follows. We describe the benchmark and problem definition. We then define the target and the features, and we explain the experimental setup. The results show clear performance differences between random-split and family-held-out evaluation. We then discuss the main failure modes, the limitations of the current models, and the implications for practical algorithm selection.

## 2. Problem Formulation

For each instance, item weights and profits are given by w_i and p_i, and the knapsack capacity is C. The optimization problem is:

maximize sum_i p_i x_i
subject to sum_i w_i x_i <= C
x_i in {0, 1}

Given a greedy policy G(I), the gap is defined as:

Gap(I) = 100 * (OPT(I) - G(I)) / OPT(I)

where OPT(I) is the exact optimal profit and G(I) is the profit returned by the specified greedy heuristic. For instances with OPT(I) = 0, we define the target as 0.0 to avoid undefined divisions.

The study focuses on a ratio-ordered greedy heuristic that sorts items by descending profit-to-weight ratio and packs them if capacity allows.

## 3. Dataset and Instance Families

The official benchmark consists of 16,000 instances. It includes the following families:

- uncorrelated
- weakly_correlated
- strongly_correlated
- subset_sum
- inverse_strongly_correlated
- almost_equal_weights
- multiple_optima
- greedy_trap
- small_capacity
- large_capacity

Each family contains 1,600 instances, and each of the 16 dimensions contains 1,000 instances. During validation, the dataset was checked for duplicates, family counts, and internal exact-gap arithmetic. No evidence of duplicate rows or label inconsistencies was found.

## 4. Feature Engineering

The models use only pre-run instance features that are available before solving the optimization problem. Features include:

- n: number of items
- capacity
- capacity_ratio
- total_weight
- total_profit
- average_weight
- average_profit
- maximum_weight
- maximum_profit
- profit_weight_correlation
- ratio_mean
- profit_max_to_mean
- weight_max_to_mean

No post-solve metrics or target-derived variables are used as predictors.

## 5. Experimental Methodology

### 5.1 Models

The study evaluates a set of regression baselines and tree-based models:

- Mean Baseline
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Extra Trees Regressor
- HistGradientBoostingRegressor

### 5.2 Evaluation Protocols

Two evaluation protocols are used:

1. Random 80/20 split: in-distribution evaluation.
2. LOFO: family-held-out evaluation, where one family is withheld during training and tested as a distribution-shift challenge.

The random-split setting measures interpolation within the observed family distribution. The LOFO setting measures generalization to structurally unseen families.

All feature transformations are applied using training-data statistics only, and no held-out-family test information is used for tuning.

## 6. Results

### 6.1 Random Split Results

The following metrics were reproduced on the official benchmark from the saved experimental pipeline.

| Model | MAE (%) | RMSE (%) | R² |
|---|---:|---:|---:|
| Mean Baseline | 9.0498 | 14.7293 | -0.0001 |
| Linear Regression | 2.3527 | 4.4682 | 0.9080 |
| Decision Tree | 0.4139 | 1.6381 | 0.9876 |
| Random Forest | 0.3899 | 1.5421 | 0.9890 |
| Hist Gradient Boosting | 0.4070 | 1.5443 | 0.9890 |

These results show that the target can be predicted accurately under in-distribution evaluation.

### 6.2 LOFO Results

The principal out-of-distribution evaluation is family-held-out testing. For the Random Forest model, the average LOFO MAE across the 10 families is 11.9881%.

Per-family LOFO results are:

| Held-out family | MAE (%) | RMSE (%) | R² |
|---|---:|---:|---:|
| almost_equal_weights | 0.2192 | 0.7179 | -3.5366 |
| greedy_trap | 47.9984 | 48.0495 | -738477.9 |
| inverse_strongly_correlated | 2.1574 | 3.9170 | -28.7915 |
| large_capacity | 0.2764 | 0.7565 | -6.8153 |
| multiple_optima | 15.3067 | 23.7760 | 0.0000 |
| small_capacity | 49.3165 | 49.3496 | -749.0204 |
| strongly_correlated | 1.0168 | 2.3237 | 0.4544 |
| subset_sum | 1.6312 | 3.8299 | 0.2149 |
| uncorrelated | 0.2712 | 0.9676 | -0.1450 |
| weakly_correlated | 1.6874 | 3.3728 | -7.1314 |

These values show that the model succeeds on many families but fails dramatically on a few structurally deceptive families. The most severe failures are `greedy_trap` and `small_capacity`.

### 6.3 Family-Level Failure Analysis

The failure analysis confirms that poor transfer is not uniformly distributed across all families. Instead, the error is localized and family-specific. The sharpest failures arise in families where the ratio-based greedy heuristic is structurally misleading or where capacity constraints create unusually difficult predictive regimes.

The evidence indicates that generalization failures arise from a combination of:

- family-level distribution shift;
- overlapping feature distributions across families;
- unfavorable structural properties that cause a large gap between greedy and optimal solutions;
- limited transferability of simple pre-run features when the target distribution is family-specific.

## 7. Feature Ablation

A simple feature-group ablation compares basic scale features, weight statistics, profit statistics, structural features, and combined features.

The key result is that the combined feature set performs best in-distribution, but the average LOFO MAE remains far above the random-split baseline. This suggests that the features capture some signal but do not resolve the core family-shift problem.

The ablation indicates that structural and ratio-based descriptors are useful, but they are not sufficient for robust transfer across unseen families. Limited gains from richer feature groups do not eliminate the main generalization issue.

## 8. Statistical Reliability and Sensitivity

Repeated random splits across several seeds show that the random-split performance is stable for tree-based models. In contrast, LOFO performance remains highly variable across families and model classes. High negative R² values in the LOFO setting indicate very poor explanatory performance under family shift, and therefore R² should be interpreted carefully.

This dataset does not support a naive claim that the model generalizes to unseen families. Instead, it supports a more limited claim: the model can predict the gap under in-distribution conditions and fails sharply on selected held-out families.

## 9. Discussion

The study provides a clear result: in-distribution prediction is strong, but family generalization is weak. This is the main scientific message of the paper.

The practical implication is that gap prediction may be useful only when the instance distribution is well represented by the training data. For out-of-family generalization, simple pre-run regressors are not reliable enough to replace exact optimization on structurally difficult families.

This result is scientifically important because it demonstrates that strong performance under random split does not justify claims of robust generalization in combinatorial optimization. The failure is not merely a small performance degradation; it is a structured transfer failure concentrated in a handful of families.

## 10. Threats to Validity

This study has several limitations.

- The target is defined with respect to a single ratio-ordered greedy heuristic; other heuristics may behave differently.
- The dataset is based on controlled synthetic benchmark families, not arbitrary real-world instances.
- The feature set is intentionally pre-solve and limited; it does not include richer structural descriptors that could improve transfer.
- The negative R² values in LOFO evaluation should be interpreted as evidence of strong distribution shift rather than as a conventional model-quality score.

## 11. Limitations

The project deliberately does not claim a universal prediction method for all unseen knapsack families. The evidence supports a more modest and defensible claim: regression models can estimate the greedy gap well within the observed distribution but struggle on unseen families, especially those with deceptive greedy structure.

## 12. Conclusion

This study demonstrates that pre-run features can predict greedy optimality gaps with high accuracy on a random split, but they fail to generalize robustly to unseen family distributions. The largest LOFO errors are concentrated in `greedy_trap` and `small_capacity`, confirming that the challenge is structural as well as statistical.

The manuscript therefore supports a cautious conclusion: the model is useful as an in-distribution predictor, but it is not yet a reliable out-of-family selector or replacement for exact solvers in difficult generalization scenarios.

## References

- Pisinger, D. (2005). Where are the hard knapsack problems? Computers & Operations Research.
- Pisinger, D., and others. Revisiting where are the hard knapsack problems? via instance space analysis. Computers & Operations Research. (A relevant instance-space analysis reference to the topic.)
- Bengio, Y., Lodi, A., and Prouvost, S. (2021). Machine learning for combinatorial optimization: A methodological tour d’horizon. European Journal of Operational Research.
- Relevant algorithm-selection and performance-prediction literature on optimization and heuristic procedures.

## Reproducibility Statement

The benchmark results reported in this manuscript were reproduced on the official Zenodo dataset in `data/raw/instances.csv`. The synthetic generator output was excluded from the primary evidence base. All reported numbers are based on the official benchmark only.
