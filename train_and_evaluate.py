"""Train baseline models and evaluate generalization to unseen families."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


RANDOM_SEED = 42
DATASET_PATH = "knapsack_dataset.csv"
TARGET_COLUMN = "optimality_gap_pct"
FAMILY_COLUMN = "family"


def calculate_metrics(actual, predicted):
    """Calculate regression metrics for a set of predictions."""
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2": r2_score(actual, predicted),
    }


def make_random_forest():
    return RandomForestRegressor(
        n_estimators=300,
        random_state=RANDOM_SEED,
        n_jobs=-1,
    )


def main():
    dataset = pd.read_csv(DATASET_PATH)
    feature_columns = [
        column
        for column in dataset.columns
        if column not in {FAMILY_COLUMN, TARGET_COLUMN}
    ]
    features = dataset[feature_columns]
    target = dataset[TARGET_COLUMN]
    train_indices, test_indices = train_test_split(
        np.arange(len(dataset)),
        test_size=0.2,
        random_state=RANDOM_SEED,
    )

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_SEED),
        "Random Forest": make_random_forest(),
    }
    random_results = []
    for model_name, model in models.items():
        model.fit(features.iloc[train_indices], target.iloc[train_indices])
        predictions = model.predict(features.iloc[test_indices])
        random_results.append(
            {
                "Model": model_name,
                **calculate_metrics(target.iloc[test_indices], predictions),
            }
        )

    random_results_df = pd.DataFrame(random_results)
    random_results_df.to_csv("results_random.csv", index=False)
    print("Random 80/20 Split")
    print(random_results_df.to_string(index=False, float_format=lambda value: f"{value:.4f}"))

    heldout_results = []
    for family in sorted(dataset[FAMILY_COLUMN].unique()):
        train_mask = dataset[FAMILY_COLUMN] != family
        test_mask = ~train_mask
        model = make_random_forest()
        model.fit(features.loc[train_mask], target.loc[train_mask])
        predictions = model.predict(features.loc[test_mask])
        heldout_results.append(
            {
                "Held-Out Family": family,
                **calculate_metrics(target.loc[test_mask], predictions),
            }
        )

    heldout_results_df = pd.DataFrame(heldout_results)
    heldout_results_df.to_csv("results_heldout.csv", index=False)
    print("\nLeave-One-Family-Out Random Forest")
    print(heldout_results_df.to_string(index=False, float_format=lambda value: f"{value:.4f}"))


if __name__ == "__main__":
    main()
