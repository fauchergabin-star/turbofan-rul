"""Feature engineering: scaling, smoothing, sliding windows.

Main author: Émile (see docs/contributions.md)
"""
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def fit_scaler(train: pd.DataFrame, cols: list[str]) -> MinMaxScaler:
    return MinMaxScaler().fit(train[cols])


def scale(df: pd.DataFrame, scaler: MinMaxScaler, cols: list[str]) -> pd.DataFrame:
    df = df.copy()
    df[cols] = scaler.transform(df[cols])
    return df


def add_rolling_features(df: pd.DataFrame, cols: list[str], window: int = 10) -> pd.DataFrame:
    """Per-engine rolling mean and std (reduces sensor noise)."""
    df = df.copy()
    g = df.groupby("unit")[cols]
    means = g.rolling(window, min_periods=1).mean().reset_index(level=0, drop=True)
    stds = g.rolling(window, min_periods=1).std().reset_index(level=0, drop=True).fillna(0)
    for c in cols:
        df[f"{c}_mean"] = means[c]
        df[f"{c}_std"] = stds[c]
    return df


def tabular_feature_names(cols: list[str]) -> list[str]:
    return ["cycle"] + cols + [f"{c}_mean" for c in cols] + [f"{c}_std" for c in cols]


def last_cycle(df: pd.DataFrame) -> pd.DataFrame:
    """Last row of each engine (prediction point on the test set)."""
    return df.groupby("unit").tail(1).sort_values("unit")


def make_windows(df: pd.DataFrame, cols: list[str], length: int, target: str | None = "RUL"):
    """Sequences of `length` consecutive cycles for the LSTM (training)."""
    X, y = [], []
    for _, g in df.groupby("unit"):
        a = g[cols].to_numpy(np.float32)
        t = g[target].to_numpy(np.float32) if target else None
        for end in range(length, len(g) + 1):
            X.append(a[end - length:end])
            if target:
                y.append(t[end - 1])
    X = np.stack(X)
    return (X, np.array(y, np.float32)) if target else X


def last_windows(df: pd.DataFrame, cols: list[str], length: int) -> np.ndarray:
    """Last window of each test engine (padded by repetition if too short)."""
    out = []
    for _, g in df.sort_values(["unit", "cycle"]).groupby("unit"):
        a = g[cols].to_numpy(np.float32)
        if len(a) < length:
            a = np.vstack([np.repeat(a[:1], length - len(a), axis=0), a])
        out.append(a[-length:])
    return np.stack(out)
