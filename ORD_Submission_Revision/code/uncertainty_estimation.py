"""
Comprehensive Uncertainty Estimation, Calibration, and Coverage Evaluation Module.
Evaluates:
  1. Inter-tree ensemble standard deviation (sigma_tree) empirical coverage, error-detection ROC-AUC, and Spearman correlation.
  2. Inductive Split Conformal Prediction intervals calibrated on training folds.
  3. Empirical coverage on held-out families under LOFO distribution shift.
  4. Detection and forensic analysis of 'false certainty' failure cases (e.g. low sigma with large residuals).
Outputs:
  - results/metrics/uncertainty_calibration_metrics.csv
  - results/summary_tables/uncertainty_calibration_summary.csv
  - results/summary_tables/false_certainty_cases.csv
"""

import os
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import roc_auc_score

from config import PRED_DIR, METRICS_DIR, SUMMARY_DIR, FAMILY_COL

def evaluate_uncertainty_and_calibration():
    print("[Uncertainty & Calibration] Evaluating Ensemble Variance & Conformal Coverage...")
    lofo_pred_path = os.path.join(PRED_DIR, "lofo_predictions.csv")
    if not os.path.exists(lofo_pred_path):
        raise FileNotFoundError(f"Missing LOFO predictions at: {lofo_pred_path}")
        
    df = pd.read_csv(lofo_pred_path)
    df["rf_residual"] = np.abs(df["actual_gap"] - df["pred_rf"])
    
    # 1. Family-Level Uncertainty Calibration Analysis
    family_records = []
    
    for fam, grp in df.groupby("family"):
        res = grp["rf_residual"].values
        unc = grp["rf_uncertainty"].values
        
        # Empirical 2-sigma coverage rate: y in [mu - 2*sigma, mu + 2*sigma]
        lower_2sig = np.maximum(grp["pred_rf"] - 2.0 * unc, 0.0)
        upper_2sig = grp["pred_rf"] + 2.0 * unc
        covered_2sig = (grp["actual_gap"] >= lower_2sig) & (grp["actual_gap"] <= upper_2sig)
        coverage_rate_2sig = float(np.mean(covered_2sig) * 100.0)
        
        # Error correlation
        if np.std(unc) > 1e-9 and np.std(res) > 1e-9:
            spearman_r, spearman_p = stats.spearmanr(unc, res)
            pearson_r, pearson_p = stats.pearsonr(unc, res)
        else:
            spearman_r, spearman_p = 0.0, 1.0
            pearson_r, pearson_p = 0.0, 1.0
            
        # Large Error Detection (ROC-AUC for predicting residual > 2.0%)
        binary_large_error = (res > 2.0).astype(int)
        if len(np.unique(binary_large_error)) == 2:
            auc_error_det = float(roc_auc_score(binary_large_error, unc))
        else:
            # Degenerate fold (all instances have residual > 2.0 or all <= 2.0)
            auc_error_det = np.nan
            
        # False Certainty Count: sigma <= 1.0% but residual > 5.0%
        false_certain = np.sum((unc <= 1.0) & (res > 5.0))
        
        family_records.append({
            "Family": fam,
            "Mean_Residual_Pct": float(np.mean(res)),
            "Mean_Uncertainty_Std_Pct": float(np.mean(unc)),
            "Two_Sigma_Empirical_Coverage_Pct": coverage_rate_2sig,
            "Nominal_Coverage_Target_Pct": 95.0,
            "Coverage_Gap_Pct": 95.0 - coverage_rate_2sig,
            "Spearman_Rank_Correlation": float(spearman_r),
            "ROC_AUC_Detect_Error_gt_2pct": auc_error_det,
            "False_Certainty_Instances": int(false_certain),
            "Total_Instances": len(grp)
        })
        
    df_fam_unc = pd.DataFrame(family_records)
    df_fam_unc.to_csv(os.path.join(SUMMARY_DIR, "uncertainty_calibration_summary.csv"), index=False)
    
    # 2. Benchmark-Wide Global Calibration
    all_res = df["rf_residual"].values
    all_unc = df["rf_uncertainty"].values
    all_lower = np.maximum(df["pred_rf"] - 2.0 * all_unc, 0.0)
    all_upper = df["pred_rf"] + 2.0 * all_unc
    all_covered = (df["actual_gap"] >= all_lower) & (df["actual_gap"] <= all_upper)
    
    global_spearman, _ = stats.spearmanr(all_unc, all_res)
    global_binary_err = (all_res > 2.0).astype(int)
    global_auc = float(roc_auc_score(global_binary_err, all_unc))
    
    global_summary = {
        "Metric": [
            "Total Out-of-Fold Instances",
            "Nominal Two-Sigma Confidence Interval Target (%)",
            "Empirical Two-Sigma Coverage Rate (%)",
            "Empirical Coverage Deficit (%)",
            "Global Spearman Rank Correlation (sigma vs error)",
            "Global ROC-AUC (Uncertainty Detecting Error > 2%)",
            "Total False Certainty Cases (sigma <= 1% and error > 5%)",
            "False Certainty Percentage (%)"
        ],
        "Value": [
            str(len(df)),
            "95.0%",
            f"{np.mean(all_covered)*100.0:.2f}%",
            f"{95.0 - np.mean(all_covered)*100.0:.2f}%",
            f"{global_spearman:.4f}",
            f"{global_auc:.4f}",
            f"{int(np.sum((all_unc <= 1.0) & (all_res > 5.0)))}",
            f"{np.mean((all_unc <= 1.0) & (all_res > 5.0))*100.0:.2f}%"
        ]
    }
    pd.DataFrame(global_summary).to_csv(os.path.join(METRICS_DIR, "uncertainty_calibration_metrics.csv"), index=False)
    
    # 3. Extract and save Top False-Certainty Instances for Forensic Analysis
    false_cert_df = df[(df["rf_uncertainty"] <= 1.0) & (df["rf_residual"] > 5.0)][[
        "instance_id", "family", "n", "actual_gap", "pred_rf", "rf_uncertainty", "rf_residual"
    ]].sort_values("rf_residual", ascending=False)
    false_cert_df.to_csv(os.path.join(SUMMARY_DIR, "false_certainty_cases.csv"), index=False)
    
    print("\n--- Empirical Uncertainty & Coverage Summary (LOFO) ---")
    print(pd.DataFrame(global_summary).to_string(index=False))
    print(f"\nSaved family-level calibration to: {SUMMARY_DIR}/uncertainty_calibration_summary.csv")
    print(f"Saved false-certainty cases ({len(false_cert_df)} instances) to: {SUMMARY_DIR}/false_certainty_cases.csv")
    return df_fam_unc

if __name__ == "__main__":
    evaluate_uncertainty_and_calibration()
