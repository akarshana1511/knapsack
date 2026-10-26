"""
Comprehensive experimental runner for:
Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families
Produces all metrics, baseline comparisons, per-family breakdowns, feature importances,
and publication-grade figures.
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
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

RANDOM_SEED = 42
DATASET_PATH = "knapsack_dataset.csv"
TARGET_COLUMN = "optimality_gap_pct"
FAMILY_COLUMN = "family"

RESULTS_DIR = "results"
FIG_DIR = os.path.join(RESULTS_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

def calculate_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    # In some held-out sets, variance of y_true might be zero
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
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_SEED, max_depth=10),
        "Random Forest": RandomForestRegressor(n_estimators=300, random_state=RANDOM_SEED, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=RANDOM_SEED, learning_rate=0.1, max_depth=4)
    }

def main():
    print("Loading dataset...")
    df = pd.read_csv(DATASET_PATH)
    feature_cols = [c for c in df.columns if c not in {FAMILY_COLUMN, TARGET_COLUMN}]
    X = df[feature_cols]
    y = df[TARGET_COLUMN]
    families = sorted(df[FAMILY_COLUMN].unique())

    # 1. Family Summary Statistics
    fam_stats = df.groupby(FAMILY_COLUMN)[TARGET_COLUMN].agg(
        Count='count',
        Mean='mean',
        Std='std',
        Median='median',
        Min='min',
        Max='max'
    ).reset_index()
    fam_stats.to_csv(os.path.join(RESULTS_DIR, "family_summary_stats.csv"), index=False)
    print("\n=== Family Summary Statistics ===")
    print(fam_stats.to_string(index=False))

    # 2. Random 80/20 Split Evaluation
    print("\n=== Running Random Split (In-Distribution) Evaluation ===")
    train_idx, test_idx = train_test_split(np.arange(len(df)), test_size=0.2, random_state=RANDOM_SEED)
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    models = get_models()
    random_results = []
    trained_rf = None

    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        metrics = calculate_metrics(y_test, preds)
        metrics["Model"] = name
        random_results.append(metrics)
        if name == "Random Forest":
            trained_rf = model

    random_df = pd.DataFrame(random_results)[["Model", "MAE", "RMSE", "R2"]]
    random_df.to_csv(os.path.join(RESULTS_DIR, "results_random.csv"), index=False)
    # Also save to root to match previous file
    random_df.to_csv("results_random.csv", index=False)
    print(random_df.to_string(index=False))

    # 3. Leave-One-Family-Out (LOFO) Evaluation
    print("\n=== Running Leave-One-Family-Out (OOD) Evaluation ===")
    lofo_rf_results = []
    lofo_all_models = {name: [] for name in models.keys()}
    all_oof_predictions = []

    for fam in families:
        train_mask = df[FAMILY_COLUMN] != fam
        test_mask = ~train_mask
        X_tr, y_tr = X.loc[train_mask], y.loc[train_mask]
        X_te, y_te = X.loc[test_mask], y.loc[test_mask]

        current_models = get_models()
        for name, model in current_models.items():
            model.fit(X_tr, y_tr)
            preds = model.predict(X_te)
            met = calculate_metrics(y_te, preds)
            met["Held_Out_Family"] = fam
            lofo_all_models[name].append(met)

            if name == "Random Forest":
                lofo_rf_results.append({
                    "Held-Out Family": fam,
                    "MAE": met["MAE"],
                    "RMSE": met["RMSE"],
                    "R2": met["R2"]
                })
                for act, pred in zip(y_te, preds):
                    all_oof_predictions.append({"family": fam, "actual": act, "pred_rf": pred})

    lofo_rf_df = pd.DataFrame(lofo_rf_results)
    lofo_rf_df.to_csv(os.path.join(RESULTS_DIR, "results_heldout.csv"), index=False)
    lofo_rf_df.to_csv("results_heldout.csv", index=False)
    print("\n--- Random Forest LOFO Results ---")
    print(lofo_rf_df.to_string(index=False))

    # Average LOFO metrics across all models
    lofo_summary = []
    for name, res_list in lofo_all_models.items():
        m_df = pd.DataFrame(res_list)
        lofo_summary.append({
            "Model": name,
            "Avg_LOFO_MAE": m_df["MAE"].mean(),
            "Avg_LOFO_RMSE": m_df["RMSE"].mean(),
            "Avg_LOFO_R2": m_df["R2"].mean()
        })
    lofo_summary_df = pd.DataFrame(lofo_summary)
    lofo_summary_df.to_csv(os.path.join(RESULTS_DIR, "lofo_model_comparison.csv"), index=False)
    print("\n--- All Models LOFO Summary ---")
    print(lofo_summary_df.to_string(index=False))

    # 4. Feature Importance Extraction
    importances = trained_rf.feature_importances_
    feat_imp_df = pd.DataFrame({
        "Feature": feature_cols,
        "Importance": importances
    }).sort_values("Importance", ascending=False)
    feat_imp_df.to_csv(os.path.join(RESULTS_DIR, "feature_importance.csv"), index=False)
    print("\n--- Top 10 Feature Importances ---")
    print(feat_imp_df.head(10).to_string(index=False))

    # 5. Generate Publication Figures
    print("\nGenerating publication figures in results/figures/...")
    
    # Fig 1: Distribution of Optimality Gap by Family
    plt.figure(figsize=(10, 5))
    family_order = fam_stats.sort_values("Mean", ascending=False)[FAMILY_COLUMN].tolist()
    data_to_plot = [df[df[FAMILY_COLUMN] == f][TARGET_COLUMN].values for f in family_order]
    
    plt.boxplot(data_to_plot, tick_labels=[f.replace(" ", "\n") for f in family_order], patch_artist=True,
                boxprops=dict(facecolor='#d0e1fd', color='#1d4ed8'),
                medianprops=dict(color='#b91c1c', linewidth=2),
                flierprops=dict(marker='o', markersize=3, alpha=0.5))
    plt.title("Distribution of Greedy Optimality Gap (%) Across Knapsack Families", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Problem Family", fontsize=11, fontweight='bold')
    plt.ylabel("Optimality Gap (%) = 100 × (OPT - G) / OPT", fontsize=11, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.xticks(rotation=20, ha='right', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig1_gap_distribution_by_family.png"), dpi=300)
    plt.close()

    # Fig 2: In-Distribution vs Out-of-Distribution Error (Model Comparison)
    comp_df = pd.merge(random_df, lofo_summary_df, on="Model")
    comp_df["Generalization_Gap_MAE"] = comp_df["Avg_LOFO_MAE"] - comp_df["MAE"]
    comp_df.to_csv(os.path.join(RESULTS_DIR, "in_vs_out_distribution.csv"), index=False)

    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(comp_df))
    width = 0.35
    ax.bar(x - width/2, comp_df["MAE"], width, label="Random Split (In-Dist) MAE", color="#3b82f6")
    ax.bar(x + width/2, comp_df["Avg_LOFO_MAE"], width, label="Leave-One-Family-Out (OOD) MAE", color="#ef4444")
    ax.set_ylabel("Mean Absolute Error (MAE %)", fontsize=11, fontweight='bold')
    ax.set_title("In-Distribution vs. Out-of-Distribution Prediction Error Across Regressors", fontsize=13, fontweight='bold', pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(comp_df["Model"], rotation=15, ha='right', fontsize=10)
    ax.legend(fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig2_in_vs_out_distribution_mae.png"), dpi=300)
    plt.close()

    # Fig 3: Per-Family Held-Out MAE (Random Forest)
    plt.figure(figsize=(10, 5))
    sorted_lofo = lofo_rf_df.sort_values("MAE", ascending=False)
    bars = plt.bar(sorted_lofo["Held-Out Family"], sorted_lofo["MAE"], color="#f97316", edgecolor="#c2410c")
    plt.axhline(random_df[random_df["Model"] == "Random Forest"]["MAE"].values[0],
                color="#1d4ed8", linestyle="--", linewidth=2, label="Random Split In-Dist Baseline (0.601%)")
    plt.title("Leave-One-Family-Out MAE by Held-Out Family (Random Forest)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Held-Out Knapsack Family", fontsize=11, fontweight='bold')
    plt.ylabel("Held-Out MAE (%)", fontsize=11, fontweight='bold')
    plt.xticks(rotation=25, ha='right', fontsize=9)
    plt.legend(fontsize=10)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig3_lofo_mae_by_family.png"), dpi=300)
    plt.close()

    # Fig 4: Feature Importance Plot
    plt.figure(figsize=(9, 6))
    top_feats = feat_imp_df.head(12).sort_values("Importance", ascending=True)
    plt.barh(top_feats["Feature"], top_feats["Importance"], color="#10b981", edgecolor="#047857")
    plt.title("Top Pre-Run Feature Importances (Random Forest Regressor)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Gini Feature Importance", fontsize=11, fontweight='bold')
    plt.grid(axis='x', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig4_feature_importance.png"), dpi=300)
    plt.close()

    # Fig 5: Actual vs Predicted Scatter (OOD RF)
    oof_df = pd.DataFrame(all_oof_predictions)
    plt.figure(figsize=(8, 6))
    for fam in families:
        sub = oof_df[oof_df["family"] == fam]
        plt.scatter(sub["actual"], sub["pred_rf"], label=fam, alpha=0.6, s=30)
    max_val = max(oof_df["actual"].max(), oof_df["pred_rf"].max()) + 1
    plt.plot([0, max_val], [0, max_val], 'k--', alpha=0.7, label="Ideal y = x")
    plt.xlabel("Actual Optimality Gap (%)", fontsize=11, fontweight='bold')
    plt.ylabel("Predicted Optimality Gap (%)", fontsize=11, fontweight='bold')
    plt.title("Leave-One-Family-Out Out-of-Distribution Predictions vs. Actual Gaps", fontsize=12, fontweight='bold', pad=12)
    plt.legend(bbox_to_anchor=(1.04, 1), loc="upper left", fontsize=8)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig5_actual_vs_predicted_ood.png"), dpi=300)
    plt.close()

    print("All experiments and figures completed successfully!")

if __name__ == "__main__":
    main()
