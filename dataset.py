"""Build the bundled combined PC-SAFT dataset from the FeOs parameter files."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from cleaning import load_pure_records, clean_pure_records

SOURCES = [
    "parameters/pcsaft/gross2001.json",
    "parameters/pcsaft/gross2002.json",
    "parameters/pcsaft/gross2006.json",
    "parameters/pcsaft/loetgeringlin2015_homo.json",
    "parameters/pcsaft/loetgeringlin2018.json",
    "parameters/pcsaft/rehner2020.json",
    "parameters/pcsaft/rehner2023_homo.json",
    "parameters/pcsaft/esper2023.json",
]

KEEP = ["name", "cas", "formula", "molarweight", "m", "sigma", "epsilon_k",
        "log_epsilon_k", "log_molarweight", "sigma_cubed", "has_association", "source_file"]


def build_dataset(feos_root: str | Path, out_csv: str | Path) -> tuple[pd.DataFrame, dict]:
    """Combine, clean and deduplicate the source files; write a CSV dataset."""
    root = Path(feos_root)
    raw = load_pure_records([root / s for s in SOURCES if (root / s).exists()])
    df, report = clean_pure_records(raw)
    # keep the first occurrence of each substance name across sources
    before = len(df)
    df = df.drop_duplicates(subset=["name"], keep="first")
    report["dropped_same_name_across_sources"] = before - len(df)
    cols = [c for c in KEEP if c in df.columns]
    df = df[cols].reset_index(drop=True)
    report["final_rows"] = len(df)
    out_csv = Path(out_csv)
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    return df, report
