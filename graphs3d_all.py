"""One dark-theme example of each common 3D plot type, built from the multi-model data.

Types: scatter, line (parametric), stem, bar, histogram2d, wireframe, surface,
trisurface, contour (filled, on a 3D box), quiver (vector field), voxels, bubble.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import charts3d  # noqa: E402
from charts3d import _ax3d, _save  # noqa: E402
from themes import T  # noqa: E402


def _new(title: str):
    fig = plt.figure(figsize=(8.5, 6.5), facecolor=T["bg"])
    ax = _ax3d(fig)
    ax.set_title(title, color=T["text"], fontsize=10)
    return fig, ax


def _labels(ax, x, y, z):
    ax.set_xlabel(x, color=T["text"]); ax.set_ylabel(y, color=T["text"]); ax.set_zlabel(z, color=T["text"])


def build(df: pd.DataFrame, out: Path) -> list[Path]:
    # colours come from the active theme (see themes.apply_theme)
    d = df[df["model"] == "pcsaft"].reset_index(drop=True)
    x, y, z = d["log_molarweight"].to_numpy(), d["m"].to_numpy(), d["log_epsilon_k"].to_numpy()
    paths = []
    s = d.sample(n=min(120, len(d)), random_state=0).sort_values("log_molarweight")

    fig, ax = _new("3D scatter")
    ax.scatter(x, y, z, c=z, cmap=T["cmap"], s=14); _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "01_scatter.png"))

    fig, ax = _new("3D line (parametric curve through the data)")
    ax.plot(s["log_molarweight"], s["m"], s["log_epsilon_k"], color=T["accent"], lw=1.2)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "02_line.png"))

    fig, ax = _new("3D stem plot (every 10th substance)")
    t = d.iloc[::10]
    ax.stem(t["log_molarweight"], t["m"], t["log_epsilon_k"], linefmt=T["warm"], markerfmt="o")
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "03_stem.png"))

    fig, ax = _new("3D bar chart: counts by association and model")
    grp = d.groupby(["model", "has_association"]).size().unstack(fill_value=0)
    for i, col in enumerate(grp.columns):
        ax.bar3d(np.arange(len(grp)), np.full(len(grp), i), np.zeros(len(grp)), 0.5, 0.5,
                 grp[col].to_numpy(), color=[T["accent"], T["warm"]][i % 2], alpha=0.9)
    ax.set_xticks(range(len(grp))); ax.set_xticklabels(grp.index, fontsize=7)
    ax.set_yticks([0, 1]); ax.set_yticklabels(["non-assoc", "assoc"], fontsize=7)
    ax.set_zlabel("count", color=T["text"])
    paths.append(_save(fig, out / "04_bar3d.png"))

    fig = plt.figure(figsize=(8.5, 6.5), facecolor=T["bg"])
    ax = fig.add_subplot(111, projection="3d", facecolor=T["bg"])
    H, xe, ye = np.histogram2d(x, y, bins=14)
    xx, yy = np.meshgrid(xe[:-1], ye[:-1], indexing="ij")
    ax.bar3d(xx.ravel(), yy.ravel(), np.zeros(H.size), (xe[1]-xe[0])*0.8, (ye[1]-ye[0])*0.8,
             H.ravel(), color=plt.get_cmap(T["cmap2"])(H.ravel() / max(H.max(), 1)))
    ax.set_title("3D histogram (2D bins of log MW and m)", color=T["text"], fontsize=10)
    _labels(ax, "log MW", "m", "count"); ax.tick_params(colors="#bbb", labelsize=7)
    paths.append(_save(fig, out / "05_histogram2d.png"))

    fig, ax = _new("3D wireframe (fitted quadratic trend)")
    A = np.column_stack([np.ones_like(x), x, y, x**2, y**2, x*y])
    coef, *_ = np.linalg.lstsq(A, z, rcond=None)
    gx, gy = np.meshgrid(np.linspace(x.min(), x.max(), 30), np.linspace(y.min(), y.max(), 30))
    gz = coef[0] + coef[1]*gx + coef[2]*gy + coef[3]*gx**2 + coef[4]*gy**2 + coef[5]*gx*gy
    ax.plot_wireframe(gx, gy, gz, color=T["accent"], lw=0.6, rstride=2, cstride=2)
    ax.scatter(x, y, z, c=T["warm"], s=6)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "06_wireframe.png"))

    fig, ax = _new("3D surface (smoothed grid)")
    surf = ax.plot_surface(gx, gy, gz, cmap=T["cmap2"], linewidth=0, antialiased=True)
    _labels(ax, "log MW", "m", "log eps")
    fig.colorbar(surf, ax=ax, shrink=0.5).ax.tick_params(colors="#bbb")
    paths.append(_save(fig, out / "07_surface.png"))

    fig, ax = _new("3D trisurface (unstructured data)")
    ax.plot_trisurf(x, y, z, cmap=T["cmap"], linewidth=0.1, alpha=0.95)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "08_trisurface.png"))

    fig, ax = _new("3D filled contours on the floor and back wall")
    ax.plot_surface(gx, gy, gz, cmap=T["cmap"], alpha=0.35, linewidth=0)
    cf = ax.contourf(gx, gy, gz, zdir="z", offset=gz.min(), levels=14, cmap=T["cmap2"])
    ax.contourf(gx, gy, gz, zdir="x", offset=x.min(), levels=14, cmap=T["cool"], alpha=0.7)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "09_contourf3d.png"))

    fig, ax = _new("3D quiver (gradient of the fitted trend)")
    qx, qy = np.meshgrid(np.linspace(x.min(), x.max(), 8), np.linspace(y.min(), y.max(), 8))
    gxz = coef[1] + 2*coef[3]*qx + coef[5]*qy
    gyz = coef[2] + 2*coef[4]*qy + coef[5]*qx
    qz = coef[0] + coef[1]*qx + coef[2]*qy + coef[3]*qx**2 + coef[4]*qy**2 + coef[5]*qx*qy
    ax.quiver(qx, qy, qz, gxz, gyz, np.zeros_like(qz), length=0.25, normalize=True, arrow_length_ratio=0.35,
              color=T["accent"], linewidth=0.9)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "10_quiver.png"))

    fig = plt.figure(figsize=(8.5, 6.5), facecolor=T["bg"])
    ax = fig.add_subplot(111, projection="3d", facecolor=T["bg"])
    n = 6
    filled = np.zeros((n, n, n), dtype=bool)
    grid = np.indices((n, n, n))
    filled[(grid[0] + grid[1] + grid[2]) % 3 != 0] = True
    cols = plt.get_cmap(T["cmap"])(grid[0] / n)
    ax.voxels(filled, facecolors=cols, edgecolor=T["grid"])
    ax.set_title("3D voxels (illustrative occupancy grid)", color=T["text"], fontsize=10)
    paths.append(_save(fig, out / "11_voxels.png"))

    fig, ax = _new("3D bubble chart (size = sigma, colour = association)")
    size = 8 + 60 * (d["sigma"] - d["sigma"].min()) / np.ptp(d["sigma"])
    ax.scatter(x, y, z, s=size, c=d["has_association"].astype(int), cmap=T["cool"], alpha=0.7)
    _labels(ax, "log MW", "m", "log eps")
    paths.append(_save(fig, out / "12_bubble.png"))
    return paths


def render_all(csv_path: str | Path, outdir: str | Path) -> list[Path]:
    return build(pd.read_csv(csv_path), Path(outdir))
