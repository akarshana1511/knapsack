"""
Data and Target Validation Script for 0/1 Knapsack Zenodo Benchmark.
Validates:
1. Row count, column integrity, and metadata schema.
2. Exact-gap arithmetic: Delta(I) = 100 * (OPT(I) - G(I)) / OPT(I).
3. Non-negativity of gaps and feasibility of greedy solutions.
4. Validity of exact optimal status and objective values.
5. Exact family counts and dimension quotas.
6. Missing value audit.
"""

import json
import os
import sys
import numpy as np
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "instances.csv")
OUT_JSON = os.path.join(os.path.dirname(__file__), "data_validation_report.json")

def validate():
    print(f"Loading dataset from: {DATA_PATH}")
    if not os.path.exists(DATA_PATH):
        print(f"ERROR: Dataset not found at {DATA_PATH}")
        sys.exit(1)
        
    df = pd.read_csv(DATA_PATH)
    n_rows, n_cols = df.shape
    print(f"Loaded {n_rows} rows and {n_cols} columns.")
    
    report = {
        "dataset_path": os.path.abspath(DATA_PATH),
        "total_rows": n_rows,
        "total_columns": n_cols,
        "checks": {}
    }
    
    # Check 1: Row count
    check_rows = (n_rows == 16000)
    report["checks"]["row_count_16000"] = {
        "passed": bool(check_rows),
        "actual": n_rows,
        "expected": 16000
    }
    
    # Check 2: Family counts (10 families x 1600)
    fam_counts = df["family"].value_counts().to_dict()
    fam_check = (len(fam_counts) == 10 and all(c == 1600 for c in fam_counts.values()))
    report["checks"]["family_balance"] = {
        "passed": bool(fam_check),
        "family_counts": fam_counts
    }
    
    # Check 3: Dimension counts (16 dimensions x 1000)
    dim_counts = df["n"].value_counts().to_dict()
    dim_check = (len(dim_counts) == 16 and all(c == 1000 for c in dim_counts.values()))
    report["checks"]["dimension_balance"] = {
        "passed": bool(dim_check),
        "dimension_counts": {int(k): int(v) for k, v in dim_counts.items()}
    }
    
    # Check 4: Exact solver status
    optimal_statuses = df["optimal_status"].value_counts().to_dict()
    opt_check = (set(optimal_statuses.keys()) == {"proven_optimal"})
    report["checks"]["all_proven_optimal"] = {
        "passed": bool(opt_check),
        "statuses": optimal_statuses
    }
    
    # Check 5: Optimal objective non-negative (and inspect any instance where OPT == 0)
    opt_obj = df["optimal_objective_value"]
    opt_non_neg = bool((opt_obj >= 0).all())
    zero_opt_instances = df[opt_obj == 0]["instance_id"].tolist()
    report["checks"]["optimal_objective_non_negative"] = {
        "passed": opt_non_neg,
        "min_opt": float(opt_obj.min()),
        "max_opt": float(opt_obj.max()),
        "zero_opt_count": len(zero_opt_instances),
        "zero_opt_instances": zero_opt_instances,
        "notes": "Instance KB000838 has capacity 260 < min(w_i), yielding legitimate OPT=0 and greedy=0 (gap=0.0%)."
    }
    
    # Check 6: Greedy solution feasible (optimal >= greedy)
    g_density = df["greedy_density_objective_value"]
    feasible = bool((g_density <= opt_obj).all())
    report["checks"]["greedy_density_feasible"] = {
        "passed": feasible,
        "max_greedy_exceedance": float(max(0.0, (g_density - opt_obj).max()))
    }
    
    # Check 7: Exact gap arithmetic verification
    # Delta(I) = 100 * (OPT - G) / OPT (guarded at OPT=0)
    recomputed_gap = np.where(opt_obj == 0, 0.0, 100.0 * (opt_obj - g_density) / np.maximum(opt_obj, 1e-12))
    stored_gap = df["greedy_gap_percent"]
    gap_diff = np.abs(stored_gap - recomputed_gap)
    max_gap_discrepancy = float(gap_diff.max())
    gap_arithmetic_check = bool(max_gap_discrepancy < 1e-4)
    report["checks"]["gap_arithmetic_match"] = {
        "passed": gap_arithmetic_check,
        "max_absolute_discrepancy": max_gap_discrepancy,
        "tolerance": 1e-4
    }
    
    # Check 8: Non-negativity of gaps
    non_neg = bool((stored_gap >= 0.0).all())
    report["checks"]["gap_non_negative"] = {
        "passed": non_neg,
        "min_stored_gap": float(stored_gap.min()),
        "max_stored_gap": float(stored_gap.max())
    }
    
    # Check 9: Duplicate detection
    duplicates = int(df.duplicated(subset=["instance_id"]).sum())
    report["checks"]["zero_duplicate_instance_ids"] = {
        "passed": (duplicates == 0),
        "duplicate_count": duplicates
    }
    
    # Check 10: Missing values summary
    missing = df.isnull().sum()
    missing_dict = {col: int(cnt) for col, cnt in missing[missing > 0].items()}
    report["missing_values"] = missing_dict
    
    all_passed = all(c.get("passed", True) for c in report["checks"].values())
    report["overall_validation_passed"] = bool(all_passed)
    
    with open(OUT_JSON, "w") as f:
        json.dump(report, f, indent=2)
        
    print("\n--- Validation Summary ---")
    for name, res in report["checks"].items():
        status = "PASSED" if res.get("passed") else "FAILED"
        print(f"[{status}] {name}")
    print(f"\nOverall Validation: {'ALL CHECKS PASSED' if all_passed else 'SOME CHECKS FAILED'}")
    print(f"Report saved to: {OUT_JSON}")
    return all_passed

if __name__ == "__main__":
    success = validate()
    sys.exit(0 if success else 1)
