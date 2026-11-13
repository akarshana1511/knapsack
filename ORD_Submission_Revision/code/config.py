"""
Configuration settings for the ORD Knapsack Research Project.
"""

import os

# Base paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))

DATA_PATH = os.path.join(ROOT_DIR, "data", "raw", "instances.csv")
AUDIT_DIR = os.path.join(BASE_DIR, "audit")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
PRED_DIR = os.path.join(RESULTS_DIR, "predictions")
METRICS_DIR = os.path.join(RESULTS_DIR, "metrics")
SUMMARY_DIR = os.path.join(RESULTS_DIR, "summary_tables")

FIG_DIR = os.path.join(BASE_DIR, "figures")
FIG_SOURCE_DIR = os.path.join(FIG_DIR, "source")
FIG_EPS_DIR = os.path.join(FIG_DIR, "eps")

MANUSCRIPT_DIR = os.path.join(BASE_DIR, "manuscript")
SUBMISSION_INITIAL_DIR = os.path.join(BASE_DIR, "submission_initial")
SUBMISSION_REVISION_DIR = os.path.join(BASE_DIR, "submission_revision")
COVER_LETTER_DIR = os.path.join(BASE_DIR, "cover_letter")

# Random seeds
RANDOM_SEEDS = [0, 1, 2, 3, 4]
PRIMARY_SEED = 42

# Environment variables for reproducibility and performance
os.environ["LOKY_MAX_CPU_COUNT"] = "2"
os.environ["PYTHONHASHSEED"] = "42"
mpl_dir = os.path.join(BASE_DIR, "audit", ".mpl_cache")
os.makedirs(mpl_dir, exist_ok=True)
os.environ["MPLCONFIGDIR"] = mpl_dir

# Feature definitions
BASELINE_FEATURES = [
    "n", "capacity", "capacity_ratio", "total_weight", "total_profit",
    "average_weight", "average_profit", "maximum_weight", "maximum_profit",
    "profit_weight_correlation", "ratio_mean", "profit_max_to_mean", "weight_max_to_mean"
]

DOMAIN_FEATURES = ["items_fit_estimate", "max_fit_estimate"]
COMBINED_FEATURES = BASELINE_FEATURES + DOMAIN_FEATURES

TARGET_COL = "greedy_gap_percent"
FAMILY_COL = "family"
RUNTIME_COL = "exact_solver_runtime_seconds"

# 10 Hardness families
EXPECTED_FAMILIES = [
    "almost_equal_weights", "greedy_trap", "inverse_strongly_correlated",
    "large_capacity", "multiple_optima", "small_capacity", "strongly_correlated",
    "subset_sum", "uncorrelated", "weakly_correlated"
]

# 16 Dimensions
EXPECTED_DIMENSIONS = [10, 20, 30, 50, 75, 100, 150, 250, 400, 650, 1000, 1600, 2500, 4000, 6500, 10000]

# Tolerance thresholds for algorithm selection (in %)
THRESHOLDS = [0.5, 1.0, 2.0, 5.0]
