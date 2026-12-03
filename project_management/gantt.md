# Gantt chart

**Contributors:** Nathan (100 %)

> Updated 3 December 2026. Technical work finished ahead of plan; the remaining time goes to documentation, process evidence and viva preparation.

```mermaid
gantt
    title Predictive Maintenance of Turbofan Engines – plan (updated 5 Nov 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b

    section Set-up
    Team formation & topic choice              :done,    a1, 2026-10-19, 5d
    Project charter & repository               :done,    a2, 2026-10-21, 3d
    Approval for a 4-person team               :done,    a3, 2026-11-02, 4d
    section Technical work (MO1–MO3)
    Dataset study & EDA                        :done,    b1, 2026-10-21, 3d
    Pre-processing & features                  :done,    b2, 2026-10-21, 3d
    Classical ML models & metrics              :done,    b3, 2026-10-21, 3d
    LSTM model & debugging                     :done,    b4, 2026-10-21, 3d
    Evaluation, maintenance decision, FD003    :done,    b5, 2026-10-21, 3d
    section Portfolio
    Names, contributions, GitHub repo          :active,  c1, 2026-11-05, 8d
    Real meeting minutes & kanban screenshots  :active,  c2, 2026-11-05, 12d
    Intermediary presentation (if scheduled)   :milestone, m1, 2026-11-20, 0d
    Individual reflections                     :         c3, 2026-11-23, 14d
    section Viva preparation
    Each member masters their own code         :         d1, 2026-11-09, 8d
    Learn viva answers                         :         d2, 2026-12-07, 8d
    Timed rehearsals (10 min)                  :         d3, 2026-12-14, 4d
    Slides exported to PDF                     :         d4, 2026-12-17, 2d
    section Deadlines
    Final submission on Moodle                 :milestone, m2, 2027-01-04, 0d
    Viva                                       :milestone, m3, 2027-01-04, 0d
```
