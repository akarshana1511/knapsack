# Final Research Audit

## Verified benchmark and source-of-truth status

The project uses the official Zenodo benchmark as the sole source of evidence for the final scientific conclusions.

- Dataset: `data/raw/instances.csv`
- Benchmark: 0/1 Knapsack Benchmark Dataset
- Provenance: Zenodo DOI `10.5281/zenodo.21976185`
- Verified size: 16,000 instances
- Verified family counts: 10 families, each with 1,600 instances
- Verified dimensions: 16 sizes, each with 1,000 instances

The smaller synthetic dataset `knapsack_dataset.csv` is excluded from final manuscript claims.

## Verified facts

- The benchmark description is consistent with the locally available data.
- The exact-gap arithmetic matches the stored labels to numerical tolerance.
- The random-split MAE and R² values reproduce the reported in-distribution metrics.
- The LOFO failure pattern reproduces the manuscript’s central message: strong in-distribution performance but severe family-shift failure.
- The strongest observed failures are on `greedy_trap` and `small_capacity`.

## Scientifically defensible claims

The current evidence supports the following statements:

1. Pre-run instance features predict greedy optimality gaps well under random split evaluation.
2. Out-of-distribution family transfer is poor for several structurally distinct families.
3. The main challenge is family-level distribution shift rather than random noise or a minor dataset artifact.
4. The model is not yet a reliable general-purpose predictor across all unseen knapsack families.

## Claims that remain limited or unresolved

The following claims should not be overstated:

- the method is not a universally robust predictor of greedy gaps;
- the method is not yet validated as a general algorithm-selection policy for all unseen families;
- the current feature set is not sufficient to guarantee improved transfer performance;
- the paper should not claim broad methodological novelty beyond a benchmark-driven generalization study.

## Current status of the full prompt

The project has completed the core validation, reproduction, and official-benchmark analysis phases. A revised manuscript draft has been created and the benchmark-only scope has been enforced. Remaining activities of a fully polished submission program would require a deeper iterative revision cycle, additional peer-review-style literature verification, and more extensive statistical analysis.

The project is therefore in a defensible, publication-minded state for a benchmark study, but not yet in a final journal-submission state without further polishing.
