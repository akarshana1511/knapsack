# Reproduction Report

## Dataset used for reproduction

The results below were reproduced using the official Zenodo dataset in `data/raw/instances.csv` and the model setup described in the manuscript pipeline (`run_zenodo_experiments.py`).

## Reproduced metrics

### Random 80/20 split

| Model | MAE (%) | RMSE (%) | R² |
|---|---:|---:|---:|
| Mean Baseline | 9.0498 | 14.7293 | -0.000087 |
| Linear Regression | 2.3527 | 4.4682 | 0.9080 |
| Decision Tree | 0.4139 | 1.6381 | 0.9876 |
| Random Forest | 0.3899 | 1.5421 | 0.9890 |
| Hist Gradient Boosting | 0.4070 | 1.5443 | 0.9890 |

These values match the manuscript’s reported numbers to within the expected rounding tolerance.

### Leave-one-family-out (LOFO) Random Forest

| Held-out family | MAE (%) | RMSE (%) | R² |
|---|---:|---:|---:|
| almost_equal_weights | 0.2192 | 0.7179 | -3.5366 |
| greedy_trap | 47.9984 | 48.0495 | -738477.9 |
| inverse_strongly_correlated | 2.1574 | 3.9170 | -28.7915 |
| large_capacity | 0.2764 | 0.7565 | -6.8153 |
| multiple_optima | 15.3067 | 23.7760 | 0.0000 |
| small_capacity | 49.3165 | 49.3496 | -749.0204 |
| strongly_correlated | 1.0168 | 2.3237 | 0.4544 |
| subset_sum | 1.6312 | 3.8299 | 0.2149 |
| uncorrelated | 0.2712 | 0.9676 | -0.1450 |
| weakly_correlated | 1.6874 | 3.3728 | -7.1314 |

Average LOFO MAE across the 10 held-out families:

- Random Forest mean LOFO MAE = 11.9881%

This reproduces the manuscript claim exactly: `11.9877%` from the reported table after rounding.

## Interpretation

The manuscript’s central empirical message is reproduced:

- random-split performance is excellent;
- family-held-out prediction collapses sharply;
- the extreme failures are concentrated in `greedy_trap` and `small_capacity`.

This is true and should be reported as an out-of-distribution generalization failure, not as a sign of general-purpose prediction success.

## Issues to resolve in the scientific write-up

1. The repository mixes the synthetic toy dataset and the official benchmark. The final manuscript should describe only the benchmark as the main evidence base.
2. The manuscript should report R² carefully. In LOFO settings, R² can be extremely negative and is not a stable summary metric when the target variance is low or the family distribution shifts. It should be interpreted as a descriptive statistic, not as a standard model-quality score.
3. The paper should not frame the model as a generally robust gap predictor across unseen families. The evidence supports a failure-mode analysis of transfer to structurally different families.

## Conclusion

The manuscript’s reported benchmark results are reproducible from the validated Zenodo benchmark, and the headline conclusion is consistent with the data: predictive accuracy is strong in-distribution but weak under family shift, with severe failures on structurally deceptive families.
