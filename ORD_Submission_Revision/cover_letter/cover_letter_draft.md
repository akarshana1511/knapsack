# Submission Cover Letter

**To:**  
The Editors-in-Chief  
*Operations Research and Decisions* (ORD)  
Faculty of Management / Faculty of Computer Science and Management  
Wrocław University of Science and Technology  
Wrocław, Poland  
E-mail: `ord@pwr.edu.pl`  
Website: `https://ord.pwr.edu.pl/`  

**Date:** November 13, 2026  

**Subject:** Submission of Original Research Article to *Operations Research and Decisions*

**Title:**  
*Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem: Generalization Limits and Robust Decision Support*  
(Originally: *Predicting Greedy-Algorithm Optimality Gaps in 0/1 Knapsack Across Unseen Instance Families: An Empirical Study on the 16,000-Instance Zenodo Benchmark*)

**Authors:**  
1. **Mithun Surya K. Y.** (Corresponding Author)  
   Department of Applied Mathematics and Computational Sciences,  
   PSG College of Technology, Coimbatore, Tamil Nadu, India.  
   Email: `mithunsurya1313@gmail.com`  

2. **Akarshana S.**  
   Department of Applied Mathematics and Computational Sciences,  
   PSG College of Technology, Coimbatore, Tamil Nadu, India.  
   Email: `akarshanasankar@gmail.com`  

3. **Dr. G. Uma Vetri Selvi**  
   Department of Applied Mathematics and Computational Sciences,  
   PSG College of Technology, Coimbatore, Tamil Nadu, India.  

---

Dear Editors-in-Chief and Editorial Board Members,

We are pleased to submit our original research manuscript entitled **"Reliability-Aware Algorithm Selection for the 0/1 Knapsack Problem: Generalization Limits and Robust Decision Support"** for consideration as a regular research article in *Operations Research and Decisions* (ORD).

### Scientific Focus and Alignment with ORD Scope
The mission of *Operations Research and Decisions* is to advance mathematical modeling, combinatorial optimization, decision support systems, and quantitative methods that bridge theoretical rigor and operational practice. Our work directly addresses a central operational challenge at the intersection of Operations Research (OR) and Machine Learning (ML): **Can pre-run instance features reliably estimate heuristic suboptimality to automate the decision between fast heuristics and exact integer programming solvers under distribution shift?**

### Key Scientific Contributions
1. **Rigorous Empirical Benchmark Analysis:** We conduct an extensive empirical study on the certified 16,000-instance Zenodo 0/1 Knapsack benchmark (DOI: `10.5281/zenodo.21976185`), spanning 10 distinct hardness families and 16 problem dimensions ($n \in [10, 10000]$).
2. **Discovery of the Generalization Paradox:** We demonstrate that standard random 80/20 train/test splits create a deceptive illusion of predictive competence ($R^2 = 0.9886$, $\text{MAE} = 0.41\%$). When evaluated out-of-distribution under Leave-One-Family-Out (LOFO) cross-validation, models suffer catastrophic generalization collapse ($\text{MAE} = 11.99\%$, pooled $R^2 = -1.4178$). A one-sided Wilcoxon signed-rank test confirms that out-of-distribution regression predictions are statistically inferior to predicting the trivial benchmark mean ($p < 10^{-15}$).
3. **Forensic Failure Analysis:** We isolate the exact algorithmic failure mechanisms responsible for this collapse: adversarial greedy traps ($\text{MAE} = 48.00\%$) and capacity-bottleneck false alarms ($\text{MAE} = 49.32\%$), driven by extreme tree-split reliance on profit dispersion ratios.
4. **Reliability-Aware Decision Support System:** To bridge the gap between empirical failure and operational decision-making, we formulate an uncertainty-gated algorithm selection policy:
   $$U_2(I) = \hat{\mu}(I) + 2\hat{\sigma}(I) \le \tau$$
   At a tolerance threshold of $\tau = 1.0\%$, this reliability-aware gating reduces realized suboptimality from $3.01\%$ to **$0.0764\%$** and cuts tolerance violations to **$1.24\%$**, while **eliminating $92.14\%$ of exact solver runtime** ($277.8$s vs $3,531.9$s).
5. **Low-Overhead Tri-Heuristic Portfolio:** For latency-critical environments that cannot tolerate any exact solver execution, an orthogonal $O(n \log n)$ tri-heuristic portfolio achieves an average optimality gap of **$0.2368\%$** across all 16,000 instances with **zero exact solver invocations in $1.60$ seconds**, demonstrating that algorithmic diversity provides fundamentally stronger protection against distribution shift than standalone tabular regressors.

### Compliance with ORD Journal Guidelines
- **Manuscript Length & Style:** Formatted in strict accordance with ORD author guidelines, single-column layout, structured sections, and rigorous mathematical notations.
- **Abstract & Keywords:** Concise abstract (~210 words) highlighting quantitative results and decision-support implications; 6 carefully chosen keywords within the journal scope.
- **References:** Exactly 16 verified, authoritative literature references (well within the journal's maximum threshold of 35 references).
- **Figures:** All figures are prepared natively in high-resolution PostScript Vector EPS format (for LaTeX compilation) and 300 DPI PNG format.
- **Originality and Declarations:** This manuscript represents original work that has not been published previously and is not under consideration for publication elsewhere. All authors have approved the submission. No conflicts of interest exist.
- **Reproducibility:** A complete, self-contained replication package including validated datasets, feature extraction routines, experiment harnesses, and test suites has been prepared to facilitate immediate editorial and peer review.

We believe that our findings offer crucial methodological insights for researchers applying machine learning to combinatorial optimization and practical guidelines for operations managers deploying hybrid decision systems.

Thank you very much for your time, consideration, and editorial guidance.

Sincerely,

**Mithun Surya K. Y.** (Corresponding Author)  
**Akarshana S.**  
**Dr. G. Uma Vetri Selvi**  
Department of Applied Mathematics and Computational Sciences  
PSG College of Technology, Coimbatore, Tamil Nadu, India  
Emails: `mithunsurya1313@gmail.com`, `akarshanasankar@gmail.com`

