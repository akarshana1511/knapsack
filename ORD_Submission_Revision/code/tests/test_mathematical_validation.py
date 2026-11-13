"""
Unit and integration tests for mathematical validation of 0/1 knapsack targets.
"""

import unittest
import numpy as np
import os
import sys

# Ensure code directory is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from target_calculation import (
    compute_density_greedy_solution,
    compute_optimality_gap,
    verify_dataset_targets
)
from data_loader import load_raw_dataset

class TestMathematicalValidation(unittest.TestCase):
    
    def test_toy_greedy_solution(self):
        # 3 items: (p=60, w=10, eff=6), (p=100, w=20, eff=5), (p=120, w=30, eff=4)
        weights = [10, 20, 30]
        profits = [60, 100, 120]
        capacity = 50
        
        profit, weight, items = compute_density_greedy_solution(weights, profits, capacity)
        self.assertAlmostEqual(profit, 160.0) # items 0 and 1
        self.assertAlmostEqual(weight, 30.0)
        self.assertEqual(items, [0, 1])
        
    def test_greedy_trap_vulnerability(self):
        # Classic greedy trap: 
        # Item 1: p=2, w=1 (eff=2)
        # Item 2: p=100, w=100 (eff=1)
        # Capacity = 100
        # Greedy picks Item 1 (p=2), cannot fit Item 2 -> obj=2
        # Optimal picks Item 2 -> obj=100
        weights = [1, 100]
        profits = [2, 100]
        capacity = 100
        
        profit, weight, items = compute_density_greedy_solution(weights, profits, capacity)
        self.assertEqual(profit, 2.0)
        self.assertEqual(items, [0])
        
        gap = compute_optimality_gap(100.0, profit)
        self.assertAlmostEqual(gap, 98.0) # 98% gap
        
    def test_zero_capacity_or_zero_opt(self):
        # When OPT = 0, gap must be 0.0%
        gap = compute_optimality_gap(0.0, 0.0)
        self.assertEqual(gap, 0.0)
        
    def test_dataset_recomputed_gap_integrity(self):
        df = load_raw_dataset()
        res = verify_dataset_targets(df)
        self.assertTrue(res["matches_strictly"])
        self.assertTrue(res["all_non_negative"])
        self.assertTrue(res["all_feasible"])
        self.assertEqual(res["zero_opt_count"], 1) # exactly KB000838
        
if __name__ == "__main__":
    unittest.main()

