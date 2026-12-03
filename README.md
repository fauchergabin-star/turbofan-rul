# ✈️ Predictive Maintenance of Turbofan Engines with AI

**Module:** B-498-01 Emerging Technologies in Aviation Engineering, TSI Riga, 2026/2027
**Team:** 2026 French Master Engineering

| Member | Role |
|---|---|
| Nathan Moïno | Project lead, data & EDA |
| Émile Rival | Feature engineering |
| Gabin Faucher | Classical ML & evaluation |
| Emmie | Deep learning (LSTM) |

| Key date | |
|---|---|
| Final submission (portfolio + slides, Moodle) | **4 January 2027** |
| Viva (10-min presentation + questions) | **4 January 2027** |

## Short description
Aircraft engines degrade with every flight. Replacing parts too early wastes money, and replacing them too late puts safety at risk. In this project, we train AI models to predict the **Remaining Useful Life (RUL)** of turbofan engines, i.e. the number of flights left before failure. The data is NASA's **C-MAPSS** sensor data (21 sensors, 100 run-to-failure engines). We compare 5 approaches, from a naive baseline to a deep-learning **LSTM**, and turn the predictions into a concrete maintenance decision.

**Key results (FD001 test set, 100 unseen engines):**
- Best model: **LSTM, RMSE = 14.7 cycles** (naive baseline: 43.1; Random Forest: 18.9)
- **23 of 25 engines close to failure detected**, with 1 false alarm (rule: maintenance if predicted RUL ≤ 30)
- Same ranking confirmed on a second subset (FD003, two fault modes)

![Per-engine predictions](figures/FD001_per_engine.png)

## Quick start
```bash
pip install -r requirements.txt
python src/run_experiments.py     # ~6 min on a laptop CPU; rewrites results/ and figures/
```

## Repository map
```
├── README.md                 ← you are here (home page + table of contents)
├── docs/                     ← technical documentation, read in order 01 → 07
├── project_management/       ← process evidence: meeting minutes, kanban, Gantt
├── presentation/             ← slides (PDF), viva preparation
├── src/                      ← code (one file per pipeline stage)
├── data/raw/                 ← original NASA files, never modified
├── results/                  ← generated numbers (JSON, CSV)
└── figures/                  ← generated plots (PNG)
```

## Annotated table of contents
### Documentation
| Page | Description | Contributors |
|---|---|---|
| [01 Project charter](docs/01_project_charter.md) | Problem, objectives, scope, success criteria, mapping to module outcomes | team |
| [02 AI background](docs/02_ai_background.md) | AI/ML key terms, history of AI, AI applications in aviation (MO1) | Nathan (50 %), Gabin (50 %) |
| [03 Dataset](docs/03_dataset.md) | NASA C-MAPSS description, exploratory analysis, sensor dictionary | Nathan (70 %), Émile (30 %) |
| [04 Methodology](docs/04_methodology.md) | Pipeline, RUL target, pre-processing, the 5 models, evaluation metrics | Émile (40 %), Gabin (30 %), Emmie (30 %) |
| [05 Results](docs/05_results.md) | Model comparison, maintenance decision, explainability, FD003 check (MO3) | Gabin (50 %), Emmie (50 %) |
| [06 AI tools evaluation](docs/06_ai_tools_evaluation.md) | Critical comparison of scikit-learn vs PyTorch models, lessons learned (MO2) | Gabin (50 %), Emmie (50 %) |
| [07 Conclusions](docs/07_conclusions.md) | Conclusions, limitations, recommendations, individual reflections | team |
| [Contributions](docs/contributions.md) | Who did what, with percentages | team |

### Project management (process evidence)
| Page | Description | Contributors |
|---|---|---|
| [Meeting minutes](project_management/meeting_minutes.md) | Agenda, decisions and actions of the three team meetings (4, 13 and 26 Nov) | Gabin (minutes), team |
| [Kanban board](project_management/kanban.md) | Task board (backlog → done) | team |
| [Gantt chart](project_management/gantt.md) | Project schedule and milestones | Nathan |
| [Presentations](presentation/) | Intermediary and final presentation slides, feedback received | team |

### Code, data and outputs
| Item | Description | Contributors |
|---|---|---|
| [`src/data.py`](src/data.py) | Loads C-MAPSS, computes the RUL label, removes constant sensors | Nathan |
| [`src/features.py`](src/features.py) | Scaling, rolling features, sliding windows for the LSTM | Émile |
| [`src/metrics.py`](src/metrics.py) | RMSE, MAE, NASA PHM08 score | Gabin |
| [`src/lstm.py`](src/lstm.py) | LSTM model and training loop (PyTorch) | Emmie |
| [`src/run_experiments.py`](src/run_experiments.py) | Full pipeline: EDA → training → evaluation → figures | Gabin (40 %), Emmie (40 %), Nathan (20 %) |
| [`data/raw/`](data/raw/) | Original NASA C-MAPSS files and the reference paper | NASA (source) |
| [`results/`](results/) | Metrics (JSON), per-engine predictions (CSV), LSTM training history | generated |
| [`figures/`](figures/) | All plots used in the documentation and slides | generated |

### Figures
| Figure | What it shows |
|---|---|
| [Engine lifetimes](figures/FD001_lifetimes.png) | Distribution of engine life in the training set (128–362 cycles) |
| [Sensor trends](figures/FD001_sensor_trends.png) | Six sensors drifting as five engines approach failure |
| [Sensor correlation](figures/FD001_correlation.png) | Correlation of each kept sensor with RUL |
| [Model comparison](figures/FD001_model_comparison.png) | Test RMSE of the five models |
| [Predicted vs true](figures/FD001_pred_vs_true.png) | Random Forest and LSTM predictions against the true RUL |
| [Per-engine predictions](figures/FD001_per_engine.png) | All 100 test engines, sorted by true RUL, with the alert threshold |
| [LSTM learning curve](figures/FD001_lstm_learning_curve.png) | Training vs validation error per epoch |
| [Feature importance](figures/FD001_feature_importance.png) | Most useful features for the Random Forest |
| [Engine tracking](figures/FD001_engine_tracking.png) | Test engine #34 replayed flight by flight |

## Data source
A. Saxena, K. Goebel, D. Simon, N. Eklund, *Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation*, PHM 2008. NASA Prognostics Center of Excellence Data Repository.
