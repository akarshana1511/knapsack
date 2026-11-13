"""
Visualization and Publication Figure Generation Module.
Produces publication-quality EPS and PNG figures for Operations Research and Decisions (ORD):
  - Figure 1: Empirical gap distribution across 10 families
  - Figure 2: Generalization collapse (In-Distribution vs LOFO MAE)
  - Figure 3: Per-family LOFO prediction error breakdown
  - Figure 4: Predictive uncertainty calibration (residual vs std)
  - Figure 5: Reliability-aware algorithm selection trade-off curves
  - Figure 6: Tri-heuristic portfolio vs single greedy density heuristic
Outputs saved to:
  - figures/eps/ (Vector EPS for LaTeX manuscript)
  - figures/source/ (High-resolution 300 DPI PNGs)
  - figures/ (Root convenience copies)
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from config import (
    FIG_DIR,
    FIG_SOURCE_DIR,
    FIG_EPS_DIR,
    PRED_DIR,
    METRICS_DIR,
    SUMMARY_DIR
)
from data_loader import get_preprocessed_dataset

# Clean ORD publication formatting
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 11
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 9
plt.rcParams['figure.titlesize'] = 12

def save_fig(fig, base_name):
    os.makedirs(FIG_DIR, exist_ok=True)
    os.makedirs(FIG_SOURCE_DIR, exist_ok=True)
    os.makedirs(FIG_EPS_DIR, exist_ok=True)
    
    # Save in root figures/
    fig.savefig(os.path.join(FIG_DIR, f"{base_name}.png"), dpi=300, bbox_inches='tight')
    fig.savefig(os.path.join(FIG_DIR, f"{base_name}.eps"), format='eps', bbox_inches='tight')
    fig.savefig(os.path.join(FIG_DIR, f"{base_name}.pdf"), format='pdf', bbox_inches='tight')
    
    # Save in figures/source/ and figures/eps/
    fig.savefig(os.path.join(FIG_SOURCE_DIR, f"{base_name}.png"), dpi=300, bbox_inches='tight')
    fig.savefig(os.path.join(FIG_EPS_DIR, f"{base_name}.eps"), format='eps', bbox_inches='tight')
    
    plt.close(fig)
    print(f"  Generated: {base_name}.eps and {base_name}.png")

def generate_all_figures():
    print("[Visualization] Generating publication-grade figures for ORD...")
    df = get_preprocessed_dataset()
    
    # Figure 1: Empirical Gap Distribution Across 10 Families
    fam_order = df.groupby("family")["greedy_gap_percent"].mean().sort_values(ascending=False).index.tolist()
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
    
    box_data = [df[df["family"] == fam]["greedy_gap_percent"].values for fam in fam_order]
    bp = ax.boxplot(box_data, patch_artist=True, showmeans=True,
                    meanprops={"marker":"o", "markerfacecolor":"#c53030", "markeredgecolor":"#c53030", "markersize":4},
                    medianprops={"color":"#1a365d", "linewidth":1.5},
                    boxprops={"facecolor":"#e2e8f0", "edgecolor":"#4a5568"})
    
    ax.set_xticklabels(fam_order, rotation=35, ha='right')
    ax.set_ylabel("Greedy Optimality Gap (%)")
    ax.set_title("Empirical Distribution of Greedy Optimality Gap Across Benchmark Families (N = 16,000)")
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    save_fig(fig, "fig1_gap_distribution")
    
    # Figure 2: Multi-seed In-Distribution vs LOFO MAE
    rand_summary_path = os.path.join(SUMMARY_DIR, "random_split_summary.csv")
    lofo_summary_path = os.path.join(SUMMARY_DIR, "lofo_summary.csv")
    
    if os.path.exists(rand_summary_path) and os.path.exists(lofo_summary_path):
        df_rand = pd.read_csv(rand_summary_path).set_index("Model")
        df_lofo = pd.read_csv(lofo_summary_path).set_index("Model")
        
        models = [m for m in df_rand.index if m in df_lofo.index]
        in_mae = [df_rand.loc[m, "MAE_Mean"] for m in models]
        in_std = [df_rand.loc[m, "MAE_Std"] for m in models]
        lofo_mae = [df_lofo.loc[m, "Mean_Fold_MAE"] for m in models]
        lofo_std = [df_lofo.loc[m, "Std_Fold_MAE"] for m in models]
        
        fig, ax = plt.subplots(figsize=(8, 4.2), dpi=300)
        x = np.arange(len(models))
        width = 0.35
        
        ax.bar(x - width/2, in_mae, width, yerr=in_std, label="In-Distribution (80/20 Random Split)", color="#2b6cb0", capsize=4, alpha=0.9)
        ax.bar(x + width/2, lofo_mae, width, yerr=lofo_std, label="Out-of-Distribution (LOFO Cross-Validation)", color="#c53030", capsize=4, alpha=0.9)
        
        ax.set_xticks(x)
        ax.set_xticklabels(models, rotation=20, ha='right')
        ax.set_ylabel("Mean Absolute Error (%)")
        ax.set_title("Generalization Collapse: In-Distribution vs. LOFO Performance")
        ax.legend()
        ax.grid(axis='y', linestyle='--', alpha=0.5)
        save_fig(fig, "fig2_in_vs_out_mae")

    # Figure 3: LOFO Prediction Error by Held-Out Family (Random Forest)
    lofo_folds_path = os.path.join(METRICS_DIR, "lofo_family_metrics.csv")
    if os.path.exists(lofo_folds_path):
        df_folds = pd.read_csv(lofo_folds_path)
        rf_folds = df_folds[df_folds["Model"] == "Random Forest"].sort_values("MAE", ascending=False)
        
        fig, ax = plt.subplots(figsize=(9, 4.2), dpi=300)
        bars = ax.bar(rf_folds["Held_Out_Family"], rf_folds["MAE"], color="#3182ce", edgecolor="#2b6cb0", alpha=0.85)
        
        for bar, row in zip(bars, rf_folds.itertuples()):
            if row.MAE > 10.0:
                bar.set_color("#e53e3e")
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.8,
                        f"{row.MAE:.1f}%", ha='center', va='bottom', fontsize=8, fontweight='bold', color="#9b2c2c")
                        
        ax.set_xticks(range(len(rf_folds)))
        ax.set_xticklabels(rf_folds["Held_Out_Family"], rotation=35, ha='right')
        ax.set_ylabel("LOFO MAE (%)")
        ax.set_title("Random Forest LOFO Prediction Error by Held-Out Family (Baseline 13 Features)")
        ax.grid(axis='y', linestyle='--', alpha=0.5)
        save_fig(fig, "fig3_lofo_mae_by_family")

    # Figure 4: Uncertainty vs Residuals
    lofo_pred_path = os.path.join(PRED_DIR, "lofo_predictions.csv")
    if os.path.exists(lofo_pred_path):
        df_pred = pd.read_csv(lofo_pred_path)
        df_pred["residual"] = np.abs(df_pred["actual_gap"] - df_pred["pred_rf"])
        
        fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
        
        # Subsample for clear visual display
        sample_plot = df_pred.sample(n=2500, random_state=42)
        ax.scatter(sample_plot["rf_uncertainty"], sample_plot["residual"], alpha=0.25, color="#2b6cb0", s=12, edgecolors='none')
        
        # Calibration trend line
        df_pred["unc_decile"] = pd.qcut(df_pred["rf_uncertainty"], q=10, duplicates="drop")
        decile_agg = df_pred.groupby("unc_decile", observed=False).agg(
            mean_unc=("rf_uncertainty", "mean"),
            mean_res=("residual", "mean")
        ).reset_index()
        
        ax.plot(decile_agg["mean_unc"], decile_agg["mean_res"], color="#c53030", marker="o", linewidth=2.5, label="Binned Mean Residual")
        
        ax.set_xlabel("Ensemble Predictive Uncertainty (Tree Standard Deviation, %)")
        ax.set_ylabel("Absolute Prediction Residual (%)")
        ax.set_title("Uncertainty Calibration: Ensemble Variance vs. Empirical Residual")
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.5)
        save_fig(fig, "fig4_uncertainty_vs_residuals")

    # Figure 5: Decision Support Trade-off
    alg_summary_path = os.path.join(SUMMARY_DIR, "algorithm_selection_summary.csv")
    if os.path.exists(alg_summary_path):
        df_alg = pd.read_csv(alg_summary_path)
        gated_rows = df_alg[df_alg["Policy"].str.contains("Reliability-Gated")]
        time_col = "Net_Wall_Clock_Saved_Pct" if "Net_Wall_Clock_Saved_Pct" in df_alg.columns else "Exact_Time_Saved_Pct"
        
        fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
        
        for pol, grp in gated_rows.groupby("Policy"):
            # Sort by runtime saved
            grp_sorted = grp.sort_values(time_col)
            label_name = "Reliability-Gated (k=2.0)" if "2*sigma" in pol else "Reliability-Gated (k=1.0)"
            color = "#2b6cb0" if "2*sigma" in pol else "#d69e2e"
            marker = "s" if "2*sigma" in pol else "^"
            ax.plot(grp_sorted[time_col], grp_sorted["Mean_Realized_Gap_Pct"],
                    marker=marker, linewidth=2, label=label_name, color=color)
                    
        # Always Greedy point
        always_greedy = df_alg[df_alg["Policy"] == "Always Greedy (Density)"].iloc[0]
        ax.scatter([always_greedy[time_col]], [always_greedy["Mean_Realized_Gap_Pct"]],
                   color="#e53e3e", s=90, zorder=5, label="Always Greedy (Density)")
                   
        # Tri-heuristic point
        portfolio = df_alg[df_alg["Policy"] == "Tri-Heuristic Portfolio"].iloc[0]
        ax.scatter([portfolio[time_col]], [portfolio["Mean_Realized_Gap_Pct"]],
                   color="#38a169", s=90, marker="D", zorder=5, label="Tri-Heuristic Portfolio")
                   
        ax.set_xlabel("Net Wall-Clock Runtime Saved (%)")
        ax.set_ylabel("Mean Realized Solution Gap (%)")
        ax.set_title("Decision Support Trade-off: Solution Quality vs. Net Wall-Clock Time Saved")
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.5)
        save_fig(fig, "fig5_decision_support_tradeoff")

    # Figure 6: Tri-Heuristic Portfolio vs Single Greedy
    fig, ax = plt.subplots(figsize=(9, 4.2), dpi=300)
    fam_stats = df.groupby("family").agg(
        single_mean=("greedy_gap_percent", "mean"),
        port_mean=("portfolio_gap_percent", "mean")
    ).loc[fam_order]
    
    x = np.arange(len(fam_order))
    width = 0.35
    
    ax.bar(x - width/2, fam_stats["single_mean"], width, label="Single Greedy (Density)", color="#e53e3e", alpha=0.85)
    ax.bar(x + width/2, fam_stats["port_mean"], width, label="Tri-Heuristic Portfolio", color="#38a169", alpha=0.85)
    
    ax.set_xticks(x)
    ax.set_xticklabels(fam_order, rotation=35, ha='right')
    ax.set_ylabel("Mean Optimality Gap (%)")
    ax.set_title("Performance Remediation: Single Greedy vs. Tri-Heuristic Portfolio")
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    save_fig(fig, "fig6_portfolio_vs_single_greedy")

if __name__ == "__main__":
    generate_all_figures()

