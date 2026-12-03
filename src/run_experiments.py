"""Full pipeline: EDA -> features -> 5 models -> evaluation -> figures.

Usage:   python src/run_experiments.py
Outputs: results/*.json|csv  and  figures/*.png
"""
import json
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import RUL_CAP, SENSOR_NAMES, add_train_rul, informative_columns, load_subset  # noqa: E402
from features import (add_rolling_features, fit_scaler, last_cycle, last_windows,  # noqa: E402
                      make_windows, scale, tabular_feature_names)
from lstm import predict as lstm_predict, train_lstm  # noqa: E402
from metrics import all_metrics  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
RES = ROOT / "results"
FIG.mkdir(exist_ok=True)
RES.mkdir(exist_ok=True)
SEQ_LEN = 30
ALERT = 30  # maintenance threshold: schedule maintenance if predicted RUL <= 30 cycles

plt.rcParams.update({"figure.dpi": 130, "axes.grid": True, "grid.alpha": .3, "font.size": 9})
COLORS = {"Baseline (mean)": "#9aa0a6", "Linear Regression": "#4c78a8",
          "Random Forest": "#59a14f", "Gradient Boosting": "#f28e2b", "LSTM": "#e15759"}


# ---------------------------------------------------------------- EDA
def eda(train, cols, fd):
    tr = add_train_rul(train, cap=None)
    # 1. Engine lifetimes
    life = tr.groupby("unit")["cycle"].max()
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.hist(life, bins=20, color="#4c78a8", edgecolor="white")
    ax.set(title=f"{fd} – Engine lifetimes (training set)", xlabel="Cycles until failure", ylabel="Number of engines")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_lifetimes.png"); plt.close(fig)

    # 2. Six sensors over time for 5 engines
    show = ["s_2", "s_3", "s_4", "s_7", "s_11", "s_12"]
    fig, axes = plt.subplots(2, 3, figsize=(10, 5))
    for ax, s in zip(axes.flat, show):
        for u in [1, 20, 40, 60, 80]:
            g = tr[tr.unit == u]
            ax.plot(g["RUL"], g[s], lw=.8)
        ax.invert_xaxis()
        ax.set_title(SENSOR_NAMES[s], fontsize=8)
        ax.set_xlabel("RUL (remaining cycles)")
    fig.suptitle(f"{fd} – Sensor degradation as engines approach failure (5 engines)")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_sensor_trends.png"); plt.close(fig)

    # 3. Sensor / RUL correlation
    corr = tr[cols + ["RUL"]].corr()["RUL"].drop("RUL").sort_values()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(corr.index, corr.values, color=np.where(corr.values < 0, "#e15759", "#4c78a8"))
    ax.set(title=f"{fd} – Correlation of each sensor with RUL", xlabel="Pearson coefficient")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_correlation.png"); plt.close(fig)

    return {"n_train_units": int(tr.unit.nunique()), "n_train_rows": int(len(tr)),
            "life_min": int(life.min()), "life_mean": round(float(life.mean()), 1), "life_max": int(life.max()),
            "dropped_columns": sorted(set(c for c in tr.columns if c.startswith(("s_", "setting"))) - set(cols))}


# ---------------------------------------------------------------- Experiment
def run(fd="FD001", make_figs=True):
    print(f"\n===== {fd} =====")
    train, test, rul = load_subset(fd)
    cols = informative_columns(train)
    info = eda(train, cols, fd) if make_figs else {}
    info["sensors_used"] = cols
    info["n_test_units"] = int(test.unit.nunique())

    train = add_train_rul(train)
    scaler = fit_scaler(train, cols)
    tr_s, te_s = scale(train, scaler, cols), scale(test, scaler, cols)
    tr_f, te_f = add_rolling_features(tr_s, cols), add_rolling_features(te_s, cols)
    feats = tabular_feature_names(cols)
    X_tr, y_tr = tr_f[feats].to_numpy(), tr_f["RUL"].to_numpy()
    te_last = last_cycle(te_f)
    X_te = te_last[feats].to_numpy()
    y_te = rul.sort_values("unit")["RUL"].to_numpy()

    preds, times = {}, {}

    def fit(name, model):
        t = time.time(); model.fit(X_tr, y_tr); times[name] = round(time.time() - t, 1)
        preds[name] = np.clip(model.predict(X_te), 0, RUL_CAP)
        return model

    preds["Baseline (mean)"] = np.full(len(y_te), y_tr.mean()); times["Baseline (mean)"] = 0.0
    fit("Linear Regression", LinearRegression())
    rf = fit("Random Forest", RandomForestRegressor(n_estimators=100, max_depth=14, min_samples_leaf=5, n_jobs=-1, random_state=42))
    fit("Gradient Boosting", HistGradientBoostingRegressor(max_iter=400, learning_rate=0.05, max_depth=8, random_state=42))

    # LSTM: validation = 20 % of engines (never seen during training)
    rng = np.random.default_rng(42)
    units = train.unit.unique()
    val_units = rng.choice(units, size=int(.2 * len(units)), replace=False)
    Xs, ys = make_windows(tr_s[~tr_s.unit.isin(val_units)], cols, SEQ_LEN)
    Xv, yv = make_windows(tr_s[tr_s.unit.isin(val_units)], cols, SEQ_LEN)
    t = time.time()
    model, hist = train_lstm(Xs, ys, Xv, yv)
    times["LSTM"] = round(time.time() - t, 1)
    X_te_seq = last_windows(te_s, cols, SEQ_LEN)
    preds["LSTM"] = np.clip(lstm_predict(model, X_te_seq), 0, RUL_CAP)

    metrics = {m: {**all_metrics(y_te, p), "train_time_s": times[m]} for m, p in preds.items()}
    for m, v in metrics.items():
        print(f"  {m:22s} {v}")

    # Maintenance decision: alert if predicted RUL <= ALERT
    decisions = {}
    for m, p in preds.items():
        tp = int(((p <= ALERT) & (y_te <= ALERT)).sum()); fn = int(((p > ALERT) & (y_te <= ALERT)).sum())
        fp = int(((p <= ALERT) & (y_te > ALERT)).sum())
        decisions[m] = {"imminent_failures": int((y_te <= ALERT).sum()), "detected": tp, "missed": fn, "false_alarms": fp}

    out = pd.DataFrame({"unit": te_last.unit.values, "RUL_true": y_te, **{m: np.round(p, 1) for m, p in preds.items()}})
    out.to_csv(RES / f"predictions_{fd}.csv", index=False)
    pd.DataFrame(hist).to_csv(RES / f"lstm_history_{fd}.csv", index=False)

    if make_figs:
        figures(fd, y_te, preds, metrics, hist, rf, te_f, feats, model, te_s, cols, rul)
    return {"info": info, "metrics": metrics, "maintenance_decision": decisions}


def figures(fd, y_te, preds, metrics, hist, rf, te_f, feats, model, te_s, cols, rul):
    names = list(metrics)
    # RMSE comparison
    fig, ax = plt.subplots(figsize=(6, 3.2))
    v = [metrics[n]["RMSE"] for n in names]
    b = ax.bar(names, v, color=[COLORS[n] for n in names])
    ax.bar_label(b, fmt="%.1f")
    ax.set(title=f"{fd} – Test-set RMSE (lower is better)", ylabel="RMSE (cycles)")
    plt.setp(ax.get_xticklabels(), rotation=15, ha="right")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_model_comparison.png"); plt.close(fig)

    # Predicted vs true (best tabular model + LSTM)
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
    for ax, n in zip(axes, ["Random Forest", "LSTM"]):
        ax.scatter(y_te, preds[n], s=14, color=COLORS[n], alpha=.8)
        ax.plot([0, 150], [0, 150], "k--", lw=1)
        ax.set(title=f"{n} (RMSE {metrics[n]['RMSE']})", xlabel="True RUL", xlim=(0, 150), ylim=(0, 150))
    axes[0].set_ylabel("Predicted RUL")
    fig.suptitle(f"{fd} – Predicted vs true RUL (100 test engines)")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_pred_vs_true.png"); plt.close(fig)

    # Engines sorted by true RUL
    o = np.argsort(y_te)
    fig, ax = plt.subplots(figsize=(10, 3.5))
    ax.plot(y_te[o], "k-", lw=2, label="True RUL")
    ax.plot(preds["LSTM"][o], "o", ms=3, color=COLORS["LSTM"], label="LSTM")
    ax.plot(preds["Random Forest"][o], "s", ms=3, color=COLORS["Random Forest"], label="Random Forest", alpha=.7)
    ax.axhline(ALERT, color="#f28e2b", ls=":", label=f"Maintenance alert threshold ({ALERT} cycles)")
    ax.set(xlabel="Test engines (sorted by true RUL)", ylabel="RUL (cycles)", title=f"{fd} – Per-engine predictions")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_per_engine.png"); plt.close(fig)

    # LSTM learning curve
    h = pd.DataFrame(hist)
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.plot(h.epoch, h.train_rmse, label="Training"); ax.plot(h.epoch, h.val_rmse, label="Validation (unseen engines)")
    ax.set(title=f"{fd} – LSTM training", xlabel="Epoch", ylabel="RMSE"); ax.legend()
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_lstm_learning_curve.png"); plt.close(fig)

    # Feature importance (permutation, Random Forest)
    last = last_cycle(te_f)
    pi = permutation_importance(rf, last[feats].to_numpy(), y_te, n_repeats=10, random_state=42, n_jobs=-1)
    imp = pd.Series(pi.importances_mean, index=feats).sort_values().tail(12)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(imp.index, imp.values, color="#59a14f")
    ax.set(title=f"{fd} – Most useful features (Random Forest, permutation)", xlabel="Drop in R² score when the feature is shuffled")
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_feature_importance.png"); plt.close(fig)
    imp.sort_values(ascending=False).round(3).to_csv(RES / f"feature_importance_{fd}.csv", header=["importance"])

    # Tracking one engine over time (LSTM)
    unit = int(rul.loc[rul.RUL.idxmin(), "unit"]) if fd else 1
    g = te_s[te_s.unit == unit].sort_values("cycle")
    rul_end = int(rul.loc[rul.unit == unit, "RUL"].iloc[0])
    true_traj = rul_end + (g.cycle.max() - g.cycle.values)
    seqs = [g[cols].to_numpy(np.float32)[i - SEQ_LEN:i] for i in range(SEQ_LEN, len(g) + 1)]
    p = np.clip(lstm_predict(model, np.stack(seqs)), 0, RUL_CAP)
    fig, ax = plt.subplots(figsize=(7, 3.4))
    ax.plot(g.cycle.values, np.minimum(true_traj, RUL_CAP), "k-", label="True RUL (capped at 125)")
    ax.plot(g.cycle.values[SEQ_LEN - 1:], p, color=COLORS["LSTM"], label="LSTM predicted RUL")
    ax.axhline(ALERT, color="#f28e2b", ls=":", label="Alert threshold")
    ax.set(title=f"{fd} – Continuous monitoring of test engine #{unit}", xlabel="Flight cycle", ylabel="RUL (cycles)")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / f"{fd}_engine_tracking.png"); plt.close(fig)


if __name__ == "__main__":
    results = {"config": {"rul_cap": RUL_CAP, "seq_len": SEQ_LEN, "alert_threshold": ALERT, "seed": 42}}
    results["FD001"] = run("FD001")
    results["FD003"] = run("FD003", make_figs=False)
    (RES / "metrics.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
    print("\nResults written to results/metrics.json")
