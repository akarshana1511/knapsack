# Literature Matrix for the Knapsack Gap-Prediction Study

## Scope

This matrix captures the core literature directions relevant to the project’s actual evidence: pre-run instance characterization, greedy-knapsack performance prediction, family-held-out generalization, and algorithm selection under distribution shift.

## Matrix

| Citation | Research problem | Dataset and instance families | Features used | Algorithms and models | Evaluation protocol | Main findings | Limitations | Relationship to this study | What this study adds |
|---|---|---|---|---|---|---|---|---|---|
| Pisinger, “Where are the hard knapsack problems?” (2005) | Understand which knapsack instances are difficult for exact and heuristic algorithms | Benchmark-style synthetic knapsack instances; family-based difficulty structure discussed conceptually | Structural instance descriptors and family generation properties | Exact methods, heuristics, and hardness analysis | Instance-space analysis and qualitative difficulty comparisons | Hardness is highly sensitive to instance family and structural properties | Mainly descriptive and not a prediction paper | Important background for family-driven hardness and instance-space framing | Provides empirical evidence on family shift for greedy-gap prediction rather than only hardness characterization |
| “Revisiting Where Are the Hard Knapsack Problems? Via Instance Space Analysis” (2021) | More formal instance-space analysis of knapsack hardness | Synthetic benchmark families and structured problem generators | Structural dataset descriptors and family-level geometry | Analysis of hardness patterns across families | Instance-space visualization and characterization | Hardness varies systematically with instance structure and family composition | Focus is on problem hardness, not predictive modeling of greedy gap | Supports the idea that family structure matters and that generalization is not uniform | Extends the analysis from hardness characterization to predictive generalization under family-held-out evaluation |
| “Anytime Automatic Algorithm Selection for Knapsack” (2020) | Select among algorithms based on instance characteristics | Knapsack benchmarks and algorithm portfolios | Pre-run instance descriptors; portfolio features | Portfolio/algo-selection systems | Portfolio performance evaluation | Algorithm performance can be predicted from instance structures and used to select methods | Often focuses on algorithm portfolios rather than exact greedy-gap regression | Related because the study asks whether instance features can support strategic solver choice | Provides a concrete benchmark framing for when predictions are useful or unreliable |
| “Performance Prediction and Preselection for Optimization and Heuristic Solution Procedures” (2007) | Use instance structure to predict performance of optimization procedures | Optimization benchmarks and heuristic evaluation settings | Pre-solving instance features | Regression and preselection strategies | Performance prediction and procedure selection | Predicting algorithm behavior from instance structure is possible in some settings | Not specific to family-held-out knapsack gaps | Related to prediction-based routing and algorithm selection | Shows the general logic of performance prediction, but this study finds severe family-shift limitations |
| Bengio, Lodi and Prouvost (2021) | Machine learning for combinatorial optimization; methodological review | Broad combinatorial optimization literature | Problem features, graph descriptors, learned representations | ML-augmented optimization, surrogate prediction, algorithm selection | Literature review and methodological synthesis | ML can support optimization, but domain-specific evaluation is crucial | Methodological review rather than an empirical knapsack benchmark | Frames the broader ML for combinatorial optimization context | This study contributes an empirical cautionary note: strong in-distribution performance does not imply robust family transfer |
| Performance prediction and distribution-shift literature in structured domains | Understand when predictive models fail under unseen domains | Domain benchmarks with shift across subpopulations | Structural and statistical features | Regression, robustness methods, uncertainty estimation | OOD validation, family-held-out evaluation | Distribution shift can invalidate models that are strong in-distribution | Often not tied to knapsack specifically | Relevant because the project’s main result is a family-shift failure pattern | Confirms that the observed knapsack failure is a general transfer problem, not a measurement artifact |

## Interpretation for this project

The literature supports the core idea that pre-run features can assist algorithm selection and performance prediction in optimization. However, the project’s actual empirical result is narrower and more cautious:

- strong in-distribution predictive accuracy is achievable,
- family-held-out generalization is weak for several structurally deceptive families,
- the central challenge is not merely model accuracy but transfer across distributions.

This makes the present study best framed as a benchmark and generalization analysis, not as a broad claim of a universal algorithm-selection solution.

## Research gap identified

The gap this project addresses is not whether all optimization performance can be predicted from instance features. The gap is whether a conventional regression pipeline can predict greedy optimality gaps across structurally different knapsack families without retraining. The evidence suggests that the answer is partially yes in-distribution and no in several OOD family settings.

## Verification status

This matrix is intentionally conservative. The bibliographic references are the ones already named in the prompt and are directly relevant to the project framing. A final journal-ready version should still be checked against official publisher pages or institutional repositories before submission.
