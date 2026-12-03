# 03 · Dataset: NASA C-MAPSS

**Contributors:** Nathan (70 %), Émile (30 %)

## Source
NASA Prognostics Center of Excellence, *Turbofan Engine Degradation Simulation Data Set* (Saxena et al., 2008). The data was generated with **C-MAPSS** (Commercial Modular Aero-Propulsion System Simulation), a simulator of a large commercial turbofan engine (~90 000 lbf thrust class).
Raw files are stored unchanged in [`data/raw/`](../data/raw/).

## Structure
Each engine starts healthy with some unknown initial wear. A fault then develops and grows until failure.

- **Training set**: each engine is recorded **until failure**.
- **Test set**: each engine is stopped **some time before failure**. The true RUL at the last cycle is given in `RUL_FDxxx.txt`.

| Subset | Train engines | Test engines | Operating conditions | Fault modes |
|---|---|---|---|---|
| **FD001** (main) | 100 | 100 | 1 (sea level) | 1 (HPC degradation) |
| **FD003** (check) | 100 | 100 | 1 | 2 (HPC + fan) |
| FD002 / FD004 | 260 / 249 | 259 / 248 | 6 | 1 / 2 |

Each row is one flight cycle: `unit, cycle, 3 operational settings, 21 sensors`.

## What we observed (FD001)
- 20 631 training rows. Engine life ranges from **128 to 362 cycles** (mean 206). See `figures/FD001_lifetimes.png`.
- **6 sensors and the 3 settings are constant or almost constant** (s1, s5, s10, s16, s18, s19), so they carry no information and were removed. 15 sensors are kept.
- Several sensors show a clear trend as failure approaches: temperatures T24, T30 and T50 and static pressure Ps30 rise, while P30 and phi fall. See `figures/FD001_sensor_trends.png` and `figures/FD001_correlation.png`.
- The signals are **noisy**, which motivates rolling-window smoothing.

![Sensor trends](../figures/FD001_sensor_trends.png)

## Sensor dictionary (kept sensors)
| Col. | Symbol | Description |
|---|---|---|
| s2 | T24 | LPC outlet temperature |
| s3 | T30 | HPC outlet temperature |
| s4 | T50 | LPT outlet temperature |
| s6 | P15 | Bypass-duct pressure |
| s7 | P30 | HPC outlet pressure |
| s8 | Nf | Physical fan speed |
| s9 | Nc | Physical core speed |
| s11 | Ps30 | HPC outlet static pressure |
| s12 | phi | Fuel flow / Ps30 |
| s13 | NRf | Corrected fan speed |
| s14 | NRc | Corrected core speed |
| s15 | BPR | Bypass ratio |
| s17 | htBleed | Bleed enthalpy |
| s20 | W31 | HPT coolant bleed |
| s21 | W32 | LPT coolant bleed |

## Limitations of the data
- **Simulated**, not real engines: real data contains maintenance actions, sensor failures and missing values.
- Only one engine type, and no flight context (route, weather) in FD001.
