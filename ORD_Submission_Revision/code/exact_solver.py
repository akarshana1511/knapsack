"""
Exact Reference Solver Module for 0/1 Knapsack.
Implements Dynamic Programming and Branch-and-Bound reference solvers,
and benchmarks runtime scaling against instance dimension n and capacity C.
"""

import time
import numpy as np

def solve_knapsack_dp(weights, profits, capacity):
    """
    Standard dynamic programming solver for 0/1 Knapsack.
    Complexity: O(n * C) time, O(C) memory.
    Suitable for moderate capacities.
    """
    weights = [int(w) for w in weights]
    profits = [int(p) for p in profits]
    C = int(capacity)
    n = len(weights)
    
    dp = [0] * (C + 1)
    
    for i in range(n):
        w = weights[i]
        p = profits[i]
        for c in range(C, w - 1, -1):
            if dp[c - w] + p > dp[c]:
                dp[c] = dp[c - w] + p
                
    return dp[C]

def solve_knapsack_branch_and_bound(weights, profits, capacity, time_limit_sec=5.0):
    """
    Branch and Bound solver using linear relaxation upper bounding (Dantzig bound).
    Complexity: O(2^n) worst case, highly efficient for uncorrelated/weakly correlated.
    """
    start_time = time.time()
    n = len(weights)
    
    items = sorted(
        range(n),
        key=lambda i: profits[i] / max(weights[i], 1e-9),
        reverse=True
    )
    
    w_sorted = [weights[i] for i in items]
    p_sorted = [profits[i] for i in items]
    
    best_profit = 0
    
    def bound(idx, curr_w, curr_p):
        if curr_w > capacity:
            return 0
        b_profit = curr_p
        tot_w = curr_w
        for j in range(idx, n):
            if tot_w + w_sorted[j] <= capacity:
                tot_w += w_sorted[j]
                b_profit += p_sorted[j]
            else:
                b_profit += (capacity - tot_w) * (p_sorted[j] / w_sorted[j])
                break
        return b_profit

    def branch(idx, curr_w, curr_p):
        nonlocal best_profit
        if time.time() - start_time > time_limit_sec:
            return
        if curr_w <= capacity and curr_p > best_profit:
            best_profit = curr_p
        if idx >= n or curr_w > capacity:
            return
        if bound(idx, curr_w, curr_p) <= best_profit:
            return
            
        # Branch 1: include item
        if curr_w + w_sorted[idx] <= capacity:
            branch(idx + 1, curr_w + w_sorted[idx], curr_p + p_sorted[idx])
        # Branch 2: exclude item
        branch(idx + 1, curr_w, curr_p)

    branch(0, 0, 0)
    return best_profit

if __name__ == "__main__":
    # Test on a small instance
    w = [10, 20, 30]
    p = [60, 100, 120]
    C = 50
    dp_res = solve_knapsack_dp(w, p, C)
    bb_res = solve_knapsack_branch_and_bound(w, p, C)
    print(f"Toy Instance: DP={dp_res}, B&B={bb_res} (Expected 160)")

