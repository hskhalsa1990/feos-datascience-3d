"""Colour themes for the 3D graphs. Each theme sets background, text, panes, colormaps and an accent."""
from __future__ import annotations

THEMES = {
    "midnight": dict(bg="#0f1116", text="#e6e6e6", pane=(0.07, 0.08, 0.10, 1.0), grid="#555",
                     cmap="viridis", cmap2="magma", cool="cool", accent="#7fd6ff", warm="#ffb347"),
    "ocean": dict(bg="#06202e", text="#d8f1ff", pane=(0.04, 0.12, 0.18, 1.0), grid="#2c6f8a",
                  cmap="GnBu", cmap2="PuBu", cool="winter", accent="#5ff2e6", warm="#ffd166"),
    "sunset": dict(bg="#2b0f2e", text="#ffe9d6", pane=(0.18, 0.06, 0.20, 1.0), grid="#8a4f7d",
                   cmap="inferno", cmap2="YlOrRd", cool="spring", accent="#ffb085", warm="#ffd447"),
    "forest": dict(bg="#0d1f14", text="#e4f2e0", pane=(0.05, 0.13, 0.08, 1.0), grid="#3f7d52",
                   cmap="YlGn", cmap2="summer", cool="summer", accent="#9be564", warm="#f4d35e"),
    "neon": dict(bg="#000000", text="#f5f5f5", pane=(0.02, 0.02, 0.03, 1.0), grid="#333",
                 cmap="cool", cmap2="hot", cool="cool", accent="#ff00e6", warm="#00ffd5"),
    "paper": dict(bg="#fbfaf6", text="#1d1d1b", pane=(0.95, 0.95, 0.93, 1.0), grid="#bbb",
                  cmap="Blues", cmap2="YlOrBr", cool="cool", accent="#2a6f97", warm="#c0504d"),
    "aurora": dict(bg="#050b1a", text="#d7fff5", pane=(0.03, 0.06, 0.12, 1.0), grid="#1f4e5f",
                   cmap="turbo", cmap2="BuGn", cool="cool", accent="#39ff88", warm="#ff5fd2"),
    "candy": dict(bg="#fff0f6", text="#3b1d33", pane=(0.99, 0.93, 0.97, 1.0), grid="#e0a3c6",
                  cmap="RdPu", cmap2="PiYG", cool="PuBu", accent="#ff5c8a", warm="#ffb703"),
    "tropical": dict(bg="#03332e", text="#e8fff9", pane=(0.02, 0.20, 0.18, 1.0), grid="#1f8a7a",
                     cmap="summer", cmap2="autumn", cool="winter", accent="#ffd23f", warm="#ff7b54"),
    "lavender": dict(bg="#1e1b2e", text="#ece8ff", pane=(0.12, 0.10, 0.20, 1.0), grid="#5b4f8a",
                     cmap="Purples", cmap2="BuPu", cool="twilight", accent="#c7b8ff", warm="#ffc6ff"),
    "fire": dict(bg="#120500", text="#ffe8c7", pane=(0.15, 0.04, 0.00, 1.0), grid="#7a2e0d",
                 cmap="hot", cmap2="afmhot", cool="autumn", accent="#ffae00", warm="#ff3d00"),
    "rainbow": dict(bg="#fafafa", text="#222222", pane=(0.97, 0.97, 0.97, 1.0), grid="#cccccc",
                    cmap="gist_rainbow", cmap2="rainbow", cool="hsv", accent="#e63946", warm="#457b9d"),
    "rainbow_dark": dict(bg="#0b0b12", text="#f2f2f2", pane=(0.06, 0.06, 0.09, 1.0), grid="#444",
                         cmap="gist_rainbow", cmap2="rainbow", cool="hsv", accent="#ff4d6d", warm="#4dd2ff"),
}

T = dict(THEMES["midnight"])


def apply_theme(name: str) -> dict:
    """Set the active theme in every chart module that uses it, and return the theme."""
    if name not in THEMES:
        raise KeyError(f"unknown theme {name!r}; choose from {sorted(THEMES)}")
    T.clear(); T.update(THEMES[name])
    import charts3d, graphs3d_all
    charts3d.DARK = T["bg"]
    charts3d.TXT = T["text"]
    charts3d.PANE = T["pane"]
    charts3d.GRID = T["grid"]
    return T
