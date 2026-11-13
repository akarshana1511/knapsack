"""
Experiment B: Comprehensive Leave-One-Family-Out (LOFO) Evaluation.
Executes 10-fold LOFO cross-validation where each fold holds out all 1,600 instances of one family.
Computes:
1. Per-fold metrics (MAE, RMSE, R2).
2. Pooled out-of-fold metrics across all 16,000 predictions.
3. Ensemble predictive uncertainty (standard deviation across individual trees in Random Forest).
4. Full instance-level prediction table for downstream statistical analysis.
"""

import os
os.environ["LOKY_MAX_CPU_COUNT"] = "2"
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "raw", "instances.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(OUT_DIR, exist_ok=True)

def calc_fold_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    var_y = np.var(y_true)
    if var_y < 1e-12:
        # Constant target family (e.g. multiple_optima where all gaps == 0.0)
        r2 = 1.0 if rmse < 1e-6 else 0.0
    else:
        r2 = r2_score(y_true, y_pred)
    return mae, rmse, r2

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
    family_col = "family"
    
    families = sorted(df[family_col].unique())
    print(f"Benchmark contains {len(families)} families: {families}")
    
    models = {
        "Mean Baseline": DummyRegressor(strategy="mean"),
        "Linear Regression (OLS)": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=12, random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=100, max_depth=16, random_state=42, n_jobs=-1),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(max_depth=10, random_state=42)
    }
    
    fold_records = []
    # Store out-of-fold predictions
    oof_predictions = {name: np.zeros(len(df)) for name in models.keys()}
    rf_uncertainty = np.zeros(len(df))
    
    for fold_idx, held_out_fam in enumerate(families, 1):
        print(f"\n[Fold {fold_idx}/10] Holding out family: {held_out_fam}...")
        train_mask = df[family_col] != held_out_fam
        test_mask = ~train_mask
        
        X_train, y_train = df.loc[train_mask, feature_cols], df.loc[train_mask, target_col]
        X_test, y_test = df.loc[test_mask, feature_cols], df.loc[test_mask, target_col]
        
        test_indices = np.where(test_mask)[0]
        
        for name, model in models.items():
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            oof_predictions[name][test_indices] = preds
            
            mae, rmse, r2 = calc_fold_metrics(y_test.values, preds)
            fold_records.append({
                "Held_Out_Family": held_out_fam,
                "Model": name,
                "MAE": mae,
                "RMSE": rmse,
                "R2": r2,
                "Actual_Mean_Gap": float(y_test.mean()),
                "Predicted_Mean_Gap": float(preds.mean())
            })
            
            if name == "Random Forest":
                # Compute ensemble tree predictions for uncertainty estimation
                tree_preds = np.array([tree.predict(X_test.values) for tree in model.estimators_])
                tree_std = tree_preds.std(axis=0)
                rf_uncertainty[test_indices] = tree_std
                print(f"  RF Held-Out MAE: {mae:.4f}% | RMSE: {rmse:.4f}% | R2: {r2:.4f} | Tree Std: {tree_std.mean():.4f}")
                
    df_folds = pd.DataFrame(fold_records)
    df_folds.to_csv(os.path.join(OUT_DIR, "exp2_lofo_fold_metrics.csv"), index=False)
    
    # Save instance-level prediction table
    inst_df = df[["instance_id", "family", "n", "capacity", "optimal_objective_value", "greedy_density_objective_value", "exact_solver_runtime_seconds", target_col]].copy()
    for name, preds in oof_predictions.items():
        col_safe = name.lower().replace(" ", "_").replace("(", "").replace(")", "")
        inst_df[f"pred_{col_safe}"] = preds
    inst_df["rf_uncertainty_std"] = rf_uncertainty
    inst_df["rf_residual"] = inst_df[target_col] - inst_df["pred_random_forest"]
    inst_df.to_csv(os.path.join(OUT_DIR, "exp2_lofo_instance_predictions.csv"), index=False)
    print(f"\nSaved instance-level predictions to: {os.path.join(OUT_DIR, 'exp2_lofo_instance_predictions.csv')}")
    
    # Compute Summary: Fold-Averaged vs Pooled Out-of-Fold
    y_all = df[target_col].values
    summary_rows = []
    
    for name in models.keys():
        sub = df_folds[df_folds["Model"] == name]
        fold_mae_mean = sub["MAE"].mean()
        fold_mae_std = sub["MAE"].std()
        fold_rmse_mean = sub["RMSE"].mean()
        fold_rmse_std = sub["RMSE"].std()
        fold_r2_mean = sub["R2"].mean()
        
        # Pooled metrics (calculated across all 16,000 instances simultaneously)
        preds_all = oof_predictions[name]
        pooled_mae = mean_absolute_error(y_all, preds_all)
        pooled_rmse = np.sqrt(mean_squared_error(y_all, preds_all))
        pooled_r2 = r2_score(y_all, preds_all)
        
        summary_rows.append({
            "Model": name,
            "Fold_Avg_MAE": fold_mae_mean,
            "Fold_Std_MAE": fold_mae_std,
            "Fold_Avg_RMSE": fold_rmse_mean,
            "Fold_Std_RMSE": fold_rmse_std,
            "Fold_Avg_R2": fold_r2_mean,
            "Pooled_OOF_MAE": pooled_mae,
            "Pooled_OOF_RMSE": pooled_rmse,
            "Pooled_OOF_R2": pooled_r2
        })
        
    df_summary = pd.DataFrame(summary_rows).sort_values("Pooled_OOF_MAE")
    df_summary.to_csv(os.path.join(OUT_DIR, "exp2_lofo_summary.csv"), index=False)
    
    print("\n=== LOFO Cross-Validation Summary (Fold-Averaged vs Pooled Out-of-Fold) ===")
    print(df_summary.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

if __name__ == "__main__":
    main()
