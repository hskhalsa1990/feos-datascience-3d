"""Multi-model dataset with richer features (association details, chain info, model type)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from cleaning import load_pure_records, clean_pure_records

PCSAFT_SOURCES = [
    "parameters/pcsaft/gross2001.json", "parameters/pcsaft/gross2002.json",
    "parameters/pcsaft/gross2006.json", "parameters/pcsaft/loetgeringlin2015_homo.json",
    "parameters/pcsaft/loetgeringlin2018.json", "parameters/pcsaft/rehner2020.json",
    "parameters/pcsaft/rehner2023_homo.json", "parameters/pcsaft/esper2023.json",
]
OTHER_SOURCES = {
    "saftvrmie": "parameters/saftvrmie/lafitte2013.json",
    "saftvrqmie": "parameters/saftvrqmie/hammer2023.json",
}
FEATURES = [
    "log_molarweight", "m", "sigma", "n_assoc_sites", "assoc_kappa_mean",
    "assoc_epsilon_mean", "lr", "la", "is_pcsaft", "is_saftvrmie", "is_saftvrqmie",
]


def _assoc_features(sites) -> dict:
    """Summarise association sites (list of dicts) into numeric features."""
    if not isinstance(sites, list) or not sites:
        return {"n_assoc_sites": 0, "assoc_kappa_mean": 0.0, "assoc_epsilon_mean": 0.0}
    kappa = [float(s.get("kappa_ab", 0.0)) for s in sites]
    eps = [float(s.get("epsilon_k_ab", 0.0)) for s in sites]
    return {"n_assoc_sites": len(sites),
            "assoc_kappa_mean": float(np.mean(kappa)),
            "assoc_epsilon_mean": float(np.mean(eps))}


def build_multimodel(feos_root: str | Path, out_csv: str | Path | None = None) -> pd.DataFrame:
    root = Path(feos_root)
    # PC-SAFT: keep association details
    raw = load_pure_records([root / s for s in PCSAFT_SOURCES if (root / s).exists()])
    df, _ = clean_pure_records(raw)
    df = df.drop_duplicates(subset=["name"], keep="first").reset_index(drop=True)
    assoc = pd.DataFrame([_assoc_features(s) for s in df.get("association_sites", [None] * len(df))])
    df = pd.concat([df, assoc], axis=1)
    df["model"] = "pcsaft"
    df["lr"] = 0.0
    df["la"] = 0.0
    df = df.assign(is_pcsaft=1, is_saftvrmie=0, is_saftvrqmie=0)
    frames = [df]

    for model, rel in OTHER_SOURCES.items():
        p = root / rel
        if not p.exists():
            continue
        o, _ = clean_pure_records(load_pure_records([p]))
        o = o.drop_duplicates(subset=["name"], keep="first").reset_index(drop=True)
        o["model"] = model
        o["n_assoc_sites"] = 0
        o["assoc_kappa_mean"] = 0.0
        o["assoc_epsilon_mean"] = 0.0
        o["has_association"] = False
        o["lr"] = o["lr"].astype(float)
        o["la"] = o["la"].astype(float)
        o = o.assign(is_pcsaft=0, is_saftvrmie=int(model == "saftvrmie"),
                     is_saftvrqmie=int(model == "saftvrqmie"))
        frames.append(o)

    out = pd.concat(frames, ignore_index=True)
    out["has_association"] = out["has_association"].astype(bool)
    keep = ["name", "model", "molarweight", "m", "sigma", "epsilon_k", "log_epsilon_k",
            "log_molarweight", "has_association", "n_assoc_sites", "assoc_kappa_mean",
            "assoc_epsilon_mean", "lr", "la", "is_pcsaft", "is_saftvrmie", "is_saftvrqmie"]
    out = out[[c for c in keep if c in out.columns]]
    if out_csv is not None:
        Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(out_csv, index=False)
    return out
