import os
from collections import OrderedDict

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor, ExtraTreesRegressor
from sklearn.linear_model import LinearRegression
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

FEATURES = ['n', 'capacity', 'capacity_ratio', 'total_weight', 'total_profit', 'average_weight', 'average_profit', 'maximum_weight', 'maximum_profit', 'profit_weight_correlation', 'ratio_mean', 'profit_max_to_mean', 'weight_max_to_mean']

MODELS = OrderedDict([
    ('Mean Baseline', DummyRegressor(strategy='mean')),
    ('Linear Regression', LinearRegression()),
    ('Random Forest', RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)),
    ('Extra Trees', ExtraTreesRegressor(n_estimators=250, random_state=42, n_jobs=-1)),
    ('Hist Gradient Boosting', HistGradientBoostingRegressor(max_depth=10, random_state=42)),
])


def calc_metrics(y_true, y_pred):
    vars = np.var(y_true)
    if vars == 0:
        r2 = 1.0 if np.sqrt(mean_squared_error(y_true, y_pred)) == 0 else 0.0
    else:
        r2 = r2_score(y_true, y_pred)
    return {
        'MAE': mean_absolute_error(y_true, y_pred),
        'RMSE': np.sqrt(mean_squared_error(y_true, y_pred)),
        'R2': r2,
    }


def repeated_random_splits(df, seeds=(0, 1, 2, 3, 4), model_names=None):
    rows = []
    model_names = model_names or list(MODELS.keys())
    for seed in seeds:
        tr_idx, te_idx = train_test_split(np.arange(len(df)), test_size=0.2, random_state=seed)
        X_train, X_test = df.loc[tr_idx, FEATURES], df.loc[te_idx, FEATURES]
        y_train, y_test = df.loc[tr_idx, TARGET], df.loc[te_idx, TARGET]
        for name in model_names:
            model = MODELS[name]
            model.fit(X_train, y_train)
            pred = model.predict(X_test)
            m = calc_metrics(y_test.to_numpy(), pred)
            rows.append({'seed': seed, 'Model': name, **m})
    return pd.DataFrame(rows)


def lofo_by_family(df):
    rows = []
    for fam in sorted(df[FAMILY].unique()):
        train_mask = df[FAMILY] != fam
        test_mask = ~train_mask
        for name in MODELS.keys():
            model = MODELS[name]
            model.fit(df.loc[train_mask, FEATURES], df.loc[train_mask, TARGET])
            pred = model.predict(df.loc[test_mask, FEATURES])
            m = calc_metrics(df.loc[test_mask, TARGET].to_numpy(), pred)
            rows.append({'Held_Out_Family': fam, 'Model': name, **m})
    return pd.DataFrame(rows)


def main():
    df = pd.read_csv(DATA_PATH)
    df['ratio_mean'] = df['total_profit'] / df['total_weight']
    df['profit_max_to_mean'] = df['maximum_profit'] / df['average_profit']
    df['weight_max_to_mean'] = df['maximum_weight'] / df['average_weight']
    df['profit_weight_correlation'] = df['profit_weight_correlation'].fillna(0.0)

    rand_df = repeated_random_splits(df)
    rand_df.to_csv(os.path.join(OUT_DIR, 'repeated_random_split_summary.csv'), index=False)

    lofo_df = lofo_by_family(df)
    lofo_df.to_csv(os.path.join(OUT_DIR, 'lofo_stronger_eval_summary.csv'), index=False)

    agg = rand_df.groupby('Model').agg(MAE_mean=('MAE', 'mean'), RMSE_mean=('RMSE', 'mean'), R2_mean=('R2', 'mean'), MAE_std=('MAE', 'std')).reset_index()
    agg.to_csv(os.path.join(OUT_DIR, 'repeated_random_split_agg.csv'), index=False)

    lofo_agg = lofo_df.groupby('Model').agg(Avg_LOFO_MAE=('MAE', 'mean'), Std_LOFO_MAE=('MAE', 'std'), Avg_LOFO_RMSE=('RMSE', 'mean'), Avg_LOFO_R2=('R2', 'mean')).reset_index()
    lofo_agg.to_csv(os.path.join(OUT_DIR, 'lofo_agg_summary.csv'), index=False)

    print('Repeated random splits summary:')
    print(rand_df.groupby('Model').agg(MAE=('MAE', 'mean'), RMSE=('RMSE', 'mean'), R2=('R2', 'mean')).to_string())
    print('\nLOFO summary:')
    print(lofo_agg.to_string(index=False, float_format=lambda x: f'{x:.4f}'))

    # plot averaged random split MAE by model
    fig, ax = plt.subplots(figsize=(8, 5))
    summary = agg.sort_values('MAE_mean')
    ax.bar(summary['Model'], summary['MAE_mean'], yerr=summary['MAE_std'].fillna(0), capsize=4)
    ax.set_xlabel('Model')
    ax.set_ylabel('Mean MAE (%)')
    ax.set_title('Repeated Random Split MAE Across Seeds')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    plt.xticks(rotation=15, ha='right')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, 'repeated_random_split_mae.png'), dpi=300)
    plt.close(fig)

    print('Saved stronger-evaluation artifacts to', OUT_DIR)


if __name__ == '__main__':
    main()
