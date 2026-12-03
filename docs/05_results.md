# 05 · Results

**Contributors:** Gabin (50 %), Emmie (50 %)

All numbers come from [`results/metrics.json`](../results/metrics.json), produced by `python src/run_experiments.py` (seed 42). The models are evaluated on the 100 test engines, at each engine's last recorded cycle.

## Main results: FD001
| Model | RMSE ↓ | MAE ↓ | NASA score ↓ | Training time |
|---|---|---|---|---|
| Baseline (mean) | 43.07 | 35.90 | 33 629 | 0 s |
| Linear Regression | 22.33 | 17.55 | 1 495 | < 1 s |
| Random Forest | 18.95 | 14.10 | 741 | ~22 s |
| Gradient Boosting | 19.93 | 14.60 | 929 | ~2 s |
| **LSTM** | **14.73** | **10.83** | **353** | ~2 min |

![Model comparison](../figures/FD001_model_comparison.png)

- Every ML model divides the baseline error by at least 2.
- The **LSTM is the best on all three metrics**: −22 % RMSE vs Random Forest, and a NASA score halved (fewer dangerous late predictions).
- For context, published LSTM results on FD001 are typically around RMSE 13–16, so our result is in line with the literature.

![Predicted vs true](../figures/FD001_pred_vs_true.png)

The errors are small for engines close to failure (low RUL) and larger for healthy engines (RUL > 100). This is expected: with the 125 cap and weak degradation signals early in life, a healthy engine is hard to distinguish from a very healthy one. **This is also the region where errors matter least for safety.**

![Per-engine predictions](../figures/FD001_per_engine.png)

## Maintenance decision (MO3)
Rule: **send the engine to maintenance if predicted RUL ≤ 30 cycles.** 25 of the 100 test engines are truly within 30 cycles of failure.

| Model | Imminent failures detected | Missed (dangerous) | False alarms (costly) |
|---|---|---|---|
| Baseline | 0 / 25 | 25 | 0 |
| Linear Regression | 11 / 25 | 14 | 0 |
| Random Forest | 18 / 25 | 7 | 1 |
| Gradient Boosting | 17 / 25 | 8 | 1 |
| **LSTM** | **23 / 25** | **2** | **1** |

The LSTM meets our success criterion (≥ 80 % detection), with **92 % detected and a single false alarm**.

## Continuous monitoring of one engine
In service, the model would be re-run after every flight. The figure below replays test engine #34 cycle by cycle. The prediction stays at "healthy" (≈125) at first, then follows the true degradation and crosses the alert threshold at the right time.

![Engine tracking](../figures/FD001_engine_tracking.png)

## LSTM training
![Learning curve](../figures/FD001_lstm_learning_curve.png)

Training and validation errors decrease together and stay close, so there is **no significant overfitting**. Early stopping keeps the best validation epoch.

## Explainability
![Feature importance](../figures/FD001_feature_importance.png)

The most important features for the Random Forest are the smoothed **T50** (LPT outlet temperature), the **cycle number**, the smoothed **BPR** (bypass ratio), **Ps30** and **Nc**. This is physically consistent: a degrading high-pressure compressor loses efficiency, so the engine runs hotter and pressures and speeds shift to deliver the same thrust.

## Generalisation check: FD003 (two fault modes)
| Model | RMSE ↓ | MAE ↓ | NASA score ↓ |
|---|---|---|---|
| Baseline (mean) | 45.07 | 38.00 | 57 950 |
| Linear Regression | 22.05 | 17.33 | 1 692 |
| Random Forest | 19.63 | 14.68 | 932 |
| Gradient Boosting | 18.19 | 13.84 | 664 |
| **LSTM** | **14.14** | **9.68** | **340** |

Same pipeline, no change. The ranking is the same and the LSTM again performs best. This suggests the approach is not tuned to a single fault mode.
