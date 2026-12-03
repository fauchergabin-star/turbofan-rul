# 04 · Methodology

**Contributors:** Émile (40 %), Gabin (30 %), Emmie (30 %)

Full code: [`src/`](../src/). Run everything with `python src/run_experiments.py`.

## Pipeline
```mermaid
flowchart LR
    A[Raw C-MAPSS files] --> B[Compute RUL labels<br/>cap at 125]
    B --> C[Drop constant sensors]
    C --> D[Min-max scaling<br/>fit on train only]
    D --> E1[Rolling mean/std<br/>window 10]
    D --> E2[Sliding windows<br/>30 cycles]
    E1 --> F1[Linear Reg. / Random Forest /<br/>Gradient Boosting]
    E2 --> F2[LSTM]
    F1 --> G[Predict RUL at last<br/>test cycle]
    F2 --> G
    G --> H[RMSE, MAE, NASA score<br/>+ maintenance decision]
```

## 1. Target: piecewise-linear RUL
`RUL = last cycle − current cycle`. Early in life, an engine shows **no** detectable degradation, so asking a model to tell "RUL 300" from "RUL 200" is impossible and only adds noise. Following Heimes (2008), the target is **capped at 125 cycles**: the engine is "healthy" until 125 cycles before failure, then RUL decreases linearly. → `src/data.py: add_train_rul`

## 2. Pre-processing
- **Feature selection**: sensors with standard deviation < 1e-4 are removed (6 sensors and 3 settings). → `informative_columns`
- **Scaling**: Min-Max to [0, 1], **fitted on training data only** to avoid data leakage. → `src/features.py`
- **Smoothing (tabular models)**: per-engine rolling mean and std over 10 cycles, plus the cycle number. This gives 46 features.
- **Sequences (LSTM)**: windows of the 30 last cycles × 15 sensors.

## 3. Models (hands-on comparison of AI tools)
| # | Model | Tool | Why we chose it |
|---|---|---|---|
| 0 | **Baseline**: always predict the mean RUL | numpy | Reference: any useful model must beat it |
| 1 | **Linear Regression** | scikit-learn | Simple, interpretable, fast |
| 2 | **Random Forest** (100 trees, depth 14) | scikit-learn | Robust non-linear ensemble, gives feature importance |
| 3 | **Gradient Boosting** (HistGradientBoosting, 400 iter.) | scikit-learn | State-of-the-art for tabular data, very fast |
| 4 | **LSTM** (2 layers × 64 units, dropout 0.2) | PyTorch | Learns temporal patterns directly from sequences |

LSTM training details: Adam optimiser (lr 0.002), MSE loss, batch 256, target scaled to [0, 1], learning-rate reduction on plateau, **early stopping** on a validation set of **20 engines never seen during training** (split by engine, not by row, to avoid leakage).

## 4. Evaluation
Each test engine is evaluated **at its last recorded cycle** against the true RUL given by NASA:

- **RMSE**: typical error in cycles, the main metric.
- **MAE**: mean absolute error.
- **NASA score (PHM08)**: asymmetric. A **late** prediction (model says the engine has more life than it really has) is penalised more, because in aviation it means a possible in-service failure.
- **Maintenance decision**: rule "send to maintenance if predicted RUL ≤ 30 cycles". We count detected imminent failures, missed failures and false alarms.
- **Explainability**: permutation feature importance on the Random Forest.
- **Generalisation check**: the same pipeline is re-run unchanged on **FD003** (two fault modes).

## 5. Reproducibility
Fixed random seed (42), pinned library versions in [`requirements.txt`](../requirements.txt), raw data included, and one script produces every number and figure.
