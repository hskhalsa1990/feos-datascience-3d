"""End-to-end pipeline: load -> clean -> analyse -> visualize -> ML -> DL.

Usage (from the repo folder):
    python example_run_pipeline.py [path/to/feos]
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PKG = HERE
sys.path.insert(0, str(PKG))

from cleaning import load_pure_records, clean_pure_records, flag_outliers_iqr
from analysis import write_analysis_report, key_insights
from visualization import (plot_distributions, plot_correlation_heatmap,
                                   plot_scatter, plot_model_comparison)
from ml import compare_regressors, classify_association, fit_regressor
from deep_learning import fit_mlp_ensemble

OUT = PKG
NUMERIC = ["molarweight", "m", "sigma", "epsilon_k", "log_epsilon_k"]


def main():
    import pandas as pd
    if len(sys.argv) > 1:   # optional: path to a FeOs checkout -> rebuild the dataset from its parameters/
        from dataset import build_dataset
        df, report = build_dataset(Path(sys.argv[1]), PKG / "data_pcsaft_combined.csv")
        print("Dataset build report:", report)
    else:                   # default: use the shipped, already-built dataset
        df = pd.read_csv(PKG / "data_pcsaft_combined.csv")

    outliers = flag_outliers_iqr(df, ["molarweight", "sigma", "epsilon_k"])
    print("Outliers flagged (IQR, k=3):", outliers.sum().to_dict())

    write_analysis_report(df, NUMERIC, OUT)
    df.to_csv(OUT / "out_cleaned_pcsaft.csv", index=False)
    for line in key_insights(df):
        print("-", line)

    plot_distributions(df, NUMERIC, OUT / "img_plot_distributions.png")
    plot_correlation_heatmap(df, NUMERIC, OUT / "img_plot_correlation.png")
    plot_scatter(df, "molarweight", "epsilon_k", "has_association",
                 OUT / "img_plot_epsilon_vs_molarweight.png", logy=True)

    results = compare_regressors(df)
    results.to_csv(OUT / "out_ml_regression_comparison.csv", index=False)
    plot_model_comparison(results, OUT / "img_plot_model_comparison.png", metric="test_r2")
    print("\nRegression comparison (5-fold CV):\n", results.round(3).to_string(index=False))

    clf = classify_association(df)
    print("\nAssociation classification (5-fold CV):\n", clf.round(3).to_string(index=False))

    _, rf_metrics = fit_regressor(df, "random_forest")
    print("\nRandom forest held-out metrics:", {k: round(float(v), 3) for k, v in rf_metrics.items()})

    _, mlp_metrics, mlp_best = fit_mlp_ensemble(df)
    print("Tuned MLP ensemble best params:", mlp_best)
    print("Tuned MLP ensemble held-out metrics:", {k: round(float(v), 3) for k, v in mlp_metrics.items()})
    print(f"\nOutputs written to {OUT}")


if __name__ == "__main__":
    main()
