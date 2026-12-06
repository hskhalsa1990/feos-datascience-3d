"""Build a self-contained interactive HTML dashboard (no external libraries, works offline)."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

LOGIC_JS = """
function filterRows(rows, opt) {
  return rows.filter(r =>
    (opt.model === "all" || r.model === opt.model) &&
    (opt.assoc === "all" || String(r.has_association) === opt.assoc) &&
    r.molarweight >= opt.mwMin && r.molarweight <= opt.mwMax);
}
function summarize(rows) {
  const n = rows.length;
  const mean = k => n ? rows.reduce((s, r) => s + r[k], 0) / n : NaN;
  return { n, mw: mean("molarweight"), eps: mean("epsilon_k"),
           assoc: n ? rows.filter(r => r.has_association).length / n : NaN };
}
if (typeof module !== "undefined") module.exports = { filterRows, summarize };
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FeOs parameter dashboard</title>
<style>
:root { --bg:#fbfbf8; --fg:#1d1d1b; --accent:#2a6f97; --card:#fff; --grid:#0001; }
@media (prefers-color-scheme: dark) { :root { --bg:#1b1d21; --fg:#e8e8e6; --accent:#6fb4e0; --card:#25282e; --grid:#fff2; } }
body { font-family: system-ui, sans-serif; background:var(--bg); color:var(--fg); margin:1.2rem; }
h1 { color:var(--accent); margin-top:0; }
.controls, .cards { display:flex; flex-wrap:wrap; gap:.8rem; align-items:end; }
.card { background:var(--card); border-radius:8px; padding:.8rem 1rem; min-width:9rem; }
.card b { display:block; font-size:1.4rem; color:var(--accent); }
label { font-size:.85rem; display:flex; flex-direction:column; }
select, input { padding:.3rem; }
svg { width:100%; max-width:760px; background:var(--card); border-radius:8px; }
table { border-collapse:collapse; width:100%; max-width:760px; font-size:.9rem; }
td, th { border-bottom:1px solid var(--grid); padding:.3rem .5rem; text-align:right; }
td:first-child, th:first-child { text-align:left; }
</style></head><body>
<h1>FeOs parameter dashboard</h1>
<div class="controls">
  <label>Model<select id="model"></select></label>
  <label>Association<select id="assoc">
    <option value="all">all</option><option value="true">associating</option><option value="false">non-associating</option></select></label>
  <label>Min molar weight <input id="mwMin" type="number" value="0"></label>
  <label>Max molar weight <input id="mwMax" type="number" value="1000"></label>
</div>
<p></p>
<div class="cards">
  <div class="card">Substances<b id="cN"></b></div>
  <div class="card">Mean molar weight<b id="cMw"></b></div>
  <div class="card">Mean epsilon_k<b id="cEps"></b></div>
  <div class="card">Association fraction<b id="cA"></b></div>
</div>
<h3>epsilon_k vs molar weight</h3>
<svg id="scatter" viewBox="0 0 760 420"></svg>
<h3>Molar weight distribution (filtered)</h3>
<svg id="hist" viewBox="0 0 760 300"></svg>
<h3>Top 15 by molar weight</h3>
<table><thead><tr><th>name</th><th>model</th><th>molar weight</th><th>m</th><th>sigma</th><th>epsilon_k</th></tr></thead>
<tbody id="tbl"></tbody></table>
<script>
const DATA = __DATA__;
__LOGIC__
const modelSel = document.getElementById("model");
["all", ...new Set(DATA.map(r => r.model))].forEach(m => {
  const o = document.createElement("option"); o.value = m; o.textContent = m; modelSel.appendChild(o);
});
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
function opts() {
  return { model: modelSel.value, assoc: document.getElementById("assoc").value,
           mwMin: parseFloat(document.getElementById("mwMin").value) || 0,
           mwMax: parseFloat(document.getElementById("mwMax").value) || Infinity };
}
function drawHist(rows) {
  const W = 760, H = 300, P = 40, BINS = 20;
  const maxMw = Math.max(1, ...DATA.map(r => r.molarweight));
  const counts = new Array(BINS).fill(0);
  rows.forEach(r => {
    const b = Math.min(BINS - 1, Math.floor((r.molarweight / maxMw) * BINS));
    counts[b] += 1;
  });
  const top = Math.max(1, ...counts);
  const bw = (W - 2 * P) / BINS;
  let svg = `<line x1="${P}" y1="${H-P}" x2="${W-P}" y2="${H-P}" stroke="#888"/>`;
  counts.forEach((c, i) => {
    const h = (c / top) * (H - 2 * P);
    svg += `<rect x="${P + i * bw + 1}" y="${H - P - h}" width="${bw - 2}" height="${h}" fill="#2a6f97" opacity="0.8"><title>${(i * maxMw / BINS).toFixed(0)}-${((i + 1) * maxMw / BINS).toFixed(0)} g/mol: ${c}</title></rect>`;
  });
  svg += `<text x="${W/2}" y="${H-10}" text-anchor="middle" font-size="12" fill="currentColor">molar weight (g/mol)</text>`;
  document.getElementById("hist").innerHTML = svg;
}
function draw() {
  const rows = filterRows(DATA, opts());
  const s = summarize(rows);
  document.getElementById("cN").textContent = s.n;
  document.getElementById("cMw").textContent = isNaN(s.mw) ? "-" : s.mw.toFixed(1);
  document.getElementById("cEps").textContent = isNaN(s.eps) ? "-" : s.eps.toFixed(1);
  document.getElementById("cA").textContent = isNaN(s.assoc) ? "-" : (100 * s.assoc).toFixed(0) + "%";
  const W = 760, H = 420, P = 50;
  const xs = DATA.map(r => r.molarweight), ys = DATA.map(r => r.epsilon_k);
  const xmax = Math.max(...xs), ymax = Math.max(...ys);
  const px = v => P + (v / xmax) * (W - 2 * P), py = v => H - P - (v / ymax) * (H - 2 * P);
  let svg = `<line x1="${P}" y1="${H-P}" x2="${W-P}" y2="${H-P}" stroke="#888"/>`;
  svg += `<line x1="${P}" y1="${P}" x2="${P}" y2="${H-P}" stroke="#888"/>`;
  svg += `<text x="${W/2}" y="${H-12}" text-anchor="middle" font-size="12" fill="currentColor">molar weight (g/mol)</text>`;
  svg += `<text x="14" y="${H/2}" font-size="12" fill="currentColor" transform="rotate(-90 14 ${H/2})">epsilon_k (K)</text>`;
  rows.forEach(r => {
    const c = r.has_association ? "#c0504d" : "#2a6f97";
    svg += `<circle cx="${px(r.molarweight)}" cy="${py(r.epsilon_k)}" r="3" fill="${c}" opacity="0.7"><title>${esc(r.name)}</title></circle>`;
  });
  document.getElementById("scatter").innerHTML = svg;
  drawHist(rows);
  const top = [...rows].sort((a, b) => b.molarweight - a.molarweight).slice(0, 15);
  document.getElementById("tbl").innerHTML = top.map(r =>
    `<tr><td>${esc(r.name)}</td><td>${esc(r.model)}</td><td>${r.molarweight.toFixed(2)}</td><td>${r.m}</td><td>${r.sigma}</td><td>${r.epsilon_k}</td></tr>`).join("");
}
["model", "assoc", "mwMin", "mwMax"].forEach(id => document.getElementById(id).addEventListener("input", draw));
draw();
</script></body></html>
"""


def build_dashboard(csv_path: str | Path, out_html: str | Path) -> Path:
    df = pd.read_csv(csv_path)
    cols = ["name", "model", "molarweight", "m", "sigma", "epsilon_k", "has_association"]
    rows = df[cols].copy()
    rows["has_association"] = rows["has_association"].astype(bool)
    rows = rows.round(4).to_dict(orient="records")
    html = (TEMPLATE.replace("__DATA__", json.dumps(rows, ensure_ascii=False))
                    .replace("__LOGIC__", LOGIC_JS))
    out = Path(out_html)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out
