"""Export PC-SAFT saturation data from the real FeOs Python package for the 3D viewer.

Needs:  pip install feos si-units
Run from the FeOs repo (so the parameter files are found):
    python feos-3d-explorer/scripts/export_feos_data.py
    python feos-3d-explorer/scripts/export_feos_data.py --names methane ethane propane "carbon dioxide" --tmin 120
Then open index.html, choose view "PC-SAFT (FeOs JSON)" and load data/pcsaft_pure.json.

API calls follow examples/pcsaft_phase_diagram.ipynb of this repo.
NOTE: written against that notebook but not executed in the authoring sandbox (FeOs was not installed there).
"""
import argparse, json
from pathlib import Path

import feos
import si_units as si

ROOT = Path(__file__).resolve().parents[2]  # FeOs repo root when this folder sits inside it
KEYS = ["temperature", "pressure", "density liquid", "density vapor"]


def floats(v):
    return [float(x) for x in v]


def pure(names, params_file, tmin, npoints):
    out = {}
    for n in names:
        try:
            params = feos.Parameters.from_json([n], str(params_file))
            eos = feos.EquationOfState.pcsaft(params)
            dia = feos.PhaseDiagram.pure(eos, min_temperature=tmin * si.KELVIN, npoints=npoints)
            d = dia.to_dict(feos.Contributions.Residual)
            out[n] = {k: floats(d[k]) for k in KEYS}
            print("ok  ", n)
        except Exception as e:  # keep going if one substance fails
            print("skip", n, "->", e)
    return out


def binary(names, params_file, binary_file, temperature, npoints):
    params = feos.Parameters.from_json(names, str(params_file), str(binary_file) if binary_file else None)
    eos = feos.EquationOfState.pcsaft(params)
    dia = feos.PhaseDiagram.binary_vle(eos, temperature * si.KELVIN, npoints=npoints)
    d = dia.to_dict()
    return {"names": names, "T": temperature, **{k: floats(v) for k, v in d.items()}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--names", nargs="+", default=["methane", "ethane", "propane", "nitrogen", "carbon dioxide"])
    ap.add_argument("--params", default=str(ROOT / "parameters/pcsaft/gross2001.json"))
    ap.add_argument("--tmin", type=float, default=120.0, help="minimum temperature / K")
    ap.add_argument("--npoints", type=int, default=101)
    ap.add_argument("--binary", nargs=2, metavar=("A", "B"), help="also export a binary VLE, e.g. --binary ethane propane")
    ap.add_argument("--binary-T", type=float, default=250.0)
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "data"))
    a = ap.parse_args()
    Path(a.out).mkdir(exist_ok=True, parents=True)
    res = {"source": "FeOs PC-SAFT (" + Path(a.params).name + ")", "pure": pure(a.names, a.params, a.tmin, a.npoints)}
    (Path(a.out) / "pcsaft_pure.json").write_text(json.dumps(res))
    if a.binary:
        b = binary(a.binary, a.params, None, a.binary_T, 51)
        (Path(a.out) / "pcsaft_binary.json").write_text(json.dumps(b))
    print("wrote", a.out)
