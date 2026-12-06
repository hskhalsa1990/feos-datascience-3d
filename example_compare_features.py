"""Compare feature sets and models on the multi-model FeOs dataset (held-out split)."""
from pathlib import Path
import sys
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

PKG = Path(__file__).resolve().parents[0]
sys.path.insert(0, str(PKG))
from features import FEATURES
from ml import REGRESSION_FEATURES
from deep_learning import fit_mlp_ensemble

OUT = PKG
df = pd.read_csv(PKG / "data_feos_multimodel.csv")
BASE = REGRESSION_FEATURES  # old 3-feature set
rows = []

def rf_eval(features, label):
    tr, te = train_test_split(df, test_size=0.2, random_state=0)
    m = RandomForestRegressor(n_estimators=300, random_state=0).fit(tr[features], tr["log_epsilon_k"])
    p = m.predict(te[features])
    rows.append({"model": f"random_forest | {label}", "r2": r2_score(te["log_epsilon_k"], p),
                 "mae": mean_absolute_error(te["log_epsilon_k"], p)})

def mlp_eval(features, label):
    _, met, best = fit_mlp_ensemble(df, features=features, tune=False)
    rows.append({"model": f"mlp_ensemble | {label}", "r2": met["r2"], "mae": met["mae"]})

rf_eval(BASE, "base 3 features")
rf_eval(FEATURES, "all features")
mlp_eval(BASE, "base 3 features")
mlp_eval(FEATURES, "all features")
res = pd.DataFrame(rows).round(4)
res.to_csv(OUT / "feature_comparison.csv", index=False)
print(res.to_string(index=False))
