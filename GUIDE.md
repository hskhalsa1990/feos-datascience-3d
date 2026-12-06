# feos-datascience: guide

## What is here
| Part | Location | Status |
|---|---|---|
| Combined PC-SAFT dataset (1883) | `data/pcsaft_combined.csv` | Built from `parameters/pcsaft` |
| Multi-model dataset (1916) | `data/feos_multimodel.csv` | PC-SAFT + SAFT-VR Mie + SAFT-VR QMie |
| Cleaning, analysis, plots | `feos_ds/cleaning.py`, `analysis.py`, `visualization.py` | Tested |
| Classical ML | `feos_ds/ml.py` | Tested |
| Deep learning (sklearn MLP) | `feos_ds/deep_learning.py` | Tested; R² ≈ 0.68 |
| Deep learning (PyTorch) | `fit_torch_mlp` | Written, NOT run (no torch in build environment) |
| Deep learning (TensorFlow/Keras) | `fit_tf_mlp` | Written, NOT run (no TensorFlow in build environment) |
| Interactive dashboard | `outputs/dashboard.html` | Logic tested in Node; not viewed in a browser |
| Same analysis in 46 languages | `languages/` | 9 tested here, see `languages/README.md` |
| Language cross-check | `languages/cross_check.py` | Passes for the 9 tested languages |
| CI | `.github/workflows/datascience.yml` | Written; not run on GitHub |

## Quick start
```bash
cd feos-datascience
pip install -r requirements.txt
python -m pytest -q tests          # Python tests
python examples/run_pipeline.py    # full pipeline, writes outputs/
python examples/compare_features.py
python examples/tune_dl.py
python3 languages/cross_check.py   # checks language programs agree
```

## Known limits
- Only PC-SAFT has a large dataset (1883). SAFT-VR Mie (27) and SAFT-VR QMie (6) are small, so their predictions are weak.
- UV theory parameters are not in the repository.
- Epsilon_k values from different models are not directly comparable. The model-type flags handle this only partly.
- Held-out R² varies by roughly ±0.12 across folds, so small differences between models are not meaningful.

## Next steps
1. Run `pip install torch` and compare `fit_torch_mlp` with `fit_mlp_ensemble` using `examples/compare_features.py`.
2. Install the compilers for the 37 untested languages, or let CI run them, and fix any errors reported.
3. Add more parameter sets, for example UV theory, once they exist in the repository.
4. Open `outputs/dashboard.html` in a browser and check the layout.
