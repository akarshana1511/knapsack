"""
Publication Figure Generator for Operations Research and Decisions (ORD).
Generates high-resolution EPS (for LaTeX submission) and 300 DPI PNG figures:
1. Fig 1: Empirical gap distribution across the 10 benchmark families.
2. Fig 2: Multi-seed In-Distribution vs Out-of-Distribution (LOFO) MAE.
3. Fig 3: Leave-One-Family-Out prediction error (MAE) by held-out family.
4. Fig 4: Prediction uncertainty (ensemble std) vs prediction residuals.
5. Fig 5: Decision Support Trade-off: Exact Invocation Rate vs Mean Solution Gap.
6. Fig 6: Single Greedy vs. Tri-Heuristic Portfolio across all 10 families.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA_PATH = os.path.join(ROOT, "..", "data", "raw", "instances.csv")
RESULTS_DIR = os.path.join(ROOT, "results")
FIG_DIR = os.path.join(ROOT, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ORD-compliant clean styling
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 11
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 9
plt.rcParams['figure.titlesize'] = 12

def save_fig(fig, base_name):
    png_path = os.path.join(FIG_DIR, f"{base_name}.png")
    eps_path = os.path.join(FIG_DIR, f"{base_name}.eps")
    pdf_path = os.path.join(FIG_DIR, f"{base_name}.pdf")
    fig.savefig(png_path, dpi=300, bbox_inches='tight')
    fig.savefig(eps_path, format='eps', bbox_inches='tight')
    fig.savefig(pdf_path, format='pdf', bbox_inches='tight')
    plt.close(fig)
    print(f"Saved: {png_path} and {eps_path}")

def generate_all_figures():
    df = pd.read_csv(DATA_PATH)
    
    # -------------------------------------------------------------------------
    # Figure 1: Empirical Gap Distribution Across 10 Families
    # -------------------------------------------------------------------------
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
    
    # -------------------------------------------------------------------------
    # Figure 2: Multi-seed In-Distribution vs LOFO MAE
    # -------------------------------------------------------------------------
    exp1_path = os.path.join(RESULTS_DIR, "exp1_random_split_summary.csv")
    exp2_path = os.path.join(RESULTS_DIR, "exp2_lofo_summary.csv")
    
    if os.path.exists(exp1_path) and os.path.exists(exp2_path):
        df_exp1 = pd.read_csv(exp1_path).set_index("Model")
        df_exp2 = pd.read_csv(exp2_path).set_index("Model")
        
        models = [m for m in df_exp1.index if m in df_exp2.index]
        in_mae = [df_exp1.loc[m, "MAE_Mean"] for m in models]
        in_std = [df_exp1.loc[m, "MAE_Std"] for m in models]
        lofo_mae = [df_exp2.loc[m, "Fold_Avg_MAE"] for m in models]
        lofo_std = [df_exp2.loc[m, "Fold_Std_MAE"] for m in models]
        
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

    # -------------------------------------------------------------------------
    # Figure 3: LOFO Prediction Error by Held-Out Family (Random Forest)
    # -------------------------------------------------------------------------
    exp2_folds_path = os.path.join(RESULTS_DIR, "exp2_lofo_fold_metrics.csv")
    if os.path.exists(exp2_folds_path):
        df_folds = pd.read_csv(exp2_folds_path)
        rf_folds = df_folds[df_folds["Model"] == "Random Forest"].sort_values("MAE", ascending=False)
        
        fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
        bars = ax.bar(rf_folds["Held_Out_Family"], rf_folds["MAE"], color="#4a5568", edgecolor="#2d3748")
        
        # Highlight top 2 failure modes
        for bar, fam in zip(bars, rf_folds["Held_Out_Family"]):
            if fam in ["small_capacity", "greedy_trap"]:
                bar.set_color("#c53030")
            elif fam == "multiple_optima":
                bar.set_color("#dd6b20")
            else:
                bar.set_color("#2b6cb0")
                
        ax.set_xticklabels(rf_folds["Held_Out_Family"], rotation=35, ha='right')
        ax.set_ylabel("Held-Out MAE (%)")
        ax.set_title("Random Forest Out-of-Distribution Prediction Error by Held-Out Family")
        ax.grid(axis='y', linestyle='--', alpha=0.5)
        save_fig(fig, "fig3_lofo_mae_by_family")

    # -------------------------------------------------------------------------
    # Figure 4: Predictive Uncertainty vs Residuals
    # -------------------------------------------------------------------------
    inst_path = os.path.join(RESULTS_DIR, "exp2_lofo_instance_predictions.csv")
    if os.path.exists(inst_path):
        inst_df = pd.read_csv(inst_path)
        fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
        
        # Sample for plotting clarity
        sample_df = inst_df.sample(n=min(3000, len(inst_df)), random_state=42)
        scatter = ax.scatter(sample_df["rf_uncertainty_std"], np.abs(sample_df["rf_residual"]), 
                             c=sample_df["greedy_gap_percent"], cmap="viridis", alpha=0.6, s=15)
        
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label("Actual Optimality Gap (%)")
        ax.set_xlabel("Ensemble Predictive Uncertainty (Tree Standard Deviation %)")
        ax.set_ylabel("Absolute Prediction Residual (%)")
        ax.set_title("Predictive Uncertainty vs. Prediction Error Under Family Shift")
        ax.grid(True, linestyle='--', alpha=0.5)
        save_fig(fig, "fig4_uncertainty_vs_residuals")

    # -------------------------------------------------------------------------
    # Figure 5: Decision Support Trade-Off Curves
    # -------------------------------------------------------------------------
    exp4_path = os.path.join(RESULTS_DIR, "exp4_algorithm_selection_metrics.csv")
    if os.path.exists(exp4_path):
        df_exp4 = pd.read_csv(exp4_path)
        
        # Filter for tau = 1.0%
        sub_1 = df_exp4[df_exp4["Tolerance_Tau"] == 1.0].sort_values("Exact_Invocation_Rate_Pct")
        
        fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
        colors = {"1. Always Greedy": "#718096", "2. Always Exact": "#1a202c", 
                  "3. Naive ML Gating (Pred > tau)": "#e53e3e", 
                  "4a. Reliability-Aware Gating (k=1.0)": "#dd6b20",
                  "4b. Reliability-Aware Gating (k=2.0)": "#3182ce",
                  "5. OOD-Ensemble Gating (IsoForest OR Pred > tau)": "#805ad5",
                  "6. Tri-Heuristic Portfolio (O(n log n))": "#38a169"}
        
        for _, row in sub_1.iterrows():
            pol = row["Policy"]
            c = colors.get(pol, "#2d3748")
            ax.scatter(row["Exact_Invocation_Rate_Pct"], row["Mean_Gap_Pct"], color=c, s=90, zorder=5, label=pol)
            
        ax.set_xlabel("Exact Solver Invocation Rate (%)")
        ax.set_ylabel("Mean Resulting Optimality Gap (%)")
        ax.set_title("Decision Support Trade-Off: Solution Quality vs. Solver Invocations (Tau = 1.0%)")
        ax.legend(loc="upper right", framealpha=0.9, fontsize=8)
        ax.grid(True, linestyle='--', alpha=0.5)
        save_fig(fig, "fig5_decision_support_tradeoff")

    # -------------------------------------------------------------------------
    # Figure 6: Tri-Heuristic Portfolio vs Single Greedy per Family
    # -------------------------------------------------------------------------
    df["gap_density"] = df["greedy_gap_percent"]
    df["gap_portfolio"] = np.where(df["optimal_objective_value"] == 0, 0.0,
                                   100.0 * (df["optimal_objective_value"] - df["best_heuristic_objective_value"]) / np.maximum(df["optimal_objective_value"], 1e-12))
    
    port_summary = df.groupby("family")[["gap_density", "gap_portfolio"]].mean().reset_index()
    port_summary = port_summary.sort_values("gap_density", ascending=False)
    
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
    x = np.arange(len(port_summary))
    width = 0.35
    
    ax.bar(x - width/2, port_summary["gap_density"], width, label="Single Density Greedy (Dantzig)", color="#c53030", alpha=0.9)
    ax.bar(x + width/2, port_summary["gap_portfolio"], width, label="Tri-Heuristic Portfolio (O(n log n))", color="#2b6cb0", alpha=0.9)
    
    ax.set_xticks(x)
    ax.set_xticklabels(port_summary["family"], rotation=35, ha='right')
    ax.set_ylabel("Mean Optimality Gap (%)")
    ax.set_title("Performance of Single Greedy vs. Tri-Heuristic Portfolio Across Families")
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    save_fig(fig, "fig6_portfolio_vs_single_greedy")

if __name__ == "__main__":
    generate_all_figures()

