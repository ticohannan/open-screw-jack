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
# ## The welded head under a sloped beam, and the friction of the rocker
# From the solid model (case f11 with a slope), finest mesh of each jack and load: the screw's largest stress with the
# beam level, and the moment that brings it to 36 ksi. Stress is taken to grow in step with the load and the moment.
# The rocker passes a moment of friction x load x bar radius into the screw before it turns.

# %%
sl = rd("fea_slope.csv")
srows, frows, rrows = [], [], []
NOM = "slope_at_36ksi_nominal_deg" in sl and sl.slope_at_36ksi_nominal_deg.notna().any()
if NOM:                                                             # the nominal reading (beam theory across the screw); see 03_solid_fea.py f11
    sl = sl[sl.slope_at_36ksi_nominal_deg.notna() | sl.screw_nominal_psi_level.notna()].copy()
    sl["slope_at_36ksi_deg"], sl["moment_at_36ksi_inlb"], sl["screw_psi_level"] = sl.slope_at_36ksi_nominal_deg, sl.moment_at_36ksi_nominal_inlb, sl.screw_nominal_psi_level
if len(sl):
    sl = sl[~sl.variant.str.contains(" pivot | head ")]               # rocker diagnostics stay on docs/solid_cases.md
    rk_rows = sl[sl.variant.str.contains(" pin ")]
    for r in finest(rk_rows, ["variant", "load_lb"]).itertuples() if len(rk_rows) else []:
        rrows.append(dict(jack=r.variant.split()[0][:-1], friction=float(r.variant.split()[-1]), load_lb=r.load_lb, mesh_h_in=r.mesh_h_in,
                          screw_psi_level=r.screw_psi_level, screw_psi_1deg=getattr(r, "screw_nominal_psi_1deg", None),
                          slope_at_first_yield_deg=r.slope_at_36ksi_deg))
    sl = finest(sl[~sl.variant.str.contains(" pin ")], ["variant", "load_lb"])
    for k in KEYS:
        g = sl[sl.variant == k].sort_values("load_lb")
        if not len(g):
            continue
        for r in g.itertuples():
            srows.append(dict(jack=k, load_lb=r.load_lb, mesh_h_in=r.mesh_h_in, slope_at_first_yield_deg=r.slope_at_36ksi_deg,
                              slope_in_per_ft=round(deg_in_ft(r.slope_at_36ksi_deg), 3)))
        hi = g.iloc[-1]                                             # the higher load: stress per lb and per in-lb there
        a_lb = hi.screw_psi_level / hi.load_lb
        a_M = (36e3 - hi.screw_psi_level) / hi.moment_at_36ksi_inlb
        rr = dz.BY_KEY[k + "R"].rocker["bar_d"] / 2
        for cond, mu in dz.ROCKER_MU.items():
            P_fy = 36e3 / (a_lb + a_M * mu * rr)
            frows.append(dict(jack=k, pin=cond, friction=mu, moment_per_lb_in=round(mu * rr, 3), screw_first_yield_lb=round(P_fy, -1),
                              rating_lb=int(cmp_[(cmp_.jack == k) & (cmp_["head"] == "rocker")].rating_lb.iloc[0]), from_mesh_in=hi.mesh_h_in))
slope = pd.DataFrame(srows); fric = pd.DataFrame(frows); rock = pd.DataFrame(rrows)
slope.to_csv(TAB / "head_slope_limits.csv", index=False); fric.to_csv(TAB / "head_rocker_friction.csv", index=False)
if len(rock):
    rock.to_csv(TAB / "head_rocker_slope.csv", index=False); print(rock.to_string(index=False))
print(slope.to_string(index=False)); print(fric.to_string(index=False))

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
      "The screw first yields when the beam slopes by:", "",
      "| jack | load | slope at first yield of the screw | mesh of the solid model |", "|---|---|---|---|"]
for r in slope.itertuples():
    L.append(f"| {r.jack} | {lbf(r.load_lb)} | {pc(r.slope_at_first_yield_deg)} | {dec(r.mesh_h_in)} |")
L += ["", ("Screw stress by beam theory: axial stress and bending fitted across the free screw and carried to the nut's top face and the head "
            "(the largest stress at the screw's bonded corners grows with the mesh and is not used). " if NOM else "Largest stress in the screw, 3 mm clear of the nut and the head. ") +
      "From the solid model of the jack between its base and a beam tilted along its length, the stack held upright and the steel elastic (case f11 with a slope, "
      "[`docs/solid_cases.md`](solid_cases.md)). Between the two loads, take the lower slope. The stress comes from bending the screw to follow the beam: past it the screw takes a set and binds, it does not fail at once; ratings still stop at first yield.", "",
      "## Rocker head: what still reaches the screw", ""]
low = lambda c: ", ".join(fric[(fric.pin == c) & (fric.screw_first_yield_lb < fric.rating_lb)].jack) or "none"
GREASE = True
if len(rock):
    ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if pd.notna(v) else "not run"
    L += ["Solid model of the jack with the rocker head (case f11 with a slope), the bar in its half pipe with contact and friction, the beam tilted 1 deg along its length:", "",
          "| jack | bar | friction* | load | screw stress, beam level | at 1 deg | slope at first yield | mesh |", "|---|---|---|---|---|---|---|---|"]
    for r in rock.sort_values(["jack", "load_lb", "friction"]).itertuples():
        cond = next((c for c, m in dz.ROCKER_MU.items() if abs(m - r.friction) < 1e-6), "")
        L.append(f"| {r.jack} | {cond} | {r.friction:g} | {lbf(r.load_lb)} | {ks(r.screw_psi_level)} | {ks(r.screw_psi_1deg)} | "
                 f"{(pc(r.slope_at_first_yield_deg) if pd.notna(r.slope_at_first_yield_deg) else 'not reached by 1 deg')} | {dec(r.mesh_h_in)} |")
    wl = slope.groupby("jack").slope_at_first_yield_deg.min()
    L += ["", "The welded head on the same jack first yields at " + ", ".join(f"{k} {pc(v)}" for k, v in wl.items()) + " (table above). "
          + ("With the rocker no run reached first yield by 1 deg." if rock.slope_at_first_yield_deg.isna().all() else
             "With the rocker the lowest slope at first yield is " + pc(float(rock.slope_at_first_yield_deg.min())) + ".")]
    pair = rock.pivot_table(index=["jack", "load_lb"], columns="friction", values="screw_psi_1deg")
    mg, md = dz.ROCKER_MU["greased"], dz.ROCKER_MU["dry"]
    if mg in pair and md in pair and pair[[mg, md]].notna().all(axis=1).any():
        both = pair[[mg, md]].dropna()
        GREASE = bool((both[md] > both[mg]).any())
        L += [f"Greased and dry differ by at most {100 * float((both[md] / both[mg] - 1).abs().max()):.0f} % at 1 deg, " +
              ("the dry bar higher, so the bar is greased." if GREASE else "the dry bar lower: grease is not needed for strength. The moment that reaches the screw is larger than friction x load x bar radius, so it is not set by friction alone.")]
    L += ["", "Friction values [FRIC-STEEL]: mild steel on mild steel, static.", ""]
else:
    L += ["Until the top plate turns on the bar, the bar's friction passes a moment of friction x load x bar radius into the screw. The screw first yields at:", "",
          "| jack | bar | friction* | screw first yield | rating of the rocker build |", "|---|---|---|---|---|"]
    for r in fric.itertuples():
        L.append(f"| {r.jack} | {r.pin} | {r.friction:g} | {lbf(r.screw_first_yield_lb)} | {lbf(r.rating_lb)} |")
    L += ["", f"Estimate from the welded-head model, below the build's rating greased: {low('greased')}; dry: {low('dry')}. So the bar is greased. "
          "Stress per pound and per inch-pound from the solid model at the higher load (`results/tables/fea_slope.csv`). Friction values [FRIC-STEEL]: mild steel on mild steel, static.", ""]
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
      ("6. Grease the bar and the inside of the half pipe (any wheel-bearing or general-purpose grease)." if GREASE else "6. Clean the bar and the inside of the half pipe of scale and spatter so the bar turns freely; grease is optional."), "",
      "## Rocker head: use steps", "",
      "1. Lag the top plate to the underside of the beam, long side along the beam, centred where the jack will stand.",
      "2. Set the jack under it on its pad ([`docs/site_kit.md`](site_kit.md)) and run the screw up until the bar seats in the half pipe; check that the end stops straddle the half pipe.",
      f"3. Lift. If the jack stands free, brace it along the beam unless its free-standing figure above passes {lbf(kit.DEMAND_WORK)}.",
      ("4. Re-grease the bar each time the head comes apart (table above)." if GREASE else "4. Keep grit out of the half pipe; check that the top plate turns on the bar before each lift."), "",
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
