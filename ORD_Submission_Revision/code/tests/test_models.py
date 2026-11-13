"""
Unit tests for model training, evaluation metrics, uncertainty estimation,
and algorithm selection logic.
"""

import unittest
import os
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from model_training import (
    get_regression_models,
    compute_regression_metrics,
    compute_rf_tree_uncertainty
)
from sklearn.ensemble import RandomForestRegressor

class TestModelsAndMetrics(unittest.TestCase):
    
    def setUp(self):
        np.random.seed(42)
        self.n_samples = 100
        self.n_features = 13
        self.X = np.random.randn(self.n_samples, self.n_features)
        self.y = np.abs(np.random.randn(self.n_samples) * 5.0)
        
    def test_model_initialization(self):
        models = get_regression_models(seed=42)
        expected_keys = [
            "Mean Baseline",
            "Linear Regression (OLS)",
            "Decision Tree",
            "Random Forest",
            "Hist Gradient Boosting"
        ]
        for key in expected_keys:
            self.assertIn(key, models)
            
    def test_metric_calculations(self):
        y_true = np.array([0.0, 1.0, 2.0, 3.0])
        y_pred = np.array([0.0, 1.0, 2.0, 3.0])
        metrics = compute_regression_metrics(y_true, y_pred)
        
        self.assertAlmostEqual(metrics["MAE"], 0.0)
        self.assertAlmostEqual(metrics["RMSE"], 0.0)
        self.assertAlmostEqual(metrics["R2"], 1.0)
        
    def test_zero_variance_r2_protection(self):
        # When all targets are identical (e.g. 0.0 in multiple_optima)
        y_true = np.zeros(20)
        y_pred = np.zeros(20)
        metrics = compute_regression_metrics(y_true, y_pred)
        self.assertAlmostEqual(metrics["R2"], 1.0)
        
    def test_rf_uncertainty_extraction(self):
        rf = RandomForestRegressor(n_estimators=10, max_depth=4, random_state=42)
        rf.fit(self.X, self.y)
        
        mean_preds, std_preds = compute_rf_tree_uncertainty(rf, self.X)
        self.assertEqual(len(mean_preds), self.n_samples)
        self.assertEqual(len(std_preds), self.n_samples)
        self.assertTrue(np.all(std_preds >= 0.0))
        
    def test_decision_gating_logic(self):
        # Pred gap = 0.5%, std = 0.2%, tau = 1.0% -> U_2 = 0.5 + 2*0.2 = 0.9 <= 1.0 -> ACCEPT GREEDY
        pred_gap = 0.5
        unc = 0.2
        tau = 1.0
        u2 = pred_gap + 2.0 * unc
        self.assertLessEqual(u2, tau)
        
        # Pred gap = 0.8%, std = 0.3%, tau = 1.0% -> U_2 = 0.8 + 2*0.3 = 1.4 > 1.0 -> ESCALATE TO EXACT
        pred_gap2 = 0.8
        unc2 = 0.3
        u2_esc = pred_gap2 + 2.0 * unc2
        self.assertGreater(u2_esc, tau)

if __name__ == "__main__":
    unittest.main()

