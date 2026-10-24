"""Generate a reproducible dataset of 0/1 Knapsack instances."""

import numpy as np
import pandas as pd


RANDOM_SEED = 42
INSTANCES_PER_FAMILY = 100
FEATURE_COLUMNS = [
    "n_items",
    "capacity_ratio",
    "weight_mean",
    "weight_std",
    "weight_min",
    "weight_max",
    "weight_q25",
    "weight_q75",
    "profit_mean",
    "profit_std",
    "profit_min",
    "profit_max",
    "profit_q25",
    "profit_q75",
    "ratio_mean",
    "ratio_std",
    "ratio_min",
    "ratio_max",
    "weight_profit_correlation",
]


def generate_items(family, n_items, rng):
    """Create positive integer weights and profits for one benchmark family."""
    if family == "Uncorrelated":
        weights = rng.integers(1, 1001, size=n_items)
        profits = rng.integers(1, 1001, size=n_items)
    elif family == "Weakly Correlated":
        weights = rng.integers(100, 1001, size=n_items)
        profits = np.maximum(1, weights + rng.integers(-100, 101, size=n_items))
    elif family == "Strongly Correlated":
        weights = rng.integers(1, 1001, size=n_items)
        profits = weights + 100
    elif family == "Inverse Strongly Correlated":
        weights = rng.integers(1, 1001, size=n_items)
        profits = 1001 - weights
    elif family == "Almost Strongly Correlated":
        weights = rng.integers(1, 1001, size=n_items)
        profits = np.maximum(1, weights + rng.integers(-10, 11, size=n_items))
    elif family == "Subset-Sum":
        weights = rng.integers(1, 1001, size=n_items)
        profits = weights.copy()
    elif family == "Bounded":
        # Repeated draws from a small set of item types create bounded multiplicities.
        type_count = max(2, n_items // 5)
        type_weights = rng.integers(1, 1001, size=type_count)
        type_profits = rng.integers(1, 1001, size=type_count)
        item_types = rng.integers(0, type_count, size=n_items)
        weights = type_weights[item_types]
        profits = type_profits[item_types]
    elif family == "Uncorrelated with Similar Weights":
        weights = rng.integers(100, 111, size=n_items)
        profits = rng.integers(1, 1001, size=n_items)
    elif family == "Similar Weights":
        weights = rng.integers(1000, 1101, size=n_items)
        profits = rng.integers(1, 1001, size=n_items)
    elif family == "Circle":
        weights = rng.integers(1, 1000, size=n_items)
        profits = np.maximum(1, np.rint(np.sqrt(1000**2 - weights**2))).astype(int)
    else:
        raise ValueError(f"Unknown knapsack family: {family}")

    return weights.astype(int), profits.astype(int)


def solve_exact(weights, profits, capacity):
    """Return the optimal profit using exact one-dimensional 0/1 DP."""
    dp = np.zeros(capacity + 1, dtype=np.int64)
    for weight, profit in zip(weights, profits):
        if weight <= capacity:
            dp[weight:] = np.maximum(dp[weight:], dp[:-weight] + profit)
    return int(dp[capacity])


def solve_greedy(weights, profits, capacity):
    """Return profit from ratio-ordered greedy selection."""
    ratios = profits / weights
    order = np.argsort(-ratios, kind="stable")
    total_weight = 0
    total_profit = 0
    for index in order:
        if total_weight + weights[index] <= capacity:
            total_weight += int(weights[index])
            total_profit += int(profits[index])
    return total_profit


def extract_features(weights, profits, capacity):
    """Extract instance features available before either solver is run."""
    weights = np.asarray(weights, dtype=float)
    profits = np.asarray(profits, dtype=float)
    ratios = profits / weights
    correlation = float(np.corrcoef(weights, profits)[0, 1])
    if not np.isfinite(correlation):
        correlation = 0.0

    return {
        "n_items": int(len(weights)),
        "capacity_ratio": float(capacity / weights.sum()),
        "weight_mean": float(np.mean(weights)),
        "weight_std": float(np.std(weights)),
        "weight_min": float(np.min(weights)),
        "weight_max": float(np.max(weights)),
        "weight_q25": float(np.quantile(weights, 0.25)),
        "weight_q75": float(np.quantile(weights, 0.75)),
        "profit_mean": float(np.mean(profits)),
        "profit_std": float(np.std(profits)),
        "profit_min": float(np.min(profits)),
        "profit_max": float(np.max(profits)),
        "profit_q25": float(np.quantile(profits, 0.25)),
        "profit_q75": float(np.quantile(profits, 0.75)),
        "ratio_mean": float(np.mean(ratios)),
        "ratio_std": float(np.std(ratios)),
        "ratio_min": float(np.min(ratios)),
        "ratio_max": float(np.max(ratios)),
        "weight_profit_correlation": correlation,
    }


def main():
    rng = np.random.default_rng(RANDOM_SEED)
    families = [
        "Uncorrelated",
        "Weakly Correlated",
        "Strongly Correlated",
        "Inverse Strongly Correlated",
        "Almost Strongly Correlated",
        "Subset-Sum",
        "Bounded",
        "Uncorrelated with Similar Weights",
        "Similar Weights",
        "Circle",
    ]
    rows = []

    for family in families:
        for _ in range(INSTANCES_PER_FAMILY):
            n_items = int(rng.integers(20, 61))
            weights, profits = generate_items(family, n_items, rng)
            capacity_fraction = float(rng.uniform(0.25, 0.75))
            capacity = max(1, int(capacity_fraction * weights.sum()))

            features = extract_features(weights, profits, capacity)
            optimum = solve_exact(weights, profits, capacity)
            greedy_profit = solve_greedy(weights, profits, capacity)
            gap = 100.0 * (optimum - greedy_profit) / optimum if optimum else 0.0
            rows.append(
                {
                    "family": family,
                    **features,
                    "optimality_gap_pct": gap,
                }
            )

    columns = ["family", *FEATURE_COLUMNS, "optimality_gap_pct"]
    dataset = pd.DataFrame(rows, columns=columns)
    dataset.to_csv("knapsack_dataset.csv", index=False)
    print(
        f"Saved {len(dataset)} instances across {len(families)} families "
        "to knapsack_dataset.csv"
    )


if __name__ == "__main__":
    main()
