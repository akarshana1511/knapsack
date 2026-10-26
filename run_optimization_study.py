"""
Optimization Study: Remediation of Distribution Shift in 0/1 Knapsack
Evaluates two primary optimization strategies on the 16,000-instance Zenodo benchmark:
1. Domain-Informed Capacity-Bottleneck Feature Engineering for ML regressors.
2. An O(n log n) Tri-Heuristic Portfolio (Density + Profit + Weight) to eliminate greedy traps.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

DATA_PATH = "data/raw/instances.csv"
OUT_DIR = "results/zenodo"
FIG_DIR = os.path.join(OUT_DIR, "figures")
PAPER_FIG_DIR = "paper/figures"
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(PAPER_FIG_DIR, exist_ok=True)

def main():
    print("=== Step 1: Loading Zenodo Benchmark ===")
    df = pd.read_csv(DATA_PATH)
    df["profit_weight_correlation"] = df["profit_weight_correlation"].fillna(0.0)

    # Feature sets
    df["ratio_mean"] = df["total_profit"] / df["total_weight"]
    df["profit_max_to_mean"] = df["maximum_profit"] / df["average_profit"]
    df["weight_max_to_mean"] = df["maximum_weight"] / df["average_weight"]

    # Newly engineered domain bottleneck features
    df["items_fit_estimate"] = df["capacity"] / df["average_weight"]
    df["max_fit_estimate"] = df["capacity"] / df["maximum_weight"]

    features_base = [
        "n", "capacity", "capacity_ratio", "total_weight", "total_profit",
        "average_weight", "average_profit", "maximum_weight", "maximum_profit",
        "profit_weight_correlation", "ratio_mean", "profit_max_to_mean", "weight_max_to_mean"
    ]
    features_opt = features_base + ["items_fit_estimate", "max_fit_estimate"]

    y = df["greedy_gap_percent"]
    families = sorted(df["family"].unique())

    print("\n=== Step 2: Evaluating Bottleneck Feature Ablation (LOFO) ===")
    ablation_results = []
    for fam in families:
        train_mask = df["family"] != fam
        test_mask = ~train_mask

        # Baseline features
        m_base = HistGradientBoostingRegressor(max_depth=10, random_state=42)
        m_base.fit(df.loc[train_mask, features_base], y[train_mask])
        pred_base = m_base.predict(df.loc[test_mask, features_base])
        mae_base = mean_absolute_error(y[test_mask], pred_base)

        # Optimized features (with capacity bottleneck ratios)
        m_opt = HistGradientBoostingRegressor(max_depth=10, random_state=42)
        m_opt.fit(df.loc[train_mask, features_opt], y[train_mask])
        pred_opt = m_opt.predict(df.loc[test_mask, features_opt])
        mae_opt = mean_absolute_error(y[test_mask], pred_opt)

        ablation_results.append({
            "Family": fam,
            "Baseline_MAE": mae_base,
            "Optimized_MAE": mae_opt,
            "Absolute_Reduction": mae_base - mae_opt,
            "Relative_Reduction_Pct": 100.0 * (mae_base - mae_opt) / mae_base if mae_base > 0 else 0.0
        })

    ablation_df = pd.DataFrame(ablation_results)
    ablation_df.to_csv(os.path.join(OUT_DIR, "zenodo_bottleneck_ablation.csv"), index=False)
    print(ablation_df.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

    print(f"\nMean Baseline LOFO MAE: {ablation_df['Baseline_MAE'].mean():.4f}%")
    print(f"Mean Optimized LOFO MAE: {ablation_df['Optimized_MAE'].mean():.4f}%")

    print("\n=== Step 3: Evaluating Tri-Heuristic Portfolio Optimization ===")
    # Calculate optimality gaps for individual vs portfolio
    df["gap_density"] = df["greedy_gap_percent"]
    df["gap_profit"] = 100.0 * (df["optimal_objective_value"] - df["greedy_profit_objective_value"]) / df["optimal_objective_value"]
    df["gap_weight"] = 100.0 * (df["optimal_objective_value"] - df["greedy_weight_objective_value"]) / df["optimal_objective_value"]
    df["gap_portfolio"] = 100.0 * (df["optimal_objective_value"] - df["best_heuristic_objective_value"]) / df["optimal_objective_value"]

    portfolio_summary = df.groupby("family")[["gap_density", "gap_profit", "gap_weight", "gap_portfolio"]].mean().reset_index()
    portfolio_summary.columns = ["Family", "Density_Greedy_Gap", "Profit_Greedy_Gap", "Weight_Greedy_Gap", "Portfolio_Greedy_Gap"]
    portfolio_summary.to_csv(os.path.join(OUT_DIR, "zenodo_portfolio_optimization.csv"), index=False)
    print(portfolio_summary.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

    overall_density = df["gap_density"].mean()
    overall_portfolio = df["gap_portfolio"].mean()
    print(f"\nOverall Mean Gap (Single Density Greedy): {overall_density:.4f}%")
    print(f"Overall Mean Gap (Tri-Heuristic Portfolio): {overall_portfolio:.4f}%")
    print(f"Optimality Gap Reduction: {(overall_density - overall_portfolio):.4f}% ({100.0 * (overall_density - overall_portfolio)/overall_density:.2f}% drop)")

    print("\n=== Step 4: Generating Optimization Publication Figures ===")
    # Figure 6: Portfolio vs Single Greedy per family
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    x = np.arange(len(families))
    width = 0.35

    ax.bar(x - width/2, portfolio_summary["Density_Greedy_Gap"], width, label="Single Density Greedy", color="#d9534f", alpha=0.9)
    ax.bar(x + width/2, portfolio_summary["Portfolio_Greedy_Gap"], width, label="Tri-Heuristic Portfolio (O(n log n))", color="#2e6da4", alpha=0.9)

    ax.set_ylabel("Mean Optimality Gap (%)", fontsize=11, fontweight='bold')
    ax.set_title("Single Density Heuristic vs. Tri-Heuristic Portfolio Across Instance Families", fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(families, rotation=35, ha='right', fontsize=9)
    ax.legend(frameon=True, fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.4)
    plt.tight_layout()

    for path in [os.path.join(FIG_DIR, "zenodo_fig6_portfolio_vs_single_greedy.png"),
                 os.path.join(PAPER_FIG_DIR, "zenodo_fig6_portfolio_vs_single_greedy.png")]:
        plt.savefig(path, dpi=300)
    plt.close()

    # Figure 7: Bottleneck Feature Ablation (Small Capacity focus)
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
    ax.bar(x - width/2, ablation_df["Baseline_MAE"], width, label="Baseline Pre-Run Features", color="#f0ad4e", alpha=0.9)
    ax.bar(x + width/2, ablation_df["Optimized_MAE"], width, label="With Capacity Bottleneck Features", color="#5cb85c", alpha=0.9)

    ax.set_ylabel("LOFO MAE (%)", fontsize=11, fontweight='bold')
    ax.set_title("Leave-One-Family-Out Prediction Error: Baseline vs. Bottleneck Features", fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(families, rotation=35, ha='right', fontsize=9)
    ax.legend(frameon=True, fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.4)
    plt.tight_layout()

    for path in [os.path.join(FIG_DIR, "zenodo_fig7_bottleneck_feature_ablation.png"),
                 os.path.join(PAPER_FIG_DIR, "zenodo_fig7_bottleneck_feature_ablation.png")]:
        plt.savefig(path, dpi=300)
    plt.close()

    print("Optimization study completed and figures saved successfully!")

if __name__ == "__main__":
    main()
