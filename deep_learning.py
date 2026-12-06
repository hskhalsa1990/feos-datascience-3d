"""Deep learning models for PC-SAFT parameter prediction.

* ``fit_mlp_ensemble`` : scikit-learn MLP, tuned by CV on the training split only,
                         target-scaled, averaged over several random seeds. No extra install.
* ``fit_torch_mlp``    : PyTorch MLP with mini-batches, AdamW, cosine LR schedule,
                         dropout and early stopping. Requires ``pip install torch``.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GridSearchCV, KFold, train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from ml import REGRESSION_FEATURES


def _split(df, features, target, random_state):
    return train_test_split(df[features], df[target], test_size=0.2, random_state=random_state)


def fit_mlp_ensemble(df: pd.DataFrame, target: str = "log_epsilon_k",
                     features: list[str] | None = None, seeds=(0, 1, 2, 3, 4),
                     random_state: int = 0, tune: bool = True,
                     hidden=(64, 32), alpha: float = 1e-2):
    """Tune an MLP with grid search (training data only), then average an ensemble.

    Returns (predict_function, metrics, best_params).
    """
    features = features or REGRESSION_FEATURES
    X_train, X_test, y_train, y_test = _split(df, features, target, random_state)

    def make(hidden, alpha, seed):
        net = MLPRegressor(hidden_layer_sizes=hidden, alpha=alpha, solver="adam",
                           learning_rate_init=1e-3, max_iter=3000, early_stopping=True,
                           validation_fraction=0.15, n_iter_no_change=50,
                           random_state=seed)
        return TransformedTargetRegressor(
            regressor=make_pipeline(StandardScaler(), net),
            transformer=StandardScaler())

    # grid search over architecture and regularisation, scored by CV on training data
    base = make(hidden=(32,), alpha=1e-3, seed=random_state)
    if not tune:
        members = [make(hidden, alpha, s).fit(X_train, y_train) for s in seeds]
        def predict_fixed(new_df: pd.DataFrame):
            return np.mean([m.predict(new_df[features]) for m in members], axis=0)
        pred = predict_fixed(X_test)
        metrics = {"r2": r2_score(y_test, pred), "mae": mean_absolute_error(y_test, pred),
                   "n_members": len(members)}
        return predict_fixed, metrics, {"hidden_layer_sizes": hidden, "alpha": alpha}

    grid = GridSearchCV(
        base,
        param_grid={
            "regressor__mlpregressor__hidden_layer_sizes": [(16,), (32,), (32, 16), (64, 32)],
            "regressor__mlpregressor__alpha": [1e-4, 1e-2, 1e-1, 1.0],
        },
        cv=KFold(n_splits=5, shuffle=True, random_state=random_state),
        scoring="r2", n_jobs=1,
    )
    grid.fit(X_train, y_train)
    best = grid.best_params_
    hidden = best["regressor__mlpregressor__hidden_layer_sizes"]
    alpha = best["regressor__mlpregressor__alpha"]

    members = [make(hidden, alpha, s).fit(X_train, y_train) for s in seeds]

    def predict(new_df: pd.DataFrame):
        return np.mean([m.predict(new_df[features]) for m in members], axis=0)

    pred = predict(X_test)
    metrics = {"r2": r2_score(y_test, pred), "mae": mean_absolute_error(y_test, pred),
               "n_members": len(members), "cv_best_r2": grid.best_score_}
    return predict, metrics, {"hidden_layer_sizes": hidden, "alpha": alpha}


def get_torch_device() -> str:
    """Return 'cuda' if a CUDA GPU is usable by PyTorch, otherwise 'cpu'."""
    try:
        import torch
    except ImportError as exc:
        raise ImportError("PyTorch is not installed. Run: pip install torch") from exc
    return "cuda" if torch.cuda.is_available() else "cpu"


def fit_torch_mlp(df: pd.DataFrame, target: str = "log_epsilon_k",
                  features: list[str] | None = None, epochs: int = 500,
                  batch_size: int = 32, lr: float = 3e-3, dropout: float = 0.1,
                  patience: int = 60, random_state: int = 0):
    """PyTorch MLP with early stopping on a validation split.

    Returns (predict_function, metrics). Requires torch; raises ImportError otherwise.
    """
    try:
        import torch
        from torch import nn
    except ImportError as exc:  # pragma: no cover
        raise ImportError("PyTorch is not installed. Run: pip install torch") from exc

    features = features or REGRESSION_FEATURES
    torch.manual_seed(random_state)
    device = get_torch_device()
    X_tr, X_te, y_tr, y_te = _split(df, features, target, random_state)
    X_tr, X_va, y_tr, y_va = train_test_split(X_tr, y_tr, test_size=0.2, random_state=random_state)

    x_mu, x_sd = X_tr.mean().to_numpy(), X_tr.std().to_numpy() + 1e-8
    y_mu, y_sd = float(y_tr.mean()), float(y_tr.std()) + 1e-8

    def tx(X):
        return torch.tensor(((X.to_numpy() - x_mu) / x_sd), dtype=torch.float32, device=device)

    Xt, Xv, Xe = tx(X_tr), tx(X_va), tx(X_te)
    yt = torch.tensor(((y_tr.to_numpy() - y_mu) / y_sd), dtype=torch.float32, device=device).unsqueeze(1)
    yv = torch.tensor(((y_va.to_numpy() - y_mu) / y_sd), dtype=torch.float32, device=device).unsqueeze(1)

    net = nn.Sequential(
        nn.Linear(len(features), 64), nn.SiLU(), nn.Dropout(dropout),
        nn.Linear(64, 32), nn.SiLU(), nn.Dropout(dropout),
        nn.Linear(32, 1),
    ).to(device)
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    loss_fn = nn.MSELoss()

    best_val, best_state, wait = float("inf"), None, 0
    gen = torch.Generator().manual_seed(random_state)  # shuffling on CPU is fine
    for _ in range(epochs):
        net.train()
        perm = torch.randperm(len(Xt), generator=gen)
        for i in range(0, len(Xt), batch_size):
            idx = perm[i:i + batch_size]
            opt.zero_grad()
            loss_fn(net(Xt[idx]), yt[idx]).backward()
            opt.step()
        sched.step()
        net.eval()
        with torch.no_grad():
            val = loss_fn(net(Xv), yv).item()
        if val < best_val - 1e-6:
            best_val, wait = val, 0
            best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
        else:
            wait += 1
            if wait >= patience:
                break
    net.load_state_dict(best_state)
    net.eval()

    def predict(new_df: pd.DataFrame):
        with torch.no_grad():
            out = net(tx(new_df[features])).squeeze(1).cpu().numpy()
        return out * y_sd + y_mu

    with torch.no_grad():
        pred = net(Xe).squeeze(1).cpu().numpy() * y_sd + y_mu
    metrics = {"r2": r2_score(y_te, pred), "mae": mean_absolute_error(y_te, pred),
               "best_val_loss_scaled": best_val}
    return predict, metrics


def fit_tf_mlp(df: pd.DataFrame, target: str = "log_epsilon_k",
               features: list[str] | None = None, epochs: int = 300,
               batch_size: int = 32, lr: float = 3e-3, dropout: float = 0.1,
               patience: int = 40, random_state: int = 0):
    """Keras/TensorFlow MLP with early stopping. Requires ``pip install tensorflow``.

    Returns (predict_function, metrics). Raises ImportError with guidance if TensorFlow is missing.
    NOT run in the build environment (TensorFlow could not be installed).
    """
    try:
        import tensorflow as tf
    except ImportError as exc:
        raise ImportError("TensorFlow is not installed. Run: pip install tensorflow") from exc

    features = features or REGRESSION_FEATURES
    tf.keras.utils.set_random_seed(random_state)
    X_tr, X_te, y_tr, y_te = _split(df, features, target, random_state)
    X_tr, X_va, y_tr, y_va = train_test_split(X_tr, y_tr, test_size=0.2, random_state=random_state)

    x_mu, x_sd = X_tr.mean().to_numpy(), X_tr.std().to_numpy() + 1e-8
    y_mu, y_sd = float(y_tr.mean()), float(y_tr.std()) + 1e-8
    norm = lambda X: ((X.to_numpy() - x_mu) / x_sd).astype("float32")  # noqa: E731

    model = tf.keras.Sequential([
        tf.keras.Input(shape=(len(features),)),
        tf.keras.layers.Dense(64, activation="silu"),
        tf.keras.layers.Dropout(dropout),
        tf.keras.layers.Dense(32, activation="silu"),
        tf.keras.layers.Dropout(dropout),
        tf.keras.layers.Dense(1),
    ])
    model.compile(optimizer=tf.keras.optimizers.Adam(lr), loss="mse")
    stop = tf.keras.callbacks.EarlyStopping(patience=patience, restore_best_weights=True)
    model.fit(norm(X_tr), ((y_tr.to_numpy() - y_mu) / y_sd).astype("float32"),
              validation_data=(norm(X_va), ((y_va.to_numpy() - y_mu) / y_sd).astype("float32")),
              epochs=epochs, batch_size=batch_size, callbacks=[stop], verbose=0)

    def predict(new_df: pd.DataFrame):
        return model.predict(norm(new_df[features]), verbose=0).ravel() * y_sd + y_mu

    pred = predict(X_te)
    metrics = {"r2": r2_score(y_te, pred), "mae": mean_absolute_error(y_te, pred)}
    return predict, metrics
