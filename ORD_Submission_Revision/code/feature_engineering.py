"""
Feature engineering module for 0/1 Knapsack instances.
Computes pre-run baseline features and domain-informed bottleneck features.
Guarantees strict zero-leakage compliance.
"""

import os
import numpy as np
import pandas as pd
from config import (
    BASELINE_FEATURES,
    DOMAIN_FEATURES,
    COMBINED_FEATURES,
    SUMMARY_DIR,
    AUDIT_DIR
)

def compute_instance_features(weights, profits, capacity):
    """
    Computes all 15 pre-run features from the raw problem tuple (w, p, C).
    Complexity: O(n). Zero post-run information used.
    
    Parameters:
      weights: array-like of item weights (w_i > 0)
      profits: array-like of item profits (p_i >= 0)
      capacity: knapsack capacity C
      
    Returns:
      dict: feature name -> float value
    """
    weights = np.asarray(weights, dtype=np.float64)
    profits = np.asarray(profits, dtype=np.float64)
    n = len(weights)
    
    total_w = float(np.sum(weights))
    total_p = float(np.sum(profits))
    avg_w = float(np.mean(weights)) if n > 0 else 0.0
    avg_p = float(np.mean(profits)) if n > 0 else 0.0
    max_w = float(np.max(weights)) if n > 0 else 0.0
    max_p = float(np.max(profits)) if n > 0 else 0.0
    
    cap_ratio = float(capacity / total_w) if total_w > 0 else 0.0
    
    # Pearson correlation with zero-variance guard
    std_w = float(np.std(weights))
    std_p = float(np.std(profits))
    if std_w > 1e-9 and std_p > 1e-9:
        corr = float(np.corrcoef(weights, profits)[0, 1])
        if np.isnan(corr):
            corr = 0.0
    else:
        corr = 0.0
        
    ratio_mean = float(total_p / total_w) if total_w > 0 else 0.0
    profit_max_to_mean = float(max_p / avg_p) if avg_p > 0 else 0.0
    weight_max_to_mean = float(max_w / avg_w) if avg_w > 0 else 0.0
    
    # Domain-informed bottleneck features
    items_fit_estimate = float(capacity / avg_w) if avg_w > 0 else 0.0
    max_fit_estimate = float(capacity / max_w) if max_w > 0 else 0.0
    
    return {
        "n": float(n),
        "capacity": float(capacity),
        "capacity_ratio": cap_ratio,
        "total_weight": total_w,
        "total_profit": total_p,
        "average_weight": avg_w,
        "average_profit": avg_p,
        "maximum_weight": max_w,
        "maximum_profit": max_p,
        "profit_weight_correlation": corr,
        "ratio_mean": ratio_mean,
        "profit_max_to_mean": profit_max_to_mean,
        "weight_max_to_mean": weight_max_to_mean,
        "items_fit_estimate": items_fit_estimate,
        "max_fit_estimate": max_fit_estimate
    }

def export_feature_metadata_and_correlations(df):
    """
    Exports feature definition table and correlation matrix.
    """
    os.makedirs(SUMMARY_DIR, exist_ok=True)
    
    # 1. Feature Definitions Table
    definitions = [
        {"Index": 1, "Feature": "n", "Category": "Scale", "Complexity": "O(1)", "Formula": "n = |w|", "Physical Meaning": "Number of available items in the candidate pool."},
        {"Index": 2, "Feature": "capacity", "Category": "Scale", "Complexity": "O(1)", "Formula": "C", "Physical Meaning": "Knapsack carrying capacity constraint."},
        {"Index": 3, "Feature": "capacity_ratio", "Category": "Constraint Tightness", "Complexity": "O(n)", "Formula": "C / sum(w_i)", "Physical Meaning": "Fraction of total item weight packable in the knapsack."},
        {"Index": 4, "Feature": "total_weight", "Category": "Scale", "Complexity": "O(n)", "Formula": "sum(w_i)", "Physical Meaning": "Sum of weights across all items in the pool."},
        {"Index": 5, "Feature": "total_profit", "Category": "Scale", "Complexity": "O(n)", "Formula": "sum(p_i)", "Physical Meaning": "Sum of profits across all items in the pool."},
        {"Index": 6, "Feature": "average_weight", "Category": "Central Tendency", "Complexity": "O(n)", "Formula": "mean(w_i)", "Physical Meaning": "Mean weight of candidate items."},
        {"Index": 7, "Feature": "average_profit", "Category": "Central Tendency", "Complexity": "O(n)", "Formula": "mean(p_i)", "Physical Meaning": "Mean profit of candidate items."},
        {"Index": 8, "Feature": "maximum_weight", "Category": "Dispersion / Extreme", "Complexity": "O(n)", "Formula": "max(w_i)", "Physical Meaning": "Weight of the heaviest item."},
        {"Index": 9, "Feature": "maximum_profit", "Category": "Dispersion / Extreme", "Complexity": "O(n)", "Formula": "max(p_i)", "Physical Meaning": "Profit of the most valuable item."},
        {"Index": 10, "Feature": "profit_weight_correlation", "Category": "Correlation", "Complexity": "O(n)", "Formula": "Pearson r(w, p)", "Physical Meaning": "Linear association between profit and weight (Pisinger hardness)."},
        {"Index": 11, "Feature": "ratio_mean", "Category": "Density", "Complexity": "O(n)", "Formula": "sum(p_i) / sum(w_i)", "Physical Meaning": "Aggregate profit density across the item pool."},
        {"Index": 12, "Feature": "profit_max_to_mean", "Category": "Dispersion", "Complexity": "O(n)", "Formula": "max(p_i) / mean(p_i)", "Physical Meaning": "Dominance ratio of the most valuable item."},
        {"Index": 13, "Feature": "weight_max_to_mean", "Category": "Dispersion", "Complexity": "O(n)", "Formula": "max(w_i) / mean(w_i)", "Physical Meaning": "Dominance ratio of the heaviest item."},
        {"Index": 14, "Feature": "items_fit_estimate", "Category": "Bottleneck (Domain)", "Complexity": "O(n)", "Formula": "C / mean(w_i)", "Physical Meaning": "Estimated number of average items packable into knapsack."},
        {"Index": 15, "Feature": "max_fit_estimate", "Category": "Bottleneck (Domain)", "Complexity": "O(n)", "Formula": "C / max(w_i)", "Physical Meaning": "Feasibility ratio of packing the single heaviest item."}
    ]
    df_def = pd.DataFrame(definitions)
    df_def.to_csv(os.path.join(SUMMARY_DIR, "feature_definitions.csv"), index=False)
    
    # 2. Correlation Matrix with Target
    feature_cols = COMBINED_FEATURES
    corr_df = df[feature_cols + ["greedy_gap_percent"]].corr()
    corr_df.to_csv(os.path.join(SUMMARY_DIR, "feature_correlation_matrix.csv"))
    
    print(f"Exported feature definitions to {SUMMARY_DIR}/feature_definitions.csv")
    print(f"Exported correlation matrix to {SUMMARY_DIR}/feature_correlation_matrix.csv")

if __name__ == "__main__":
    from data_loader import get_preprocessed_dataset
    df = get_preprocessed_dataset()
    export_feature_metadata_and_correlations(df)

