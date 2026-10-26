# Manuscript Submission Outline

## 1. Title
Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families: A Benchmark Study on the 16,000-Instance Zenodo Dataset

## 2. Abstract
Report the validated results and keep the abstract strictly limited to evidence-based findings.

## 3. Keywords
0/1 knapsack; greedy heuristic; optimality gap prediction; leave-one-family-out evaluation; distribution shift; instance-space analysis.

## 4. Introduction
Motivate the problem, define the gap, and explain why family-held-out evaluation matters.

## 5. Related work
Cite the benchmark and instance-space literature, plus ML for optimization and algorithm-selection work.

## 6. Research questions and contributions
State the specific questions and the realistic contribution: benchmark-based generalization analysis.

## 7. Dataset and benchmark description
Describe the official benchmark and explain why it is the source of truth.

## 8. Feature engineering
Describe the pre-solve features and note that no target-derived variables are used.

## 9. Experimental methodology
Random split, LOFO, and sensitivity analysis.

## 10. Results
Report the valid random-split and LOFO results.

## 11. Family failure analysis
Discuss `greedy_trap`, `small_capacity`, `multiple_optima`, and other challenging families.

## 12. Discussion
Focus on what is and is not established.

## 13. Limitations and threats to validity
Explain the constraints of the evidence and the realistic scope.

## 14. Conclusion
State the main finding: in-distribution performance is strong; family-shift generalization remains limited.

## 15. References
Use verified sources and keep the bibliography focused.
