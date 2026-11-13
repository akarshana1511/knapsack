"""
Model training and evaluation utility module.
Provides standard regression models, metric calculations, and ensemble uncertainty extractors.
"""

import os
os.environ["LOKY_MAX_CPU_COUNT"] = "2"

import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, median_absolute_error

def get_regression_models(seed=42):
    """
    Returns the standard suite of regression algorithms.
    """
    return {
        "Mean Baseline": DummyRegressor(strategy="mean"),
        "Linear Regression (OLS)": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=12, random_state=seed),
        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            max_depth=16,
            min_samples_split=5,
            random_state=seed,
            n_jobs=2
        ),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(
            max_depth=10,
            random_state=seed
        )
    }

def compute_regression_metrics(y_true, y_pred):
    """
    Computes MAE, RMSE, R2, MedAE, MaxError with zero-variance protection.
    """
    y_true = np.asarray(y_true, dtype=np.float64)
    y_pred = np.asarray(y_pred, dtype=np.float64)
    
    mae = float(mean_absolute_error(y_true, y_pred))
    rmse = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    medae = float(median_absolute_error(y_true, y_pred))
    max_err = float(np.max(np.abs(y_true - y_pred)))
    
    var_true = float(np.var(y_true))
    if var_true < 1e-12:
        # Constant target in slice
        r2 = 1.0 if rmse < 1e-6 else 0.0
    else:
        r2 = float(r2_score(y_true, y_pred))
        
    return {
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2,
        "MedAE": medae,
        "Max_Error": max_err
    }

def compute_rf_tree_uncertainty(rf_model, X):
    """
    Extracts tree-level predictions and computes ensemble standard deviation.
    Uncertainty sigma(I) = std(T_1(I), ..., T_B(I)).
    """
    # X may be DataFrame or ndarray
    if hasattr(X, "values"):
        X_arr = X.values
    else:
        X_arr = np.asarray(X)
        
    tree_preds = np.array([tree.predict(X_arr) for tree in rf_model.estimators_])
    tree_mean = np.mean(tree_preds, axis=0)
    tree_std = np.std(tree_preds, axis=0)
    
    return tree_mean, tree_std

