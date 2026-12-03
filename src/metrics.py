"""RUL evaluation metrics.

Main author: Gabin (see docs/contributions.md)
"""
import numpy as np


def rmse(y_true, y_pred) -> float:
    return float(np.sqrt(np.mean((np.asarray(y_pred) - np.asarray(y_true)) ** 2)))


def mae(y_true, y_pred) -> float:
    return float(np.mean(np.abs(np.asarray(y_pred) - np.asarray(y_true))))


def nasa_score(y_true, y_pred) -> float:
    """Asymmetric PHM08 challenge score: a LATE prediction
    (overestimated RUL -> failure before maintenance) is penalised more
    than an early one. Lower is better."""
    d = np.asarray(y_pred) - np.asarray(y_true)
    return float(np.sum(np.where(d < 0, np.exp(-d / 13) - 1, np.exp(d / 10) - 1)))


def all_metrics(y_true, y_pred) -> dict:
    return {
        "RMSE": round(rmse(y_true, y_pred), 2),
        "MAE": round(mae(y_true, y_pred), 2),
        "NASA_score": round(nasa_score(y_true, y_pred), 1),
    }
