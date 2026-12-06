import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[0]))
from features import _assoc_features, FEATURES  # noqa: E402


def test_assoc_features_empty_and_filled():
    assert _assoc_features(None)["n_assoc_sites"] == 0
    assert _assoc_features([])["assoc_kappa_mean"] == 0.0
    f = _assoc_features([{"kappa_ab": 0.1, "epsilon_k_ab": 100.0},
                         {"kappa_ab": 0.3, "epsilon_k_ab": 300.0}])
    assert f["n_assoc_sites"] == 2
    assert np.isclose(f["assoc_kappa_mean"], 0.2)
    assert np.isclose(f["assoc_epsilon_mean"], 200.0)


def test_feature_list_has_no_duplicates_and_known_columns():
    assert len(FEATURES) == len(set(FEATURES))
    assert "log_molarweight" in FEATURES and "is_pcsaft" in FEATURES


def test_multimodel_dataset_if_repo_present():
    root = Path(__file__).resolve().parents[2]
    csv = Path(__file__).resolve().parents[0] / "data" / "feos_multimodel.csv"
    if not csv.exists():
        return
    df = pd.read_csv(csv)
    assert set(df["model"]) >= {"pcsaft", "saftvrmie"}
    assert (df["molarweight"] > 0).all()
    assert df[["is_pcsaft", "is_saftvrmie", "is_saftvrqmie"]].sum(axis=1).eq(1).all()


def test_tf_mlp_missing_gives_clear_error():
    import importlib.util
    from deep_learning import fit_tf_mlp
    if importlib.util.find_spec("tensorflow") is not None:
        return  # TensorFlow installed: the real model is not exercised by this test
    df = pd.DataFrame({"log_epsilon_k": [1.0] * 10, "log_molarweight": [1.0] * 10,
                       "m": [1.0] * 10, "sigma": [1.0] * 10})
    try:
        fit_tf_mlp(df)
    except ImportError as exc:
        assert "pip install tensorflow" in str(exc)
    else:
        raise AssertionError("expected ImportError when TensorFlow is missing")
