# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 28 - Site soil near the McIlhenny house from public TxDOT borings
# Run from the repo root:  `python analysis/28_geotech.py`  (a few seconds; needs pyproj)
#
# Reads the boring data in `data/geotech/` (the SH 35 logs pulled from the report's text layer by
# `tools/geotech_extract_sh35.py`, the downtown NHHIP reports pulled by `tools/geotech_extract_nhhip.py`, and the SH 288
# logs read from the scans), places every boring on the map,
# measures its distance to Scott St at I-45, and builds an expected soil profile for old pier-and-beam houses
# there: a typical value and a worst value for each depth band. Writes `results/tables/geotech_*.csv`,
# `results/figs/geotech_*.png`, `docs/geotech.md` and the interactive map `docs/geotech/map.html`.

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pyproj import Transformer
from osj import geotech as gt, house
from osj.kit import psf

BORING_TAGS = ("TXDOT-SH35", "TXDOT-086", "TXDOT-085", "TXDOT-022", "TXDOT-3B", "TXDOT-SEG3", "TXDOT-UPRR2", "TXDOT-UPRRWB")
DATA, TAB, FIG, DOC = ROOT / "data/geotech", ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
for d in (TAB, FIG):
    d.mkdir(parents=True, exist_ok=True)
TO_WGS = {c: Transformer.from_crs(f"EPSG:{c}", "EPSG:4326", always_xy=True) for c in (gt.EPSG_NAD83_SC_FT, gt.EPSG_NAD27_SC_FT)}
CSJ_TAG = {"0598-01-085": "TXDOT-085", "0598-01-046": "TXDOT-046", "0598-01-027": "TXDOT-027"}

# %% [markdown]
# ## Borings: where they are and what ground they stand on

# %%
s35 = pd.read_csv(DATA / "sh35_borings.csv", dtype={"water_drilling_ft": str})
lon, lat = TO_WGS[gt.EPSG_NAD83_SC_FT].transform(s35.easting_ftUS.values, s35.northing_ftUS.values)


def water35(r):
    if str(r.water_15min_ft) not in ("", "nan"):
        return float(r.water_15min_ft), "15 min after drilling"
    if str(r.water_drilling_ft) == "dry":
        return np.nan, f"dry to {r.depth_ft} ft"
    if str(r.water_drilling_ft) not in ("", "nan"):
        return float(r.water_drilling_ft), "during drilling"
    return np.nan, "wet rotary from the start; not read"


w = [water35(r) for r in s35.itertuples()]
bor = pd.DataFrame(dict(tag="TXDOT-SH35", boring=s35.boring, lat=lat, lon=lon, ground_elev_ft=s35.ground_elev_ft, depth_ft=s35.depth_ft,
                        fill_ft=s35.fill_ft, water_ft=[x[0] for x in w], water_note=[x[1] for x in w], note=""))
bor["setting"] = np.where(bor.fill_ft > gt.FILL_MAX_FT, "fill", np.where(bor.ground_elev_ft < gt.BAYOU_ELEV_FT, "bayou low ground", "upland"))

oth = pd.read_csv(DATA / "borings_other.csv")
olat, olon = [], []
for r in oth.itertuples():
    if pd.isna(r.crs):
        olat.append(np.nan); olon.append(np.nan)
    elif int(r.crs) == 4326:
        olat.append(r.y); olon.append(r.x)
    else:
        x, y = TO_WGS[int(r.crs)].transform(r.x, r.y); olat.append(y); olon.append(x)
oth = oth.assign(lat=olat, lon=olon)
# downtown NHHIP reports (St. Emanuel St, I-45 Segment 3, UPRR at IH 10): setting from fill and ground elevation, as for SH 35
nh = pd.read_csv(DATA / "nhhip_borings.csv")
nlat, nlon = [], []
for r in nh.itertuples():
    if pd.isna(r.x):
        nlat.append(np.nan); nlon.append(np.nan)
    elif int(r.crs) == 4326:
        nlat.append(r.y); nlon.append(r.x)
    else:
        x, y = TO_WGS[int(r.crs)].transform(r.x, r.y); nlat.append(y); nlon.append(x)
nh = nh.assign(lat=nlat, lon=nlon, note=nh.loc_note)
nh["setting"] = np.where(nh.fill_ft > gt.FILL_MAX_FT, "fill", np.where(nh.ground_elev_ft < gt.BAYOU_ELEV_FT, "bayou low ground", "upland"))
cols = ["tag", "boring", "lat", "lon", "ground_elev_ft", "depth_ft", "fill_ft", "water_ft", "water_note", "setting", "note"]
bor = pd.concat([bor, oth[cols], nh[cols]], ignore_index=True)
bor["dist_mi"] = [gt.miles(a, b) if not pd.isna(a) else np.nan for a, b in zip(bor.lat, bor.lon)]
bor = bor.sort_values("dist_mi", na_position="last").reset_index(drop=True)
bor.round(5).to_csv(TAB / "geotech_borings.csv", index=False)

rep = pd.read_csv(DATA / "reports.csv")
rep["dist_mi"] = [gt.miles(a, b) if not pd.isna(a) else np.nan for a, b in zip(rep.lat, rep.lon)]
reported = pd.read_csv(DATA / "reported.csv")

# %% [markdown]
# ## Samples: one table for all reports, with strength in psf and the liquidity index

# %%
a = pd.read_csv(DATA / "sh35_samples.csv").assign(tag="TXDOT-SH35", source="log text layer")
b = pd.read_csv(DATA / "read_from_scans/0598-01-086_macgregor_holcombe.csv").assign(tag="TXDOT-086", source="read from scan")
c = pd.read_csv(DATA / "read_from_scans/sh288_other.csv").assign(source="read from scan")
# 1969 laboratory logs on the 1977 as-built plans: cohesion (psi) and friction angle from the test; moisture digitized from the plotted dots
h69 = pd.read_csv(DATA / "read_from_scans/0598-01-022_1969_holcombe_ost.csv").assign(tag="TXDOT-022", source="read from scan")
h69["deviator"] = 2 * h69.cohesion_psi          # so that Su = cohesion (friction ignored: a lower bound at these depths)

c["tag"] = c.report.map(CSJ_TAG)
nsm = pd.read_csv(DATA / "nhhip_samples.csv").drop(columns=["page"])
fug = pd.read_csv(DATA / "read_from_scans/0027-13-200_fugro_b45_b59.csv").drop(columns=["note"]).assign(tag="TXDOT-3B", source="read from scan")
smp = pd.concat([a, b, c.drop(columns=["report"]), h69.drop(columns=["cohesion_psi"]), nsm, fug], ignore_index=True)
smp["pp_cap"] = smp.pp_tsf.astype(str).str.endswith("+")
smp["pp"] = pd.to_numeric(smp.pp_tsf.astype(str).str.rstrip("+"), errors="coerce")
for col in ("MC", "LL", "PI", "deviator", "lat_press", "wet_den", "depth_ft"):
    smp[col] = pd.to_numeric(smp[col], errors="coerce")
zero_dev = smp[smp.deviator <= 0]            # Segment 3 prints 0.0 in the deviator column where no test was run
smp.loc[smp.deviator <= 0, "deviator"] = np.nan
smp["su_lab_psf"] = gt.su_from_deviator_psf(smp.deviator)
smp["su_pp_psf"] = gt.su_from_pp_psf(smp.pp)
smp["su_psf"] = smp.su_lab_psf          # statistics use lab tests (UC, UU) only: near the site the pocket penetrometer read about twice the lab value
smp["PL"] = smp.LL - smp.PI
smp["LI"] = (smp.MC - smp.PL) / smp.PI
smp = smp.merge(bor[["tag", "boring", "setting", "dist_mi", "fill_ft"]], on=["tag", "boring"], how="left")
smp["in_fill"] = smp.depth_ft < smp.fill_ft.fillna(0)
smp.round(3).to_csv(TAB / "geotech_samples.csv", index=False)

# %% [markdown]
# ## Expected profile at Scott St / I-45
# Upland natural ground only (the site is about 1.5 mi from Brays Bayou and Buffalo Bayou). Two groups:
# the borings within `NEAR_MI` of the site (SH 35 north end, beside the UH campus), and all upland borings
# weighted by 1/d^2. Typical = weighted median. Worst for swell = 90th percentile of PI and LL; worst for
# bearing = 10th percentile of Su. Bayou-bank and fill borings are summarized beside them as the worst setting.


# %%
def wq(x, w, q):
    """Weighted quantile."""
    m = ~(np.isnan(x) | np.isnan(w))
    x, w = x[m], w[m]
    if len(x) == 0:
        return np.nan
    i = np.argsort(x); x, w = x[i], w[i]
    cw = (np.cumsum(w) - 0.5 * w) / w.sum()
    return float(np.interp(q, cw, x))


def band(df, lo, hi, weighted):
    d = df[(df.depth_ft >= lo) & (df.depth_ft < hi) & ~df.in_fill]
    wts = (1.0 / np.maximum(d.dist_mi.values, 0.25) ** gt.IDW_POWER) if weighted else np.ones(len(d))
    out = dict(depth=f"{lo}-{hi}", lo=lo, hi=hi, n_samples=len(d), n_borings=d.boring.nunique())
    for col, qs in (("LL", (0.5, 0.9)), ("PI", (0.5, 0.9)), ("MC", (0.1, 0.5, 0.9)), ("su_psf", (0.1, 0.5)), ("su_pp_psf", (0.5,)), ("LI", (0.5,))):
        for q in qs:
            out[f"{col}_p{int(q * 100)}"] = wq(d[col].values.astype(float), wts, q)
    return out


groups = {"nearest": smp[(smp.setting == "upland") & (smp.dist_mi <= gt.NEAR_MI)],
          "upland": smp[smp.setting == "upland"],
          "bayou": smp[smp.setting.isin(["bayou bank", "bayou low ground"])],
          "fill": smp[smp.setting == "fill"]}
prof = []
for g, df in groups.items():
    for lo, hi in gt.DEPTH_BINS_FT:
        prof.append(dict(group=g, **band(df, lo, hi, weighted=(g == "upland"))))
prof = pd.DataFrame(prof)
prof.round(2).to_csv(TAB / "geotech_profile_groups.csv", index=False)

P = {g: prof[prof.group == g].set_index("depth") for g in groups}
exp = []
for lo, hi in gt.DEPTH_BINS_FT:
    k = f"{lo}-{hi}"
    n, u = P["nearest"].loc[k], P["upland"].loc[k]
    pick = lambda col, f: f([v for v in (n[col], u[col]) if not pd.isna(v)]) if not (pd.isna(n[col]) and pd.isna(u[col])) else np.nan
    exp.append(dict(depth=k, lo=lo, hi=hi,
                    LL_typ=u.LL_p50, LL_worst=pick("LL_p90", max), PI_typ=u.PI_p50, PI_worst=pick("PI_p90", max),
                    MC_typ=u.MC_p50, MC_dry=pick("MC_p10", min), MC_wet=pick("MC_p90", max),
                    su_typ_psf=u.su_psf_p50, su_worst_psf=pick("su_psf_p10", min), su_pp_typ_psf=u.su_pp_psf_p50,
                    su_bayou_psf=P["bayou"].loc[k].su_psf_p10, PI_bayou=P["bayou"].loc[k].PI_p90,
                    n_near=int(n.n_samples), n_upland=int(u.n_samples)))
exp = pd.DataFrame(exp)
exp["q_allow_typ_psf"] = gt.pad_allowable_psf(exp.su_typ_psf)
exp["q_allow_worst_psf"] = gt.pad_allowable_psf(exp.su_worst_psf)
exp["q_allow_bayou_psf"] = gt.pad_allowable_psf(exp.su_bayou_psf)
exp.round(1).to_csv(TAB / "geotech_expected_profile.csv", index=False)

# groundwater: every reading, nearest first, with its kind and the water's elevation
yr = {r.tag: int(__import__("re").findall(r"(\d{4})", str(r.year).split("borings")[-1])[0]) for r in rep.itertuples()}
yr_end = {r.tag: int(__import__("re").findall(r"(\d{4})", str(r.year))[-1]) for r in rep.itertuples()}
gw = bor[~bor.water_ft.isna()][["tag", "boring", "dist_mi", "setting", "ground_elev_ft", "water_ft", "water_note"]].copy()
gw["kind"] = np.where(gw.water_note.str.contains("piezometer"), "piezometer",
                      np.where(gw.water_note.str.contains("min after"), "minutes after drilling", "during drilling"))
gw["water_elev_ft"] = gw.ground_elev_ft - gw.water_ft
gw["year"] = gw.tag.map(yr)
gw.round(2).to_csv(TAB / "geotech_groundwater.csv", index=False)

# expected water table at the site: upland readings that had time to settle, within WATER_MI, since WATER_SINCE, weighted 1/d^2.
# Two ways: the water's elevation (minus the site's ground elevation), and the depth itself. UPRR borings are left out of the
# elevation way (some of their ground elevations come from Google Earth).
wsel = gw[(gw.setting == "upland") & (gw.dist_mi <= gt.WATER_MI) & (gw.year >= gt.WATER_SINCE) & (gw.kind != "during drilling")]
west = []
for kind, d in [("piezometers", wsel[wsel.kind == "piezometer"]), ("10-15 min after drilling", wsel[wsel.kind == "minutes after drilling"]),
                ("both", wsel)]:
    wt = 1 / np.maximum(d.dist_mi, 0.25) ** gt.IDW_POWER
    de = d[~d.tag.str.startswith("TXDOT-UPRR")]; we = 1 / np.maximum(de.dist_mi, 0.25) ** gt.IDW_POWER
    el = float((de.water_elev_ft * we).sum() / we.sum())
    near = d.nsmallest(3, "dist_mi")
    west.append(dict(basis=kind, n=len(d), n_tags=d.tag.nunique(), water_elev_ft=el, depth_from_elev_ft=gt.SITE_GROUND_ELEV_FT - el,
                     depth_idw_ft=float((d.water_ft * wt).sum() / wt.sum()), depth_min_ft=d.water_ft.min(), depth_max_ft=d.water_ft.max(),
                     nearest=", ".join(f"{r.boring} {r.water_ft:g} ft at {r.dist_mi:.1f} mi" for r in near.itertuples())))
west = pd.DataFrame(west)
west.round(1).to_csv(TAB / "geotech_water_estimate.csv", index=False)
reported.to_csv(TAB / "geotech_reported.csv", index=False)
rep.round(2).to_csv(TAB / "geotech_reports.csv", index=False)

# %% [markdown]
# ## Figures: map and depth profiles

# %%
COL = {"TXDOT-SH35": "#1f77b4", "TXDOT-086": "#d62728", "TXDOT-085": "#9467bd", "TXDOT-027": "#2ca02c", "MCC-1977": "#8c564b",
       "TXDOT-046": "#7f7f7f", "THD-1970": "#bcbd22", "TXDOT-012": "#17becf", "TXDOT-022": "#ff7f0e", "TXDOT-094": "#e377c2",
       "TXDOT-3B": "#00a087", "TXDOT-SEG3": "#3c5488", "TXDOT-UPRR2": "#f39b7f", "TXDOT-UPRRWB": "#b09c85"}
MARK = {"upland": "o", "fill": "s", "bayou bank": "v", "bayou low ground": "v"}
kx = math.cos(math.radians(gt.SITE_LAT))
fig, axes = plt.subplots(1, 2, figsize=(13, 7.5), gridspec_kw=dict(width_ratios=[1, 1.15]))
for ax, (x0, x1, y0, y1), title in ((axes[0], (-95.41, -95.32, 29.575, 29.785), "All located borings and reports"),
                                    (axes[1], (-95.39, -95.32, 29.690, 29.785), "Within about 3 mi of the site")):
    for (tag, st), d in bor.dropna(subset=["lat"]).groupby(["tag", "setting"]):
        ax.scatter(d.lon, d.lat, s=22, c=COL.get(tag, "k"), marker=MARK.get(st, "o"), edgecolors="k", linewidths=0.3,
                   label=f"{tag} ({st})", zorder=3)
    old = rep[rep.tag.isin(["THD-1970", "TXDOT-012", "TXDOT-094"])]
    ax.scatter(old.lon, old.lat, s=60, marker="D", facecolors="none", edgecolors=[COL[t] for t in old.tag], linewidths=1.4,
               label="reports with no boring data used (located by cross street)", zorder=2)
    ax.plot(gt.SITE_LON, gt.SITE_LAT, marker="*", ms=18, c="gold", mec="k", zorder=5, label=gt.SITE_NAME)
    for r_mi in (1, 2, 3, 5, 8, 10):
        t = np.linspace(0, 2 * np.pi, 300); rd = r_mi * 1.609344 / 111.2
        ax.plot(gt.SITE_LON + rd * np.cos(t) / kx, gt.SITE_LAT + rd * np.sin(t), c="0.6", lw=0.6, ls=":", zorder=1)
        ax.text(gt.SITE_LON + rd / kx * 0.707, gt.SITE_LAT - rd * 0.707, f"{r_mi} mi", fontsize=7, color="0.4", clip_on=True)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect(1 / kx)
    ax.set_xlabel("longitude"); ax.set_ylabel("latitude"); ax.set_title(title, fontsize=10); ax.grid(alpha=0.2)
for txt, la, lo in (("SH 35 / Spur 5\n(beside UH)", 29.7120, -95.3660), ("SH 288 at MacGregor,\nHolcombe and OST", 29.6915, -95.4070),
                    ("SH 288 at IH 610", 29.6845, -95.3790), ("Almeda-Holmes 1977", 29.6520, -95.4080), ("SH 288 Reed to Orem", 29.648, -95.3790),
                    ("St. Emanuel St", 29.7440, -95.4010), ("I-45 Segment 3\n(downtown)", 29.7640, -95.4010), ("UPRR at IH 10", 29.7790, -95.3700)):
    axes[0].annotate(txt, (lo, la), fontsize=7)
h, l = axes[1].get_legend_handles_labels()
axes[1].legend(h, l, fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1.0), framealpha=0.9)
fig.suptitle("Public TxDOT borings near Scott St at I-45, Houston (no base map; rings are distance from the site)", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "geotech_map.png", dpi=130, bbox_inches="tight"); plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(13, 6.5), sharey=True)
sty = {"nearest": dict(c="#1f77b4", label=f"upland within {gt.NEAR_MI} mi"), "upland": dict(c="0.55", label="upland, farther"),
       "bayou": dict(c="#d62728", label="bayou bank / low ground"), "fill": dict(c="#9467bd", label="fill borings (embankments)")}
for g in ("upland", "nearest", "bayou", "fill"):
    d = groups[g] if g != "upland" else groups["upland"][groups["upland"].dist_mi > gt.NEAR_MI]
    d = d[d.depth_ft <= 30]
    axes[0].scatter(d.PI, d.depth_ft, s=10, alpha=0.7, **sty[g])
    axes[1].scatter(d.MC, d.depth_ft, s=10, alpha=0.7, **sty[g])
    axes[2].scatter(d.su_psf, d.depth_ft, s=10, alpha=0.7, **sty[g])
yy = np.repeat([[lo, hi] for lo, hi in gt.DEPTH_BINS_FT], 1, axis=0)
for ax, typ, worst, nm in ((axes[0], exp.PI_typ, exp.PI_worst, "PI"), (axes[1], exp.MC_typ, exp.MC_wet, "MC"), (axes[2], exp.su_typ_psf, exp.su_worst_psf, "Su")):
    for (lo, hi), t, wv in zip(gt.DEPTH_BINS_FT, typ, worst):
        ax.plot([t, t], [lo, hi], c="k", lw=2)
        ax.plot([wv, wv], [lo, hi], c="orange", lw=2.5)
axes[0].plot([], [], c="k", lw=2, label="expected, typical"); axes[0].plot([], [], c="orange", lw=2.5, label="expected, worst")
axes[0].set_xlabel("plasticity index PI (%)"); axes[1].set_xlabel("moisture content (%)  [worst line = wettest]")
axes[2].set_xlabel("undrained shear strength Su (psf), UC and UU tests"); axes[2].axvline(house.SOIL_PSF / gt.NC_SURFACE * gt.FS_BEARING, c="g", ls="--", lw=1)
axes[2].text(house.SOIL_PSF / gt.NC_SURFACE * gt.FS_BEARING + 80, 1.5, "Su that allows\n1,500 psf at FS 3", fontsize=7, color="g", va="top")
axes[0].set_ylabel("depth below grade (ft)"); axes[0].invert_yaxis()
for ax in axes: ax.grid(alpha=0.25)
axes[0].legend(fontsize=7, loc="lower left")
fig.suptitle("Soil with depth near Scott St at I-45 (screening: transcribed TxDOT logs)", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "geotech_profiles.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Interactive map (Leaflet, OpenStreetMap tiles; opens in a browser)

# %%
pts = []
for r in bor.dropna(subset=["lat"]).itertuples():
    d = smp[(smp.tag == r.tag) & (smp.boring == r.boring)]
    top = d[d.depth_ft < 10]
    pts.append(dict(lat=round(r.lat, 6), lon=round(r.lon, 6), tag=r.tag, b=r.boring, set=r.setting, d=round(r.dist_mi, 2),
                    el=None if pd.isna(r.ground_elev_ft) else r.ground_elev_ft, dep=None if pd.isna(r.depth_ft) else r.depth_ft,
                    fill=None if pd.isna(r.fill_ft) else r.fill_ft, gw=None if pd.isna(r.water_ft) else r.water_ft,
                    pi=None if top.PI.isna().all() else int(top.PI.max()), mc=None if top.MC.isna().all() else f"{int(top.MC.min())}-{int(top.MC.max())}",
                    n=len(d), col=COL.get(r.tag, "#000")))
for r in rep[rep.tag.isin(["THD-1970", "TXDOT-012", "TXDOT-094"])].itertuples():
    pts.append(dict(lat=r.lat, lon=r.lon, tag=r.tag, b=r.title, set="report location (approx.)", d=round(r.dist_mi, 2), el=None, dep=None, fill=None,
                    gw=None, pi=None, mc=None, n=0, col=COL[r.tag]))
html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>TxDOT borings near Scott St at I-45, Houston</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<style>html,body,#map{height:100%;margin:0;font-family:system-ui,sans-serif}.box{background:#fff;padding:6px 9px;border-radius:4px;font-size:12px;line-height:1.4;box-shadow:0 1px 4px #0004}</style>
</head><body><div id="map"></div><script>
const P = __PTS__, S = __SITE__;
const m = L.map('map').setView([S.lat, S.lon], 13);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'}).addTo(m);
[1, 2, 3, 5].forEach(r => L.circle([S.lat, S.lon], {radius: r * 1609.344, color: '#888', weight: 1, fill: false, dashArray: '3 4'}).bindTooltip(r + ' mi').addTo(m));
L.marker([S.lat, S.lon]).bindPopup('<b>' + S.name + '</b><br>reference point for distances').addTo(m);
const f = v => v === null ? '-' : v;
P.forEach(p => {
  const sh = p.set.startsWith('report') ? 9 : 6;
  L.circleMarker([p.lat, p.lon], {radius: sh, color: '#000', weight: 0.6, fillColor: p.col, fillOpacity: p.set.startsWith('report') ? 0.25 : 0.85})
   .bindPopup('<b>' + p.b + '</b> (' + p.tag + ')<br>' + p.set + ', ' + p.d + ' mi from the site<br>ground El ' + f(p.el) + ' ft, depth ' + f(p.dep) +
              ' ft, fill ' + f(p.fill) + ' ft<br>water ' + f(p.gw) + ' ft<br>top 10 ft: max PI ' + f(p.pi) + ', MC ' + f(p.mc) + ' %<br>' + p.n + ' sample lines')
   .addTo(m);
});
const lg = L.control({position: 'bottomleft'});
lg.onAdd = () => { const d = L.DomUtil.create('div', 'box'); d.innerHTML = '<b>Public TxDOT borings</b><br>' +
  Object.entries(__COL__).map(([k, c]) => '<span style="color:' + c + '">&#9679;</span> ' + k).join('<br>') +
  '<br>faint large circles: 1970s report locations (approximate)<br>Data: data/geotech in open-screw-jack'; return d; };
lg.addTo(m);
</script></body></html>
"""
html = (html.replace("__PTS__", json.dumps(pts)).replace("__COL__", json.dumps(COL))
        .replace("__SITE__", json.dumps(dict(lat=gt.SITE_LAT, lon=gt.SITE_LON, name=gt.SITE_NAME))))
(DOC / "geotech").mkdir(exist_ok=True); (DOC / "geotech" / "map.html").write_text(html)

# %% [markdown]
# ## The page

# %%
def F(x, nd=0):
    return "-" if pd.isna(x) else f"{x:.{nd}f}"


def ftm(lo, hi):
    return f"{lo}-{hi} ft ({lo * 0.3048:.1f}-{hi * 0.3048:.1f} m)"


mi = gt.mi


def kpa(x):
    return "-" if pd.isna(x) else psf(x)


nb = bor[(bor.dist_mi <= gt.NEAR_MI) & (bor.setting == "upland")]


def R(tag, item):
    """One reported row by source tag and a unique piece of its item or place text."""
    d = reported[(reported.tag == tag) & (reported.item.str.contains(item, regex=False) | reported["where"].str.contains(item, regex=False))]
    assert len(d) == 1, (tag, item, len(d))
    return d.iloc[0]


def rg(r, nd=None):
    g = lambda v: f"{v:g}"
    return g(r.low) if r.low == r.high else f"{g(r.low)} to {g(r.high)}"

top = exp.iloc[0]; e2 = exp.iloc[1]
pvr = R("TXDOT-SH35", "in-situ moisture (Tex-124-E)")
gw_near = gw[(gw.dist_mi <= gt.NEAR_MI) & (gw.setting == "upland")]
bay = groups["bayou"]; bay_top = bay[bay.depth_ft < 30]
L = []
A = L.append
A("# Site soil near the McIlhenny house (Scott St at I-45, Houston)\n")
A("Written by `analysis/28_geotech.py` from the public TxDOT borings in `data/geotech/`. Screening level: no boring was drilled at the house. "
  "The numbers are what nearby logs show, set out so a pier-and-beam repair can be planned for the bad case, not the average one. "
  f"Old houses on undisturbed ground are assumed, so logs from {min(yr[t] for t in BORING_TAGS)} to {max(yr_end[t] for t in BORING_TAGS)} are all treated as describing the same ground.\n")
A("![Map of borings](../results/figs/geotech_map.png)\n")
A(f"Interactive map: [`docs/geotech/map.html`](geotech/map.html) (open in a browser; tiles from OpenStreetMap). "
  f"Reference point: {gt.SITE_NAME}, {gt.SITE_LAT:.4f}, {gt.SITE_LON:.4f} [OSM-NOM].\n")
A("## What the data are\n")
A("| report | tag | year | borings or pages | distance from the site | how it was read |\n|---|---|---|---|---|---|")
cnt = bor.groupby("tag").boring.count()
for r in rep.itertuples():
    if r.tag in BORING_TAGS:
        dd = bor[bor.tag == r.tag].dist_mi
        dist = mi(dd.min()) if round(dd.min(), 1) == round(dd.max(), 1) else f"{mi(dd.min())} to {mi(dd.max())}"
        nbor = f"{cnt[r.tag]} borings"
    elif r.tag == "MCC-1977":
        dd = bor[bor.tag == r.tag].dist_mi
        dist = mi(dd.median()) if r.file.endswith("holmes.pdf") else "same site"
        nbor = f"{r.pages} pages"
    else:
        dist = mi(r.dist_mi) if not pd.isna(r.dist_mi) else "not located"
        nbor = f"{r.pages} pages"
    A(f"| [{r.title}]({r.url}) | [{r.tag}] | {r.year} | {nbor} | {dist} | {r.read} |")
A(f"\nIn all, {smp.boring.nunique()} borings with {len(smp)} sample lines are in `results/tables/geotech_samples.csv` "
  f"({(smp.source == 'log text layer').sum()} from log text layers, {(smp.source == 'laboratory summary text layer').sum()} from the Segment 3 "
  f"laboratory summary, {(smp.source == 'read from scan').sum()} read from scans). "
  "Every boring with a location is in `results/tables/geotech_borings.csv`.\n")
A("## Which logs stand for the house\n")
n35, n3b = nb[nb.tag == "TXDOT-SH35"], nb[nb.tag == "TXDOT-3B"]
A(f"- **Nearest and most like the site:** two lines of borings {mi(nb.dist_mi.min())} to {mi(nb.dist_mi.max())} away, on either side of it. "
  f"South-east, the north end of the Spur 5 (SH 35) line beside the University of Houston: {len(n35)} borings on natural ground at "
  f"El {n35.ground_elev_ft.min():.0f}-{n35.ground_elev_ft.max():.0f} ft ({n35.ground_elev_ft.min() * 0.3048:.1f}-{n35.ground_elev_ft.max() * 0.3048:.1f} m) [TXDOT-SH35]. "
  f"North-west, St. Emanuel St from McIlhenny St to Polk St in East Downtown: {len(n3b)} borings at El {n3b.ground_elev_ft.min():.0f}-{n3b.ground_elev_ft.max():.0f} ft "
  f"({n3b.ground_elev_ft.min() * 0.3048:.1f}-{n3b.ground_elev_ft.max() * 0.3048:.1f} m), drilled through the street pavement in 2018-2023 [TXDOT-3B]. "
  f"All have {gt.FILL_MAX_FT:g} ft ({gt.FILL_MAX_FT * 0.3048:.1f} m) of fill or less: the same Beaumont clay and the same flat upland between Buffalo and Brays Bayous.")
h = bor[bor.tag == "TXDOT-022"]
s3 = bor[bor.tag == "TXDOT-SEG3"]; up = bor[bor.tag.isin(["TXDOT-UPRR2", "TXDOT-UPRRWB"])]
A(f"- **Upland farther away:** the rest of the SH 35 line (2-3 mi), the I-45 Segment 3 borings around the north and east sides of downtown "
  f"({mi(s3.dist_mi.min())} to {mi(s3.dist_mi.max())}, {len(s3)} borings) [TXDOT-SEG3], the two UPRR crossings of IH 10 north of Buffalo Bayou "
  f"({mi(up.dist_mi.min())} to {mi(up.dist_mi.max())}) [TXDOT-UPRR2] [TXDOT-UPRRWB], SH 288 at MacGregor and Holcombe off the bayou banks, "
  "and SH 288 from IH 610 south (4-10 mi). Weighted by 1/d^2 so the far ones count little.")
A(f"- **The oldest logs:** {len(h)} Shelby-tube holes drilled in October and November 1969 for the SH 288 bridges at Holcombe Blvd and Old Spanish Trail, "
  f"{mi(h.dist_mi.min())} to {mi(h.dist_mi.max())} away on ground at El {h.ground_elev_ft.min():g}-{h.ground_elev_ft.max():g} ft "
  f"({h.ground_elev_ft.min() * 0.3048:.1f}-{h.ground_elev_ft.max() * 0.3048:.1f} m), before the freeway was built [TXDOT-022]. They give moisture, dry density, "
  "cohesion and friction angle but no Atterberg limits; their cohesion is used as Su (the small friction angle is ignored, a lower bound).")
A("- **Bayou banks and low ground (worst setting):** the riprap-slope borings on Brays Bayou at SH 288, the SH 35 borings in the Brays Bayou and Kuhlman Gully "
  "low ground, and the Segment 3 and UPRR borings on the Buffalo Bayou flood plain north of downtown"
  f" (below El {gt.BAYOU_ELEV_FT:.0f} ft ({gt.BAYOU_ELEV_FT * 0.3048:.1f} m)). A house on a gully edge, a filled ditch or an old channel should be read against these.")
fb = bor[(bor.tag == "TXDOT-SEG3") & (bor.fill_ft > 0)]
A("- **Fill:** highway embankments and the made ground of old downtown. Inner-city lots carry old fill too: the SH 35 logs show 0-2 ft (0-0.6 m) "
  f"of fat clay fill with roots, gravel, shell and asphalt at the surface, and {len(fb)} of the {len(s3)} Segment 3 borings around downtown show fill, "
  f"{fb.fill_ft.min():g} to {fb.fill_ft.max():g} ft ({fb.fill_ft.min() * 0.3048:.1f}-{fb.fill_ft.max() * 0.3048:.1f} m) thick, with concrete, rock "
  "fragments, ash and gravel in it [TXDOT-SEG3].\n")
A("## Expected soil under an old pier-and-beam house at Scott St / I-45\n")
both = smp[(smp.setting == "upland") & (smp.dist_mi <= gt.NEAR_MI) & smp.su_lab_psf.notna() & smp.su_pp_psf.notna() & ~smp.pp_cap & ~smp.in_fill]
pp_ratio = float((both.su_pp_psf / both.su_lab_psf).median())
A("Typical = weighted median of upland samples. Worst = the worse of the nearest group and the weighted upland group: 90th percentile for PI and LL, "
  "10th percentile for strength, 10th and 90th percentiles for moisture. Samples inside fill are left out. Strength is half the UC or UU deviator stress (lab tests only). "
  f"The pocket penetrometer (half its reading, in the last column) read {pp_ratio:.1f} times the lab strength on the same samples near the site "
  f"(median of {len(both)}), so it is not used for the worst case.\n")
A("| depth | LL typical / worst (%) | PI typical / worst (%) | moisture dry / typical / wet (%) | Su typical | Su worst | Su, pocket penetrometer | samples near / upland |")
A("|---|---|---|---|---|---|---|---|")
for r in exp.itertuples():
    A(f"| {ftm(r.lo, r.hi)} | {F(r.LL_typ)} / {F(r.LL_worst)} | {F(r.PI_typ)} / {F(r.PI_worst)} | {F(r.MC_dry)} / {F(r.MC_typ)} / {F(r.MC_wet)} | "
      f"{kpa(r.su_typ_psf)} | {kpa(r.su_worst_psf)} | {kpa(r.su_pp_typ_psf)} | {r.n_near} / {r.n_upland} |")
A("\nTable: `results/tables/geotech_expected_profile.csv`; every group and band: `results/tables/geotech_profile_groups.csv`.\n")
A("![Depth profiles](../results/figs/geotech_profiles.png)\n")
A("### What it means for piers and pads\n")
pi10, az, t12, t08s, t08d = R("TXDOT-SH35", "PI of the top 10 ft"), R("TXDOT-SH35", "active zone"), R("TAND-2012", "active zone"), R("TAND-2008", "settlement"), R("TAND-2008", "near large trees")
ocr, pc, disp, disp2 = R("TXDOT-SH35", "overconsolidation"), R("TXDOT-SH35", "preconsolidation"), R("TXDOT-SH35", "B-48"), R("TXDOT-SH35", "B-10, B-47")
cpr, phi = R("TXDOT-SH35", "effective cohesion"), R("TXDOT-SH35", "effective friction")
m = lambda v: f"{v * 0.3048:.1f}"
A(f"- **The clay is fat and very expansive at pier depth.** Near the site the top 10 ft (3.0 m) is fat clay (CH) with PI {rg(pi10)} [TXDOT-SH35]. "
  f"Block piers on pads a foot or two down sit wholly in the active zone: about {az.low:g} ft ({m(az.low)} m) in Greater Houston by the SH 35 report, deeper next to trees "
  f"[TXDOT-SH35]; {rg(t12)} ft ({m(t12.low)}-{m(t12.high)} m) at four Houston sites, the deeper value after the 2011 drought [TAND-2012]; "
  f"{rg(t08d)} ft ({m(t08d.low)}-{m(t08d.high)} m) under large trees [TAND-2008].")
A(f"- **Heave measured beside the UH campus:** a PVR of {rg(pvr)} in ({pvr.low * 25.4:.0f}-{pvr.high * 25.4:.0f} mm) for the top 10 ft (3.0 m) "
  "at in-situ moisture (Tex-124-E), where the clay was wet and a frontage road had heaved and cracked [TXDOT-SH35]. The report says the soils under the "
  "neighboring UH East Parking Garage are very similar but drier. Drier clay has more swell left in it, so this range is not an upper bound for a dry yard. "
  f"North of downtown the UPRR crossings of IH 10 estimate {rg(R('TXDOT-UPRR2', 'PVR'))} in and {rg(R('TXDOT-UPRRWB', 'PVR'))} in "
  "for an active depth of 7 to 8 ft (2.1-2.4 m) [TXDOT-UPRR2] [TXDOT-UPRRWB].")
A(f"- **Shrinkage is the other half.** Moisture in the near-surface clay runs from {F(top.MC_dry)}% dry to {F(top.MC_wet)}% wet in the top 3 ft (0.9 m). "
  f"Trees took {rg(t08s)} in ({t08s.low * 25.4:.0f}-{t08s.high * 25.4:.0f} mm) of ground settlement under shallow foundations at two Houston sites [TAND-2008] ({t08s.note}).")
sh = exp[exp.hi <= 6]
qw = sh.q_allow_worst_psf.min(); suw = sh.su_worst_psf.min(); qt = sh.q_allow_typ_psf.min()
weak = smp[(smp.setting == "upland") & (smp.depth_ft < 6) & (smp.su_lab_psf <= suw + 1)].sort_values("dist_mi")
A(f"- **Pad bearing, worst case.** The weakest upland clay in the top 6 ft (1.8 m), where pads and their pressure bulbs sit, has Su = {psf(suw)} "
  f"(10th percentile of lab tests; the weakest are {', '.join(weak.boring.unique())} at about {weak.depth_ft.min():.0f} ft ({weak.depth_ft.min() * 0.3048:.1f} m), "
  f"{mi(weak.dist_mi.min())} from the site). With Nc = {gt.NC_SURFACE} and a factor of safety of {gt.FS_BEARING:.0f}, "
  f"a pad on it is allowed {psf(qw)}; typical clay there gives {psf(qt)}. The repo's pads are sized for the presumptive {psf(house.SOIL_PSF)} "
  f"(`osj/house.py`, `docs/site_kit.md`). "
  + ("That is above the worst-case allowable here: a pad sized to it can bed into wet clay. Size pads for the worst value, or measure the soil at the house."
     if qw < house.SOIL_PSF else "The presumptive value is within the worst-case allowable here."))
A(f"- **Bayou banks are much worse.** On the Brays Bayou riprap slopes and in the bayou low ground the 10th-percentile Su in the top 3 ft (0.9 m) is "
  f"{kpa(exp.iloc[0].su_bayou_psf)} (allowable {kpa(exp.iloc[0].q_allow_bayou_psf)}); moisture reaches {bay_top.MC.max():.0f}% and PI {bay_top.PI.max():.0f} "
  f"above 30 ft (9.1 m), with Su as low as {psf(bay_top.su_lab_psf.min())} "
  + " ".join(f"[{t}]" for t in sorted(bay_top.tag.unique())) + ". A pier near a bayou, gully or filled ditch needs a site test.")
A(f"- **Dispersive clay near the surface.** {disp['where']} tested {disp.low:g}% dispersion (dispersive) and {disp2['where']} {rg(disp2)}% "
  "(intermediately dispersive) [TXDOT-SH35]: roof water dumped at a pier can wash it out from under the pad.")
A(f"- **Settlement under a house load is small.** The clay is overconsolidated by drying (OCR {rg(ocr)}, preconsolidation {rg(pc)} tsf "
  f"({pc.low * 95.76:.0f}-{pc.high * 95.76:.0f} kPa)) [TXDOT-SH35], far above what a single-story house puts on it. Movement comes from water, not from load.")
A(f"- **Slickensides.** Most fat clay strata in the logs are slickensided. Expect the clay to break along polished planes in a hole and in a cut; "
  f"{R('MCC-1977', 'allowable net bearing').note} [MCC-1977].\n")
A("### Expected water table at the site\n")
wb, wp, wm = (west.set_index("basis").loc[k] for k in ("both", "piezometers", "10-15 min after drilling"))
lo_d = west[["depth_from_elev_ft", "depth_idw_ft"]].min().min(); hi_d = west[["depth_from_elev_ft", "depth_idw_ft"]].max().max()
twt = R("TAND-2008", "water table depth")
p3b = gw[(gw.tag == "TXDOT-3B") & (gw.kind == "piezometer")]
A(f"Ground at the reference point is about El {gt.SITE_GROUND_ELEV_FT:g} ft ({gt.SITE_GROUND_ELEV_FT * 0.3048:.1f} m) [USGS-3DEP]. "
  f"From the {int(wb.n)} upland readings within {gt.WATER_MI:g} mi ({gt.WATER_MI * 1.609:.1f} km) taken since {gt.WATER_SINCE} after the water had time to settle "
  f"(piezometers, and readings 10-15 minutes after drilling), weighted 1/d^2:\n")
A("| basis | readings | water level, weighted | depth at the site from that level | depth, weighted directly | range of depths | nearest |")
A("|---|---|---|---|---|---|---|")
for r in west.itertuples():
    A(f"| {r.basis} | {r.n} | El {r.water_elev_ft:.0f} ft ({r.water_elev_ft * 0.3048:.1f} m) | {r.depth_from_elev_ft:.0f} ft ({r.depth_from_elev_ft * 0.3048:.1f} m) | "
      f"{r.depth_idw_ft:.0f} ft ({r.depth_idw_ft * 0.3048:.1f} m) | {r.depth_min_ft:g}-{r.depth_max_ft:g} ft ({r.depth_min_ft * 0.3048:.1f}-{r.depth_max_ft * 0.3048:.1f} m) | {r.nearest} |")
A(f"\nSo the water table under the house is most likely about **{lo_d:.0f}-{hi_d:.0f} ft ({lo_d * 0.3048:.1f}-{hi_d * 0.3048:.1f} m) down**. "
  f"The nearest long-term readings, the St. Emanuel St piezometers {mi(p3b.dist_mi.min())} away, stood at {p3b.water_ft.min():g}-{p3b.water_ft.max():g} ft "
  f"({p3b.water_ft.min() * 0.3048:.1f}-{p3b.water_ft.max() * 0.3048:.1f} m) in March 2024, after the winter rains [TXDOT-3B]: "
  "likely near the high side of the year. Expect it deeper in a dry summer and shallower in a wet year: "
  f"at two Houston sites the table was {rg(twt)} ft ({twt.low * 0.3048:.1f}-{twt.high * 0.3048:.1f} m) down in 2008 against {twt.note} [TAND-2008]. Datums differ between surveys by a foot or two (0.3-0.6 m), "
  "so the level is good to a few feet. Table: `results/tables/geotech_water_estimate.csv`.\n")
sh = gw[(gw.dist_mi <= gt.WATER_MI) & (gw.setting == "upland")].nsmallest(4, "water_ft")
A("For pier-and-beam work the table itself sits well below pier and pad depth. The water that matters is perched: rain held in sand and silt seams and "
  "in old fill near the surface, which the deep readings do not show. The shallowest upland readings within "
  f"{gt.WATER_MI:g} mi were " + ", ".join(f"{r.water_ft:g} ft ({r.water_ft * 0.3048:.1f} m) in {r.boring} [{r.tag}]" for r in sh.itertuples()) +
  f". After heavy rain, expect water in a pier hole or under a pad in the top few feet even when the table is {lo_d:.0f} ft ({lo_d * 0.3048:.1f} m) down.\n")
A("### Groundwater\n")
pz1, pz2, ab1 = R("TXDOT-SH35", "PZ-1"), R("TXDOT-SH35", "PZ-2"), R("TXDOT-086", "AB-1")
uh, ah = R("MAHAR-1980", "stabilized water"), R("MCC-1977", "upper clays")
r610 = bor[(bor.tag == "TXDOT-085") & ~bor.water_ft.isna()].iloc[0]
dry = bor[(bor.dist_mi <= gt.NEAR_MI) & bor.water_note.str.startswith("dry")]
A("Near the site the water table was deep when these holes were drilled (upland borings, reading 10-15 minutes after drilling): " +
  "; ".join(f"{r.boring} {r.water_ft:.1f} ft ({r.water_ft * 0.3048:.1f} m)" for r in gw_near.itertuples()) +
  " [TXDOT-SH35]. " + "; ".join(f"{', '.join(d.boring)} dry to {dep} ft ({float(dep) * 0.3048:.1f} m)" for dep, d in dry.assign(dep=dry.depth_ft.astype(int).astype(str)).groupby("dep", sort=False)) + "." +
  f" Piezometers on the SH 35 line read {pz2.low:g}-{pz1.high:g} ft ({pz2.low * 0.3048:.1f}-{pz1.high * 0.3048:.1f} m) ({pz1.note}) [TXDOT-SH35]; "
  f"North-west of the site the St. Emanuel St piezometers read "
  + ", ".join(f"{r.water_ft:g} ft ({r.water_ft * 0.3048:.1f} m)" for r in bor[(bor.tag == "TXDOT-3B") & bor.water_note.str.startswith("piezometer")].itertuples())
  + " in March 2024 [TXDOT-3B]; "
  f"AB-1 at North MacGregor read {ab1.low:g} ft ({ab1.low * 0.3048:.1f} m) [TXDOT-086]. Other readings were shallower: about {uh.low:g} ft ({uh.low * 0.3048:.1f} m) "
  f"on the UH campus ({uh.note}) [MAHAR-1980], {ah.low:g} ft ({ah.low * 0.3048:.1f} m) in the clay at Almeda-Holmes in 1977 [MCC-1977], "
  f"{r610.water_ft:.1f} ft ({r610.water_ft * 0.3048:.1f} m) at IH 610 in December 2007 [TXDOT-085]. "
  f"In the 1969 holes at Holcombe and Old Spanish Trail, 300 ft (91 m) apart, the water stood at {h.water_ft.min():g} to {h.water_ft.max():g} ft "
  f"({h.water_ft.min() * 0.3048:.1f}-{h.water_ft.max() * 0.3048:.1f} m) [TXDOT-022]: perched water in sand and silt seams, not one table. "
  "Plan for perched water in the clay in a wet season even where the table is deep. All readings: `results/tables/geotech_groundwater.csv`.\n")
A("## Reported values used on this page\n")
A("| source | where | item | range | unit | metric | note |\n|---|---|---|---|---|---|---|")
METRIC = {"in": (25.4, "mm", 0), "ft": (0.3048, "m", 1), "psf": (0.04788, "kPa", 0), "tsf": (95.76, "kPa", 0), "pci": (0.2714, "MN/m³", 1)}
for r in reported.itertuples():
    rng = "" if pd.isna(r.low) else rg(r)
    k = METRIC.get(r.unit)
    met = "" if not k else (f"{r.low * k[0]:.{k[2]}f} {k[1]}" if r.low == r.high else f"{r.low * k[0]:.{k[2]}f}-{r.high * k[0]:.{k[2]}f} {k[1]}")
    A(f"| [{r.tag}] | {r.where} | {r.item} | {rng} | {'' if pd.isna(r.unit) else r.unit} | {met} | {'' if pd.isna(r.note) else r.note} |")
A("\n## Method and limits\n")
A("- Method level: transcription and statistics; no model. SH 35 sample depths come from the log's depth ticks and are good to about 1 ft (0.3 m). "
  "Values read from scans were read by eye from 150-200 dpi images; a misread digit is possible. The 1969 moisture values were read from the plotted dots "
  "by image analysis against the chart's grid lines, to about 1 % moisture; their depths to about 1 ft (0.3 m). Pocket penetrometer readings of 4.5+ tsf (431+ kPa) are lower bounds.")
chk = pd.read_csv(DATA / "nhhip_checks.csv")
cv = chk[chk.check != "fault"].value.astype(int).tolist(); faults = chk[chk.check == "fault"].value.tolist()
n3 = smp[smp.tag == "TXDOT-SEG3"]; fs3 = nh.fill_source[nh.tag == "TXDOT-SEG3"]
A("- The downtown reports (St. Emanuel St, Segment 3, UPRR) were read by `tools/geotech_extract_nhhip.py` from their text layers, with each log's columns "
  f"placed from its own header words. Check: {cv[1]} of the {cv[0]} Atterberg-limit rows on the St. Emanuel summary plates match the values read from its logs. "
  f"The Segment 3 samples come from its laboratory summary: {n3.MC.notna().sum()} moisture and {n3.PI.notna().sum()} PI values, against "
  f"{R('TXDOT-SEG3', 'moisture content').note.split(', ')[1]} and {R('TXDOT-SEG3', 'plasticity index').note.split(', ')[1]} in the report's Table 4-2. "
  f"Its fill is read from the first page of each log: {(fs3 == 'log text layer').sum()} from the text layer, {(fs3 == 'OCR of the scanned log').sum()} "
  f"by OCR of scanned pages, {(fs3 == 'log not found').sum()} not found. Faults in the sources: " + "; ".join(faults) +
  f"; {len(zero_dev)} rows of the Segment 3 summary ({', '.join(zero_dev.boring.unique())}) print a deviator stress of 0.0, read as no test.")
A("- Locations: SH 35 and SH 288 (2007-2009) borings from their survey coordinates; Almeda-Holmes from NAD27 coordinates read by OCR; the 1983 SH 288 holes and the 1970s "
  "reports from the cross street only (to about 0.2-0.5 mi (0.3-0.8 km)); the 1969 holes from their NAD27 coordinates; the Bowling Green hole from its station on the 1977 plans "
  "(about 0.1 mi (0.2 km)); the St. Emanuel, Segment 3 and UPRR borings from their coordinates, and the reprinted Gorrondona and Fugro borings "
  "on St. Emanuel St from their stations (about 0.05 mi (0.08 km)).")
A("- Not transcribed: the 31 plotted logs of the 1977 Almeda-Holmes study and the 1970s typed drilling reports (Reed, Bellfort, Airport, Orem, Almeda-Genoa, Clear Creek, Sims Bayou). "
  "They are 5 to 10 mi (8-16 km) from the site; their report-level values are in the table above.")
A("- The interpolation weights distance only. Bayous, old channels and fills change the soil over a few hundred feet; a boring on the lot is the only way to know.")
A(f"- Strength is undrained. The clay's long-term (drained) strength is lower: c' {rg(cpr)} psf ({cpr.low * 0.0479:.0f}-{cpr.high * 0.0479:.0f} kPa), "
  f"phi' {rg(phi)} degrees [TXDOT-SH35].\n")
A("Where more free data is, and which files to fetch: [`data/geotech/README.md`](../data/geotech/README.md).\n")
(DOC / "geotech.md").write_text("\n".join(L))
print("written docs/geotech.md, docs/geotech/map.html, results/tables/geotech_*.csv, results/figs/geotech_*.png")
print(exp[["depth", "PI_typ", "PI_worst", "MC_typ", "su_typ_psf", "su_worst_psf", "q_allow_worst_psf", "su_bayou_psf"]].round(0).to_string())
