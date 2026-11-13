"""
Experiment C: Forensic Generalization and Distribution Shift Analysis.
Investigates the root causes of out-of-distribution failure under family shift:
1. Family-specific target statistics (mean, std, median, IQR, skewness, min, max).
2. Quantifies covariate shift between training families and held-out test family (KS-statistic & Cohen's d).
3. Evaluates in-distribution vs. out-of-distribution overfitting gap.
4. Granular residual analysis across held-out families.
5. Gini feature importance decomposition.
"""

import os
os.environ["LOKY_MAX_CPU_COUNT"] = "2"
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "raw", "instances.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(OUT_DIR, exist_ok=True)

def main():
    print(f"Loading benchmark dataset from: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    
    # Feature Engineering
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
    
    # 1. Target Distribution Statistics by Family
    print("\n--- 1. Computing Family-Specific Target Statistics ---")
    fam_stats = []
    for fam, grp in df.groupby(family_col):
        vals = grp[target_col].values
        q25, q75 = np.percentile(vals, [25, 75])
        fam_stats.append({
            "Family": fam,
            "Count": len(grp),
            "Mean_Gap": float(np.mean(vals)),
            "Std_Gap": float(np.std(vals)),
            "Median_Gap": float(np.median(vals)),
            "IQR_Gap": float(q75 - q25),
            "Min_Gap": float(np.min(vals)),
            "Max_Gap": float(np.max(vals)),
            "Skewness": float(stats.skew(vals)) if np.std(vals) > 1e-6 else 0.0
        })
    df_fam_stats = pd.DataFrame(fam_stats).sort_values("Mean_Gap", ascending=False)
    df_fam_stats.to_csv(os.path.join(OUT_DIR, "exp3_family_distributions.csv"), index=False)
    print(df_fam_stats.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    
    # 2. Covariate Shift Analysis per LOFO Fold
    print("\n--- 2. Measuring Covariate Distribution Shift Across LOFO Folds ---")
    families = sorted(df[family_col].unique())
    shift_records = []
    
    for held_out_fam in families:
        train_df = df[df[family_col] != held_out_fam]
        test_df = df[df[family_col] == held_out_fam]
        
        for feat in feature_cols:
            tr_vals = train_df[feat].values
            te_vals = test_df[feat].values
            
            # Kolmogorov-Smirnov two-sample test
            ks_stat, ks_pval = stats.ks_2samp(tr_vals, te_vals)
            
            # Standardized mean difference (Cohen's d)
            s_pooled = np.sqrt((np.var(tr_vals) + np.var(te_vals)) / 2.0)
            cohen_d = (np.mean(te_vals) - np.mean(tr_vals)) / s_pooled if s_pooled > 1e-9 else 0.0
            
            shift_records.append({
                "Held_Out_Family": held_out_fam,
                "Feature": feat,
                "KS_Statistic": ks_stat,
                "KS_pvalue": ks_pval,
                "Cohens_d": cohen_d
            })
            
    df_shift = pd.DataFrame(shift_records)
    df_shift.to_csv(os.path.join(OUT_DIR, "exp3_distribution_shift.csv"), index=False)
    
    # Identify top shifted features per family
    top_shifts = df_shift.loc[df_shift.groupby("Held_Out_Family")["KS_Statistic"].idxmax()]
    print("\nTop Shifted Feature Per Held-Out Family (Highest KS-Statistic):")
    print(top_shifts[["Held_Out_Family", "Feature", "KS_Statistic", "Cohens_d"]].to_string(index=False))
    
    # 3. Residual Analysis & Overfitting Assessment
    print("\n--- 3. Training/Testing Overfitting Assessment Under LOFO ---")
    residual_records = []
    feature_importances = []
    
    for held_out_fam in families:
        train_mask = df[family_col] != held_out_fam
        test_mask = ~train_mask
        
        X_tr, y_tr = df.loc[train_mask, feature_cols], df.loc[train_mask, target_col]
        X_te, y_te = df.loc[test_mask, feature_cols], df.loc[test_mask, target_col]
        
        rf = RandomForestRegressor(n_estimators=100, max_depth=16, random_state=42, n_jobs=-1)
        rf.fit(X_tr, y_tr)
        
        train_pred = rf.predict(X_tr)
        test_pred = rf.predict(X_te)
        
        train_mae = mean_absolute_error(y_tr, train_pred)
        test_mae = mean_absolute_error(y_te, test_pred)
        
        res = y_te.values - test_pred
        
        residual_records.append({
            "Held_Out_Family": held_out_fam,
            "Train_MAE": train_mae,
            "Test_MAE": test_mae,
            "Generalization_Gap": test_mae - train_mae,
            "Mean_Residual": float(np.mean(res)),
            "Residual_Std": float(np.std(res)),
            "Median_Abs_Residual": float(np.median(np.abs(res)))
        })
        
        feature_importances.append(rf.feature_importances_)
        
    df_residuals = pd.DataFrame(residual_records).sort_values("Test_MAE", ascending=False)
    df_residuals.to_csv(os.path.join(OUT_DIR, "exp3_residuals_by_family.csv"), index=False)
    print("\nLOFO Overfitting and Residuals by Family:")
    print(df_residuals.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    
    # 4. Feature Importance Summary Across LOFO Folds
    mean_importances = np.mean(feature_importances, axis=0)
    std_importances = np.std(feature_importances, axis=0)
    
    df_imp = pd.DataFrame({
        "Feature": feature_cols,
        "Mean_Importance": mean_importances,
        "Std_Importance": std_importances
    }).sort_values("Mean_Importance", ascending=False)
    df_imp.to_csv(os.path.join(OUT_DIR, "exp3_feature_importance.csv"), index=False)
    
    print("\nMean Feature Importances Across Folds (Random Forest):")
    print(df_imp.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

if __name__ == "__main__":
    main()
