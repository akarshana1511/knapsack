# 0/1 Knapsack Benchmark Dataset (2026)

## Overview

This dataset contains a reproducible collection of 16,000 0/1 Knapsack Problem instances together with exact solutions, linear programming relaxations, deterministic greedy solutions, instance metadata, and transparent difficulty measures.

The dataset is intended for benchmarking and teaching in:

- exact and heuristic optimisation,
- dynamic programming,
- branch-and-bound and mixed-integer programming,
- linear-programming relaxation,
- approximation and greedy algorithms,
- algorithm engineering, and
- machine learning for combinatorial optimisation.

The benchmark contains 16 problem dimensions, 10 instance families, and 100 replicates for every family-dimension pair:

```text
16 dimensions × 10 families × 100 replicates = 16,000 instances
```

Every dimension hence contains 1,000 instances, and every family contains 1,600 instances across the full release.

The dataset is designed as a controlled and analysis-ready benchmark rather than an exhaustive catalogue of all possible knapsack instance distributions.

------------------------------------------------------------------------

## Dataset Contents

The Zenodo release contains 23 uploaded files:

- 16 ZIP archives, one for each problem dimension;
- `instances.csv`, the master summary table for all 16,000 instances;
- `generate_knapsack_dataset.py`, the self-contained dataset generator;
- `build_zenodo_release.py`, the deterministic archive-building script;
- `validate_knapsack_dataset.py`, the independent release validator;
- `validation_report.json`, the results of the release validation;
- `requirements.txt`, the Python package versions used for this release; and
- `README.md`, this document.

The large item and solution tables are stored within the dimension archives so that users can download only the problem sizes needed for an experiment.

------------------------------------------------------------------------

## Dimension Archives

Each dimension is distributed as a separate ZIP archive. Note that every archive contains 1,000 instances, namely 100 instances from each of the 10 benchmark families.

| Dimension \(n\) | Archive | Item rows | Solution rows |
|---:|---|---:|---:|
| 10 | `knapsack_n0010.zip` | 10,000 | 5,000 |
| 20 | `knapsack_n0020.zip` | 20,000 | 5,000 |
| 30 | `knapsack_n0030.zip` | 30,000 | 5,000 |
| 50 | `knapsack_n0050.zip` | 50,000 | 5,000 |
| 75 | `knapsack_n0075.zip` | 75,000 | 5,000 |
| 100 | `knapsack_n0100.zip` | 100,000 | 5,000 |
| 150 | `knapsack_n0150.zip` | 150,000 | 5,000 |
| 250 | `knapsack_n0250.zip` | 250,000 | 5,000 |
| 400 | `knapsack_n0400.zip` | 400,000 | 5,000 |
| 650 | `knapsack_n0650.zip` | 650,000 | 5,000 |
| 1,000 | `knapsack_n1000.zip` | 1,000,000 | 5,000 |
| 1,600 | `knapsack_n1600.zip` | 1,600,000 | 5,000 |
| 2,500 | `knapsack_n2500.zip` | 2,500,000 | 5,000 |
| 4,000 | `knapsack_n4000.zip` | 4,000,000 | 5,000 |
| 6,500 | `knapsack_n6500.zip` | 6,500,000 | 5,000 |
| 10,000 | `knapsack_n10000.zip` | 10,000,000 | 5,000 |

Instance IDs are sequential across dimension blocks, from `KB000001` to `KB016000`. Each archive contains 1,000 consecutive instance IDs.

For a dimension `n`, the corresponding archive contains:

```text
instances_n<n>.csv
items_n<n>.csv
solutions_n<n>.csv
```

For example, `knapsack_n1000.zip` contains:

```text
instances_n1000.csv
items_n1000.csv
solutions_n1000.csv
```

The dimension-specific instance table is an exact subset of the master
`instances.csv` file.

------------------------------------------------------------------------

## Mathematical Model

For item weights `w_i`, profits `p_i`, capacity `C`, and binary decision variables `x_i`, every instance has the form:

```text
maximize    sum_i p_i x_i
subject to  sum_i w_i x_i <= C
            x_i in {0, 1}
```

All weights, profits, capacities, and feasible integer objective values are integers. The weights and profits are strictly positive.

------------------------------------------------------------------------

## Instance Families

The dataset contains the following 10 families.

### Uncorrelated

Weights and profits are independent discrete uniform random draws. This provides a general, neutral baseline for testing.

### Weakly Correlated

Profits are approximately equal to their weights, with bounded random variation added. This makes weight a useful, but not perfect, indicator of profit.

### Strongly Correlated

Each item's profit is its weight plus a fixed positive amount. This produces a strong relationship between weights and profits.

### Subset Sum

Each item's profit is exactly equal to its weight. Maximising profit is therefore equivalent to packing the knapsack as fully as possible.

### Inverse Strongly Correlated

Each item's weight is its profit plus a fixed positive amount. This gives every item a common weight overhead relative to its profit.

### Almost Equal Weights

All items have similar weights while their profits vary independently. This places greater emphasis on profit ordering and the number of items selected.

### Multiple Optima

All items have the same weight and profit, and the knapsack can hold exactly a specified number of them. Any subset containing that number of items is an optimal solution.

### Greedy Trap

These instances are designed to mislead a simple profit-to-weight greedy strategy. A highly attractive item prevents the selection of a combination of other items with greater total profit.

### Small Capacity

Weights and profits are uncorrelated, but the knapsack capacity is only 5% to 15% of the total weight of all items.

### Large Capacity

Weights and profits are uncorrelated, but the knapsack capacity is 85% to 95% of the total weight of all items.

Inside each dimension block, instance IDs are assigned in the family order listed above. Each family occupies 100 consecutive IDs.



------------------------------------------------------------------------

## CSV Formats

All CSV files use:

- UTF-8 encoding,
- comma separators,
- one header row,
- `.` as the decimal separator,
- lowercase `true` and `false`, and
- empty fields where a value cannot be determined.

Public item indices are one-based. The entries in each solution vector follow `item_index` order.

### Master and dimension-specific `instances` files

Each row represents one complete knapsack instance.

#### Instance identifiers

`dataset_version`: Dataset release version.

`instance_id`: Stable identifier from `KB000001` to `KB016000`.

`family`: Instance-family name.

`n`: Number of items.

`replicate`: Replicate number from 1 to 100 within a family--dimension pair.

`seed`: Unsigned 64-bit deterministic instance seed.

#### Problem characteristics

`capacity`: Integer knapsack capacity.

`target_capacity_ratio`: Capacity ratio requested by the family generator, where applicable.

`total_weight`, `total_profit`: Sums of all item weights and profits.

`capacity_ratio`: Actual capacity divided by total item weight.

`average_weight`, `average_profit`: Mean item weight and profit.

`maximum_weight`, `maximum_profit`: Largest item weight and profit.

`profit_weight_correlation`: Pearson correlation between item weights and profits. The field is empty if either vector is constant.

#### Exact optimisation results

`optimal_status`: Status of the exact integer solution. Every released row is `proven_optimal`.

`optimal_objective_value`, `optimal_total_weight`: Objective and used capacity of the stored optimal vector.

`exact_solver`, `exact_solver_version`, `exact_solver_status`: Exact backend, solver version, and certification status.

`exact_solver_runtime_seconds`: Observed wall-clock runtime for the exact solve.

`exact_best_bound`, `exact_relative_gap`, `exact_absolute_gap`

: Solver certificate fields. Since integer objectives are used, a valid upper bound strictly below `optimal_objective_value + 1` proves the objective exact.

`exact_result_source`: Whether the result was computed during the release run or recovered from a checkpoint. All rows in this release use `computed`.

`dynamic_programming_runtime_seconds`: Runtime of the capacity-indexed dynamic program when that backend was used; otherwise empty.

`dynamic_programming_operation_estimate`: Deterministic estimate of the capacity-indexed DP transition count.

#### Relaxation and heuristic results

`lp_relaxation_value`: Objective of the continuous fractional-knapsack relaxation.

`greedy_density_objective_value`: Objective from decreasing profit-to-weight density order.

`greedy_profit_objective_value`: Objective from decreasing profit order.

`greedy_weight_objective_value`: Objective from increasing weight order.

`best_heuristic_objective_value`, `best_heuristic_method`: Best objective among the three deterministic greedy methods and the method that produced it.

#### Difficulty and solution information

`greedy_gap_percent`: Percentage gap between the exact optimum and density-greedy solution.

`lp_gap_percent`: Percentage gap between the LP relaxation and exact optimum.

`lp_to_best_known_gap_percent`: Relative LP-to-lower-bound gap, using the exact optimum when available.

`solution_density`: Fraction of items selected in the representative integer solution.

`solution_source`: Source of the representative integer solution. Every released row uses `optimal`.

`unique_optimum`: `true`, `false`, or empty when uniqueness was not determined.

`uniqueness_status`: Provenance of the uniqueness result.

`difficulty_score`, `difficulty_estimate`: Transparent teaching-oriented score and its `easy`, `medium`, or `hard` label.

### Dimension-specific `items` files

Each row represents one item.

`instance_id`: Foreign key to `instances.csv`.

`item_id`: Stable item identifier such as `KB000001-I0001`.

`item_index`: One-based position within the instance.

`weight`, `profit`: Positive integer item weight and profit.

`profit_weight_density`: Item profit divided by item weight.

### Dimension-specific `solutions` files

Each instance has five rows: `optimal`, `lp_relaxation`, `greedy_density`, `greedy_profit`, and `greedy_weight`.

`instance_id`: Foreign key to `instances.csv`.

`solution_type`: Exact, LP-relaxation, or heuristic solution type.

`status`: Certification or computation status.

`objective_value`, `total_weight`: Objective and total used weight of the vector.

`selected_item_count`: Number of strictly positive variables.

`fractional_item_count`: Number of variables strictly between zero and one.

`is_feasible`, `is_integral`: Stored validation flags.

`solution_vector`: Compact JSON array containing the complete binary or fractional vector.

------------------------------------------------------------------------

## Instance Generation

The default dimensions are:

```text
n = 10, 20, 30, 50, 75, 100, 150, 250,
    400, 650, 1000, 1600, 2500, 4000, 6500, 10000
```

Unless a family specifies otherwise, capacity is drawn between 35% and 65% of total item weight and rounded to the nearest integer. The default weight and profit bounds are 1 through 1000.

Every instance seed is derived from:

```text
base_seed | family | n | replicate
```

using BLAKE2b-64 with the personalisation string `KBDS-v1`. Random draws use NumPy's explicitly selected `PCG64` bit generator. The release base seed is:

```text
20260807
```

This makes item data independent of Python's process-random hash function and independent of the order in which family--dimension cells are requested.

------------------------------------------------------------------------

## Exact Optimisation and LP Relaxation

Exact solutions use a hybrid pipeline.

1. A capacity-indexed dynamic program is used when the dimension and estimated transition count remain within the configured DP limits.
2. Larger instances are solved as binary mixed-integer programs through AMPL, using CPLEX as the primary solver and HiGHS as a certificate fallback.

The release contains:

```text
11,877 exact solutions from dynamic programming
 4,122 exact solutions from AMPL/CPLEX
     1 exact solution from AMPL/HiGHS
16,000 proven-optimal solutions in total
```

External MIP solving uses integral profits and requires an accepted best-bound gap below one objective unit. The stored vector, objective, feasibility, best bound, and gap values are checked before an instance is labelled `proven_optimal`.

The LP relaxation is solved analytically as fractional knapsack in decreasing profit-to-weight density order. A representative LP optimum contains whole items, at most one fractional item, and then zero-valued items.

Three deterministic greedy solutions are also supplied using decreasing density, decreasing profit, and increasing weight order.

------------------------------------------------------------------------

## Difficulty Measures

The dataset includes `greedy_gap_percent`, `lp_gap_percent`, solution density, uniqueness information, and a teaching-oriented difficulty score.

The score combines:

- 65% normalised logarithmic DP state-space scale; and
- 35% normalised density-greedy solution gap.

The resulting labels in this release are:

```text
 2,404 easy instances
12,807 medium instances
   789 hard instances
```

It should be emphasised that score is a transparent proxy for teaching and exploratory analysis. It is not a formal complexity classification or a machine-independent measurement of solver difficulty.

------------------------------------------------------------------------

## Verification

The release includes `validate_knapsack_dataset.py` and its generated `validation_report.json`.

The validator independently checks:

- archive membership and ZIP CRC integrity;
- CSV schemas and exact row counts;
- stable ID ordering and family--dimension balance;
- deterministic seed and item regeneration;
- item identifiers, values, and density fields;
- feasibility and integrality of stored vectors;
- objective and total-weight calculations;
- independent reproduction of the analytic LP and three greedy solutions;
- integer-objective exact-certificate bounds; and
- difficulty and uniqueness metadata.

All 16 dimension archives and all 16,000 instances passed the release validation. The dataset contains:

```text
16,000 instances
27,335,000 item rows
80,000 solution rows
160 family--dimension cells
100 instances per family--dimension cell
```

------------------------------------------------------------------------

## Reproducibility

The Python environment used for the release is recorded in `requirements.txt`. AMPL and CPLEX are external solver installations and are not distributed with the dataset.

To regenerate the canonical raw CSV dataset:

```bash
python -m pip install -r requirements.txt
python generate_knapsack_dataset.py
```

To rebuild the 16 Zenodo dimension archives from the raw CSV directory:

```bash
python build_zenodo_release.py
```

To validate a completed release and write a new report:

```bash
python validate_knapsack_dataset.py \
  --release-dir knapsack_benchmark_zenodo_v1.0.0 \
  --report validation_report.json
```

Solver runtime fields are observed wall-clock measurements and will differ between computers. The item data, capacities, deterministic heuristics, LP solutions, and certified objective values are reproducible for the recorded configuration.

------------------------------------------------------------------------

## How to Use

Download and extract only the required dimension. For example:

```bash
unzip knapsack_n1000.zip
```

The extracted files can be read with Python's standard CSV module:

```python
import csv

with open("instances_n1000.csv", newline="", encoding="utf-8") as handle:
    instances = csv.DictReader(handle)
    first_instance = next(instances)
    print(first_instance["instance_id"], first_instance["optimal_objective_value"])
```

The larger `items` files should be streamed or read in chunks rather than loaded into spreadsheet software. The complete item table contains more rows than a conventional worksheet can display.

------------------------------------------------------------------------

## Design and Data Quality Notes

- Instance IDs are stable and sequential but do not represent difficulty ranking.
- Every released instance has a certified exact optimum.
- Complete optimal vectors are provided, but separate formal proof files or full solver logs are not included.
- `unique_optimum` is known for 12,700 instances and undetermined for 3,300 instances. An empty value means unknown, not false.
- Difficulty labels are designed for teaching and exploratory stratification, not as universal performance classes.
- Runtime fields are machine-dependent and should not be compared across computers without controlling the hardware and software environment.
- The data are synthetic and contain no personal, confidential, or third-party source records.
- Licensing terms for the uploaded data and software are declared in the Zenodo record. No separate licence files are included in this distribution.

------------------------------------------------------------------------

## Intended Use

This dataset may be useful for:

- benchmarking exact knapsack algorithms and MIP solvers,
- comparing dynamic programming and branch-and-bound methods,
- evaluating greedy heuristics and LP bounds,
- teaching integrality gaps and approximation behaviour,
- analysing solution density and optimal-solution uniqueness,
- algorithm-selection and machine-learning experiments,
- computational optimisation coursework, and
- reproducible student or research projects.

------------------------------------------------------------------------

## Citation

If you use this dataset, please cite the Zenodo DOI:
10.5281/zenodo.21976185
