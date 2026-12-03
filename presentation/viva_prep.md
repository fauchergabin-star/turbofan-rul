# Viva preparation: likely questions and answers

**Contributors:** team

Each member must answer at least one question alone. Learn the answers for **your** part first, then the general ones.

## General
**Q: What is RUL and why predict it?**
Remaining Useful Life is the number of cycles (flights) left before the engine fails. Predicting it lets the airline schedule maintenance just before it is needed: safer than run-to-failure and cheaper than fixed intervals.

**Q: Why NASA C-MAPSS and not real data?**
Real engine data is confidential to airlines and OEMs. C-MAPSS is the public benchmark used in most RUL papers, so our results can be compared with the literature. Its main limitation is that it is simulated.

**Q: What is the main result?**
On 100 unseen engines, the LSTM predicts RUL with an RMSE of 14.7 cycles, against 43 for the baseline. With a 30-cycle alert rule, it catches 23 of the 25 engines close to failure, with 1 false alarm.

## Data & features (Nathan / Émile)
**Q: Why did you remove 6 sensors?**
In FD001 they are constant (standard deviation ≈ 0) because there is a single operating condition. A constant input carries no information and only adds noise.

**Q: Why cap the RUL at 125?**
Early in life the engine shows no measurable degradation, so the model cannot tell RUL 300 from RUL 200. Capping says "healthy until 125 cycles before failure, then linear decline". This is the standard approach since Heimes (2008).

**Q: Why fit the scaler only on the training data?**
Using test data to compute the min and max would leak information from the future and give optimistic results (data leakage).

**Q: Why rolling mean/std?**
The sensors are noisy. Averaging over 10 cycles shows the trend, and the std captures growing instability.

## Classical models & evaluation (Gabin)
**Q: Why use RMSE and the NASA score?**
RMSE is the typical error in cycles. The NASA score is asymmetric: predicting too much remaining life (late) is penalised more than predicting too little, because a late prediction can mean an in-flight failure.

**Q: How does a Random Forest work?**
It builds many decision trees, each on a random sample of the data and features, and averages their predictions. Averaging reduces overfitting.

**Q: What does feature importance tell you?**
We shuffle one feature at a time and measure how much the accuracy drops. T50 (LPT outlet temperature), bypass ratio and Ps30 matter most. This is consistent with compressor degradation: the engine runs hotter to deliver the same thrust.

## LSTM (Emmie)
**Q: What is an LSTM and why use it here?**
It is a recurrent neural network with memory gates that learns patterns over sequences. Degradation is a trend over time, so reading 30 consecutive cycles gives more information than a single snapshot.

**Q: What problem did you have?**
The first LSTM was worse than the baseline (RMSE 41.7). It predicted the mean for every engine because the target (0–125) was not scaled. After scaling it to [0, 1], RMSE dropped to 14.7. Lesson: deep learning is very sensitive to pre-processing.

**Q: How do you know it is not overfitting?**
Validation is done on 20 engines never seen during training. Training and validation curves stay close, and early stopping keeps the best epoch.

## Critical thinking (anyone)
**Q: Would you trust this in a real airline?**
Not alone. It is a decision-support tool. It still missed 2 imminent failures, it was trained on simulated data, and it gives no uncertainty. It would need real-data validation, uncertainty estimates and certification under the EASA AI guidelines.

**Q: What would you do with more time?**
Add uncertainty (Monte-Carlo dropout), handle the multi-condition subsets FD002/FD004, try CNN/Transformer models, and choose the alert threshold with a cost model.

## Presentation timing (10 min, 4 speakers)
| Part | Speaker | Time |
|---|---|---|
| Problem, AI background, team organisation | Nathan | 2:30 |
| Data & pre-processing | Émile | 2:00 |
| Classical models & evaluation | Gabin | 2:30 |
| LSTM, maintenance decision, conclusions | Emmie | 3:00 |
