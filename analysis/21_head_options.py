# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 21 - Two heads for C1, C1A and S1: the welded head and the rocker head
# Run from the repo root, after `03_solid_fea.py`:  `python analysis/21_head_options.py`
# Writes `docs/head_options.md`, `results/tables/head_*.csv` and `results/figs/ROCKER_head.png`.
#
# The welded head is the head plate welded on the screw end, as each build is drawn. The rocker head adds, on top of
# that plate, a lengthwise half of 1 in Sch 40 pipe and a loose top plate with a 1 in round bar welded under it; the
# bar lies in the half pipe, so the top plate follows a beam that slopes along its length. The rocker builds are
# `designs.ROCKER_VARIANTS` (keys C1R, C1AR, S1R). Solid-model numbers come from `results/tables/fea_slope.csv`
# (welded head under a sloped beam), `fea_pin_seat.csv` (bar in its half pipe) and `fea_tool_plates.csv` (top plate).

# %%
import sys, pathlib, math, dataclasses
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Wedge
from osj import designs as dz, kit, cost
from osj.kit import inch, lbf
from osj.drawings import frac
from osj.cutlist import STEEL_LB_IN3
TAB, DOC, FIG = ROOT / "results/tables", ROOT / "docs", ROOT / "results/figs"
KEYS = dz.ROCKER_KEYS
LOADS = (kit.DEMAND_WORK, kit.DEMAND_BRACED)
LEANS = (1.0, 2.0, 3.0)
rd = lambda n: pd.read_csv(TAB / n) if (TAB / n).exists() else pd.DataFrame()
deg_in_ft = lambda d: 12 * math.tan(math.radians(d))
dec = lambda x, nd=2: f"{x:.{nd}f} in ({x * 25.4:.{max(nd - 1, 0)}f} mm)"          # decimal inches for computed heights and meshes
size = lambda *v: " x ".join(frac(x) for x in v)


def finest(df, by, col="mesh_h_in"):
    return df.sort_values(col).groupby(by, sort=False).head(1)

# %% [markdown]
# ## Ratings, heights and free-standing loads of the two heads

# %%
rows = []
for k in KEYS:
    for head, j in (("welded", dz.BY_KEY[k]), ("rocker", dz.BY_KEY[k + "R"])):
        site = dz.design_site(j)
        ev = dz.evaluate(j, site); g = dz.governing(ev); op = min(ev, key=lambda r: r["allowable"])
        fixed = dataclasses.replace(j, top=("plate",) + j.top[1:]) if j.rocker else j        # across the beam the rocker does not turn
        r = dict(jack=k, head=head, key=j.key, height_in=round(j.height, 3), rating_lb=round(op["allowable"]), rating_by=op["mode"],
                 strength_lb=round(g["allowable"]), strength_by=g["mode"])
        for a in LEANS:
            r[f"free_along_{a:g}deg_lb"] = round(dz.freestanding_allowable(j, site, a))
            r[f"free_across_{a:g}deg_lb"] = round(dz.freestanding_allowable(fixed, site, a))
        rows.append(r)
cmp_ = pd.DataFrame(rows); cmp_.to_csv(TAB / "head_compare.csv", index=False)
checks = pd.DataFrame([dict(jack=k, mode=r["mode"], allowable_lb=round(r["allowable"]), note=r["note"])
                       for k in KEYS for r in dz.evaluate(dz.BY_KEY[k + "R"], dz.design_site(dz.BY_KEY[k + "R"])) if r["mode"].startswith("rocker")])
checks.to_csv(TAB / "head_rocker_checks.csv", index=False)
print(cmp_.drop(columns=["rating_by", "strength_by"]).to_string(index=False))

# %% [markdown]
# ## The welded head and the rocker head under a sloped beam
# From the solid model (case f11 with a slope): the beam tilted along its length about a line `designs.SLOPE_PIVOT_IN`
# above its underside (a beam that bends turns about its mid-depth), with the underside and the top as the bracket.
# Screw stress by beam theory (the nominal reading); the beam's edge against its crushing pressure beside it.

# %%
sl = rd("fea_slope.csv")
PV = dz.SLOPE_PIVOT_IN; BR = dz.SLOPE_PIVOT_BRACKET
pvs = lambda x: f"{x:g}"
def pick(variant, load):
    g = sl[(sl.variant == variant) & (sl.load_lb == load)] if len(sl) else sl
    return None if not len(g) else g.sort_values("mesh_h_in").iloc[0]
srows, rrows = [], []
for k in KEYS:
    for P in LOADS:
        r = pick(f"{k} pivot {pvs(PV)}", P)
        if r is None:
            continue
        lo, hi = (pick(f"{k} pivot {pvs(x)}", P) for x in BR)
        srows.append(dict(jack=k, load_lb=P, pivot_in=PV, mesh_h_in=r.mesh_h_in, slope_at_first_yield_deg=r.slope_at_36ksi_nominal_deg,
                          slope_in_per_ft=round(deg_in_ft(r.slope_at_36ksi_nominal_deg), 3) if pd.notna(r.slope_at_36ksi_nominal_deg) else None,
                          first_yield_pivot_low_deg=None if lo is None else lo.slope_at_36ksi_nominal_deg,
                          first_yield_pivot_high_deg=None if hi is None else hi.slope_at_36ksi_nominal_deg,
                          wood_crush_deg=r.wood_crush_slope_deg, finished=bool(r.finished), slope_run_deg=r.slope_run_deg))
        for cond, mu in dz.ROCKER_MU.items():
            q = pick(f"{k}R pin {mu:g} pivot {pvs(PV)}", P)
            if q is None:
                continue
            lo, hi = (pick(f"{k}R pin {mu:g} pivot {pvs(x)}", P) for x in BR)
            rrows.append(dict(jack=k, bar=cond, friction=mu, load_lb=P, pivot_in=PV, mesh_h_in=q.mesh_h_in, slope_run_deg=q.slope_run_deg,
                              screw_psi_level=q.screw_nominal_psi_level, screw_psi_1deg=q.screw_nominal_psi_1deg, screw_psi_max=q.screw_nominal_psi_max,
                              slope_at_first_yield_deg=q.slope_at_36ksi_nominal_deg,
                              first_yield_pivot_low_deg=None if lo is None else lo.slope_at_36ksi_nominal_deg,
                              first_yield_pivot_high_deg=None if hi is None else hi.slope_at_36ksi_nominal_deg,
                              max_pivot_low_psi=None if lo is None else lo.screw_nominal_psi_max, max_pivot_high_psi=None if hi is None else hi.screw_nominal_psi_max,
                              wood_peak_1deg_psi=q.wood_peak_1deg_psi, wood_crush_deg=q.wood_crush_slope_deg))
slope = pd.DataFrame(srows); rock = pd.DataFrame(rrows)
slope.to_csv(TAB / "head_slope_limits.csv", index=False); rock.to_csv(TAB / "head_rocker_slope.csv", index=False)
for f in ("head_rocker_friction.csv",):
    (TAB / f).unlink(missing_ok=True)                                # replaced by the solid-model rocker table
print(slope.to_string(index=False)); print(rock.to_string(index=False))
push = rd("fea_rocking.csv")
push = push[(push.wood == "columns_elastic") & push.fe_tip_offset_in.notna()] if len(push) and "fe_tip_offset_in" in push else pd.DataFrame()

# %% [markdown]
# ## Pieces, weight and cost of the rocker

# %%
r0 = dz.BY_KEY["C1R"].rocker; pipe = r0["pipe"]
tab_t, tab_w, tab_h = r0["end_stop"]
plate_price = lambda t, w: min(p / L for L, p, *_ in cost.sticks(("flat", t, w)))          # $ per inch of the cheapest stick
NIP_PRICE, NIP_LEN = 3.99, 6.0                                                             # 1 in x 6 in black nipple [HD-NIP1]
prows = []
for k in KEYS:
    j = dz.BY_KEY[k + "R"]; r_ = j.rocker; w, L_, t_ = j.top[1], j.head_len, j.top[2]
    bar_lb = STEEL_LB_IN3 * math.pi / 4 * r_["bar_d"]**2 * r_["len"]
    half_lb = STEEL_LB_IN3 * math.pi / 8 * (pipe.OD**2 - pipe.ID**2) * r_["len"]
    plate_lb = STEEL_LB_IN3 * w * L_ * t_
    tabs_lb = 2 * STEEL_LB_IN3 * tab_t * tab_w * tab_h
    sticks = cost.sticks(("flat", t_, w)); st = min(sticks, key=lambda s: s[1] / s[0])
    usd = plate_price(t_, w) * (L_ + cost.KERF) + bar_lb * cost.RETAIL_LB * 1.15 + NIP_PRICE / 2 + tabs_lb * cost.RETAIL_LB
    prows.append(dict(jack=k, top_plate=size(w, L_, t_), plate_stock_status=st[2], plate_stock_tag=st[3],
                      added_height_in=round(r_["pipe"].t_nom + r_["bar_d"] + t_, 3), added_weight_lb=round(bar_lb + half_lb + plate_lb + tabs_lb, 2),
                      material_usd=round(usd, 2)))
pieces = pd.DataFrame(prows); pieces.to_csv(TAB / "head_rocker_pieces.csv", index=False); print(pieces.to_string(index=False))
weld_cap, thr = dz.rocker_weld_capacity(dz.BY_KEY["C1R"])

# %% [markdown]
# ## Drawing

# %%
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
def plate(a, x0, y0, w, h, **kw):
    a.add_patch(Rectangle((x0, y0), w, h, fill=True, fc=kw.get("fc", "#d9d9d9"), ec="k", lw=1))
j = dz.BY_KEY["C1R"]; r_ = j.rocker; st_ = r_["seat_t"]; Ro, wall = pipe.OD / 2, pipe.t_nom; Rb = r_["bar_d"] / 2
yb = st_ + wall + Rb                      # bar centre above the bottom of the welded head plate
tp0 = st_ + wall + 2 * Rb                 # underside of the top plate
# along the beam (section through the bar): the rocking view
a = ax[0]; Ls, Lt, tt = r_["seat_len"], j.head_len, j.top[2]
plate(a, -Ls / 2, 0, Ls, st_)
a.add_patch(Wedge((0, st_ + Ro), Ro, 180, 360, width=wall, fc="#9ecae1", ec="k"))
a.add_patch(Circle((0, yb), Rb, fc="#fdae6b", ec="k"))
plate(a, -Lt / 2, tp0, Lt, tt)
a.add_patch(Rectangle((-0.5, -1.2), 1.0, 1.2, fill=False, ls="--", ec="0.4"))
a.text(0, -0.65, "screw", ha="center", fontsize=8, color="0.3")
a.add_patch(Rectangle((-Lt / 2 - 0.5, tp0 + tt), Lt + 1.0, 1.2, fill=False, ls=":", ec="0.4"))
a.text(0, tp0 + tt + 0.75, "beam (slopes along its length)", ha="center", fontsize=8, color="0.3")
for txt, xy, xt in ((f"welded head plate {Ls:g} long x {frac(st_)}", (-Ls / 2 + 0.4, st_ / 2), (-5.0, -1.0)),
                    ("half of 1\" Sch 40 pipe", (Ro * 0.7, st_ + Ro * 0.3), (1.2, -1.0)),
                    (f"{r_['bar_d']:g}\" round bar", (Rb * 0.7, yb + Rb * 0.7), (1.0, tp0 - 0.55)),
                    (f"loose top plate {Lt:g} long x {frac(tt)}", (-Lt / 2 + 0.4, tp0 + tt / 2), (-5.0, tp0 - 0.55))):
    a.annotate(txt, xy, xytext=xt, fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
a.annotate("", (Lt / 2 + 0.3, 0), (Lt / 2 + 0.3, tp0 + tt), arrowprops=dict(arrowstyle="<->", lw=0.7))
a.text(Lt / 2 + 0.4, (tp0 + tt) / 2, f"{st_ + wall + 2 * Rb + tt:.2f} in\nabove the\nscrew end", fontsize=8, va="center")
a.set_title("Along the beam: the top plate turns on the bar", fontsize=10)
# across the beam (side view of the bar): end stops
a = ax[1]; W = j.top[1]; Lb = r_["len"]
plate(a, -W / 2, 0, W, st_)
plate(a, -Lb / 2, st_, Lb, Ro, fc="#9ecae1")
plate(a, -Lb / 2, st_ + wall, Lb, 2 * Rb, fc="#fdae6b")
plate(a, -W / 2, tp0, W, tt)
for s in (-1, 1):
    x0 = s * (Lb / 2 + 1 / 16) + (0 if s > 0 else -tab_t)
    plate(a, x0, tp0 - tab_h, tab_t, tab_h, fc="#a1d99b")
a.annotate("", (-Lb / 2, -0.35), (Lb / 2, -0.35), arrowprops=dict(arrowstyle="<->", lw=0.7))
a.text(0, -0.6, f"bar and half pipe {Lb:g} in long", ha="center", fontsize=8)
a.annotate("", (-W / 2, tp0 + tt + 0.3), (W / 2, tp0 + tt + 0.3), arrowprops=dict(arrowstyle="<->", lw=0.7))
a.text(0, tp0 + tt + 0.45, f"top plate {W:g} in across the beam", ha="center", fontsize=8)
a.annotate(f"end stops {size(tab_t, tab_w, tab_h)}, welded under the top plate,\n1/16 in clear of the half pipe's ends",
           (Lb / 2 + 1 / 16 + tab_t / 2, tp0 - tab_h / 2), xytext=(0.6, -1.6), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
a.set_title("Across the beam: end stops keep the bar in the pipe", fontsize=10)
for a in ax:
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-5.4, 5.4); a.set_ylim(-2.2, 4.0)
fig.tight_layout(); fig.savefig(FIG / "ROCKER_head.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Page

# %%
pc = lambda x: f"{x:.2f} deg ({deg_in_ft(x):.3f} in per ft, {deg_in_ft(x) * 83.33:.1f} mm per m)"
c1 = cmp_.set_index(["jack", "head"])
L = ["# Two heads for C1, C1A and S1: welded and rocker", "",
     "Each of the three pier builds can be made with either head. The **welded head** is the head plate welded on the screw end, as the build is drawn "
     "([`docs/design_sheets/`](design_sheets/C1.md)). The **rocker head** keeps that plate and adds, on top of it, a lengthwise half of 1 in Sch 40 pipe and a loose top plate "
     "with a 1 in round bar welded under it. The bar lies in the half pipe across the beam, so the top plate follows a beam that slopes along its length and the screw is not bent to follow it. "
     "Written by `analysis/21_head_options.py`; the rocker builds are `osj/designs.py` `ROCKER_VARIANTS` (C1R, C1AR, S1R). Calculated, not tested.", "",
     "## Which head", "",
     "| jack | head | height at full extension | rating (lowest check) | set by | free-standing at 2 deg, sway along the beam | sway across the beam |", "|---|---|---|---|---|---|---|"]
for r in cmp_.itertuples():
    L.append(f"| {r.jack} | {r.head} | {dec(r.height_in)} | {lbf(r.rating_lb)} | {r.rating_by} | {lbf(r.free_along_2deg_lb)} | {lbf(r.free_across_2deg_lb)} |")
L += ["", f"The free-standing figures are for a jack standing alone, leaning 2 degrees, with no bracing (`designs.freestanding_allowable`); the free-standing demand is {lbf(kit.DEMAND_WORK)}. "
      "With a rocker the head cannot hold the jack upright along the beam, so a rocker jack that stands free needs a brace along the beam, or a build that passes that column. "
      "Across the beam the rocker does not turn and both heads give the same figure.", "",
      "Use the welded head where the beam is level along its length within the limit below, or where the jack is braced. Use the rocker head where the beam slopes more than that, "
      "or where it will be lifted unevenly from one end. The low-clearance builds X1 and X2 already have loose heads ([`docs/low_clearance.md`](low_clearance.md)).", "",
      "## Welded head: how much slope it can follow", "",
      "Measure the slope of the beam's underside along its length over 2 ft (610 mm) with a digital level before setting a welded-head jack. "
      f"The screw first yields when the beam slopes by the figures below. They are rated with the beam turning about its mid-depth, {dec(PV)} above its underside "
      "(a beam that bends turns about its middle, so its underside slides over the head by the slope times half its depth); "
      f"the bracket gives the same with the beam turning about its underside and about its top ({dec(BR[1])} up).", "",
      "| jack | load | slope at first yield of the screw | bracket: underside / top | beam edge crushes at | mesh |", "|---|---|---|---|---|---|"]
dg = lambda v: "-" if v is None or pd.isna(v) else f"{v:.2f} deg"
wr = (slope.wood_crush_deg / slope.slope_at_first_yield_deg).dropna()
for r in slope.itertuples():
    fy = pc(r.slope_at_first_yield_deg) if pd.notna(r.slope_at_first_yield_deg) else f"not reached by {r.slope_run_deg:g} deg"
    L.append(f"| {r.jack} | {lbf(r.load_lb)} | {fy} | {dg(r.first_yield_pivot_low_deg)} / {dg(r.first_yield_pivot_high_deg)} | "
             f"{dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
L += ["", "Screw stress by beam theory: axial stress and bending fitted across the free screw and carried to the nut's top face and the head "
      "(the largest stress at the screw's bonded corners grows with the mesh and is not used). "
      "From the solid model of the jack between its base and a beam tilted along its length, the stack held upright and the steel elastic (case f11 with a slope, "
      "[`docs/solid_cases.md`](solid_cases.md)). Between the two loads, take the lower slope. "
      f"The beam's edge over the head reaches the wood's crushing pressure (column 5) at {wr.min():.1f} to {wr.max():.1f} times the slope at which the screw yields, "
      "so close to the limit the beam is dented as well. The stress comes from bending the screw to follow the beam: past it the screw takes a set and binds, it does not fail at once; ratings still stop at first yield.", "",
      "## The low-gap and joist jacks under sloping wood", "",
      "The same model with their own parts. X1 and X2: the nut through the base plate, the base plate held at its underside or set on its wood pad, a wrench nut on the screw and the head plate loose on it "
      "(steel on steel, friction 0.3). J1 and J1-C: the channel head with its lugs, welded to the screw, under one 2x8 on edge. "
      "The wood turns about its mid-depth; the bracket is the underside and the top.", "",
      "| jack | head | under | load | screw when level | slope at first yield of the screw | bracket: underside / top | largest screw stress in the run | wood edge crushes at | mesh |",
      "|---|---|---|---|---|---|---|---|---|---|"]
ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if v is not None and pd.notna(v) else "-"
nr = lambda v, run: (f"{v:.2f} deg" if pd.notna(v) else (f"none to {run:g} deg" if run is not None and pd.notna(run) else "-"))
VARIANTS = {"pad2": "base on two 2x", "pad_btn75": "3/4 in button on the wrench nut, base on its pad", "pad_btn50": "1/2 in button on the wrench nut, base on its pad",
            "btn75": "3/4 in button on the wrench nut, base held", "loose": "channel head loose on a 1/2 in high nut welded to the screw's top"}


def srow(key, pv, load, label=""):
    """The finest-mesh slope row of one jack, pivot, load and run label, or None."""
    g = sl[(sl.variant == f"{key} pivot {pv:g}" + (f" {label}" if label else "")) & (sl.load_lb == load)]
    return None if not len(g) else g.sort_values("mesh_h_in").iloc[0]


fy = lambda r: None if r is None else r.slope_at_36ksi_nominal_deg
oth, var = [], []
for key in ("X1", "X2", "J1", "J1-C"):
    j = dz.BY_KEY[key]; st_ = dz.design_site(j); pv = st_.beam["t"] / 2 if "t" in st_.beam else PV
    loads = sorted(sl[sl.variant == f"{key} pivot {pv:g}"].load_lb.unique())
    for load in loads:
        r = srow(key, pv, load); rp = srow(key, pv, load, "pad")
        cand = [(x.slope_at_36ksi_nominal_deg if pd.notna(x.slope_at_36ksi_nominal_deg) else float("inf"), nm, x) for x, nm in ((r, "held"), (rp, "pad")) if x is not None]
        rated, rbase, rr = min(cand, key=lambda c: c[0])
        lab = "pad" if rbase == "pad" else ""
        br = [srow(key, q, load, lab) for q in (0.0, 2 * pv)]
        oth.append(dict(jack=key, head_type="loose plate on a wrench nut" if j.recess else "channel, welded", under="4x beam" if j.recess else "one 2x8 on edge", pivot_in=pv,
                        load_lb=load, level_psi=r.screw_nominal_psi_level, held_first_yield_deg=fy(r), held_run_deg=r.slope_run_deg,
                        pad_first_yield_deg=fy(rp), pad_run_deg=None if rp is None else rp.slope_run_deg,
                        rated_first_yield_deg=None if rated == float("inf") else rated, rated_base=rbase, slope_run_deg=rr.slope_run_deg,
                        low_deg=fy(br[0]), high_deg=fy(br[1]), low_run_deg=None if br[0] is None else br[0].slope_run_deg, high_run_deg=None if br[1] is None else br[1].slope_run_deg,
                        max_psi=rr.screw_nominal_psi_max, max_at_deg=rr.slope_at_nominal_max_deg, wood_crush_deg=rr.wood_crush_slope_deg, mesh_h_in=rr.mesh_h_in, finished=rr.finished))
        for lb_, desc in VARIANTS.items():
            v = srow(key, pv, load, lb_)
            if v is not None:
                var.append(dict(jack=key, variant=desc, label=lb_, load_lb=load, first_yield_deg=fy(v), slope_run_deg=v.slope_run_deg, as_built_deg=oth[-1]["rated_first_yield_deg"],
                                as_built_run_deg=rr.slope_run_deg, max_psi=v.screw_nominal_psi_max, max_at_deg=v.slope_at_nominal_max_deg, wood_crush_deg=v.wood_crush_slope_deg, mesh_h_in=v.mesh_h_in))
oth = pd.DataFrame(oth); oth.to_csv(TAB / "head_slope_low_gap_joist.csv", index=False)
var = pd.DataFrame(var); var.to_csv(TAB / "head_slope_variants.csv", index=False)
L[-2] = "| jack | head | under | load | screw when level | first yield: base held | first yield: base on its pad | rated at | bracket for the rated case: underside / top | largest screw stress, rated case | wood edge crushes at | mesh |"
L[-1] = "|---|---|---|---|---|---|---|---|---|---|---|---|"
for r in oth.itertuples():
    L.append(f"| {r.jack} | {r.head_type} | {r.under} | {lbf(r.load_lb)} | {ks(r.level_psi)} | {nr(r.held_first_yield_deg, r.held_run_deg)} | "
             f"{nr(r.pad_first_yield_deg, r.pad_run_deg) if pd.notna(r.pad_run_deg) else ('not run' if r.head_type.startswith('loose') else 'n/a')} | "
             f"**{nr(r.rated_first_yield_deg, r.slope_run_deg)}** | {nr(r.low_deg, r.low_run_deg)} / {nr(r.high_deg, r.high_run_deg)} | "
             f"{ks(r.max_psi)} at {r.max_at_deg:g} deg | {dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
if len(oth):
    xj = oth[oth.head_type.str.startswith("loose")]; cj = oth[~oth.head_type.str.startswith("loose")]
    x1 = xj[xj.jack == "X1"].sort_values("load_lb"); x2 = xj[xj.jack == "X2"]
    L += ["", "First yield is at 36 ksi (248 MPa) in the screw by beam theory, as above. The rated slope is the lower of the two bases. Reading the table:", "",
          "- **Loose head (X1, X2).** The plate rocks on the wrench nut, so the screw's stress rises, then falls or levels off as the bearing moves, and may climb again late in the run. "
          "For the low-gap base two cases were run: the base plate held, and the base plate on its wood pad with contact that can open. Neither is always the harder one, so both are shown. "
          + ("X2 does not reach yield on either base at either load. " if x2.rated_first_yield_deg.isna().all() else "")
          + (f"X1 at {lbf(x1.load_lb.iloc[0])} " + ("does not reach yield" if pd.isna(x1.rated_first_yield_deg.iloc[0]) else f"is good to {x1.rated_first_yield_deg.iloc[0]:.2f} deg")
             + f"; at {lbf(x1.load_lb.iloc[-1])} its screw yields at {x1.rated_first_yield_deg.iloc[-1]:.2f} deg on the {x1.rated_base.iloc[-1]}. "
             "On a sloping beam X1 is for the holding load only; where one pier may take a doubled load use X2, or a tapered packer that makes the bearing level." if len(x1) else ""),
          f"- **Channel head (J1, J1-C).** Welded to the screw like the pier jacks' plate, and it behaves the same: the screw yields at {cj.rated_first_yield_deg.min():.2f} to {cj.rated_first_yield_deg.max():.2f} deg, "
          "the thinner screw (J1) first. A joist that sags slopes at its ends; set a joist jack near mid-span, where the joist is level, or pack the head.",
          "- The steel is elastic in this model, so a stress above yield in the column of largest stresses is only a measure of how far past the limit the slope goes. "
          "Where the wood's edge crushes at a smaller slope than the screw yields, the wood is dented first.", ""]
if len(var):
    L += ["### Variants tried, not adopted", "",
          "Changes to these four builds that were run to see what they do to the slope limit. None is in the drawings, cut lists or ratings.", "",
          "| jack | variant | load | slope at first yield of the screw | as built | largest screw stress in the run | wood edge crushes at | mesh |", "|---|---|---|---|---|---|---|---|"]
    for r in var.sort_values(["jack", "label", "load_lb"]).itertuples():
        L.append(f"| {r.jack} | {r.variant} | {lbf(r.load_lb)} | {nr(r.first_yield_deg, r.slope_run_deg)} | {nr(r.as_built_deg, r.as_built_run_deg)} | {ks(r.max_psi)} at {r.max_at_deg:g} deg | "
                 f"{dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
    b75 = var[var.label == "pad_btn75"].sort_values("load_lb"); lo = var[var.label == "loose"]
    L += ["", "Reading the table:", ""]
    if len(b75) >= 2:
        f_ = lambda r_: ("no yield" if pd.isna(r_.first_yield_deg) else f"{r_.first_yield_deg:.2f} deg"); g_ = lambda r_: ("no yield" if pd.isna(r_.as_built_deg) else f"{r_.as_built_deg:.2f} deg")
        L.append(f"- **A button on X1's wrench nut** keeps the bearing near the centre. At {lbf(b75.load_lb.iloc[-1])} it moves first yield from {g_(b75.iloc[-1])} to {f_(b75.iloc[-1])}; "
                 f"at {lbf(b75.load_lb.iloc[0])} it goes the other way, from {g_(b75.iloc[0])} to {f_(b75.iloc[0])}. Why the lighter load is worse off has not been worked out. "
                 "It evens the two loads out; it does not remove the limit.")
    if len(lo):
        low_l = lo[lo.load_lb == lo.load_lb.min()]; hi_l = lo[lo.load_lb == lo.load_lb.max()]
        L.append(f"- **A loose channel head on the joist jacks** " + ("removes the limit" if low_l.first_yield_deg.isna().all() else "raises the limit") + f" at {lbf(low_l.load_lb.iloc[0])}, about what one joist takes, "
                 f"and changes little at the {lbf(hi_l.load_lb.iloc[0])} rating ({', '.join(f'{r.jack} {r.first_yield_deg:.2f} deg against {r.as_built_deg:.2f}' for r in hi_l.itertuples())}).")
    p2 = var[var.label == "pad2"]
    if len(p2):
        L.append(f"- **Two 2x under X1's base** change nothing that matters ({p2.first_yield_deg.iloc[0]:.2f} deg against {p2.as_built_deg.iloc[0]:.2f}).")
    L.append("")

L += ["## Rocker head: what still reaches the screw", ""]
ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if v is not None and pd.notna(v) else "-"
if len(rock):
    L += [f"Solid model of the jack with the rocker head (case f11 with a slope), the bar in its half pipe with contact and friction, the beam turning about its mid-depth as above:", "",
          "| jack | bar | friction* | load | screw stress, beam level | at 1 deg | largest to the end of the run | slope at first yield | bracket: underside / top | mesh |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rock.sort_values(["jack", "load_lb", "friction"]).itertuples():
        fy = pc(r.slope_at_first_yield_deg) if pd.notna(r.slope_at_first_yield_deg) else f"not reached by {r.slope_run_deg:g} deg"
        br = " / ".join(dg(v) if pd.notna(v) else f"not by {r.slope_run_deg:g} deg" for v in (r.first_yield_pivot_low_deg, r.first_yield_pivot_high_deg))
        L.append(f"| {r.jack}R | {r.bar} | {r.friction:g} | {lbf(r.load_lb)} | {ks(r.screw_psi_level)} | {ks(r.screw_psi_1deg)} | {ks(r.screw_psi_max)} | {fy} | {br} | {dec(r.mesh_h_in)} |")
    wl = slope.groupby("jack").slope_at_first_yield_deg.min()
    rk_fy = rock[rock.bar == dz.ROCKER_BAR].slope_at_first_yield_deg
    L += ["", "The welded head on the same jack first yields at " + ", ".join(f"{k} {pc(v)}" for k, v in wl.items()) + ". "
          + (f"With the rocker and the bar {dz.ROCKER_BAR}, no run reaches first yield." if rk_fy.isna().all() else
             f"With the rocker and the bar {dz.ROCKER_BAR}, the lowest slope at first yield is {pc(float(rk_fy.min()))}."),
          f"Under the rocker the beam's edge never reaches the wood's crushing pressure; the highest reading at 1 deg is {rock.wood_peak_1deg_psi.max():.0f} psi ({rock.wood_peak_1deg_psi.max() * 0.00689476:.2f} MPa).", "",
          f"**The bar is left {dz.ROCKER_BAR}.** Dry, the screw stress is the same as greased where the beam turns about its underside and lower where it turns higher up: "
          "the dry bar holds, then slips, and the stress falls back (checked at half the step size). Grease would only gather grit.", "",
          "Friction values [FRIC-STEEL]: mild steel on mild steel, static.", ""]
if len(push):
    L += ["Standing free, pushed sideways across the beam (where the rocker does not turn), the solid model with the steel and the wood kept elastic gives the lean at which the jack tips over, against the formula used in the table at the top:", "",
          "| build | load | tip lean, solid model | tip lean, formula |", "|---|---|---|---|"]
    for r in push.itertuples():
        L.append(f"| {r.variant} | {lbf(r.load_lb)} | {r.fe_tip_lean_deg:.1f} deg ({dec(r.fe_tip_offset_in)} at the head) | {r.formula_tip_lean_deg:.1f} deg ({dec(r.formula_tip_offset_in)}) |")
    L += ["", "This says when the jack tips over, not when its steel yields; the formula stays the rating.", ""]
L += [
      "## Rocker head: pieces", "",
      "![rocker head](../results/figs/ROCKER_head.png)", "",
      "| piece | C1 and C1A | S1 | stock | where to buy |", "|---|---|---|---|---|"]
p1, p2 = pieces.set_index("jack").loc["C1"], pieces.set_index("jack").loc["S1"]
L += [f"| loose top plate, 2 lag holes 7/16 in (11 mm) on the long centre line 3/4 in (19 mm) from each end | {p1.top_plate} in | {p2.top_plate} in | A36 flat bar | Steel Supply L.P., Houston [SSLP]; the 4 x 6 x 1/2 blank is the same piece as the X1 head plate; 3/4 x 4 is not among the listed flat sizes (cut from 3/4 in plate, as for the S1 head) |",
      f"| bar | {inch(r0['bar_d'])} round x {inch(r0['len'])} | same | A36 hot-rolled round | Steel Supply L.P., Houston [SSLP-RND] |",
      f"| half pipe | 1 in Sch 40, {inch(r0['len'])} long, split lengthwise | same | 1 in x 6 in black steel nipple: one makes two halves | The Home Depot [HD-NIP1] |",
      f"| end stops, 2 | {size(tab_t, tab_w, tab_h)} in | same | offcut of the 3/8 x 4 flat bar the jack's plates come from | Steel Supply L.P. [SSLP] |",
      f"| welds | flare-bevel, both sides, bar to top plate and half pipe to head plate, {inch(r0['len'])} each; end stops: 1/8 in (3 mm) fillet each side | same | E7018 | as the jack |", "",
      "| jack | added height | added weight | material, each* |", "|---|---|---|---|"]
for r in pieces.itertuples():
    L.append(f"| {r.jack} | {dec(r.added_height_in)} | {r.added_weight_lb:.1f} lb ({r.added_weight_lb * 0.4536:.1f} kg) | ${r.material_usd:.2f} |")
L += ["", f"Material: plate at the cheapest listed stick per inch [SSLP], bar by weight at the flat-bar price per pound plus 15 % (price of the round not read), half a nipple at ${NIP_PRICE:.2f} [HD-NIP1]. Welding not counted.", "",
      "## Rocker head: build steps", "",
      "1. Build the jack with its welded head as drawn.",
      "2. Cut the middle 3 in (76 mm) of a 1 in x 6 in black nipple (clear of the threads) and split it lengthwise through its axis with a cut-off wheel or band saw. Grind the cut edges flat and break the inside corners; each half is one seat.",
      "3. Mark the centre line of the welded head plate across the beam (the plate's short way). Lay a half pipe on it, open side up, centred on the screw, and weld it with a flare-bevel weld along both sides.",
      "4. Cut the bar 3 in (76 mm) long and grind the ends square. Mark the top plate's centre line across its short way, lay the bar on it centred, and weld it with a flare-bevel weld along both sides. Drill the two lag holes.",
      f"5. Set the bar in the half pipe and weld the two end stops under the top plate, one at each end of the bar, each {inch(1 / 16)} clear of the half pipe's end, so the top plate cannot slide off across the beam.",
      "6. Clean the bar and the inside of the half pipe of scale and spatter so the bar turns freely. Leave them dry.", "",
      "## Rocker head: use steps", "",
      "1. Lag the top plate to the underside of the beam, long side along the beam, centred where the jack will stand.",
      "2. Set the jack under it on its pad ([`docs/site_kit.md`](site_kit.md)) and run the screw up until the bar seats in the half pipe; check that the end stops straddle the half pipe.",
      f"3. Lift. If the jack stands free, brace it along the beam unless its free-standing figure above passes {lbf(kit.DEMAND_WORK)}.",
      "4. Keep grit out of the half pipe; check that the top plate turns on the bar before each lift.", "",
      "## Rocker head: checks", "",
      "| jack | check | first yield | how |", "|---|---|---|---|"]
for r in checks.itertuples():
    L.append(f"| {r.jack} | {r.mode.replace('rocker: ', '')} | {lbf(r.allowable_lb)} | {r.note} |")
L += [f"| all | flare-bevel welds in shear | {lbf(weld_cap)} | effective throat {dec(thr, 3)} (5/16 of the radius [AISC-FLARE]*, not more than the pipe wall), 0.3 FEXX; the load itself passes by bearing, the welds only hold the pieces in place |", ""]
tp = rd("fea_tool_plates.csv"); ps = rd("fea_pin_seat.csv")
if len(tp):
    tp = finest(tp[tp.case == "rocker"], ["plate"], "plate_h_in")
    L += ["Solid models beside the strip and Hertz checks ([`docs/solid_cases.md`](solid_cases.md)):", "",
          "| piece | solid model, first yield | mesh |", "|---|---|---|"]
    for r in tp.itertuples():
        L.append(f"| top plate {r.plate.replace('x', ' x ')} in on a 1 in bar | {lbf(r.first_yield_lb)} | {r.plate_h_in:g} in through the plate |")
    if len(ps) and "joint_psi_at_first_yield" in ps:
        ps = finest(ps[ps.joint_psi_at_first_yield.notna()], ["pipe_id_in"])
        for r in ps.itertuples():
            L.append(f"| bar in a half pipe of {r.pipe_id_in:g} in inside diameter, scaled to {r0['len']:g} in | {lbf(r.first_yield_lb * r0['len'] / 3.5)} | {dec(r.mesh_h_in, 3)} |")
    L += [""]
(DOC / "head_options.md").write_text("\n".join(L) + "\n"); print("wrote docs/head_options.md")
