"""Loading and preparation of the NASA C-MAPSS dataset (turbofan engine degradation).

Main author: Nathan (see docs/contributions.md)
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

INDEX_COLS = ["unit", "cycle"]
SETTING_COLS = [f"setting_{i}" for i in range(1, 4)]
SENSOR_COLS = [f"s_{i}" for i in range(1, 22)]
ALL_COLS = INDEX_COLS + SETTING_COLS + SENSOR_COLS

# Sensor meaning (Saxena et al., 2008)
SENSOR_NAMES = {
    "s_1": "T2 - Fan inlet temperature (°R)",
    "s_2": "T24 - LPC outlet temperature (°R)",
    "s_3": "T30 - HPC outlet temperature (°R)",
    "s_4": "T50 - LPT outlet temperature (°R)",
    "s_5": "P2 - Fan inlet pressure (psia)",
    "s_6": "P15 - Bypass-duct pressure (psia)",
    "s_7": "P30 - HPC outlet pressure (psia)",
    "s_8": "Nf - Physical fan speed (rpm)",
    "s_9": "Nc - Physical core speed (rpm)",
    "s_10": "epr - Engine pressure ratio",
    "s_11": "Ps30 - HPC outlet static pressure (psia)",
    "s_12": "phi - Fuel flow / Ps30 ratio",
    "s_13": "NRf - Corrected fan speed (rpm)",
    "s_14": "NRc - Corrected core speed (rpm)",
    "s_15": "BPR - Bypass ratio",
    "s_16": "farB - Burner fuel-air ratio",
    "s_17": "htBleed - Bleed enthalpy",
    "s_18": "Nf_dmd - Demanded fan speed (rpm)",
    "s_19": "PCNfR_dmd - Demanded corrected fan speed",
    "s_20": "W31 - HPT coolant bleed (lbm/s)",
    "s_21": "W32 - LPT coolant bleed (lbm/s)",
}

RUL_CAP = 125  # piecewise-linear RUL: the target is capped at 125 cycles


def _read(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, sep=r"\s+", header=None)
    df = df.iloc[:, : len(ALL_COLS)]
    df.columns = ALL_COLS
    return df


def load_subset(fd: str = "FD001"):
    """Return (train, test, rul_test) for subset FD001..FD004."""
    train = _read(RAW_DIR / f"train_{fd}.txt")
    test = _read(RAW_DIR / f"test_{fd}.txt")
    rul = pd.read_csv(RAW_DIR / f"RUL_{fd}.txt", header=None, names=["RUL"])
    rul["unit"] = np.arange(1, len(rul) + 1)
    return train, test, rul


def add_train_rul(train: pd.DataFrame, cap: int | None = RUL_CAP) -> pd.DataFrame:
    """RUL = engine's last cycle - current cycle (capped at `cap`)."""
    train = train.copy()
    max_cycle = train.groupby("unit")["cycle"].transform("max")
    train["RUL"] = max_cycle - train["cycle"]
    if cap is not None:
        train["RUL"] = train["RUL"].clip(upper=cap)
    return train


def informative_columns(train: pd.DataFrame, tol: float = 1e-4) -> list[str]:
    """Sensors whose variance is not (almost) zero."""
    cols = SETTING_COLS + SENSOR_COLS
    std = train[cols].std()
    return [c for c in cols if std[c] > tol and c.startswith("s_")]
