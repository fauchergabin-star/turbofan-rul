# Meeting minutes

**Contributors:** Gabin (minutes), team

All meetings were held in person at TSI, Riga. Attendees at every meeting: Nathan Moïno, Émile Rival, Gabin Faucher, Emmie.

---

## Meeting 1 – Results review and team organisation
- **Date:** 4 November 2026 · **Attendees:** all four members · **Format:** in person
- **Agenda:**
  1. Review the first complete results of the pipeline (FD001 and FD003)
  2. Confirm the split of roles now that the team has four members
  3. List what is still missing for the portfolio
- **Discussion:**
  - The full pipeline runs in about 6 minutes and gives the same results every time (random seed 42).
  - Emmie explained the LSTM bug: the first run scored RMSE 41.7, worse than the baseline, because the target was not scaled. After dividing the RUL by 125, the RMSE dropped to 14.7.
  - Gabin presented the classical models: Random Forest 18.9, Gradient Boosting 19.9, Linear Regression 22.3. The LSTM is the best model on every metric.
  - The specification allows teams of 2 or 3 students only, so a 4-person team needs the module leader's approval.
- **Decisions:**
  - Roles confirmed: Nathan (project lead, data), Émile (feature engineering), Gabin (classical models, metrics, evaluation), Emmie (LSTM). One code file per member.
  - The maintenance rule is "maintenance if predicted RUL ≤ 30 cycles" (proposed by Gabin).
  - FD003 is kept as a second subset to check that the method generalises (proposed by Nathan).
- **Actions:**
  | Action | Owner | Due |
  |---|---|---|
  | Ask Dmitry Pavlyuk for approval of a 4-person team | Nathan | 9 Nov |
  | Check the real submission date on Moodle | Nathan | 7 Nov |
  | Write up the maintenance decision and FD003 check | Gabin | 12 Nov |
  | Document the pre-processing in docs/03–04 | Émile | 12 Nov |
  | Document the LSTM set-up and the scaling bug | Emmie | 12 Nov |
  | Take over the meeting minutes | Gabin | ongoing |

## Meeting 2 – Portfolio and repository
- **Date:** 13 November 2026 · **Attendees:** all four members · **Format:** in person
- **Agenda:**
  1. Follow-up of the actions from meeting 1
  2. Organisation of the portfolio repository
  3. Contributions and percentages
- **Discussion:**
  - The module leader approved the 4-person team. The submission date on Moodle was checked.
  - Documentation pages 01 to 06 are written. Each member re-read the page about their own part.
  - The specification asks for a public repository with a README showing the team, the project and an annotated table of contents with contributors in percent.
- **Decisions:**
  - The portfolio will be a public GitHub repository (proposed by Nathan).
  - The contributions table will give percentages for each page and code file, agreed by the whole team (proposed by Émile).
  - The kanban board will be kept with dated snapshots, so the evolution of the project is visible (proposed by Emmie).
- **Actions:**
  | Action | Owner | Due |
  |---|---|---|
  | Create the public GitHub repository and push the project | Nathan | 20 Nov |
  | Replace placeholder names in the repository | Nathan | 20 Nov |
  | Re-run the code and master your own file | each member | 20 Nov |
  | Update the kanban board | Emmie | 20 Nov |
  | Check the contributions table | Émile | 20 Nov |

## Meeting 3 – Presentation and viva preparation
- **Date:** 26 November 2026 · **Attendees:** all four members · **Format:** in person
- **Agenda:**
  1. Status of the portfolio
  2. Plan for the intermediary presentation and the final viva
  3. Individual reflections
- **Discussion:**
  - The viva lasts 15 minutes: a 10-minute group presentation, then questions. Every member must present and answer at least one question alone.
  - The first version of the slides (13 slides with speaker notes) is ready.
- **Decisions:**
  - Speaking order follows the pipeline: Nathan (context and data), Émile (pre-processing), Gabin (classical models and evaluation), Emmie (LSTM, maintenance decision and conclusions) (proposed by Gabin).
  - A first version of the project will be presented to the tutors on 17 December, and their feedback added to the portfolio (proposed by Nathan).
  - Each member writes their own reflection, structured around four questions: what I did, what was difficult, what I learned, what I would do differently (proposed by Emmie).
- **Actions:**
  | Action | Owner | Due |
  |---|---|---|
  | Write individual reflection in docs/07 | each member | 6 Dec |
  | Learn the viva answers for your part | each member | 14 Dec |
  | Timed 10-minute rehearsal | Gabin | 14 Dec |
  | Export the slides to PDF in presentation/ | Nathan | 15 Dec |
