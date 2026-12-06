"""Tune the scikit-learn MLP on the multi-model feature set and test blending with a forest.

No torch needed. Results: out_dl_tuning.csv and printed summary.
Usage: python3 examples/tune_dl.py
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GridSearchCV, KFold, train_test_split

PKG = Path(__file__).resolve().parents[0]
sys.path.insert(0, str(PKG))
from features import FEATURES  # noqa: E402
from deep_learning import fit_mlp_ensemble  # noqa: E402
from deep_learning import TransformedTargetRegressor, make_pipeline, StandardScaler, MLPRegressor  # noqa: E402

TARGET = "log_epsilon_k"
df = pd.read_csv(PKG / "data_feos_multimodel.csv")
tr, te = train_test_split(df, test_size=0.2, random_state=0)
X_tr, y_tr = tr[FEATURES], tr[TARGET]
X_te, y_te = te[FEATURES], te[TARGET]

def net(hidden, alpha, seed=0):
    return TransformedTargetRegressor(
        regressor=make_pipeline(StandardScaler(), MLPRegressor(
            hidden_layer_sizes=hidden, alpha=alpha, max_iter=3000, early_stopping=True,
            validation_fraction=0.15, n_iter_no_change=50, random_state=seed)),
        transformer=StandardScaler())

grid = GridSearchCV(
    net((64, 32), 1e-2),
    param_grid={
        "regressor__mlpregressor__hidden_layer_sizes": [(32,), (64, 32), (128, 64), (64, 32, 16)],
        "regressor__mlpregressor__alpha": [1e-3, 1e-2, 1e-1],
    },
    cv=KFold(5, shuffle=True, random_state=0), scoring="r2", n_jobs=1)
grid.fit(X_tr, y_tr)
tuning = pd.DataFrame(grid.cv_results_)[[
    "param_regressor__mlpregressor__hidden_layer_sizes",
    "param_regressor__mlpregressor__alpha", "mean_test_score", "std_test_score"]]
tuning.columns = ["hidden", "alpha", "cv_r2_mean", "cv_r2_std"]
tuning = tuning.sort_values("cv_r2_mean", ascending=False).round(4)
tuning.to_csv(PKG / "out_dl_tuning.csv", index=False)
print(tuning.head(6).to_string(index=False))

best = grid.best_params_
hidden = best["regressor__mlpregressor__hidden_layer_sizes"]
alpha = best["regressor__mlpregressor__alpha"]
members = [net(hidden, alpha, s).fit(X_tr, y_tr) for s in range(5)]
mlp_pred = np.mean([m.predict(X_te) for m in members], axis=0)

rf = RandomForestRegressor(n_estimators=300, random_state=0).fit(X_tr, y_tr)
rf_pred = rf.predict(X_te)
blend_pred = 0.7 * mlp_pred + 0.3 * rf_pred

rows = []
for name, p in [("mlp_tuned_ensemble", mlp_pred), ("random_forest", rf_pred), ("blend 0.7 mlp + 0.3 rf", blend_pred)]:
    rows.append({"model": name, "r2": round(r2_score(y_te, p), 4),
                 "mae": round(mean_absolute_error(y_te, p), 4)})
summary = pd.DataFrame(rows)
summary.to_csv(PKG / "out_dl_comparison.csv", index=False)
print("\nBest architecture:", hidden, "alpha", alpha)
print(summary.to_string(index=False))
