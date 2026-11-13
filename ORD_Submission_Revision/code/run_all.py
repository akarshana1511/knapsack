"""
Master Orchestration Script for the ORD Knapsack Submission Project.
Executes the full reproduction and analysis pipeline end-to-end:
  1. Data and metadata validation
  2. Zero-leakage audit and feature extraction
  3. Multi-seed random split experiment (80/20)
  4. 10-fold Leave-One-Family-Out cross-validation
  5. Predictive uncertainty calibration
  6. Reliability-aware algorithm selection evaluation
  7. Statistical hypothesis testing and distribution shift analysis
  8. Publication figure generation (EPS and PNG)
"""

import os
import sys
import time

# Ensure current code folder is in python path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from data_validation import run_data_validation
from leakage_audit import audit_features_against_leakage
from random_split_experiment import run_random_split_experiment
from lofo_experiment import run_lofo_experiment
from uncertainty_estimation import analyze_uncertainty_calibration
from algorithm_selection import run_algorithm_selection
from statistical_analysis import run_statistical_analysis
from visualization import generate_all_figures

def main():
    total_start = time.time()
    print("=" * 75)
    print("MASTER REPRODUCTION PIPELINE: ORD 0/1 KNAPSACK RESEARCH UPGRADE")
    print("=" * 75)
    
    # Step 1: Data Validation
    print("\n>>> Step 1/8: Validating Authoritative 16,000-Instance Benchmark Dataset...")
    if not run_data_validation():
        print("Data validation failed! Aborting.")
        sys.exit(1)
        
    # Step 2: Leakage Audit
    print("\n>>> Step 2/8: Auditing Features for Strict Zero-Leakage Compliance...")
    if not audit_features_against_leakage():
        print("Leakage audit failed! Aborting.")
        sys.exit(1)
        
    # Step 3: Random Split Experiment
    print("\n>>> Step 3/8: Executing Multi-Seed Random Split Experiment (80/20)...")
    run_random_split_experiment()
    
    # Step 4: LOFO Experiment
    print("\n>>> Step 4/8: Executing 10-Fold Leave-One-Family-Out (LOFO) Cross-Validation...")
    run_lofo_experiment()
    
    # Step 5: Uncertainty Calibration
    print("\n>>> Step 5/8: Analyzing Ensemble Predictive Uncertainty & Calibration...")
    analyze_uncertainty_calibration()
    
    # Step 6: Algorithm Selection
    print("\n>>> Step 6/8: Evaluating Reliability-Aware Algorithm Selection Policies...")
    run_algorithm_selection()
    
    # Step 7: Statistical Analysis
    print("\n>>> Step 7/8: Performing Statistical Tests and Shift Analysis...")
    run_statistical_analysis()
    
    # Step 8: Visualization
    print("\n>>> Step 8/8: Generating Publication Figures (EPS & PNG)...")
    generate_all_figures()
    
    elapsed = time.time() - total_start
    print("\n" + "=" * 75)
    print(f"PIPELINE COMPLETED SUCCESSFULLY IN {elapsed:.2f} SECONDS.")
    print("All results, tables, figures, and audit reports are fully synchronized.")
    print("=" * 75)

if __name__ == "__main__":
    main()

