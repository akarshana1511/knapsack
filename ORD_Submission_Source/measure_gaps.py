import numpy as np
from PIL import Image

pages_to_check = [
    (1, [("ABSTRACT", 0.806), ("1. INTRODUCTION & MOTIVATION", 0.622), ("2. RELATED WORK", 0.368)]),
    (2, [("3. 0/1 KNAPSACK PROBLEM FORMULATION & PRELIMINARIES", 0.925), ("4. THE 16,000-INSTANCE ZENODO BENCHMARK DATASET", 0.816)]),
    (3, [("4.2 MATHEMATICAL HARDNESS REGIMES", 0.925), ("5. PRE-RUN FEATURE ENGINEERING & ZERO-LEAKAGE POLICY", 0.768), ("6. EXPERIMENTAL METHODOLOGY & SCIENTIFIC PROTOCOLS", 0.592)]),
    (4, [("7. IN-DISTRIBUTION PREDICTIVE PERFORMANCE", 0.925), ("8. THE GENERALIZATION PARADOX", 0.705)]),
    (6, [("10. FEATURE ABLATION", 0.930), ("10.1 Family-Level Statistical Hypothesis Testing", 0.678), ("11. UNCERTAINTY ESTIMATION", 0.598)]),
    (7, [("12. PROPOSED RELIABILITY-AWARE ALGORITHM-SELECTION POLICY", 0.925), ("Algorithm 1", 0.758), ("12.3 Operational Significance", 0.295)]),
    (8, [("13. COMPUTATIONAL COMPLEXITY", 0.925), ("14. COMPARATIVE EVALUATION", 0.655)]),
    (9, [("14.1 ROUTING F1", 0.925), ("15. THE TRI-HEURISTIC PORTFOLIO", 0.733)]),
    (10, [("16. DISCUSSION & OPERATIONAL RECOMMENDATIONS", 0.925), ("17. CONCLUSION & FUTURE WORK", 0.778), ("REFERENCES", 0.680)])
]

for p_num, headings in pages_to_check:
    img = np.array(Image.open(f"ORD_Submission_Source/qc_pages/page_{p_num}.png"))
    H, W, _ = img.shape
    if img.shape[2] == 4:
        alpha = img[:, :, 3] / 255.0
        rgb = img[:, :, :3] * alpha[:, :, None] + 255.0 * (1 - alpha[:, :, None])
    else:
        rgb = img[:, :, :3]
    gray = np.mean(rgb, axis=2)
    
    print(f"=== PAGE {p_num} ===")
    for i in range(len(headings)):
        h_name, h_y = headings[i]
        h_row = int((1.0 - h_y) * H)
        print(f"  Heading '{h_name}' at y={h_y:.3f} (row {h_row})")
        if i < len(headings) - 1:
            next_name, next_y = headings[i+1]
            next_row = int((1.0 - next_y) * H)
            band = gray[h_row:next_row, int(0.05*W):int(0.95*W)]
            dark_rows = np.where(np.any(band < 220, axis=1))[0]
            if len(dark_rows) > 0:
                last_content_row = h_row + dark_rows[-1]
                gap_px = next_row - last_content_row
                gap_y = gap_px / H
                print(f"    -> Content ends at row {last_content_row} (y={1.0 - last_content_row/H:.3f})")
                print(f"    -> GAP to '{next_name}': {gap_px} pixels (dy={gap_y:.3f}, {gap_px/300.0:.2f} in)")
            else:
                print(f"    -> No content found between {h_row} and {next_row}")
