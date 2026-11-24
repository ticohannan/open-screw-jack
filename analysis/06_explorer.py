# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 06 - Browser explorer
# Run from the repo root after 00-05:  `python analysis/06_explorer.py`
# Writes `docs/explorer/index.html` (plus `docs/explorer/img/`): pick a variant, a load and a lean,
# and see whether it is within the allowable and why. Open the file in any browser.

# %%
import sys, pathlib, json, shutil
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import designs as dz
from osj.notes import NOTES
TAB, OUT = ROOT / "results/tables", ROOT / "docs/explorer"
(OUT / "img").mkdir(parents=True, exist_ok=True)

ls = pd.read_csv(TAB / "limit_states_all.csv")
dec = pd.read_csv(TAB / "decision_table.csv").set_index("variant")
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
rack = pd.read_csv(TAB / "stack_racking.csv")
curves = json.loads((TAB / "racking_curves.json").read_text())
LEANS = [0.5, 1, 2, 3, 4, 5, 7.5, 10]
variants = []
for j in dz.VARIANTS:
    k = j.key
    shutil.copy(ROOT / "cad/img" / f"{k}.png", OUT / "img" / f"{k}.png")
    sub = ls[(ls.variant == k) & ls.kind.isin(["strength", "wood"])].sort_values("allowable")
    r = rack[rack.variant == k]
    variants.append(dict(
        key=k, title=j.title, source=j.source, height=round(j.height, 1), **NOTES[k],
        braced=float(dec.loc[k, "braced_plumb"]), governs=str(sub.iloc[0]["mode"]),
        turn=float(dec.loc[k, "turn under load"]),
        lean=([float(lean.loc[k, f"{a:g} deg"]) for a in LEANS] if k in lean.index else None),
        limits=[dict(mode=m, allow=round(float(a)), kind=kd) for m, a, kd in zip(sub["mode"], sub["allowable"], sub["kind"])],
        yield_lean=({str(int(p)): (None if pd.isna(v) else float(v)) for p, v in zip(r.P_lb, r.screw_yield_deg)} if len(r) else None),
        curves=curves.get(k)))
data = dict(leans=LEANS, variants=variants, repo="https://github.com/ticohannan/open-screw-jack")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Screw jack selector</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root {
  /* layout: one column; controls, then verdict, then the evidence for it */
  --bg: #eef0f2; --surface: #fbfbfa; --ink: #14181d; --ink2: #4d5762; --line: #d3d8dd;
  --accent: #b9471a; --series: #2a78d6; --series2: #eb6834; --muted: #898781;
  --good: #0b6e0b; --good-bg: #e2f1e2; --warn: #7a4f00; --warn-bg: #fbecc8; --bad: #a3221b; --bad-bg: #f8dedb;
  --display: "Barlow Condensed", "Arial Narrow", sans-serif; --body: "IBM Plex Sans", system-ui, sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --bg: #101316; --surface: #191d21; --ink: #eceff1; --ink2: #b4bcc4; --line: #30363c;
    --accent: #f08a5d; --series: #5598e7; --series2: #f08a5d; --muted: #8b9199;
    --good: #7fd67f; --good-bg: #153015; --warn: #f3c969; --warn-bg: #3a2c08; --bad: #f29a94; --bad-bg: #3d1614;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #101316; --surface: #191d21; --ink: #eceff1; --ink2: #b4bcc4; --line: #30363c;
  --accent: #f08a5d; --series: #5598e7; --series2: #f08a5d; --muted: #8b9199;
  --good: #7fd67f; --good-bg: #153015; --warn: #f3c969; --warn-bg: #3a2c08; --bad: #f29a94; --bad-bg: #3d1614;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--body); font-size: 15px; line-height: 1.45; }
main { max-width: 760px; margin: 0 auto; padding: 20px 16px 48px; display: grid; grid-template-columns: minmax(0, 1fr); gap: 16px; }
h1 { font-family: var(--display); font-weight: 600; font-size: 34px; line-height: 1.05; margin: 0; text-wrap: balance; letter-spacing: .01em; }
h2 { font-family: var(--display); font-weight: 600; font-size: 22px; margin: 0 0 8px; text-wrap: balance; }
p { margin: 0; max-width: 65ch; }
.lede { color: var(--ink2); }
.caution { border-left: 4px solid var(--accent); padding: 8px 12px; background: var(--surface); font-size: 14px; }
section { background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 14px; display: grid; grid-template-columns: minmax(0, 1fr); gap: 12px; min-width: 0; }
label { font-weight: 500; font-size: 13px; color: var(--ink2); display: grid; grid-template-columns: minmax(0, 1fr); gap: 4px; min-width: 0; }
select { width: 100%; min-width: 0; text-overflow: ellipsis; }
select, button { font: inherit; color: var(--ink); background: var(--bg); border: 1px solid var(--line); border-radius: 4px; padding: 9px 10px; }
select:focus-visible, button:focus-visible, input:focus-visible, summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
input[type=range] { width: 100%; accent-color: var(--accent); }
.row { display: flex; gap: 12px; flex-wrap: wrap; }
.row > * { flex: 1 1 200px; min-width: 0; }
.val { font-variant-numeric: tabular-nums; color: var(--ink); font-weight: 600; }
.seg { display: flex; border: 1px solid var(--line); border-radius: 4px; overflow: hidden; }
.seg button { flex: 1; border: 0; border-radius: 0; background: var(--bg); padding: 10px 6px; cursor: pointer; }
.seg button[aria-pressed="true"] { background: var(--ink); color: var(--surface); font-weight: 600; }
.verdict { display: grid; gap: 6px; padding: 12px; border-radius: 6px; border: 1px solid var(--line); }
.verdict.good { background: var(--good-bg); } .verdict.warn { background: var(--warn-bg); } .verdict.bad { background: var(--bad-bg); }
.pill { font-family: var(--display); font-size: 26px; font-weight: 600; line-height: 1.1; }
.good .pill { color: var(--good); } .warn .pill { color: var(--warn); } .bad .pill { color: var(--bad); }
.nums { display: flex; gap: 18px; flex-wrap: wrap; font-variant-numeric: tabular-nums; }
.nums div { display: grid; } .nums b { font-size: 20px; } .nums span { font-size: 12px; color: var(--ink2); }
img { max-width: 100%; height: auto; border-radius: 4px; border: 1px solid var(--line); background: #fcfcfb; }
ul { margin: 0; padding-left: 18px; display: grid; gap: 4px; }
.cols { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
.tag { font-size: 12px; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; color: var(--ink2); }
.chart { width: 100%; min-width: 0; }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; font-size: 13px; font-variant-numeric: tabular-nums; width: 100%; }
th, td { text-align: right; padding: 5px 8px; border-bottom: 1px solid var(--line); white-space: nowrap; }
th:first-child, td:first-child { text-align: left; }
th { color: var(--ink2); font-weight: 500; }
summary { cursor: pointer; font-weight: 600; }
a { color: var(--accent); }
footer { color: var(--ink2); font-size: 13px; }
</style>
</head>
<body>
<main>
  <header style="display:grid;gap:8px">
    <h1>Screw jack selector</h1>
    <p class="lede">Shop-built screw jacks for pier-and-beam house leveling: pick a design, the load on it and how far out of plumb it is.</p>
    <p class="caution"><strong>Calculated, not tested.</strong> Allowables assume code-minimum steel, sound welds and Southern Pine No.2 at 565 psi. Proof-load a jack before trusting it and keep cribbing beside every jack.</p>
  </header>

  <section aria-label="Inputs">
    <label for="variant">Design
      <select id="variant"></select>
    </label>
    <div class="row">
      <label for="load">Load on the jack <span class="val" id="loadOut"></span>
        <input type="range" id="load" min="500" max="16000" step="250" value="3000">
      </label>
      <label for="lean">Out of plumb <span class="val" id="leanOut"></span>
        <input type="range" id="lean" min="0" max="10" step="0.5" value="2">
      </label>
    </div>
    <div>
      <div class="tag" id="condLabel">Sideways support</div>
      <div class="seg" role="group" aria-labelledby="condLabel">
        <button type="button" id="condFree" aria-pressed="true">Jack stands on its own</button>
        <button type="button" id="condBraced" aria-pressed="false">House is braced</button>
      </div>
    </div>
  </section>

  <section aria-live="polite">
    <div class="verdict" id="verdict">
      <div class="pill" id="pill"></div>
      <p id="why"></p>
      <div class="nums">
        <div><b id="nAllow"></b><span>allowable here</span></div>
        <div><b id="nUtil"></b><span>of allowable used</span></div>
        <div><b id="nTurn"></b><span>limit for turning the screw under load</span></div>
      </div>
      <p id="extra"></p>
    </div>
  </section>

  <section>
    <h2 id="vTitle"></h2>
    <p id="vVerdict"></p>
    <img id="vImg" alt="">
    <div class="cols">
      <div><div class="tag">Safe for</div><ul id="vUse"></ul></div>
      <div><div class="tag">Not for</div><ul id="vDont"></ul></div>
      <div><div class="tag">Changes that fix the weak points</div><ul id="vFix"></ul></div>
    </div>
  </section>

  <section>
    <h2>Allowable load against lean</h2>
    <div class="chart" id="cLean"></div>
    <p class="lede">Free-standing values are the tip-over load divided by 2.5, capped by the plumb allowable.</p>
  </section>

  <section>
    <h2>What fails first when plumb</h2>
    <div class="chart" id="cLimits"></div>
    <p class="lede">Allowable load for each failure mode. The line is the load you entered.</p>
  </section>

  <section id="curveSec">
    <h2>Sideways force the jack can resist</h2>
    <div class="chart" id="cCurve"></div>
    <p class="lede" id="curveNote"></p>
  </section>

  <section>
    <details>
      <summary>All designs as a table</summary>
      <div class="scroll" style="margin-top:10px"><table id="tbl"></table></div>
    </details>
  </section>

  <footer>
    <p>Code, CAD, solver inputs, every table and the bibliography: <a id="repo" href="#"></a>. BSD 3-Clause, copyright 2026 Tico Hannan.</p>
  </footer>
</main>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<script>
const DATA = __DATA__;
const $ = id => document.getElementById(id);
const fmt = v => Math.round(v).toLocaleString("en-US") + " lb";
let cond = "free";

function allowableAt(v, lean) {            // pure: allowable load for a variant at a lean, free-standing
  if (!v.lean) return null;
  const L = DATA.leans, A = v.lean;
  if (lean <= L[0]) return A[0];
  for (let i = 1; i < L.length; i++) {
    if (lean <= L[i]) return A[i - 1] + (A[i] - A[i - 1]) * (lean - L[i - 1]) / (L[i] - L[i - 1]);
  }
  return A[A.length - 1];
}
function nearestCurve(v, load) {
  if (!v.curves) return null;
  const keys = Object.keys(v.curves).map(Number);
  if (!keys.length) return null;
  const k = keys.reduce((a, b) => Math.abs(b - load) < Math.abs(a - load) ? b : a);
  return { P: k, c: v.curves[String(k)] };
}
function interp(xs, ys, x) {
  if (x <= xs[0]) return ys[0];
  for (let i = 1; i < xs.length; i++) if (x <= xs[i]) return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]);
  return null;
}
function css(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
function chartWidth() {                    // card inner width; set explicitly so a chart can never be wider than its card
  return Math.min(document.documentElement.clientWidth, 760) - 62;
}
function baseLayout(xTitle, yTitle, h) {
  const ink2 = css("--ink2"), line = css("--line");
  return { width: chartWidth(), height: h, autosize: false, margin: { l: 56, r: 12, t: 56, b: 44 }, paper_bgcolor: "rgba(0,0,0,0)", plot_bgcolor: "rgba(0,0,0,0)",
    font: { family: "IBM Plex Sans, system-ui, sans-serif", size: 12, color: ink2 },
    xaxis: { title: { text: xTitle }, gridcolor: line, zerolinecolor: line, linecolor: line },
    yaxis: { title: { text: yTitle }, gridcolor: line, zerolinecolor: line, linecolor: line, rangemode: "tozero" },
    legend: { orientation: "h", y: 1.02, yanchor: "bottom", x: 0 }, showlegend: true };
}
const CFG = { displayModeBar: false };

function render() {
  const v = DATA.variants.find(d => d.key === $("variant").value);
  const load = +$("load").value, lean = +$("lean").value;
  $("loadOut").textContent = fmt(load); $("leanOut").textContent = lean.toFixed(1) + "°";
  const free = cond === "free";
  let allow = free ? allowableAt(v, lean) : v.braced;
  if (allow === null) allow = v.braced;
  const util = allow > 0 ? load / allow : Infinity;
  const box = $("verdict");
  let cls, pill, why;
  if (util <= 0.8) { cls = "good"; pill = "✓ Within the allowable"; }
  else if (util <= 1.0) { cls = "warn"; pill = "! At the limit"; }
  else { cls = "bad"; pill = "✕ Over the allowable"; }
  if (free) {
    why = allow > 0 ? `Standing on its own at ${lean.toFixed(1)}°, ${v.key} is allowed ${fmt(allow)}.`
                    : `Standing on its own at ${lean.toFixed(1)}°, ${v.key} has no allowable load: it can tip.`;
    if (!v.lean) why = `${v.key} has no free-standing analysis; the plumb allowable is shown.`;
  } else {
    why = `With the beam held sideways, ${v.key} is allowed ${fmt(allow)}, governed by ${v.governs}.`;
  }
  box.className = "verdict " + cls; $("pill").textContent = pill; $("why").textContent = why;
  $("nAllow").textContent = fmt(allow); $("nUtil").textContent = isFinite(util) ? Math.round(util * 100) + " %" : "over";
  $("nTurn").textContent = fmt(v.turn);
  const extra = [];
  if (load > v.turn) extra.push("Do not turn the screw at this load: lift with a bottle jack, then run the nut up.");
  const nc = nearestCurve(v, load);
  if (!free && lean > 0 && nc) {
    const h = interp(nc.c.lean, nc.c.h_pct, lean);
    if (h !== null && h < 0) extra.push(`At this lean the jack pushes the house sideways with about ${Math.abs(h).toFixed(1)} % of the load (${fmt(Math.abs(h) / 100 * load)}).`);
  }
  if (v.yield_lean) {
    const ks = Object.keys(v.yield_lean).map(Number), k = ks.reduce((a, b) => Math.abs(b - load) < Math.abs(a - load) ? b : a);
    const y = v.yield_lean[String(k)];
    if (y !== null && lean >= y) extra.push(`The screw starts to bend permanently at about ${y.toFixed(1)}° of lean at this load.`);
  }
  $("extra").textContent = extra.join(" ");

  $("vTitle").textContent = `${v.key}: ${v.title}`;
  $("vVerdict").textContent = v.verdict;
  $("vImg").src = `img/${v.key}.png`; $("vImg").alt = `${v.key}: outside view and half section`;
  for (const [id, arr] of [["vUse", v.use], ["vDont", v.dont], ["vFix", v.fix]]) {
    $(id).replaceChildren(...arr.map(t => { const li = document.createElement("li"); li.textContent = t; return li; }));
  }

  const s1 = css("--series"), s2 = css("--series2"), ink = css("--ink"), bad = css("--bad");
  // chart 1: allowable against lean
  const t1 = [];
  if (v.lean) t1.push({ x: DATA.leans, y: v.lean, mode: "lines+markers", name: "stands on its own", line: { color: s1, width: 2 }, marker: { size: 7 },
    hovertemplate: "%{x}°: %{y:,.0f} lb<extra>stands on its own</extra>" });
  t1.push({ x: [0, 10], y: [v.braced, v.braced], mode: "lines", name: "house braced, plumb", line: { color: s2, width: 2, dash: "dash" },
    hovertemplate: "%{y:,.0f} lb<extra>house braced, plumb</extra>" });
  t1.push({ x: [lean], y: [load], mode: "markers", name: "your case", marker: { size: 13, color: ink, symbol: "x" },
    hovertemplate: "%{x}°, %{y:,.0f} lb<extra>your case</extra>" });
  Plotly.react("cLean", t1, baseLayout("out of plumb, degrees", "allowable load, lb", 330), CFG);
  // chart 2: limit states
  const lim = v.limits.slice().reverse();
  const short = m => m.length > 44 ? m.slice(0, 43) + "…" : m;
  const t2 = [{ type: "bar", orientation: "h", y: lim.map(d => short(d.mode)), x: lim.map(d => d.allow),
    marker: { color: lim.map(d => d.allow < load ? bad : s1) }, text: lim.map(d => (d.allow < load ? "exceeded • " : "") + Math.round(d.allow).toLocaleString("en-US")),
    textposition: "auto", customdata: lim.map(d => d.mode), hovertemplate: "%{customdata}<br>%{x:,.0f} lb<extra></extra>" }];
  const l2 = baseLayout("allowable load, lb", "", 60 + 34 * lim.length); l2.showlegend = false; l2.margin.l = 8; l2.margin.t = 20; l2.yaxis.showticklabels = false;
  l2.annotations = lim.map((d, i) => ({ x: 0, y: i, xref: "paper", yref: "y", text: short(d.mode), showarrow: false, xanchor: "left", yshift: 15,
    font: { size: 10.5, color: css("--ink2") } }));
  l2.shapes = [{ type: "line", x0: load, x1: load, y0: -0.5, y1: lim.length - 0.5, line: { color: ink, width: 2 } }];
  l2.bargap = 0.55;
  Plotly.react("cLimits", t2, l2, CFG);
  // chart 3: sideways resistance
  if (nc) {
    $("curveSec").hidden = false;
    const t3 = [{ x: nc.c.lean, y: nc.c.h_pct, mode: "lines", name: `at ${Math.round(nc.P).toLocaleString("en-US")} lb`, line: { color: s1, width: 2 },
      fill: "tozeroy", fillcolor: s1 + "22", hovertemplate: "%{x:.1f}°: %{y:.1f} % of load<extra></extra>" }];
    const l3 = baseLayout("lean, degrees", "sideways resistance, % of load", 280); l3.showlegend = false; l3.margin.t = 12; l3.yaxis.rangemode = "normal";
    l3.shapes = [{ type: "line", x0: lean, x1: lean, y0: 0, y1: 1, yref: "paper", line: { color: ink, width: 2 } }];
    Plotly.react("cCurve", t3, l3, CFG);
    $("curveNote").textContent = `Stack model at ${Math.round(nc.P).toLocaleString("en-US")} lb, the nearest analysed load. Above zero the jack pushes back toward plumb; ` +
      `where the curve crosses zero it falls over unless the house is braced. Mean wood strength, no safety factor.`;
  } else { $("curveSec").hidden = true; }
}

function init() {
  const sel = $("variant");
  for (const v of DATA.variants) { const o = document.createElement("option"); o.value = v.key; o.textContent = `${v.key}  ${v.title}`; sel.appendChild(o); }
  sel.value = "D1-B";
  $("repo").href = DATA.repo; $("repo").textContent = DATA.repo.replace("https://", "");
  const head = ["design", "height, in", "plumb and braced", ...DATA.leans.map(a => a + "°"), "turn under load"];
  const rows = DATA.variants.map(v => [v.key, v.height, Math.round(v.braced).toLocaleString("en-US"),
    ...(v.lean ? v.lean.map(a => Math.round(a).toLocaleString("en-US")) : DATA.leans.map(() => "-")), Math.round(v.turn).toLocaleString("en-US")]);
  const tbl = $("tbl");
  const tr = cells => { const r = document.createElement("tr"); cells.forEach(c => { const e = document.createElement("td"); e.textContent = c; r.appendChild(e); }); return r; };
  const hr = document.createElement("tr"); head.forEach(h => { const e = document.createElement("th"); e.textContent = h; hr.appendChild(e); }); tbl.appendChild(hr);
  rows.forEach(r => tbl.appendChild(tr(r)));
  for (const id of ["variant", "load", "lean"]) $(id).addEventListener("input", render);
  $("condFree").addEventListener("click", () => { cond = "free"; $("condFree").setAttribute("aria-pressed", "true"); $("condBraced").setAttribute("aria-pressed", "false"); render(); });
  $("condBraced").addEventListener("click", () => { cond = "braced"; $("condBraced").setAttribute("aria-pressed", "true"); $("condFree").setAttribute("aria-pressed", "false"); render(); });
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", render);
  addEventListener("resize", render);
  new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  render();
}
if (typeof document !== "undefined") init();
if (typeof module !== "undefined") module.exports = { allowableAt, interp };
</script>
</body>
</html>
"""
(OUT / "index.html").write_text(HTML.replace("__DATA__", json.dumps(data, separators=(",", ":"))))
print("wrote", OUT / "index.html", round((OUT / "index.html").stat().st_size / 1024), "kB")
