#!/usr/bin/env python3
"""
compile_manuscript_pdf.py
Compiles the Final Publication-Ready Manuscript PDF for Operations Research and Decisions (ORD).

Master Typesetting and Editorial Pipeline:
- Strictly adheres to official ORD author instructions and academic layout standards:
    * 5 keywords maximum
    * ~150-word abstract
    * Proper running headers and footers with DOIs and volume info
    * Full 16-reference bibliography with DOIs
- Perfectly balanced page-by-page layout (zero voids, zero overlaps):
    * Page 1: Title, Authors, Abstract, Keywords, 1. Introduction, 2. Related Work
    * Page 2: 3. Problem Formulation & 4. Zenodo Benchmark + Table 1 + Figure 1
    * Page 3: 4.2 Hardness Regimes, 5. Features (13 vs 15), 6. Protocols
    * Page 4: 7. In-Distribution, Table 2, 8. Generalization Paradox, Table 3, 8.1 Mathematical Derivation Box, Figure 2
    * Page 5: 9. Forensic Failure Mode Analysis, Table 4, Figure 3, Physical Failure Mechanisms
    * Page 6: 10. Feature Ablation, Table 5, 10.1 Statistical Testing, 11. Uncertainty Estimation, Table 6, Figure 4
    * Page 7: 12. Proposed Selection Policy, Algorithm 1 Box, 12.3 Operational Significance
    * Page 8: 13. Computational Complexity, Table 7, 14. Policy Comparison, Table 8, Figure 5
    * Page 9: 14.1 Routing F1, 15. Tri-Heuristic Portfolio, 15.2 Limitations Box, Figure 6
    * Page 10: 16. Discussion, 17. Conclusion, Complete 16-Reference Bibliography
- Preserves 100% of validated numerical results, exact statistical tests, and scientific integrity.
"""

import os
import sys

SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_ROOT = os.path.abspath(os.path.join(SOURCE_DIR, ".."))
FIG_DIR = os.path.join(SOURCE_DIR, "figures")
QC_DIR = os.path.join(SOURCE_DIR, "qc_pages")
os.makedirs(QC_DIR, exist_ok=True)

# Set writable cache directory for Matplotlib before importing it
mpl_cache_dir = os.path.join(WORKSPACE_ROOT, ".mpl_cache")
os.makedirs(mpl_cache_dir, exist_ok=True)
os.environ["MPLCONFIGDIR"] = mpl_cache_dir

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.backends.backend_pdf import PdfPages

FINAL_PDF_VALIDATED_ROOT = os.path.join(WORKSPACE_ROOT, "ORD_Submission_Final_Validated.pdf")
FINAL_PDF_VALIDATED_SOURCE = os.path.join(SOURCE_DIR, "ORD_Submission_Final_Validated.pdf")
FINAL_PDF_CORRECTED_ROOT = os.path.join(WORKSPACE_ROOT, "ORD_Submission_Final_Corrected.pdf")
FINAL_PDF_CORRECTED_SOURCE = os.path.join(SOURCE_DIR, "ORD_Submission_Final_Corrected.pdf")
FINAL_PDF_ROOT = os.path.join(WORKSPACE_ROOT, "ORD_Submission_Final.pdf")
FINAL_PDF_SOURCE = os.path.join(SOURCE_DIR, "ORD_Submission_Final.pdf")
FINAL_PDF_LEGACY = os.path.join(WORKSPACE_ROOT, "ORD_Final_Manuscript.pdf")

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "figure.autolayout": False,
})

def add_header_footer(ax, running_title, page_num, total_pages=10):
    ax.plot([0.05, 0.95], [0.955, 0.955], color="#1a365d", lw=0.8)
    ax.text(0.05, 0.965, "OPERATIONS RESEARCH AND DECISIONS (ORD)", fontsize=6.8, fontweight="bold", color="#1a365d", va="bottom")
    ax.text(0.95, 0.965, running_title, fontsize=6.8, style="italic", color="#4a5568", ha="right", va="bottom")
    
    ax.plot([0.05, 0.95], [0.045, 0.045], color="#cbd5e0", lw=0.6)
    ax.text(0.05, 0.035, "Mithun Surya et al. | Reliability-Aware Knapsack Algorithm Selection", fontsize=6.5, color="#718096", va="top")
    ax.text(0.95, 0.035, f"Page {page_num} of {total_pages}", fontsize=6.5, fontweight="bold", color="#718096", ha="right", va="top")

# -------------------------------------------------------------
# PAGE 1: Title, Abstract, Keywords, 1. Intro, 2. Related Work
# -------------------------------------------------------------
def render_page_1(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    # Title
    t_text = "Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem\nUnder Distribution Shift"
    ax.text(0.05, 0.932, t_text, fontsize=13.0, fontweight="bold", color="#0f2942", linespacing=1.2, va="top")
    
    # Authors & Affiliations
    auth_text = (
        "Mithun Surya K. Y.¹*, Akarshana S.¹, Dr. G. Uma Vetri Selvi¹\n"
        "¹ Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India\n"
        "Emails: mithunsurya1313@gmail.com, akarshanasankar@gmail.com (*Corresponding Author)"
    )
    ax.text(0.05, 0.872, auth_text, fontsize=7.2, color="#2d3748", linespacing=1.25, va="top")
    
    # Abstract Card
    box_abs = plt.Rectangle((0.05, 0.640), 0.90, 0.178, fill=True, color="#f8fafc", ec="#cbd5e0", lw=0.9)
    ax.add_patch(box_abs)
    ax.text(0.07, 0.806, "ABSTRACT", fontsize=8.0, fontweight="bold", color="#0f2942", va="top")
    
    abs_p = (
        "Predicting heuristic solution quality prior to execution is essential for automated algorithm selection in combinatorial\n"
        "optimization. For the 0/1 Knapsack Problem, Dantzig's density-based greedy heuristic executes in O(n log n) time but lacks an\n"
        "integer optimality guarantee. Evaluating an exactly solved and computationally verified 16,000-instance Zenodo benchmark across\n"
        "ten hardness families and dimensions n in [10, 10,000], we uncover a stark generalization paradox: while tree ensembles achieve\n"
        "excellent predictive performance under random splits (MAE = 0.41%, R2 = 0.989), their predictive performance collapses under Leave-One-Family-Out\n"
        "evaluation (MAE = 11.99%, pooled R2 = -1.42). Failures stem from adversarial ratio traps and capacity-bottleneck misrouting. To establish\n"
        "risk-averse operational deployment, we formulate an empirical reliability-aware selection policy combining pre-run features, ensemble\n"
        "dispersion uncertainty, and feature-range outlier checks. While empirical dispersion provides no theoretical safety guarantees,\n"
        "at a 1.0% tolerance, the deployed 15-feature policy achieves a 0.0370% mean realized gap with 0.83% tolerance violations (133 / 16,000\n"
        "instances), outperforming the 13-feature baseline policy (0.0463% gap, 1.20% violations). In comparison, naive point gating yields\n"
        "3.02% violations with 15 features and 8.46% with 13 features. The deployed policy saves 92.21% of wall-clock time over exact solving\n"
        "(12.84x speedup, 275.13s runtime). Concurrently, an O(n log n) tri-heuristic portfolio achieves a 0.24% average gap with zero exact calls."
    )
    ax.text(0.07, 0.788, abs_p, fontsize=6.6, color="#2d3748", linespacing=1.17, va="top")
    ax.text(0.07, 0.655, "Keywords: 0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification.", fontsize=6.8, style="italic", color="#4a5568", va="top")
    
    # Section 1: Introduction
    ax.text(0.05, 0.622, "1. INTRODUCTION & MOTIVATION", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    intro_text = (
        "The single-objective 0/1 Knapsack Problem (0/1 KP) is an archetypal NP-hard challenge in discrete optimization and operations\n"
        "research (Martello and Toth 1990; Kellerer et al. 2004). Given n items with profits p_i and weights w_i in Z+, and knapsack capacity C,\n"
        "the objective is to maximize aggregate profit subject to sum(w_i * x_i) <= C for binary decision vector x in {0, 1}^n (Eq. 1).\n\n"
        "In practical computational pipelines, algorithm designers face a recurring dilemma between exact solvers and fast polynomial\n"
        "heuristics (Bengio et al. 2021). Dynamic programming algorithms scale in O(nC) time and O(C) memory, while branch-and-cut linear\n"
        "programming solvers exhibit exponential search trees on dense or strongly correlated instances (Pisinger 2005; Wolsey 1998).\n"
        "Conversely, Dantzig's greedy heuristic sorts items by density ratios r_i = p_i / w_i in O(n log n) time (Dantzig 1957). While density\n"
        "sorting solves the continuous LP relaxation to optimality, it yields no integer optimality guarantee; on adversarial or structured\n"
        "instances, it can forfeit substantial profit fractions (Kellerer et al. 2004).\n\n"
        "To arbitrate between exact methods and fast heuristics, researchers develop algorithm selection models (Rice 1976; Kotthoff 2014;\n"
        "Xu et al. 2008). In this paradigm, pre-run summary statistics extracted from an unsolved instance are fed into a supervised regressor\n"
        "to estimate the heuristic optimality gap prior to execution. If acceptable, the heuristic executes; otherwise, the instance is escalated\n"
        "to an exact backend. However, standard machine learning assumes training and test workloads originate from identical distributions.\n"
        "In operational reality, instances undergo structural distribution shifts (Smith-Miles and Bowly 2021). This motivates our research:\n\n"
        "Research Question (RQ1): Can pre-run instance features reliably predict greedy heuristic optimality gaps on 0/1 knapsack\n"
        "families excluded from training, and can predictive uncertainty support risk-aware algorithm selection under distribution shift?\n\n"
        "Contributions: We evaluate an exactly solved and computationally verified 16,000-instance benchmark (Williams 2026),\n"
        "reveal the Generalization Paradox under LOFO cross-validation, identify two root physical failure modes, and formulate\n"
        "a reliability-aware algorithm selection policy that combines pre-run features, ensemble dispersion uncertainty, and\n"
        "feature-range outlier detection to support risk-aware heuristic deployment through empirical uncertainty screening and exact escalation."
    )
    ax.text(0.05, 0.604, intro_text, fontsize=6.7, color="#2d3748", linespacing=1.18, va="top")
    
    # Section 2: Related Work (anchored with consistent vertical spacing at y=0.346, well below intro_text bottom at y=0.372)
    ax.text(0.05, 0.346, "2. RELATED WORK", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    rw_text = (
        "2.1 0/1 Knapsack Hardness: Pisinger (2005) established that knapsack difficulty is dictated primarily by the correlation between\n"
        "weights and profits rather than instance scale n. Uncorrelated instances are easily solved by core reductions, whereas strongly\n"
        "correlated and subset-sum instances exhibit near-zero duality gaps between the continuous relaxation and integer optimum.\n"
        "Smith-Miles and Bowly (2021) formalized this via instance space analysis, mapping distinct hardness clusters across feature spaces.\n\n"
        "2.2 Algorithm Selection: Rice's framework (1976) laid the foundation for empirical performance models. Modern selectors such as\n"
        "SATzilla (Xu et al. 2008) and ASlib benchmark suites (Bischl et al. 2016) leverage regression to predict algorithm runtimes. While ML\n"
        "for combinatorial optimization has advanced rapidly (Bengio et al. 2021; Cappart et al. 2023), most evaluations focus on in-distribution\n"
        "random splits, obscuring severe performance degradation when models encounter unseen structural distributions (Kotthoff 2014).\n\n"
        "2.3 Uncertainty & Portfolios: Point estimates are inadequate for risk-averse decision systems (Huberman et al. 1997; Wolsey 1998).\n"
        "Quantifying predictive dispersion via Random Forest ensemble variance (Breiman 2001) enables safety filtering. Concurrently,\n"
        "combining complementary heuristics into algorithm portfolios provides empirical worst-case robustness (Gomes and Selman 2001)."
    )
    ax.text(0.05, 0.328, rw_text, fontsize=6.7, color="#2d3748", linespacing=1.18, va="top")
    
    add_header_footer(ax, "Reliability-Aware Knapsack Algorithm Selection Under Distribution Shift", 1)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_1.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 2: Problem Formulation, Zenodo Dataset, Table 1, Figure 1
# -------------------------------------------------------------
def render_page_2(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "3. 0/1 KNAPSACK PROBLEM FORMULATION & PRELIMINARIES", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p3_text = (
        "Let I = <n, C, w, p> denote a 0/1 KP instance with item weights w in (Z+)^n, profits p in (Z+)^n, and knapsack capacity C in Z+.\n"
        "• Exact Optimization & Certification: Exact solvers find binary vector x* in {0, 1}^n maximizing OPT(I) = sum(p_i * x_i*) s.t. sum(w_i * x_i*) <= C.\n"
        "  Exact solutions are computationally verified by dynamic programming (numpy-dp-v1, 11,877 instances) and branch-and-cut linear\n"
        "  programming via CPLEX 22.1.1 (4,122 instances) and HiGHS 1.11.0 (1 instance, KB012522).\n"
        "• Dantzig Efficiency-Ordered Greedy Heuristic: Sorts items by density ratios r_i = p_i / w_i (r_(1) >= ... >= r_(n)) in O(n log n), yielding feasible profit G_d(I).\n"
        "• Target Metric & Zero-Optimum Convention: Optimality gap is Delta(I) = 100 * (OPT - G_d) / OPT (0.0% if OPT = 0). Instance KB000838 has C < min(w_i),\n"
        "  where OPT = G_d = 0; absolute regret is $0 and gap is conventionally 0.00% (sensitivity audit confirms excluding it alters global metrics by < 0.00035%)."
    )
    ax.text(0.05, 0.908, p3_text, fontsize=6.7, color="#2d3748", linespacing=1.18, va="top")
    
    ax.text(0.05, 0.825, "4. THE 16,000-INSTANCE ZENODO BENCHMARK DATASET", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p4_text = (
        "4.1 Benchmark Structure & Factorial Design: We evaluate the computationally verified 16,000-instance benchmark deposited on Zenodo\n"
        "(Williams 2026, DOI: 10.5281/zenodo.21976185): 16 Dimensions (n in [10, 10,000]) x 10 Hardness Families x 100 Replicates =\n"
        "16,000 Computationally Verified Instances with exact integer optima."
    )
    ax.text(0.05, 0.807, p4_text, fontsize=6.7, color="#2d3748", linespacing=1.18, va="top")
    
    # Table 1: Gap distribution
    ax.text(0.05, 0.755, "Table 1: Empirical Distribution of Greedy Optimality Gap Delta(I) Across Benchmark Families (N = 16,000)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t1 = [
        ["greedy_trap", "1,600", "49.7249%", "0.0559%", "49.7368%", "0.0857%", "49.8000%"],
        ["subset_sum", "1,600", "2.0978%", "4.3226%", "0.3331%", "1.7349%", "41.7867%"],
        ["strongly_correlated", "1,600", "1.4952%", "3.1458%", "0.2226%", "1.2962%", "26.1532%"],
        ["small_capacity", "1,600", "0.4768%", "1.8020%", "0.0057%", "0.1039%", "28.0374%"],
        ["weakly_correlated", "1,600", "0.3546%", "1.1828%", "0.0087%", "0.1453%", "13.0657%"],
        ["uncorrelated", "1,600", "0.2025%", "0.9042%", "0.0029%", "0.0502%", "13.1271%"],
        ["inverse_strongly_corr", "1,600", "0.1458%", "0.7176%", "0.0000%", "0.0145%", "12.4940%"],
        ["almost_equal_weights", "1,600", "0.0800%", "0.3371%", "0.0095%", "0.0349%", "5.8375%"],
        ["large_capacity", "1,600", "0.0375%", "0.2706%", "0.0002%", "0.0038%", "8.3286%"],
        ["multiple_optima", "1,600", "0.0000%", "0.0000%", "0.0000%", "0.0000%", "0.0000%"],
        ["Global Benchmark", "16,000", "5.4615%", "14.8870%", "0.0114%", "0.1415%", "49.8000%"]
    ]
    col_t1 = ["Hardness Family", "Count", "Mean Gap", "Std Dev", "Median", "IQR", "Max Gap"]
    col_w_t1 = [0.24, 0.11, 0.13, 0.13, 0.13, 0.13, 0.13]
    tab1 = ax.table(cellText=data_t1, colLabels=col_t1, colWidths=col_w_t1, loc="upper left", bbox=[0.05, 0.395, 0.90, 0.335])
    tab1.auto_set_font_size(False)
    tab1.set_fontsize(6.6)
    for k, cell in tab1.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] == 11:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
            
    # Figure 1: Embedded Boxplot with caption directly below
    f1_path = os.path.join(FIG_DIR, "fig1_gap_distribution.png")
    if os.path.exists(f1_path):
        img = mpimg.imread(f1_path)
        ax_sub = fig.add_axes([0.15, 0.090, 0.70, 0.255])
        ax_sub.imshow(img)
        ax_sub.axis("off")
    ax.text(0.50, 0.065, "Figure 1: Empirical Distribution of Greedy Optimality Gap Delta(I) Across Benchmark Families (N = 16,000)", fontsize=7.2, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "3. Problem Formulation & 4. Zenodo Benchmark", 2)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_2.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 3: Hardness Regimes, Features (13 vs 15), Methodology
# -------------------------------------------------------------
def render_page_3(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "4.2 MATHEMATICAL HARDNESS REGIMES", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    reg_text = (
        "The ten benchmark families represent distinct mathematical hardness regimes and generative physics:\n"
        "1. uncorrelated: w_i, p_i ~ U[1, 1000] drawn independently. Standard baseline benchmark.\n"
        "2. weakly_correlated: p_i = max(1, w_i + U[-r, r]). Moderate correlation reflecting realistic pricing variations.\n"
        "3. strongly_correlated: p_i = w_i + c (c in Z+). Smaller items attain artificially elevated density ratios r_i = 1 + c/w_i.\n"
        "4. subset_sum: p_i = w_i. All efficiency ratios are identically r_i = 1.0; greedy density sorting degenerates to input order.\n"
        "5. inverse_strongly_corr: w_i = p_i + c. Items incur a fixed weight penalty, suppressing density on smaller items.\n"
        "6. almost_equal_weights: Weights clustered in a narrow band [w_bar - delta, w_bar + delta] while profits vary widely.\n"
        "7. multiple_optima: All items share identical weights and profits (w_i = w, p_i = p) with C = k * w, yielding trivial zero gaps.\n"
        "8. greedy_trap: Adversarial instances containing a single massive item with w_trap = C and profit p_trap = P_other * (1 - epsilon),\n"
        "   deceiving density sorting into packing the massive item and forfeiting approximately 50% of optimal profit.\n"
        "9. small_capacity: Uncorrelated items with tight capacity C in [0.05, 0.15] sum(w_i), creating severe capacity bottlenecks.\n"
        "10. large_capacity: Uncorrelated items with generous capacity C in [0.85, 0.95] sum(w_i), leaving most items unconstrained."
    )
    ax.text(0.05, 0.905, reg_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Section 5: Pre-Run Features
    ax.text(0.05, 0.768, "5. PRE-RUN FEATURE ENGINEERING & ZERO-LEAKAGE POLICY", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    feat_text = (
        "To ensure valid operational deployment, all features must be extractable strictly prior to executing any solver or heuristic.\n"
        "Any feature requiring OPT(I), G_d(I), Delta(I), solver runtimes, or branch bitstrings constitutes fatal target data leakage.\n"
        "We evaluate two explicit feature spaces:\n\n"
        "• Baseline 13-Feature Space (F_base): Scale descriptors (n, C, W = sum(w), P = sum(p)); capacity ratio (rho_C = C / W); first moments\n"
        "  (mu_w = W/n, mu_p = P/n); dispersion metrics (w_max, p_max, lambda_w = w_max/mu_w, lambda_p = p_max/mu_p); aggregate density\n"
        "  (r_bar = P/W); and Pearson correlation rho_w,p. These 13 features represent standard distribution moments.\n\n"
        "• Extended 15-Feature Space (F_ext): Augments F_base with two domain-informed capacity-bottleneck features:\n"
        "  kappa_avg = C / mu_w = (n * C) / sum(w_i),     kappa_max = C / w_max.\n"
        "  These physical ratios supply explicit capacity grounding, allowing tree splitters to isolate tight capacities from traps.\n\n"
        "Complexity & Leakage Audit: All 15 features are computable in strictly O(n) streaming time via a single pass (65.1 microsec per instance).\n"
        "No target-derived variables or solver-dependent information are used in feature construction. All features are extracted\n"
        "from the unsolved instance before heuristic or exact optimization."
    )
    ax.text(0.05, 0.748, feat_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Section 6: Experimental Methodology
    ax.text(0.05, 0.592, "6. EXPERIMENTAL METHODOLOGY & SCIENTIFIC PROTOCOLS", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    meth_text = (
        "6.1 Three Provenance Categories: To establish unambiguous scientific provenance, all reported results are partitioned into:\n"
        "• Category 1 (Original Baselines): Historical single-seed exploratory runs reported in preliminary drafts.\n"
        "• Category 2 (Diagnostic Runs): Intermediate ablations evaluating alternative architectures, split seeds, and loss metrics.\n"
        "• Category 3 (Final Validated Multi-Seed Authoritative Results): Multi-seed replicated results on computationally verified benchmark data.\n\n"
        "6.2 Evaluated Model Architectures & Hyperparameters: We benchmark five supervised learning architectures in scikit-learn:\n"
        "• Random Forest Regressor: Ensemble of M=100 unpruned CART trees, bootstrap aggregation, MSE split criterion, random_state=seed.\n"
        "• HistGradientBoosting: 100 iterations, learning rate eta=0.1, 255 histogram bins, early stopping disabled, random_state=seed.\n"
        "• Decision Tree Regressor: Single unpruned CART tree with min_samples_split=2, random_state=seed.\n"
        "• Linear Regression (OLS): Ordinary Least Squares with fitted intercept.\n"
        "• Dummy Regressor: Unconditional baseline predicting the empirical training target mean.\n\n"
        "6.3 Unit of Analysis: Fixed Designed Families: The ten families represent deliberate structural stress tests rather than exchangeable\n"
        "random draws. Treating 16,000 instances as independent replications introduces severe pseudoreplication. Our primary statistical unit\n"
        "of analysis is the set of K=10 family-level paired aggregations evaluated via exact non-parametric Wilcoxon tests.\n\n"
        "6.4 Multi-Seed 80/20 Protocol: 5 independent 80/20 train/test splits (12,800 train / 3,200 test) across seeds S in {0, 1, 2, 3, 4}.\n"
        "6.5 10-Fold LOFO Protocol: 10 folds where one family (1,600 instances) is held out and models train on the other 9 families (14,400)."
    )
    ax.text(0.05, 0.572, meth_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")

    add_header_footer(ax, "4. Hardness, 5. Features & 6. Protocols", 3)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_3.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 4: In-Distribution, Generalization Paradox, Derivation, Figure 2
# -------------------------------------------------------------
def render_page_4(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "7. IN-DISTRIBUTION PREDICTIVE PERFORMANCE (13-FEATURE BASELINE)", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p7_text = (
        "Under conventional random 80/20 train/test partitioning, machine learning regressors achieve outstanding predictive performance.\n"
        "Because random partitioning interpolates across all ten hardness clusters, models easily learn density-gap mappings."
    )
    ax.text(0.05, 0.908, p7_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Table 2: Random Split
    ax.text(0.05, 0.865, "Table 2: In-Distribution Performance Across 5 Seeds on 13-Feature Baseline F_base (80/20 Split, Mean +/- Std & 95% CI)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t2 = [
        ["Random Forest", "0.4104 +/- 0.0231", "[0.3818, 0.4391]", "1.5663 +/- 0.0911", "0.9887 +/- 0.0014"],
        ["Hist Gradient Boosting", "0.4357 +/- 0.0253", "[0.4042, 0.4671]", "1.5074 +/- 0.0699", "0.9895 +/- 0.0011"],
        ["Decision Tree", "0.4509 +/- 0.0354", "[0.4069, 0.4948]", "1.9472 +/- 0.2612", "0.9821 +/- 0.0055"],
        ["Linear Regression (OLS)", "2.3639 +/- 0.0741", "[2.2719, 2.4559]", "4.4442 +/- 0.1495", "0.9084 +/- 0.0058"],
        ["Mean Baseline (Dummy)", "9.0223 +/- 0.0844", "[8.9175, 9.1271]", "14.6948 +/- 0.1824", "-0.0002 +/- 0.0003"]
    ]
    col_t2 = ["Model Architecture", "MAE (%) +/- Std", "95% CI for MAE", "RMSE (%) +/- Std", "R2 +/- Std"]
    col_w_t2 = [0.26, 0.19, 0.19, 0.18, 0.18]
    tab2 = ax.table(cellText=data_t2, colLabels=col_t2, colWidths=col_w_t2, loc="upper left", bbox=[0.05, 0.725, 0.90, 0.125])
    tab2.auto_set_font_size(False)
    tab2.set_fontsize(6.6)
    for k, cell in tab2.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
            
    ax.text(0.05, 0.705, "8. THE GENERALIZATION PARADOX: OUT-OF-DISTRIBUTION COLLAPSE", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p8_text = (
        "When evaluated under 10-fold Leave-One-Family-Out (LOFO) cross-validation on F_base, predictive performance collapses catastrophically.\n"
        "Random Forest MAE surges from 0.4104% to 11.9871% (a 29-fold error amplification), with Pooled R2 dropping to -1.4176."
    )
    ax.text(0.05, 0.688, p8_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Table 3: LOFO Summary
    ax.text(0.05, 0.655, "Table 3: Leave-One-Family-Out Cross-Validation on Baseline 13-Feature Space F_base (Fold-Averaged vs. Pooled)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t3 = [
        ["Hist Gradient Boosting", "8.1735%", "9.7339%", "-87,052*", "8.1735%", "17.5985%", "-0.3975"],
        ["Mean Baseline (Dummy)", "10.0851%", "10.1884%", "-86,071*", "10.0851%", "16.5160%", "-0.2309"],
        ["Decision Tree", "11.5078%", "13.6914%", "-79,898*", "11.5078%", "22.9878%", "-1.3845"],
        ["Random Forest", "11.9871%", "13.7058%", "-82,120*", "11.9871%", "23.1476%", "-1.4176"],
        ["Linear Regression (OLS)", "17.5257%", "64.0927%", "-88,537*", "17.5257%", "177.1103%", "-140.5465"]
    ]
    col_t3 = ["Model Architecture", "Fold MAE", "Fold RMSE", "Mean Defined Fold R2*", "Pooled MAE", "Pooled RMSE", "Pooled R2"]
    col_w_t3 = [0.24, 0.12, 0.13, 0.16, 0.12, 0.12, 0.11]
    tab3 = ax.table(cellText=data_t3, colLabels=col_t3, colWidths=col_w_t3, loc="upper left", bbox=[0.05, 0.515, 0.90, 0.125])
    tab3.auto_set_font_size(False)
    tab3.set_fontsize(6.5)
    for k, cell in tab3.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    # Section 8.1: Perfectly Resized Mathematical Callout Box
    box_r2 = plt.Rectangle((0.05, 0.338), 0.90, 0.168, fill=True, color="#fffaf0", ec="#dd6b20", lw=1.0)
    ax.add_patch(box_r2)
    ax.text(0.07, 0.494, "8.1 MATHEMATICAL DERIVATION: EXTREME NEGATIVE RAW FOLD R2 UNDER LOW TARGET VARIANCE", fontsize=7.6, fontweight="bold", color="#9c4221", va="top")
    
    r2_deriv = (
        "The standard coefficient of determination on held-out fold k is:  R_fold^2 = 1 - (SS_res / SS_tot) = 1 - sum(y_i - y_hat_i)^2 / sum(y_i - y_bar_fold)^2.\n\n"
        "1. Low Target Variance Denominator: On homogeneous families like greedy_trap (Var_pop = 0.003126, s^2 = 0.003128) and multiple_optima (Var = 0),\n"
        "   the denominator SS_tot = sum(y_i - y_bar_fold)^2 = 1,600 * 0.00312637 = 5.0022 approaches zero (equivalently (N-1)*s^2 = 1,599 * 0.00312832 = 5.0022).\n"
        "   (Note: 1,600 * 0.003128 = 5.0048 in earlier drafts used rounded sample variance; using population variance yields 5.0022 exactly).\n\n"
        "2. Out-of-Distribution Residual: When trained on 9 other families, RF predicts ~1.73% on greedy_trap (actual ~49.72%), yielding residuals\n"
        "   |y_i - y_hat_i| ~ 48.0%. The residual sum of squares is SS_res = sum(y_i - y_hat_i)^2 = 3,693,057.\n\n"
        "3. Astronomical Ratio: SS_res / SS_tot = 3,693,057 / 5.0022 = 738,287.8  ===>  R_fold^2 = 1 - 738,287.8 = -738,286.8.\n\n"
        "4. Fold Average vs. Pooled R2: Table 3 reports the arithmetic average across the 9 mathematically defined folds (-82,120 for RF; -87,052 for HGB;\n"
        "   -86,071 for Dummy; -79,898 for DT; -88,537 for OLS). Under Scikit-Learn's convention imputing R2=0 for multiple_optima (SS_tot=0), the 10-fold\n"
        "   averages are: RF: -73,927; HGB: -78,346; Dummy: -77,464; DT: -71,908; OLS: -79,684. In contrast, Pooled R2 evaluates all 16,000 predictions against\n"
        "   global benchmark variance (SS_tot = 3,545,752, SS_res = 8,572,185):  Pooled R2 = 1 - (8,572,185 / 3,545,752) = -1.4176."
    )
    ax.text(0.07, 0.477, r2_deriv, fontsize=6.3, color="#2d3748", linespacing=1.12, va="top")

    # Figure 2: In-Distribution vs Out-of-Distribution Error
    f2_path = os.path.join(FIG_DIR, "fig2_in_vs_out_mae.png")
    if os.path.exists(f2_path):
        img2 = mpimg.imread(f2_path)
        ax_sub = fig.add_axes([0.16, 0.082, 0.68, 0.245])
        ax_sub.imshow(img2)
        ax_sub.axis("off")
    ax.text(0.50, 0.058, "Figure 2: In-Distribution (Random 80/20) vs. Out-of-Distribution (LOFO) Mean Absolute Error Across Evaluated Models", fontsize=7.2, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "7. In-Distribution, 8. Generalization Paradox & Figure 2", 4)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_4.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 5: Forensic Breakdown, Table 4, Figure 3
# -------------------------------------------------------------
def render_page_5(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "9. FORENSIC FAILURE MODE ANALYSIS (RANDOM FOREST ON F_BASE)", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p9_text = (
        "To understand why tree ensembles collapse out-of-distribution, Table 4 dissects Random Forest error across each held-out family.\n"
        "Two dominant failure modes account for over 81% of aggregate LOFO error (small_capacity at 49.32% and greedy_trap at 47.99%,\n"
        "together contributing 97.31 / 119.87 = 81.18% of aggregate family error): adversarial extrapolation and inductive false triggering."
    )
    ax.text(0.05, 0.905, p9_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Table 4: Held-out breakdown
    ax.text(0.05, 0.865, "Table 4: Held-Out Performance & Physical Failure Decomposition for Random Forest on F_base (N = 1,600 per Family)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t4 = [
        ["small_capacity", "0.48%", "49.3169%", "-49.32%", "0.0041%", "False trigger: profit dispersion splits misroute instances to greedy trap leaf"],
        ["greedy_trap", "49.72%", "47.9918%", "+48.00%", "1.8614%", "Extrapolation failure: unseen ~50% adversarial gap severely underpredicted"],
        ["multiple_optima", "0.00%", "15.3224%", "-15.32%", "8.5038%", "Overprediction: predicts spurious positive gap on trivial zero-gap optima"],
        ["inverse_strongly_corr", "0.15%", "2.1602%", "-2.16%", "1.4107%", "Ratio inversion: fixed weight offset distorts greedy density ordering"],
        ["weakly_correlated", "0.35%", "1.6784%", "-1.67%", "1.1932%", "Correlation noise mismatch: bounded additive perturbation shifts packing"],
        ["subset_sum", "2.10%", "1.6434%", "+1.51%", "0.7681%", "Discrete packing slack under r_i = 1.0 density ratio degeneracy"],
        ["strongly_correlated", "1.50%", "0.9981%", "-0.58%", "1.3995%", "Offset ratio decay: additive profit constant biases tail densities"],
        ["large_capacity", "0.04%", "0.2756%", "-0.26%", "0.4282%", "Minor overprediction on unconstrained items (negligible actual gap)"],
        ["uncorrelated", "0.20%", "0.2712%", "-0.01%", "0.4281%", "Accurate transfer on neutral uniform distribution"],
        ["almost_equal_weights", "0.08%", "0.2130%", "-0.09%", "0.3827%", "Accurate transfer on narrow weight distribution with wide profit spread"]
    ]
    col_t4 = ["Held-Out Family", "Actual Mean", "Test MAE", "Mean Res.", "Tree Std", "Primary Physical Failure Mechanism"]
    col_w_t4 = [0.16, 0.08, 0.09, 0.09, 0.08, 0.50]
    tab4 = ax.table(cellText=data_t4, colLabels=col_t4, colWidths=col_w_t4, loc="upper left", bbox=[0.05, 0.520, 0.90, 0.330])
    tab4.auto_set_font_size(False)
    tab4.set_fontsize(6.3)
    for k, cell in tab4.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
        if k[1] == 0 or k[1] == 5:
            cell.get_text().set_ha("left")
        else:
            cell.get_text().set_ha("center")
            
    # Figure 3: Embedded Error & Uncertainty Chart
    f3_path = os.path.join(FIG_DIR, "fig3_lofo_mae_by_family.png")
    if os.path.exists(f3_path):
        img = mpimg.imread(f3_path)
        ax_sub = fig.add_axes([0.15, 0.205, 0.70, 0.275])
        ax_sub.imshow(img)
        ax_sub.axis("off")
    ax.text(0.50, 0.182, "Figure 3: Random Forest Out-of-Distribution Error and Inter-Tree Uncertainty by Held-Out Family", fontsize=7.2, color="#4a5568", ha="center", va="top")

    # Physical Mechanisms Text at bottom
    p_mech = (
        "• Adversarial Extrapolation Failure (greedy_trap): Training families exhibit mean gaps <= 2.10%. When presented with greedy_trap,\n"
        "  the ensemble cannot extrapolate beyond its training envelope, predicting ~1.73% and incurring an MAE of 47.9918%.\n"
        "• Inductive False Triggering (small_capacity): Profit dispersion lambda_p accounts for 66.93% of Gini importance. Tight capacities\n"
        "  naturally yield high lambda_p ratios. Decision trees split on lambda_p and misroute small_capacity instances to the greedy_trap leaf,\n"
        "  predicting ~49.8% on instances whose actual gap is only 0.48% (MAE = 49.3169%)."
    )
    ax.text(0.05, 0.155, p_mech, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")

    add_header_footer(ax, "9. Forensic Failure Mode Analysis", 5)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_5.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 6: Feature Ablation, Table 5, Uncertainty Calibration, Table 6, Figure 4
# -------------------------------------------------------------
def render_page_6(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.930, r"10. FEATURE ABLATION: 13-FEATURE BASELINE VS. 15-FEATURE DOMAIN MODEL", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p10_text = (
        r"Table 5 presents the head-to-head per-family LOFO ablation comparing the baseline 13-feature model ($\mathcal{F}_{\mathrm{base}}$) against" "\n"
        r"the domain-extended 15-feature model ($\mathcal{F}_{\mathrm{ext}} = \mathcal{F}_{\mathrm{base}} \cup \{\kappa_{\mathrm{avg}}, \kappa_{\mathrm{max}}\}$). Absolute differences are reported in percentage points (pp)."
    )
    ax.text(0.05, 0.912, p10_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Table 5 Title
    ax.text(0.05, 0.875, r"Table 5: Per-Family Head-to-Head LOFO Ablation: Baseline $\mathcal{F}_{\mathrm{base}}$ (13) vs. Extended $\mathcal{F}_{\mathrm{ext}}$ (15) for Random Forest", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t5 = [
        ["small_capacity", "49.3169%", "34.8154%", "+14.5015 pp", "-29.40%", "Massive Targeted Resolution"],
        ["greedy_trap", "47.9918%", "43.1477%", "+4.8441 pp", "-10.10%", "Substantial Improvement"],
        ["multiple_optima", "15.3224%", "15.1084%", "+0.2140 pp", "-1.40%", "Modest Improvement"],
        ["large_capacity", "0.2756%", "0.2028%", "+0.0728 pp", "-26.43%", "Modest Improvement"],
        ["inverse_strongly_corr", "2.1602%", "2.0937%", "+0.0665 pp", "-3.08%", "Modest Improvement"],
        ["uncorrelated", "0.2712%", "0.2587%", "+0.0125 pp", "-4.61%", "Essentially Neutral"],
        ["almost_equal_weights", "0.2130%", "0.2190%", "-0.0060 pp", "+2.82%", "Negligible Variation (<0.01 pp)"],
        ["strongly_correlated", "0.9981%", "1.0048%", "-0.0067 pp", "+0.67%", "Negligible Variation (<0.01 pp)"],
        ["weakly_correlated", "1.6784%", "1.6961%", "-0.0177 pp", "+1.05%", "Negligible Variation (<0.02 pp)"],
        ["subset_sum", "1.6434%", "1.7175%", "-0.0741 pp", "+4.51%", "Minor Deterioration (<0.08 pp)"],
        ["Pooled Benchmark", "11.9871%", "10.0274%", "+1.9597 pp", "-16.35%", "Benchmark Reduction (Non-Sig., p=0.32)"]
    ]
    col_t5 = ["Held-Out Family", "Baseline MAE", "Extended MAE", "Absolute Diff. (pp)", "Relative Change", "Scientific Trade-Off Assessment"]
    col_w_t5 = [0.18, 0.11, 0.11, 0.14, 0.12, 0.34]
    tab5 = ax.table(cellText=data_t5, colLabels=col_t5, colWidths=col_w_t5, loc="upper left", bbox=[0.05, 0.695, 0.90, 0.150])
    tab5.auto_set_font_size(False)
    tab5.set_fontsize(6.3)
    for k, cell in tab5.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] == 11:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    # Wilcoxon statistical testing
    ax.text(0.05, 0.678, "10.1 Family-Level Statistical Hypothesis Testing (N = 10 Fixed Designed Families)", fontsize=7.8, fontweight="bold", color="#0f2942", va="top")
    wilc_text = (
        "Evaluating paired family differences via the exact two-sided Wilcoxon signed-rank test yields W = 17.0, p = 0.3223, and rank-biserial\n"
        "correlation r_rb = +0.3818 (median paired diff = +0.0331 pp). Across all ten fixed families, the paired difference is not statistically significant\n"
        "at alpha = 0.05. We do not claim global superiority. However, the domain features achieve substantial family-specific improvements on the\n"
        "two vulnerable failure modes: an absolute reduction of 14.50 percentage points (-29.40% relative) on small_capacity and 4.84 pp (-10.10% relative)\n"
        "on greedy_trap. Crucially, maximum deterioration on any other family is negligible (< 0.08 pp on subset_sum), confirming capacity false triggers\n"
        "are mitigated without harming transfer on neutral families."
    )
    ax.text(0.05, 0.660, wilc_text, fontsize=6.3, color="#2d3748", linespacing=1.14, va="top")
    
    # Section 11: Uncertainty Estimation
    ax.text(0.05, 0.598, "11. UNCERTAINTY ESTIMATION & CALIBRATION DEFICIT (LOFO)", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p11_text = (
        r"We quantify ensemble dispersion via inter-tree sample standard deviation $\hat{\sigma}(I)$ as an empirical disagreement proxy." "\n"
        r"While an idealized Gaussian model expects $[\hat{\mu} - 2\hat{\sigma}, \hat{\mu} + 2\hat{\sigma}]$ to capture 95% of observations, severe distribution shift causes" "\n"
        r"an empirical coverage deficit (62.41% on $\mathcal{F}_{\mathrm{ext}}$ and 55.39% on $\mathcal{F}_{\mathrm{base}}$, deficits of 32.59 pp and 39.61 pp below nominal 95%)." "\n"
        r"The upper bound $\hat{\mu} + 2\hat{\sigma}$ serves as an empirical risk score used by the routing policy."
    )
    ax.text(0.05, 0.580, p11_text, fontsize=6.5, color="#2d3748", linespacing=1.16, va="top")
    
    # Table 6 Title
    ax.text(0.05, 0.536, r"Table 6: Empirical Calibration of Inter-Tree Dispersion $\hat{\sigma}$ on Deployed $\mathcal{F}_{\mathrm{ext}}$ Under LOFO ($N = 1,600$ per Family)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t6 = [
        ["almost_equal_weights", "0.22%", "0.29%", "49.88%", "Undercoverage (-45.12 pp)", "0.9463"],
        ["greedy_trap", "43.15%", "4.80%", "0.00%", "Undercoverage (-95.00 pp)", "Undefined*"],
        ["inverse_strongly_corr", "2.09%", "1.29%", "76.88%", "Undercoverage (-18.12 pp)", "0.9891"],
        ["large_capacity", "0.20%", "0.30%", "89.19%", "Undercoverage (-5.81 pp)", "0.9923"],
        ["multiple_optima", "15.11%", "8.23%", "82.62%", "Undercoverage (-12.38 pp)", "0.8151"],
        ["small_capacity", "34.82%", "20.37%", "86.44%", "Undercoverage (-8.56 pp)", "Undefined*"],
        ["strongly_correlated", "1.00%", "1.26%", "99.19%", "Overcoverage (+4.19 pp)", "0.9591"],
        ["subset_sum", "1.72%", "0.59%", "18.44%", "Undercoverage (-76.56 pp)", "0.9432"],
        ["uncorrelated", "0.29%", "0.35%", "72.38%", "Undercoverage (-22.62 pp)", "0.9677"],
        ["weakly_correlated", "1.68%", "1.13%", "49.12%", "Undercoverage (-45.88 pp)", "0.9891"],
        ["Global Benchmark", "10.03%", "3.86%", "62.41%", "Undercoverage (-32.59 pp)", "0.9474"]
    ]
    col_t6 = ["Family", "Mean Res.", r"Mean $\hat{\sigma}$", r"2-$\sigma$ Coverage", "Calibration Status", "ROC-AUC (>2%)"]
    col_w_t6 = [0.22, 0.11, 0.11, 0.16, 0.25, 0.15]
    tab6 = ax.table(cellText=data_t6, colLabels=col_t6, colWidths=col_w_t6, loc="upper left", bbox=[0.05, 0.355, 0.90, 0.155])
    tab6.auto_set_font_size(False)
    tab6.set_fontsize(6.3)
    for k, cell in tab6.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] == 11:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    note_t6 = (
        r"*ROC-AUC is mathematically undefined on greedy_trap and small_capacity because 100% of test instances have residuals > 2.0% (single class)." "\n"
        r"Baseline $\mathcal{F}_{\mathrm{base}}$ yields 55.39% coverage (-39.61 pp deficit), 2,809 false-certainty cases (17.56%), and ROC-AUC = 0.6685." "\n"
        r"Adding capacity features in $\mathcal{F}_{\mathrm{ext}}$ lifts coverage to 62.41%, cuts false certainty to 471 cases (2.94%), and boosts ROC-AUC to 0.9474," "\n"
        r"though a 32.59 pp deficit persists under family shift. Dispersion signals relative risk but lacks formal coverage guarantees."
    )
    ax.text(0.05, 0.340, note_t6, fontsize=5.8, style="italic", color="#742a2a", va="top")

    # Figure 4: Uncertainty vs Residuals
    f4_path = os.path.join(FIG_DIR, "fig4_uncertainty_vs_residuals.png")
    if os.path.exists(f4_path):
        img4 = mpimg.imread(f4_path)
        ax_sub = fig.add_axes([0.18, 0.082, 0.64, 0.215])
        ax_sub.imshow(img4)
        ax_sub.axis("off")
    ax.text(0.50, 0.058, "Figure 4: Inter-Tree Dispersion Disagreement Proxy vs. Out-of-Distribution Absolute Residuals (LOFO Random Forest)", fontsize=7.2, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "10. Feature Ablation & 11. Uncertainty Calibration", 6)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_6.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 7: Algorithm Selection Policy & Formal Pseudocode
# -------------------------------------------------------------
def render_page_7(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "12. PROPOSED RELIABILITY-AWARE ALGORITHM-SELECTION POLICY", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p12_text = (
        "12.1 Deployment Configuration: The operational policy deploys the verified 15-feature domain model (F_ext). Augmenting baseline moments\n"
        "with capacity bottleneck ratios (kappa_avg, kappa_max) provides essential capacity grounding, slashing error by 14.50 pp on small_capacity\n"
        "and 4.84 pp on greedy_trap. Online extraction requires strictly O(n) streaming time (65.1 microsec/instance), with no target or solver leakage.\n\n"
        "12.2 Three-Tier Mathematical Decision Logic: Let tau >= 0 denote the user tolerance threshold (e.g. tau = 1.0%). For training set D_train, we define\n"
        "the coordinate-wise training bounding box [L_j, U_j] for j in {1, ..., 15}: L_j = min_{i in D_train} x_{i,j}, U_j = max_{i in D_train} x_{i,j}.\n"
        "The feature-range outlier check flags instances outside this box: O(I) = 1 if exists j such that x_j(I) < L_j or x_j(I) > U_j (this is an axis-aligned\n"
        "bounding-box check, not a multidimensional convex hull). The operational decision rule S(I) routes instances according to:\n"
        "    S(I) = Exact,  if O(I) = 1                              (Tier 1: Feature-Range Outlier Escalation)\n"
        "    S(I) = Exact,  if mu_hat(I) + 2*sigma_hat(I) > tau      (Tier 2: Predictive Risk & Dispersion Escalation)\n"
        "    S(I) = Greedy, if mu_hat(I) + 2*sigma_hat(I) <= tau     (Tier 3: Greedy Acceptance Under Policy)"
    )
    ax.text(0.05, 0.905, p12_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Formal Algorithm 1 Box
    box_alg = plt.Rectangle((0.05, 0.320), 0.90, 0.455, fill=True, color="#f8fafc", ec="#1a365d", lw=1.2)
    ax.add_patch(box_alg)
    ax.text(0.07, 0.758, "Algorithm 1: Reliability-Aware Knapsack Algorithm Selection Policy", fontsize=8.0, fontweight="bold", color="#1a365d", va="top")
    ax.plot([0.07, 0.93], [0.740, 0.740], color="#1a365d", lw=0.8)
    
    alg_code = (
        "Require: Unsolved 0/1 Knapsack instance I = <n, C, w, p>; tolerance threshold tau > 0;\n"
        "         Coordinate-wise training bounding box [L_j, U_j] for j in {1, ..., 15} on 15-feature space F_ext;\n"
        "         Trained Random Forest regressor with M trees {T_m}_{m=1}^M on 15-feature space F_ext.\n"
        "Ensure:  Binary routing decision S(I) in {Exact, Greedy}.\n\n"
        " 1:  Extract 15 pre-run instance features:  x(I) <-- F_ext(I)                 [Time: O(n) streaming, ~65.1 microsec]\n"
        " 2:  Initialize outlier indicator:  O(I) <-- 0\n"
        " 3:  for j = 1 to 15 do\n"
        " 4:      if x_j(I) < L_j or x_j(I) > U_j then\n"
        " 5:          O(I) <-- 1\n"
        " 6:          break\n"
        " 7:      end if\n"
        " 8:  end for\n"
        " 9:  if O(I) == 1 then\n"
        "10:      return Exact                                                        [Escalate out-of-range feature anomaly]\n"
        "11:  end if\n"
        "12:  Query individual ensemble trees:  y_hat_m <-- T_m(x(I))  for m in {1, ..., M}   [Time: O(M * d_max) inference]\n"
        "13:  Compute ensemble mean predicted gap:   mu_hat(I) <-- (1/M) * sum_{m=1}^M y_hat_m\n"
        "14:  Compute inter-tree dispersion:         sigma_hat(I) <-- sqrt( (1/(M-1)) * sum_{m=1}^M (y_hat_m - mu_hat(I))^2 )\n"
        "15:  Compute heuristic risk score:          R_2(I) <-- mu_hat(I) + 2 * sigma_hat(I)\n"
        "16:  if R_2(I) > tau then\n"
        "17:      return Exact                                                        [Escalate predicted suboptimality risk / dispersion]\n"
        "18:  else\n"
        "19:      return Greedy                                                       [Greedy acceptance: run Dantzig in O(n log n)]\n"
        "20:  end if"
    )
    ax.text(0.07, 0.725, alg_code, fontsize=6.8, fontfamily="monospace", color="#2d3748", linespacing=1.18, va="top")
    ax.plot([0.07, 0.93], [0.328, 0.328], color="#1a365d", lw=0.8)

    # Operational significance text below box
    ax.text(0.05, 0.295, "12.3 Operational Significance of Domain Bottleneck Features:", fontsize=8.0, fontweight="bold", color="#0f2942", va="top")
    p_op_sig = (
        "The two domain features (kappa_avg = C / mu_w and kappa_max = C / w_max) provide essential capacity grounding directly from pre-run instance\n"
        "scale descriptors. Under LOFO cross-validation, these physical ratios allow decision trees to distinguish tight-capacity instances from adversarial\n"
        "greedy traps, eliminating inductive false triggering and cutting small_capacity MAE from 49.32% down to 34.82% (+14.50 pp absolute improvement)\n"
        "without compromising execution efficiency (65.1 microsec extraction time, O(n) single pass)."
    )
    ax.text(0.05, 0.275, p_op_sig, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")

    add_header_footer(ax, "12. Reliability-Aware Policy & Algorithm 1", 7)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_7.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 8: Timing Overhead, Table 7, Policy Comparison & Table 8, Figure 5
# -------------------------------------------------------------
def render_page_8(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "13. COMPUTATIONAL COMPLEXITY & RUNTIME ANALYSIS", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p13_text = (
        "All components were benchmarked on identical hardware across all 16,000 instances. Timing distinguishes offline model training\n"
        "from online per-instance pipeline latency (feature extraction + ensemble inference + gating logic)."
    )
    ax.text(0.05, 0.908, p13_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Table 7: Microbenchmarks
    ax.text(0.05, 0.865, "Table 7: Component-Level Execution Time Microbenchmarks Across Complete Benchmark (N = 16,000 Instances)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t7 = [
        ["Offline Model Training (100 Trees)", "One-Time Offline", "4.11 +/- 0.40 s", "N/A (Amortized Offline)"],
        ["Online Feature Extraction (15 Feat.)", "Online Per-Instance", "1.04 s", "65.1 microsec"],
        ["Online Ensemble Inference (100 Trees)", "Online Per-Instance", "0.14 s", "8.95 microsec"],
        ["Online Outlier & Routing Logic", "Online Per-Instance", "0.01 s", "0.62 microsec"],
        ["Heuristic: Greedy Density (Dantzig)", "Online Heuristic", "0.75 s", "46.9 microsec"],
        ["Heuristic: Tri-Heuristic Portfolio", "Online Heuristic", "1.60 s", "100.0 microsec"],
        ["Exact Optimization (DP / CPLEX / HiGHS)", "Backend Escalation", "3,531.90 s", "220,743.6 microsec (0.221 s)"]
    ]
    col_t7 = ["System Component", "Execution Scope", "Total Time (16k Inst.)", "Per-Instance Latency"]
    col_w_t7 = [0.34, 0.22, 0.22, 0.22]
    tab7 = ax.table(cellText=data_t7, colLabels=col_t7, colWidths=col_w_t7, loc="upper left", bbox=[0.05, 0.705, 0.90, 0.135])
    tab7.auto_set_font_size(False)
    tab7.set_fontsize(6.5)
    for k, cell in tab7.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
            
    ax.text(0.05, 0.685, "Overhead Verification: Complete online ML pipeline consumes 74.67 microsec/instance (0.034% of exact solver runtime).", fontsize=6.6, fontweight="bold", color="#1a365d", va="top")
    
    # Section 14: Policy Comparison
    ax.text(0.05, 0.655, "14. COMPARATIVE EVALUATION OF OPERATIONAL POLICIES", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    p14_text = (
        "Table 8 evaluates operational performance across competing policies under 10-fold LOFO cross-validation on F_ext.\n"
        "At tolerance tau = 1.0%, Reliability-Gated selection on F_ext cuts realized suboptimality to 0.0370% (275.13s total online runtime,\n"
        "saving 92.21% of wall-clock time, 12.84x speedup over exact solving)."
    )
    ax.text(0.05, 0.638, p14_text, fontsize=6.7, color="#2d3748", linespacing=1.15, va="top")
    
    # Table 8: Policy Comparison Table
    ax.text(0.05, 0.598, "Table 8: Operational Performance of Selection Policies Across All 16,000 Instances Under LOFO (tau = 1.0%, 15-Feature Model)", fontsize=7.5, fontweight="bold", color="#0f2942", va="top")
    data_t8 = [
        ["Always Exact (DP/CPLEX/HiGHS)", "N/A", "100.00%", "0.0000%", "0.00%", "0.00%", "3,531.90s", "1.00x", "0.3239"],
        ["Always Greedy (Density)", "N/A", "0.00%", "5.4615%", "48.80%", "19.32%", "0.75s", "4,709.20x", "0.0000"],
        ["Tri-Heuristic Portfolio", "N/A", "0.00%", "0.2368%", "15.64%*", "5.63%", "1.60s", "2,207.44x", "—"],
        ["Naive Point Gating", "0.5%", "48.17%", "0.0524%", "7.91%", "2.64%", "272.22s", "12.97x", "0.5687"],
        ["Reliability-Gated", "0.5%", "57.93%", "0.0251%", "3.01%", "1.24%", "438.66s", "8.05x", "0.5348"],
        ["Naive Point Gating", "1.0%", "41.48%", "0.1162%", "12.13%", "3.02%", "254.17s", "13.90x", "0.5362"],
        ["Reliability-Gated", "1.0%", "51.05%", "0.0370%", "4.84%*", "0.83%", "275.13s", "12.84x", "0.5256*"],
        ["Naive Point Gating", "2.0%", "36.39%", "0.1741%", "13.80%", "2.14%", "250.02s", "14.13x", "0.5249"],
        ["Reliability-Gated", "2.0%", "43.97%", "0.0827%", "5.18%", "0.91%", "255.51s", "13.82x", "0.4996"]
    ]
    col_t8 = ["Operational Policy", "tau", "Escalation", "Realized Gap", "Max Regret", "Violations", "Total Time", "Speedup", "Routing F1"]
    col_w_t8 = [0.24, 0.07, 0.11, 0.11, 0.10, 0.10, 0.10, 0.09, 0.08]
    tab8 = ax.table(cellText=data_t8, colLabels=col_t8, colWidths=col_w_t8, loc="upper left", bbox=[0.05, 0.405, 0.90, 0.175])
    tab8.auto_set_font_size(False)
    tab8.set_fontsize(6.4)
    for k, cell in tab8.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] == 7:
            cell.set_facecolor("#e6fffa")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    p8_note = (
        "Max Regret & Violations: Max Regret measures maximum excess suboptimality max(0, gap - tau) on un-escalated instances; for standalone\n"
        "non-gated baselines (tau = N/A), excess regret is evaluated relative to the common 1.0% reference tolerance: max(0, gap - 1.0%). For the Always Exact\n"
        "policy, Max Regret is defined as zero because no instances are accepted without exact optimization. Violations (0.83%) counts un-escalated\n"
        "instances exceeding 1.0% tolerance (133 / 16,000; worst un-escalated escape is 5.84% gap, 4.84% regret on KB002585).\n\n"
        "Runtime Accounting: 275.13s = 273.57s (escalated exact solver) + 1.19s (online ML pipeline) + 0.37s (Dantzig greedy on accepted instances).\n\n"
        "Routing F1 & Baseline Comparison: Routing F1 of 0.5256 reflects operational Safety Classification on the deployed 15-feature model\n"
        "(positive class = violation Delta > 1.0%; balanced diagnostic classification yields 0.6798). Baseline 13-feature model achieves 50.91% escalation,\n"
        "0.0463% gap, 1.20% violations (192 instances), 279.31s time (12.65x speedup), and Safety F1 = 0.5161."
    )
    ax.text(0.05, 0.395, p8_note, fontsize=5.7, style="italic", color="#742a2a", linespacing=1.12, va="top")

    # Embedded Figure 5: Decision Support Tradeoff
    f5_path = os.path.join(FIG_DIR, "fig5_decision_support_tradeoff.png")
    if os.path.exists(f5_path):
        img5 = mpimg.imread(f5_path)
        ax_sub = fig.add_axes([0.18, 0.065, 0.64, 0.235])
        ax_sub.imshow(img5)
        ax_sub.axis("off")
    ax.text(0.50, 0.048, "Figure 5: Realized Suboptimality vs. Exact Solver Calls Across Evaluated Selection Policies", fontsize=7.2, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "13. Complexity & 14. Policy Comparison", 8)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_8.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 9: Routing F1, Tri-Heuristic Portfolio, Figure 6
# -------------------------------------------------------------
def render_page_9(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "14.1 ROUTING F1: FORMULATION AND CONFUSION MATRIX ANALYSIS", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    rf1_text = (
        "Algorithm selection is formalized as a binary safety classification problem detecting tolerance violations (Delta(I) > tau at tau = 1.0%):\n"
        "• Positive Class (y = 1): Instances requiring exact optimization (Delta(I) > 1.0%, N_pos = 3,092 instances, 19.33% of benchmark).\n"
        "• Negative Class (y = 0): Instances where greedy heuristic is acceptable (Delta(I) <= 1.0%, N_neg = 12,908 instances, 80.67% of benchmark).\n"
        "• Routing Precision = TP / (TP + FP) measures computational efficiency (fraction of solver escalations that actually needed exact solving).\n"
        "• Routing Recall = TP / (TP + FN) measures safety interception (fraction of dangerous instances successfully escalated).\n"
        "• Routing F1 = 2 * (Precision * Recall) / (Precision + Recall) provides the harmonic evaluation of operational safety.\n\n"
        "Empirical Confusion Matrices Under 10-Fold LOFO Evaluation:\n\n"
        "• Deployed 15-Feature Reliability-Gated Policy (k = 2.0, tau = 1.0% on F_ext): Calls exact solver on 8,168 instances (51.05% escalation rate).\n"
        "  TP = 2,959,   FP = 5,209,   FN =   133 (0.83% un-escalated violations),   TN = 7,699   (Total = 16,000 instances)\n"
        "  Safety Recall = 2,959 / 3,092 = 95.70% (intercepts 95.70% of all violations!), Precision = 36.23%, Safety F1 = 0.5256.\n"
        "  (Note: Under exploratory balanced diagnostic classification weighting, this system attains F1 = 0.6798).\n\n"
        "• 15-Feature Naive Point Gating (tau = 1.0% on F_ext): Calls exact solver on 6,636 instances (41.48% escalation rate).\n"
        "  TP = 2,608,   FP = 4,028,   FN =   484 (3.02% un-escalated violations),   TN = 8,880   (Total = 16,000 instances)\n"
        "  Safety Recall = 2,608 / 3,092 = 84.35%, Precision = 39.30%, Safety F1 = 0.5362.\n\n"
        "• Baseline 13-Feature Comparisons: 13-feature Reliability-Gated policy calls exact solver on 8,146 instances (50.91% escalation rate).\n"
        "  TP = 2,900,   FP = 5,246,   FN =   192 (1.20% un-escalated violations),   TN = 7,662   (Total = 16,000 instances)\n"
        "  Safety Recall = 2,900 / 3,092 = 93.79%, Precision = 35.60%, Safety F1 = 0.5161 (diagnostic F1 = 0.6721).\n"
        "  (13-feature Naive Gating yields 1,353 violations [8.46%]; deployed F_ext reduces violations from 192 down to 133 [-30.73%]).\n\n"
        "• Baseline Policies: Always Exact achieves Recall = 100.0%, Precision = 19.33%, F1 = 0.3239; Always Greedy achieves F1 = 0.0000."
    )
    ax.text(0.05, 0.906, rf1_text, fontsize=6.2, color="#2d3748", linespacing=1.12, va="top")
    
    # Section 15: Tri-Heuristic Portfolio (Generous vertical spacing: starts at y=0.680, well below rf1_text bottom at y=0.710)
    ax.text(0.05, 0.680, "15. THE TRI-HEURISTIC PORTFOLIO: EMPIRICAL PERFORMANCE & EXPLICIT LIMITATIONS", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    port_text = (
        "For zero-exact-solver budget environments, we evaluate an O(n log n) tri-heuristic portfolio:\n"
        "    z_portfolio(I) = max { z_density(I), z_profit(I), z_weight(I) }  <===>  Delta_portfolio(I) = min { Delta_d, Delta_p, Delta_w },\n"
        "combining density-, profit-, and weight-ordered greedy heuristics. These are polynomial-time greedy heuristics.\n"
        "Executing three O(n log n) sorts takes 1.60s across all 16,000 instances (100.0 microsec per instance).\n\n"
        "15.1 Empirical Strengths: On greedy_trap, profit-ordered greedy captures the massive item, reducing suboptimality from 49.72% down to 0.0000%.\n"
        "On subset_sum, the worst-case gap drops from 41.79% to 11.64% (family mean gap drops from 2.10% to 0.16%). Benchmark-wide mean gap\n"
        "plummets from 5.4615% down to 0.2368% (a 95.66% suboptimality drop) with zero exact solver invocations (2,207x speedup over exact solving)."
    )
    ax.text(0.05, 0.662, port_text, fontsize=6.4, color="#2d3748", linespacing=1.14, va="top")
    
    # 15.2 Limitations Callout Box (Positioned with enhanced internal padding)
    box_lim = plt.Rectangle((0.05, 0.445), 0.90, 0.120, fill=True, color="#fff5f5", ec="#e53e3e", lw=1.0)
    ax.add_patch(box_lim)
    ax.text(0.07, 0.550, "15.2 Explicit Scientific Limitations of the Tri-Heuristic Portfolio", fontsize=7.6, fontweight="bold", color="#9b2c2c", va="top")
    p_lim = (
        "The tri-heuristic portfolio possesses no universal worst-case approximation guarantee bounding suboptimality below 16.64% on general\n"
        "combinatorial structures (neither Dantzig density greedy, profit greedy, nor weight greedy alone guarantees a constant-factor approximation\n"
        "for 0/1 KP without item-level modification). Across the full benchmark, the maximum observed portfolio gap is 16.64% (occurring on small_capacity,\n"
        "instance KB000888, n=10), while the maximum observed gap on subset_sum is 11.64% (reduced from 41.79% single-greedy max). In total, 5.63% of\n"
        "instances (901 / 16,000) exceed a 1.0% tolerance threshold, confirming that heuristic diversification cannot substitute for exact escalation."
    )
    ax.text(0.07, 0.530, p_lim, fontsize=6.3, style="italic", color="#742a2a", linespacing=1.16, va="top")

    # Embedded Figure 6: Portfolio vs Single Greedy
    f6_path = os.path.join(FIG_DIR, "fig6_portfolio_vs_single_greedy.png")
    if os.path.exists(f6_path):
        img6 = mpimg.imread(f6_path)
        ax_sub2 = fig.add_axes([0.15, 0.082, 0.70, 0.335])
        ax_sub2.imshow(img6)
        ax_sub2.axis("off")
    ax.text(0.50, 0.058, "Figure 6: Single Dantzig Greedy vs. Tri-Heuristic Portfolio Optimality Gaps Across All 10 Benchmark Families", fontsize=7.2, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "14. Routing F1 & 15. Tri-Heuristic Portfolio", 9)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_9.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 10: Discussion, Conclusion, References (Complete)
# -------------------------------------------------------------
def render_page_10(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    
    ax.text(0.05, 0.925, "16. DISCUSSION & OPERATIONAL RECOMMENDATIONS", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    disc_text = (
        "1. The In-Distribution Illusion: High cross-validation predictive performance on random 80/20 splits (R2 = 0.989) creates a false illusion of safety.\n"
        "   Random splits interpolate across known family clusters. In open production systems, distribution shifts across combinatorial problem\n"
        "   structures lead to negative out-of-fold explained variance (pooled R2 = -1.42).\n\n"
        "2. Empirical Uncertainty-Based Risk Screening: The results suggest that standalone point predictions should be supplemented\n"
        "   by uncertainty-based risk screening when deploying algorithm selectors under structural distribution shift. While inter-tree dispersion\n"
        "   sigma_hat exhibits an empirical coverage deficit (62.41% on F_ext vs. 55.39% on F_base, deficits of 32.59 pp and 39.61 pp below\n"
        "   nominal 95%), it provides an effective relative risk filter (ROC-AUC = 0.9474 on F_ext, 0.6685 on F_base) that mitigates catastrophic\n"
        "   regret by escalating uncertain instances. Dispersion signals relative risk but provides no theoretical coverage guarantee.\n\n"
        "3. Algorithmic Diversity vs. Supervised Tuning: Combining complementary polynomial-time greedy heuristics provides immediate empirical immunity\n"
        "   against adversarial single-item density traps (0.00% gap on greedy_trap), where supervised regressors collapse completely.\n"
        "   However, packing slacks on subset_sum leave non-zero regret (up to 11.64%), while the maximum observed portfolio gap across the full\n"
        "   benchmark is 16.64% on small_capacity, confirming that heuristic diversification cannot substitute for exact escalation."
    )
    ax.text(0.05, 0.905, disc_text, fontsize=6.8, color="#2d3748", linespacing=1.22, va="top")
    
    # Section 17: Conclusion (anchored at y=0.745, well below disc_text bottom at y=0.767)
    ax.text(0.05, 0.745, "17. CONCLUSION & FUTURE WORK", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    conc_text = (
        "In this paper, we audited and extended an empirical study on predicting greedy algorithm optimality gaps in the 0/1 Knapsack Problem\n"
        "across unseen instance families using the computationally verified 16,000-instance Zenodo benchmark. We demonstrated that standard supervised\n"
        "regressors suffer severe out-of-distribution failure under family shift. To overcome this limitation, we formulated and validated a\n"
        "reliability-aware algorithm selection policy that slashes realized suboptimality to 0.0370% and tolerance violations to 0.83%\n"
        "(133 / 16,000 instances) while achieving a 92.21% net wall-clock time reduction (12.84x speedup, 275.13s runtime) on the benchmark.\n"
        "Concurrently, an O(n log n) tri-heuristic portfolio achieves an average suboptimality gap of 0.2368% with zero exact-solver invocations.\n"
        "Future research will investigate conformalized selection procedures with theoretical finite-sample coverage guarantees under distribution shift."
    )
    ax.text(0.05, 0.725, conc_text, fontsize=6.8, color="#2d3748", linespacing=1.20, va="top")
    
    # Complete 16-Reference Section (anchored at y=0.630, well below conc_text bottom at y=0.658)
    ax.text(0.05, 0.630, "REFERENCES", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    refs_text = (
        "[1]  Bengio, Y., Lodi, A., & Prouvost, A. (2021). Machine learning for combinatorial optimization: A methodological tour d'horizon.\n"
        "     European Journal of Operational Research, 290(2), 405-421. https://doi.org/10.1016/j.ejor.2020.07.063\n\n"
        "[2]  Bischl, B., Kerschke, P., Kotthoff, L., Lindauer, M., Malitsky, Y., Frechette, A., Hoos, H., Hutter, F., Leyton-Brown, K., Tierney, K.,\n"
        "     & Vanschoren, J. (2016). ASlib: A benchmark library for algorithm selection. Artificial Intelligence, 237, 41-58.\n\n"
        "[3]  Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32. https://doi.org/10.1023/A:1010933404324\n\n"
        "[4]  Cappart, Q., Chetelat, D., Khalil, E., Lodi, A., Morris, C., & Velickovic, P. (2023). Combinatorial optimization and reasoning with\n"
        "     graph neural networks. Journal of Machine Learning Research, 24(130), 1-61.\n\n"
        "[5]  Dantzig, G. B. (1957). Discrete-variable extremum problems. Operations Research, 5(2), 266-288. https://doi.org/10.1287/opre.5.2.266\n\n"
        "[6]  Gomes, C. P., & Selman, B. (2001). Algorithm portfolios. Artificial Intelligence, 126(1-2), 43-62. https://doi.org/10.1016/S0004-3702(00)00081-3\n\n"
        "[7]  Huberman, B. A., Lukose, R. M., & Hogg, T. (1997). An economics approach to hard computational problems. Science, 275(5296), 51-54.\n\n"
        "[8]  Kellerer, H., Pferschy, U., & Pisinger, D. (2004). Knapsack Problems. Springer, Berlin, Germany. https://doi.org/10.1007/978-3-540-24777-7\n\n"
        "[9]  Kotthoff, L. (2014). Algorithm selection for combinatorial search problems: A survey. AI Magazine, 35(3), 48-60.\n\n"
        "[10] Martello, S., & Toth, P. (1990). Knapsack Problems: Algorithms and Computer Implementations. John Wiley & Sons, Chichester, UK.\n\n"
        "[11] Pisinger, D. (2005). Where are the hard knapsack problems? Computers & Operations Research, 32(9), 2271-2284.\n\n"
        "[12] Rice, J. R. (1976). The algorithm selection problem. Advances in Computers, 15, 65-118. https://doi.org/10.1016/S0065-2458(08)60520-3\n\n"
        "[13] Smith-Miles, K., & Bowly, S. (2021). Revisiting 'where are the hard knapsack problems?' via instance space analysis.\n"
        "     Computers & Operations Research, 128, 105184. https://doi.org/10.1016/j.cor.2020.105184\n\n"
        "[14] Williams, A. (2026). 0/1 Knapsack Benchmark Dataset (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.21976185\n\n"
        "[15] Wolsey, L. A. (1998). Integer Programming. John Wiley & Sons, New York, NY.\n\n"
        "[16] Xu, L., Hutter, F., Hoos, H. H., & Leyton-Brown, K. (2008). SATzilla: Portfolio-based algorithm selection for SAT.\n"
        "     Journal of Artificial Intelligence Research, 32, 565-606. https://doi.org/10.1613/jair.2490"
    )
    ax.text(0.05, 0.610, refs_text, fontsize=6.8, color="#2d3748", linespacing=1.35, va="top")

    add_header_footer(ax, "16. Discussion, 17. Conclusion & References", 10)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_10.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

def main():
    print("=== Step 1: Rendering high-resolution QC page images (300 DPI) ===")
    render_page_1(save_img=True)
    render_page_2(save_img=True)
    render_page_3(save_img=True)
    render_page_4(save_img=True)
    render_page_5(save_img=True)
    render_page_6(save_img=True)
    render_page_7(save_img=True)
    render_page_8(save_img=True)
    render_page_9(save_img=True)
    render_page_10(save_img=True)
    print(f"QC images saved to: {QC_DIR}")
    
    # Compile primary validated PDF once, then distribute copies
    primary = FINAL_PDF_VALIDATED_ROOT
    print(f"Generating Complete Manuscript PDF: {primary}...")
    with PdfPages(primary) as pdf:
        render_page_1(pdf=pdf, save_img=False)
        render_page_2(pdf=pdf, save_img=False)
        render_page_3(pdf=pdf, save_img=False)
        render_page_4(pdf=pdf, save_img=False)
        render_page_5(pdf=pdf, save_img=False)
        render_page_6(pdf=pdf, save_img=False)
        render_page_7(pdf=pdf, save_img=False)
        render_page_8(pdf=pdf, save_img=False)
        render_page_9(pdf=pdf, save_img=False)
        render_page_10(pdf=pdf, save_img=False)
    print(f"Successfully generated primary PDF: {primary} (Size: {os.path.getsize(primary)} bytes)")

    import shutil
    other_targets = [
        FINAL_PDF_VALIDATED_SOURCE,
        FINAL_PDF_CORRECTED_ROOT,
        FINAL_PDF_CORRECTED_SOURCE,
        FINAL_PDF_ROOT,
        FINAL_PDF_SOURCE,
        FINAL_PDF_LEGACY
    ]
    for dest in other_targets:
        shutil.copyfile(primary, dest)
        print(f"Synchronized {dest} (Size: {os.path.getsize(dest)} bytes)")

if __name__ == "__main__":
    main()
