# Final Research Package Overview

## Project scope

This project is based on the official Zenodo benchmark for the 0/1 knapsack problem.

- Benchmark file: `data/raw/instances.csv`
- Source: Zenodo DOI `10.5281/zenodo.21976185`
- Benchmark size: 16,000 instances
- Instance families: 10
- Problem sizes: 16

Important: the smaller synthetic dataset `knapsack_dataset.csv` is excluded from the final paper evidence and from the main results section.

## Core validated findings

1. Random-split evaluation is very strong for tree-based regressors.
2. Leave-one-family-out evaluation shows severe transfer failure on several families.
3. `greedy_trap` and `small_capacity` are the major out-of-distribution failure modes.
4. The data support a cautious interpretation: predictive models learn the task within distribution but are not robust across unseen families.

## Deliverables present in the repository

- `audit/project_inventory.md`
- `audit/data_validation_report.md`
- `audit/reproduction_report.md`
- `audit/literature_and_novelty_review.md`
- `audit/literature_matrix.md`
- `audit/official_benchmark_only.md`
- `audit/final_research_audit.md`
- `audit/journal_target_shortlist.md`
- `paper/revised_manuscript_draft.md`
- `research/README.md`
- `research/results/*`
- `research/src/*`

## Scientific interpretation

The most defensible contribution is a benchmark-driven study of generalization under family shift. This is not a claim of universal predictive robustness. It is a reproducible demonstration that random-split accuracy is misleading when the problem includes structurally different families.

## Reproducibility note

The results reported in the project are based on the official benchmark file in `data/raw/instances.csv` and the scripts in `research/src/`.
