"""Cross-validated comparison of more regressors on the multi-model dataset.

Adds SVR (RBF kernel) and k-nearest neighbours to the random forest and MLP results.
Output: out_extra_models.csv
"""
from pathlib import Path
import sys

import pandas as pd
from sklearn.model_selection import KFold, cross_validate
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor

PKG = Path(__file__).resolve().parents[0]
sys.path.insert(0, str(PKG))
from features import FEATURES  # noqa: E402

df = pd.read_csv(PKG / "data_feos_multimodel.csv")
X, y = df[FEATURES], df["log_epsilon_k"]
cv = KFold(5, shuffle=True, random_state=0)
models = {
    "random_forest": RandomForestRegressor(n_estimators=300, random_state=0),
    "svr_rbf": make_pipeline(StandardScaler(), SVR(C=10.0, epsilon=0.01, gamma="scale")),
    "knn_k7": make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=7, weights="distance")),
}
rows = []
for name, model in models.items():
    s = cross_validate(model, X, y, cv=cv, scoring=["r2", "neg_mean_absolute_error"])
    rows.append({"model": name,
                 "cv_r2_mean": s["test_r2"].mean(), "cv_r2_std": s["test_r2"].std(),
                 "cv_mae_mean": -s["test_neg_mean_absolute_error"].mean()})
out = pd.DataFrame(rows).sort_values("cv_r2_mean", ascending=False).round(4)
out.to_csv(PKG / "out_extra_models.csv", index=False)
print(out.to_string(index=False))
