"""
Leave-One-Family-Out (LOFO) Cross-Validation Module.
Executes 10-fold LOFO across all 10 hardness families.
Evaluates in-family out-of-fold generalization, model failure modes,
and ensemble predictive uncertainty.
Outputs:
  - results/predictions/lofo_predictions.csv
  - results/metrics/lofo_family_metrics.csv
  - results/summary_tables/lofo_summary.csv
"""

import os
import sys
import numpy as np
import pandas as pd

from config import (
    BASELINE_FEATURES,
    COMBINED_FEATURES,
    TARGET_COL,
    FAMILY_COL,
    PRIMARY_SEED,
    PRED_DIR,
    METRICS_DIR,
    SUMMARY_DIR
)
from data_loader import get_preprocessed_dataset
from model_training import (
    get_regression_models,
    compute_regression_metrics,
    compute_rf_tree_uncertainty
)

def run_lofo_experiment():
    print("[Experiment B] Running Comprehensive Leave-One-Family-Out (LOFO) Evaluation...")
    os.makedirs(PRED_DIR, exist_ok=True)
    os.makedirs(METRICS_DIR, exist_ok=True)
    os.makedirs(SUMMARY_DIR, exist_ok=True)
    
    df = get_preprocessed_dataset()
    families = sorted(df[FAMILY_COL].unique())
    n_instances = len(df)
    
    models = get_regression_models(seed=PRIMARY_SEED)
    
    fold_metrics = []
    
    # Store out-of-fold predictions
    oof_preds = {name: np.zeros(n_instances) for name in models.keys()}
    rf_uncertainty = np.zeros(n_instances)
    
    # Also track improved RF with 15 features
    from sklearn.ensemble import RandomForestRegressor
    rf_opt = RandomForestRegressor(n_estimators=100, max_depth=16, min_samples_split=5, random_state=PRIMARY_SEED, n_jobs=2)
    oof_rf_opt = np.zeros(n_instances)
    rf_opt_uncertainty = np.zeros(n_instances)
    
    for fold_idx, held_out in enumerate(families, 1):
        print(f"  [Fold {fold_idx}/10] Holding out family: {held_out} (1,600 instances)...")
        train_mask = (df[FAMILY_COL] != held_out)
        test_mask = ~train_mask
        test_indices = np.where(test_mask)[0]
        
        X_train, y_train = df.loc[train_mask, BASELINE_FEATURES], df.loc[train_mask, TARGET_COL]
        X_test, y_test = df.loc[test_mask, BASELINE_FEATURES], df.loc[test_mask, TARGET_COL]
        
        for name, model in models.items():
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            oof_preds[name][test_indices] = preds
            
            metrics = compute_regression_metrics(y_test, preds)
            fold_metrics.append({
                "Held_Out_Family": held_out,
                "Feature_Set": "Baseline (13)",
                "Model": name,
                "MAE": metrics["MAE"],
                "RMSE": metrics["RMSE"],
                "R2": metrics["R2"],
                "Actual_Mean_Gap": float(y_test.mean()),
                "Predicted_Mean_Gap": float(np.mean(preds))
            })
            
            if name == "Random Forest":
                t_mean, t_std = compute_rf_tree_uncertainty(model, X_test)
                rf_uncertainty[test_indices] = t_std
                
        # Evaluate RF with Combined 15 Features
        X_train_opt = df.loc[train_mask, COMBINED_FEATURES]
        X_test_opt = df.loc[test_mask, COMBINED_FEATURES]
        rf_opt.fit(X_train_opt, y_train)
        preds_opt = rf_opt.predict(X_test_opt)
        oof_rf_opt[test_indices] = preds_opt
        t_mean_opt, t_std_opt = compute_rf_tree_uncertainty(rf_opt, X_test_opt)
        rf_opt_uncertainty[test_indices] = t_std_opt
        
        metrics_opt = compute_regression_metrics(y_test, preds_opt)
        fold_metrics.append({
            "Held_Out_Family": held_out,
            "Feature_Set": "Combined (15)",
            "Model": "Random Forest (Bottleneck Ext)",
            "MAE": metrics_opt["MAE"],
            "RMSE": metrics_opt["RMSE"],
            "R2": metrics_opt["R2"],
            "Actual_Mean_Gap": float(y_test.mean()),
            "Predicted_Mean_Gap": float(np.mean(preds_opt))
        })
        
    df_fold_metrics = pd.DataFrame(fold_metrics)
    df_fold_metrics.to_csv(os.path.join(METRICS_DIR, "lofo_family_metrics.csv"), index=False)
    
    # Save instance-level out-of-fold predictions
    df_oof = pd.DataFrame({
        "instance_id": df["instance_id"],
        "family": df[FAMILY_COL],
        "n": df["n"],
        "actual_gap": df[TARGET_COL],
        "pred_mean_baseline": oof_preds["Mean Baseline"],
        "pred_ols": oof_preds["Linear Regression (OLS)"],
        "pred_tree": oof_preds["Decision Tree"],
        "pred_rf": oof_preds["Random Forest"],
        "rf_uncertainty": rf_uncertainty,
        "pred_hgb": oof_preds["Hist Gradient Boosting"],
        "pred_rf_opt": oof_rf_opt,
        "rf_opt_uncertainty": rf_opt_uncertainty,
        "greedy_density_obj": df["greedy_density_objective_value"],
        "optimal_obj": df["optimal_objective_value"],
        "solver_runtime": df["exact_solver_runtime_seconds"]
    })
    df_oof.to_csv(os.path.join(PRED_DIR, "lofo_predictions.csv"), index=False)
    
    # Compute Pooled Out-of-Fold Summary
    summary_rows = []
    y_all = df[TARGET_COL].values
    
    for name in list(models.keys()) + ["Random Forest (Bottleneck Ext)"]:
        if name == "Random Forest (Bottleneck Ext)":
            preds = oof_rf_opt
            feat_set = "Combined (15)"
        else:
            preds = oof_preds[name]
            feat_set = "Baseline (13)"
            
        pooled_metrics = compute_regression_metrics(y_all, preds)
        # Average across the 10 folds
        sub = df_fold_metrics[df_fold_metrics["Model"] == name]
        mean_fold_mae = sub["MAE"].mean()
        std_fold_mae = sub["MAE"].std()
        
        summary_rows.append({
            "Model": name,
            "Feature_Set": feat_set,
            "Mean_Fold_MAE": mean_fold_mae,
            "Std_Fold_MAE": std_fold_mae,
            "Pooled_OOF_MAE": pooled_metrics["MAE"],
            "Pooled_OOF_RMSE": pooled_metrics["RMSE"],
            "Pooled_OOF_R2": pooled_metrics["R2"]
        })
        
    df_summary = pd.DataFrame(summary_rows).sort_values("Pooled_OOF_MAE")
    df_summary.to_csv(os.path.join(SUMMARY_DIR, "lofo_summary.csv"), index=False)
    
    print("\n--- Leave-One-Family-Out (LOFO) Pooled Results ---")
    print(df_summary[["Model", "Feature_Set", "Mean_Fold_MAE", "Pooled_OOF_MAE", "Pooled_OOF_R2"]].to_string(index=False))
    return df_summary

if __name__ == "__main__":
    run_lofo_experiment()

