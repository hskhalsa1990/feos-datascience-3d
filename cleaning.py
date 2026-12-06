"""Data loading and cleaning for FeOs pure-component parameter files."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

REQUIRED_NUMERIC = ["molarweight", "m", "sigma", "epsilon_k"]
POSITIVE_ONLY = ["molarweight", "m", "sigma", "epsilon_k"]


def load_pure_records(paths: Iterable[str | Path]) -> pd.DataFrame:
    """Read one or more pure-record JSON files into a flat DataFrame.

    Nested ``identifier`` fields are flattened (``identifier.name`` -> ``name``).
    A ``source_file`` column records where each row came from.
    """
    frames = []
    for path in paths:
        path = Path(path)
        records = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(records, list):
            raise ValueError(f"{path} must contain a JSON list of records")
        df = pd.json_normalize(records)
        df["source_file"] = path.name
        frames.append(df)
    if not frames:
        raise ValueError("No input files given")
    df = pd.concat(frames, ignore_index=True)
    df = df.rename(columns={"identifier.name": "name", "identifier.cas": "cas",
                            "identifier.formula": "formula"})
    return df


def clean_pure_records(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean a raw pure-record DataFrame.

    Steps: trim names, coerce numerics, drop rows with missing required values,
    drop physically impossible (non-positive) values, drop duplicate substances,
    and add derived feature columns.

    Returns the cleaned DataFrame and a report dict with row counts per step.
    """
    report = {"input_rows": len(df)}
    out = df.copy()

    if "name" not in out:
        raise ValueError("Expected a 'name' column (identifier.name)")
    out["name"] = out["name"].astype("string").str.strip()
    out["name"] = out["name"].replace("", pd.NA)  # blank names count as missing

    for col in REQUIRED_NUMERIC:
        if col not in out:
            raise ValueError(f"Missing required column: {col}")
        out[col] = pd.to_numeric(out[col], errors="coerce")

    before = len(out)
    out = out.dropna(subset=["name"] + REQUIRED_NUMERIC)
    report["dropped_missing_or_nonnumeric"] = before - len(out)

    before = len(out)
    mask = np.ones(len(out), dtype=bool)
    for col in POSITIVE_ONLY:
        mask &= out[col].to_numpy() > 0
    out = out[mask]
    report["dropped_non_positive"] = before - len(out)

    before = len(out)
    out = out.drop_duplicates(subset=["name", "molarweight", "m", "sigma", "epsilon_k"])
    report["dropped_duplicates"] = before - len(out)

    out = out.reset_index(drop=True)
    out = add_derived_features(out)
    report["output_rows"] = len(out)
    return out, report


def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add physically motivated and ML-friendly columns."""
    out = df.copy()
    out["log_epsilon_k"] = np.log10(out["epsilon_k"])
    out["sigma_cubed"] = out["sigma"] ** 3           # proportional to segment volume
    out["log_molarweight"] = np.log10(out["molarweight"])
    if "association_sites" in out:
        out["has_association"] = out["association_sites"].apply(
            lambda s: isinstance(s, list) and len(s) > 0
        )
    else:
        out["has_association"] = False
    return out


def flag_outliers_iqr(df: pd.DataFrame, columns: list[str], k: float = 3.0) -> pd.DataFrame:
    """Return a boolean DataFrame marking values outside Tukey fences (k * IQR)."""
    flags = pd.DataFrame(False, index=df.index, columns=columns)
    for col in columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        flags[col] = (df[col] < q1 - k * iqr) | (df[col] > q3 + k * iqr)
    return flags
