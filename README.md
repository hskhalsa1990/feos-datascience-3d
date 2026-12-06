# feos-datascience-3d

**Data science, machine learning and rotating 3D diagrams for [FeOs](https://github.com/feos-org/feos) thermodynamic (PC-SAFT) parameter data, plus an interactive 3D thermodynamics explorer that runs in the browser.**

> Independent companion project. It is **not** part of FeOs and does not contain FeOs' Rust code. It only reads FeOs-format parameter data. FeOs is by Gross, Rehner and contributors (MIT / Apache-2.0).
> Flat layout: every file is in the repository root, no sub-folders.

## 1. Rotating 3D explorer (web)
Single-page viewer: P-v-T surface, phase dome and binary P-T-x diagram. Open `index.html` in a browser (needs internet once for the three.js CDN).

| P-v-T surface (CH4) | Phase dome (CO2) | Binary P-T-x (C2H6/C3H8) |
|---|---|---|
| ![](explorer_pvt_surface_ch4.gif) | ![](explorer_phase_dome_co2.gif) | ![](explorer_binary_c2h6_c3h8.gif) |

Cubic EOS (Peng-Robinson, SRK, van der Waals) re-implemented in JavaScript. PC-SAFT data can be loaded from JSON made by `explorer_export_feos_data.py` (needs `pip install feos si-units`; **not executed** during authoring, so report API mismatches). `data_demo_format_pr.json` is a demo in the same format made with the cubic model, *not* PC-SAFT.

## 2. Data science toolkit
Dataset: 1883 PC-SAFT + 27 SAFT-VR Mie + 6 SAFT-VR QMie pure components (`data_*.csv`). Target: predict `log10(epsilon_k)`.

| File | Purpose |
|---|---|
| `cleaning.py`, `dataset.py`, `features.py` | load JSON parameters, clean, outlier flags (IQR), multi-model features |
| `analysis.py`, `visualization.py` | summaries, correlations, insights, report, plots |
| `ml.py`, `deep_learning.py`, `predict.py` | Ridge / RF / GB, sklearn MLP ensemble, optional PyTorch and Keras MLP, predictor |
| `charts3d.py`, `graphs3d_all.py`, `themes.py` | 3D charts, 12 graph types, colour themes |
| `diagrams3d.py`, `diagrams3d_fancy.py` | rotating 360-degree 3D GIFs |
| `dashboard.py`, `dashboard.html` | offline filterable dashboard |
| `example_*.py` | runnable pipelines |
| `test_*.py`, `test_js_logic.js` | tests |

```bash
pip install -r requirements.txt
python example_run_pipeline.py          # uses the shipped dataset
python example_compare_features.py
python example_tune_dl.py
python example_extra_models.py
python -m pytest -q test_features.py test_pipeline.py
node test_js_logic.js
```
`python example_run_pipeline.py /path/to/feos` rebuilds the dataset from a FeOs checkout's `parameters/` folder.

Held-out results (see `out_*.csv`):

| Model | Features | R2 |
|---|---|---|
| Random forest | base 3 | 0.521 |
| Random forest | all | 0.605 |
| MLP ensemble | base 3 | 0.632 |
| MLP ensemble | all | 0.677 |

R2 varies by about +/-0.12 across folds, so differences below ~0.02 are not reliable. PyTorch (`fit_torch_mlp`) and TensorFlow (`fit_tf_mlp`) are written but **were not run** (no network/GPU when built).

## 3. Diagram gallery
### Statistical plots
| | |
|---|---|
| <img src='img_plot_correlation.png' width='400'><br><sub>img_plot_correlation</sub> | <img src='img_plot_distributions.png' width='400'><br><sub>img_plot_distributions</sub> |
| <img src='img_plot_epsilon_vs_molarweight.png' width='400'><br><sub>img_plot_epsilon_vs_molarweight</sub> | <img src='img_plot_model_comparison.png' width='400'><br><sub>img_plot_model_comparison</sub> |

### 3D charts
| | |
|---|---|
| <img src='img_chart3d_bar3d_models.png' width='400'><br><sub>img_chart3d_bar3d_models</sub> | <img src='img_chart3d_binned_surface_pcsaft.png' width='400'><br><sub>img_chart3d_binned_surface_pcsaft</sub> |
| <img src='img_chart3d_scatter_projections.png' width='400'><br><sub>img_chart3d_scatter_projections</sub> | <img src='img_chart3d_trisurface_m_sigma.png' width='400'><br><sub>img_chart3d_trisurface_m_sigma</sub> |

### 12 graph types in 3D
| | | |
|---|---|---|
| <img src='img_graph3d_01_scatter.png' width='260'><br><sub>img_graph3d_01_scatter</sub> | <img src='img_graph3d_02_line.png' width='260'><br><sub>img_graph3d_02_line</sub> | <img src='img_graph3d_03_stem.png' width='260'><br><sub>img_graph3d_03_stem</sub> |
| <img src='img_graph3d_04_bar3d.png' width='260'><br><sub>img_graph3d_04_bar3d</sub> | <img src='img_graph3d_05_histogram2d.png' width='260'><br><sub>img_graph3d_05_histogram2d</sub> | <img src='img_graph3d_06_wireframe.png' width='260'><br><sub>img_graph3d_06_wireframe</sub> |
| <img src='img_graph3d_07_surface.png' width='260'><br><sub>img_graph3d_07_surface</sub> | <img src='img_graph3d_08_trisurface.png' width='260'><br><sub>img_graph3d_08_trisurface</sub> | <img src='img_graph3d_09_contourf3d.png' width='260'><br><sub>img_graph3d_09_contourf3d</sub> |
| <img src='img_graph3d_10_quiver.png' width='260'><br><sub>img_graph3d_10_quiver</sub> | <img src='img_graph3d_11_voxels.png' width='260'><br><sub>img_graph3d_11_voxels</sub> | <img src='img_graph3d_12_bubble.png' width='260'><br><sub>img_graph3d_12_bubble</sub> |

### Rotating 3D GIFs (360 degrees)
**Model surfaces and residual clouds**

| | | |
|---|---|---|
| <img src='gif_fancy_dark_scatter.gif' width='260'><br><sub>gif_fancy_dark_scatter</sub> | <img src='gif_fancy_residual_assoc.gif' width='260'><br><sub>gif_fancy_residual_assoc</sub> | <img src='gif_fancy_residual_eps.gif' width='260'><br><sub>gif_fancy_residual_eps</sub> |
| <img src='gif_fancy_residual_model.gif' width='260'><br><sub>gif_fancy_residual_model</sub> | <img src='gif_fancy_surface_logmw_m.gif' width='260'><br><sub>gif_fancy_surface_logmw_m</sub> | <img src='gif_fancy_surface_logmw_sigma.gif' width='260'><br><sub>gif_fancy_surface_logmw_sigma</sub> |
| <img src='gif_fancy_surface_m_sigma.gif' width='260'><br><sub>gif_fancy_surface_m_sigma</sub> |   |   |

<details>
<summary><b>Styled dark 3D scatters</b> (16)</summary>

| | | |
|---|---|---|
| <img src='gif_styled_log_molarweight_m_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_styled_log_molarweight_m_log_epsilon_k__color_has_association</sub> | <img src='gif_styled_log_molarweight_m_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_styled_log_molarweight_m_log_epsilon_k__color_log_epsilon_k</sub> | <img src='gif_styled_log_molarweight_m_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_styled_log_molarweight_m_log_epsilon_k__color_model</sub> |
| <img src='gif_styled_log_molarweight_m_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_styled_log_molarweight_m_log_epsilon_k__color_molarweight</sub> | <img src='gif_styled_log_molarweight_m_sigma__color_has_association.gif' width='260'><br><sub>gif_styled_log_molarweight_m_sigma__color_has_association</sub> | <img src='gif_styled_log_molarweight_m_sigma__color_log_epsilon_k.gif' width='260'><br><sub>gif_styled_log_molarweight_m_sigma__color_log_epsilon_k</sub> |
| <img src='gif_styled_log_molarweight_m_sigma__color_model.gif' width='260'><br><sub>gif_styled_log_molarweight_m_sigma__color_model</sub> | <img src='gif_styled_log_molarweight_m_sigma__color_molarweight.gif' width='260'><br><sub>gif_styled_log_molarweight_m_sigma__color_molarweight</sub> | <img src='gif_styled_log_molarweight_sigma_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_styled_log_molarweight_sigma_log_epsilon_k__color_has_association</sub> |
| <img src='gif_styled_log_molarweight_sigma_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_styled_log_molarweight_sigma_log_epsilon_k__color_log_epsilon_k</sub> | <img src='gif_styled_log_molarweight_sigma_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_styled_log_molarweight_sigma_log_epsilon_k__color_model</sub> | <img src='gif_styled_log_molarweight_sigma_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_styled_log_molarweight_sigma_log_epsilon_k__color_molarweight</sub> |
| <img src='gif_styled_m_sigma_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_styled_m_sigma_log_epsilon_k__color_has_association</sub> | <img src='gif_styled_m_sigma_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_styled_m_sigma_log_epsilon_k__color_log_epsilon_k</sub> | <img src='gif_styled_m_sigma_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_styled_m_sigma_log_epsilon_k__color_model</sub> |
| <img src='gif_styled_m_sigma_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_styled_m_sigma_log_epsilon_k__color_molarweight</sub> |   |   |

</details>

<details>
<summary><b>Rainbow-dark set</b> (23)</summary>

| | | |
|---|---|---|
| <img src='gif_rainbow_dark_scatter.gif' width='260'><br><sub>gif_rainbow_dark_scatter</sub> | <img src='gif_rainbow_log_molarweight_m_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_log_epsilon_k__color_has_association</sub> | <img src='gif_rainbow_log_molarweight_m_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_log_epsilon_k__color_log_epsilon_k</sub> |
| <img src='gif_rainbow_log_molarweight_m_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_log_epsilon_k__color_model</sub> | <img src='gif_rainbow_log_molarweight_m_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_log_epsilon_k__color_molarweight</sub> | <img src='gif_rainbow_log_molarweight_m_sigma__color_has_association.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_sigma__color_has_association</sub> |
| <img src='gif_rainbow_log_molarweight_m_sigma__color_log_epsilon_k.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_sigma__color_log_epsilon_k</sub> | <img src='gif_rainbow_log_molarweight_m_sigma__color_model.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_sigma__color_model</sub> | <img src='gif_rainbow_log_molarweight_m_sigma__color_molarweight.gif' width='260'><br><sub>gif_rainbow_log_molarweight_m_sigma__color_molarweight</sub> |
| <img src='gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_has_association</sub> | <img src='gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_log_epsilon_k</sub> | <img src='gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_model</sub> |
| <img src='gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_rainbow_log_molarweight_sigma_log_epsilon_k__color_molarweight</sub> | <img src='gif_rainbow_m_sigma_log_epsilon_k__color_has_association.gif' width='260'><br><sub>gif_rainbow_m_sigma_log_epsilon_k__color_has_association</sub> | <img src='gif_rainbow_m_sigma_log_epsilon_k__color_log_epsilon_k.gif' width='260'><br><sub>gif_rainbow_m_sigma_log_epsilon_k__color_log_epsilon_k</sub> |
| <img src='gif_rainbow_m_sigma_log_epsilon_k__color_model.gif' width='260'><br><sub>gif_rainbow_m_sigma_log_epsilon_k__color_model</sub> | <img src='gif_rainbow_m_sigma_log_epsilon_k__color_molarweight.gif' width='260'><br><sub>gif_rainbow_m_sigma_log_epsilon_k__color_molarweight</sub> | <img src='gif_rainbow_residual_assoc.gif' width='260'><br><sub>gif_rainbow_residual_assoc</sub> |
| <img src='gif_rainbow_residual_eps.gif' width='260'><br><sub>gif_rainbow_residual_eps</sub> | <img src='gif_rainbow_residual_model.gif' width='260'><br><sub>gif_rainbow_residual_model</sub> | <img src='gif_rainbow_surface_logmw_m.gif' width='260'><br><sub>gif_rainbow_surface_logmw_m</sub> |
| <img src='gif_rainbow_surface_logmw_sigma.gif' width='260'><br><sub>gif_rainbow_surface_logmw_sigma</sub> | <img src='gif_rainbow_surface_m_sigma.gif' width='260'><br><sub>gif_rainbow_surface_m_sigma</sub> |   |

</details>

### Colour themes (12 graph types each)
<details>
<summary><b>Theme: aurora</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_aurora_01_scatter.png' width='200'><br><sub>img_theme_aurora_01_scatter</sub> | <img src='img_theme_aurora_02_line.png' width='200'><br><sub>img_theme_aurora_02_line</sub> | <img src='img_theme_aurora_03_stem.png' width='200'><br><sub>img_theme_aurora_03_stem</sub> | <img src='img_theme_aurora_04_bar3d.png' width='200'><br><sub>img_theme_aurora_04_bar3d</sub> |
| <img src='img_theme_aurora_05_histogram2d.png' width='200'><br><sub>img_theme_aurora_05_histogram2d</sub> | <img src='img_theme_aurora_06_wireframe.png' width='200'><br><sub>img_theme_aurora_06_wireframe</sub> | <img src='img_theme_aurora_07_surface.png' width='200'><br><sub>img_theme_aurora_07_surface</sub> | <img src='img_theme_aurora_08_trisurface.png' width='200'><br><sub>img_theme_aurora_08_trisurface</sub> |
| <img src='img_theme_aurora_09_contourf3d.png' width='200'><br><sub>img_theme_aurora_09_contourf3d</sub> | <img src='img_theme_aurora_10_quiver.png' width='200'><br><sub>img_theme_aurora_10_quiver</sub> | <img src='img_theme_aurora_11_voxels.png' width='200'><br><sub>img_theme_aurora_11_voxels</sub> | <img src='img_theme_aurora_12_bubble.png' width='200'><br><sub>img_theme_aurora_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: candy</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_candy_01_scatter.png' width='200'><br><sub>img_theme_candy_01_scatter</sub> | <img src='img_theme_candy_02_line.png' width='200'><br><sub>img_theme_candy_02_line</sub> | <img src='img_theme_candy_03_stem.png' width='200'><br><sub>img_theme_candy_03_stem</sub> | <img src='img_theme_candy_04_bar3d.png' width='200'><br><sub>img_theme_candy_04_bar3d</sub> |
| <img src='img_theme_candy_05_histogram2d.png' width='200'><br><sub>img_theme_candy_05_histogram2d</sub> | <img src='img_theme_candy_06_wireframe.png' width='200'><br><sub>img_theme_candy_06_wireframe</sub> | <img src='img_theme_candy_07_surface.png' width='200'><br><sub>img_theme_candy_07_surface</sub> | <img src='img_theme_candy_08_trisurface.png' width='200'><br><sub>img_theme_candy_08_trisurface</sub> |
| <img src='img_theme_candy_09_contourf3d.png' width='200'><br><sub>img_theme_candy_09_contourf3d</sub> | <img src='img_theme_candy_10_quiver.png' width='200'><br><sub>img_theme_candy_10_quiver</sub> | <img src='img_theme_candy_11_voxels.png' width='200'><br><sub>img_theme_candy_11_voxels</sub> | <img src='img_theme_candy_12_bubble.png' width='200'><br><sub>img_theme_candy_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: fire</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_fire_01_scatter.png' width='200'><br><sub>img_theme_fire_01_scatter</sub> | <img src='img_theme_fire_02_line.png' width='200'><br><sub>img_theme_fire_02_line</sub> | <img src='img_theme_fire_03_stem.png' width='200'><br><sub>img_theme_fire_03_stem</sub> | <img src='img_theme_fire_04_bar3d.png' width='200'><br><sub>img_theme_fire_04_bar3d</sub> |
| <img src='img_theme_fire_05_histogram2d.png' width='200'><br><sub>img_theme_fire_05_histogram2d</sub> | <img src='img_theme_fire_06_wireframe.png' width='200'><br><sub>img_theme_fire_06_wireframe</sub> | <img src='img_theme_fire_07_surface.png' width='200'><br><sub>img_theme_fire_07_surface</sub> | <img src='img_theme_fire_08_trisurface.png' width='200'><br><sub>img_theme_fire_08_trisurface</sub> |
| <img src='img_theme_fire_09_contourf3d.png' width='200'><br><sub>img_theme_fire_09_contourf3d</sub> | <img src='img_theme_fire_10_quiver.png' width='200'><br><sub>img_theme_fire_10_quiver</sub> | <img src='img_theme_fire_11_voxels.png' width='200'><br><sub>img_theme_fire_11_voxels</sub> | <img src='img_theme_fire_12_bubble.png' width='200'><br><sub>img_theme_fire_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: forest</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_forest_01_scatter.png' width='200'><br><sub>img_theme_forest_01_scatter</sub> | <img src='img_theme_forest_02_line.png' width='200'><br><sub>img_theme_forest_02_line</sub> | <img src='img_theme_forest_03_stem.png' width='200'><br><sub>img_theme_forest_03_stem</sub> | <img src='img_theme_forest_04_bar3d.png' width='200'><br><sub>img_theme_forest_04_bar3d</sub> |
| <img src='img_theme_forest_05_histogram2d.png' width='200'><br><sub>img_theme_forest_05_histogram2d</sub> | <img src='img_theme_forest_06_wireframe.png' width='200'><br><sub>img_theme_forest_06_wireframe</sub> | <img src='img_theme_forest_07_surface.png' width='200'><br><sub>img_theme_forest_07_surface</sub> | <img src='img_theme_forest_08_trisurface.png' width='200'><br><sub>img_theme_forest_08_trisurface</sub> |
| <img src='img_theme_forest_09_contourf3d.png' width='200'><br><sub>img_theme_forest_09_contourf3d</sub> | <img src='img_theme_forest_10_quiver.png' width='200'><br><sub>img_theme_forest_10_quiver</sub> | <img src='img_theme_forest_11_voxels.png' width='200'><br><sub>img_theme_forest_11_voxels</sub> | <img src='img_theme_forest_12_bubble.png' width='200'><br><sub>img_theme_forest_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: lavender</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_lavender_01_scatter.png' width='200'><br><sub>img_theme_lavender_01_scatter</sub> | <img src='img_theme_lavender_02_line.png' width='200'><br><sub>img_theme_lavender_02_line</sub> | <img src='img_theme_lavender_03_stem.png' width='200'><br><sub>img_theme_lavender_03_stem</sub> | <img src='img_theme_lavender_04_bar3d.png' width='200'><br><sub>img_theme_lavender_04_bar3d</sub> |
| <img src='img_theme_lavender_05_histogram2d.png' width='200'><br><sub>img_theme_lavender_05_histogram2d</sub> | <img src='img_theme_lavender_06_wireframe.png' width='200'><br><sub>img_theme_lavender_06_wireframe</sub> | <img src='img_theme_lavender_07_surface.png' width='200'><br><sub>img_theme_lavender_07_surface</sub> | <img src='img_theme_lavender_08_trisurface.png' width='200'><br><sub>img_theme_lavender_08_trisurface</sub> |
| <img src='img_theme_lavender_09_contourf3d.png' width='200'><br><sub>img_theme_lavender_09_contourf3d</sub> | <img src='img_theme_lavender_10_quiver.png' width='200'><br><sub>img_theme_lavender_10_quiver</sub> | <img src='img_theme_lavender_11_voxels.png' width='200'><br><sub>img_theme_lavender_11_voxels</sub> | <img src='img_theme_lavender_12_bubble.png' width='200'><br><sub>img_theme_lavender_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: midnight</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_midnight_01_scatter.png' width='200'><br><sub>img_theme_midnight_01_scatter</sub> | <img src='img_theme_midnight_02_line.png' width='200'><br><sub>img_theme_midnight_02_line</sub> | <img src='img_theme_midnight_03_stem.png' width='200'><br><sub>img_theme_midnight_03_stem</sub> | <img src='img_theme_midnight_04_bar3d.png' width='200'><br><sub>img_theme_midnight_04_bar3d</sub> |
| <img src='img_theme_midnight_05_histogram2d.png' width='200'><br><sub>img_theme_midnight_05_histogram2d</sub> | <img src='img_theme_midnight_06_wireframe.png' width='200'><br><sub>img_theme_midnight_06_wireframe</sub> | <img src='img_theme_midnight_07_surface.png' width='200'><br><sub>img_theme_midnight_07_surface</sub> | <img src='img_theme_midnight_08_trisurface.png' width='200'><br><sub>img_theme_midnight_08_trisurface</sub> |
| <img src='img_theme_midnight_09_contourf3d.png' width='200'><br><sub>img_theme_midnight_09_contourf3d</sub> | <img src='img_theme_midnight_10_quiver.png' width='200'><br><sub>img_theme_midnight_10_quiver</sub> | <img src='img_theme_midnight_11_voxels.png' width='200'><br><sub>img_theme_midnight_11_voxels</sub> | <img src='img_theme_midnight_12_bubble.png' width='200'><br><sub>img_theme_midnight_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: neon</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_neon_01_scatter.png' width='200'><br><sub>img_theme_neon_01_scatter</sub> | <img src='img_theme_neon_02_line.png' width='200'><br><sub>img_theme_neon_02_line</sub> | <img src='img_theme_neon_03_stem.png' width='200'><br><sub>img_theme_neon_03_stem</sub> | <img src='img_theme_neon_04_bar3d.png' width='200'><br><sub>img_theme_neon_04_bar3d</sub> |
| <img src='img_theme_neon_05_histogram2d.png' width='200'><br><sub>img_theme_neon_05_histogram2d</sub> | <img src='img_theme_neon_06_wireframe.png' width='200'><br><sub>img_theme_neon_06_wireframe</sub> | <img src='img_theme_neon_07_surface.png' width='200'><br><sub>img_theme_neon_07_surface</sub> | <img src='img_theme_neon_08_trisurface.png' width='200'><br><sub>img_theme_neon_08_trisurface</sub> |
| <img src='img_theme_neon_09_contourf3d.png' width='200'><br><sub>img_theme_neon_09_contourf3d</sub> | <img src='img_theme_neon_10_quiver.png' width='200'><br><sub>img_theme_neon_10_quiver</sub> | <img src='img_theme_neon_11_voxels.png' width='200'><br><sub>img_theme_neon_11_voxels</sub> | <img src='img_theme_neon_12_bubble.png' width='200'><br><sub>img_theme_neon_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: ocean</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_ocean_01_scatter.png' width='200'><br><sub>img_theme_ocean_01_scatter</sub> | <img src='img_theme_ocean_02_line.png' width='200'><br><sub>img_theme_ocean_02_line</sub> | <img src='img_theme_ocean_03_stem.png' width='200'><br><sub>img_theme_ocean_03_stem</sub> | <img src='img_theme_ocean_04_bar3d.png' width='200'><br><sub>img_theme_ocean_04_bar3d</sub> |
| <img src='img_theme_ocean_05_histogram2d.png' width='200'><br><sub>img_theme_ocean_05_histogram2d</sub> | <img src='img_theme_ocean_06_wireframe.png' width='200'><br><sub>img_theme_ocean_06_wireframe</sub> | <img src='img_theme_ocean_07_surface.png' width='200'><br><sub>img_theme_ocean_07_surface</sub> | <img src='img_theme_ocean_08_trisurface.png' width='200'><br><sub>img_theme_ocean_08_trisurface</sub> |
| <img src='img_theme_ocean_09_contourf3d.png' width='200'><br><sub>img_theme_ocean_09_contourf3d</sub> | <img src='img_theme_ocean_10_quiver.png' width='200'><br><sub>img_theme_ocean_10_quiver</sub> | <img src='img_theme_ocean_11_voxels.png' width='200'><br><sub>img_theme_ocean_11_voxels</sub> | <img src='img_theme_ocean_12_bubble.png' width='200'><br><sub>img_theme_ocean_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: paper</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_paper_01_scatter.png' width='200'><br><sub>img_theme_paper_01_scatter</sub> | <img src='img_theme_paper_02_line.png' width='200'><br><sub>img_theme_paper_02_line</sub> | <img src='img_theme_paper_03_stem.png' width='200'><br><sub>img_theme_paper_03_stem</sub> | <img src='img_theme_paper_04_bar3d.png' width='200'><br><sub>img_theme_paper_04_bar3d</sub> |
| <img src='img_theme_paper_05_histogram2d.png' width='200'><br><sub>img_theme_paper_05_histogram2d</sub> | <img src='img_theme_paper_06_wireframe.png' width='200'><br><sub>img_theme_paper_06_wireframe</sub> | <img src='img_theme_paper_07_surface.png' width='200'><br><sub>img_theme_paper_07_surface</sub> | <img src='img_theme_paper_08_trisurface.png' width='200'><br><sub>img_theme_paper_08_trisurface</sub> |
| <img src='img_theme_paper_09_contourf3d.png' width='200'><br><sub>img_theme_paper_09_contourf3d</sub> | <img src='img_theme_paper_10_quiver.png' width='200'><br><sub>img_theme_paper_10_quiver</sub> | <img src='img_theme_paper_11_voxels.png' width='200'><br><sub>img_theme_paper_11_voxels</sub> | <img src='img_theme_paper_12_bubble.png' width='200'><br><sub>img_theme_paper_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: rainbow_dark</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_rainbow_dark_01_scatter.png' width='200'><br><sub>img_theme_rainbow_dark_01_scatter</sub> | <img src='img_theme_rainbow_dark_02_line.png' width='200'><br><sub>img_theme_rainbow_dark_02_line</sub> | <img src='img_theme_rainbow_dark_03_stem.png' width='200'><br><sub>img_theme_rainbow_dark_03_stem</sub> | <img src='img_theme_rainbow_dark_04_bar3d.png' width='200'><br><sub>img_theme_rainbow_dark_04_bar3d</sub> |
| <img src='img_theme_rainbow_dark_05_histogram2d.png' width='200'><br><sub>img_theme_rainbow_dark_05_histogram2d</sub> | <img src='img_theme_rainbow_dark_06_wireframe.png' width='200'><br><sub>img_theme_rainbow_dark_06_wireframe</sub> | <img src='img_theme_rainbow_dark_07_surface.png' width='200'><br><sub>img_theme_rainbow_dark_07_surface</sub> | <img src='img_theme_rainbow_dark_08_trisurface.png' width='200'><br><sub>img_theme_rainbow_dark_08_trisurface</sub> |
| <img src='img_theme_rainbow_dark_09_contourf3d.png' width='200'><br><sub>img_theme_rainbow_dark_09_contourf3d</sub> | <img src='img_theme_rainbow_dark_10_quiver.png' width='200'><br><sub>img_theme_rainbow_dark_10_quiver</sub> | <img src='img_theme_rainbow_dark_11_voxels.png' width='200'><br><sub>img_theme_rainbow_dark_11_voxels</sub> | <img src='img_theme_rainbow_dark_12_bubble.png' width='200'><br><sub>img_theme_rainbow_dark_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: sunset</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_sunset_01_scatter.png' width='200'><br><sub>img_theme_sunset_01_scatter</sub> | <img src='img_theme_sunset_02_line.png' width='200'><br><sub>img_theme_sunset_02_line</sub> | <img src='img_theme_sunset_03_stem.png' width='200'><br><sub>img_theme_sunset_03_stem</sub> | <img src='img_theme_sunset_04_bar3d.png' width='200'><br><sub>img_theme_sunset_04_bar3d</sub> |
| <img src='img_theme_sunset_05_histogram2d.png' width='200'><br><sub>img_theme_sunset_05_histogram2d</sub> | <img src='img_theme_sunset_06_wireframe.png' width='200'><br><sub>img_theme_sunset_06_wireframe</sub> | <img src='img_theme_sunset_07_surface.png' width='200'><br><sub>img_theme_sunset_07_surface</sub> | <img src='img_theme_sunset_08_trisurface.png' width='200'><br><sub>img_theme_sunset_08_trisurface</sub> |
| <img src='img_theme_sunset_09_contourf3d.png' width='200'><br><sub>img_theme_sunset_09_contourf3d</sub> | <img src='img_theme_sunset_10_quiver.png' width='200'><br><sub>img_theme_sunset_10_quiver</sub> | <img src='img_theme_sunset_11_voxels.png' width='200'><br><sub>img_theme_sunset_11_voxels</sub> | <img src='img_theme_sunset_12_bubble.png' width='200'><br><sub>img_theme_sunset_12_bubble</sub> |

</details>

<details>
<summary><b>Theme: tropical</b> (12)</summary>

| | | | |
|---|---|---|---|
| <img src='img_theme_tropical_01_scatter.png' width='200'><br><sub>img_theme_tropical_01_scatter</sub> | <img src='img_theme_tropical_02_line.png' width='200'><br><sub>img_theme_tropical_02_line</sub> | <img src='img_theme_tropical_03_stem.png' width='200'><br><sub>img_theme_tropical_03_stem</sub> | <img src='img_theme_tropical_04_bar3d.png' width='200'><br><sub>img_theme_tropical_04_bar3d</sub> |
| <img src='img_theme_tropical_05_histogram2d.png' width='200'><br><sub>img_theme_tropical_05_histogram2d</sub> | <img src='img_theme_tropical_06_wireframe.png' width='200'><br><sub>img_theme_tropical_06_wireframe</sub> | <img src='img_theme_tropical_07_surface.png' width='200'><br><sub>img_theme_tropical_07_surface</sub> | <img src='img_theme_tropical_08_trisurface.png' width='200'><br><sub>img_theme_tropical_08_trisurface</sub> |
| <img src='img_theme_tropical_09_contourf3d.png' width='200'><br><sub>img_theme_tropical_09_contourf3d</sub> | <img src='img_theme_tropical_10_quiver.png' width='200'><br><sub>img_theme_tropical_10_quiver</sub> | <img src='img_theme_tropical_11_voxels.png' width='200'><br><sub>img_theme_tropical_11_voxels</sub> | <img src='img_theme_tropical_12_bubble.png' width='200'><br><sub>img_theme_tropical_12_bubble</sub> |

</details>


## 4. Same computation in many languages
- `psat_pr.*`: Peng-Robinson saturation pressure of methane at 150 K in 13 languages. Run `bash psat_run_all.sh`. Verified here for Python, JavaScript, TypeScript, C, C++, Java and Perl (all print `1.047802 MPa`); Rust, Go, Julia, R, Ruby and C# are untested translations. Notes: `psat_languages_notes.md`.
- `lang_<language>_*`: dataset summary in ~46 languages. Run `bash lang_run_tested.sh`; verified here for Python, JavaScript, C, C++, Perl, Bash, sh and WebAssembly (all give `n=1883`, mean molar weight 146.692, mean epsilon_k 266.317, association fraction 0.565). The rest are untested; see `lang_notes.md`.
- Java, Kotlin, C#, Scala, Haskell and VB files keep their class/module names inside, so rename the file back to `Summary.<ext>` before compiling.

## 5. Notes and limits
- Only PC-SAFT has a large dataset; SAFT-VR Mie and QMie are small, so their predictions are weak.
- Epsilon_k from different models is not directly comparable.
- `GUIDE.md` has the full status list. `.github/workflows` are not included because GitHub needs that sub-folder; add CI later if you want it.

## License
MIT, see `LICENSE`. Cite FeOs via `CITATION.bib`.
