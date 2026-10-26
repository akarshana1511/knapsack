import os

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_PATH = os.path.join(ROOT, 'data', 'raw', 'instances.csv')
OUT_DIR = os.path.join(ROOT, 'research', 'results')
os.makedirs(OUT_DIR, exist_ok=True)

FEATURES = ['n', 'capacity', 'capacity_ratio', 'total_weight', 'total_profit', 'average_weight', 'average_profit', 'maximum_weight', 'maximum_profit', 'profit_weight_correlation', 'ratio_mean', 'profit_max_to_mean', 'weight_max_to_mean']
TARGET = 'greedy_gap_percent'
FAMILY = 'family'


def evaluate_routing(policy_name, chosen_threshold, df_test):
    greedy_profit = df_test['greedy_density_objective_value'].to_numpy()
    exact_profit = df_test['optimal_objective_value'].to_numpy()
    exact_runtime = df_test['dynamic_programming_runtime_seconds'].to_numpy()
    actual_gap = df_test[TARGET].to_numpy()

    route_exact = actual_gap >= chosen_threshold if policy_name == 'gap_threshold' else np.zeros(len(df_test), dtype=bool)
    route_exact = route_exact.astype(bool)
    chosen_greedy = greedy_profit.copy()
    chosen_exact = exact_profit.copy()
    selected_profit = np.where(route_exact, chosen_exact, chosen_greedy)
    quality_loss = (exact_profit - selected_profit)
    runtime = np.where(route_exact, exact_runtime, 0.0)
    return {
        'policy': policy_name,
        'threshold': chosen_threshold,
        'avg_profit': float(np.mean(selected_profit)),
        'avg_runtime': float(np.mean(runtime)),
        'quality_loss': float(np.mean(quality_loss)),
        'route_exact_frac': float(np.mean(route_exact)),
        'mean_gap_if_greedy': float(np.mean(actual_gap[~route_exact])) if np.any(~route_exact) else 0.0,
        'mean_gap_if_exact': float(np.mean(actual_gap[route_exact])) if np.any(route_exact) else 0.0,
    }


def main():
    df = pd.read_csv(DATA_PATH)
    df['ratio_mean'] = df['total_profit'] / df['total_weight']
    df['profit_max_to_mean'] = df['maximum_profit'] / df['average_profit']
    df['weight_max_to_mean'] = df['maximum_weight'] / df['average_weight']
    df['profit_weight_correlation'] = df['profit_weight_correlation'].fillna(0.0)

    families = sorted(df[FAMILY].unique())
    routing_rows = []

    for fam in families:
        train_families = [f for f in families if f != fam]
        train_df = df[df[FAMILY].isin(train_families)].copy()
        test_df = df[df[FAMILY] == fam].copy()

        # choose threshold on a validation split from training families only
        tr_idx, val_idx = train_test_split(np.arange(len(train_df)), test_size=0.2, random_state=42)
        X_train = train_df.iloc[tr_idx][FEATURES]
        y_train = train_df.iloc[tr_idx][TARGET]
        X_val = train_df.iloc[val_idx][FEATURES]
        y_val = train_df.iloc[val_idx][TARGET]

        model = RandomForestRegressor(n_estimators=250, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)
        val_pred = model.predict(X_val)
        candidate_thresholds = np.linspace(0.1, 30.0, 30)

        best_policy = 0.0
        best_score = float('inf')
        for thr in candidate_thresholds:
            decision = val_pred >= thr
            chosen_profit = np.where(decision, train_df.iloc[val_idx]['optimal_objective_value'].to_numpy(), train_df.iloc[val_idx]['greedy_density_objective_value'].to_numpy())
            exact_runtime = train_df.iloc[val_idx]['dynamic_programming_runtime_seconds'].to_numpy()
            quality_deficit = np.maximum(0.0, train_df.iloc[val_idx]['optimal_objective_value'].to_numpy() - chosen_profit)
            runtime_penalty = np.where(decision, exact_runtime, 0.0)
            score = np.mean(quality_deficit) + 0.05 * np.mean(runtime_penalty)
            if score < best_score:
                best_score = score
                best_policy = thr

        # evaluate final policy on held-out family
        test_pred = model.predict(test_df[FEATURES])
        policy_decision = test_pred >= best_policy
        selected_profit = np.where(policy_decision, test_df['optimal_objective_value'].to_numpy(), test_df['greedy_density_objective_value'].to_numpy())
        exact_runtime = test_df['dynamic_programming_runtime_seconds'].to_numpy()
        runtime = np.where(policy_decision, exact_runtime, 0.0)
        quality_loss = test_df['optimal_objective_value'].to_numpy() - selected_profit
        routing_rows.append({
            'Held_Out_Family': fam,
            'Chosen_Threshold': best_policy,
            'Exact_Use_Rate': float(np.mean(policy_decision)),
            'Mean_Profit': float(np.mean(selected_profit)),
            'Mean_Runtime': float(np.mean(runtime)),
            'Mean_Quality_Loss': float(np.mean(quality_loss)),
            'Exact_Greedy_Mismatch_Rate': float(np.mean((test_df[TARGET].to_numpy() > best_policy) != policy_decision)),
        })

    routing_df = pd.DataFrame(routing_rows)
    routing_df.to_csv(os.path.join(OUT_DIR, 'algorithm_selection_summary.csv'), index=False)

    print(routing_df.to_string(index=False, float_format=lambda x: f'{x:.4f}'))
    print('\nAverage exact-use rate:', routing_df['Exact_Use_Rate'].mean())
    print('Average runtime:', routing_df['Mean_Runtime'].mean())


if __name__ == '__main__':
    main()
