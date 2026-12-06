"""Styled 3D diagrams: model prediction surfaces, residual clouds, and a dark-theme scatter.

Every diagram is an animated GIF with a full 360-degree rotation.
"""
from __future__ import annotations

import io
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from PIL import Image  # noqa: E402
from sklearn.ensemble import RandomForestRegressor  # noqa: E402

DARK = "#0f1116"


def _T():
    from themes import T
    return T
TARGET = "log_epsilon_k"


def _frames_to_gif(draw_frame, out_path: Path, frames: int = 36, fps: int = 12) -> Path:
    images = []
    for i in range(frames):
        fig = plt.figure(figsize=(6.4, 5.4), dpi=80, facecolor=_T()["bg"])
        ax = fig.add_subplot(111, projection="3d", facecolor=_T()["bg"])
        draw_frame(fig, ax, azim=360.0 * i / frames)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", facecolor=_T()["bg"])
        plt.close(fig)
        buf.seek(0)
        images.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    images[0].save(out_path, save_all=True, append_images=images[1:],
                   duration=int(1000 / fps), loop=0)
    return out_path


def _style(ax, title: str, xl: str, yl: str, zl: str):
    t = _T()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.label.set_color(t["text"])
        axis.set_pane_color(t["pane"])
        axis.line.set_color(t["grid"])
    ax.tick_params(colors=t["text"], labelsize=7)
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.set_zlabel(zl)
    ax.set_title(title, color=t["text"], fontsize=10)


def prediction_surface(df: pd.DataFrame, x: str, y: str, outdir: Path, name: str) -> Path:
    """Predicted log(epsilon_k) surface over two features, others fixed at their median."""
    feats = ["log_molarweight", "m", "sigma"]
    model = RandomForestRegressor(n_estimators=200, random_state=0).fit(df[feats], df[TARGET])
    med = df[feats].median()
    gx = np.linspace(df[x].min(), df[x].max(), 45)
    gy = np.linspace(df[y].min(), df[y].max(), 45)
    X, Y = np.meshgrid(gx, gy)
    grid = pd.DataFrame({f: np.full(X.size, med[f]) for f in feats})
    grid[x] = X.ravel(); grid[y] = Y.ravel()
    Z = model.predict(grid[feats]).reshape(X.shape)

    def draw(fig, ax, azim):
        surf = ax.plot_surface(X, Y, Z, cmap=_T()["cmap2"], linewidth=0, antialiased=True, alpha=0.95)
        ax.scatter(df[x], df[y], df[TARGET], c="#7fd6ff", s=6, alpha=0.6)
        ax.view_init(elev=24, azim=azim)
        _style(ax, f"Predicted {TARGET} surface", x, y, TARGET)
        fig.colorbar(surf, ax=ax, shrink=0.55, pad=0.08).ax.tick_params(colors="#bbb")
    return _frames_to_gif(draw, outdir / name)


def residual_cloud(df: pd.DataFrame, x: str, y: str, color_by: str, outdir: Path, name: str) -> Path:
    """Out-of-fold residuals of a random forest, plotted as a 3D cloud."""
    from sklearn.model_selection import cross_val_predict, KFold
    feats = ["log_molarweight", "m", "sigma"]
    pred = cross_val_predict(RandomForestRegressor(n_estimators=200, random_state=0),
                             df[feats], df[TARGET], cv=KFold(5, shuffle=True, random_state=0))
    resid = df[TARGET].to_numpy() - pred
    if color_by == "has_association":
        c = df["has_association"].astype(int).to_numpy(); cmap = _T()["cool"]
    elif color_by == "model":
        c = df["model"].astype("category").cat.codes.to_numpy(); cmap = _T()["cmap"]
    else:
        c = df[color_by].to_numpy(); cmap = _T()["cmap"]

    def draw(fig, ax, azim):
        sc = ax.scatter(df[x], df[y], resid, c=c, cmap=cmap, s=14, alpha=0.85, depthshade=True)
        ax.plot([df[x].min(), df[x].max()], [df[y].min(), df[y].max()], [0, 0], color="white", lw=0.8)
        ax.view_init(elev=18, azim=azim)
        _style(ax, f"Residuals (out-of-fold), coloured by {color_by}", x, y, "residual")
        fig.colorbar(sc, ax=ax, shrink=0.55, pad=0.08).ax.tick_params(colors="#bbb")
    return _frames_to_gif(draw, outdir / name)


def dark_scatter(df: pd.DataFrame, outdir: Path, name: str) -> Path:
    """Dark-theme scatter of molar weight, chain length and epsilon_k, sized by sigma."""
    palette = {"pcsaft": "#7fd6ff", "saftvrmie": "#ffb347", "saftvrqmie": "#ff6b9a"}
    def draw(fig, ax, azim):
        for model, g in df.groupby("model"):
            size = 10 + 60 * (g["sigma"] - df["sigma"].min()) / (np.ptp(df["sigma"]) + 1e-9)
            ax.scatter(g["log_molarweight"], g["m"], g["log_epsilon_k"], s=size,
                       color=palette.get(model, "white"), alpha=0.75, label=model, depthshade=False)
        ax.view_init(elev=20, azim=azim)
        _style(ax, "Substances by model (size = sigma)", "log molar weight", "m", "log epsilon_k")
        leg = ax.legend(loc="upper left", fontsize=7, facecolor=DARK, edgecolor="#444")
        for t in leg.get_texts():
            t.set_color("white")
    return _frames_to_gif(draw, outdir / name)


def render_fancy(df: pd.DataFrame, outdir: str | Path) -> list[Path]:
    out = Path(outdir)
    return [
        prediction_surface(df, "log_molarweight", "m", out, "fancy_surface_logmw_m.gif"),
        prediction_surface(df, "m", "sigma", out, "fancy_surface_m_sigma.gif"),
        prediction_surface(df, "log_molarweight", "sigma", out, "fancy_surface_logmw_sigma.gif"),
        residual_cloud(df, "log_molarweight", "m", "has_association", out, "fancy_residual_assoc.gif"),
        residual_cloud(df, "m", "sigma", "model", out, "fancy_residual_model.gif"),
        residual_cloud(df, "log_molarweight", "sigma", "log_epsilon_k", out, "fancy_residual_eps.gif"),
        dark_scatter(df, out, "fancy_dark_scatter.gif"),
    ]


def styled_scatter(df: pd.DataFrame, x: str, y: str, z: str, color: str,
                   outdir: Path, name: str) -> Path:
    """Dark-theme version of the plain 3D scatter, same axes and colour modes."""
    if color == "has_association":
        c = df["has_association"].astype(int).to_numpy(); cmap = _T()["cool"]; clabel = "association"
    elif color == "model":
        c = df["model"].astype("category").cat.codes.to_numpy(); cmap = _T()["cmap"]; clabel = "model"
    else:
        c = df[color].to_numpy(); cmap = _T()["cmap"]; clabel = color

    def draw(fig, ax, azim):
        sc = ax.scatter(df[x], df[y], df[z], c=c, cmap=cmap, s=12, alpha=0.85, depthshade=True)
        ax.view_init(elev=22, azim=azim)
        _style(ax, f"{z} vs {x}, {y}  (colour: {clabel})", x, y, z)
        fig.colorbar(sc, ax=ax, shrink=0.55, pad=0.08).ax.tick_params(colors="#bbb")
    return _frames_to_gif(draw, outdir / name)


def render_styled_scatters(df: pd.DataFrame, outdir: str | Path) -> list[Path]:
    """Styled versions of the 16 plain scatters: 4 axis triples x 4 colourings."""
    from itertools import combinations
    axes = ["log_molarweight", "m", "sigma", "log_epsilon_k"]
    colors = ["log_epsilon_k", "has_association", "model", "molarweight"]
    out = Path(outdir)
    paths = []
    for x, y, z in combinations(axes, 3):
        for color in colors:
            paths.append(styled_scatter(df, x, y, z, color, out,
                                        f"styled_{x}_{y}_{z}__color_{color}.gif"))
    return paths
