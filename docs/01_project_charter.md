# 01 · Project Charter

**Contributors:** team

## Problem statement
Turbofan engines are among the most expensive and safety-critical components of an aircraft. Today, most engine maintenance follows either:

- **corrective maintenance**: fix after failure (unacceptable for safety), or
- **preventive maintenance**: fixed intervals (safe but wasteful, because parts are replaced while they still have useful life).

**Predictive maintenance** uses sensor data to estimate the **Remaining Useful Life (RUL)** of each engine. Maintenance can then be scheduled *just before* it is needed. This project asks whether AI models can predict the RUL of a turbofan engine from its sensor history accurately enough to support maintenance decisions.

## Objectives
1. Understand and explain the AI concepts behind predictive maintenance (→ **MO1**).
2. Build, compare and critically evaluate several AI tools, from simple baselines to deep learning (→ **MO2**).
3. Apply the best model to a realistic aviation engineering decision: *which engines must be sent to maintenance now?* (→ **MO3**).

## Scope
| In scope | Out of scope |
|---|---|
| NASA C-MAPSS simulated data, subsets FD001 (main) and FD003 (generalisation check) | Real airline data (not publicly available) |
| 5 models: mean baseline, linear regression, Random Forest, Gradient Boosting, LSTM | Hyper-parameter search at scale, cloud deployment |
| Offline evaluation + maintenance-decision simulation | Certification aspects (EASA/FAA) beyond a short discussion |

## Success criteria
- Test RMSE clearly below the naive baseline. Target: **RMSE < 20 cycles** on FD001.
- At least **80 % of engines close to failure (RUL ≤ 30 cycles) detected** by the maintenance-alert rule.
- Fully reproducible pipeline (one command), with a documented portfolio.

## Learning-outcome mapping
| Module outcome | Where it is covered |
|---|---|
| MO1: AI concepts, evolution, aviation applications | [02_ai_background.md](02_ai_background.md) |
| MO2: critical evaluation of AI tools, hands-on experiments | [04_methodology.md](04_methodology.md), [06_ai_tools_evaluation.md](06_ai_tools_evaluation.md) |
| MO3: predictive modelling applied to a real aviation problem | [05_results.md](05_results.md), [07_conclusions.md](07_conclusions.md) |
