import os

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_PATH = os.path.join(ROOT, 'data', 'raw', 'instances.csv')
OUT_DIR = os.path.join(ROOT, 'research', 'results')
os.makedirs(OUT_DIR, exist_ok=True)
FIG_DIR = os.path.join(OUT_DIR, 'figures')
os.makedirs(FIG_DIR, exist_ok=True)

TARGET = 'greedy_gap_percent'
FAMILY = 'family'


def calc_metrics(y_true, y_pred):
    return {
        'MAE': mean_absolute_error(y_true, y_pred),
        'RMSE': np.sqrt(mean_squared_error(y_true, y_pred)),
        'R2': r2_score(y_true, y_pred),
    }


def main():
    df = pd.read_csv(DATA_PATH)
    df['ratio_mean'] = df['total_profit'] / df['total_weight']
    df['profit_max_to_mean'] = df['maximum_profit'] / df['average_profit']
    df['weight_max_to_mean'] = df['maximum_weight'] / df['average_weight']
    df['profit_weight_correlation'] = df['profit_weight_correlation'].fillna(0.0)

    feature_cols = ['n', 'capacity', 'capacity_ratio', 'total_weight', 'total_profit', 'average_weight', 'average_profit', 'maximum_weight', 'maximum_profit', 'profit_weight_correlation', 'ratio_mean', 'profit_max_to_mean', 'weight_max_to_mean']
    X = df[feature_cols]
    y = df[TARGET]
    fams = sorted(df[FAMILY].unique())

    results = []
    all_rows = []

    for fam in fams:
        train_mask = df[FAMILY] != fam
        test_mask = ~train_mask
        model = RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)
        model.fit(X.loc[train_mask], y.loc[train_mask])
        pred = model.predict(X.loc[test_mask])
        actual = y.loc[test_mask].to_numpy()
        metrics = calc_metrics(actual, pred)
        residual = actual - pred

        metrics['Held_Out_Family'] = fam
        metrics['Mean_Residual'] = float(np.mean(residual))
        metrics['Residual_Std'] = float(np.std(residual))
        results.append(metrics)

        for a, p, r in zip(actual, pred, residual):
            all_rows.append({'family': fam, 'actual': a, 'predicted': p, 'residual': r})

    metrics_df = pd.DataFrame(results)
    metrics_df.to_csv(os.path.join(OUT_DIR, 'failure_analysis_summary.csv'), index=False)

    row_df = pd.DataFrame(all_rows)
    row_df.to_csv(os.path.join(OUT_DIR, 'failure_analysis_predictions.csv'), index=False)

    print(metrics_df[['Held_Out_Family', 'MAE', 'RMSE', 'R2', 'Mean_Residual']].to_string(index=False, float_format=lambda x: f'{x:.4f}'))

    fig, ax = plt.subplots(figsize=(10, 5))
    for fam in fams:
        sub = row_df[row_df['family'] == fam]
        ax.scatter(sub['actual'], sub['predicted'], s=10, alpha=0.5, label=fam)
    ax.plot([0, 60], [0, 60], 'k--', lw=1, label='y=x')
    ax.set_xlabel('Actual gap (%)')
    ax.set_ylabel('Predicted gap (%)')
    ax.set_title('Actual vs Predicted by Held-Out Family')
    ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5), fontsize=8)
    ax.grid(True, linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, 'failure_actual_vs_predicted.png'), dpi=300)
    plt.close(fig)

    fig, axes = plt.subplots(2, 5, figsize=(16, 7), sharex=True)
    for ax, fam in zip(axes.flat, fams):
        sub = row_df[row_df['family'] == fam]
        ax.scatter(sub['actual'], sub['residual'], s=12, alpha=0.5)
        ax.axhline(0, color='black', linestyle='--', linewidth=1)
        ax.set_title(fam, fontsize=8)
        ax.set_xlabel('Actual')
        ax.set_ylabel('Residual')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, 'failure_residuals.png'), dpi=300)
    plt.close(fig)

    print('Saved failure-analysis artifacts to', OUT_DIR)


if __name__ == '__main__':
    main()
