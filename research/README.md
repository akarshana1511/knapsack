# Research Project README

## Benchmark scope

This project uses the official Zenodo benchmark as the primary dataset for scientific analysis.

- Source file: `../data/raw/instances.csv`
- Benchmark: 0/1 Knapsack Benchmark Dataset
- Provenance: DOI `10.5281/zenodo.21976185`
- Total instances: 16,000
- Families: 10
- Dimensions: 16

## Excluded from primary analysis

The file `../knapsack_dataset.csv` is a separate synthetic dataset generated locally and is not part of the final benchmark evidence. It is excluded from the main manuscript claims and should remain outside the core report unless explicitly reintroduced as a secondary synthetic experiment.

## Reproduction setup

1. Create a Python environment with the dependencies from `../requirements.txt`.
2. Run the benchmark pipeline using the official dataset.
3. Validate the dataset using the checks already documented in the audit folder.
4. Report only benchmark results computed on the official dataset.

## Scientific disclaimer

This project is built around rigorous, benchmark-based evidence. It is intentionally conservative: no synthetic-only results are used as the primary evidence for the paper.
