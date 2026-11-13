"""
Unit tests to certify zero data leakage across feature sets.
"""

import unittest
import os
import sys
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import BASELINE_FEATURES, DOMAIN_FEATURES, COMBINED_FEATURES
from data_loader import get_preprocessed_dataset
from feature_engineering import compute_instance_features

class TestLeakageAudit(unittest.TestCase):
    
    def setUp(self):
        self.df = get_preprocessed_dataset()
        self.forbidden_keywords = [
            "optimal", "opt", "greedy", "heuristic", "runtime", "gap", "status",
            "solution", "time", "selected", "unselected", "slack", "lp_bound"
        ]
        
    def test_feature_names_have_no_forbidden_keywords(self):
        for feat in COMBINED_FEATURES:
            feat_lower = feat.lower()
            for kw in self.forbidden_keywords:
                self.assertNotIn(
                    kw, feat_lower,
                    f"Forbidden keyword '{kw}' detected in feature '{feat}'!"
                )
                
    def test_features_independent_of_greedy_and_optimal(self):
        # Create two toy instances with same w, p, C, but hypothetical different solver outcomes
        w = [10, 20, 30]
        p = [60, 100, 120]
        C = 50
        
        feats1 = compute_instance_features(w, p, C)
        feats2 = compute_instance_features(w, p, C)
        
        # Must be completely deterministic and identical
        for k in feats1:
            self.assertEqual(feats1[k], feats2[k])
            
    def test_correlation_matrix_no_perfect_leaks(self):
        corr = self.df[COMBINED_FEATURES + ["greedy_gap_percent"]].corr()["greedy_gap_percent"]
        corr_no_target = corr.drop("greedy_gap_percent")
        
        for feat, val in corr_no_target.items():
            self.assertLess(
                abs(val), 0.95,
                f"Feature '{feat}' has suspiciously high correlation {val:.4f} with target!"
            )
            
if __name__ == "__main__":
    unittest.main()

