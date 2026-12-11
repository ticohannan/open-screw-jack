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
beam_rows = sl[sl.wood == "beam"].copy() if len(sl) and "wood" in sl else sl.iloc[0:0]      # runs with one solid piece of the beam in place of the column bed
sl = sl[sl.wood != "beam"] if len(sl) and "wood" in sl else sl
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
        beds = {f: pick(f"{k} pivot {pvs(PV)} bed{f}", P) for f in dz.SLOPE_BEDS}; pad_ = pick(f"{k} pivot {pvs(PV)} pad", P)
        b_ = {f: (None if x is None else x.slope_at_36ksi_nominal_deg) for f, x in beds.items()}
        cand_ = [v for v in [r.slope_at_36ksi_nominal_deg] + list(b_.values()) if v is not None and pd.notna(v)]
        rated_ = min(cand_) if cand_ else None
        srows.append(dict(jack=k, load_lb=P, pivot_in=PV, mesh_h_in=r.mesh_h_in, slope_at_first_yield_deg=rated_, spring_bed_deg=r.slope_at_36ksi_nominal_deg,
                          **{f"bed{f}_deg": v for f, v in b_.items()}, beds_run=sum(x is not None for x in beds.values()),
                          pad_deg=None if pad_ is None else pad_.slope_at_36ksi_nominal_deg, pad_run_deg=None if pad_ is None else pad_.slope_run_deg,
                          slope_in_per_ft=round(deg_in_ft(rated_), 3) if rated_ is not None else None,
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
            rb = {f"bed{f}": pick(f"{k}R pin {mu:g} pivot {pvs(PV)} bed{f}", P) for f in dz.SLOPE_BEDS}; rb["pad"] = pick(f"{k}R pin {mu:g} pivot {pvs(PV)} pad", P)
            for nm_, q2 in rb.items():                                           # the same run on a stiffer bed, and on the pad
                rrows[-1][f"max_{nm_}_psi"] = None if q2 is None else q2.screw_nominal_psi_max
                rrows[-1][f"first_yield_{nm_}_deg"] = None if q2 is None else q2.slope_at_36ksi_nominal_deg
            alls = [v for v in [q.slope_at_36ksi_nominal_deg] + [rrows[-1][f"first_yield_{n}_deg"] for n in rb] if v is not None and pd.notna(v)]
            rrows[-1]["slope_at_first_yield_deg"] = min(alls) if alls else q.slope_at_36ksi_nominal_deg      # rated at the lowest run, as the welded heads are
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
yb = st_ + wall + Rb                      # bar center above the bottom of the welded head plate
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
# ## Loose channel head for the joist jacks
# `designs.LOOSE_VARIANTS` (J1L, J1-CL): the welded builds J1 and J1-C with the head left loose on a nut welded
# around the screw's top. Writes `head_loose_compare.csv`, `head_loose_pieces.csv`, `head_loose_checks.csv` and
# `results/figs/LOOSE_head.png`.

# %%
LKEYS = dz.LOOSE_KEYS
lrows, lchk, lpc = [], [], []
for k in LKEYS:
    for head, j in (("welded", dz.BY_KEY[k]), ("loose", dz.BY_KEY[k + "L"])):
        site = dz.design_site(j); ev = dz.evaluate(j, site); g = dz.governing(ev); op = min(ev, key=lambda r: r["allowable"])
        r = dict(jack=k, head=head, key=j.key, height_in=round(j.height, 3), rating_lb=round(op["allowable"]), rating_by=op["mode"],
                 strength_lb=round(g["allowable"]), strength_by=g["mode"])
        for a in LEANS:
            r[f"free_{a:g}deg_lb"] = round(dz.freestanding_allowable(j, site, a))
        for nq in (4, 10):
            bc = cost.batch_cost(j, nq); r[f"each_of_{nq}_usd"] = bc["retail_each"]; r[f"estimated_share_{nq}"] = bc["estimated_share"]
        lrows.append(r)
    j = dz.BY_KEY[k + "L"]; site = dz.design_site(j); cp = dz.head_collar(j); lab = j.screw.label
    for r in dz.evaluate(j, site):
        if r["mode"].startswith("head collar"):
            lchk.append(dict(jack=j.key, check="collar tack welds", value_lb=round(r["allowable"]), note=r["note"]))
    thr_t, seat_t = dz.loose_head_turning(j)
    lchk.append(dict(jack=j.key, check="screw stays still while the jacking nut is turned", value_lb=None,
                     note=f"friction on the head nut's dry top can hold {seat_t['dry'] / max(thr_t.values()):.1f} times the torque the thread puts into the screw "
                          f"at thread friction {max(thr_t):g} (the highest of the torque table); greased it holds {seat_t['greased'] / max(thr_t.values()):.2f} times: leave it dry "
                          f"[FRIC-STEEL]; the nut's top and the screw end taken as a disc {j.head_af:g} in across under even pressure"))
    nut_key = f"hex nut {lab}"; nut_usd, nut_status, nut_tag = cost.HARDWARE[nut_key]
    nut_lb = STEEL_LB_IN3 * (0.866 * j.head_af**2 - math.pi / 4 * j.screw.D**2) * j.head_nut
    col_lb = STEEL_LB_IN3 * math.pi / 4 * (cp.OD**2 - cp.ID**2) * dz.COLLAR_H
    lpc.append(dict(jack=j.key, thread=lab, nut_af_in=j.head_af, nut_h_in=j.head_nut, collar_pipe=cp.label, collar_od_in=cp.OD, collar_id_in=cp.ID,
                    collar_h_in=dz.COLLAR_H, collar_from_body=cp.label == j.body.label, slack_in=round(cp.ID - j.head_af / math.cos(math.radians(30)), 3),
                    added_weight_lb=round(nut_lb + col_lb, 2), nut_usd=nut_usd, nut_status=nut_status, nut_tag=nut_tag,
                    hex_below_collar_in=round(j.head_nut - dz.COLLAR_H, 3)))
lcmp = pd.DataFrame(lrows); lcmp.to_csv(TAB / "head_loose_compare.csv", index=False)
lchk = pd.DataFrame(lchk); lchk.to_csv(TAB / "head_loose_checks.csv", index=False)
lpc = pd.DataFrame(lpc); lpc.to_csv(TAB / "head_loose_pieces.csv", index=False)
print(lcmp.drop(columns=["rating_by", "strength_by"]).to_string(index=False)); print(lpc.to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
j = dz.BY_KEY["J1-CL"]; cp = dz.head_collar(j); W, Lh, tt = j.top[1], j.head_len, j.top[2]; lh, lt, gap = j.lugs
D = j.screw.D; af = j.head_af; hn = j.head_nut; ch = dz.COLLAR_H
def piece(a, x0, y0, w, h, fc="#d9d9d9", **kw):
    a.add_patch(Rectangle((x0, y0), w, h, fc=fc, ec="k", lw=1, **kw))
for a, (pw, title) in zip(ax, ((W, "Across the joist"), (Lh, "Along the joist: the head follows the joist's slope"))):
    piece(a, -D / 2, -2.0, D, 2.0, fc="#f0f0f0")                      # screw
    piece(a, -af / 2, -hn, af, hn, fc="#fdae6b")                      # head nut around the screw's top
    piece(a, -D / 2, -hn, D, hn, fc="#f0f0f0", ls="--")
    for sgn in (-1, 1):                                               # collar walls in section
        x0 = sgn * cp.ID / 2 if sgn > 0 else -cp.OD / 2
        piece(a, x0, -ch, (cp.OD - cp.ID) / 2, ch, fc="#9ecae1")
    piece(a, -pw / 2, 0, pw, tt)                                      # head plate
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-5.6, 5.6); a.set_ylim(-2.4, 3.6); a.set_title(title, fontsize=10)
a = ax[0]
for sgn in (-1, 1):
    piece(a, sgn * gap / 2 if sgn > 0 else -gap / 2 - lt, tt, lt, lh, fc="#a1d99b")
a.add_patch(Rectangle((-0.75, tt), 1.5, 3.0, fc="#f3e6c8", ls=":", ec="0.4")); a.text(0, tt + 2.6, "2x joist", ha="center", fontsize=8, color="0.3")
sw = (gap - 1.5) / 2
for sgn in (-1, 1):                                                   # side shims and the two lags, drawn in one section though they are 2 in apart along the joist
    piece(a, 0.75 if sgn > 0 else -0.75 - sw, tt, sw, lh, fc="#bcbddc")
    xo = sgn * (gap / 2 + lt); zl = tt + lh / 2 + sgn * 0.25
    a.add_patch(Rectangle((min(xo, xo - sgn * 1.5), zl - 0.125), 1.5, 0.25, fc="#636363", ec="k", lw=0.6, zorder=4))
    a.add_patch(Rectangle((xo if sgn > 0 else xo - 0.17, zl - 0.22), 0.17, 0.44, fc="#636363", ec="k", lw=0.6, zorder=4))
a.annotate(f"side shims, {frac(sw)} each side,\nfill the lugs to the joist", (-0.75 - sw / 2, tt + lh * 0.85), xytext=(-5.5, 3.1), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
a.annotate("1/4 x 1-1/2 lag through each lug\n(the two are 2 in apart along the joist)", (gap / 2 + lt + 0.17, tt + lh / 2 + 0.25), xytext=(2.0, 3.25), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
for txt, xy, xt in ((f"head plate {size(W, Lh, tt)}, loose, no hole", (-W / 2 + 0.3, tt / 2), (-5.5, 0.9)),
                    (f"lugs {size(lt, lh)} on edge, {frac(gap)} clear", (gap / 2 + lt, tt + lh * 0.2), (2.0, 1.2)),
                    (f"collar: {frac(ch)} slice of {cp.label} pipe,\n3 tacks to the plate", (cp.OD / 2 - 0.05, -ch / 2), (2.0, -0.9)),
                    (f"head nut: {j.screw.label.split(' ')[0]} hex nut, {frac(af)} across flats,\nwelded around the screw, top ground flat, left dry", (-af / 2, -hn * 0.75), (-5.5, -1.5)),
                    ("screw", (D / 2, -1.6), (2.0, -1.9))):
    a.annotate(txt, xy, xytext=xt, fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
a = ax[1]
piece(a, -Lh / 2, tt, Lh, lh, fc="#a1d99b", alpha=0.5)
a.add_patch(Rectangle((-5.2, tt), 10.4, 2.6, fill=False, ls=":", ec="0.4")); a.text(-4.6, tt + 2.25, "joist", ha="center", fontsize=8, color="0.3")
a.add_patch(Circle((dz.LUG_LAG_OFFSET, tt + lh / 2), 0.156, fc="w", ec="k")); a.add_patch(Circle((-dz.LUG_LAG_OFFSET, tt + lh / 2), 0.156, fc="w", ec="0.5", ls="--"))
a.annotate("5/16 holes for the lags: near lug solid,\nfar lug dashed, 2 in apart", (dz.LUG_LAG_OFFSET + 0.15, tt + lh / 2), xytext=(1.5, tt + lh + 0.3), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
a.annotate("", (-Lh / 2, -2.05), (Lh / 2, -2.05), arrowprops=dict(arrowstyle="<->", lw=0.7)); a.text(1.3, -2.35, f"head {Lh:g} in along the joist", fontsize=8)
a.annotate(f"{frac(hn - ch)} of the hex shows below\nthe collar for a wrench", (-af / 2, -(hn + ch) / 2), xytext=(-5.5, -1.5), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
fig.suptitle("J1-CL loose channel head (J1L is the same with its own sizes)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "LOOSE_head.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## How the slope runs are set up (schematic)
# `results/figs/SLOPE_setup.png`: what the solid model of case f11 holds, loads and turns for each kind of head.

# %%
from matplotlib.patches import Polygon as _Poly, FancyArrowPatch as _Arrow
import textwrap as _tw
def _jk(a, kind):
    """One jack in elevation under a beam turned about a pivot: kind = welded | lowgap | loose | rocker."""
    R_ = lambda x, z, w, h, fc, **kw: a.add_patch(Rectangle((x, z), w, h, fc=fc, ec="k", lw=0.9, **kw))
    th = math.radians(5.0); zt = 3.2
    if kind == "lowgap":
        R_(-1.6, -0.5, 3.2, 0.5, "#e6cfa5"); a.text(-1.55, -0.72, "wood pad: contact that can open", fontsize=7.5, va="top")
        R_(-1.0, 0.0, 2.0, 0.15, "#c9ced6"); R_(-0.3, -0.35, 0.6, 0.7, "#fdae6b"); R_(-0.12, -0.3, 0.24, 2.3, "#aab2bc"); R_(-0.3, 1.7, 0.6, 0.3, "#fdae6b"); zt = 2.0
    else:
        a.plot([-1.3, 1.3], [0, 0], color="k", lw=1.2)
        for x in [-1.2 + 0.2 * i for i in range(13)]:
            a.plot([x, x - 0.15], [0, -0.18], color="k", lw=0.6)
        a.text(-1.3, -0.3, "base held", fontsize=7.5, va="top")
        R_(-0.9, 0.0, 1.8, 0.12, "#c9ced6"); R_(-0.28, 0.12, 0.56, 1.7, "#d9dde3"); R_(-0.45, 1.82, 0.9, 0.1, "#c9ced6"); R_(-0.22, 1.92, 0.44, 0.22, "#fdae6b"); R_(-0.1, 0.5, 0.2, zt - 0.5, "#aab2bc")
        if kind == "loose":
            R_(-0.26, zt - 0.2, 0.52, 0.2, "#fdae6b")
        if kind == "rocker":
            R_(-0.7, zt, 1.4, 0.1, "#c9ced6"); a.add_patch(Circle((0, zt + 0.22), 0.12, fc="#636363", ec="k")); zt += 0.34
    c, s_ = math.cos(th), math.sin(th); rot = lambda x, z, x0=0.0, z0=zt: (x0 + x * c - z * s_, z0 + x * s_ + z * c)
    a.add_patch(_Poly([rot(-0.75, 0), rot(0.75, 0), rot(0.75, 0.12), rot(-0.75, 0.12)], closed=True, fc="#c9ced6", ec="k", lw=0.9))            # head plate, following the beam
    a.add_patch(_Poly([rot(-2.0, 0.12), rot(2.0, 0.12), rot(2.0, 1.5), rot(-2.0, 1.5)], closed=True, fc="#e6cfa5", ec="k", lw=0.9))            # the beam
    for x in [-0.6 + 0.2 * i for i in range(7)]:                                                                                                # the bed of springs in the wood over the head
        p0, p1 = rot(x, 0.14), rot(x, 0.42); a.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#8c6d31", lw=1.0)
    for zp, mk, lab in ((0.12, "o", "underside"), (0.81, "X", "mid-depth (rated)"), (1.5, "o", "top")):
        px, pz = rot(0, zp); a.plot([px], [pz], marker=mk, ms=7 if mk == "X" else 4, color="#c62828", zorder=6); a.text(px + 2.15, pz, lab, fontsize=7.5, color="#c62828", va="center")
    a.text(2.15, zt + 1.95, "pivot of the turn:", fontsize=7.5, color="#c62828")
    a.add_patch(_Arrow((0, zt + 2.6), (0, zt + 1.62), arrowstyle="-|>", mutation_scale=11, color="#c62828", lw=1.6)); a.text(0.12, zt + 2.35, "P", color="#c62828", fontsize=9)
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.6, 4.6); a.set_ylim(-1.3, 6.4)


fig, axs = plt.subplots(1, 4, figsize=(15, 6.2))
for a, (kind, title, cap) in zip(axs, (
        ("welded", "Welded head (C1, C1A, S1, J1, J1-C)", "Head plate bonded to the screw. Load P first, then the beam is turned in steps to 1.5 deg. The screw has to bend to follow it. Read: the screw's stress by beam theory against 36 ksi."),
        ("lowgap", "Low-gap jack on its pad (X1, X2)", "The nut hangs through the base plate; the base plate sits on a wood pad it can lift off. The head plate is loose on the wrench nut with friction. Run with the base held as well."),
        ("loose", "Loose channel head (J1L, J1-CL)", "The head plate sits on a nut welded around the screw's top, with friction, under one 2x on edge. Run at two friction values, on the pad, and with the stiffer bed."),
        ("rocker", "Rocker head (C1R, C1AR, S1R)", "A round bar under a loose top plate lies in a half pipe welded on the head plate, with contact and friction, dry and greased. The bar rolls as the beam turns."))):
    _jk(a, kind); a.set_title(title, fontsize=9.5, loc="left")
    a.text(0.0, -0.02, "\n".join(_tw.wrap(cap, 50)), fontsize=8, va="top", color="0.2", transform=a.transAxes)
fig.suptitle("Case f11 with a slope: what is held, loaded and turned (schematic; the 5 deg tilt is drawn several times too large)\n"
             "Brown strokes: the beam's wood over the head, a bed of springs; every rated row is also run with the bed 2 and 4 times stiffer.", fontsize=10)
fig.tight_layout(rect=(0, 0.17, 1, 0.92)); fig.savefig(FIG / "SLOPE_setup.png", dpi=130); plt.close(fig)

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
      "## How the slope runs are set up", "",
      "![slope test setup](../results/figs/SLOPE_setup.png)", "",
      "Every slope figure on this page comes from the same solid model (case f11, [`docs/solid_cases.md`](solid_cases.md)) with the head and base of the build in question. "
      "The load goes on first; the beam is then turned about a line across it, at its mid-depth for the rated figure and at its underside and its top for the bracket. Nothing has been tested.", "",
      "## Welded head: how much slope it can follow", "",
      "Measure the slope of the beam's underside along its length over 2 ft (610 mm) with a digital level before setting a welded-head jack. "
      f"The screw first yields when the beam slopes by the figures below. They are rated with the beam turning about its mid-depth, {dec(PV)} above its underside "
      "(a beam that bends turns about its middle, so its underside slides over the head by the slope times half its depth); "
      f"the bracket gives the same with the beam turning about its underside and about its top ({dec(BR[1])} up).", "",
      "| jack | load | **rated: slope at first yield of the screw** | wood bed as modeled | bed 2 times stiffer | bed 4 times stiffer | body on its pad (bed as modeled) | bracket: underside / top | beam edge crushes at | mesh |",
      "|---|---|---|---|---|---|---|---|---|---|"]
dg = lambda v: "-" if v is None or pd.isna(v) else f"{v:.2f} deg"
wr = (slope.wood_crush_deg / slope.slope_at_first_yield_deg).dropna()
for r in slope.itertuples():
    fy = pc(r.slope_at_first_yield_deg) if pd.notna(r.slope_at_first_yield_deg) else f"no yield up to {r.slope_run_deg:g} deg"
    L.append(f"| {r.jack} | {lbf(r.load_lb)} | **{fy}** | {dg(r.spring_bed_deg)} | {dg(r.bed2_deg)} | {dg(r.bed4_deg)} | {dg(r.pad_deg) if pd.notna(r.pad_run_deg) else 'not run'} | {dg(r.first_yield_pivot_low_deg)} / {dg(r.first_yield_pivot_high_deg)} | "
             f"{dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
if len(beam_rows):
    lim_csv = pd.read_csv(TAB / "head_slope_limits.csv") if (TAB / "head_slope_limits.csv").exists() else pd.DataFrame()
    L += ["### Check with a solid beam", "",
          "The same runs with one solid orthotropic piece of the beam (grain along the beam, elastic, the platen on its top face) in place of the bed of wood columns. "
          "Method: solid FE with contact under the head; the slope at which the screw's nominal stress reaches 36 ksi. The wood cannot crush in this model, so only the steel's limit is read.", "",
          "| jack | load | pivot above the underside | mesh | slope at first yield, solid beam | rated slope (lowest column-bed reading) | solid beam over rated |", "|---|---|---|---|---|---|---|"]
    brow = []
    for r in beam_rows.sort_values(["variant", "load_lb", "mesh_h_in"]).itertuples():
        key = r.variant.split(" pivot ")[0]; pv_ = float(r.variant.split(" pivot ")[1].split()[0])
        m = lim_csv[(lim_csv.jack == key) & (lim_csv.load_lb == r.load_lb) & (lim_csv.pivot_in == pv_)] if len(lim_csv) else lim_csv
        rated = float(m.slope_at_first_yield_deg.iloc[0]) if len(m) else float("nan")
        if rated != rated and (TAB / "head_slope_low_gap_joist.csv").exists():        # the low-gap and joist builds are rated in their own table
            lg = pd.read_csv(TAB / "head_slope_low_gap_joist.csv"); m = lg[(lg.jack == key) & (lg.load_lb == r.load_lb)]
            rated = float(m.rated_first_yield_deg.iloc[0]) if len(m) and pd.notna(m.rated_first_yield_deg.iloc[0]) else float("nan")
        if rated != rated and (TAB / "head_loose_slope.csv").exists():                # the loose-head joist builds
            ls_ = pd.read_csv(TAB / "head_loose_slope.csv"); m = ls_[(ls_.build == key) & (ls_.load_lb == r.load_lb) & (ls_.as_built == True)]
            rated = float(m.first_yield_deg.iloc[0]) if len(m) and pd.notna(m.first_yield_deg.iloc[0]) else float("nan")
        brow.append(dict(jack=key, load_lb=r.load_lb, pivot_in=pv_, mesh_h_in=r.mesh_h_in, solid_beam_deg=r.slope_at_36ksi_nominal_deg, rated_deg=rated, ratio=r.slope_at_36ksi_nominal_deg / rated if rated == rated else float("nan")))
        sb = f"{r.slope_at_36ksi_nominal_deg:.3f} deg" if pd.notna(r.slope_at_36ksi_nominal_deg) else f"no first yield up to {r.slope_run_deg:g} deg"
        L.append(f"| {key} | {r.load_lb:,.0f} lb ({r.load_lb * 4.448222e-3:.1f} kN) | {pv_:g} in ({pv_ * 25.4:.0f} mm) | {r.mesh_h_in:g} in ({r.mesh_h_in * 25.4:.1f} mm) | {sb} | "
                 f"{(format(rated, '.3f') + ' deg') if rated == rated else 'none'} | {(format(brow[-1]['ratio'], '.2f')) if rated == rated and pd.notna(r.slope_at_36ksi_nominal_deg) else ''} |")
    bt = pd.DataFrame(brow); bt.to_csv(TAB / "head_slope_solid_beam.csv", index=False)
    ok = bt.dropna(subset=["ratio"])
    if len(ok):
        L += ["", f"The solid beam gives {ok.ratio.min():.2f} to {ok.ratio.max():.2f} of the rated slope: the rating, taken from the stiffer column bed, is on the safe side of it in every case run.", ""]

L += ["", "Screw stress by beam theory: axial stress and bending fitted across the free screw and carried to the nut's top face and the head "
      "(the largest stress at the screw's bonded corners grows with the mesh and is not used). "
      "From the solid model of the jack between its base and a beam tilted along its length, the stack held upright and the steel elastic (case f11 with a slope, "
      "[`docs/solid_cases.md`](solid_cases.md)). Between the two loads, take the lower slope. "
      "**The rated slope is the lowest of three runs of the wood bed.** The beam's wood under the head is modeled as a bed of springs; a solid beam spreads the load along its grain and is "
      "2 to 3.5 times stiffer in turning than those springs (case f19), and a stiffer bed bends the screw sooner. Each rated row was therefore run again with the bed 2 and 4 times stiffer, "
      f"and the rating takes the lowest: {100 * (1 - (slope.slope_at_first_yield_deg / slope.spring_bed_deg).max()):.0f} to {100 * (1 - (slope.slope_at_first_yield_deg / slope.spring_bed_deg).min()):.0f} % below the spring-bed figure. "
      "With the body standing on its pad in place of a held base the limit is higher, so the held base is the rated one. The bracket and the beam-edge column are from the spring-bed run. "
      f"The beam's edge over the head reaches the wood's crushing pressure (column 5) at {wr.min():.1f} to {wr.max():.1f} times the slope at which the screw yields, "
      "so close to the limit the beam is dented as well. The stress comes from bending the screw to follow the beam: past it the screw takes a set and binds, it does not fail at once; ratings still stop at first yield.", "",
      "## The low-gap and joist jacks under sloping wood", "",
      "The same model with their own parts. X1 and X2: the nut through the base plate, the base plate held at its underside or set on its wood pad, a wrench nut on the screw and the head plate loose on it "
      "(steel on steel, friction 0.3). J1 and J1-C: the channel head with its lugs, welded to the screw, under one 2x8 on edge. "
      "The wood turns about its mid-depth; the bracket is the underside and the top.", "",
      "| jack | head | under | load | screw when level | slope at first yield of the screw | bracket: underside / top | largest screw stress in the run | wood edge crushes at | mesh |",
      "|---|---|---|---|---|---|---|---|---|---|"]
ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if v is not None and pd.notna(v) else "-"
nr = lambda v, run: (f"{v:.2f} deg" if pd.notna(v) else (f"no yield up to {run:g} deg" if run is not None and pd.notna(run) else "-"))
VARIANTS = {"pad2": "base on two 2x", "pad_btn75": "3/4 in button on the wrench nut, base on its pad", "pad_btn50": "1/2 in button on the wrench nut, base on its pad",
            "btn75": "3/4 in button on the wrench nut, base held",
            "pad_btn75_g16": "3/4 in button, seat greased (friction 0.16), base on its pad", "btn75_g16": "3/4 in button, seat greased (friction 0.16), base held",
            "pad_btn75_g": "3/4 in button, seat friction 0.05, base on its pad", "pad_g": "plain nut, seat friction 0.05, base on its pad", "loose": "channel head loose on a 1/2 in high nut welded to the screw's top"}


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
        bedr = [(srow(key, pv, load, f"bed{f}"), f"held, bed {f}x") for f in dz.SLOPE_BEDS] + [(srow(key, pv, load, f"pad_bed{f}"), f"pad, bed {f}x") for f in dz.SLOPE_BEDS]
        stiff = [fy(x) for x, _ in bedr if x is not None and pd.notna(fy(x))]
        cand = [(x.slope_at_36ksi_nominal_deg if pd.notna(x.slope_at_36ksi_nominal_deg) else float("inf"), nm, x) for x, nm in [(r, "held"), (rp, "pad")] + bedr if x is not None]
        rated, rbase, rr = min(cand, key=lambda c: c[0])
        lab = "pad" if rbase.startswith("pad") else ""
        br = [srow(key, q, load, lab) for q in (0.0, 2 * pv)]
        oth.append(dict(jack=key, head_type="loose plate on a wrench nut" if j.recess else "channel, welded", under="4x beam" if j.recess else "one 2x8 on edge", pivot_in=pv,
                        load_lb=load, level_psi=r.screw_nominal_psi_level, held_first_yield_deg=fy(r), held_run_deg=r.slope_run_deg,
                        pad_first_yield_deg=fy(rp), pad_run_deg=None if rp is None else rp.slope_run_deg, stiff_bed_lowest_deg=min(stiff) if stiff else None,
                        stiff_bed_runs=sum(x is not None for x, _ in bedr),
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
L[-2] = "| jack | head | under | load | screw when level | first yield: base held | first yield: base on its pad | lowest with the bed 2 or 4 times stiffer | rated at | bracket for the rated case: underside / top | largest screw stress, rated case | wood edge crushes at | mesh |"
L[-1] = "|---|---|---|---|---|---|---|---|---|---|---|---|---|"
for r in oth.itertuples():
    L.append(f"| {r.jack} | {r.head_type} | {r.under} | {lbf(r.load_lb)} | {ks(r.level_psi)} | {nr(r.held_first_yield_deg, r.held_run_deg)} | "
             f"{nr(r.pad_first_yield_deg, r.pad_run_deg) if pd.notna(r.pad_run_deg) else ('not run' if r.head_type.startswith('loose') else 'n/a')} | "
             f"{(dg(r.stiff_bed_lowest_deg) if pd.notna(r.stiff_bed_lowest_deg) else 'no yield') if r.stiff_bed_runs else 'not run'} | "
             f"**{nr(r.rated_first_yield_deg, r.slope_run_deg)}** ({r.rated_base}) | {nr(r.low_deg, r.low_run_deg)} / {nr(r.high_deg, r.high_run_deg)} | "
             f"{ks(r.max_psi)} at {r.max_at_deg:g} deg | {dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
if len(oth):
    xj = oth[oth.head_type.str.startswith("loose")]; cj = oth[~oth.head_type.str.startswith("loose")]
    x1 = xj[xj.jack == "X1"].sort_values("load_lb"); x2 = xj[xj.jack == "X2"]
    L += ["", "First yield is at 36 ksi (248 MPa) in the screw by beam theory, as above. The rated slope is the lowest of every run of the build at that load: both bases, and the wood bed 2 and 4 times stiffer "
          "where that was run (the reason is under the welded-head table above). Reading the table:", "",
          "- **Loose head (X1, X2).** The plate rocks on the wrench nut, so the screw's stress rises, then falls or levels off as the bearing moves, and may climb again late in the run. "
          "For the low-gap base two cases were run: the base plate held, and the base plate on its wood pad with contact that can open. Neither is always the harder one, so both are shown. "
          + ("X2 does not reach yield on either base at either load. " if x2.rated_first_yield_deg.isna().all() else "")
          + (f"X1 at {lbf(x1.load_lb.iloc[0])} " + ("does not reach yield" if pd.isna(x1.rated_first_yield_deg.iloc[0]) else f"is good to {x1.rated_first_yield_deg.iloc[0]:.2f} deg")
             + f"; at {lbf(x1.load_lb.iloc[-1])} its screw yields at {x1.rated_first_yield_deg.iloc[-1]:.2f} deg on the {x1.rated_base.iloc[-1]}. "
             "On a sloping beam X1 is for the holding load only; where one pier may take a doubled load use X2, or a tapered packer that makes the bearing level." if len(x1) else ""),
          f"- **Channel head (J1, J1-C).** Welded to the screw like the pier jacks' plate, and it behaves the same: the screw yields at {cj.rated_first_yield_deg.min():.2f} to {cj.rated_first_yield_deg.max():.2f} deg, "
          "the thinner screw (J1) first. A joist that sags slopes at its ends; set a joist jack near mid-span, where the joist is level, pack the head, "
          "or use the loose-head builds J1L and J1-CL ([below](#loose-channel-head-for-the-joist-jacks-j1l-j1-cl)).",
          "- The steel is elastic in this model, so a stress above yield in the column of largest stresses is only a measure of how far past the limit the slope goes. "
          "Where the wood's edge crushes at a smaller slope than the screw yields, the wood is dented first.", ""]
if len(var):
    L += ["### Variants tried, not adopted", "",
          "Changes to these four builds that were run to see what they do to the slope limit. None is in the drawings, cut lists or ratings.", "",
          "| jack | variant | load | slope at first yield of the screw | as built | largest screw stress in the run | wood edge crushes at | mesh |", "|---|---|---|---|---|---|---|---|"]
    for r in var[var.label != "loose"].sort_values(["jack", "label", "load_lb"]).itertuples():
        L.append(f"| {r.jack} | {r.variant} | {lbf(r.load_lb)} | {nr(r.first_yield_deg, r.slope_run_deg)} | {nr(r.as_built_deg, r.as_built_run_deg)} | {ks(r.max_psi)} at {r.max_at_deg:g} deg | "
                 f"{dg(r.wood_crush_deg) if pd.notna(r.wood_crush_deg) else 'not reached'} | {dec(r.mesh_h_in)} |")
    b75 = var[var.label == "pad_btn75"].sort_values("load_lb"); lo = var[var.label == "loose"]
    L += ["", "Reading the table:", ""]
    if len(b75) >= 2:
        f_ = lambda r_: ("no yield" if pd.isna(r_.first_yield_deg) else f"{r_.first_yield_deg:.2f} deg"); g_ = lambda r_: ("no yield" if pd.isna(r_.as_built_deg) else f"{r_.as_built_deg:.2f} deg")
        L.append(f"- **A button on X1's wrench nut** keeps the bearing near the center. At {lbf(b75.load_lb.iloc[-1])} it moves first yield from {g_(b75.iloc[-1])} to {f_(b75.iloc[-1])}; "
                 f"at {lbf(b75.load_lb.iloc[0])} it goes the other way, from {g_(b75.iloc[0])} to {f_(b75.iloc[0])}. "
                 "The cause is friction on the button, not the head's moment: with the bearing held near the center the plate drags the screw's top sideways as the beam's underside slides. "
                 + (lambda g5, g16: (f"With the seat's friction at 0.05 the screw does not yield at either load ({ks(g5.max_psi.max())} at most); at 0.16, this project's figure for greased steel, "
                                     f"it yields at {' and '.join(f_(r_) for r_ in g16.itertuples())}, about where the dry button does. Grease does not get the friction low enough, so the button is not adopted.")
                    if len(g5) and len(g16) else "")(var[var.label == "pad_btn75_g"], var[var.label == "pad_btn75_g16"].sort_values("load_lb")))
    p2 = var[var.label == "pad2"]
    if len(p2):
        L.append(f"- **Two 2x under X1's base** change nothing that matters ({p2.first_yield_deg.iloc[0]:.2f} deg against {p2.as_built_deg.iloc[0]:.2f}).")
    L.append("")

L += ["## Rocker head: what still reaches the screw", ""]
ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if v is not None and pd.notna(v) else "-"
if len(rock):
    L += [f"Solid model of the jack with the rocker head (case f11 with a slope), the bar in its half pipe with contact and friction, the beam turning about its mid-depth as above:", "",
          "| jack | bar | friction* | load | screw stress, beam level | at 1 deg | largest to the end of the run | largest with the bed " + " / ".join(f"{f}x" for f in dz.SLOPE_BEDS) + " stiffer | largest on the pad | slope at first yield, lowest run | bracket: underside / top | mesh |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rock.sort_values(["jack", "load_lb", "friction"]).itertuples():
        fy = pc(r.slope_at_first_yield_deg) if pd.notna(r.slope_at_first_yield_deg) else f"no yield up to {r.slope_run_deg:g} deg"
        br = " / ".join(dg(v) if pd.notna(v) else f"no yield up to {r.slope_run_deg:g} deg" for v in (r.first_yield_pivot_low_deg, r.first_yield_pivot_high_deg))
        L.append(f"| {r.jack}R | {r.bar} | {r.friction:g} | {lbf(r.load_lb)} | {ks(r.screw_psi_level)} | {ks(r.screw_psi_1deg)} | {ks(r.screw_psi_max)} | " + " / ".join(ks(getattr(r, f"max_bed{f}_psi", None)) if pd.notna(getattr(r, f"max_bed{f}_psi", None)) else "not run" for f in dz.SLOPE_BEDS)
                 + f" | {ks(r.max_pad_psi) if pd.notna(r.max_pad_psi) else 'not run'} | {fy} | {br} | {dec(r.mesh_h_in)} |")
    bd = [(getattr(r, f"max_bed{f}_psi") / r.screw_psi_max - 1) for r in rock.itertuples() for f in dz.SLOPE_BEDS if pd.notna(getattr(r, f"max_bed{f}_psi", None))]
    if bd:
        wd_ = (1 - slope[f"bed{max(dz.SLOPE_BEDS)}_deg"] / slope.spring_bed_deg).dropna()
        L += ["", f"A stiffer bed under the beam, which took {100 * wd_.min():.0f} to {100 * wd_.max():.0f} % off the welded heads' limits at {max(dz.SLOPE_BEDS)}x, moves the rocker's largest screw stress by {100 * min(bd):+.1f} to {100 * max(bd):+.1f} % over {len(bd)} runs: "
              "the rocker's reading does not rest on the bed's stiffness. Model level: solid FE with contact, 0.2 in mesh, one mesh."]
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
L += [f"| loose top plate, 2 lag holes 7/16 in (11 mm) on the long center line 3/4 in (19 mm) from each end | {p1.top_plate} in | {p2.top_plate} in | A36 flat bar | Steel Supply L.P., Houston [SSLP]; the 4 x 6 x 1/2 blank is the same piece as the X1 head plate; 3/4 x 4 is not among the listed flat sizes (cut from 3/4 in plate, as for the S1 head) |",
      f"| bar | {inch(r0['bar_d'])} round x {inch(r0['len'])} | same | A36 hot-rolled round | Steel Supply L.P., Houston [SSLP-RND] |",
      f"| half pipe | 1 in Sch 40, {inch(r0['len'])} long, split lengthwise | same | 1 in x 6 in black steel nipple: one makes two halves | The Home Depot [HD-NIP1] |",
      f"| end stops, 2 | {size(tab_t, tab_w, tab_h)} in | same | cutoff of the 3/8 x 4 flat bar the jack's plates come from | Steel Supply L.P. [SSLP] |",
      f"| welds | flare-bevel, both sides, bar to top plate and half pipe to head plate, {inch(r0['len'])} each; end stops: 1/8 in (3 mm) fillet each side | same | E7018 | as the jack |", "",
      "| jack | added height | added weight | material, each* |", "|---|---|---|---|"]
for r in pieces.itertuples():
    L.append(f"| {r.jack} | {dec(r.added_height_in)} | {r.added_weight_lb:.1f} lb ({r.added_weight_lb * 0.4536:.1f} kg) | ${r.material_usd:.2f} |")
L += ["", f"Material: plate at the cheapest listed stick per inch [SSLP], bar by weight at the flat-bar price per pound plus 15 % (price of the round not read), half a nipple at ${NIP_PRICE:.2f} [HD-NIP1]. Welding not counted.", "",
      "## Rocker head: build steps", "",
      "1. Build the jack with its welded head as drawn.",
      "2. Cut the middle 3 in (76 mm) of a 1 in x 6 in black nipple (clear of the threads) and split it lengthwise through its axis with a cut-off wheel or band saw. Grind the cut edges flat and break the inside corners; each half is one seat.",
      "3. Mark the center line of the welded head plate across the beam (the plate's short way). Lay a half pipe on it, open side up, centered on the screw, and weld it with a flare-bevel weld along both sides.",
      "4. Cut the bar 3 in (76 mm) long and grind the ends square. Mark the top plate's center line across its short way, lay the bar on it centered, and weld it with a flare-bevel weld along both sides. Drill the two lag holes.",
      f"5. Set the bar in the half pipe and weld the two end stops under the top plate, one at each end of the bar, each {inch(dz.ROCKER_STOP_GAP)} clear of the half pipe's end, so the top plate cannot slide off across the beam.",
      "6. Clean the bar and the inside of the half pipe of scale and spatter so the bar turns freely. Leave them dry.", "",
      "## Rocker head: use steps", "",
      "1. Lag the top plate to the underside of the beam, long side along the beam, centered where the jack will stand.",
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

# ---- loose channel head (J1L, J1-CL) ----
fyd = lambda r: None if r is None else r.slope_at_36ksi_nominal_deg
lrun = []                                    # slope runs of the loose builds: their own (hex nut), else the earlier trial on a narrower nut
for k in LKEYS:
    jw, jl = dz.BY_KEY[k], dz.BY_KEY[k + "L"]; pv = dz.design_site(jw).beam["t"] / 2
    for load in sorted(sl[sl.variant == f"{k} pivot {pv:g}"].load_lb.unique()):
        w = srow(k, pv, load); own = srow(k + "L", pv, load); own74 = srow(k + "L", pv, load, "mu74"); trial = srow(k, pv, load, "loose")
        ss = srow(k + "L", pv, load, "ss")                     # the same run with smaller steps, where the first one stopped
        if own is not None and own.slope_run_deg < 0.05 and ss is not None:
            own = ss
        stopped = own is not None and own.slope_run_deg < 0.05 and own74 is not None
        if stopped:
            own = own74
        r = own if own is not None else trial
        wb = [fyd(srow(k, pv, load, f"bed{f}")) for f in dz.SLOPE_BEDS]; wb = [v for v in [fyd(w)] + wb if v is not None and pd.notna(v)]
        extra = {lb_: srow(k + "L", pv, load, lb_) for lb_ in ("mu74", "pad", "bed4")}
        if r is None:
            continue
        lrun.append(dict(build=jl.key, load_lb=load, welded_deg=min(wb) if wb else None, welded_run_deg=w.slope_run_deg,
                         **{f"{lb_}_deg": fyd(x) for lb_, x in extra.items()}, **{f"{lb_}_psi": None if x is None else x.screw_nominal_psi_max for lb_, x in extra.items()}, first_yield_deg=min([v for v in [fyd(r)] + [fyd(x) for x in extra.values()] if v is not None and pd.notna(v)], default=None), as_run_deg=fyd(r), slope_run_deg=r.slope_run_deg, max_psi=r.screw_nominal_psi_max,
                         max_at_deg=r.slope_at_nominal_max_deg, mesh_h_in=r.mesh_h_in, as_built=own is not None,
                         nut=(f"{frac(jl.head_af)} hex nut (as built)" + (", seat friction 0.74; the run at 0.3 stopped at the first tilt step" if stopped else ", seat friction 0.3")) if own is not None else f"trial: {frac(jw.af)} across flats, 1/2 high (narrower than the build's {frac(jl.head_af)} nut)"))
lv = pd.DataFrame(lrun); lv.to_csv(TAB / "head_loose_slope.csv", index=False)
L += ["## Loose channel head for the joist jacks (J1L, J1-CL)", "",
      "J1L and J1-CL are J1 and J1-C with one change: the channel head is not welded to the screw. A standard hex nut of the screw's thread is welded around the screw's top, flush with its end, "
      "and the head plate with its lugs sits on that nut, kept centered by a slice of pipe tacked under the plate. Pipe, plates, screw, jacking nut and lugs are those of the welded build. "
      "Both stay in the list: each is the better one somewhere.", "",
      "![loose channel head](../results/figs/LOOSE_head.png)", "",
      "### Welded or loose", "",
      "| build | head | height | rating (first yield) | governed by | free-standing at 1 deg lean | at 2 deg | at 3 deg |", "|---|---|---|---|---|---|---|---|"]
for r in lcmp.itertuples():
    L.append(f"| {r.key} | {r.head} | {dec(r.height_in)} | {lbf(r.rating_lb)} | {r.rating_by} | " + " | ".join(lbf(getattr(r, f"free_{a:g}deg_lb")) if getattr(r, f"free_{a:g}deg_lb") else "none" for a in LEANS) + " |")
L += ["", "| build | material, each in a batch of 4 | each in a batch of 10 | share of that at estimated prices |", "|---|---|---|---|"]
for r in lcmp.itertuples():
    L.append(f"| {r.key} | ${r.each_of_4_usd:.2f} | ${r.each_of_10_usd:.2f} | {100 * r.estimated_share_10:.0f} % |")
L += ["", "Cost as on the portfolio pages ([`docs/cost.md`](cost.md)): whole sticks bought, hardware each, consumables; the loose build adds one hex nut and takes its collar from the body pipe's stick.", ""]
L += ["", "Method: the hand checks of [`docs/decision_table.md`](decision_table.md) for the rating; the free-standing figure is the rocking estimate with a factor of 2.5, the loose head taken as a hinge at the head nut. "
      "The rating does not change: it is set below the head in both builds. Free-standing, the loose build carries less or nothing, because the head no longer steadies the jack.", ""]
if len(lv):
    L += ["| build | load | welded, rated: slope at first yield of the screw | loose, rated (lowest of its runs): slope at first yield of the screw | loose: largest screw stress in the run | head nut in the run | mesh, loose run |", "|---|---|---|---|---|---|---|"]
    for r in lv.sort_values(["build", "load_lb"]).itertuples():
        L.append(f"| {r.build} | {lbf(r.load_lb)} | {nr(r.welded_deg, r.welded_run_deg)} | {nr(r.first_yield_deg, r.slope_run_deg)} | {ks(r.max_psi)} at {r.max_at_deg:g} deg | {r.nut} | {dec(r.mesh_h_in)} |")
    low_l = lv[lv.load_lb == lv.load_lb.min()]; hi_l = lv[lv.load_lb == lv.load_lb.max()]
    L += ["", "Method: solid model with contact (case f11, [`docs/solid_cases.md`](solid_cases.md)), one 2x8 on edge turning about its mid-depth, head plate on the nut with steel-on-steel friction 0.3; "
          "one mesh each, not repeated on a second mesh, base held. Each build was also run with the seat at dry-steel friction 0.74 (the nut's top is left dry), with the body on its pad and with the wood bed 4 times stiffer: "
          + "; ".join(f"{r.build} at {lbf(r.load_lb)}: " + ", ".join(f"{nm} {'no yield' if pd.isna(getattr(r, lb_ + '_deg')) else dg(getattr(r, lb_ + '_deg'))}"
                                                                     for lb_, nm in (("mu74", "friction 0.74"), ("pad", "on pad"), ("bed4", "bed 4x")) if pd.notna(getattr(r, lb_ + "_psi")))
                      for r in lv.sort_values(["build", "load_lb"]).itertuples() if any(pd.notna(getattr(r, lb_ + "_psi")) for lb_ in ("mu74", "pad", "bed4"))) + "."
          + ("" if lv.as_built.all() else " **Rows marked trial were run before the build was fixed, on a nut narrower than the hex nut the build uses. A wider nut lets the bearing move farther off the screw's center, "
             "so the as-built limits may be lower; those rows are an indication until the as-built runs replace them.**"), "",
          "- **At " + lbf(low_l.load_lb.iloc[0]) + ", about what one joist puts on a jack,** the loose head "
          + ("takes the slope limit away: the screw does not reach yield in the run." if low_l.first_yield_deg.isna().all() else "raises the slope limit.")
          + " The plate rocks on the nut and the screw stays nearly straight.",
          "- **At the " + lbf(hi_l.load_lb.iloc[0]) + " rating** the load holds the plate flat on the nut and the screw has to bend again: "
          + "; ".join(f"{r.build} {nr(r.first_yield_deg, r.slope_run_deg)} loose against {nr(r.welded_deg, r.welded_run_deg)} welded" for r in hi_l.itertuples())
          + ". These are the lowest of each build's runs: with the wood bed 4 times stiffer the loose head's limit at this load falls as the welded head's does ("
          + "; ".join(f"{r.build} {dg(r.as_run_deg)} as run, {dg(r.bed4_deg)} with the stiffer bed" for r in hi_l.itertuples() if pd.notna(r.bed4_deg))
          + "). At that load neither head is for a sloping joist.", ""]
L += ["### Which to build", "",
      "| | welded head (J1, J1-C) | loose head (J1L, J1-CL) |", "|---|---|---|",
      "| joist level where the jack stands (near mid-span) | either | either |",
      "| joist sloping where the jack stands (near a sagging joist's end), ordinary joist load | no: the screw bends | yes |",
      "| jack must stand without a brace while it is set | yes, within the free-standing figures | no: brace it or lag the head to the joist first |",
      "| head lagged to the joist before the jack goes under | awkward: the whole jack hangs from the lags | yes: the head goes up alone, the jack is slid under it |",
      "| turning the jacking nut | the lugs on the joist stop the screw turning | friction on the head nut stops it; a wrench on the head nut if it slips (the same wrench as for the build's other hex nuts of that thread) |",
      "| pieces to make | fewer | one hex nut and one pipe slice more, three tacks in place of the head weld |", "",
      "### Pieces", "",
      "The cut list of the welded build ([`docs/portfolio/J1.md`](portfolio/J1.md), [`docs/portfolio/J1-C.md`](portfolio/J1-C.md)), with the weld of head plate to screw left out, plus:", "",
      "| build | head nut | collar | added weight | where to buy |", "|---|---|---|---|---|"]
for r in lpc.itertuples():
    L.append(f"| {r.jack} | one {r.thread} plain hex nut, {inch(r.nut_af_in)} across flats, {inch(r.nut_h_in)} high; {inch(r.hex_below_collar_in)} of it shows below the collar for the wrench | "
             f"{inch(r.collar_h_in)} slice of {r.collar_pipe} black pipe, {dec(r.collar_od_in, 3)} outside, {dec(r.collar_id_in, 3)} bore" + (", an cutoff of the body pipe" if r.collar_from_body else "")
             + f"; {dec(r.slack_in, 2)} slack around the nut's corners" + (" (file the pipe's inside seam flush)" if r.slack_in < 0.1 else "")
             + f" | {r.added_weight_lb:.2f} lb ({r.added_weight_lb * 0.4536:.2f} kg) | hex nut ${r.nut_usd:.2f} [{r.nut_tag}] ({r.nut_status}); pipe as the body ([`docs/supplies.md`](supplies.md)) |")
L += ["", "### Build steps", "",
      "1. Build the body, cap plate, screw and jacking nut as for the welded build. Do not weld the head plate to the screw.",
      "2. **Head nut:** run the hex nut onto the top of the screw until the screw end is level with its top face, "
      "and weld it to the screw all around on its underside, keeping the weld clear of the flats. Grind the top flat, nut and screw end together, to bright metal. Do not paint or grease it.",
      "3. **Head:** weld the two lugs on edge along the head plate as for the welded build, and drill the lag hole in each. The plate has no hole for the screw.",
      f"4. **Collar:** cut a {inch(dz.COLLAR_H)} slice of the pipe, square, and file the burrs. Scribe its outside circle on the center of the plate's underside, set the slice on it and tack it with "
      f"{dz.COLLAR_TACK[2]} tacks {inch(dz.COLLAR_TACK[1])} long, {inch(dz.COLLAR_TACK[0])} fillet, equally spaced around the outside.",
      "5. Set the head on the nut and check that it sits flat, turns freely and rocks a little each way without the collar binding on the nut.", "",
      "### Use steps", "",
      "1. Set the pad ([`docs/site_kit.md`](site_kit.md)) under the joist where the jack will stand.",
      "2. Hold the head up under the joist with a lug on each side, slip the side shims between the lugs and the joist until the head is snug, and run one lag through each lug and its shim into the joist.",
      "3. Stand the jack on the pad under the head and run the screw up until the head nut enters the collar and seats on the plate. Check that the jack is plumb.",
      "4. Brace the jack, or have a second person steady it, until it carries load: it does not stand by itself as the welded build does.",
      "5. Lift by turning the jacking nut. If the screw turns with it, hold the head nut with an open-end wrench below the collar.",
      "6. Before each lift check that the head nut is still inside the collar all around.", "",
      "### Checks", "",
      "| build | check | result | how |", "|---|---|---|---|"]
for r in lchk.itertuples():
    L.append(f"| {r.jack} | {r.check} | {lbf(r.value_lb) if pd.notna(r.value_lb) else 'holds dry'} | {r.note} |")
L += ["| both | rating | as the welded build | hand checks; nothing below the head changes |",
      "| both | slope of the joist | table above | solid model with contact, one mesh |",
      "| both | head plate and lugs bearing on the nut alone | none | the welded channel head was run as a solid plate case; the loose one's plate stress was not read from the slope runs |", ""]
(DOC / "head_options.md").write_text("\n".join(L) + "\n"); print("wrote docs/head_options.md")
