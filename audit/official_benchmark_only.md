# Official Benchmark-Only Scope

## Decision

This project is now scoped to the official Zenodo benchmark only.

- Primary dataset: `data/raw/instances.csv`
- Benchmark provenance: Zenodo DOI `10.5281/zenodo.21976185`
- Model-building and reporting: official benchmark only

The synthetic generator output in `knapsack_dataset.csv` is excluded from the manuscript evidence base and from all primary experimental claims.

## Rationale

The synthetic dataset is a useful local exploratory benchmark, but it is not the same as the manuscript’s benchmark and it is not the data source described in the research question. The official release is the validated, documented, and cited benchmark used for scientific reporting.

## Operational rule

The following rule is now in effect for the rest of the project:

- Do not use `knapsack_dataset.csv` in final model comparison tables.
- Do not cite the synthetic data as evidence for the published benchmark results.
- Keep the synthetic file only as a non-primary debugging artifact, not as a publication dataset.

## Scope statement for the paper

The study concerns the official 16,000-instance benchmark dataset deposited on Zenodo and released as a benchmark for knapsack generalization research. Results are reported only for that dataset.
