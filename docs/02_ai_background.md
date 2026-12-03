# 02 · AI Background: Concepts, Evolution and Aviation Applications (MO1)

**Contributors:** Nathan (50 %), Gabin (50 %)

## 1. Key concepts and terminology
| Term | Definition | In our project |
|---|---|---|
| **Artificial Intelligence (AI)** | Systems that perform tasks normally requiring human intelligence (perception, reasoning, prediction). | Predicting engine health |
| **Machine Learning (ML)** | A subset of AI where a model *learns patterns from data* instead of following hand-written rules. | All our models except the baseline |
| **Supervised learning** | Learning from examples where the correct answer (label) is known. | Label = RUL of each training cycle |
| **Regression** | Supervised task where the output is a number, not a class. | RUL in cycles |
| **Feature** | An input variable given to the model. | Sensor values, rolling means/stds |
| **Training / validation / test set** | Data used to learn, to tune, and to measure final performance on unseen cases. | 100 train engines (80 + 20 for LSTM validation), 100 test engines |
| **Overfitting** | The model memorises training data and fails on new data. | Controlled by validation and early stopping |
| **Ensemble model** | Combines many weak models (e.g. decision trees) into a strong one. | Random Forest, Gradient Boosting |
| **Deep learning** | ML with multi-layer neural networks that learn their own features. | LSTM |
| **Recurrent Neural Network / LSTM** | Neural network for **sequences**. An LSTM (Long Short-Term Memory) has "gates" that decide what to remember over time. | Reads the last 30 cycles of an engine |
| **RMSE** | Root Mean Squared Error: the typical prediction error, in cycles. | Main metric |
| **Explainability (XAI)** | Methods that show *why* a model made a prediction. | Permutation feature importance |

## 2. Evolution of AI (short timeline)
| Period | Milestone | Relevance to aviation |
|---|---|---|
| 1950s | Turing test (1950), "Artificial Intelligence" coined at Dartmouth (1956) | — |
| 1960s–80s | Rule-based **expert systems** | Early fault-diagnosis systems for aircraft maintenance |
| 1990s | Statistical ML: decision trees, SVM; **Random Forest (Breiman, 2001)** | Engine health monitoring with statistical trend analysis |
| 1997 | **LSTM** published (Hochreiter & Schmidhuber) | Later the reference model for sensor time series |
| 2008 | NASA releases **C-MAPSS** and the PHM08 challenge | Became the benchmark for RUL prediction |
| 2012 | Deep-learning breakthrough in image recognition (AlexNet) | Visual inspection of blades, fuselage, welds |
| 2016–today | Deep learning for prognostics (CNN, LSTM, Transformers); digital twins | Airline/OEM health-monitoring platforms (e.g. Airbus Skywise, GE, Rolls-Royce) |
| 2020s | Generative AI and large language models | Maintenance-manual search, report drafting; EASA AI Roadmap for certification |

## 3. AI applications in aviation engineering
- **Predictive maintenance / prognostics**: estimating RUL of engines, APUs, landing gear and brakes (*this project*).
- **Visual inspection**: CNNs detecting cracks, corrosion or dents in borescope or drone images.
- **Anomaly detection**: flagging unusual flight-data patterns (FOQA) before they become incidents.
- **Flight operations**: fuel optimisation, trajectory prediction, air-traffic flow management.
- **Design & manufacturing**: surrogate models replacing expensive CFD simulations, quality control on composite parts.

## 4. Why predictive maintenance matters
- **Safety**: detect degradation before failure.
- **Cost**: unscheduled engine removals are among the costliest maintenance events. Avoiding unnecessary early removals also saves parts and labour.
- **Availability**: fewer aircraft-on-ground (AOG) events.

## References
- Saxena, A., Goebel, K., Simon, D., Eklund, N. (2008). *Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation*. PHM 2008. (Included in `data/raw/`.)
- Hochreiter, S., Schmidhuber, J. (1997). *Long Short-Term Memory*. Neural Computation 9(8).
- Breiman, L. (2001). *Random Forests*. Machine Learning 45.
- Heimes, F. O. (2008). *Recurrent neural networks for remaining useful life estimation*. PHM 2008. (Origin of the piecewise-linear RUL target.)
- EASA (2023). *Artificial Intelligence Roadmap 2.0*.
