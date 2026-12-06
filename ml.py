"""Classical machine learning with scikit-learn.

Two tasks are provided:
* regression      : predict log10(epsilon_k) from molecular-size parameters
* classification  : predict whether a substance has association sites
"""
from __future__ import annotations

import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import KFold, StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

REGRESSION_FEATURES = ["log_molarweight", "m", "sigma"]
CLASSIFICATION_FEATURES = ["log_molarweight", "m", "sigma", "log_epsilon_k"]


def regression_models(random_state: int = 0) -> dict:
    return {
        "ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "random_forest": make_pipeline(StandardScaler(),
                                       RandomForestRegressor(n_estimators=300, random_state=random_state)),
        "gradient_boosting": make_pipeline(StandardScaler(),
                                           GradientBoostingRegressor(random_state=random_state)),
    }


def compare_regressors(df: pd.DataFrame, target: str = "log_epsilon_k",
                       features: list[str] | None = None, cv: int = 5,
                       random_state: int = 0) -> pd.DataFrame:
    """Cross-validated comparison of regression models."""
    features = features or REGRESSION_FEATURES
    X, y = df[features], df[target]
    if len(df) < cv:
        raise ValueError(f"Need at least {cv} rows for {cv}-fold CV, got {len(df)}")
    splitter = KFold(n_splits=cv, shuffle=True, random_state=random_state)
    rows = []
    for name, model in regression_models(random_state).items():
        scores = cross_validate(model, X, y, cv=splitter,
                                scoring=["r2", "neg_mean_absolute_error"])
        rows.append({
            "model": name,
            "test_r2_mean": scores["test_r2"].mean(),
            "test_r2_std": scores["test_r2"].std(),
            "test_mae_mean": -scores["test_neg_mean_absolute_error"].mean(),
            "test_mae_std": scores["test_neg_mean_absolute_error"].std(),
        })
    return pd.DataFrame(rows).sort_values("test_r2_mean", ascending=False).reset_index(drop=True)


def fit_regressor(df: pd.DataFrame, name: str = "random_forest", target: str = "log_epsilon_k",
                  features: list[str] | None = None, random_state: int = 0):
    """Fit a regressor on a train split and return (model, metrics on held-out split)."""
    features = features or REGRESSION_FEATURES
    X_train, X_test, y_train, y_test = train_test_split(
        df[features], df[target], test_size=0.25, random_state=random_state)
    model = regression_models(random_state)[name]
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = {"r2": r2_score(y_test, pred), "mae": mean_absolute_error(y_test, pred),
               "n_train": len(X_train), "n_test": len(X_test)}
    return model, metrics


def classify_association(df: pd.DataFrame, features: list[str] | None = None,
                         cv: int = 5, random_state: int = 0) -> pd.DataFrame:
    """Cross-validated classifiers predicting ``has_association``."""
    features = features or CLASSIFICATION_FEATURES
    X, y = df[features], df["has_association"].astype(int)
    if y.nunique() < 2:
        raise ValueError("Classification needs both associating and non-associating substances")
    min_class = int(y.value_counts().min())
    folds = min(cv, min_class)
    if folds < 2:
        raise ValueError("Not enough samples in the minority class for cross-validation")
    splitter = StratifiedKFold(n_splits=folds, shuffle=True, random_state=random_state)
    models = {
        "logistic_regression": make_pipeline(StandardScaler(),
                                             LogisticRegression(max_iter=1000, class_weight="balanced")),
        "random_forest": RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                                random_state=random_state),
    }
    rows = []
    for name, model in models.items():
        scores = cross_validate(model, X, y, cv=splitter, scoring=["accuracy", "f1"])
        rows.append({
            "model": name,
            "accuracy_mean": scores["test_accuracy"].mean(),
            "f1_mean": scores["test_f1"].mean(),
            "f1_std": scores["test_f1"].std(),
        })
    return pd.DataFrame(rows).sort_values("f1_mean", ascending=False).reset_index(drop=True)
