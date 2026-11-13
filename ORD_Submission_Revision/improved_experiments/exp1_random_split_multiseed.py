"""
Experiment A: Repeated Random Split Evaluation (Multi-Seed).
Evaluates 5 regression models across 5 distinct random seeds (0, 1, 2, 3, 4).
Computes MAE, RMSE, R2, and reports Mean +/- Standard Deviation and 95% Confidence Intervals.
"""

import os
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "raw", "instances.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(OUT_DIR, exist_ok=True)

SEEDS = [0, 1, 2, 3, 4]

def get_models(seed):
    return {
        "Mean Baseline": DummyRegressor(strategy="mean"),
        "Linear Regression (OLS)": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=12, random_state=seed),
        "Random Forest": RandomForestRegressor(n_estimators=100, max_depth=16, random_state=seed, n_jobs=-1),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(max_depth=10, random_state=seed)
    }

def main():
    print(f"Loading benchmark dataset from: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    
    # Feature Engineering (Zero-Leakage)
    df["profit_weight_correlation"] = df["profit_weight_correlation"].fillna(0.0)
    df["ratio_mean"] = df["total_profit"] / df["total_weight"]
    df["profit_max_to_mean"] = df["maximum_profit"] / df["average_profit"]
    df["weight_max_to_mean"] = df["maximum_weight"] / df["average_weight"]
    
    feature_cols = [
        "n", "capacity", "capacity_ratio", "total_weight", "total_profit",
        "average_weight", "average_profit", "maximum_weight", "maximum_profit",
        "profit_weight_correlation", "ratio_mean", "profit_max_to_mean", "weight_max_to_mean"
    ]
    target_col = "greedy_gap_percent"
    
    X = df[feature_cols]
    y = df[target_col]
    
    seed_records = []
    
    for seed in SEEDS:
        print(f"\n--- Running Random Split Seed: {seed} ---")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.20, random_state=seed
        )
        models = get_models(seed)
        for name, model in models.items():
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            mae = mean_absolute_error(y_test, y_pred)
            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
            r2 = r2_score(y_test, y_pred)
            seed_records.append({
                "Seed": seed,
                "Model": name,
                "MAE": mae,
                "RMSE": rmse,
                "R2": r2
            })
            print(f"  {name:25s} | MAE: {mae:.4f}% | RMSE: {rmse:.4f}% | R2: {r2:.4f}")
            
    df_seeds = pd.DataFrame(seed_records)
    df_seeds.to_csv(os.path.join(OUT_DIR, "exp1_random_split_multiseed.csv"), index=False)
    
    # Compute Aggregates with 95% Confidence Intervals
    summary_rows = []
    for model_name, grp in df_seeds.groupby("Model"):
        n_samples = len(grp)
        t_crit = stats.t.ppf(0.975, df=n_samples - 1)
        
        mae_mean = grp["MAE"].mean()
        mae_std = grp["MAE"].std()
        mae_ci = t_crit * (mae_std / np.sqrt(n_samples))
        
        rmse_mean = grp["RMSE"].mean()
        rmse_std = grp["RMSE"].std()
        rmse_ci = t_crit * (rmse_std / np.sqrt(n_samples))
        
        r2_mean = grp["R2"].mean()
        r2_std = grp["R2"].std()
        r2_ci = t_crit * (r2_std / np.sqrt(n_samples))
        
        summary_rows.append({
            "Model": model_name,
            "MAE_Mean": mae_mean,
            "MAE_Std": mae_std,
            "MAE_95CI": mae_ci,
            "RMSE_Mean": rmse_mean,
            "RMSE_Std": rmse_std,
            "RMSE_95CI": rmse_ci,
            "R2_Mean": r2_mean,
            "R2_Std": r2_std,
            "R2_95CI": r2_ci
        })
        
    df_summary = pd.DataFrame(summary_rows).sort_values("MAE_Mean")
    df_summary.to_csv(os.path.join(OUT_DIR, "exp1_random_split_summary.csv"), index=False)
    
    print("\n=== Multi-Seed Random Split Aggregate Summary (N=5 Seeds) ===")
    print(df_summary.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

if __name__ == "__main__":
    main()

