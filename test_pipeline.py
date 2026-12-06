import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[0]))

from cleaning import clean_pure_records, flag_outliers_iqr  # noqa: E402
from analysis import top_correlations, missing_report  # noqa: E402
from ml import compare_regressors, classify_association, fit_regressor  # noqa: E402
from deep_learning import fit_mlp_ensemble  # noqa: E402


def make_synthetic(n=60, seed=0):
    rng = np.random.default_rng(seed)
    m = rng.uniform(1, 8, n)
    sigma = rng.uniform(2.5, 4.5, n)
    mw = m * 14 + rng.normal(0, 2, n) + 16
    eps = 150 + 40 * m + rng.normal(0, 5, n)
    assoc = np.arange(n) % 3 == 0
    return pd.DataFrame({"name": [f"s{i}" for i in range(n)], "molarweight": mw, "m": m,
                         "sigma": sigma, "epsilon_k": eps,
                         "association_sites": [[{"na": 1}] if a else [] for a in assoc]})


def test_clean_drops_bad_rows():
    synthetic = make_synthetic()
    bad = pd.DataFrame([
        {"name": "  ", "molarweight": 1, "m": 1, "sigma": 1, "epsilon_k": 1},
        {"name": "neg", "molarweight": -1, "m": 1, "sigma": 1, "epsilon_k": 1},
        {"name": "nan", "molarweight": "x", "m": 1, "sigma": 1, "epsilon_k": 1},
    ])
    out, rep = clean_pure_records(pd.concat([synthetic, bad], ignore_index=True))
    assert rep["output_rows"] == len(synthetic)
    assert "log_epsilon_k" in out and "has_association" in out


def test_outlier_flags_extreme_value():
    s = make_synthetic()
    s.loc[0, "epsilon_k"] = 1e6
    flags = flag_outliers_iqr(s, ["epsilon_k"])
    assert flags.loc[0, "epsilon_k"]


def test_missing_and_correlation():
    s = make_synthetic()
    assert missing_report(s).shape[0] == s.shape[1]
    assert len(top_correlations(s, ["molarweight", "m", "sigma"], n=2)) == 2


def test_regression_comparison_runs():
    df, _ = clean_pure_records(make_synthetic())
    res = compare_regressors(df, cv=4)
    assert set(res["model"]) == {"ridge", "random_forest", "gradient_boosting"}
    assert res["test_r2_mean"].max() > 0.5


def test_fit_regressor_and_mlp():
    df, _ = clean_pure_records(make_synthetic())
    _, m = fit_regressor(df, "ridge")
    assert m["r2"] > 0.5
    _, m2, _ = fit_mlp_ensemble(df, seeds=(0, 1))
    assert np.isfinite(m2["mae"])


def test_classification():
    df, _ = clean_pure_records(make_synthetic())
    res = classify_association(df, cv=4)
    assert set(res["model"]) == {"logistic_regression", "random_forest"}


def test_combined_dataset_builds():
    from pathlib import Path as P
    from dataset import build_dataset
    root = P(__file__).resolve().parents[2]
    if not (root / "parameters" / "pcsaft" / "gross2001.json").exists():
        return  # running outside the FeOs repo
    df, rep = build_dataset(root, P(__file__).resolve().parents[0] / "data" / "tmp_test.csv")
    assert rep["final_rows"] > 1000
    assert df["name"].is_unique
    (P(__file__).resolve().parents[0] / "data" / "tmp_test.csv").unlink()
