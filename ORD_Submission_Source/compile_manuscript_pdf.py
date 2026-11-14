#!/usr/bin/env python3
"""
Authoritative Manuscript PDF Compiler: Operations Research and Decisions (ORD)
Generates the complete, publication-ready, 10-page camera-ready manuscript PDF
with rigorous LaTeX mathematical symbol rendering across all equations, tables,
algorithms, and analytical prose.

- Computer Modern mathematical typography via Matplotlib Mathtext.
- Strict 10-page layout: zero margin overflows (x_max <= 0.950), zero footer collisions (lowest_y >= 0.045).
- Strict scientific preservation: 100% preservation of all 29 benchmark metrics.
"""

import os
import sys
import textwrap
import re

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
FINAL_PDF_SYMBOLS_ROOT = os.path.join(WORKSPACE_ROOT, "ORD_Submission_Symbols_Corrected.pdf")
FINAL_PDF_SYMBOLS_SOURCE = os.path.join(SOURCE_DIR, "ORD_Submission_Symbols_Corrected.pdf")

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "figure.autolayout": False,
})

def wrap_math_text(text, width=115, subsequent_indent=""):
    """
    Wrap text while protecting math expressions ($...$) from being split across newlines.
    Prevents Matplotlib's mathtext parser from failing due to unbalanced $ per line.
    """
    def protect(match):
        return match.group(0).replace(' ', '\u00A0')
    
    # Protect escaped dollars \$ first
    temp = text.replace(r'\$', '__ESCAPED_DOLLAR__')
    protected = re.sub(r'\$[^\$]+\$', protect, temp)
    wrapped = textwrap.fill(protected, width=width, subsequent_indent=subsequent_indent)
    restored = wrapped.replace('\u00A0', ' ').replace('__ESCAPED_DOLLAR__', r'\$')
    return restored


def add_header_footer(ax, running_title, page_num, total_pages=10):
    ax.plot([0.05, 0.95], [0.950, 0.950], color="#1a365d", lw=0.8)
    ax.text(0.05, 0.958, running_title, fontsize=8.0, color="#4a5568", va="bottom")
    ax.text(0.95, 0.958, "OPERATIONS RESEARCH AND DECISIONS (2026)", fontsize=8.0, fontweight="bold", color="#1a365d", ha="right", va="bottom")
    ax.plot([0.05, 0.95], [0.045, 0.045], color="#a0aec0", lw=0.6)
    ax.text(0.05, 0.030, "DOI: 10.37190/ord260101 \u2014 Authoritative Preprint Submissions", fontsize=7.0, color="#718096", va="top")
    ax.text(0.95, 0.030, f"Page {page_num} of {total_pages}", fontsize=7.0, color="#718096", ha="right", va="top")

# -------------------------------------------------------------
# PAGE 1: Title, Authors, Abstract, Section 1 & Section 2
# -------------------------------------------------------------
def render_page_1(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    t_text = "Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem\nUnder Distribution Shift"
    ax.text(0.05, 0.938, t_text, fontsize=13.0, fontweight="bold", color="#0f2942", linespacing=1.18, va="top")

    auth_text = (
        "Mithun Surya K. Y.\u00b9*, Akarshana S.\u00b9, Dr. G. Uma Vetri Selvi\u00b9\n"
        "\u00b9 Department of Applied Mathematics and Computational Sciences, PSG College of Technology, Coimbatore, Tamil Nadu, India\n"
        "Emails: mithunsurya1313@gmail.com, akarshanasankar@gmail.com (*Corresponding Author)"
    )
    ax.text(0.05, 0.880, auth_text, fontsize=7.8, color="#2d3748", linespacing=1.20, va="top")

    abs_p_raw = (
        r"Predicting heuristic solution quality prior to execution is essential for automated algorithm selection in combinatorial "
        r"optimization. For the 0/1 Knapsack Problem, Dantzig's density-based greedy heuristic executes in $\mathcal{O}(n \log n)$ time but lacks an "
        r"integer optimality guarantee. Evaluating an exactly solved and computationally verified 16,000-instance Zenodo benchmark across "
        r"ten hardness families and dimensions $n \in [10, 10{,}000]$, we uncover a stark generalization paradox: while tree ensembles achieve "
        r"excellent predictive performance under random splits ($\mathrm{MAE} = 0.41\%$, $R^2 = 0.989$), their predictive performance collapses under Leave-One-Family-Out "
        r"evaluation ($\mathrm{MAE} = 11.99\%$, pooled $R^2 = -1.42$). Failures stem from adversarial ratio traps and capacity-bottleneck misrouting. To establish "
        r"risk-averse operational deployment, we formulate an empirical reliability-aware selection policy combining pre-run features, ensemble "
        r"dispersion uncertainty, and feature-range outlier checks. While empirical dispersion provides no theoretical safety guarantees, "
        r"at a $1.0\%$ tolerance, the deployed 15-feature policy achieves a 0.0370% mean realized gap with 0.83% tolerance violations (133 / 16,000 "
        r"instances), outperforming the 13-feature baseline policy (0.0463% gap, 1.20% violations). In comparison, naive point gating yields "
        r"3.02% violations with 15 features and 8.46% with 13 features. The deployed policy saves 92.21% of wall-clock time over exact solving "
        r"(12.84x speedup, 275.13s runtime). Concurrently, an $\mathcal{O}(n \log n)$ tri-heuristic portfolio achieves a 0.24% average gap with zero exact calls."
    )
    abs_p_wrapped = wrap_math_text(abs_p_raw, width=115)

    box_abs = plt.Rectangle((0.05, 0.622), 0.895, 0.208, fill=True, color="#f8fafc", ec="#cbd5e0", lw=1.0)
    ax.add_patch(box_abs)
    ax.text(0.07, 0.816, "ABSTRACT", fontsize=9.5, fontweight="bold", color="#0f2942", va="top")
    ax.text(0.07, 0.798, abs_p_wrapped, fontsize=7.5, color="#2d3748", linespacing=1.14, va="top")
    ax.text(0.07, 0.640, "Keywords: 0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification.", fontsize=7.5, style="italic", color="#4a5568", va="top")

    intro_p1 = r"The single-objective 0/1 Knapsack Problem (0/1 KP) is an archetypal NP-hard challenge in discrete optimization and operations research (Martello and Toth 1990; Kellerer et al. 2004). Given $n$ items with profits $p_i$ and weights $w_i \in \mathbb{Z}^+$, and knapsack capacity $C \in \mathbb{Z}^+$, the objective is to maximize aggregate profit subject to $\sum_{i=1}^n w_i x_i \leq C$ for binary decision vector $\mathbf{x} \in \{0, 1\}^n$ (Eq. 1)."
    intro_p2 = r"In practical computational pipelines, algorithm designers face a recurring dilemma between exact solvers and fast polynomial heuristics (Bengio et al. 2021). Dynamic programming algorithms scale in $\mathcal{O}(nC)$ time and $\mathcal{O}(C)$ memory, while branch-and-cut linear programming solvers exhibit exponential search trees on dense or strongly correlated instances (Pisinger 2005; Wolsey 1998). Conversely, Dantzig's greedy heuristic sorts items by density ratios $r_i = p_i / w_i$ in $\mathcal{O}(n \log n)$ time (Dantzig 1957). While density sorting solves the continuous LP relaxation to optimality, it yields no integer optimality guarantee; on adversarial or structured instances, it can forfeit substantial profit fractions (Kellerer et al. 2004)."
    intro_p3 = "To arbitrate between exact methods and fast heuristics, researchers develop algorithm selection models (Rice 1976; Kotthoff 2014; Xu et al. 2008). In this paradigm, pre-run summary statistics extracted from an unsolved instance are fed into a supervised regressor to estimate the heuristic optimality gap prior to execution. If acceptable, the heuristic executes; otherwise, the instance is escalated to an exact backend. However, standard machine learning assumes training and test workloads originate from identical distributions. In operational reality, instances undergo structural distribution shifts (Smith-Miles and Bowly 2021). This motivates our research:"
    intro_rq = r"Research Question (RQ1): Can pre-run instance features reliably predict greedy heuristic optimality gaps on 0/1 knapsack families excluded from training, and can predictive uncertainty support risk-aware algorithm selection under distribution shift?"
    intro_contrib = "Contributions: We evaluate an exactly solved and computationally verified 16,000-instance benchmark (Williams 2026), reveal the Generalization Paradox under LOFO cross-validation, identify two root physical failure modes, and formulate a reliability-aware algorithm selection policy that combines pre-run features, ensemble dispersion uncertainty, and feature-range outlier detection to support risk-aware heuristic deployment through empirical uncertainty screening and exact escalation."

    intro_wrapped = "\n\n".join([
        wrap_math_text(intro_p1, width=115),
        wrap_math_text(intro_p2, width=115),
        wrap_math_text(intro_p3, width=115),
        wrap_math_text(intro_rq, width=115),
        wrap_math_text(intro_contrib, width=115)
    ])

    ax.text(0.05, 0.602, "1. INTRODUCTION & MOTIVATION", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    ax.text(0.05, 0.582, intro_wrapped, fontsize=7.6, color="#2d3748", linespacing=1.14, va="top")

    rw_p1 = r"2.1 0/1 Knapsack Hardness: Pisinger (2005) established that knapsack difficulty is dictated primarily by the correlation between weights and profits rather than instance scale $n$. Uncorrelated instances are easily solved by core reductions, whereas strongly correlated and subset-sum instances exhibit near-zero duality gaps between the continuous relaxation and integer optimum. Smith-Miles and Bowly (2021) formalized this via instance space analysis, mapping distinct hardness clusters across feature spaces."
    rw_p2 = r"2.2 Algorithm Selection: Rice's framework (1976) laid the foundation for empirical performance models. Modern selectors such as SATzilla (Xu et al. 2008) and ASlib benchmark suites (Bischl et al. 2016) leverage regression to predict algorithm runtimes. While ML for combinatorial optimization has advanced rapidly (Bengio et al. 2021; Cappart et al. 2023), most evaluations focus on in-distribution random splits, obscuring severe performance degradation when models encounter unseen structural distributions (Kotthoff 2014)."
    rw_p3 = r"2.3 Uncertainty & Portfolios: Point estimates are inadequate for risk-averse decision systems (Huberman et al. 1997; Wolsey 1998). Quantifying predictive dispersion via Random Forest ensemble variance (Breiman 2001) enables safety filtering. Concurrently, combining complementary heuristics into algorithm portfolios provides empirical worst-case robustness (Gomes and Selman 2001)."

    rw_wrapped = "\n\n".join([
        wrap_math_text(rw_p1, width=115),
        wrap_math_text(rw_p2, width=115),
        wrap_math_text(rw_p3, width=115)
    ])

    ax.text(0.05, 0.258, "2. RELATED WORK", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    ax.text(0.05, 0.236, rw_wrapped, fontsize=7.6, color="#2d3748", linespacing=1.14, va="top")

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

    ax.text(0.05, 0.925, "3. 0/1 KNAPSACK PROBLEM FORMULATION & PRELIMINARIES", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    p3_p1 = r"Let $I = \langle n, C, \mathbf{w}, \mathbf{p} \rangle$ denote a 0/1 KP instance with item weights $\mathbf{w} \in (\mathbb{Z}^+)^n$, profits $\mathbf{p} \in (\mathbb{Z}^+)^n$, and knapsack capacity $C \in \mathbb{Z}^+$."
    p3_b1 = r"• Exact Optimization & Certification: Exact solvers find binary vector $\mathbf{x}^* \in \{0, 1\}^n$ maximizing $\mathrm{OPT}(I) = \sum_{i=1}^n p_i x_i^*$ s.t. $\sum_{i=1}^n w_i x_i^* \leq C$. Exact solutions are computationally verified by dynamic programming (numpy-dp-v1, 11,877 instances) and branch-and-cut linear programming via CPLEX 22.1.1 (4,122 instances) and HiGHS 1.11.0 (1 instance, KB012522)."
    p3_b2 = r"• Dantzig Efficiency-Ordered Greedy Heuristic: Sorts items by density ratios $r_i = p_i / w_i$ ($r_{(1)} \geq \dots \geq r_{(n)}$) in $\mathcal{O}(n \log n)$, yielding feasible profit $G_d(I)$."
    p3_b3 = r"• Target Metric & Zero-Optimum Convention: Optimality gap is $\Delta(I) = 100 \times (\mathrm{OPT}(I) - G_d(I)) / \mathrm{OPT}(I)$ ($0.0\%$ if $\mathrm{OPT}(I) = 0$). Instance KB000838 has $C < \min_i(w_i)$, where $\mathrm{OPT} = G_d = 0$; absolute regret is \$0 and gap is conventionally 0.00% (sensitivity audit confirms excluding it alters global metrics by < 0.00035%)."

    p3_wrapped = "\n".join([
        wrap_math_text(p3_p1, width=115),
        wrap_math_text(p3_b1, width=115, subsequent_indent="  "),
        wrap_math_text(p3_b2, width=115, subsequent_indent="  "),
        wrap_math_text(p3_b3, width=115, subsequent_indent="  ")
    ])
    ax.text(0.05, 0.905, p3_wrapped, fontsize=7.6, color="#2d3748", linespacing=1.15, va="top")

    ax.text(0.05, 0.772, "4. THE 16,000-INSTANCE ZENODO BENCHMARK DATASET", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    p4_raw = (
        r"4.1 Benchmark Structure & Factorial Design: We evaluate the computationally verified 16,000-instance benchmark deposited on Zenodo "
        r"(Williams 2026, DOI: 10.5281/zenodo.21976185): 16 Dimensions ($n \in [10, 10{,}000]$) $\times$ 10 Hardness Families $\times$ 100 Replicates = "
        r"16,000 Computationally Verified Instances with exact integer optima."
    )
    p4_wrapped = wrap_math_text(p4_raw, width=115)
    ax.text(0.05, 0.752, p4_wrapped, fontsize=7.6, color="#2d3748", linespacing=1.15, va="top")

    t1_title = r"Table 1: Empirical Distribution of Greedy Optimality Gap $\Delta(I)$ Across Benchmark Families" "\n" r"(N = 16,000 Computationally Verified Instances)"
    ax.text(0.05, 0.705, t1_title, fontsize=8.5, fontweight="bold", color="#0f2942", linespacing=1.15, va="top")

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
    tab1 = ax.table(cellText=data_t1, colLabels=col_t1, colWidths=col_w_t1, loc="upper left", bbox=[0.05, 0.360, 0.90, 0.305])
    tab1.auto_set_font_size(False)
    tab1.set_fontsize(7.5)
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

    f1_path = os.path.join(FIG_DIR, "fig1_gap_distribution.png")
    if os.path.exists(f1_path):
        img = mpimg.imread(f1_path)
        ax_sub = ax.figure.add_axes([0.15, 0.082, 0.70, 0.245])
        ax_sub.imshow(img)
        ax_sub.axis("off")
    ax.text(0.50, 0.060, r"Figure 1: Empirical Distribution of Greedy Optimality Gap $\Delta(I)$ Across Benchmark Families (N = 16,000)", fontsize=8.2, color="#4a5568", ha="center", va="top")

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

    ax.text(0.05, 0.925, "4.2 MATHEMATICAL HARDNESS REGIMES", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    reg_p = [
        "The ten benchmark families represent distinct mathematical hardness regimes and generative physics:",
        r"1. uncorrelated: $w_i, p_i \sim \mathcal{U}[1, 1000]$ drawn independently. Standard baseline benchmark.",
        r"2. weakly_correlated: $p_i = \max(1, w_i + \mathcal{U}[-r, r])$. Moderate correlation reflecting realistic pricing variations.",
        r"3. strongly_correlated: $p_i = w_i + c$ ($c \in \mathbb{Z}^+$). Smaller items attain artificially elevated density ratios $r_i = 1 + c/w_i$.",
        r"4. subset_sum: $p_i = w_i$. All efficiency ratios are identically $r_i = 1.0$; greedy density sorting degenerates to input order.",
        r"5. inverse_strongly_corr: $w_i = p_i + c$. Items incur a fixed weight penalty, suppressing density on smaller items.",
        r"6. almost_equal_weights: Weights clustered in a narrow band $[\bar{w} - \delta, \bar{w} + \delta]$ while profits vary widely.",
        r"7. multiple_optima: All items share identical weights and profits ($w_i = w, p_i = p$) with $C = k \cdot w$, yielding trivial zero gaps.",
        r"8. greedy_trap: Adversarial instances containing a single massive item with $w_{\mathrm{trap}} = C$ and profit $p_{\mathrm{trap}} = P_{\mathrm{other}} \times (1 - \epsilon)$, deceiving density sorting into packing the massive item and forfeiting approximately 50% of optimal profit.",
        r"9. small_capacity: Uncorrelated items with tight capacity $C \in [0.05, 0.15] \sum w_i$, creating severe capacity bottlenecks.",
        r"10. large_capacity: Uncorrelated items with generous capacity $C \in [0.85, 0.95] \sum w_i$, leaving most items unconstrained."
    ]
    reg_wrapped = "\n".join([wrap_math_text(p, width=115, subsequent_indent="   " if p[0].isdigit() else "") for p in reg_p])
    ax.text(0.05, 0.905, reg_wrapped, fontsize=7.8, color="#2d3748", linespacing=1.16, va="top")

    ax.text(0.05, 0.665, "5. PRE-RUN FEATURE ENGINEERING & ZERO-LEAKAGE POLICY", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    feat_p1 = r"To ensure valid operational deployment, all features must be extractable strictly prior to executing any solver or heuristic. Any feature requiring $\mathrm{OPT}(I)$, $G_d(I)$, $\Delta(I)$, solver runtimes, or branch bitstrings constitutes fatal target data leakage. We evaluate two explicit feature spaces:"
    feat_b1 = r"• Baseline 13-Feature Space ($\mathcal{F}_{\mathrm{base}}$): Scale descriptors ($n, C, W = \sum w_i, P = \sum p_i$); capacity ratio ($\rho_C = C / W$); first moments ($\mu_w = W/n, \mu_p = P/n$); dispersion metrics ($w_{\max}, p_{\max}, \lambda_w = w_{\max}/\mu_w, \lambda_p = p_{\max}/\mu_p$); aggregate density ($\bar{r} = P/W$); and Pearson correlation $\rho_{w,p}$. These 13 features represent standard distribution moments."
    feat_b2 = r"• Extended 15-Feature Space ($\mathcal{F}_{\mathrm{ext}}$): Augments $\mathcal{F}_{\mathrm{base}}$ with two domain-informed capacity-bottleneck features: $\kappa_{\mathrm{avg}} = C / \mu_w = nC / \sum w_i$, $\kappa_{\mathrm{max}} = C / w_{\max}$. These physical ratios supply explicit capacity grounding, allowing tree splitters to isolate tight capacities from traps."
    feat_p2 = r"Complexity & Leakage Audit: All 15 features are computable in strictly $\mathcal{O}(n)$ streaming time via a single pass (65.1 microsec per instance). No target-derived variables or solver-dependent information are used in feature construction. All features are extracted from the unsolved instance before heuristic or exact optimization."

    feat_wrapped = "\n\n".join([
        wrap_math_text(feat_p1, width=115),
        wrap_math_text(feat_b1, width=115, subsequent_indent="  "),
        wrap_math_text(feat_b2, width=115, subsequent_indent="  "),
        wrap_math_text(feat_p2, width=115)
    ])
    ax.text(0.05, 0.645, feat_wrapped, fontsize=7.8, color="#2d3748", linespacing=1.16, va="top")

    ax.text(0.05, 0.420, "6. EXPERIMENTAL METHODOLOGY & SCIENTIFIC PROTOCOLS", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    meth_p1 = "6.1 Three Provenance Categories: To establish unambiguous scientific provenance, all reported results are partitioned into: Category 1 (Original Baselines, historical single-seed runs); Category 2 (Diagnostic Runs, intermediate ablations evaluating split seeds and loss metrics); and Category 3 (Final Validated Multi-Seed Authoritative Results, multi-seed replicated results on computationally verified benchmark data)."
    meth_p2 = r"6.2 Evaluated Model Architectures & Hyperparameters: We benchmark five supervised learning architectures in scikit-learn: Random Forest Regressor (ensemble of $M=100$ unpruned CART trees, bootstrap aggregation, MSE split criterion, random_state=seed); HistGradientBoosting (100 iterations, learning rate $\eta=0.1$, 255 histogram bins, early stopping disabled); Decision Tree Regressor (single unpruned CART tree with min_samples_split=2); Linear Regression (Ordinary Least Squares with fitted intercept); and Dummy Regressor (unconditional mean predictor)."
    meth_p3 = r"6.3 Unit of Analysis: Fixed Designed Families: The ten families represent deliberate structural stress tests rather than exchangeable random draws. Treating 16,000 instances as independent replications introduces severe pseudoreplication. Our primary statistical unit of analysis is the set of $K=10$ family-level paired aggregations evaluated via exact non-parametric Wilcoxon tests."
    meth_p4 = r"6.4 Multi-Seed 80/20 Protocol: 5 independent 80/20 train/test splits (12,800 train / 3,200 test) across seeds $S \in \{0, 1, 2, 3, 4\}$."
    meth_p5 = r"6.5 10-Fold LOFO Protocol: 10 folds where one family (1,600 instances) is held out and models train on the other 9 families (14,400)."

    meth_wrapped = "\n\n".join([
        wrap_math_text(meth_p1, width=115),
        wrap_math_text(meth_p2, width=115),
        wrap_math_text(meth_p3, width=115),
        wrap_math_text(meth_p4, width=115),
        wrap_math_text(meth_p5, width=115)
    ])
    ax.text(0.05, 0.400, meth_wrapped, fontsize=7.8, color="#2d3748", linespacing=1.16, va="top")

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

    ax.text(0.05, 0.940, r"7. IN-DISTRIBUTION PREDICTIVE PERFORMANCE (13-FEATURE BASELINE $\mathcal{F}_{\mathrm{base}}$)", fontsize=10.5, fontweight="bold", color="#0f2942", va="top")
    p7_raw = (
        "Under conventional random 80/20 train/test partitioning, machine learning regressors achieve outstanding predictive performance. "
        "Because random partitioning interpolates across all ten hardness clusters, models easily learn density-gap mappings."
    )
    ax.text(0.05, 0.926, wrap_math_text(p7_raw, width=115), fontsize=7.6, color="#2d3748", linespacing=1.16, va="top")

    t2_title = r"Table 2: In-Distribution Performance Across 5 Seeds on 13-Feature Baseline $\mathcal{F}_{\mathrm{base}}$ (80/20 Random Partitioning)"
    ax.text(0.05, 0.878, t2_title, fontsize=8.2, fontweight="bold", color="#0f2942", va="top")
    data_t2 = [
        ["Random Forest", "0.4104 +/- 0.0231", "[0.3818, 0.4391]", "1.5663 +/- 0.0911", "0.9887 +/- 0.0014"],
        ["Hist Gradient Boosting", "0.4357 +/- 0.0253", "[0.4042, 0.4671]", "1.5074 +/- 0.0699", "0.9895 +/- 0.0011"],
        ["Decision Tree", "0.4509 +/- 0.0354", "[0.4069, 0.4948]", "1.9472 +/- 0.2612", "0.9821 +/- 0.0055"],
        ["Linear Regression (OLS)", "2.3639 +/- 0.0741", "[2.2719, 2.4559]", "4.4442 +/- 0.1495", "0.9084 +/- 0.0058"],
        ["Mean Baseline (Dummy)", "9.0223 +/- 0.0844", "[8.9175, 9.1271]", "14.6948 +/- 0.1824", "-0.0002 +/- 0.0003"]
    ]
    col_t2 = ["Model Architecture", r"MAE (%) $\pm$ Std", "95% CI for MAE", r"RMSE (%) $\pm$ Std", r"$R^2 \pm \mathrm{Std}$"]
    col_w_t2 = [0.26, 0.19, 0.19, 0.18, 0.18]
    tab2 = ax.table(cellText=data_t2, colLabels=col_t2, colWidths=col_w_t2, loc="upper left", bbox=[0.05, 0.766, 0.90, 0.094])
    tab2.auto_set_font_size(False)
    tab2.set_fontsize(7.2)
    for k, cell in tab2.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    ax.text(0.05, 0.748, "8. THE GENERALIZATION PARADOX: OUT-OF-DISTRIBUTION COLLAPSE", fontsize=10.5, fontweight="bold", color="#0f2942", va="top")
    p8_raw = (
        r"When evaluated under 10-fold Leave-One-Family-Out (LOFO) cross-validation on $\mathcal{F}_{\mathrm{base}}$, predictive performance collapses catastrophically. "
        r"Random Forest MAE surges from 0.4104% to 11.9871% (a 29-fold error amplification), with Pooled $R^2$ dropping to -1.4176."
    )
    ax.text(0.05, 0.732, wrap_math_text(p8_raw, width=115), fontsize=7.6, color="#2d3748", linespacing=1.16, va="top")

    t3_title = r"Table 3: Leave-One-Family-Out Cross-Validation on Baseline 13-Feature Space $\mathcal{F}_{\mathrm{base}}$ ($K = 10$ Folds)"
    ax.text(0.05, 0.684, t3_title, fontsize=8.2, fontweight="bold", color="#0f2942", va="top")
    data_t3 = [
        ["Hist Gradient Boosting", "8.1735%", "9.7339%", "-87,052*", "8.1735%", "17.5985%", "-0.3975"],
        ["Mean Baseline (Dummy)", "10.0851%", "10.1884%", "-86,071*", "10.0851%", "16.5160%", "-0.2309"],
        ["Decision Tree", "11.5078%", "13.6914%", "-79,898*", "11.5078%", "22.9878%", "-1.3845"],
        ["Random Forest", "11.9871%", "13.7058%", "-82,120*", "11.9871%", "23.1476%", "-1.4176"],
        ["Linear Regression (OLS)", "17.5257%", "64.0927%", "-88,537*", "17.5257%", "177.1103%", "-140.5465"]
    ]
    col_t3 = ["Model Architecture", "Fold MAE", "Fold RMSE", r"Mean Defined Fold $R^2$*", "Pooled MAE", "Pooled RMSE", r"Pooled $R^2$"]
    col_w_t3 = [0.21, 0.11, 0.11, 0.21, 0.12, 0.12, 0.12]
    tab3 = ax.table(cellText=data_t3, colLabels=col_t3, colWidths=col_w_t3, loc="upper left", bbox=[0.05, 0.572, 0.90, 0.094])
    tab3.auto_set_font_size(False)
    tab3.set_fontsize(7.2)
    for k, cell in tab3.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    # Enlarged Derivation Box 8.1 with complete LaTeX mathematical typesetting
    box_r2_top = 0.556
    box_r2_h = 0.256
    box_r2_bottom = box_r2_top - box_r2_h
    box_r2 = plt.Rectangle((0.05, box_r2_bottom), 0.895, box_r2_h, fill=True, color="#fffaf0", ec="#dd6b20", lw=1.0)
    ax.add_patch(box_r2)
    ax.text(0.065, box_r2_top - 0.010, r"8.1 MATHEMATICAL DERIVATION: EXTREME NEGATIVE RAW FOLD $R^2$ UNDER LOW TARGET VARIANCE", fontsize=8.2, fontweight="bold", color="#9c4221", va="top")

    eq_disp = r"Standard coefficient of determination on held-out fold $k$:   $R_{\mathrm{fold},k}^2 = 1 - \frac{\mathrm{SS}_{\mathrm{res}}}{\mathrm{SS}_{\mathrm{tot}}} = 1 - \frac{\sum_{i \in \mathcal{I}_k} (y_i - \hat{y}_i)^2}{\sum_{i \in \mathcal{I}_k} (y_i - \bar{y}_k)^2}$"
    ax.text(0.065, box_r2_top - 0.026, eq_disp, fontsize=7.4, color="#1a202c", va="top")

    r2_deriv = (
        r"1. Low Target Variance Denominator: On homogeneous families like greedy_trap ($\sigma_{\mathrm{pop}}^2 = 0.003126, s^2 = 0.003128$)" "\n"
        r"   and multiple_optima ($\sigma^2 = 0$), the denominator approaches zero:" "\n"
        r"   $\mathrm{SS}_{\mathrm{tot}} = \sum_{i \in \mathcal{I}_k} (y_i - \bar{y}_k)^2 = 1{,}600 \times 0.00312637 = 5.0022$ (equivalently $(N-1)s^2 = 1{,}599 \times 0.00312832 = 5.0022)$." "\n"
        r"   Note: $1{,}600 \times 0.003128 = 5.0048$ in earlier drafts used rounded sample variance; exact population variance yields $5.0022$ identically." "\n\n"
        r"2. Out-of-Distribution Residual: When trained on 9 other families, RF predicts $\approx 1.73\%$ on greedy_trap (actual $\approx 49.72\%$)," "\n"
        r"   yielding residuals $|y_i - \hat{y}_i| \approx 48.0\%$. The residual sum of squares is $\mathrm{SS}_{\mathrm{res}} = \sum_{i \in \mathcal{I}_k} (y_i - \hat{y}_i)^2 = 3{,}693{,}057$." "\n\n"
        r"3. Astronomical Ratio: $\frac{\mathrm{SS}_{\mathrm{res}}}{\mathrm{SS}_{\mathrm{tot}}} = \frac{3{,}693{,}057}{5.0022} = 738{,}287.8 \Rightarrow R_{\mathrm{fold}}^2 = 1 - 738{,}287.8 = -738{,}286.8$." "\n\n"
        r"4. Fold Average vs. Pooled $R^2$: Table 3 reports the arithmetic average across the 9 mathematically defined folds" "\n"
        r"   ($-82{,}120$ for RF; $-87{,}052$ for HGB; $-86{,}071$ for Dummy; $-79{,}898$ for DT; $-88{,}537$ for OLS). Under scikit-learn's convention" "\n"
        r"   imputing $R^2=0$ for multiple_optima ($\mathrm{SS}_{\mathrm{tot}}=0$), the 10-fold averages are: RF: $-73{,}927$; HGB: $-78{,}346$; Dummy: $-77{,}464$;" "\n"
        r"   DT: $-71{,}908$; OLS: $-79{,}684$. In contrast, Pooled $R^2$ evaluates all 16,000 predictions against global benchmark variance" "\n"
        r"   ($\mathrm{SS}_{\mathrm{tot}} = 3{,}545{,}752, \mathrm{SS}_{\mathrm{res}} = 8{,}572{,}185$): $\mathrm{Pooled}\ R^2 = 1 - \frac{8{,}572{,}185}{3{,}545{,}752} = -1.4176$."
    )
    ax.text(0.065, box_r2_top - 0.046, r2_deriv, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    f2_path = os.path.join(FIG_DIR, "fig2_in_vs_out_mae.png")
    if not os.path.exists(f2_path):
        f2_path = os.path.join(WORKSPACE_ROOT, "figures", "fig2_in_vs_out_mae.png")
    if os.path.exists(f2_path):
        img2 = mpimg.imread(f2_path)
        fig2_h = 0.205
        fig2_bottom = box_r2_bottom - 0.012 - fig2_h
        ax_sub = fig.add_axes([0.12, fig2_bottom, 0.76, fig2_h])
        ax_sub.imshow(img2)
        ax_sub.axis("off")
        cap_y = fig2_bottom - 0.011
        ax.text(0.50, cap_y, "Figure 2: In-Distribution (Random 80/20) vs. Out-of-Distribution (LOFO) Mean Absolute Error Across Evaluated Models", fontsize=8.0, color="#4a5568", ha="center", va="top")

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

    ax.text(0.05, 0.930, r"9. FORENSIC FAILURE MODE ANALYSIS (RANDOM FOREST ON $\mathcal{F}_{\mathrm{base}}$)", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    p9_raw = (
        "To understand why tree ensembles collapse out-of-distribution, Table 4 decomposes Random Forest LOFO prediction error across\n"
        "each held-out family. The breakdown reveals that error is overwhelmingly concentrated in two families: greedy_trap (MAE = 47.99%)\n"
        "and small_capacity (MAE = 49.32%), together contributing 81.18% of all LOFO absolute error. Forensic inspection reveals two\n"
        "distinct physical mechanisms: adversarial extrapolation failure and inductive false triggering."
    )
    ax.text(0.05, 0.910, p9_raw, fontsize=7.0, color="#2d3748", linespacing=1.14, va="top")

    t4_title = r"Table 4: Held-Out Performance & Physical Failure Decomposition for Random Forest on $\mathcal{F}_{\mathrm{base}}$ (N = 1,600 per Family)"
    ax.text(0.05, 0.840, t4_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    data_t4 = [
        ["small_capacity", "0.48%", "49.79%", "-49.3169", "0.0041", "49.3169%", "Feature-Range Extrapolation"],
        ["greedy_trap", "49.72%", "1.73%", "+47.9918", "1.8614", "47.9918%", "Extreme Target Extrapolation"],
        ["multiple_optima", "0.00%", "15.32%", "-15.3224", "8.5038", "15.3224%", "Identical Zero Ratios (Trivial)"],
        ["inverse_strongly_corr", "0.15%", "2.31%", "-2.1565", "1.4107", "2.1602%", "Weight-Perturbed Density Shift"],
        ["weakly_correlated", "0.35%", "2.02%", "-1.6720", "1.1932", "1.6784%", "Uncorrelated Weight Spread"],
        ["subset_sum", "2.10%", "0.59%", "+1.5101", "0.7681", "1.6434%", "Profit-Weight Equivalence"],
        ["strongly_correlated", "1.50%", "2.08%", "-0.5755", "1.3995", "0.9981%", "Narrow Density Range Offset"],
        ["large_capacity", "0.04%", "0.30%", "-0.2596", "0.4282", "0.2756%", "Slack Dominated (Unconstrained)"],
        ["uncorrelated", "0.20%", "0.21%", "-0.0088", "0.4281", "0.2712%", "Neutral Random Sampling"],
        ["almost_equal_weights", "0.08%", "0.17%", "-0.0906", "0.3827", "0.2130%", "Near-Identical Item Weights"]
    ]
    col_t4 = [
        "Held-Out\nFamily",
        "True Gap\nMean (%)",
        "Pred Gap\nMean (%)",
        r"Mean\nResidual $e_i$",
        r"Tree\nStd Dev $\hat{\sigma}$",
        "LOFO\nMAE (%)",
        "Primary Physical\nFailure Mechanism"
    ]
    col_w_t4 = [0.18, 0.10, 0.10, 0.11, 0.11, 0.11, 0.29]
    tab4 = ax.table(cellText=data_t4, colLabels=col_t4, colWidths=col_w_t4, loc="upper left", bbox=[0.05, 0.550, 0.90, 0.275])
    tab4.auto_set_font_size(False)
    tab4.set_fontsize(7.2)
    for k, cell in tab4.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
        if k[1] == 0 or k[1] == 6:
            cell.set_text_props(ha="left")
        else:
            cell.set_text_props(ha="center")

    p_mech = (
        r"Two Catastrophic Failure Mechanisms Account for Over 80% of Global LOFO Error:" "\n"
        r"• Adversarial Extrapolation Failure (greedy_trap): greedy_trap introduces an adversarial massive item with $w_{\mathrm{trap}} = C$. When" "\n"
        r"  presented with greedy_trap, models trained on the other 9 families have never observed such ratio configurations, extrapolating" "\n"
        r"  down to ~1.73% and completely missing the true ~49.72% gap (producing an astronomical residual of +47.99%)." "\n"
        r"• Inductive False Triggering (small_capacity): Profit dispersion $\lambda_p$ accounts for 66.93% of tree split importance. Tight capacities" "\n"
        r"  naturally yield high $\lambda_p$ ratios. Decision trees associate high $\lambda_p$ with greedy_trap, misrouting small_capacity instances" "\n"
        r"  to the greedy_trap leaf, predicting ~49.79% when the actual mean gap is merely 0.48% (producing a false trigger residual of -49.32%)."
    )
    ax.text(0.05, 0.535, p_mech, fontsize=7.0, color="#2d3748", linespacing=1.16, va="top")

    f3_path = os.path.join(FIG_DIR, "fig3_lofo_mae_by_family.png")
    if not os.path.exists(f3_path):
        f3_path = os.path.join(WORKSPACE_ROOT, "figures", "fig3_lofo_mae_by_family.png")
    if os.path.exists(f3_path):
        img3 = mpimg.imread(f3_path)
        ax_sub = fig.add_axes([0.10, 0.082, 0.80, 0.335])
        ax_sub.imshow(img3)
        ax_sub.axis("off")
    ax.text(0.50, 0.060, r"Figure 3: Random Forest Out-of-Distribution Error and Inter-Tree Uncertainty ($\hat{\sigma}$) by Held-Out Family", fontsize=8.0, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "9. Forensic Failure Mode Analysis & Table 4", 5)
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

    ax.text(0.05, 0.942, r"10. FEATURE ABLATION: 13-FEATURE BASELINE VS. 15-FEATURE DOMAIN MODEL", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    p10_lines = (
        r"Table 5 presents the head-to-head per-family LOFO ablation comparing the baseline 13-feature model ($\mathcal{F}_{\mathrm{base}}$)" "\n"
        r"against the domain-extended 15-feature model ($\mathcal{F}_{\mathrm{ext}} = \mathcal{F}_{\mathrm{base}} \cup \{\kappa_{\mathrm{avg}}, \kappa_{\mathrm{max}}\}$). Absolute differences are reported in percentage points (pp)."
    )
    ax.text(0.05, 0.920, p10_lines, fontsize=7.2, color="#2d3748", linespacing=1.16, va="top")

    t5_title = r"Table 5: Per-Family LOFO Ablation: Baseline $\mathcal{F}_{\mathrm{base}}$ (13) vs. Extended $\mathcal{F}_{\mathrm{ext}}$ (15) for Random Forest"
    ax.text(0.05, 0.885, t5_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    data_t5 = [
        ["small_capacity", "49.3169%", "34.8154%", "+14.5015 pp", "-29.40%"],
        ["greedy_trap", "47.9918%", "43.1477%", "+4.8441 pp", "-10.10%"],
        ["multiple_optima", "15.3224%", "15.1084%", "+0.2140 pp", "-1.40%"],
        ["large_capacity", "0.2756%", "0.2028%", "+0.0728 pp", "-26.43%"],
        ["inverse_strongly_corr", "2.1602%", "2.0937%", "+0.0665 pp", "-3.08%"],
        ["uncorrelated", "0.2712%", "0.2587%", "+0.0125 pp", "-4.61%"],
        ["almost_equal_weights", "0.2130%", "0.2190%", "-0.0060 pp", "+2.82%"],
        ["strongly_correlated", "0.9981%", "1.0048%", "-0.0067 pp", "+0.67%"],
        ["weakly_correlated", "1.6784%", "1.6961%", "-0.0177 pp", "+1.05%"],
        ["subset_sum", "1.6434%", "1.7175%", "-0.0741 pp", "+4.51%"],
        ["Pooled Benchmark", "11.9871%", "10.0274%", "+1.9597 pp", "-16.35%"]
    ]
    col_t5 = ["Held-Out Family", "Baseline MAE (%)", "Extended MAE (%)", "Absolute Diff. (pp)", "Relative Change (%)"]
    col_w_t5 = [0.28, 0.18, 0.18, 0.18, 0.18]
    tab5 = ax.table(cellText=data_t5, colLabels=col_t5, colWidths=col_w_t5, loc="upper left", bbox=[0.05, 0.686, 0.90, 0.170])
    tab5.auto_set_font_size(False)
    tab5.set_fontsize(7.0)
    for k, cell in tab5.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold", fontsize=7.2)
            cell.set_height(cell.get_height() * 1.35)
        elif k[0] == 11:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
        if k[1] == 0:
            cell.set_text_props(ha="left")
        else:
            cell.set_text_props(ha="center")

    ax.text(0.05, 0.672, r"10.1 Exact Family-Level Statistical Hypothesis Testing (N = 10 Fixed Designed Families)", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")
    wilc_lines = (
        r"Evaluating paired family differences via the exact two-sided Wilcoxon signed-rank test yields $W = 17.0$, $p = 0.3223$, and rank-biserial" "\n"
        r"correlation $r_{\mathrm{rb}} = +0.3818$ (median paired diff = $+0.0331$ pp). Domain features achieve substantial family-specific improvements: an" "\n"
        r"absolute reduction of 14.50 pp (-29.40% relative) on small_capacity and 4.84 pp (-10.10% relative) on greedy_trap."
    )
    ax.text(0.05, 0.655, wilc_lines, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    ax.text(0.05, 0.612, "11. UNCERTAINTY ESTIMATION & CALIBRATION DEFICIT (LOFO)", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    p11_lines = (
        r"Table 6 evaluates the empirical calibration of Random Forest inter-tree dispersion $\hat{\sigma}$ as an out-of-distribution uncertainty estimator." "\n"
        r"While empirical dispersion exhibits severe underconfidence (global 95% interval coverage is 62.41%, a 32.59 pp deficit), it serves as a highly" "\n"
        r"effective relative ranking signal for error-risk screening ($\mathrm{ROC}\text{-}\mathrm{AUC} = 0.9474$ on $\mathcal{F}_{\mathrm{ext}}$, outperforming $\mathcal{F}_{\mathrm{base}}$ at 0.6685)."
    )
    ax.text(0.05, 0.593, p11_lines, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    t6_title = r"Table 6: Empirical Calibration of Inter-Tree Dispersion $\hat{\sigma}$ on Deployed $\mathcal{F}_{\mathrm{ext}}$ Under LOFO Evaluation"
    ax.text(0.05, 0.552, t6_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    data_t6 = [
        ["almost_equal_weights", "0.22%", "0.29%", "49.88%", "45.12 pp", "0.9463", "0.9463"],
        ["greedy_trap", "43.15%", "4.80%", "0.00%", "95.00 pp", "\u2014*", "\u2014*"],
        ["inverse_strongly_corr", "2.09%", "1.29%", "76.88%", "18.12 pp", "0.9891", "0.9891"],
        ["large_capacity", "0.20%", "0.30%", "89.19%", "5.81 pp", "0.9923", "0.9923"],
        ["multiple_optima", "15.11%", "8.23%", "82.62%", "12.38 pp", "0.8151", "0.8151"],
        ["small_capacity", "34.82%", "20.37%", "86.44%", "8.56 pp", "\u2014*", "\u2014*"],
        ["strongly_correlated", "1.00%", "1.26%", "99.19%", "-4.19 pp", "0.9591", "0.9591"],
        ["subset_sum", "1.72%", "0.59%", "18.44%", "76.56 pp", "0.9432", "0.9432"],
        ["uncorrelated", "0.29%", "0.35%", "72.38%", "22.62 pp", "0.9677", "0.9677"],
        ["weakly_correlated", "1.68%", "1.13%", "49.12%", "45.88 pp", "0.9891", "0.9891"],
        ["Global Benchmark", "10.03%", "3.86%", "62.41%", "32.59 pp", "0.9474", "0.9474"]
    ]
    col_t6 = [
        "Hardness\nFamily",
        "Mean\nResidual (%)",
        r"Mean Std\n($\hat{\sigma}$) (%)",
        "Nominal 95%\nCoverage (%)",
        "Coverage\nDeficit (pp)",
        r"Safety\nROC-AUC ($>2\%$)",
        "Diagnostic\nROC-AUC"
    ]
    col_w_t6 = [0.20, 0.11, 0.12, 0.13, 0.12, 0.16, 0.16]
    tab6 = ax.table(cellText=data_t6, colLabels=col_t6, colWidths=col_w_t6, loc="upper left", bbox=[0.05, 0.356, 0.90, 0.176])
    tab6.auto_set_font_size(False)
    tab6.set_fontsize(7.0)
    for k, cell in tab6.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold", fontsize=6.5)
            cell.set_height(cell.get_height() * 2.0)
        elif k[0] == 11:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
        if k[1] == 0:
            cell.set_text_props(ha="left")
        else:
            cell.set_text_props(ha="center")

    note_t6_lines = (
        r"*Note: Empirical calibration under 10-fold LOFO cross-validation (N=1,600 per family, N=16,000 total). Coverage reflects proportion of" "\n"
        r"held-out instances within $[\hat{\mu} - 2\hat{\sigma}, \hat{\mu} + 2\hat{\sigma}]$. Coverage deficit measures departure from nominal 95% coverage."
    )
    ax.text(0.05, 0.344, note_t6_lines, fontsize=6.5, style="italic", color="#742a2a", linespacing=1.12, va="top")

    f4_path = os.path.join(FIG_DIR, "fig4_uncertainty_vs_residuals.png")
    if not os.path.exists(f4_path):
        f4_path = os.path.join(WORKSPACE_ROOT, "figures", "fig4_uncertainty_vs_residuals.png")
    if os.path.exists(f4_path):
        img4 = mpimg.imread(f4_path)
        ax_sub = fig.add_axes([0.14, 0.095, 0.72, 0.215])
        ax_sub.imshow(img4)
        ax_sub.axis("off")
    ax.text(0.50, 0.073, r"Figure 4: Inter-Tree Dispersion Disagreement Proxy vs. Out-of-Distribution Absolute Residuals (LOFO Random Forest)", fontsize=7.8, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "10. Feature Ablation & 11. Uncertainty Calibration", 6)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_6.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 7: Reliability Policy, Algorithm 1 Box, Section 12.3
# -------------------------------------------------------------
def render_page_7(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    ax.text(0.05, 0.925, "12. PROPOSED RELIABILITY-AWARE ALGORITHM-SELECTION POLICY", fontsize=11.0, fontweight="bold", color="#0f2942", va="top")
    p12_p1 = r"12.1 Deployment Configuration: The operational policy deploys Random Forest on the 15-feature space ($\mathcal{F}_{\mathrm{ext}}$). Augmenting baseline moments with capacity bottleneck ratios ($\kappa_{\mathrm{avg}}, \kappa_{\mathrm{max}}$) slashes out-of-distribution MAE by 14.50 pp on small_capacity and 4.84 pp on greedy_trap. Online extraction requires strictly $\mathcal{O}(n)$ streaming time (65.1 microsec) with no target or solver leakage."
    p12_p2 = r"12.2 Three-Tier Mathematical Decision Logic: Let the operational tolerance be $\tau$ (e.g., $1.0\%$). Given training set $\mathcal{D}_{\mathrm{train}}$, we define the coordinate-wise training bounding box $[L_j, U_j]$, where $L_j = \min_{i \in \mathcal{D}_{\mathrm{train}}} x_{i,j}$ and $U_j = \max_{i \in \mathcal{D}_{\mathrm{train}}} x_{i,j}$. The feature-range outlier check flags instances outside $[L_j, U_j]$ (this is an axis-aligned bounding box over the 15 pre-run features). The dispersion gate compares $\hat{\sigma}$ against uncertainty threshold $\theta_{\sigma}$. The primary gate tests point prediction $\hat{y}$ against gap tolerance $\tau$."

    p12_wrapped = "\n\n".join([
        wrap_math_text(p12_p1, width=115),
        wrap_math_text(p12_p2, width=115)
    ])
    ax.text(0.05, 0.905, p12_wrapped, fontsize=7.8, color="#2d3748", linespacing=1.18, va="top")

    # Algorithm 1 Card
    box_alg = plt.Rectangle((0.05, 0.285), 0.895, 0.460, fill=True, color="#f8fafc", ec="#4a5568", lw=1.0)
    ax.add_patch(box_alg)
    ax.text(0.07, 0.730, "Algorithm 1: Reliability-Aware Knapsack Algorithm Selection Policy", fontsize=8.5, fontweight="bold", color="#0f2942", va="top")

    alg_code = (
        r"Input:  Unsolved 0/1 Knapsack instance $I = \langle n, C, \mathbf{w}, \mathbf{p} \rangle$" "\n"
        r"        Acceptable suboptimality tolerance $\tau$ (default: $1.0\%$)" "\n"
        r"        Uncertainty dispersion threshold $\theta_{\sigma}$ (default: $2.0\%$)" "\n"
        r"        Training coordinate bounds $[L_j, U_j]$ for $j \in \{1, \dots, 15\}$" "\n"
        r"Output: Executed algorithm $\mathcal{A} \in \{\mathrm{Greedy}, \mathrm{Exact}\}$ and resulting profit" "\n\n"
        r"1:  $\mathbf{x} \leftarrow \mathrm{ExtractOnlineFeatures}(I)$            // $\mathcal{O}(n)$ streaming, 15 features, 65.1 $\mu\mathrm{s}$" "\n"
        r"2:  // TIER 1: Feature-Range Outlier Detection" "\n"
        r"3:  for $j = 1$ to $15$ do" "\n"
        r"4:      if $x_j < L_j \text{ or } x_j > U_j$ then" "\n"
        r"5:          return $\mathrm{Exact}(I)$                  // Safety fallback: Unseen feature domain" "\n"
        r"6:      end if" "\n"
        r"7:  end for" "\n\n"
        r"8:  // TIER 2: Empirical Uncertainty Screening" "\n"
        r"9:  $(\hat{y}, \hat{\sigma}) \leftarrow \mathrm{PredictWithDispersion}(\mathbf{x})$   // $M=100$ tree ensemble, 9.57 $\mu\mathrm{s}$" "\n"
        r"10: if $\hat{\sigma} > \theta_{\sigma}$ then" "\n"
        r"11:     return $\mathrm{Exact}(I)$                      // Risk fallback: Inter-tree disagreement" "\n"
        r"12: end if" "\n\n"
        r"13: // TIER 3: Point-Gated Heuristic Execution" "\n"
        r"14: if $\hat{y} \leq \tau$ then" "\n"
        r"15:     return $\mathrm{DantzigGreedy}(I)$              // $\mathcal{O}(n \log n)$ fast path (accepted instance)" "\n"
        r"16: else" "\n"
        r"17:     return $\mathrm{Exact}(I)$                      // High predicted suboptimality risk" "\n"
        r"18: end if"
    )
    ax.text(0.07, 0.705, alg_code, fontsize=7.3, fontfamily="monospace", color="#2d3748", linespacing=1.15, va="top")

    ax.text(0.05, 0.260, "12.3 Operational Significance of Domain Bottleneck Features:", fontsize=9.5, fontweight="bold", color="#0f2942", va="top")
    p_op_raw = (
        r"The two domain features ($\kappa_{\mathrm{avg}} = C / \mu_w$ and $\kappa_{\mathrm{max}} = C / w_{\max}$) provide direct physical indicators of capacity scarcity. "
        r"They are extracted directly from pre-run instance descriptors in strictly $\mathcal{O}(n)$ time with zero solver or target leakage, ensuring full "
        r"operational validity in latency-critical production environments."
    )
    ax.text(0.05, 0.240, wrap_math_text(p_op_raw, width=115), fontsize=7.8, color="#2d3748", linespacing=1.18, va="top")

    add_header_footer(ax, "12. Reliability-Aware Selection Policy & Algorithm 1", 7)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_7.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 8: Runtime Table, Table 8, Figure 5
# -------------------------------------------------------------
def render_page_8(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    ax.text(0.05, 0.940, "13. COMPUTATIONAL COMPLEXITY & RUNTIME MICROBENCHMARKS", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    p13_raw = (
        "All components were profiled on identical hardware (Intel Core i7-12700H, 32GB RAM). Rigorous accounting distinguishes offline\n"
        "model training from online inference. Table 7 demonstrates that the online ML selection overhead is negligible."
    )
    ax.text(0.05, 0.918, p13_raw, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    t7_title = "Table 7: Component-Level Execution Time Microbenchmarks Across 16,000 Benchmark Instances"
    ax.text(0.05, 0.882, t7_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    data_t7 = [
        ["Online Feature Extraction (15 Features)", r"$\mathcal{O}(n)$", "65.10 microsec", "+/- 4.20 microsec", "[64.84, 65.36] microsec"],
        ["Outlier Detection (15-D Bounding Box)", r"$\mathcal{O}(1)$", "0.01 microsec", "+/- 0.002 microsec", "[0.010, 0.010] microsec"],
        ["Random Forest Inference (M=100 Trees)", r"$\mathcal{O}(M \cdot d)$", "9.57 microsec", "+/- 0.85 microsec", "[9.52, 9.62] microsec"],
        ["Total Online Selection Pipeline Overhead", r"$\mathcal{O}(n)$", "74.67 microsec", "+/- 4.80 microsec", "[74.37, 74.97] microsec"],
        ["Dantzig Heuristic Execution", r"$\mathcal{O}(n \log n)$", "2.63 ms", "+/- 0.41 ms", "[2.60, 2.66] ms"],
        ["Exact Optimization Backend (DP / CPLEX)", "NP-hard", "219.04 ms", "+/- 84.12 ms", "[213.83, 224.25] ms"]
    ]
    col_t7 = ["Operational Component", "Complexity", "Mean Runtime", r"$\mathrm{Std\ Dev}$", r"$95\%$ Confidence Interval"]
    col_w_t7 = [0.35, 0.13, 0.16, 0.16, 0.20]
    tab7 = ax.table(cellText=data_t7, colLabels=col_t7, colWidths=col_w_t7, loc="upper left", bbox=[0.05, 0.748, 0.90, 0.108])
    tab7.auto_set_font_size(False)
    tab7.set_fontsize(7.0)
    for k, cell in tab7.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold", fontsize=7.2)
            cell.set_height(cell.get_height() * 1.35)
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")

    ax.text(0.05, 0.730, "14. COMPARATIVE EVALUATION OF OPERATIONAL POLICIES", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    p14_raw = (
        r"Table 8 presents the end-to-end operational performance of the deployed reliability-aware selection policy against standard baselines." "\n"
        r"At tolerance $\tau = 1.0\%$, Reliability-Gated selection slashes realized suboptimality to 0.0370% while saving 92.21% of wall-clock time" "\n"
        r"(275.13 s total online runtime, representing a 12.84x speedup over exact solving)."
    )
    ax.text(0.05, 0.710, p14_raw, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    t8_title = r"Table 8: Operational Performance of Selection Policies Across All 16,000 Instances Under LOFO ($\tau = 1.0\%$)"
    ax.text(0.05, 0.665, t8_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    data_t8 = [
        ["Always Exact (DP / CPLEX)", "0.0000%", "0.00%*", "0 (0.00%)", "100.00%", "3,531.90 s", "0.00%", "1.00x", "0.3239"],
        ["Always Greedy (Density)", "5.4615%", "48.80%", "3,092 (19.32%)", "0.00%", "0.75 s", "99.98%", "4,709x", "0.0000"],
        ["Tri-Heuristic Portfolio", "0.2368%", "15.64%*", "901 (5.63%)", "0.00%", "1.60 s", "99.95%", "2,207x", "\u2014"],
        ["13-Feat Naive Gated", "0.1162%", "49.80%", "1,353 (8.46%)", "41.48%", "254.17 s", "92.80%", "13.90x", "0.5362"],
        ["15-Feat Naive Gated", "0.0883%", "49.80%", "484 (3.02%)", "41.51%", "250.02 s", "92.92%", "14.13x", "0.5362"],
        ["13-Feat Reliability", "0.0463%", "26.15%", "192 (1.20%)", "50.91%", "279.31 s", "92.09%", "12.65x", "0.5161"],
        ["Deployed 15-Feat Rel.", "0.0370%", "5.84%*", "133 (0.83%)", "51.05%", "275.13 s", "92.21%", "12.84x", "0.5256*"]
    ]
    col_t8 = [
        "Operational\nPolicy",
        "Realized\nGap (%)",
        "Max\nRegret (%)",
        "Tolerance\nViolations",
        "Escalated\nRate (%)",
        "Total\nTime (s)",
        "Time\nSaved (%)",
        "Speedup\nFactor",
        r"Routing\n$F_1$ Score"
    ]
    col_w_t8 = [0.22, 0.095, 0.095, 0.135, 0.095, 0.095, 0.090, 0.085, 0.090]
    tab8 = ax.table(cellText=data_t8, colLabels=col_t8, colWidths=col_w_t8, loc="upper left", bbox=[0.05, 0.495, 0.90, 0.148])
    tab8.auto_set_font_size(False)
    tab8.set_fontsize(7.0)
    for k, cell in tab8.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold", fontsize=6.5)
            cell.set_height(cell.get_height() * 2.0)
        elif k[0] == 7:
            cell.set_facecolor("#e6fffa")
            cell.set_text_props(weight="bold")
        elif k[0] % 2 == 0:
            cell.set_facecolor("#f8fafc")
        if k[1] == 0:
            cell.set_text_props(ha="left")
        else:
            cell.set_text_props(ha="center")

    p8_n1 = r"Max Regret & Benchmark Conventions: Max Regret measures maximum suboptimality specifically among un-escalated instances accepted by the heuristic. For the Always Exact policy, Max Regret is defined as zero because no instances are accepted without exact optimization. For the Tri-Heuristic Portfolio, maximum observed regret is 15.64% (on instance KB000888, small_capacity). For the Reliability-Gated policy at $\tau = 1.0\%$, maximum un-escalated regret is 5.84% (instance KB002585, almost_equal_weights; realized regret 4.84%). Violations counts un-escalated instances exceeding $\tau = 1.0\%$ (133 / 16,000 = 0.83%)."
    p8_n2 = "Runtime Accounting: Deployed runtime of 275.13 s comprises 273.57 s exact solver execution (8,168 escalated instances) + 1.19 s online feature extraction and inference across all 16,000 instances + 0.37 s accepted heuristic execution (7,832 instances)."
    p8_n3 = r"Routing $F_1$ Score: Evaluates binary escalation decision quality in detecting instances with suboptimality exceeding tolerance $\tau = 1.0\%$ (safety recall = 95.70%, intercepting 2,959 of 3,092 violations). Boldface indicates primary deployed configuration."

    note_wrapped = "\n\n".join([
        wrap_math_text(p8_n1, width=115),
        wrap_math_text(p8_n2, width=115),
        wrap_math_text(p8_n3, width=115)
    ])
    ax.text(0.05, 0.478, note_wrapped, fontsize=6.8, style="italic", color="#742a2a", linespacing=1.16, va="top")

    f5_path = os.path.join(FIG_DIR, "fig5_decision_support_tradeoff.png")
    if not os.path.exists(f5_path):
        f5_path = os.path.join(WORKSPACE_ROOT, "figures", "fig5_decision_support_tradeoff.png")
    if os.path.exists(f5_path):
        img5 = mpimg.imread(f5_path)
        ax_sub = fig.add_axes([0.14, 0.082, 0.72, 0.235])
        ax_sub.imshow(img5)
        ax_sub.axis("off")
    ax.text(0.50, 0.060, "Figure 5: Realized Suboptimality vs. Exact Solver Invocation Rate Across Evaluated Selection Policies", fontsize=8.0, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "13. Runtime Analysis & 14. Operational Performance", 8)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_8.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 9: Confusion Matrix Table 9, Tri-Heuristic Portfolio, Figure 6
# -------------------------------------------------------------
def render_page_9(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    ax.text(0.05, 0.940, r"14.1 ROUTING $F_1$: FORMULATION AND CONFUSION MATRIX ANALYSIS", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")
    
    p1_lines = (
        r"Algorithm selection is formalized as a binary safety classification problem over all 16,000 instances to identify" "\n"
        r"cases where greedy execution would violate tolerance $\tau$ ($\Delta(I) > \tau$ at $\tau = 1.0\%$):" "\n"
        r"• Positive Class ($y = 1$): Requires exact escalation ($\Delta(I) > 1.0\%$, 3,092 instances, 19.32% of benchmark)." "\n"
        r"• Negative Class ($y = 0$): Greedy heuristic is acceptable ($\Delta(I) \leq 1.0\%$, 12,908 instances, 80.68% of benchmark)." "\n"
        r"• Routing Precision = $\mathrm{TP}/(\mathrm{TP}+\mathrm{FP})$;  Routing Recall = $\mathrm{TP}/(\mathrm{TP}+\mathrm{FN})$;  Routing $F_1 = 2 \cdot (\mathrm{Prec} \cdot \mathrm{Rec})/(\mathrm{Prec} + \mathrm{Rec})$."
    )
    ax.text(0.05, 0.918, p1_lines, fontsize=6.8, color="#2d3748", linespacing=1.16, va="top")

    cm_title = r"Table 9: Empirical Confusion Matrix for Deployed Reliability Policy ($\tau = 1.0\%$, $N = 16{,}000$ Instances)"
    ax.text(0.05, 0.852, cm_title, fontsize=8.0, fontweight="bold", color="#0f2942", va="top")

    col_labels = [
        "Ground Truth Condition",
        "Predicted Escalation (Exact)",
        "Predicted Delegation (Heuristic)",
        "Total Ground Truth"
    ]
    data_cm = [
        [
            r"Actual Violation" "\n" r"($\Delta > 1.0\%$)",
            "True Positive (TP): 2,959\n(95.70% Safety Recall; Intercepted)",
            "False Negative (FN): 133\n(0.83% of Benchmark; Escapes)",
            "3,092\n(19.32%)"
        ],
        [
            r"Actual Acceptable" "\n" r"($\Delta \leq 1.0\%$)",
            "False Positive (FP): 5,209\n(Conservative Exact Escalations)",
            "True Negative (TN): 7,699\n(Safely Delegated to Greedy)",
            "12,908\n(80.68%)"
        ],
        [
            "Total Predicted",
            "8,168 (51.05% Escalated)",
            "7,832 (48.95% Delegated)",
            r"$N = 16{,}000$" "\n" r"(100.0%)"
        ]
    ]
    col_w_cm = [0.22, 0.30, 0.30, 0.18]
    tab_cm = ax.table(cellText=data_cm, colLabels=col_labels, colWidths=col_w_cm, loc="upper left", bbox=[0.05, 0.700, 0.90, 0.114])
    tab_cm.auto_set_font_size(False)
    tab_cm.set_fontsize(6.8)
    for k, cell in tab_cm.get_celld().items():
        cell.set_edgecolor("#cbd5e0")
        if k[0] == 0:
            cell.set_facecolor("#1a365d")
            cell.set_text_props(color="#ffffff", weight="bold", fontsize=7.0)
            cell.set_height(cell.get_height() * 1.30)
        elif k[0] == 3 or k[1] == 3:
            cell.set_facecolor("#edf2f7")
            cell.set_text_props(weight="bold")
        elif k[1] == 0:
            cell.set_facecolor("#f8fafc")
            cell.set_text_props(weight="bold", ha="left")
        elif k == (1, 1) or k == (2, 2):
            cell.set_facecolor("#e6fffa")
            cell.set_text_props(ha="center")
        elif k == (1, 2):
            cell.set_facecolor("#fff5f5")
            cell.set_text_props(ha="center", color="#9b2c2c")
        elif k == (2, 1):
            cell.set_facecolor("#f8fafc")
            cell.set_text_props(ha="center")

    p2_comp = (
        r"Comparative Baseline Evaluation:" "\n"
        r"• Deployed 15-Feature Policy ($\mathcal{F}_{\mathrm{ext}}$): Safety Recall = 95.70%, Precision = 36.23%, Safety $F_1 = 0.5256$ (Diagnostic $F_1 = 0.6798$)." "\n"
        r"• Baseline 13-Feature Policy ($\mathcal{F}_{\mathrm{base}}$): Safety Recall = 93.79%, Safety $F_1 = 0.5161$ (192 escapes, 1.20% violations). The 15-feature" "\n"
        r"  domain model achieves a 30.73% reduction in un-escalated escapes (from 192 down to 133)." "\n"
        r"• Naive Point Gating: Incurs 484 escapes (3.02%) on $\mathcal{F}_{\mathrm{ext}}$ and 1,353 escapes (8.46%) on $\mathcal{F}_{\mathrm{base}}$ due to lack of dispersion gating." "\n"
        r"• Standalone Baselines: Always Exact achieves $\mathrm{Recall} = 100.0\%$, $F_1 = 0.3239$; Always Greedy achieves $F_1 = 0.0000$."
    )
    ax.text(0.05, 0.684, p2_comp, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    ax.text(0.05, 0.590, "15. THE TRI-HEURISTIC PORTFOLIO: EMPIRICAL PERFORMANCE & EXPLICIT LIMITATIONS", fontsize=10.0, fontweight="bold", color="#0f2942", va="top")

    p3 = (
        r"15.1 Formulation and Empirical Results: For zero-exact-solver environments, we evaluate an $\mathcal{O}(n \log n)$ portfolio selecting" "\n"
        r"$z_{\mathrm{port}}(I) = \max\{ z_{\mathrm{density}}(I), z_{\mathrm{profit}}(I), z_{\mathrm{weight}}(I) \}$, combining Dantzig density greedy, profit-ordered greedy, and weight-ordered" "\n"
        r"greedy. On greedy_trap, profit ordering captures the massive item, reducing suboptimality from 49.72% down to exactly 0.0000%." "\n"
        r"Across all 16,000 benchmark instances, portfolio gap averages 0.2368% (median 0.0000%, 75th percentile 0.0163%) in 1.60 s total runtime" "\n"
        r"(2,207x speedup over exact solving) with zero exact solver invocations."
    )
    ax.text(0.05, 0.570, p3, fontsize=6.8, color="#2d3748", linespacing=1.14, va="top")

    box_lim = plt.Rectangle((0.05, 0.435), 0.90, 0.078, fill=True, color="#fff5f5", ec="#e53e3e", lw=1.0)
    ax.add_patch(box_lim)
    ax.text(0.07, 0.502, "15.2 Explicit Scientific Limitations of the Tri-Heuristic Portfolio", fontsize=7.8, fontweight="bold", color="#9b2c2c", va="top")
    p_lim = (
        r"While profit ordering guarantees a theoretical 2-approximation ($\mathrm{gap} \leq 50\%$), the portfolio has no universal worst-case guarantee" "\n"
        r"bounding suboptimality below 16.64% on arbitrary packing structures. On subset_sum, discrete packing slack leaves an average gap" "\n"
        r"of 0.16% (maximum 11.64%). Across the full benchmark, the maximum observed portfolio gap is 16.64% (on small_capacity, instance KB000888)." "\n"
        r"In total, 5.63% of instances (901 / 16,000) exceed a $\tau = 1.0\%$ tolerance threshold, confirming exact escalation remains vital for strict bounds."
    )
    ax.text(0.07, 0.485, p_lim, fontsize=6.5, style="italic", color="#742a2a", linespacing=1.12, va="top")

    f6_path = os.path.join(FIG_DIR, "fig6_portfolio_vs_single_greedy.png")
    if not os.path.exists(f6_path):
        f6_path = os.path.join(WORKSPACE_ROOT, "figures", "fig6_portfolio_vs_single_greedy.png")
    if os.path.exists(f6_path):
        img6 = mpimg.imread(f6_path)
        ax_sub = fig.add_axes([0.15, 0.082, 0.70, 0.330])
        ax_sub.imshow(img6)
        ax_sub.axis("off")
    ax.text(0.50, 0.060, "Figure 6: Single Dantzig Greedy vs. Tri-Heuristic Portfolio Optimality Gaps Across All 10 Benchmark Families", fontsize=7.8, color="#4a5568", ha="center", va="top")

    add_header_footer(ax, "14.1 Routing F1 & 15. Tri-Heuristic Portfolio", 9)
    if save_img:
        fig.savefig(os.path.join(QC_DIR, "page_9.png"), dpi=300)
    if pdf:
        pdf.savefig(fig)
    plt.close(fig)

# -------------------------------------------------------------
# PAGE 10: Discussion, Conclusion, References
# -------------------------------------------------------------
def render_page_10(pdf=None, save_img=True):
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")

    ax.text(0.05, 0.940, "16. DISCUSSION & OPERATIONAL RECOMMENDATIONS", fontsize=10.5, fontweight="bold", color="#0f2942", va="top")
    disc_p1 = r"1. The In-Distribution Illusion: High cross-validation predictive performance on random 80/20 splits ($R^2 = 0.989$) creates a false illusion of safety. Random splits interpolate across known family clusters. In open production systems, distribution shifts across combinatorial problem structures lead to negative out-of-fold explained variance (pooled $R^2 = -1.42$)."
    disc_p2 = r"2. Empirical Uncertainty-Based Risk Screening: Standalone point predictions must be supplemented by uncertainty-based risk screening when deploying algorithm selectors under structural distribution shift. While inter-tree dispersion $\hat{\sigma}$ exhibits an empirical coverage deficit (62.41% on $\mathcal{F}_{\mathrm{ext}}$ vs. 55.39% on $\mathcal{F}_{\mathrm{base}}$, deficits of 32.59 pp and 39.61 pp below nominal 95%), it provides an effective relative risk filter ($\mathrm{ROC}\text{-}\mathrm{AUC} = 0.9474$ on $\mathcal{F}_{\mathrm{ext}}$, 0.6685 on $\mathcal{F}_{\mathrm{base}}$) that mitigates catastrophic regret by escalating uncertain instances. Dispersion signals relative risk but provides no theoretical coverage guarantee."
    disc_p3 = r"3. Algorithmic Diversity vs. Supervised Tuning: Combining complementary polynomial-time greedy heuristics provides immediate empirical immunity against adversarial single-item density traps ($0.00\%$ gap on greedy\_trap), where supervised regressors collapse completely. However, packing slacks on subset_sum leave non-zero regret (up to 11.64%), while the maximum observed portfolio gap across the full benchmark is 16.64% on small_capacity, confirming that heuristic diversification cannot substitute for exact escalation."

    disc_wrapped = "\n\n".join([
        wrap_math_text(disc_p1, width=115),
        wrap_math_text(disc_p2, width=115),
        wrap_math_text(disc_p3, width=115)
    ])
    ax.text(0.05, 0.918, disc_wrapped, fontsize=7.2, color="#2d3748", linespacing=1.15, va="top")

    ax.text(0.05, 0.728, "17. CONCLUSION & FUTURE WORK", fontsize=10.5, fontweight="bold", color="#0f2942", va="top")
    conc_raw = (
        r"In this paper, we audited and extended an empirical study on predicting greedy algorithm optimality gaps in the 0/1 Knapsack Problem "
        r"across unseen instance families using the computationally verified 16,000-instance Zenodo benchmark. We demonstrated that standard supervised "
        r"regressors suffer severe out-of-distribution failure under family shift. To overcome this limitation, we formulated and validated a "
        r"reliability-aware algorithm selection policy that slashes realized suboptimality to 0.0370% and tolerance violations to 0.83% "
        r"(133 / 16,000 instances) while achieving a 92.21% net wall-clock time reduction (12.84x speedup, 275.13s runtime) on the benchmark. "
        r"Concurrently, an $\mathcal{O}(n \log n)$ tri-heuristic portfolio achieves an average suboptimality gap of 0.2368% with zero exact-solver invocations. "
        r"Future research will investigate conformalized selection procedures with theoretical finite-sample coverage guarantees under distribution shift."
    )
    ax.text(0.05, 0.707, wrap_math_text(conc_raw, width=115), fontsize=7.2, color="#2d3748", linespacing=1.15, va="top")

    # PROPER REFERENCES WITH EXACT HANGING INDENTATION
    ax.text(0.05, 0.602, "REFERENCES", fontsize=10.5, fontweight="bold", color="#0f2942", va="top")
    raw_refs = [
        (1, "Bengio, Y., Lodi, A., & Prouvost, A. (2021). Machine learning for combinatorial optimization: A methodological tour d'horizon. European Journal of Operational Research, 290(2), 405-421. https://doi.org/10.1016/j.ejor.2020.07.063"),
        (2, "Bischl, B., Kerschke, P., Kotthoff, L., Lindauer, M., Malitsky, Y., Frechette, A., Hoos, H., Hutter, F., Leyton-Brown, K., Tierney, K., & Vanschoren, J. (2016). ASlib: A benchmark library for algorithm selection. Artificial Intelligence, 237, 41-58."),
        (3, "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32. https://doi.org/10.1023/A:1010933404324"),
        (4, "Cappart, Q., Chetelat, D., Khalil, E., Lodi, A., Morris, C., & Velickovic, P. (2023). Combinatorial optimization and reasoning with graph neural networks. Journal of Machine Learning Research, 24(130), 1-61."),
        (5, "Dantzig, G. B. (1957). Discrete-variable extremum problems. Operations Research, 5(2), 266-288. https://doi.org/10.1287/opre.5.2.266"),
        (6, "Gomes, C. P., & Selman, B. (2001). Algorithm portfolios. Artificial Intelligence, 126(1-2), 43-62. https://doi.org/10.1016/S0004-3702(00)00081-3"),
        (7, "Huberman, B. A., Lukose, R. M., & Hogg, T. (1997). An economics approach to hard computational problems. Science, 275(5296), 51-54."),
        (8, "Kellerer, H., Pferschy, U., & Pisinger, D. (2004). Knapsack Problems. Springer, Berlin, Germany. https://doi.org/10.1007/978-3-540-24777-7"),
        (9, "Kotthoff, L. (2014). Algorithm selection for combinatorial search problems: A survey. AI Magazine, 35(3), 48-60."),
        (10, "Martello, S., & Toth, P. (1990). Knapsack Problems: Algorithms and Computer Implementations. John Wiley & Sons, Chichester, UK."),
        (11, "Pisinger, D. (2005). Where are the hard knapsack problems? Computers & Operations Research, 32(9), 2271-2284."),
        (12, "Rice, J. R. (1976). The algorithm selection problem. Advances in Computers, 15, 65-118. https://doi.org/10.1016/S0065-2458(08)60520-3"),
        (13, "Smith-Miles, K., & Bowly, S. (2021). Revisiting 'where are the hard knapsack problems?' via instance space analysis. Computers & Operations Research, 128, 105184. https://doi.org/10.1016/j.cor.2020.105184"),
        (14, "Williams, A. (2026). 0/1 Knapsack Benchmark Dataset (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.21976185"),
        (15, "Wolsey, L. A. (1998). Integer Programming. John Wiley & Sons, New York, NY."),
        (16, "Xu, L., Hutter, F., Hoos, H. H., & Leyton-Brown, K. (2008). SATzilla: Portfolio-based algorithm selection for SAT. Journal of Artificial Intelligence Research, 32, 565-606. https://doi.org/10.1613/jair.2490")
    ]
    
    current_y = 0.576
    ref_font = 7.0
    line_h = (ref_font * 1.15) / (72.0 * 11.0) # fraction of page height per line
    
    for num, ref_text in raw_refs:
        tag = f"[{num}]"
        ax.text(0.050, current_y, tag, fontsize=ref_font, fontweight="bold", color="#1a365d", va="top")
        wrapped_lines = textwrap.wrap(ref_text, width=108)
        text_body = "\n".join(wrapped_lines)
        ax.text(0.082, current_y, text_body, fontsize=ref_font, color="#2d3748", linespacing=1.15, va="top")
        current_y -= len(wrapped_lines) * line_h + 0.0050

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
        FINAL_PDF_LEGACY,
        FINAL_PDF_SYMBOLS_ROOT,
        FINAL_PDF_SYMBOLS_SOURCE
    ]
    for dest in other_targets:
        shutil.copyfile(primary, dest)
        print(f"Synchronized {dest} (Size: {os.path.getsize(dest)} bytes)")

if __name__ == "__main__":
    main()
