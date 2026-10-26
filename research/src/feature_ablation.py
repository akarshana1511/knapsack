import os
from collections import OrderedDict

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_PATH = os.path.join(ROOT, 'data', 'raw', 'instances.csv')
OUT_DIR = os.path.join(ROOT, 'research', 'results')
os.makedirs(OUT_DIR, exist_ok=True)
FIG_DIR = os.path.join(OUT_DIR, 'figures')
os.makedirs(FIG_DIR, exist_ok=True)

TARGET = 'greedy_gap_percent'
FAMILY = 'family'

FEATURE_GROUPS = OrderedDict([
    ('basic_scale', ['n', 'capacity', 'total_weight', 'total_profit']),
    ('weight_stats', ['average_weight', 'maximum_weight']),
    ('profit_stats', ['average_profit', 'maximum_profit']),
    ('ratio_and_structural', ['capacity_ratio', 'profit_weight_correlation', 'ratio_mean', 'profit_max_to_mean', 'weight_max_to_mean']),
    ('combined', ['n', 'capacity', 'capacity_ratio', 'total_weight', 'total_profit', 'average_weight', 'average_profit', 'maximum_weight', 'maximum_profit', 'profit_weight_correlation', 'ratio_mean', 'profit_max_to_mean', 'weight_max_to_mean'])
])


def calc_metrics(y_true, y_pred):
    return {
        'MAE': mean_absolute_error(y_true, y_pred),
        'RMSE': np.sqrt(mean_squared_error(y_true, y_pred)),
        'R2': r2_score(y_true, y_pred),
    }


def evaluate_random_split(X, y):
    train_idx, test_idx = train_test_split(np.arange(len(X)), test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)
    model.fit(X.iloc[train_idx], y.iloc[train_idx])
    pred = model.predict(X.iloc[test_idx])
    return calc_metrics(y.iloc[test_idx], pred)


def evaluate_lofo(X, y, fam_col):
    rows = []
    for family in sorted(fam_col.unique()):
        train_mask = fam_col != family
        test_mask = ~train_mask
        model = RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)
        model.fit(X.loc[train_mask], y.loc[train_mask])
        pred = model.predict(X.loc[test_mask])
        m = calc_metrics(y.loc[test_mask], pred)
        rows.append({'Held_Out_Family': family, **m})
    return pd.DataFrame(rows)


def main():
    df = pd.read_csv(DATA_PATH)
    df['ratio_mean'] = df['total_profit'] / df['total_weight']
    df['profit_max_to_mean'] = df['maximum_profit'] / df['average_profit']
    df['weight_max_to_mean'] = df['maximum_weight'] / df['average_weight']
    df['profit_weight_correlation'] = df['profit_weight_correlation'].fillna(0.0)

    random_rows = []
    lofo_rows = []

    for group_name, features in FEATURE_GROUPS.items():
        X = df[features]
        y = df[TARGET]

        random_metrics = evaluate_random_split(X, y)
        random_rows.append({'Feature_Group': group_name, **random_metrics})

        lofo_df = evaluate_lofo(X, y, df[FAMILY])
        lofo_df['Feature_Group'] = group_name
        lofo_rows.append(lofo_df)

    random_summary = pd.DataFrame(random_rows)
    random_summary.to_csv(os.path.join(OUT_DIR, 'feature_ablation_random.csv'), index=False)

    lofo_summary = pd.concat(lofo_rows, ignore_index=True)
    lofo_summary.to_csv(os.path.join(OUT_DIR, 'feature_ablation_lofo.csv'), index=False)

    avg_lofo = lofo_summary.groupby('Feature_Group')['MAE'].mean().reset_index().rename(columns={'MAE': 'Avg_LOFO_MAE'})
    random_summary = random_summary.merge(avg_lofo, on='Feature_Group', how='left')
    random_summary.to_csv(os.path.join(OUT_DIR, 'feature_ablation_summary.csv'), index=False)

    print('Feature ablation summary:')
    print(random_summary.to_string(index=False, float_format=lambda x: f'{x:.4f}'))

    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(random_summary))
    ax.bar(x - 0.2, random_summary['MAE'], width=0.35, color='#3b82f6', label='Random split MAE')
    ax.bar(x + 0.2, random_summary['Avg_LOFO_MAE'], width=0.35, color='#ef4444', label='Avg LOFO MAE')
    ax.set_xticks(x)
    ax.set_xticklabels(random_summary['Feature_Group'], rotation=18, ha='right')
    ax.set_ylabel('MAE (%)')
    ax.set_title('Feature Group Ablation on Official Benchmark')
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, 'feature_ablation.png'), dpi=300)
    plt.close(fig)

    print('Saved feature-ablation artifacts to', OUT_DIR)


if __name__ == '__main__':
    main()
