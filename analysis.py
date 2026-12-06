"""Data analyst helpers: summaries, correlations, insights and reports."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """Count and percentage of missing values per column."""
    missing = df.isna().sum()
    return pd.DataFrame({
        "missing": missing,
        "missing_pct": (missing / len(df) * 100).round(2),
    }).sort_values("missing", ascending=False)


def numeric_summary(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Descriptive statistics plus skewness for numeric columns."""
    desc = df[columns].describe().T
    desc["skew"] = df[columns].skew()
    return desc.round(4)


def top_correlations(df: pd.DataFrame, columns: list[str], n: int = 5) -> pd.DataFrame:
    """Strongest pairwise Pearson correlations (absolute value), without duplicates."""
    corr = df[columns].corr()
    pairs = []
    for i, a in enumerate(columns):
        for b in columns[i + 1:]:
            pairs.append((a, b, corr.loc[a, b]))
    result = pd.DataFrame(pairs, columns=["feature_a", "feature_b", "correlation"])
    result["abs_correlation"] = result["correlation"].abs()
    return result.sort_values("abs_correlation", ascending=False).head(n).reset_index(drop=True)


def group_summary(df: pd.DataFrame, by: str, columns: list[str]) -> pd.DataFrame:
    """Mean and count of numeric columns grouped by a categorical column."""
    return df.groupby(by)[columns].agg(["mean", "count"]).round(3)


def key_insights(df: pd.DataFrame) -> list[str]:
    """Plain-language findings a data analyst would highlight."""
    insights = [f"Dataset contains {len(df)} substances."]
    if "has_association" in df:
        n_assoc = int(df["has_association"].sum())
        insights.append(
            f"{n_assoc} substances ({n_assoc / len(df):.0%}) have association sites (e.g. hydrogen bonding)."
        )
    heaviest = df.nlargest(1, "molarweight")
    lightest = df.nsmallest(1, "molarweight")
    if len(heaviest):
        insights.append(
            f"Heaviest: {heaviest['name'].iloc[0]} ({heaviest['molarweight'].iloc[0]:.1f} g/mol); "
            f"lightest: {lightest['name'].iloc[0]} ({lightest['molarweight'].iloc[0]:.1f} g/mol)."
        )
    corr = df[["molarweight", "m", "sigma", "epsilon_k"]].corr()["molarweight"].drop("molarweight")
    insights.append(
        f"Molar weight correlates with chain length m (r={corr['m']:.2f}) "
        f"and segment size sigma (r={corr['sigma']:.2f})."
    )
    return insights


def write_analysis_report(df: pd.DataFrame, columns: list[str], outdir: str | Path) -> Path:
    """Write CSV tables and a Markdown summary report to ``outdir``."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    summary = numeric_summary(df, columns)
    missing = missing_report(df)
    corr = top_correlations(df, columns)
    summary.to_csv(outdir / "numeric_summary.csv")
    missing.to_csv(outdir / "missing_values.csv")
    corr.to_csv(outdir / "top_correlations.csv", index=False)

    lines = ["# Data analysis report", "", "## Key insights"]
    lines += [f"- {text}" for text in key_insights(df)]
    lines += ["", "## Numeric summary", "", summary.to_string()]
    lines += ["", "## Strongest correlations", "", corr.to_string(index=False)]
    report = outdir / "report.md"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report
