"""Generate rotating 3D GIFs (P-v-T surface, phase dome, binary P-T-x) with a cubic EOS.
Usage: python scripts/make_gifs.py [outdir]   (needs numpy, matplotlib, pillow)"""
import io, os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

R = 8.314
F = {"CH4": (190.56, 4.599e6, .011), "C2H6": (305.32, 4.872e6, .099), "C3H8": (369.83, 4.248e6, .152),
     "CO2": (304.13, 7.377e6, .224), "N2": (126.2, 3.39e6, .037)}
PR = dict(oa=.45724, ob=.0778, e=1 - 2 ** .5, s=1 + 2 ** .5)

def comp(n):
    Tc, Pc, w = F[n]
    return dict(Tc=Tc, Pc=Pc, w=w, b=PR["ob"] * R * Tc / Pc, a0=PR["oa"] * R * R * Tc * Tc / Pc,
                m=.37464 + 1.54226 * w - .26992 * w * w)

def alpha(c, T): return (1 + c["m"] * (1 - np.sqrt(T / c["Tc"]))) ** 2

def pressure(c, T, v):
    return R * T / (v - c["b"]) - c["a0"] * alpha(c, T) / ((v + PR["e"] * c["b"]) * (v + PR["s"] * c["b"]))

def lnphi(T, P, x, cs, liq, kij=0.0):
    n = len(x); ai = [c["a0"] * alpha(c, T) for c in cs]
    s = [sum(x[j] * np.sqrt(ai[i] * ai[j]) * (1 if i == j else 1 - kij) for j in range(n)) for i in range(n)]
    a = sum(x[i] * s[i] for i in range(n)); b = sum(x[i] * cs[i]["b"] for i in range(n))
    A = a * P / (R * T) ** 2; B = b * P / (R * T); e, sg = PR["e"], PR["s"]
    r = np.roots([1, (e + sg - 1) * B - 1, A + e * sg * B * B - (e + sg) * B * (B + 1), -(A * B + e * sg * B * B * (B + 1))])
    r = r[np.isclose(r.imag, 0, atol=1e-9)].real; r = r[r > B]
    if not len(r): return None
    Z = r.min() if liq else r.max()
    L = np.log((Z + sg * B) / (Z + e * B)) / (sg - e)
    return Z, [cs[i]["b"] / b * (Z - 1) - np.log(Z - B) - A / B * L * (2 * s[i] / a - cs[i]["b"] / b) for i in range(n)]

def bubdew(T, z, cs, dew=False, kij=0.0):
    n = len(z); P = sum((z[i] / p if dew else z[i] * p) for i, p in
        enumerate(c["Pc"] * np.exp(5.373 * (1 + c["w"]) * (1 - c["Tc"] / T)) for c in cs))
    if dew: P = 1 / P
    o = list(z); dz = 0
    for it in range(80):
        L = lnphi(T, P, o if dew else z, cs, True, kij); V = lnphi(T, P, z if dew else o, cs, False, kij)
        if L is None or V is None: return None
        dz = abs(L[0] - V[0]); K = [np.exp(L[1][i] - V[1][i]) for i in range(n)]
        y = [z[i] / K[i] if dew else z[i] * K[i] for i in range(n)]; S = sum(y); o = [v / S for v in y]
        P = P / S if dew else P * S
        if not np.isfinite(P): return None
        if abs(S - 1) < 1e-9 and it > 2: break
    return P if dz > 1e-3 else None

def sat(c, Tr):
    T = Tr * c["Tc"]; P = bubdew(T, [1.0], [c])
    if P is None: return None
    zl = lnphi(T, P, [1.0], [c], True)[0]; zv = lnphi(T, P, [1.0], [c], False)[0]
    return P, zl * R * T / P, zv * R * T / P

def style(ax, xl, yl, zl, title):
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.set_zlabel(zl); ax.set_title(title, fontsize=11)
    ax.xaxis.pane.set_alpha(.05); ax.yaxis.pane.set_alpha(.05); ax.zaxis.pane.set_alpha(.05)

def spin(fig, ax, path, n=48):
    frames = []
    for k in range(n):
        ax.view_init(elev=24 + 8 * np.sin(2 * np.pi * k / n), azim=-60 + k * 360 / n)
        buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=72); buf.seek(0)
        frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True)
    print("wrote", path, os.path.getsize(path) // 1024, "KB"); plt.close(fig)

def fig3d():
    fig = plt.figure(figsize=(6, 5), facecolor="#0b1020"); ax = fig.add_subplot(projection="3d"); return fig, ax

def surface_gif(name, out, dome=True):
    c = comp(name); fig, ax = fig3d()
    lv = np.linspace(np.log10(1.05), np.log10(400), 70); Tr = np.linspace(.7, 1.6, 50)
    X, Y = np.meshgrid(lv, Tr); P = pressure(c, Y * c["Tc"], 10 ** X * c["b"]) / c["Pc"]
    ax.plot_surface(X, Y, np.clip(P, -.6, 3), cmap="turbo", alpha=.55 if dome else .9, linewidth=0, antialiased=True)
    iso = pressure(c, c["Tc"], 10 ** lv * c["b"]) / c["Pc"]; ax.plot(lv, np.ones_like(lv), np.clip(iso, -.6, 3), c="gold", lw=2)
    if dome:
        pts = [(t, sat(c, t)) for t in np.linspace(.7, .995, 50)]; pts = [(t, s) for t, s in pts if s]
        t = np.array([p[0] for p in pts]); Ps = np.array([p[1][0] for p in pts]) / c["Pc"]
        xl = np.log10(np.array([p[1][1] for p in pts]) / c["b"]); xv = np.log10(np.array([p[1][2] for p in pts]) / c["b"])
        ax.plot(xl, t, Ps, c="#38bdf8", lw=2.5); ax.plot(xv, t, Ps, c="#fb923c", lw=2.5)
        for k in range(0, len(t), 3): ax.plot([xl[k], xv[k]], [t[k], t[k]], [Ps[k]] * 2, c="w", lw=.6, alpha=.6)
    ax.set_zlim(-.6, 3); style(ax, "log10(v/b)", "T/Tc", "P/Pc", f"{name}: P-v-T" + (" + phase dome (PR EOS)" if dome else " surface (PR EOS)"))
    spin(fig, ax, out)

def binary_gif(a, b, out, kij=0.0):
    cs = [comp(a), comp(b)]; Tm = min(c["Tc"] for c in cs); Ts = np.linspace(.6 * Tm, .98 * Tm, 22); xs = np.linspace(0, 1, 26)
    PB = np.full((len(Ts), len(xs)), np.nan); PD = PB.copy()
    for j, T in enumerate(Ts):
        for i, x in enumerate(xs):
            z = [x, 1 - x]; p1 = bubdew(T, z, cs, False, kij); p2 = bubdew(T, z, cs, True, kij)
            if p1 and p2: PB[j, i], PD[j, i] = p1 / 1e6, p2 / 1e6
    fig, ax = fig3d(); X, Y = np.meshgrid(xs, Ts)
    ax.plot_surface(X, Y, PB, color="#38bdf8", alpha=.75, linewidth=0); ax.plot_surface(X, Y, PD, color="#fb923c", alpha=.75, linewidth=0)
    style(ax, f"x {a}", "T / K", "P / MPa", f"{a}/{b} bubble (blue) & dew (orange), PR, kij={kij}")
    spin(fig, ax, out)

if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "docs"; os.makedirs(d, exist_ok=True)
    plt.style.use("dark_background")
    surface_gif("CH4", f"{d}/pvt_surface_ch4.gif", dome=False)
    surface_gif("CO2", f"{d}/phase_dome_co2.gif", dome=True)
    binary_gif("C2H6", "C3H8", f"{d}/binary_c2h6_c3h8.gif")
