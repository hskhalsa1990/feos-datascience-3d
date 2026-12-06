"""Rotating 3D diagrams saved as animated GIFs (full 360-degree turn)."""
from __future__ import annotations

import io
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from PIL import Image  # noqa: E402

AXES = ["log_molarweight", "m", "sigma", "log_epsilon_k"]
COLOR_MODES = ["log_epsilon_k", "has_association", "model", "molarweight"]


def _color_values(df: pd.DataFrame, mode: str):
    if mode == "has_association":
        return df["has_association"].astype(int).to_numpy(), "association (0/1)"
    if mode == "model":
        codes = df["model"].astype("category").cat.codes.to_numpy()
        return codes, "model index"
    return df[mode].to_numpy(), mode


def render_rotating_gif(df: pd.DataFrame, x: str, y: str, z: str, color: str,
                        out_path: str | Path, frames: int = 36, fps: int = 12) -> Path:
    """Save a 3D scatter that rotates a full 360 degrees around the vertical axis."""
    c, clabel = _color_values(df, color)
    images = []
    for i in range(frames):
        fig = plt.figure(figsize=(6, 5), dpi=80)
        ax = fig.add_subplot(111, projection="3d")
        sc = ax.scatter(df[x], df[y], df[z], c=c, cmap="viridis", s=12, alpha=0.8)
        ax.view_init(elev=22, azim=360.0 * i / frames)
        ax.set_xlabel(x)
        ax.set_ylabel(y)
        ax.set_zlabel(z)
        ax.set_title(f"{z} vs {x}, {y}  (colour: {clabel})", fontsize=9)
        fig.colorbar(sc, ax=ax, shrink=0.6, pad=0.1)
        buf = io.BytesIO()
        fig.savefig(buf, format="png")
        plt.close(fig)
        buf.seek(0)
        images.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    images[0].save(out_path, save_all=True, append_images=images[1:],
                   duration=int(1000 / fps), loop=0, optimize=False)
    return out_path


def render_all(df: pd.DataFrame, outdir: str | Path) -> list[Path]:
    """Create one rotating GIF for each axis triple and colouring (4 x 4 = 16 files)."""
    outdir = Path(outdir)
    paths = []
    for triple in combinations(AXES, 3):
        x, y, z = triple
        for color in COLOR_MODES:
            name = f"3d_{x}_{y}_{z}__color_{color}.gif"
            paths.append(render_rotating_gif(df, x, y, z, color, outdir / name))
    return paths
