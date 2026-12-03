"""LSTM model (PyTorch) for RUL prediction from sensor sequences.

Main author: Emmie (see docs/contributions.md)
"""
import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


class RULLSTM(nn.Module):
    def __init__(self, n_features: int, hidden: int = 64, layers: int = 2, dropout: float = 0.2):
        super().__init__()
        self.lstm = nn.LSTM(n_features, hidden, layers, batch_first=True, dropout=dropout)
        self.head = nn.Sequential(nn.Linear(hidden, 32), nn.ReLU(), nn.Dropout(dropout), nn.Linear(32, 1))

    def forward(self, x):
        out, _ = self.lstm(x)
        return self.head(out[:, -1, :]).squeeze(-1)


def train_lstm(X, y, X_val, y_val, epochs=60, lr=2e-3, batch=256, seed=42, verbose=True, y_scale=125.0):
    # Target scaled to [0, 1]: without this the network got stuck predicting the mean
    y, y_val = y / y_scale, y_val / y_scale
    torch.manual_seed(seed)
    np.random.seed(seed)
    model = RULLSTM(X.shape[2])
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, factor=0.5, patience=4)
    loss_fn = nn.MSELoss()
    dl = DataLoader(TensorDataset(torch.from_numpy(X), torch.from_numpy(y)), batch_size=batch, shuffle=True)
    Xv, yv = torch.from_numpy(X_val), torch.from_numpy(y_val)
    history, best, best_state, wait = [], float("inf"), None, 0
    for ep in range(epochs):
        model.train()
        tot = 0.0
        for xb, yb in dl:
            opt.zero_grad()
            loss = loss_fn(model(xb), yb)
            loss.backward()
            opt.step()
            tot += loss.item() * len(xb)
        model.eval()
        with torch.no_grad():
            val = loss_fn(model(Xv), yv).item()
        tr = tot / len(X)
        history.append({"epoch": ep + 1, "train_rmse": tr ** 0.5 * y_scale, "val_rmse": val ** 0.5 * y_scale})
        sched.step(val)
        if verbose:
            print(f"  epoch {ep+1:02d}  train RMSE {tr**0.5*y_scale:6.2f}  val RMSE {val**0.5*y_scale:6.2f}")
        if val < best:
            best, best_state, wait = val, {k: v.clone() for k, v in model.state_dict().items()}, 0
        else:
            wait += 1
            if wait >= 10:  # early stopping
                break
    model.load_state_dict(best_state)
    model.y_scale = y_scale
    return model, history


def predict(model, X) -> np.ndarray:
    model.eval()
    with torch.no_grad():
        return model(torch.from_numpy(X)).numpy() * getattr(model, "y_scale", 1.0)
