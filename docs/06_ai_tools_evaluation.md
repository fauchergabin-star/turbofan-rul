# 06 · Critical Evaluation of AI Tools (MO2)

**Contributors:** Gabin (50 %), Emmie (50 %)

FD001 results are used below. Full numbers are in [05_results.md](05_results.md).

## Comparison grid
| Criterion | Linear Regression | Random Forest | Gradient Boosting | LSTM |
|---|---|---|---|---|
| Accuracy (RMSE, FD001) | 22.3 | 18.9 | 19.9 | **14.7** |
| Training time (CPU) | < 1 s | ~20 s | ~2 s | ~2 min |
| Needs feature engineering | Yes | Yes | Yes | **No** (raw sequences) |
| Interpretability | **High** (coefficients) | Medium (feature importance) | Medium | Low (black box) |
| Hyper-parameters to tune | None | Few | Several | **Many** (layers, units, lr, window, epochs…) |
| Sensitivity to set-up mistakes | Low | Low | Low | **High** (see below) |
| Library | scikit-learn | scikit-learn | scikit-learn | PyTorch |

## Strengths and weaknesses we experienced
**scikit-learn (models 1–3)**
- ✅ Same `fit / predict` interface for every model, so they are easy to swap and compare fairly.
- ✅ Tree ensembles worked "out of the box" and gave explainability for free.
- ❌ They see only one time-step (plus hand-made rolling features). They cannot learn the *shape* of the degradation curve.

**PyTorch (LSTM)**
- ✅ Best accuracy: −22 % RMSE vs Random Forest, and the fewest missed failures.
- ✅ Learns directly from the raw sequence, with no hand-crafted features.
- ❌ **Fragile set-up.** In our first run, the LSTM did *worse than the baseline* (RMSE 41.7) because the target was not scaled: the network got stuck predicting the mean. Scaling the RUL to [0, 1] fixed it (RMSE 14.7). The same model can look useless or excellent depending on one pre-processing detail.
- ❌ Requires more code (training loop, early stopping), more compute, and is harder to explain to a certification authority.

**Gradient Boosting vs Random Forest**: similar accuracy. Gradient Boosting trains ~10× faster and was slightly better on FD003, so it is the best "light" alternative.

## Tool choice recommendation
| Situation | Recommended tool |
|---|---|
| Quick prototype, explainability required | Random Forest / Gradient Boosting |
| Best accuracy, enough data and compute | LSTM (or other sequence models such as 1D-CNN or Transformer) |
| Safety-critical certified system | A simpler, explainable model, or an LSTM **combined with** XAI and uncertainty estimation |
