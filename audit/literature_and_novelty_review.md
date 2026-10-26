# Literature and Novelty Review

## Scope of this review

This is a focused literature audit for the project’s core technical direction:

- knapsack instance-space analysis,
- greedy heuristic performance prediction,
- family-level generalization under distribution shift,
- ML-based prediction of optimization performance.

The review below is intentionally conservative and only uses the relevant literature directions named in the project brief. It is not a complete global literature survey.

## Relevant literature directions

The following topics are directly relevant to the manuscript and should be used to frame the paper:

1. Instance-space analysis of hard combinatorial optimization problems.
2. Greedy heuristic quality and approximation behavior in knapsack.
3. Algorithm selection and performance prediction for optimization methods.
4. Generalization across unseen distributions and family shifts.
5. Out-of-distribution regression in structured problem domains.

The following paper titles are explicitly named in the experimental brief and are relevant to the manuscript’s framing:

- Pisinger, “Where are the hard knapsack problems?” (Computers & Operations Research, 2005)
- “Revisiting Where Are the Hard Knapsack Problems? Via Instance Space Analysis” (Computers & Operations Research, 2021)
- “Anytime Automatic Algorithm Selection for Knapsack” (2020)
- “Performance Prediction and Preselection for Optimization and Heuristic Solution Procedures” (2007)
- Bengio, Lodi and Prouvost, “Machine learning for combinatorial optimization: A methodological tour d’horizon” (European Journal of Operational Research, 2021)

These sources are relevant because they address the technical space of instance difficulty, optimization performance, and algorithm selection. The present project sits at the intersection of these themes, especially in the family-level transfer problem.

## Positioning of this project

The manuscript’s strongest contribution is not “predicting the gap for all knapsack instances.” It is more specific:

- pre-run structural features can predict greedy optimality gaps well in distribution;
- the same predictors fail badly under family shift;
- family-level transfer failure is concentrated in structurally deceptive families such as `greedy_trap` and `small_capacity`.

This is a meaningful and defensible scientific question because it tests whether a learned predictor is robust to distribution shift, not merely accurate under random split conditions.

## Novelty assessment

The project is not novel merely because the title is unique. Its novelty should be framed in terms of the evidence it provides:

- an empirically validated benchmark on a large 16,000-instance family-based dataset;
- clear comparison between in-distribution and family-held-out generalization;
- failure analysis tied to family-level structural properties;
- emphasis on when conventional regressors succeed and when they fail.

The project is strongest as a reproducible generalization study in instance-space analysis, not as a general-purpose algorithm-selection breakthrough.

## What remains unresolved

To make a strong claim of novelty in a peer-reviewed setting, the manuscript should do all of the following before submission:

1. provide a real literature matrix with verified citations and publication information;
2. compare against prior knapsack instance-space studies and algorithm-selection papers;
3. explain what is already known about family-level generalization failure;
4. clearly distinguish this work from broader ML-for-combinatorial-optimization work;
5. state the limitation that the current evidence supports family-shift analysis, not a universally robust predictor.

## Conclusion

The project has a credible and scientifically honest contribution: it demonstrates that strong in-distribution performance does not imply robust family-level transfer, and that the failure modes are concentrated in a few structurally adversarial families. That is a meaningful empirical result, but it should be framed as a generalization study and a benchmark-audit result rather than a broad algorithmic breakthrough.
