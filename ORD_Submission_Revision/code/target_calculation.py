"""
Target calculation and mathematical validation module for 0/1 Knapsack.
Defines the greedy density algorithm, optimality gap arithmetic,
and verification routines.
"""

import numpy as np
import pandas as pd

def compute_density_greedy_solution(weights, profits, capacity):
    """
    Computes standard Dantzig density-based greedy solution for 0/1 Knapsack.
    Items are sorted by efficiency e_i = p_i / w_i descending.
    Ties broken deterministically by item index.
    
    Parameters:
      weights: array-like of item weights (w_i > 0)
      profits: array-like of item profits (p_i >= 0)
      capacity: knapsack capacity C
      
    Returns:
      feasible_obj: total profit achieved by greedy packing
      weight_used: total weight packed (must be <= capacity)
      selected_indices: list of packed item indices
    """
    weights = np.asarray(weights, dtype=np.float64)
    profits = np.asarray(profits, dtype=np.float64)
    n = len(weights)
    
    if capacity <= 0 or n == 0:
        return 0.0, 0.0, []
        
    efficiencies = profits / np.maximum(weights, 1e-9)
    # Stable sort descending by efficiency
    sort_order = np.argsort(-efficiencies, kind="mergesort")
    
    accum_weight = 0.0
    accum_profit = 0.0
    selected = []
    
    for idx in sort_order:
        w = weights[idx]
        p = profits[idx]
        if accum_weight + w <= capacity:
            accum_weight += w
            accum_profit += p
            selected.append(idx)
            
    return accum_profit, accum_weight, selected

def compute_optimality_gap(optimal_value, greedy_value):
    """
    Computes percentage optimality gap:
      Delta(I) = 100.0 * (OPT(I) - G(I)) / OPT(I)
    
    Guards against OPT == 0:
      If OPT == 0, then feasible greedy obj must also be 0, yielding Delta = 0.0%.
    """
    opt = np.asarray(optimal_value, dtype=np.float64)
    greedy = np.asarray(greedy_value, dtype=np.float64)
    
    # Assert feasibility
    if np.any(greedy > opt + 1e-7):
        violators = np.where(greedy > opt + 1e-7)[0]
        raise ValueError(f"Greedy objective exceeds optimal value for {len(violators)} instances!")
        
    with np.errstate(divide="ignore", invalid="ignore"):
        gap = np.where(opt == 0, 0.0, 100.0 * (opt - greedy) / np.maximum(opt, 1e-12))
        
    return np.maximum(gap, 0.0)

def verify_dataset_targets(df):
    """
    Audits the entire dataset's stored greedy gap against the independent formula.
    """
    opt = df["optimal_objective_value"].values
    greedy = df["greedy_density_objective_value"].values
    stored_gap = df["greedy_gap_percent"].values
    
    recomputed_gap = compute_optimality_gap(opt, greedy)
    max_discrepancy = np.max(np.abs(stored_gap - recomputed_gap))
    
    return {
        "max_discrepancy": float(max_discrepancy),
        "matches_strictly": bool(max_discrepancy < 1e-4),
        "all_non_negative": bool((stored_gap >= 0.0).all()),
        "all_feasible": bool((greedy <= opt).all()),
        "zero_opt_count": int(np.sum(opt == 0))
    }

if __name__ == "__main__":
    from data_loader import load_raw_dataset
    df = load_raw_dataset()
    res = verify_dataset_targets(df)
    print("Dataset Target Verification Results:")
    for k, v in res.items():
        print(f"  {k}: {v}")

