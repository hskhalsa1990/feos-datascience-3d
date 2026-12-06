"""Matplotlib visualizations for parameter data."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless-safe
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402


def _save(fig, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_distributions(df: pd.DataFrame, columns: list[str], path: str | Path) -> Path:
    """Histogram per numeric column."""
    n = len(columns)
    cols = min(3, n)
    rows = int(np.ceil(n / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 3 * rows), squeeze=False)
    for ax, col in zip(axes.flat, columns):
        ax.hist(df[col].dropna(), bins=20, color="#4C72B0", edgecolor="white")
        ax.set_title(col)
    for ax in axes.flat[n:]:
        ax.set_visible(False)
    return _save(fig, path)


def plot_correlation_heatmap(df: pd.DataFrame, columns: list[str], path: str | Path) -> Path:
    """Annotated correlation heatmap."""
    corr = df[columns].corr()
    fig, ax = plt.subplots(figsize=(0.9 * len(columns) + 2, 0.9 * len(columns) + 1.5))
    im = ax.imshow(corr.values, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(columns)))
    ax.set_xticklabels(columns, rotation=45, ha="right")
    ax.set_yticks(range(len(columns)))
    ax.set_yticklabels(columns)
    for i in range(len(columns)):
        for j in range(len(columns)):
            ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax, label="Pearson r")
    ax.set_title("Correlation matrix")
    return _save(fig, path)


def plot_scatter(df: pd.DataFrame, x: str, y: str, hue: str | None,
                 path: str | Path, logy: bool = False) -> Path:
    """Scatter plot, optionally coloured by a boolean/categorical column."""
    fig, ax = plt.subplots(figsize=(6, 4.5))
    if hue and hue in df:
        for value, group in df.groupby(hue):
            ax.scatter(group[x], group[y], label=f"{hue}={value}", alpha=0.7, s=28)
        ax.legend()
    else:
        ax.scatter(df[x], df[y], alpha=0.7, s=28)
    if logy:
        ax.set_yscale("log")
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{y} vs {x}")
    ax.grid(alpha=0.3)
    return _save(fig, path)


def plot_model_comparison(results: pd.DataFrame, path: str | Path, metric: str = "test_r2") -> Path:
    """Bar chart of mean cross-validation score per model with error bars."""
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(results["model"], results[f"{metric}_mean"],
           yerr=results[f"{metric}_std"], capsize=4, color="#55A868")
    ax.set_ylabel(metric)
    ax.set_title("Model comparison (cross-validation)")
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    return _save(fig, path)
