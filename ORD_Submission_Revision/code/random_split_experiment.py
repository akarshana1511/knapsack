"""
Multi-Seed Random Split Experiment Module (80/20 Train-Test).
Evaluates 5 regression models across 5 random seeds (0, 1, 2, 3, 4).
Computes MAE, RMSE, R2 with Mean, Standard Deviation, and 95% Confidence Intervals.
Outputs:
  - results/predictions/random_split_predictions.csv
  - results/metrics/random_split_metrics.csv
  - results/summary_tables/random_split_summary.csv
"""

import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.model_selection import train_test_split

from config import (
    BASELINE_FEATURES,
    COMBINED_FEATURES,
    TARGET_COL,
    RANDOM_SEEDS,
    PRED_DIR,
    METRICS_DIR,
    SUMMARY_DIR
)
from data_loader import get_preprocessed_dataset
from model_training import get_regression_models, compute_regression_metrics

def run_random_split_experiment():
    print("[Experiment A] Running Multi-Seed Random Split Evaluation...")
    os.makedirs(PRED_DIR, exist_ok=True)
    os.makedirs(METRICS_DIR, exist_ok=True)
    os.makedirs(SUMMARY_DIR, exist_ok=True)
    
    df = get_preprocessed_dataset()
    X = df[BASELINE_FEATURES]
    y = df[TARGET_COL]
    
    detailed_records = []
    sample_preds_list = []
    
    for seed in RANDOM_SEEDS:
        print(f"  Evaluating Seed {seed}...")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.20, random_state=seed
        )
        
        models = get_regression_models(seed=seed)
        seed_preds = pd.DataFrame({
            "instance_id": df.loc[X_test.index, "instance_id"].values,
            "family": df.loc[X_test.index, "family"].values,
            "seed": seed,
            "actual_gap": y_test.values
        })
        
        for name, model in models.items():
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            metrics = compute_regression_metrics(y_test, preds)
            
            detailed_records.append({
                "Seed": seed,
                "Model": name,
                "MAE": metrics["MAE"],
                "RMSE": metrics["RMSE"],
                "R2": metrics["R2"],
                "MedAE": metrics["MedAE"],
                "Max_Error": metrics["Max_Error"]
            })
            seed_preds[f"pred_{name}"] = preds
            
        sample_preds_list.append(seed_preds)
            
    df_metrics = pd.DataFrame(detailed_records)
    df_metrics.to_csv(os.path.join(METRICS_DIR, "random_split_metrics.csv"), index=False)
    
    pd.concat(sample_preds_list, ignore_index=True).to_csv(
        os.path.join(PRED_DIR, "random_split_predictions.csv"), index=False
    )
    
    # Aggregate Summary with 95% CI
    summary_rows = []
    for model_name, grp in df_metrics.groupby("Model"):
        n_samples = len(grp)
        t_crit = stats.t.ppf(0.975, df=n_samples - 1)
        
        mae_m, mae_s = grp["MAE"].mean(), grp["MAE"].std()
        rmse_m, rmse_s = grp["RMSE"].mean(), grp["RMSE"].std()
        r2_m, r2_s = grp["R2"].mean(), grp["R2"].std()
        
        summary_rows.append({
            "Model": model_name,
            "MAE_Mean": mae_m,
            "MAE_Std": mae_s,
            "MAE_95CI": f"{mae_m:.4f} +/- {t_crit * (mae_s / np.sqrt(n_samples)):.4f}",
            "RMSE_Mean": rmse_m,
            "RMSE_Std": rmse_s,
            "RMSE_95CI": f"{rmse_m:.4f} +/- {t_crit * (rmse_s / np.sqrt(n_samples)):.4f}",
            "R2_Mean": r2_m,
            "R2_Std": r2_s,
            "R2_95CI": f"{r2_m:.4f} +/- {t_crit * (r2_s / np.sqrt(n_samples)):.4f}"
        })
        
    df_summary = pd.DataFrame(summary_rows).sort_values("MAE_Mean")
    df_summary.to_csv(os.path.join(SUMMARY_DIR, "random_split_summary.csv"), index=False)
    
    # Provenance Comparison Table: Original Manuscript vs Exploratory vs Reproduced
    provenance_data = [
        {"Model": "Random Forest", "Data_Tier": "Tier 1: Original Manuscript (Single Seed)", "MAE": 0.43, "RMSE": 1.58, "R2": 0.988},
        {"Model": "Random Forest", "Data_Tier": "Tier 2: Exploratory Prototype (5 Seeds)", "MAE": 0.4111, "RMSE": 1.5657, "R2": 0.9886},
        {"Model": "Random Forest", "Data_Tier": "Tier 3: Newly Reproduced (5 Seeds, 95% CI)", "MAE": df_summary.loc[df_summary['Model']=='Random Forest', 'MAE_Mean'].values[0], "RMSE": df_summary.loc[df_summary['Model']=='Random Forest', 'RMSE_Mean'].values[0], "R2": df_summary.loc[df_summary['Model']=='Random Forest', 'R2_Mean'].values[0]},
        {"Model": "Hist Gradient Boosting", "Data_Tier": "Tier 3: Newly Reproduced (5 Seeds, 95% CI)", "MAE": df_summary.loc[df_summary['Model']=='Hist Gradient Boosting', 'MAE_Mean'].values[0], "RMSE": df_summary.loc[df_summary['Model']=='Hist Gradient Boosting', 'RMSE_Mean'].values[0], "R2": df_summary.loc[df_summary['Model']=='Hist Gradient Boosting', 'R2_Mean'].values[0]},
        {"Model": "Linear Regression (OLS)", "Data_Tier": "Tier 1: Original Manuscript (Single Seed)", "MAE": 2.38, "RMSE": 4.47, "R2": 0.907},
        {"Model": "Linear Regression (OLS)", "Data_Tier": "Tier 3: Newly Reproduced (5 Seeds, 95% CI)", "MAE": df_summary.loc[df_summary['Model']=='Linear Regression (OLS)', 'MAE_Mean'].values[0], "RMSE": df_summary.loc[df_summary['Model']=='Linear Regression (OLS)', 'RMSE_Mean'].values[0], "R2": df_summary.loc[df_summary['Model']=='Linear Regression (OLS)', 'R2_Mean'].values[0]}
    ]
    pd.DataFrame(provenance_data).to_csv(os.path.join(SUMMARY_DIR, "random_split_provenance_comparison.csv"), index=False)
    
    print("\n--- Multi-Seed Random Split Results (80/20) ---")
    print(df_summary[["Model", "MAE_Mean", "MAE_Std", "RMSE_Mean", "R2_Mean"]].to_string(index=False))
    return df_summary

if __name__ == "__main__":
    run_random_split_experiment()

