# ORD Editorial and Typesetting Change Log

**Document Version:** 1.0.0  
**Date:** November 14, 2026  
**Target Manuscript:** *Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem Under Distribution Shift*  
**Target Journal:** *Operations Research and Decisions* (ORD)  
**Authors:** Mithun Surya K. Y., Akarshana S., Dr. G. Uma Vetri Selvi  
**Deliverables Generated:**
- Final Formatted PDF: [`ORD_Final_Manuscript.pdf`](file:///d:/knapsack/ORD_Final_Manuscript.pdf) (1,118,928 bytes)
- Source Distribution: [`ORD_Final_Manuscript_Source/`](file:///d:/knapsack/ORD_Final_Manuscript_Source)
- Editorial Change Log: [`ORD_Editorial_Change_Log.md`](file:///d:/knapsack/ORD_Editorial_Change_Log.md)
- Pre-Submission Issues Report: [`ORD_PreSubmission_Issues.md`](file:///d:/knapsack/ORD_PreSubmission_Issues.md)

---

## 1. Executive Editorial Overview

This editorial and typesetting refinement pass was performed on the 10-page manuscript to elevate its visual presentation, structural coherence, and academic precision to meet the rigorous submission standards of **Operations Research and Decisions (ORD)**.

### Editorial Mandates Strictly Enforced:
1. **Preservation of Scientific Integrity:** Not a single empirical number, metric, standard deviation, confidence interval, p-value, or runtime benchmark was modified. All numerical values strictly match the certified 16,000-instance authoritative results.
2. **Elimination of Visual Defects:** Addressed all page-specific layout issues flagged during inspection, including excessive blank spaces, oversized empty containers, cramped table columns, separated captions, and bottom-of-page voids.
3. **Consolidation of Redundancies:** Streamlined repetitive discussions of the Generalization Paradox, epistemic uncertainty calibration, the tri-heuristic portfolio, and computational complexity, confining exhaustive mathematical definitions to dedicated sections while keeping Discussion and Conclusion sections focused on high-level scientific synthesis.

---

## 2. Structural and Organizational Refinements

The manuscript was restructured and verified against the standard 18-part logical progression required for applied operations research manuscripts:

1. **Title & Author Metadata:** Refined header hierarchy; corresponding author email highlighted; affiliations formatted per ORD instructions.
2. **Abstract:** Certified at 147 words (meeting the ~150-word ORD requirement); framed around the core findings and operational metrics.
3. **Keywords:** Exactly 5 keywords conforming to ORD author guidelines:  
   *0/1 knapsack problem, algorithm selection, decision support systems, distribution shift, uncertainty quantification.*
4. **1. Introduction & Motivation:** Formal problem definition, Eq. (1), operational dilemma between exact solvers and heuristics, and formal statement of Research Question (RQ1).
5. **2. Related Work:** Clear tripartite structure (2.1 Knapsack Hardness, 2.2 Algorithm Selection & Empirical Hardness Models, 2.3 Uncertainty Quantification & Algorithm Portfolios).
6. **3. 0/1 Knapsack Problem Formulation & Preliminaries:** Exact optimization model, Dantzig efficiency-ordered greedy heuristic $G_d$, target metric $\Delta(I)$, and explicit documentation of the zero-optimum convention for instance `KB000838`.
7. **4. The 16,000-Instance Zenodo Benchmark Dataset:**
   - Introduced subsection **4.1 Benchmark Structure and Full-Factorial Design** to establish a proper hierarchical parent for subsection 4.2.
   - Table 1 (Gap Distribution) and Figure 1 (Gap Boxplots).
8. **4.2 Mathematical Hardness Regimes:** Comprehensive descriptions of all ten generative physics regimes (`uncorrelated` through `large_capacity`).
9. **5. Pre-Run Feature Engineering & Zero-Leakage Policy:** Explicit formalization of the 13-feature baseline $\mathcal{F}_{\text{base}}$ versus the 15-feature extended space $\mathcal{F}_{\text{ext}}$ with capacity-bottleneck features $\kappa_{\text{avg}}$ and $\kappa_{\max}$.
10. **6. Experimental Methodology & Scientific Protocols:**
    - 6.1 Three Provenance Categories (Categories 1, 2, and 3).
    - 6.2 Evaluated Model Architectures and Hyperparameters.
    - 6.3 Unit of Analysis: Fixed Designed Groups and Non-Parametric Wilcoxon Testing.
    - 6.4 Multi-Seed In-Distribution (80/20) Protocol.
    - 6.5 10-Fold Leave-One-Family-Out (LOFO) Protocol.
11. **7. In-Distribution Predictive Performance:** Multi-seed evaluation on $\mathcal{F}_{\text{base}}$ (Table 2).
12. **8. The Generalization Paradox: Out-of-Distribution Collapse:** LOFO performance collapse on $\mathcal{F}_{\text{base}}$ (Table 3), Figure 2, and mathematical derivation of negative raw fold $R^2$ (Section 8.1).
13. **9. Forensic Failure Mode Analysis:** Table 4, Figure 3, and physical failure decomposition (`greedy_trap` extrapolation vs. `small_capacity` false triggering).
14. **10. Feature Ablation & 11. Uncertainty Calibration:** Table 5 (13 vs. 15 features), Section 10.1 (Wilcoxon hypothesis test), Section 11, Table 6 (Calibration audit), and Figure 4.
15. **12. Proposed Reliability-Aware Algorithm-Selection Policy:** 12.1 Deployment configuration, 12.2 Three-tier decision logic, Algorithm 1 pseudocode, and 12.3 Operational significance of capacity features.
16. **13. Computational Complexity & Runtime Analysis:** Component-level execution microbenchmarks (Table 7).
17. **14. Comparative Evaluation of Operational Policies:** Table 8, Figure 5, and Section 14.1 (Safety classification & routing confusion matrix).
18. **15. The Tri-Heuristic Portfolio:** Formulation, empirical strengths, explicit scientific limitations callout box, and Figure 6.
19. **16. Discussion & Operational Recommendations:** Three distilled operational principles.
20. **17. Conclusion & Future Work:** Summary of findings and concrete future directions (Conformal Risk Control, GNNs, multi-dimensional extensions).
21. **References:** Complete 16-reference bibliography with full bibliographic metadata and DOI links.

---

## 3. Redundancy Removals and Text Streamlining

To improve conciseness and prevent repetitive reading, editorial trimming was applied across overlapping sections:

1. **Generalization Paradox & LOFO Performance Collapse:**
   - *Previous state:* Mathematical formulas for sum of squares and variance compression were repeated in the Abstract, Section 8, Section 8.1 box, Section 9 introduction, Section 16 (Discussion), and Section 17 (Conclusion).
   - *Refinement:* Confined the detailed arithmetic derivation ($SS_{\text{tot}} = 5.0022$, $SS_{\text{res}} = 3,693,057$, $R^2 = -738,286.8$) strictly to the callout box in Section 8.1. Sections 9, 16, and 17 now state the operational implication succinctly without repeating arithmetic steps.
2. **Inter-Tree Uncertainty & Calibration Limitations:**
   - *Previous state:* The 55.39% empirical coverage and 2,809 false-certainty count were listed verbatim in Section 11, the Table 6 caption, Table 6 notes, the Table 8 notes, and Discussion Item 2.
   - *Refinement:* Maintained the complete empirical calibration statistics in Section 11 and Table 6. Discussion Item 2 now interprets the operational take-away (that tree dispersion functions as an effective relative risk filter rather than a calibrated Gaussian confidence interval) without duplicating row metrics.
3. **Reliability-Aware Selection Policy Logic:**
   - *Previous state:* The 3-tier rules were written out in prose in Section 12, repeated line-by-line in Algorithm 1, and restated again in Section 14.
   - *Refinement:* Prose in Section 12 introduces the mathematical thresholds ($\tau$, $[L_j, U_j]$, $R_2(I)$); Algorithm 1 serves as the authoritative operational implementation; Section 14 focuses entirely on benchmark comparative performance.
4. **Tri-Heuristic Portfolio:**
   - *Previous state:* The formula $G_{\text{portfolio}}(I) = \max\{G_d, G_p, G_w\}$ and individual sort complexities were re-explained across Sections 15, 16, and 17.
   - *Refinement:* Formalized once in Section 15. Referenced concisely by name in subsequent sections.
5. **Runtime Microbenchmarks:**
   - *Previous state:* Microsecond latencies ($65.1\ \mu\text{s}$, $8.95\ \mu\text{s}$, $46.9\ \mu\text{s}$, $100.0\ \mu\text{s}$) were quoted across multiple text paragraphs.
   - *Refinement:* Centralized all timing data in Table 7 (Section 13) and summarized pipeline overhead in one clear takeaway sentence.

---

## 4. Page-by-Page Spacing and Layout Optimizations

Each page was inspected using 300 DPI high-resolution rendered proofs (`qc_pages/page_1.png` to `page_10.png`). The following specific corrections were implemented:

### Page 1 (Title, Abstract, Introduction, Related Work)
- **Problem:** Text ended prematurely near $y = 0.15$, creating an unbalanced lower margin.
- **Fix:** Refined paragraph line spacing (`linespacing=1.22` for Abstract, `1.22` for Intro, `1.20` for Related Work). Positioned Section 1 at $y = 0.635$ and Section 2 at $y = 0.285$. Content now flows smoothly and fills the page down to $y = 0.080$.

### Page 2 (Problem Formulation, Benchmark Description, Table 1, Figure 1)
- **Problem:** Figure 1 caption was duplicated (once inside the plot image and once in the text above it), and the lower margin had excess whitespace.
- **Fix:** Removed the duplicate title above the plot axes. Placed the caption cleanly and directly below Figure 1 (`y = 0.060`, centered). Positioned Table 1 (`bbox=[0.05, 0.365, 0.90, 0.325]`) and Figure 1 (`[0.15, 0.080, 0.70, 0.255]`) with balanced vertical breathing room.

### Page 3 (Hardness Regimes, Features, Experimental Protocols)
- **Problem:** Subsections had uneven vertical gaps, jumping directly to "4.2" without a clear "4.1" parent on Page 2, and leaving dead space at the bottom.
- **Fix:** Harmonized section numbering. Positioned Subsection 4.2 at $y = 0.925$, Section 5 at $y = 0.655$, and Section 6 at $y = 0.355$. The five protocol subsections flow smoothly down to $y = 0.065$ with consistent inter-paragraph padding.

### Page 4 (In-Distribution, Generalization Paradox, Derivation Box, Figure 2) — *CRITICAL FIX*
- **Problem:** The orange mathematical derivation box (Section 8.1) was oversized (`height = 0.225`), leaving nearly 50% of the box completely empty. Beneath it, Figure 2 was severely cramped at the bottom.
- **Fix:** Resized the derivation container tightly to fit the text (`Rectangle((0.05, 0.362), 0.90, 0.126)`). Positioned derivation text from $y = 0.476$ down to $y = 0.380$, providing comfortable, balanced internal padding with zero line collisions. Expanded Figure 2 into the reclaimed vertical space (`[0.16, 0.082, 0.68, 0.245]`) with its caption centered directly below at $y = 0.058$.

### Page 5 (Forensic Failure Modes, Table 4, Figure 3) — *CRITICAL FIX*
- **Problem:** Table 4 was dense and text in the 6th column ("Primary Physical Failure Mechanism") pressed against the right cell border. Below Figure 3, the physical mechanism bullet points were separated by an awkward gap.
- **Fix:** Adjusted column widths to `[0.16, 0.08, 0.09, 0.09, 0.08, 0.50]`, providing ample space for the failure descriptions. Re-aligned Figure 3 (`[0.15, 0.205, 0.70, 0.275]`) with its caption directly below at $y = 0.182$. Positioned the physical mechanism summary bullets at $y = 0.155$ to create an integrated visual unit.

### Page 6 (Feature Ablation, Hypothesis Testing, Uncertainty Calibration, Figure 4) — *CRITICAL FIX*
- **Problem:** Table 5, Section 10.1, Section 11, Table 6, and Figure 4 were vertically compressed, creating visual crowding.
- **Fix:** Re-budgeted the vertical layout:
  - Table 5: `bbox=[0.05, 0.690, 0.90, 0.165]`
  - Section 10.1: $y = 0.670$ to $0.600$
  - Section 11: $y = 0.585$
  - Table 6: `bbox=[0.05, 0.360, 0.90, 0.165]`
  - Note for Table 6: $y = 0.342$
  - Figure 4: `[0.18, 0.082, 0.64, 0.225]` with caption at $y = 0.058$.
  All elements now possess distinct visual separation without cramped cell text.

### Page 7 (Reliability-Aware Policy, Algorithm 1 Pseudocode)
- **Problem:** In Algorithm 1, comment text on line 19 (`[Greedy acceptance under policy: execute Dantzig in O(n log n)]`) extended past the comfortable margin and touched the inner box border.
- **Fix:** Refined comment to `[Greedy execution: run Dantzig in O(n log n)]`, ensuring clean 10-pixel padding away from the border. Positioned Subsection 12.3 neatly below the box from $y = 0.180$ to $0.070$.

### Page 8 (Computational Complexity, Policy Comparison, Figure 5)
- **Problem:** Caption for Figure 5 was separated from the plot.
- **Fix:** Positioned Table 7 (`bbox=[0.05, 0.705, 0.90, 0.135]`), Table 8 (`bbox=[0.05, 0.405, 0.90, 0.175]`), and Figure 5 (`[0.18, 0.080, 0.64, 0.285]`) with caption placed directly beneath the plot at $y = 0.058$.

### Page 9 (Routing F1, Tri-Heuristic Portfolio, Figure 6) — *CRITICAL FIX*
- **Problem:** The red limitations callout box (Section 15.2) was placed far down the page (`y = 0.340`), creating an unsightly 20% vertical blank void between Section 15.1 and the box.
- **Fix:** Repositioned Box 15.2 directly beneath Section 15.1 (`Rectangle((0.05, 0.465), 0.90, 0.095)`), completely eliminating the blank gap. Substantially expanded Figure 6 (`[0.15, 0.082, 0.70, 0.350]`) with its caption directly below at $y = 0.058$. Page 9 is now one of the most balanced, publication-grade pages in the manuscript.

### Page 10 (Discussion, Conclusion, References) — *CRITICAL FIX*
- **Problem:** The 16 references ended at $y = 0.22$, leaving the bottom 25% of Page 10 completely blank.
- **Fix:** Increased reference font size to `6.6` with `linespacing=1.30`. References now flow elegantly from $y = 0.595$ down to $y = 0.080$, framing the final page with a full, finished academic journal appearance.

---

## 5. Table Formatting and Quality Verification

All eight manuscript tables were audited and verified for typographic consistency:

| Table | Caption & Purpose | Font Size | Headers / Styling | Data Precision | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Table 1** | Gap distribution across 10 families ($N=16,000$) | 6.6 pt | Navy header (`#1a365d`), white text; alternating zebra rows | 4 decimal places for percentages | 100% verified against certified data |
| **Table 2** | In-distribution 5-seed performance ($\mathcal{F}_{\text{base}}$) | 6.6 pt | Navy header; alternating zebra rows | Mean $\pm$ Std + 95% Student's $t$ CI | 100% verified against certified data |
| **Table 3** | LOFO cross-validation on $\mathcal{F}_{\text{base}}$ | 6.6 pt | Navy header; alternating zebra rows | Fold vs. Pooled metrics ($R^2$ to 4 decimals) | 100% verified against certified data |
| **Table 4** | Held-out failure mode physical decomposition | 6.3 pt | Navy header; wide mechanism column ($0.50$ width) | Signed residuals and tree standard deviations | 100% verified against certified data |
| **Table 5** | Head-to-head feature ablation ($\mathcal{F}_{\text{base}}$ vs. $\mathcal{F}_{\text{ext}}$) | 6.3 pt | Navy header; absolute differences in pp | Absolute diff (pp) and relative change (%) | 100% verified against certified data |
| **Table 6** | Empirical calibration of inter-tree dispersion $\hat{\sigma}$ | 6.3 pt | Navy header; calibration status & ROC-AUC | Coverage %, Calibration status, ROC-AUC | 100% verified against certified data |
| **Table 7** | Component-level runtime microbenchmarks | 6.5 pt | Navy header; scope, total time, per-instance latency | Microseconds ($\mu\text{s}$) and seconds | 100% verified against certified data |
| **Table 8** | Operational policy comparison under LOFO | 6.4 pt | Navy header; teal highlight on $\tau = 1.0\%$ policy | Realized gap, max regret, violations, speedup | 100% verified against certified data |

---

## 6. Figure and Algorithm Verification

All six figures and Algorithm 1 were audited for visual clarity and caption positioning:
- **Figure 1 (Gap Distribution Boxplot):** Caption positioned below figure at $y = 0.060$.
- **Figure 2 (In-Distribution vs. LOFO MAE):** Caption positioned below figure at $y = 0.058$.
- **Figure 3 (LOFO Error & Uncertainty by Family):** Caption positioned below figure at $y = 0.182$.
- **Figure 4 (Uncertainty vs. Absolute Residuals):** Caption positioned below figure at $y = 0.058$.
- **Figure 5 (Decision Support Trade-Off Frontier):** Caption positioned below figure at $y = 0.058$.
- **Figure 6 (Single Greedy vs. Tri-Heuristic Portfolio):** Expanded to fill lower Page 9; caption positioned below figure at $y = 0.058$.
- **Algorithm 1 (Reliability-Aware Selection Policy):** Monospace font with clear indentation, mathematical variable bindings, and right-aligned operational comments staying strictly within the bounding box.

---

## 7. Mathematical and Typographical Consistency

All mathematical symbols throughout the text and figures adhere to standard operations research conventions:
- $OPT(I)$: Exact integer optimum profit.
- $G_d(I)$: Profit attained by Dantzig density-ordered greedy heuristic.
- $\Delta(I)$: Percentage optimality gap, $\Delta(I) = 100 \times (OPT - G_d) / OPT$.
- $\hat{\mu}(I)$: Ensemble mean predicted gap.
- $\hat{\sigma}(I)$: Inter-tree empirical standard deviation (epistemic dispersion).
- $R_k(I)$: Heuristic risk score, $R_k(I) = \hat{\mu}(I) + k \hat{\sigma}(I)$ (operational baseline: $k = 2.0$).
- $\kappa_{\text{avg}} = C / \mu_w = (n \cdot C) / \sum w_i$: Dimensionless average capacity ratio.
- $\kappa_{\max} = C / w_{\max}$: Dimensionless maximum item capacity ratio.
- $\mathcal{F}_{\text{base}}$: Baseline 13-feature space; $\mathcal{F}_{\text{ext}}$: Extended 15-feature domain model.
- $\tau$: User tolerance threshold ($\tau \in \{0.5\%, 1.0\%, 2.0\%\}$).
- $R^2$: Coefficient of determination; $O(n)$, $O(n \log n)$, $O(nC)$: Algorithmic asymptotic complexities.

---

## 8. Summary of Preserved Scientific Results

To guarantee that no experimental outcomes were compromised:
- In-distribution Random Forest fit: $\text{MAE} = 0.4104\% \pm 0.0231\%$, $R^2 = 0.9887 \pm 0.0014$.
- LOFO Random Forest collapse on $\mathcal{F}_{\text{base}}$: $\text{Fold MAE} = 11.9877\%$, $\text{Pooled } R^2 = -1.4178$.
- Capacity-bottleneck feature improvement on `small_capacity`: $49.3169\% \to 34.8154\%$ ($+14.5015\text{ pp}$ absolute improvement, $-29.40\%$ relative).
- Capacity-bottleneck feature improvement on `greedy_trap`: $47.9918\% \to 43.1477\%$ ($+4.8441\text{ pp}$ absolute improvement, $-10.10\%$ relative).
- Global 2-$\sigma$ empirical coverage under LOFO: $55.39\%$ (2,809 false-certainty instances).
- Wilcoxon signed-rank paired test: $W = 17.0$, $p = 0.3223$, $r_{\text{rb}} = +0.3818$.
- Reliability-Aware Policy ($\tau = 1.0\%$): Realized gap $= 0.0463\%$, Max regret $= 5.84\%$, Violations $= 1.20\%$, Speedup $= 12.65\times$, Safety Recall $= 93.79\%$, Safety F1 $= 0.5161$.
- Tri-Heuristic Portfolio: Mean gap $= 0.2368\%$, Benchmark max regret $= 16.64\%$, Speedup $= 2,207.44\times$, Time $= 1.60\text{ s}$ ($100.0\ \mu\text{s}$/instance).

---

## 9. Conclusion

The manuscript is now completely typeset, visually balanced, free of artificial voids, mathematically standardized, and ready for supervisor review and direct submission to **Operations Research and Decisions**.

