"""Static, dark-theme 3D charts (PNG): bars, binned surfaces, trisurfaces, projections."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

DARK = "#0f1116"
TXT = "#e6e6e6"
PANE = (0.07, 0.08, 0.10, 1.0)
GRID = "#555"


def _T():
    from themes import T
    return T


def _ax3d(fig, pos=111):
    ax = fig.add_subplot(pos, projection="3d", facecolor=DARK)
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.set_pane_color(PANE)
        a.label.set_color(TXT)
        a.line.set_color(GRID)
    ax.tick_params(colors="#bbb", labelsize=7)
    return ax


def _save(fig, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160, facecolor=_T()["bg"], bbox_inches="tight")
    plt.close(fig)
    return path


def bar3d_models(df: pd.DataFrame, out: Path) -> Path:
    """3D bars: count of substances per molar-weight bin (x) and model (y)."""
    bins = np.linspace(df["molarweight"].min(), df["molarweight"].max(), 13)
    df = df.assign(bin=pd.cut(df["molarweight"], bins, labels=False))
    models = sorted(df["model"].unique())
    fig = plt.figure(figsize=(9, 6.5), facecolor=_T()["bg"])
    ax = _ax3d(fig)
    colors = plt.get_cmap(_T()["cmap"])(np.linspace(0.15, 0.9, len(models)))
    for j, (model, col) in enumerate(zip(models, colors)):
        counts = df[df["model"] == model].groupby("bin").size().reindex(range(12), fill_value=0)
        ax.bar3d(np.arange(12), np.full(12, j), np.zeros(12), 0.6, 0.6, counts.values,
                 color=col, alpha=0.9, shade=True)
    ax.set_xticks(range(0, 12, 2))
    ax.set_xticklabels([f"{bins[i]:.0f}" for i in range(0, 12, 2)], fontsize=7)
    ax.set_yticks(range(len(models)))
    ax.set_yticklabels(models, fontsize=7)
    ax.set_xlabel("molar weight (g/mol)", color=TXT)
    ax.set_zlabel("count", color=TXT)
    ax.set_title("Substances per molar-weight bin and model", color=TXT)
    ax.view_init(elev=28, azim=-55)
    return _save(fig, out / "bar3d_models.png")


def binned_surface(df: pd.DataFrame, out: Path) -> Path:
    """Smooth surface of mean log(epsilon_k) over log molar weight and chain length m.

    Coarse bins give the means; gaps are filled by linear interpolation so the surface is continuous.
    """
    from scipy.interpolate import griddata

    d = df[df["model"] == "pcsaft"].copy()
    d["xb"] = pd.cut(d["log_molarweight"], 10)
    d["yb"] = pd.cut(d["m"], 10)
    g = d.groupby(["yb", "xb"], observed=False)["log_epsilon_k"].agg(["mean", "size"])
    g = g[g["size"] > 0].reset_index()
    px = np.array([iv.mid for iv in g["xb"]])
    py = np.array([iv.mid for iv in g["yb"]])
    pz = g["mean"].to_numpy()
    X, Y = np.meshgrid(np.linspace(px.min(), px.max(), 60), np.linspace(py.min(), py.max(), 60))
    Z = griddata((px, py), pz, (X, Y), method="linear")
    fig = plt.figure(figsize=(9, 6.5), facecolor=_T()["bg"])
    ax = _ax3d(fig)
    surf = ax.plot_surface(X, Y, Z, cmap=_T()["cmap2"], linewidth=0, antialiased=True, alpha=0.95)
    ax.scatter(px, py, pz, c="#7fd6ff", s=18, depthshade=False)
    ax.set_xlabel("log molar weight", color=TXT)
    ax.set_ylabel("chain length m", color=TXT)
    ax.set_zlabel("mean log epsilon_k", color=TXT)
    ax.set_title("PC-SAFT: mean log epsilon_k over molar weight and chain length", color=TXT, fontsize=10)
    fig.colorbar(surf, ax=ax, shrink=0.55, pad=0.1).ax.tick_params(colors="#bbb")
    ax.view_init(elev=30, azim=-130)
    return _save(fig, out / "binned_surface_pcsaft.png")


def trisurface_eps(df: pd.DataFrame, out: Path) -> Path:
    """Triangulated surface of log(epsilon_k) over (m, sigma) with contour projection."""
    d = df[df["model"] == "pcsaft"]
    fig = plt.figure(figsize=(9, 6.5), facecolor=_T()["bg"])
    ax = _ax3d(fig)
    tri = ax.plot_trisurf(d["m"], d["sigma"], d["log_epsilon_k"], cmap=_T()["cmap"],
                          linewidth=0.1, antialiased=True, alpha=0.9)
    ax.tricontour(d["m"], d["sigma"], d["log_epsilon_k"], zdir="z",
                  offset=d["log_epsilon_k"].min(), levels=12, cmap=_T()["cool"], alpha=0.7)
    ax.set_xlabel("chain length m", color=TXT)
    ax.set_ylabel("sigma (A)", color=TXT)
    ax.set_zlabel("log epsilon_k", color=TXT)
    ax.set_title("PC-SAFT triangulated surface with contour floor", color=TXT, fontsize=10)
    fig.colorbar(tri, ax=ax, shrink=0.55, pad=0.1).ax.tick_params(colors="#bbb")
    ax.view_init(elev=24, azim=-60)
    return _save(fig, out / "trisurface_m_sigma.png")


def scatter_projections(df: pd.DataFrame, out: Path) -> Path:
    """3D scatter with projections drawn on the three back walls."""
    d = df[df["model"] == "pcsaft"]
    fig = plt.figure(figsize=(9, 6.5), facecolor=_T()["bg"])
    ax = _ax3d(fig)
    x, y, z = d["log_molarweight"], d["m"], d["log_epsilon_k"]
    c = d["has_association"].astype(int)
    ax.scatter(x, y, z, c=c, cmap=_T()["cool"], s=14, alpha=0.85)
    ax.scatter(x, np.full(len(x), y.max()), z, c="#334", s=4, alpha=0.3)
    ax.scatter(np.full(len(x), x.min()), y, z, c="#334", s=4, alpha=0.3)
    ax.scatter(x, y, np.full(len(x), z.min()), c="#334", s=4, alpha=0.3)
    ax.set_xlabel("log molar weight", color=TXT)
    ax.set_ylabel("m", color=TXT)
    ax.set_zlabel("log epsilon_k", color=TXT)
    ax.set_title("PC-SAFT with floor/wall projections (cyan = associating)", color=TXT, fontsize=10)
    ax.view_init(elev=20, azim=-45)
    return _save(fig, out / "scatter_projections.png")


def render_all(csv_path: str | Path, outdir: str | Path) -> list[Path]:
    df = pd.read_csv(csv_path)
    out = Path(outdir)
    return [bar3d_models(df, out), binned_surface(df, out),
            trisurface_eps(df, out), scatter_projections(df, out)]
