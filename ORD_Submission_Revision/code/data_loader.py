"""
Data loading module for the 0/1 Knapsack Benchmark Dataset.
"""

import os
import numpy as np
import pandas as pd
from config import DATA_PATH

def load_raw_dataset(path=DATA_PATH):
    """Load the raw Zenodo benchmark dataset with validation."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Authoritative dataset not found at: {path}")
    df = pd.read_csv(path)
    return df

def get_preprocessed_dataset(path=DATA_PATH):
    """Load dataset and compute pre-run zero-leakage features."""
    df = load_raw_dataset(path)
    
    # Impute missing correlation for zero-variance item vectors
    df["profit_weight_correlation"] = df["profit_weight_correlation"].fillna(0.0)
    
    # Compute baseline derived features
    df["ratio_mean"] = df["total_profit"] / df["total_weight"]
    df["profit_max_to_mean"] = df["maximum_profit"] / df["average_profit"]
    df["weight_max_to_mean"] = df["maximum_weight"] / df["average_weight"]
    
    # Compute domain-informed capacity bottleneck features
    df["items_fit_estimate"] = df["capacity"] / df["average_weight"]
    df["max_fit_estimate"] = df["capacity"] / df["maximum_weight"]
    
    # Compute portfolio gap
    opt_val = df["optimal_objective_value"].values
    best_heur = df["best_heuristic_objective_value"].values
    with np.errstate(divide="ignore", invalid="ignore"):
        df["portfolio_gap_percent"] = np.where(
            opt_val == 0,
            0.0,
            (opt_val - best_heur) / np.maximum(opt_val, 1e-12) * 100.0
        )
    
    return df

if __name__ == "__main__":
    df = get_preprocessed_dataset()
    print(f"Loaded {len(df)} instances. Columns: {len(df.columns)}")
