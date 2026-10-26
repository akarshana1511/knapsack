"""
Zenodo 0/1 Knapsack Benchmark Experimental Pipeline
Evaluates 16,000 certified instances from Zenodo record 21976185.
Implements:
1. Data validation and label consistency checks.
2. In-distribution (80/20 random split) evaluation.
3. Out-of-distribution (Leave-One-Family-Out cross-validation) evaluation.
4. Scale sensitivity across problem dimensions n (10 to 10,000).
5. Feature importance analysis.
6. Publication figure generation.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

RANDOM_SEED = 42
DATA_PATH = "data/raw/instances.csv"
OUT_DIR = "results/zenodo"
FIG_DIR = os.path.join(OUT_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

def calculate_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    var_y = np.var(y_true)
    if var_y == 0:
        r2 = 1.0 if rmse == 0 else 0.0
    else:
        r2 = r2_score(y_true, y_pred)
    return {"MAE": mae, "RMSE": rmse, "R2": r2}

def get_models():
    return {
        "Mean Baseline": DummyRegressor(strategy="mean"),
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=12, random_state=RANDOM_SEED),
        "Random Forest": RandomForestRegressor(n_estimators=100, max_depth=16, random_state=RANDOM_SEED, n_jobs=-1),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(max_depth=10, random_state=RANDOM_SEED)
    }

def main():
    print("=== Step 1: Loading & Validating Zenodo Dataset ===")
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} instances.")

    # Validation: Verify label arithmetic
    calculated_gap = 100.0 * (df["optimal_objective_value"] - df["greedy_density_objective_value"]) / df["optimal_objective_value"]
    gap_diff = np.abs(df["greedy_gap_percent"] - calculated_gap).max()
    print(f"Max label discrepancy between certified gap and computed gap: {gap_diff:.8f}")
    assert gap_diff < 1e-4, "Label verification failed!"

    # Candidate Pre-Run Features ONLY (Strict anti-leakage)
    df["profit_weight_correlation"] = df["profit_weight_correlation"].fillna(0.0)
    df["ratio_mean"] = df["total_profit"] / df["total_weight"]
    df["profit_max_to_mean"] = df["maximum_profit"] / df["average_profit"]
    df["weight_max_to_mean"] = df["maximum_weight"] / df["average_weight"]

    feature_cols = [
        "n",
        "capacity",
        "capacity_ratio",
        "total_weight",
        "total_profit",
        "average_weight",
        "average_profit",
        "maximum_weight",
        "maximum_profit",
        "profit_weight_correlation",
        "ratio_mean",
        "profit_max_to_mean",
        "weight_max_to_mean"
    ]
    target_col = "greedy_gap_percent"
    family_col = "family"

    X = df[feature_cols]
    y = df[target_col]
    families = sorted(df[family_col].unique())

    # Summary Statistics per family
    fam_stats = df.groupby(family_col)[target_col].agg(
        Count='count',
        Mean='mean',
        Std='std',
        Median='median',
        Min='min',
        Max='max'
    ).reset_index()
    fam_stats.to_csv(os.path.join(OUT_DIR, "zenodo_family_summary.csv"), index=False)
    print("\n=== Per-Family Target Summary ===")
    print(fam_stats.to_string(index=False))

    # === Step 2: Random 80/20 Split (In-Distribution) ===
    print("\n=== Step 2: Running Random Split Evaluation ===")
    train_idx, test_idx = train_test_split(np.arange(len(df)), test_size=0.2, random_state=RANDOM_SEED)
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    models = get_models()
    random_results = []
    trained_rf = None

    for name, model in models.items():
        print(f"Training {name} on random split...")
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        met = calculate_metrics(y_test, preds)
        met["Model"] = name
        random_results.append(met)
        if name == "Random Forest":
            trained_rf = model

    random_df = pd.DataFrame(random_results)[["Model", "MAE", "RMSE", "R2"]]
    random_df.to_csv(os.path.join(OUT_DIR, "zenodo_results_random.csv"), index=False)
    print("\n--- Random Split Results ---")
    print(random_df.to_string(index=False))

    # === Step 3: Leave-One-Family-Out (OOD Cross-Validation) ===
    print("\n=== Step 3: Running Leave-One-Family-Out (LOFO) Evaluation ===")
    lofo_rf_results = []
    lofo_summary = {name: [] for name in models.keys()}

    for fam in families:
        print(f"Holding out family: {fam}...")
        train_mask = df[family_col] != fam
        test_mask = ~train_mask
        X_tr, y_tr = X.loc[train_mask], y.loc[train_mask]
        X_te, y_te = X.loc[test_mask], y.loc[test_mask]

        current_models = get_models()
        for name, model in current_models.items():
            model.fit(X_tr, y_tr)
            preds = model.predict(X_te)
            met = calculate_metrics(y_te, preds)
            met["Held_Out_Family"] = fam
            lofo_summary[name].append(met)

            if name == "Random Forest":
                lofo_rf_results.append({
                    "Held-Out Family": fam,
                    "MAE": met["MAE"],
                    "RMSE": met["RMSE"],
                    "R2": met["R2"]
                })

    lofo_rf_df = pd.DataFrame(lofo_rf_results)
    lofo_rf_df.to_csv(os.path.join(OUT_DIR, "zenodo_results_heldout_rf.csv"), index=False)
    print("\n--- Random Forest LOFO Results ---")
    print(lofo_rf_df.to_string(index=False))

    # Aggregate LOFO Summary
    lofo_model_comp = []
    for name, res_list in lofo_summary.items():
        m_df = pd.DataFrame(res_list)
        lofo_model_comp.append({
            "Model": name,
            "Avg_LOFO_MAE": m_df["MAE"].mean(),
            "Avg_LOFO_RMSE": m_df["RMSE"].mean(),
            "Avg_LOFO_R2": m_df["R2"].mean()
        })
    lofo_comp_df = pd.DataFrame(lofo_model_comp)
    lofo_comp_df.to_csv(os.path.join(OUT_DIR, "zenodo_lofo_model_comparison.csv"), index=False)
    print("\n--- LOFO Model Comparison ---")
    print(lofo_comp_df.to_string(index=False))

    # === Step 4: Scale Sensitivity Across Dimensions n ===
    print("\n=== Step 4: Analyzing Dimension Sensitivity (n = 10 to 10,000) ===")
    dim_stats = df.groupby("n")[target_col].agg(
        Mean_Gap='mean',
        Std_Gap='std',
        Max_Gap='max'
    ).reset_index()
    dim_stats.to_csv(os.path.join(OUT_DIR, "zenodo_dimension_scaling.csv"), index=False)
    print(dim_stats.to_string(index=False))

    # === Step 5: Feature Importances ===
    importances = trained_rf.feature_importances_
    feat_imp_df = pd.DataFrame({
        "Feature": feature_cols,
        "Importance": importances
    }).sort_values("Importance", ascending=False)
    feat_imp_df.to_csv(os.path.join(OUT_DIR, "zenodo_feature_importance.csv"), index=False)
    print("\n--- Top Feature Importances (Random Forest) ---")
    print(feat_imp_df.to_string(index=False))

    # === Step 6: Generate Publication Figures ===
    print("\n=== Step 6: Generating Publication Figures ===")
    
    # Fig 1: Optimality Gap by Family on Zenodo
    plt.figure(figsize=(11, 5))
    family_order = fam_stats.sort_values("Mean", ascending=False)[family_col].tolist()
    data_to_plot = [df[df[family_col] == f][target_col].values for f in family_order]
    plt.boxplot(data_to_plot, tick_labels=[f.replace("_", "\n") for f in family_order], patch_artist=True,
                boxprops=dict(facecolor='#bfdbfe', color='#1d4ed8'),
                medianprops=dict(color='#b91c1c', linewidth=2),
                flierprops=dict(marker='o', markersize=2, alpha=0.3))
    plt.title("Greedy Optimality Gap (%) Across 10 Zenodo Hardness Families (N = 16,000)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Instance Family", fontsize=11, fontweight='bold')
    plt.ylabel("Optimality Gap (%) = 100 × (OPT - G) / OPT", fontsize=11, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.xticks(rotation=20, ha='right', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "zenodo_fig1_gap_distribution.png"), dpi=300)
    plt.close()

    # Fig 2: In-Distribution vs LOFO Error Comparison
    comp_df = pd.merge(random_df, lofo_comp_df, on="Model")
    comp_df["Generalization_Gap_MAE"] = comp_df["Avg_LOFO_MAE"] - comp_df["MAE"]
    comp_df.to_csv(os.path.join(OUT_DIR, "zenodo_generalization_gap.csv"), index=False)

    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(comp_df))
    width = 0.35
    ax.bar(x - width/2, comp_df["MAE"], width, label="In-Distribution (Random Split) MAE", color="#3b82f6")
    ax.bar(x + width/2, comp_df["Avg_LOFO_MAE"], width, label="Out-of-Distribution (LOFO) MAE", color="#ef4444")
    ax.set_ylabel("Mean Absolute Error (MAE %)", fontsize=11, fontweight='bold')
    ax.set_title("In-Distribution vs. Out-of-Distribution Generalization on Zenodo (16,000 Instances)", fontsize=12, fontweight='bold', pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(comp_df["Model"], rotation=15, ha='right', fontsize=10)
    ax.legend(fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "zenodo_fig2_in_vs_out_mae.png"), dpi=300)
    plt.close()

    # Fig 3: Per-Family Held-Out Error Breakdown
    plt.figure(figsize=(11, 5))
    sorted_lofo = lofo_rf_df.sort_values("MAE", ascending=False)
    plt.bar(sorted_lofo["Held-Out Family"], sorted_lofo["MAE"], color="#f97316", edgecolor="#c2410c")
    rf_rand_mae = random_df[random_df["Model"] == "Random Forest"]["MAE"].values[0]
    plt.axhline(rf_rand_mae, color="#1d4ed8", linestyle="--", linewidth=2, label=f"In-Distribution Random Split Baseline ({rf_rand_mae:.2f}%)")
    plt.title("Leave-One-Family-Out MAE Across Zenodo Families (Random Forest)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Held-Out Knapsack Family", fontsize=11, fontweight='bold')
    plt.ylabel("Held-Out MAE (%)", fontsize=11, fontweight='bold')
    plt.xticks(rotation=25, ha='right', fontsize=9)
    plt.legend(fontsize=10)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "zenodo_fig3_lofo_mae_by_family.png"), dpi=300)
    plt.close()

    # Fig 4: Dimension Scaling (n = 10 to 10,000)
    plt.figure(figsize=(9, 5))
    plt.plot(dim_stats["n"], dim_stats["Mean_Gap"], marker='o', linewidth=2, color="#0284c7", label="Mean Greedy Gap (%)")
    plt.fill_between(dim_stats["n"], dim_stats["Mean_Gap"] - dim_stats["Std_Gap"].clip(upper=dim_stats["Mean_Gap"]),
                     dim_stats["Mean_Gap"] + dim_stats["Std_Gap"], color="#bae6fd", alpha=0.5, label="±1 Std Dev")
    plt.xscale('log')
    plt.title("Greedy Optimality Gap Scaling Across Problem Dimensions n (Log Scale)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Number of Items n (Log Scale)", fontsize=11, fontweight='bold')
    plt.ylabel("Optimality Gap (%)", fontsize=11, fontweight='bold')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "zenodo_fig4_dimension_scaling.png"), dpi=300)
    plt.close()

    # Fig 5: Feature Importances
    plt.figure(figsize=(9, 6))
    plt.barh(feat_imp_df["Feature"].iloc[::-1], feat_imp_df["Importance"].iloc[::-1], color="#10b981", edgecolor="#047857")
    plt.title("Pre-Run Feature Importances on Zenodo Benchmark (Random Forest)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Gini Importance", fontsize=11, fontweight='bold')
    plt.grid(axis='x', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "zenodo_fig5_feature_importance.png"), dpi=300)
    plt.close()

    print("\nAll Zenodo experiments and figures completed successfully!")

if __name__ == "__main__":
    main()
