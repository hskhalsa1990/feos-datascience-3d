"""Predict PC-SAFT epsilon_k (K) for a named substance or from custom segment parameters.

Model: random forest on FEATURES, trained on the multi-model dataset.
Note: a name found in the training data gets an in-sample prediction, not a fair test.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

from features import FEATURES

DATA = Path(__file__).resolve().parent / "data_feos_multimodel.csv"


def train(csv_path: str | Path = DATA, random_state: int = 0) -> RandomForestRegressor:
    df = pd.read_csv(csv_path)
    return RandomForestRegressor(n_estimators=400, random_state=random_state).fit(
        df[FEATURES], df["log_epsilon_k"])


def predict_custom(model, molarweight: float, m: float, sigma: float,
                   model_type: str = "pcsaft", n_assoc_sites: int = 0,
                   assoc_kappa: float = 0.0, assoc_epsilon: float = 0.0,
                   lr: float = 0.0, la: float = 0.0) -> float:
    """Return predicted epsilon_k in K from segment parameters."""
    row = {
        "log_molarweight": np.log10(molarweight), "m": m, "sigma": sigma,
        "n_assoc_sites": n_assoc_sites, "assoc_kappa_mean": assoc_kappa,
        "assoc_epsilon_mean": assoc_epsilon, "lr": lr, "la": la,
        "is_pcsaft": int(model_type == "pcsaft"),
        "is_saftvrmie": int(model_type == "saftvrmie"),
        "is_saftvrqmie": int(model_type == "saftvrqmie"),
    }
    return float(10 ** model.predict(pd.DataFrame([row])[FEATURES])[0])


def predict_named(model, name: str, csv_path: str | Path = DATA) -> dict:
    """Look up a substance by name and return predicted and stored epsilon_k."""
    df = pd.read_csv(csv_path)
    hit = df[df["name"].str.lower() == name.strip().lower()]
    if hit.empty:
        raise KeyError(f"'{name}' is not in the dataset; use predict_custom with its parameters")
    r = hit.iloc[0]
    pred = float(10 ** model.predict(hit[FEATURES].iloc[[0]])[0])
    return {"name": r["name"], "model": r["model"], "predicted_epsilon_k": round(pred, 2),
            "stored_epsilon_k": float(r["epsilon_k"]), "note": "in-sample (name is in training data)"}
