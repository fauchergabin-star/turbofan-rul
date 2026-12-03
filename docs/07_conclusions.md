# 07 · Conclusions, Recommendations and Reflection

**Contributors:** team

## Conclusions
1. **AI can predict turbofan RUL usefully.** The best model (LSTM) predicts the remaining life of an unseen engine with a typical error of **~15 cycles** (RMSE 14.7 on FD001), against 43 cycles for the naive baseline.
2. **Sequence models win.** The LSTM, which reads the last 30 cycles, beats every single-snapshot model on both FD001 and FD003.
3. **It translates into a maintenance decision.** With the rule "maintenance if predicted RUL ≤ 30", the LSTM detected **23 of the 25** engines that were truly close to failure, with only **1 false alarm**. The Random Forest missed 7.
4. **The physics makes sense.** The most important features are temperature T50 (LPT outlet), static pressure Ps30 and bypass ratio. These match the high-pressure-compressor degradation simulated by NASA.

## Limitations
- **Simulated data**: real engines have maintenance events, sensor faults and varying missions.
- **No uncertainty**: the model gives one number, but a maintenance planner needs a confidence interval.
- **Single operating condition** (FD001/FD003). FD002/FD004 would need normalisation per operating regime.
- **Missed failures are still possible** (2/25). In a real system, the AI would *support* engineers, not replace scheduled inspections.
- **Black-box nature** of the LSTM makes certification (EASA AI Roadmap) harder.

## Recommendations / future work
- Add **uncertainty estimation** (Monte-Carlo dropout or quantile regression), so the system can say "RUL = 25 ± 8 cycles".
- Extend to **FD002/FD004** with per-operating-condition normalisation.
- Test **1D-CNN and Transformer** architectures and hyper-parameter search.
- Tune the alert threshold with a **cost model**: cost of an unscheduled removal vs cost of an early one.
- Validate on real data (e.g. an airline partnership or the newer N-CMAPSS dataset).

## Individual reflections
Each member answered four questions in their own words: what I did, what was difficult, what I learned, and what I would do differently.

### Nathan Moïno
**What did I do?** I was in charge of the data part. I downloaded the NASA C-MAPSS dataset, explored it, and wrote `data.py`, which loads the files, builds the Remaining Useful Life target and selects the useful sensors. I also organised the repository, the documentation and the presentation, and I handled the contact with the teacher about our team of four.

**What was difficult?** At first I did not understand why the test set only contains partial engine histories. I had to read the dataset documentation to see that the true remaining life is given in a separate file. Another problem was that six sensors are constant and carry no information, so I had to detect and remove them before training.

**What did I learn?** Technically, I learned how to prepare time-series data without data leakage (the scaler is fitted on the training set only) and why the RUL is capped at 125 cycles. In teamwork, I learned that clear file ownership and a shared task list avoid confusion.

**What would I do differently?** I would create the GitHub repository and the weekly meeting notes from the first week, instead of reconstructing them at the end.

### Émile Rival
**What did I do?** I was in charge of data preparation, in `src/features.py`. I scaled the 15 sensors between 0 and 1, then computed a rolling mean and standard deviation over 10 flights to smooth the noise, which gave the 46 features for our 3 classical models. I also cut each engine's history into 30-flight windows for the LSTM, and I wrote docs/03 and docs/04.

**What was difficult?** The hardest part was avoiding data leakage: the scaler had to be fitted on the training set only. Some test engines also had fewer than 30 flights, so I padded them by repeating the first flight.

**What did I learn?** I learned that data preparation matters as much as the model itself, because the LSTM bug came from a scaling problem.

**What would I do differently?** Next time, I would test different window sizes, since I picked 10 and 30 flights without comparing them.

### Gabin Faucher
**What did I do?** I worked on the three classical machine learning models, the evaluation metrics, and the experimental pipeline. I also contributed to the maintenance decision analysis, feature importance, FD003 validation and project documentation.

**What was difficult?** One difficulty was implementing and comparing the evaluation metrics, especially the NASA score, which penalizes overly optimistic predictions.

**What did I learn?** I learned how to evaluate machine learning models using RMSE, MAE and NASA score, and improved my teamwork and project organization skills with my friends.

**What would I do differently?** If I could do it differently, I would have started working on the project earlier to have more time to develop, test and improve our work.

### Emmie
**What did I do?** I built the LSTM model (`src/lstm.py`). It has 2 layers of 64 units and uses the last 30 cycles of 15 sensors to predict the RUL. It got the best result of the project, with an RMSE of 14.7 compared to 18.9 for the Random Forest. I also wrote part of the documentation and of the pipeline.

**What was difficult?** On my first try, the LSTM had an RMSE of 41.7, which was worse than just predicting the average. The problem was that the target went from 0 to 125 while the inputs were between 0 and 1, so the network got stuck on the mean. Once I divided the target by 125, the error dropped to 14.7.

**What did I learn?** On the technical side, I learned that deep learning is powerful but fragile: one small preprocessing detail can change everything. On the team side, writing the results docs with a teammate taught me to explain my work clearly to people who didn't code it.

**What would I do differently?** I would add an uncertainty estimate to the predictions, so we'd know how confident the model is and not just get one number.
