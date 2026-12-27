# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T05 - Toe-jack carriage for a bottle jack
# Run from the repo root:  `python analysis/tools/T05_toe_carriage.py`   (after 03 for the solid-model table, 15 for the low-gap tables)
# Writes `docs/tools/toe_carriage.md`, `results/tools/toe_builds.csv`, `toe_checks.csv`, `toe_pieces.csv`,
# `toe_cost.csv`, `toe_search.csv`, `results/figs/T05_toe_TJ4.png`, `T05_toe_TJ12.png`.
#
# Calculated, not tested. The carriage, its hand checks and the stock-size search are in `osj/tools/toe.py`; the
# solid-model results are those of case f20 (`analysis/03_solid_fea.py`).

# %%
import sys, pathlib, math, json, re
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from osj import cost, designs as dz
from osj.drawings import frac
from osj.tools.fmt import lb as lbf, din
from osj.tools import toe
TAB, DOC, FIG, RT = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs", ROOT / "results/tables"
TAB.mkdir(parents=True, exist_ok=True)
MM = 25.4
usd = lambda v: f"${v:,.2f}"
inmm = lambda x, nd=2: f"{x:.{nd}f} in ({x * MM:.0f} mm)"
fr = lambda x: f"{frac(round(x * 16) / 16)} in ({x * MM:.0f} mm)"
rd = lambda n: pd.read_csv(RT / n) if (RT / n).exists() else pd.DataFrame()

# %% [markdown]
# ## Search over stock sizes
# For each bottle jack: every combination of mast pipe, sleeve length, arm bar, front bar, toe lip, base bar and its
# reach forward (`toe.search`), keeping those that rate at least the target on the toe and whose dry sleeve does not
# lock on the mast; cheapest first, material for four carriages with whole sticks bought.

# %%
srows = []; NONE_MEET = []
for key, c in toe.BUILDS.items():
    res = toe.search(c.jack, toe.TARGET[key], top=0)
    for rank, (each, w, r, mode, x) in enumerate(res[:5], 1):
        srows.append(dict(build=key, rank=rank, each_of_4_usd=round(each, 2), weight_lb=round(w, 1), rating_lb=round(r), governed_by=mode, mast=x.mast_pipe.label, sleeve_len_in=x.sleeve_len,
                          arm=f"{x.arm[1]:g} x {x.arm[0]:g}", front=f"{x.front[1]:g} x {x.front[0]:g}", lip_in=x.lip, base=f"{x.base[1]:g} x {x.base[0]:g}", base_fwd_in=x.base_fwd, passing=len(res)))
    if not res:                                           # nothing in the stock sizes searched meets the target: the build stays as defined and is shown as short of it
        NONE_MEET.append(key); continue
    best = res[0][4]
    same = (best.mast, best.sleeve_len, best.arm, best.front, best.lip, best.base, best.base_fwd) == (c.mast, c.sleeve_len, c.arm, c.front, c.lip, c.base, c.base_fwd)
    assert same, f"{key}: toe.BUILDS is no longer the cheapest build that meets {toe.TARGET[key]:,.0f} lb; update it from the search"
search = pd.DataFrame(srows); search.to_csv(TAB / "toe_search.csv", index=False)
print(search.drop(columns=["governed_by"]).to_string(index=False))

# %% [markdown]
# ## Builds, checks, pieces and cost

# %%
brow, crow, prow, krow = [], [], [], []
fe = rd("fea_toe_carriage.csv")
def rated_rows(g):
    """The rows a rating is read from: each reading on its finest mesh; the pad by its patch mean where that was read
    (the peak at a node grows with the mesh), by its peak otherwise."""
    if not len(g):
        return g
    g = g.loc[g.groupby(["model", "where"]).mesh_h_in.idxmin()]
    pk, pt = g[g["where"] == toe.PAD_PEAK_ROW], g[g["where"] == toe.PAD_PATCH_ROW]
    if len(pt) and (not len(pk) or pt.mesh_h_in.iloc[0] <= pk.mesh_h_in.iloc[0]):
        return g[g["where"] != toe.PAD_PEAK_ROW]                # the patch mean was read on the finest mesh there is
    return g[g["where"] != toe.PAD_PATCH_ROW]
for key, c in toe.BUILDS.items():
    r_hand, mode_hand = c.rating(); J = c.J; r, mode = r_hand, mode_hand
    # rated on: the build as modeled and the same models made truer to the build (toe.RATED_CASES); each reading on its finest mesh
    runs = lambda cs_: (((fe.build == c.run_label("carriage", cs_)) & (fe.model == "carriage")) | ((fe.build == c.run_label("mast and base", cs_)) & (fe.model == "mast and base"))) if len(fe) else []
    g = pd.concat([rated_rows(fe[runs(cs_)]).assign(case=cn_) for cs_, cn_ in [("", "as modeled")] + list(toe.RATED_CASES.items())
                   if len(fe) and runs(cs_).any()] or [fe.assign(case="")]) if len(fe) else fe
    r_fe = float(g.first_yield_lb.min()) if len(g) else float("nan")
    if len(g) and r_fe < r:                                  # the solid model reads lower than the hand checks: rate at it
        w = g.loc[g.first_yield_lb.idxmin()]; r, mode = r_fe, f"solid model: {w['where']}" + ("" if w["case"] == "as modeled" else f", {w['case']}")
    derate = {}
    for cs_, nm_ in toe.DERATE_CASES.items():                # where the beam sits badly on the lip: a lower figure beside the rating
        gd = rated_rows(fe[fe.build.isin([c.run_label("carriage", cs_), c.run_label("carriage", f"{cs_} {toe.GROOVE_CASE}")]) & (fe.model == "carriage")]) if len(fe) else fe   # fused joints and the groove weld as built
        derate[cs_] = min(r, float(gd.first_yield_lb.min())) if len(gd) else float("nan")
    each1, lines1, est1 = c.cost(1); each4, lines4, est4 = c.cost(4)
    brow.append(dict(build=key, jack=J["name"], jack_capacity_lb=J["cap_lb"], rating_lb=round(r, -1), governed_by=mode, hand_rating_lb=round(r_hand, -1), hand_governed_by=mode_hand, solid_lowest_lb=r_fe, **{"rating_" + cs_.replace(" ", "_") + "_lb": (round(v, -1) if v == v else v) for cs_, v in derate.items()}, meets_target=r >= toe.TARGET[key], target_lb=toe.TARGET[key], pickup_in=round(c.pickup, 3), toe_low_in=round(c.toe_low, 3),
                     lift_in=round(c.stroke, 2), height_in=round(c.height, 2), e_in=round(c.e, 3), weight_lb=round(c.weight(), 1), jack_lb=J["lb"], slop_deg=round(c.slop_deg, 2),
                     ram_force_greased_lb=round(c.ram_force(r, toe.MU["greased"])), ram_force_dry_lb=round(c.ram_force(r, toe.MU["dry"])), base_len_in=round(c.base_len, 2),
                     each_of_1_usd=round(each1, 2), each_of_4_usd=round(each4, 2), estimated_share_4=round(est4, 2)))
    for ch in c.checks():
        crow.append(dict(build=key, check=ch["mode"], allowable_lb=round(ch["allowable"], -1), how=ch["note"]))
    for i, p in enumerate(c.pieces(), 1):
        prow.append(dict(build=key, item=i, part=p["part"], stock=cost.stock_label(p["stock"]), cut_in=p["length"], qty=p["qty"], weight_lb=p["weight_lb"], what=p["desc"]))
    for n, lines in ((1, lines1), (4, lines4)):
        for ln in lines:
            krow.append(dict(build=key, carriages=n, **ln))
from osj import soil as sl
_dm = json.loads((ROOT / "results/tables/mcilhenny_demand.json").read_text())
SOIL_DEMANDS = {"lift": _dm["free_required_lb"], "turn": _dm["turn_required_lb"], "braced": _dm["braced_required_lb"]}
for b_ in brow:                                           # usable load on the ground (docs/soil.md): code clay and the worst Houston clay, on the best kit pad
    for sk in ("clay", "hou_worst"):
        r_ = [r for r in toe.soil_rows(toe.BUILDS[b_["build"]], SOIL_DEMANDS, rating=b_["rating_lb"]) if r["soil_key"] == sk][0]
        b_[f"usable_{sk}_lb"] = round(r_["usable_best_lb"], -1); b_[f"pad_for_target_{sk}"] = r_[f"pad_for_{'turn' if b_['target_lb'] <= SOIL_DEMANDS['turn'] else 'braced'}"]
builds = pd.DataFrame(brow); builds.to_csv(TAB / "toe_builds.csv", index=False)
checks = pd.DataFrame(crow); checks.to_csv(TAB / "toe_checks.csv", index=False)
pieces = pd.DataFrame(prow); pieces.to_csv(TAB / "toe_pieces.csv", index=False)
costs = pd.DataFrame(krow); costs.to_csv(TAB / "toe_cost.csv", index=False)
print(builds.T.to_string())

# %% [markdown]
# ## Drawing: side view to scale

# %%
def draw(key, c):
    fig, ax = plt.subplots(figsize=(11, 7.2)); J = c.J; tb = c.base[0]; m, s = c.mast_pipe, c.sleeve_pipe
    R = lambda x, z, w, h, fc, **kw: ax.add_patch(Rectangle((x, z), w, h, fc=fc, ec="k", lw=0.9, **kw))
    R(c.x_base0 - 1.5, -tb - 1.5, c.base_len + 3.0, 1.5, "#e6cfa5"); ax.text(c.x_base0 - 1.4, -tb - 0.75, "wood pad", fontsize=8, va="center")
    R(c.x_base0, -tb, c.base_len, tb, "#c9ced6")                                            # base plate
    d0 = c.doubler                                                                          # the mast and the jack stand on the doubler
    if d0:
        R(c.x_base0, 0, c.doubler_len, d0, "#aeb5c0")                                       # doubler
    R(c.x_mast - m.OD / 2, d0, m.OD, c.mast_len, "#d9dde3")                                 # mast
    zs = c.z_seat + toe.SEAT_T + c.arm[1] - c.sleeve_len
    R(c.x_mast - s.OD / 2, zs, s.OD, c.sleeve_len, "#9ecae1", alpha=0.9)                    # sleeve
    if c.collar:                                                                              # a ring around each end of the sleeve
        cw = toe.Pipe(toe.SLEEVE_OF[toe.SLEEVE_OF[c.mast]]).t
        for z_ in (zs, zs + c.sleeve_len - c.collar[0]):
            for sg in (-1, 1):
                R(c.x_mast + (s.OD / 2 if sg > 0 else -s.OD / 2 - cw), z_, cw, c.collar[0], "#4292c6")
    R(-J["base_x"] / 2, d0, J["base_x"], 1.0, "#f4b6a0"); R(-J["base_x"] / 2 + 0.4, d0 + 1.0, J["base_x"] - 0.8, J["hmin"] - 2.2, "#f4b6a0"); R(-0.5, d0 + J["hmin"] - 1.2, 1.0, 1.2, "#e08d73")   # the bottle jack, outline only
    R(c.x_mast - s.OD / 2, c.z_seat, s.OD + (c.x_apron - c.x_mast - s.OD / 2) + 0.0, toe.SEAT_T, "#a1d99b") if False else None
    R(c.x_mast - s.OD / 2, c.z_seat + toe.SEAT_T, c.arm_len, c.arm[1], "#a1d99b", alpha=0.85)   # arms
    R(-1.6, c.z_seat, 3.2, toe.SEAT_T, "#74c476")                                               # seat plate
    zt = c.toe_low - tb
    R(c.x_apron, zt + c.front[0], c.front[0], c.apron_len, "#fdae6b")                           # apron
    R(c.x_apron, zt, c.toe_len, c.front[0], "#fd8d3c")                                          # toe plate
    if c.guides:                                                                                # the guides stand beside the apron's foot (outline: they are on the near and far sides)
        hg_ = math.ceil((c.toe_low + c.stroke + toe.GUIDE_LAP - tb) * 2) / 2; xg_ = toe.guide_x(c)[0]
        ax.add_patch(Rectangle((xg_, 0), toe.GUIDE_ANGLE["leg"], hg_, fill=False, ec="#7a1f1f", lw=1.0, ls="--", zorder=6))
        if c.guides == "wings":
            ax.add_patch(Rectangle((sum(toe.guide_x(c)) / 2 - toe.WING[0] / 2, -tb), toe.WING[0], tb, fill=False, ec="#1f5f5a", lw=1.0, ls="--", zorder=6))
    bx = c.x_apron + c.front[0]; ax.add_patch(Rectangle((bx, zt + c.front[0]), 3.5, 5.5, fill=False, ls=":", ec="0.35", lw=1.0))
    ax.text(bx + 1.75, zt + c.front[0] + 3.2, "beam\n(4x6 on edge)", ha="center", fontsize=8, color="0.3")
    ax.add_patch(FancyArrowPatch((c.x_toe, zt + c.front[0] + 2.2), (c.x_toe, zt + c.front[0] + 0.05), arrowstyle="-|>", mutation_scale=12, color="#c62828", lw=1.6)); ax.text(c.x_toe + 0.15, zt + c.front[0] + 1.6, "P", color="#c62828")
    ax.add_patch(FancyArrowPatch((0, c.z_seat - 1.6), (0, c.z_seat - 0.05), arrowstyle="-|>", mutation_scale=12, color="#c62828", lw=1.6)); ax.text(0.7, c.z_seat - 0.7, "ram", color="#c62828", fontsize=8)
    for z_, sg in ((zs + 0.25, 1), (zs + c.sleeve_len - 0.25, -1)):
        x0 = c.x_mast + sg * (s.OD / 2 + 1.1); ax.add_patch(FancyArrowPatch((x0, z_), (c.x_mast + sg * s.OD / 2, z_), arrowstyle="-|>", mutation_scale=10, color="#c62828", lw=1.3))
    ax.text(c.x_mast - s.OD / 2 - 1.2, zs + c.sleeve_len + 0.3, "side forces\non the mast", color="#c62828", fontsize=8, ha="center")
    parts_ = [p["part"] for p in c.pieces()]; no = lambda nm: parts_.index(nm) + 1           # balloon numbers follow the cut list
    lab = [(f"{no('base plate')} base plate", (c.x_base0 + 0.6, -tb / 2), (c.x_base0 - 3.2, 1.2)), (f"{no('mast')} mast", (c.x_mast, c.mast_len - 0.6), (c.x_mast - 3.6, c.mast_len - 0.2)),
           (f"{no('sleeve')} sleeve", (c.x_mast - s.OD / 2, zs + c.sleeve_len / 2), (c.x_mast - 4.2, zs + c.sleeve_len / 2)), (f"{no('arm')} arms (2)", (c.x_mast + s.OD / 2 + 0.6, c.z_seat + toe.SEAT_T + c.arm[1]), (c.x_mast + 1.0, c.z_seat + c.arm[1] + 2.0)),
           (f"{no('apron')} apron", (c.x_apron + c.front[0], c.z_seat + toe.SEAT_T + c.arm[1] - 0.6), (c.x_apron + 4.6, c.z_seat + toe.SEAT_T + c.arm[1] + 0.4)), (f"{no('toe plate')} toe plate", (c.x_apron + c.toe_len - 0.3, zt), (c.x_apron + c.toe_len + 1.6, -tb - 2.2)),
           (f"{no('seat plate')} seat plate", (1.2, c.z_seat + 0.1), (c.x_apron + 4.6, c.z_seat + 0.6)), ("bottle jack", (J["base_x"] / 2 - 0.5, 2.5), (c.x_apron + 4.6, 2.6))]
    if c.guides:
        hg_ = math.ceil((c.toe_low + c.stroke + toe.GUIDE_LAP - tb) * 2) / 2
        lab.append((f"{no('guide')} guides (2), beside the apron", (toe.guide_x(c)[1] - 0.3, hg_ - 0.4), (c.x_apron + 4.6, hg_ + 1.5)))
    if c.guides == "wings":
        lab.append((f"{no('wing')} wings (2), beside the base plate", (sum(toe.guide_x(c)) / 2 - toe.WING[0] / 2 + 0.3, -tb / 2), (c.x_base0 - 3.2, -tb - 2.4)))
    if c.doubler:
        lab.append((f"{no('doubler')} doubler", (c.x_base0 + 0.6, c.doubler / 2), (c.x_base0 - 3.2, 2.8)))
    if c.collar:
        lab.append((f"{no('sleeve collar')} sleeve collars (2)", (c.x_mast - s.OD / 2 - 0.1, zs + 0.5), (c.x_mast - 5.0, zs - 0.6)))
    for t, xy, xt in lab:
        ax.annotate(t, xy, xytext=xt, fontsize=8.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.annotate("", (0, -tb - 2.6), (c.x_toe, -tb - 2.6), arrowprops=dict(arrowstyle="<->", lw=0.7)); ax.text(c.x_toe / 2, -tb - 2.5, f"e = {c.e:.2f} in", ha="center", va="bottom", fontsize=8)
    ax.plot([0, 0], [-tb - 2.8, c.z_seat], color="0.4", lw=0.5, ls=(0, (8, 2, 1, 2))); ax.plot([c.x_toe] * 2, [-tb - 2.8, zt], color="0.4", lw=0.5, ls=(0, (8, 2, 1, 2)))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(c.x_base0 - 6.5, c.x_base0 + c.base_len + 5.5); ax.set_ylim(-tb - 3.4, c.mast_len + 1.2)
    ax.set_title(f"{key}: side view to scale, jack down. Numbers are the items of the cut list.", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG / f"T05_toe_{key}.png", dpi=130); plt.close(fig)


for key, c in toe.BUILDS.items():
    draw(key, c)

# %% [markdown]
# ## Fabrication sheets and solid model
# One PDF per build in US Letter and A4 (`docs/fab/`), and a STEP assembly made from the same definition (`cad/step/`).

# %%
from osj import fab
from osj.cost import STEEL_LB_IN3
from osj.tools import toe_cad, toe_fab
FAB_DIR, STEP_DIR = ROOT / "docs/fab", ROOT / "cad/step"
frow = []
for key, c in toe.BUILDS.items():
    toe_cad.assembly(c).save(str(STEP_DIR / f"toe_{key}.step"))
    r = dict(build=key, step=f"cad/step/toe_{key}.step", model_steel_lb=round(toe_cad.steel_volume(c) * STEEL_LB_IN3, 1), cut_list_lb=round(c.weight(), 1))
    for size in fab.SIZES:
        r[f"{size}_pages"] = toe_fab.make(c, FAB_DIR / f"{key}_{size}.pdf", size)
    frow.append(r)
fabt = pd.DataFrame(frow); fabt.to_csv(TAB / "toe_fab.csv", index=False); print(fabt.to_string(index=False))
assert (abs(fabt.model_steel_lb - fabt.cut_list_lb) < 0.5).all()

# %% [markdown]
# ## Page

# %%
costq = rd("cost_by_quantity.csv")
L = ["# Toe-jack carriage for a bottle jack", "",
     "Made by `analysis/tools/T05_toe_carriage.py` (`osj/tools/toe.py`). **A screening design: hand checks and coarse solid models only, not built, not tested.** "
     "Read the notice on the [guide](../guide.md) first.", "",
     "A bottle jack is cheap and strong but about 7 in tall, so it cannot get under a beam that has sunk close to the ground. A toe-jack carriage is a welded frame that rides on the jack's ram and "
     "reaches down in front of it to a toe near the ground. The low-gap screw jacks X1 and X2 ([`low_clearance.md`](../low_clearance.md)) need about 5-1/2 in under the beam; the toe goes under much less. "
     "It lifts; it does not hold. Once the beam is up, a crib or a screw jack takes the load and the carriage comes out.", "",
     "## How it works", "",
     "![TJ4 side view](../../results/figs/T05_toe_TJ4.png)", "",
     "The ram pushes straight up on the seat plate. The toe's load is `e` in front of the ram, so the frame wants to turn; the sleeve stops that by pressing sideways on the mast at its two ends. "
     "The ram therefore carries no side load, and the mast and its weld to the base plate carry the moment P x e. The base plate runs forward under the toe, because the load's line is at the toe, not at the jack.", "",
     "## The two builds", "",
     "| | " + " | ".join(builds.build) + " |", "|---|" + "---|" * len(builds)]
row = lambda name, f: L.append(f"| {name} | " + " | ".join(f(r) for r in builds.itertuples()) + " |")
row("what it is for", lambda r: toe.BUILDS[r.build].note)
row("bottle jack (example)", lambda r: r.jack + f", rated {lbf(r.jack_capacity_lb)}")
row("**rating on the toe (first yield)**", lambda r: f"**{lbf(r.rating_lb)}**")
row("governed by", lambda r: r.governed_by)
for cs_, nm_ in toe.DERATE_CASES.items():
    col_ = "rating_" + cs_.replace(" ", "_") + "_lb"
    row(f"de-rated: {nm_}", lambda r, col_=col_: (lbf(getattr(r, col_)) + ("" if getattr(r, col_) >= r.target_lb else " (below the load sized for)")) if getattr(r, col_) == getattr(r, col_) else "not run")
PADWORD = lambda w: {"carriage too weak": "not reached (the carriage)", "none in the kit": "not reached (needs a pad larger than the kit's)"}.get(w, f"reached on {w}")
row("usable on the ground, clay at the code value (best kit pad; [`soil.md`](../soil.md))", lambda r: lbf(r.usable_clay_lb) + "; target: " + PADWORD(r.pad_for_target_clay))
row("usable on the ground, worst Houston clay (best kit pad)", lambda r: lbf(r.usable_hou_worst_lb) + "; target: " + PADWORD(r.pad_for_target_hou_worst))
row("lowest hand check", lambda r: f"{lbf(r.hand_rating_lb)}: {r.hand_governed_by}")
row("lowest first yield in the solid models rated on", lambda r: lbf(r.solid_lowest_lb) if r.solid_lowest_lb == r.solid_lowest_lb else "not run")
row("target it was sized for", lambda r: lbf(r.target_lb) + ("" if r.meets_target else " (**not met**)"))
row("smallest gap the toe goes under", lambda r: fr(r.pickup_in))
row("lift in one setting (the jack's hydraulic stroke, estimated*)", lambda r: inmm(r.lift_in, 1))
row("height overall, jack down", lambda r: inmm(r.height_in, 1))
row("toe load to ram axis, e", lambda r: inmm(r.e_in))
row("carriage and base, without the jack", lambda r: f"{r.weight_lb:.0f} lb ({r.weight_lb * 0.4536:.0f} kg)")
row("force the jack gives at the rating, mast greased / dry", lambda r: f"{lbf(r.ram_force_greased_lb)} / {lbf(r.ram_force_dry_lb)}")
row("play of the sleeve on the mast", lambda r: f"{r.slop_deg:.1f} deg")
row("material, one carriage with its jack", lambda r: usd(r.each_of_1_usd))
row("material each, four carriages", lambda r: f"{usd(r.each_of_4_usd)} ({100 * r.estimated_share_4:.0f} % at estimated prices)")
L += ["", "\\* The maker lists the lowest and highest saddle heights; the split between hydraulic stroke and extension screw is not listed and is taken as "
      f"{100 * toe.STROKE_SHARE:.0f} % stroke. The ram is taken on the center of the jack's base. Measure the jack in hand before cutting.", "",
      "![TJ12 side view](../../results/figs/T05_toe_TJ12.png)", "",
      "## Against the low-gap screw jacks", "",
      "| | gap needed under the beam | rating | lifts or holds | material each | weight |", "|---|---|---|---|---|---|"]
from osj import cutlist as _cl
xcmp = {}
for k in ("X1", "X2"):
    j = dz.BY_KEY[k]; xcmp[k] = dict(gap=j.height, w=_cl.weight(j), usd=float(costq[costq.design == k]["4 jacks: each, $"].iloc[0]) if len(costq) else float("nan"))
    ev = dz.evaluate(j, dz.design_site(j)); op = min(ev, key=lambda q: q["allowable"])
    cq = costq[costq.design == k] if len(costq) else pd.DataFrame()
    L.append(f"| [{k}](../portfolio/{k}.md): {j.title.split(':')[0].lower()} | {fr(j.height)} | {lbf(round(op['allowable'], -1))} | lifts by its screw and holds | "
             + (usd(cq['4 jacks: each, $'].iloc[0]) + " in a batch of 4" if len(cq) and '4 jacks: each, $' in cq else "see its page") + f" | {_cl.weight(j):.0f} lb |")
for r in builds.itertuples():
    L.append(f"| {r.build}: carriage with a {r.jack.split(',')[0]} | {fr(r.pickup_in)} | {lbf(r.rating_lb)} | lifts only; the load goes onto a crib or a screw jack | {usd(r.each_of_4_usd)} in a batch of 4, jack included | {r.weight_lb + r.jack_lb:.0f} lb with the jack |")
b4 = builds.iloc[0]; x1 = xcmp["X1"]
L += ["", f"Reading it: {b4.build} gets under {b4.pickup_in / x1['gap']:.2f} of the gap X1 needs, at {b4.each_of_4_usd / x1['usd']:.1f} times X1's material cost and {(b4.weight_lb + b4.jack_lb) / x1['w']:.0f} times its weight. "
      "It bears on only the first 3 in of the beam's underside, at the beam's edge; X1 and X2 bear on the full width. Use the carriage to raise a sunken beam far enough to get X1, X2 or a crib under it.", "",
      "## Checks", "",
      "Hand formulas at first yield (36 ksi plate, 35 ksi pipe; fillets at 0.30 x 70 ksi on the throat; wet side-grain bearing). The dry-mast row is shown and not rated, "
      "because the mast is greased in use. The rating at the top of the page is the lowest of these rows and of the solid models below.", ""]
for key in builds.build:
    L += [f"### {key}", "", "| check | allowable load on the toe | how |", "|---|---|---|"]
    for r in checks[checks.build == key].sort_values("allowable_lb").itertuples():
        L.append(f"| {r.check} | {lbf(r.allowable_lb)} | {r.how} |")
    L.append("")
if len(fe):
    L += ["### Solid models (case f20)", "",
          "Two linear models of each build: the carriage alone, held sideways where the sleeve's ends bear on the mast and vertically on the seat; and the mast on its base plate on a wood pad, "
          "loaded by the sleeve's two side forces and the jack. Stress read 3 mm clear of welded corners; nominal stress by the hand formula beside it.", "",
          "| build | model | mesh | nodes | where | solid, psi per 1,000 lb on the toe | hand, psi per 1,000 lb | solid / hand | first yield by the solid |", "|---|---|---|---|---|---|---|---|---|"]
    for r in fe.sort_values(["build", "model", "where", "mesh_h_in"]).itertuples():
        L.append(f"| {r.build} | {r.model} | {r.mesh_h_in:g} in | {r.nodes:,} | {r.where} | {r.fe_psi_per_kip:,.0f} | " + (f"{r.hand_psi_per_kip:,.0f} | {r.fe_psi_per_kip / r.hand_psi_per_kip:.2f}" if pd.notna(r.hand_psi_per_kip) else "no hand check | none") + f" | {lbf(round(r.first_yield_lb, -1))} |")
    asb = pd.concat([rated_rows(fe[((fe.build == c_.run_label("carriage")) & (fe.model == "carriage")) | ((fe.build == c_.run_label("mast and base")) & (fe.model == "mast and base"))])
                     for c_ in toe.BUILDS.values()]) if len(fe) else fe
    hi = asb[asb.fe_psi_per_kip > 1.15 * asb.hand_psi_per_kip]
    patch = (asb["where"] == toe.PAD_PATCH_ROW).any()
    L += ["", "How the rating reads this table: each reading on its finest mesh. "
          + (f"The pad is rated on its mean pressure over a {toe.PAD_PATCH:g} in square, the highest such square under the plate; the highest value at a single node is printed beside it and is not used, "
             "because it sits under the plate's edge and grows as the mesh gets finer. " if patch else
             "The pad is read at its highest node; that value sits under the plate's edge and may still grow with the mesh. ")
          + ("Where the ratio is above 1.15 the hand check is not conservative and the solid figure sets the rating: "
             + "; ".join(f"{r.build} {r.where} {r.fe_psi_per_kip / r.hand_psi_per_kip:.1f} at {r.mesh_h_in:g} in" for r in hi.itertuples()) + ". " if len(hi) else "No reading is more than 1.15 times its hand check. ")
          + "The arms' high reading is where each arm meets the sleeve's wall along one line; the pad's is under the jack, where the plate does not spread the load as a rigid plate would. "
          "The pad in this model is bonded to the plate and can pull, which a real pad cannot, so its figure may still be low. The base plate's bending is far below the hand check.", ""]
    nm = builds[~builds.meets_target]
    if len(nm):
        L += ["**" + ", ".join(nm.build) + (" does" if len(nm) == 1 else " do") + " not meet the load sized for** once the solid model's reading is counted. "
              + ("They stay" if len(nm) > 1 else "It stays") + " on the page with what governs, until the part that governs is changed and run again.", ""]
    tr = sorted(k for k in fe.build.unique() if " base " in k)
    ot = sorted(k for k in fe.build.unique() if k not in toe.BUILDS and " base " not in k)
    if ot:
        names = {"toe tip": "the beam on the outer third of the lip", "toe edge": "the beam on one side third of the lip's width", "weld fillet pad contact": "both of the next two at once", "weld fillet": "the mast standing on the base plate unfused and joined only by its fillet weld, modeled as a ring (the weld's line force is read under it and put on the throat)", "sleeve contact": "the sleeve bearing on a length of mast through contact, in place of ideal supports at its ends", "pad contact": "the pad free to part from the base plate (pushes only, friction " + f"{toe.PAD_MU:g}*)"}
        L += ["### Harder cases", "",
              "The same models with the load, the supports or the joints made truer to the build or less kind. Each line is one reading on its finest mesh, beside the same reading as built on that mesh. "
              "Rated on (the rating is the lowest reading over these and the build as modeled): " + "; ".join(f"*{k}*" for k in toe.RATED_CASES) + ". "
              "Printed beside the rating as de-rated figures, for a beam that is not fully seated on the lip: " + "; ".join(f"*{k}*" for k in toe.DERATE_CASES) + ". Anything else in the table is a trial. "
              + "; ".join(f"*{k}*: {v}" for k, v in names.items() if any(o.endswith(k) for o in ot)) + ".", "",
              "| build | case | reading | mesh | psi per 1,000 lb on the toe | as built | ratio | first yield at |", "|---|---|---|---|---|---|---|---|"]
        for k in ot:
            b0 = k.split(" ")[0]; g = rated_rows(fe[fe.build == k]); a0 = fe[fe.build == b0]
            for r in g.itertuples():
                m0 = a0[(a0["where"] == r.where) & (a0.mesh_h_in == r.mesh_h_in)]
                base = f"{m0.fe_psi_per_kip.iloc[0]:,.0f} | {r.fe_psi_per_kip / m0.fe_psi_per_kip.iloc[0]:.2f}" if len(m0) else "not run | -"
                L.append(f"| {b0} | {k[len(b0) + 1:]} | {r.where} | {r.mesh_h_in:g} in | {r.fe_psi_per_kip:,.0f} | {base} | {lbf(round(r.first_yield_lb, -1))} |")
        L += [""]
    # ### Trial builds: other front bars, arms, sleeve lengths and collars, each read at its lowest part per load case
    lab_re = re.compile(r"^(?P<b>\S+)(?: front (?P<front>\S+))?(?: arms (?P<arms>\S+))?(?: sleeve (?P<sl>[\d.]+) in)?(?: collars (?P<col>\S+))?(?: doubler \S+)?(?: (?P<case>.*))?$")
    CASES = {"groove pjp": "straight lift", "groove pjp side 0.3": "with the side push", "toe tip groove pjp": "beam on the tip", "toe edge groove pjp": "beam on the edge",
             "sleeve contact play real": "sleeve's real play", "sleeve contact play real toe tip": "real play, beam on the tip", "sleeve contact play real toe edge": "real play, beam on the edge"}
    def dims(s_):
        a_, b_ = s_.split("x"); return f"{frac(float(a_))} x {frac(float(b_))} in"
    trial = {}
    for k in fe[fe.model == "carriage"].build.unique():
        m_ = lab_re.match(k); d_ = m_.groupdict() if m_ else None
        if not d_ or d_["b"] not in toe.BUILDS:
            continue
        cs_ = d_["case"] or ""; pipes = re.search(r" pipes ([\d.]+)", cs_); cs_ = re.sub(r" pipes [\d.]+", "", cs_)
        if cs_ not in CASES:
            continue
        c0 = toe.BUILDS[d_["b"]]; col0 = f"{c0.collar[0]:g}x{c0.collar[1]:g}" if c0.collar else None
        geo = (d_["b"], d_["front"], d_["arms"], d_["sl"], d_["col"] if d_["col"] != col0 else None)
        trial.setdefault(geo, {}).setdefault(cs_, []).append((k, float(pipes.group(1)) if pipes else None))
    if any(any(g_[1:]) for g_ in trial):
        def cell(runs):
            out = []; uni = [k for k, p_ in runs if p_ is None]
            if uni:
                g_ = fe[(fe.build == uni[0]) & (fe.model == "carriage") & fe.first_yield_lb.notna()]; hs = sorted(g_.mesh_h_in.unique())
                g_ = g_[~g_["where"].str.contains("moving ")]                # the moving means are check rows
                if (g_["where"] == "apron above the stop, side push").any():
                    g_ = g_[g_["where"] != "apron"]                        # with the side push the apron is read on its section above the stop; its highest node sits beside the line stop
                lo = g_[g_.mesh_h_in == hs[0]].sort_values("first_yield_lb").iloc[0]; s_ = f"{lo['where']}, {lbf(round(lo.first_yield_lb, -1))} at {hs[0]:g} in"
                if len(hs) > 1:
                    s_ += f" ({lbf(round(g_[g_.mesh_h_in == hs[1]].first_yield_lb.min(), -1))} at {hs[1]:g} in)"
                out.append(s_)
            pp = sorted(((p_, fe[(fe.build == k) & (fe.model == "carriage")].first_yield_lb.min()) for k, p_ in runs if p_ is not None), reverse=True)
            if pp:
                out.append("pipes alone at " + ", ".join(f"{p_:g} in: {lbf(round(v_, -1))}" for p_, v_ in pp))
            return "; ".join(out) if out else "not run"
        L += ["### Trial builds", "",
              "Other front bars, arms, sleeve lengths and sleeve collars, run in the same carriage model as the harder cases above. **None is adopted: the cut lists, drawings and ratings on this page are the builds as defined.** "
              "Each cell is the lowest part of that run and its first yield on the finest mesh run; in parentheses, the lowest first yield of the same run on the next coarser mesh, which may be at another part. Where the two differ by more than a tenth the run is not settled. "
              "\"Pipes alone\" is the real-play run with only the mast, sleeve and collars meshed finer (the rest at 0.3 in); it reads the mast wall and the collars and is not a rating. "
              "With the side push the apron is read on its section above the stop; its highest single node sits beside the line the stop is modeled as and changes with every mesh, so it is left out of these cells (it stays in the table above). "
              "A part not named in a row is as built.", "",
              "| build | changed | " + " | ".join(CASES.values()) + " |", "|---|" + "---|" * (len(CASES) + 1)]
        for geo in sorted(trial, key=lambda g_: (g_[0], [x or "" for x in g_[1:]])):
            b_, fr_, ar_, sl_, co_ = geo
            what = ", ".join(x for x in [f"front bar {dims(fr_)}" if fr_ else "", f"arms {dims(ar_)}" if ar_ else "", f"sleeve {float(sl_):g} in" if sl_ else "", f"collars {co_.split('x')[0]} in long, {co_.split('x')[1]} in wall" if co_ else ""] if x) or "as built"
            L.append(f"| {b_} | {what} | " + " | ".join(cell(trial[geo][cs_]) if cs_ in trial[geo] else "not run" for cs_ in CASES) + " |")
        L += ["", "Method: solid FE (case f20, `analysis/03_solid_fea.py`), quadratic tetrahedra, meshes as listed; every reading of every run is in the harder-cases table above and in `results/tables/fea_toe_carriage.csv`. "
              "What the rows show, read from them: thicker arms take the arms off the bottom of TJ12's list and change nothing on TJ4, whose arms are not its lowest part; "
              "a thicker front bar lifts the toe-to-apron groove weld on both; a longer sleeve lowers the mast wall's stress under the sleeve's real play; longer or thicker collars do not. "
              "Where a zone's highest node is in doubt, the solid case also writes its mean over a patch of stated size (`results/tables/fea_toe_carriage.csv`, rows named \"moving ... mean\"); those are check rows and no cell here uses them.", ""]
    if tr:
        fcw = None
        L += ["### Trial base plates", "",
              "The same mast-and-base model with other base bars (thickness x width + how far the plate runs beyond the toe, inches). Tried, not adopted: nothing else on this page uses them yet.", "",
              "| build | base bar | finest mesh | pad, psi per 1,000 lb on the toe | read as | load at which the wet pad reaches its allowable | load sized for |", "|---|---|---|---|---|---|---|"]
        for k in [b for b in toe.BUILDS] + tr:
            g = rated_rows(fe[(fe.build == k) & (fe.model == "mast and base")]); g = g[g["where"].str.startswith("pad")]
            if not len(g):
                continue
            r = g.iloc[0]; base = k.split(" base ")[1] if " base " in k else "as built, " + "x".join(f"{v:g}" for v in toe.BUILDS[k].base) + f"+{toe.BUILDS[k].base_fwd:g}"
            L.append(f"| {k.split(' ')[0]} | {base} | {r.mesh_h_in:g} in | {r.fe_psi_per_kip:,.0f} | {'mean over a square' if r['where'] == toe.PAD_PATCH_ROW else 'highest node'} | {lbf(round(r.first_yield_lb, -1))} | {lbf(toe.TARGET[k.split(' ')[0]])} |")
        L += [""]
        hard = " weld fillet pad contact"
        hk = sorted({b for b in fe.build.unique() if b.endswith(hard) and fe[(fe.build == b) & (fe.model == "mast and base")].shape[0]})
        if hk:
            L += ["### The same plates under the harder case", "",
                  "Mast joined only by its fillet weld and pad free to part from the plate, the case the builds are rated on. First yield of each reading on the finest mesh run; the pad is read as its mean over a square. "
                  "Method: solid FE, contact under the plate, one mesh each for the trial plates.", "",
                  "| build | base bar | finest mesh | mast | mast weld, on the throat | base plate | pad | lowest | load sized for |", "|---|---|---|---|---|---|---|---|---|"]
            hrow = []
            for k in hk:
                key = k.split(" ")[0]; g = fe[(fe.build == k) & (fe.model == "mast and base")]; g = g[g.mesh_h_in == g.mesh_h_in.min()].set_index("where").first_yield_lb
                base = k.replace(hard, "").split(" base ")[1] if " base " in k else "as built, " + "x".join(f"{v:g}" for v in toe.BUILDS[key].base) + f"+{toe.BUILDS[key].base_fwd:g}"
                if " doubler " in k:                                 # a doubler on the as-built plate under the mast and jack; "edge": joined only by its perimeter weld
                    dd = k.replace(hard, "").split(" doubler ")[1].split(" ")
                    base += f", {dd[0]} in doubler" + (" welded at its edges only" if "edge" in dd[1:] else " (fused to the plate)")
                vals = [g.get("mast"), g.get("mast weld, on the throat"), g.get("base plate"), g.get("pad under the plate, mean over 1 in square")]
                low = min(v for v in vals if v == v and v is not None)
                hrow.append(dict(build=key, base=base, mesh_h_in=fe[(fe.build == k) & (fe.model == "mast and base")].mesh_h_in.min(), mast_lb=vals[0], weld_lb=vals[1], plate_lb=vals[2], pad_lb=vals[3], lowest_lb=low, target_lb=toe.TARGET[key], meets=low >= toe.TARGET[key]))
                L.append(f"| {key} | {base} | {inmm(hrow[-1]['mesh_h_in'])} | " + " | ".join(lbf(v) for v in vals) + f" | **{lbf(low)}**{'' if low >= toe.TARGET[key] else ' (below)'} | {lbf(toe.TARGET[key])} |")
            pd.DataFrame(hrow).to_csv(TAB / "toe_trial_bases.csv", index=False)
            ok = [r for r in hrow if r["meets"]]
            L += ["", ("Plates that reach the load sized for: " + "; ".join(f"{r['build']} on {r['base']} ({lbf(r['lowest_lb'])})" for r in ok) + ". ") if ok else "No trial plate reaches the load sized for. ",
                  "Adopted: " + (", ".join(f"{k} carries a {c_.doubler:g} in doubler" for k, c_ in toe.BUILDS.items() if c_.doubler) or "none") + "; no thicker or wider base plate is adopted. "
                  "A doubler is adopted only after three meshes; rows on fewer meshes are trials.", ""]
stab = pd.DataFrame([r for c in toe.BUILDS.values() for r in c.stability()]); stab.to_csv(TAB / "toe_stability.csv", index=False)
fl = stab[stab.toe == "full lift"]; lowest = stab.loc[stab.limit_share.idxmin()]
L += ["## Tipping and sliding", "",
      "Hand check, the carriage as a rigid body on its base plate: the side force on the toe, as a share of the lifted load, at which the load's line of action leaves the base plate. "
      "The lever is the distance from the load to the base plate's edge; the height is the toe's top above the ground. The same share is the slope of the ground or of the beam's underside that produces it. "
      f"Wood on steel is taken at a friction of {toe.MU_WOOD['low']:g}, the low end of the published range of {toe.MU_WOOD['low']:g} to {toe.MU_WOOD['high']:g} and its value for wet wood [FRIC-WOOD-METAL], "
      "so where tipping needs more than that share the toe or the base slides first. The carriage's own weight is left out.", "",
      "| build | toe | beam on the lip | direction | lever | toe's height | tips at this share of the load | first to go | limit as a slope |", "|---|---|---|---|---|---|---|---|---|"]
for r in stab.itertuples():
    L.append(f"| {r.build} | {r.toe} | {r.beam} | {r.direction} | {r.lever_in:g} in | {(format(r.toe_height_in, 'g') + ' in') if r.toe_height_in == r.toe_height_in else 'any'} | {r.tip_share:.2f} | {r.first if isinstance(getattr(r, 'first', None), str) else ('slides at ' + format(toe.PAD_MU, 'g') if r.slides_first else 'tips')} | {r.limit_lean_deg:g} deg |")
L += ["", f"Lowest: {lowest.build}, {lowest.toe}, the beam {lowest.beam}, {lowest.direction}: {lowest.limit_share:.2f} of the load, a slope of {lowest.limit_lean_deg:g} deg. "
      f"Fully seated, the carriage slides before it tips in every case of tipping, at {toe.MU_WOOD['low']:g} of the load ({stab[stab.beam == 'fully seated'].limit_lean_deg.max():g} deg). "
      "Seat the beam across the full width of the lip, keep the base plate level on its pad, and stop if the beam starts to walk sideways. "
      "The mast and sleeve are round, so nothing but friction stops the carriage swinging about the mast: with the ram's seat greased as well as the sleeve, "
      f"a side force of {stab[stab.direction.str.contains('ram seat greased')].tip_share.min():.2f} of the load turns it. Grease the mast, never the ram's seat; "
      "three ways to take this case away are sized below; none is in the build yet. "
      "Not in this check: the pad and the ground giving way under one edge, the carriage tilting in the sleeve's play, and the base plate bending; no solid model has pushed the carriage sideways yet.", ""]
sw = pd.DataFrame([r for c in toe.BUILDS.values() for r in toe.swing_stops(c)]); sw.to_csv(TAB / "toe_swing_stops.csv", index=False)
L += ["## Stopping the swing", "",
      f"Hand sizing of three stops, for a side force on the toe of {toe.STOP_SHARE:g} of the rating with sleeve and ram seat both greased, "
      "so friction helps least. The stop takes the turning moment left after friction, as a force at its distance from the mast's axis. "
      "Guides: each angle is a cantilever off the base plate, pushed by the apron's edge near its top at full lift; its stress is that moment over the angle's section modulus, "
      f"and its {fr(toe.GUIDE_WELD)} fillet is checked as a line group around the angle's foot against the allowable of [AISC360] J2.4. "
      "Back key: the bar as a beam between the base plate and the cap, pushed at mid-height. Square mast: the force is the moment over the tube's half-diagonal reach; no stress is worked out. "
      f"Wet wood slides on the lip at {toe.MU_WOOD['low']:g} of the load, below what the stops are sized for; dry wood can hold up to {toe.MU_WOOD['high']:g}, and the last column is the side force at which each stop itself reaches first yield. "
      "No other part of the carriage has been checked for side force. The guides' stress is the solid model's reading (case f23, below); the key and the square mast are hand figures.", "",
      "| build | stop | what it is | moment to take | force on the stop | at | stress, share of first yield | weld, share of allowable | added steel | it needs | it costs | stop yields at this side share |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in sw.itertuples():
    sy = f"{r.share_of_yield:.2f}" if r.share_of_yield == r.share_of_yield else "not worked out"; wd = f"{r.weld_share:.2f}" if r.weld_share == r.weld_share else "not worked out"
    add = f"{r.added_lb:.1f} lb, {usd(r.added_usd)}" if r.added_usd == r.added_usd else "tube in place of pipe, not priced"
    L.append(f"| {r.build} | {r.option} | {r.what} | {r.torque_in_lb:,.0f} in-lb ({r.torque_in_lb * 0.112985:,.0f} N m) | {lbf(r.stop_force_lb)} | {inmm(r.lever_in)} from the mast's axis | {sy} | {wd} | {add} | {r.needs} | {r.costs} | {(format(r.yields_at_share, '.2f')) if r.yields_at_share == r.yields_at_share else 'not worked out'} |")
g = sw[sw.option == "guides"]
A0_ = f"{toe.GUIDE_ANGLE['leg']:g} x {toe.GUIDE_ANGLE['leg']:g} x {toe.GUIDE_ANGLE['t']:g}"
_gh = pd.read_csv(RT / "fea_toe_guides.csv") if (RT / "fea_toe_guides.csv").exists() else pd.DataFrame()
_gh = _gh[(_gh["where"] == "guide near its foot") & (_gh.angle == A0_)].hand_psi_per_kip.dropna() if len(_gh) else _gh
guide_vs_hand = f", {toe.GUIDE_SOLID[(toe.GUIDE_ANGLE['leg'], toe.GUIDE_ANGLE['t'])] / _gh.min():.1f} times the hand figure" if len(_gh) else ""
g14 = max(toe.GUIDE_SOLID[(2.0, 0.25)] * r.stop_force_lb / 1000.0 / toe.FY for r in g.itertuples())
L += ["", f"The guides are the lightest and leave every checked part as it is: {g.added_lb.max():.1f} lb of angle, the weld at most {g.weld_share.max():.2f} of its allowable. "
      f"**The angle as sized ({toe.GUIDE_ANGLE['label']}) reads up to {g.share_of_yield.max():.2f} of first yield at the sizing force in the solid model{guide_vs_hand}.** "
      f"A 2 x 2 x 1/4 angle, the first size, reads up to {g14:.2f} and was dropped: it would bend before it stopped a push of {toe.STOP_SHARE:g} of the rating. "
      f"A 2 x 2 x 3/8 angle, the size until 2026-12-26, reads up to {max(toe.GUIDE_SOLID[(2.0, 0.375)] * r.stop_force_lb / 1000.0 / toe.FY for r in g.itertuples()):.2f} itself, but the root weld of the wing under it read over its allowable on its hardest inch at every wing length run (\"Root of a wing\" below); the wider angle spreads the push along the root. "
      "The guide is not in the lifting load path: it only limits how far the carriage can swing. "
      "They need room beside the apron, which a base plate as wide as the apron does not have; three ways to give it are compared below. "
      "The back key works at a short lever, so it is three times the steel and does nothing until the sleeve has turned through the lugs' clearance. "
      "A square mast stops the swing by its shape and gives up the solid models run so far.", ""]
gm = pd.DataFrame([r for c_ in toe.BUILDS.values() for r in toe.guide_mounts(c_)]); gm.to_csv(TAB / "toe_guide_mounts.csv", index=False)
L += ["### Mounting the guides", "",
      "The guides as sized above, two pieces of " + toe.GUIDE_ANGLE["label"] + ", fixed three ways to a base plate as wide as the apron. Hand checks only, at a side force of "
      f"{toe.STOP_SHARE:g} of the rating with the sleeve and ram seat greased. The share columns are the stress over first yield (guide, plate) or over the weld's allowable; "
      "the stop's limit is the side force at which the weaker of the two reaches it. Added cost is whole sticks bought, against the build without guides. "
      "Tipping is the side force, as a share of the load, at which the carriage tips sideways at full lift with the beam fully seated (lever: half the footprint at the toe, over the toe's height).", "",
      "| build | mount | what it is | guide, hand | guide, solid screening | joint | stop holds to side share | added weight | added cost, 1 / each of 4 | footprint at the toe | sideways tipping at full lift (now) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in gm.itertuples():
    L.append(f"| {r.build} | {r.mount} | {r.how}; {r.note} | {r.guide_share:.2f} | {r.guide_share_solid:.2f} | {r.joint_share:.2f}: {r.joint} | {r.yields_at_share:.2f} | {r.added_lb:.1f} lb | {usd(r.added_usd_1)} / {usd(r.added_usd_4)} | {inmm(r.footprint_in)} | {r.tip_share_full_lift:.2f} ({r.tip_share_now:.2f}) |")
best = gm[gm.mount == "wings"]
L += ["", f"Edge welds are the cheapest and fail first: the fillets on a {toe.BUILDS['TJ4'].base[0]:g} in edge reach their allowable at {gm[gm.mount == 'edge welds'].joint_share.min():.2f} to {gm[gm.mount == 'edge welds'].joint_share.max():.2f} of it at the sizing force. "
      f"The wide plate and the wings hold the same (the guide's own foot weld governs both), and both widen the footprint; the wide plate adds {gm[gm.mount == 'wide plate'].added_lb.min():.0f} to {gm[gm.mount == 'wide plate'].added_lb.max():.0f} lb, "
      f"the wings {best.added_lb.min():.0f} lb. Both builds use the wings.", ""]
GS = pd.read_csv(RT / "fea_toe_guides.csv") if (RT / "fea_toe_guides.csv").exists() else pd.DataFrame()
L += ["### Solid check of a guide", "",
      "Solid case f23 (`analysis/03_solid_fea.py`): one angle with its rolled fillet standing on its wing, the apron's edge pushing on the inside of one leg over the top "
      f"{toe.GUIDE_LAP:g} in, as at full lift, at the leg's middle or at its heel. Linear, quadratic tetrahedra; read 3 mm clear of the foot. The hand figure is the push times its height over the angle's section modulus. "
      "The solid reads higher because the push is on one leg, off the angle's shear center: the leg bends across its width and the angle twists, and the stress follows the leg's thickness, not its length.", "",
      "| angle | build | pushed at | reading near the foot, per 1,000 lb of push, by mesh | share of first yield at the sizing force (finest mesh) |", "|---|---|---|---|---|"]
if len(GS):
    gs_ = GS[(GS["where"] == "guide near its foot") & (GS.fillet_in == 0.25)]
    for (ang_, b_, at_), d_ in gs_.groupby(["angle", "build", "push_at"]):
        d_ = d_.sort_values("mesh_h_in", ascending=False)
        L.append(f"| {ang_} | {b_} | {at_} | " + ", ".join(f"{v:,.0f} psi at {m:g} in" for m, v in zip(d_.mesh_h_in, d_.fe_psi_per_kip)) + f" | {d_.share_of_yield_at_stop.iloc[-1]:.2f} |")
L += ["", "Method: solid FE, CalculiX, meshes as listed (nodes in `results/tables/fea_toe_guides.csv`); compared with the hand figure above. "
      "The page's figure for each angle (`toe.GUIDE_SOLID`) is the highest reading at its two finest meshes, both builds, either push: "
      + ", ".join(f"{lg:g} x {lg:g} x {frac(tk_)}: {v:,.0f} psi ({v * 0.006895:.0f} MPa)" for (lg, tk_), v in toe.GUIDE_SOLID.items()) + ". "
      "The same guides were also modeled in a second program; see `solidworks/comparison/README.md`.", ""]
# ### Root of a wing: its groove weld read by the inch
RTF = RT / "fea_toe_guides_root.csv"
if RTF.exists():
    rt = pd.read_csv(RTF); SL = "share of the weld's allowable at the stop force, sliding inch"; FX = "share of the weld's allowable at the stop force, hardest inch"
    L += ["### Root of a wing", "",
          "The same case with the wing's root modeled as its groove weld (bevels and cover fillets only, as the builder's welder makes it), and the force through the root read inch by inch. "
          "Two readings of the hardest inch are printed. *Fixed inches* cuts the root into 1 in bands from one end; *moving inch* slides the same 1 in window along the root in 0.1 in steps and takes the highest. "
          "The fixed bands split a peak that falls on a band's edge, which happens for wings an odd number of inches long, so they read low there; the moving inch is the figure to use. "
          "Shares are of the weld's allowable at the sizing force on the guide.", "",
          "| build | wing | guide angle | pushed at | fixed inches, share by mesh | moving inch, share | moving inch centered at |", "|---|---|---|---|---|---|---|"]
    A0 = f"{toe.GUIDE_ANGLE['leg']:g} x {toe.GUIDE_ANGLE['leg']:g} x {toe.GUIDE_ANGLE['t']:g}"; rt["angle"] = rt["angle"].fillna(A0)
    aname = lambda a_: " x ".join(frac(float(v)) for v in a_.split(" x ")) + " in" + (" (as defined)" if a_ == A0 else "")
    wlen = lambda b_: float(b_.split(" wing ")[1].split("x")[0]) if " wing " in b_ else toe.WING[0]
    for (b_, an_, at_), d_ in sorted(rt.groupby(["build", "angle", "push_at"]), key=lambda kv: (kv[0][0].split(" ")[0], wlen(kv[0][0]), kv[0][1] != A0, kv[0][1], kv[0][2])):
        k_ = b_.split(" ")[0]; wl = b_.split(" wing ")[1] if " wing " in b_ else f"{toe.WING[0]:g}x{toe.WING[1]:g}"
        d_ = d_.sort_values("mesh_h_in", ascending=False); s_ = d_[d_[SL].notna()] if SL in d_ else d_.iloc[:0]
        L.append(f"| {k_} | {wl.split('x')[0]} in" + (" (as defined)" if " wing " not in b_ else "") + f" | {aname(an_)} | {at_} | " + ", ".join(f"{v:.2f} at {m:g} in" for m, v in zip(d_.mesh_h_in, d_[FX]))
                 + " | " + (f"{s_[SL].iloc[-1]:.2f} at {s_.mesh_h_in.iloc[-1]:g} in | {s_['sliding inch at x, in'].iloc[-1]:+.1f} in from the wing's middle" if len(s_) else "not read | -") + " |")
    if SL in rt and rt[SL].notna().any():
        hl = rt[(rt.push_at == "heel") & rt[SL].notna()]; hl = hl.loc[hl.groupby(["build", "angle"]).mesh_h_in.idxmin()]; under = hl[hl[SL] <= 1.0]
        over = hl[hl[SL] > 1.0]
        L += ["", "Method: solid FE (case f23 with its root option), linear, quadratic tetrahedra, meshes as listed; nodal forces through the root summed per inch and put on the weld's throat with their moment about the root's middle "
              "(`results/tables/fea_toe_guides_root.csv`; the force through the root is printed there and sums to the push). The even hand figure is in the same table. "
              + (("**With the push at the heel the moving inch is over the weld's allowable on: " + "; ".join(f"{b_.split(' ')[0]} " + (f"with a {wlen(b_):g} in wing" if ' wing ' in b_ else 'as defined') + ("" if a_ == A0 else f" and {aname(a_)} guides") + f" ({v_:.2f})" for b_, a_, v_ in sorted(zip(over.build, over.angle, over[SL]), key=lambda t_: (t_[0].split(' ')[0], wlen(t_[0]), t_[1]))) + ".** ") if len(over) else "No build is over the weld's allowable on the moving inch. ")
              + (("Under it: " + "; ".join(f"{b_.split(' ')[0]} " + (f"with a {wlen(b_):g} in wing" if ' wing ' in b_ else 'as defined') + ("" if a_ == A0 else f" and {aname(a_)} guides") + f" ({v_:.2f})" for b_, a_, v_ in sorted(zip(under.build, under.angle, under[SL]), key=lambda t_: (t_[0].split(' ')[0], wlen(t_[0]), t_[1]))) + ". ") if len(under) else "")
              + "A longer wing lowers the reading by less with each added inch, because the push enters the root over a short length near the guide. A guide angle with longer legs spreads the push over more of the root and lowers it further; such an angle is a trial: its own stress is in the solid check of a guide above, and its fit beside the apron has not been checked. The moving inch has been read on one mesh only; the fixed inches rise a few hundredths with each finer mesh. "
              "The guide is not in the lifting load path, so none of this changes a rating. The rows of the first guide design (2 x 2 x 3/8 in angles, 5 in wings) are kept above; the builds as defined read under the allowable.", ""]
L += ["## Why these sizes", "",
      "From a search over stock sizes: mast pipe 2, 2-1/2 or 3 in; sleeve 6, 8 or 10 in; arms 3 x 3/8, 4 x 3/8 or 4 x 1/2; front bar 4 or 6 in wide, 1/2 or 3/4 thick; lip 1-1/2 to 3 in; base bar 6 or 8 in wide, 3/8 to 3/4 thick, "
      "running 0 to 6 in beyond the toe. Kept: every combination that rates at least the target and whose dry sleeve does not lock on the mast. Cheapest first:", "",
      "| build | rank | each of 4 | weight | rating | governed by | mast | sleeve | arms | front bar | lip | base bar | base beyond the toe |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in search.itertuples():
    L.append(f"| {r.build} | {r.rank} of {r.passing} | {usd(r.each_of_4_usd)} | {r.weight_lb:.0f} lb | {lbf(r.rating_lb)} | {r.governed_by} | {r.mast} | {r.sleeve_len_in:g} in | {r.arm} | {r.front} | {r.lip_in:g} in | {r.base} | {r.base_fwd_in:g} in |")
L += ["", "What the search showed:", "",
      *([f"- **No size searched brings {', '.join(NONE_MEET)} to its target with welds a small welder can make.** The toe-to-apron groove, counted only to its bevels and cover fillets, "
         f"holds {', '.join(lbf(min(x['allowable'] for x in toe.BUILDS[k_].checks() if x['mode'].startswith('toe to apron'))) for k_ in NONE_MEET)}. The build is kept as defined and shown short of its target."]
        if NONE_MEET else []),
      "- **The wood sets the toe.** Wet side-grain bearing is low, so the lip has to be as long as a 4x beam allows (3 in) and 6 in wide; a short lip keeps the steel small and cannot carry the load.",
      "- **A long lip needs a 3/4 in front bar.** With a 1/2 in apron and toe, bending through the plate's thickness limits both below the targets.",
      "- **The toe-to-apron joint needs a groove weld.** Two plain fillets carry about a third of what the apron can. The foot of the apron is beveled from both faces and filled in passes, "
      "and rated as a partial-penetration groove, so a small welder that cannot burn through the middle still makes it.",
      "- **The mast's weld governs before the mast.** A fillet as large as the pipe's wall, all around, on a 2-1/2 or 3 in pipe; a 2 in mast is too small for either build.",
      "- **The base plate is thick.** The load's line is at the toe, so the pad pushes up on the plate in front of the jack; a 1/2 in plate yields there.", "",
      "## Cut list", ""]
for key in builds.build:
    L += [f"### {key}", "", "| # | part | stock | cut | qty | weight | what it is |", "|---|---|---|---|---|---|---|"]
    for r in pieces[pieces.build == key].itertuples():
        L.append(f"| {r.item} | {r.part} | {r.stock} | {fr(r.cut_in)} | {r.qty} | {r.weight_lb:.1f} lb | {r.what} |")
    L += ["", "| to buy | for 1 | cost | for 4 | cost | price | source |", "|---|---|---|---|---|---|---|"]
    k1 = costs[(costs.build == key) & (costs.carriages == 1)]; k4 = costs[(costs.build == key) & (costs.carriages == 4)]
    for a, b in zip(k1.itertuples(), k4.itertuples()):
        L.append(f"| {a.item} | {a.buy} | {usd(a.cost)} | {b.buy} | {usd(b.cost)} | {a.status} | [{a.source}] |")
    L.append("")
L += ["Steel from a Houston steel yard that sells cut lengths over the counter ([SSLP] in [`bibliography.md`](../bibliography.md)); 3/4 in flat bar and 3-1/2 in pipe are priced by weight (estimate) until a listing is read. "
      "The bottle jacks are Harbor Freight store items ([HF-BJ4], [HF-BJ12]).", "",
      "### Fabrication sheets and solid model", "",
      "| build | sheets to print | solid model | steel in the model | steel in the cut list |", "|---|---|---|---|---|",
      *[f"| {r.build} | [US Letter](../fab/{r.build}_letter.pdf), [A4](../fab/{r.build}_a4.pdf) ({r.letter_pages} sheets: arrangement, cut list, build steps) | [`{r.step}`](../../{r.step}) | {lbf(r.model_steel_lb)} | {lbf(r.cut_list_lb)} |"
        for r in fabt.itertuples()], "",
      "The sheets and the STEP assembly are made from the same definition as this page (`osj/tools/toe_cad.py`, `osj/tools/toe_fab.py`); the model's weight against the cut list's is the check that they agree. "
      "The jack in the model is an outline, not the maker's geometry.", "",
      "## Build steps", "",
      toe.weld_note(), "",
      *toe.build_steps(), "",
      "## Use steps", "",
      f"1. Lay the pad on level ground, its front edge under the beam: two 2x8 side by side, {toe.GROUND_PAD.length:g} in long, along the base plate, on firm ground; "
      "on clay, and on soft ground of any kind, the site kit's pad B or pad C ([`site_kit.md`](../site_kit.md)), chosen from the carriage's table on [`soil.md`](../soil.md) for the load and the soil. "
      f"On the worst Houston clay that is pad C for a lift up to {lbf(builds.usable_hou_worst_lb.max())} and a shared lift (more jacks) beyond it.",
      "2. Set the base plate on the pad with the toe under the beam as far as it will go, the frame square to the beam, between joists. Grease the mast.",
      "3. Pump until the toe takes load. Check that the base plate sits flat, the mast is plumb and the toe is fully under the beam's edge.",
      "4. Lift in short strokes. Follow the beam up with a crib or packers beside the jack, never more than 1/2 in behind.",
      "5. Stop before the end of the jack's stroke. Set the crib or a screw jack to carry the load, lower the bottle jack, and take the carriage out.",
      "6. Never leave load on it, never work under a beam it alone holds, and never use the jack's extension screw to gain height under the seat plate.", "",
      "## What is not done", "",
      "- Not built and not tested. The solid models are linear, coarse, and treat every weld as full strength.",
      "- The sleeve's edges bearing on the mast (a line contact), the sleeve's play, and the jack's own base, ram and seals under any side load the play allows.",
      "- The beam: lifted on 3 in of its edge it can split or roll; that check is not made.",
      "- Sideways stability across the base plate, and use on a slope.",
      "- The jack's real dimensions: the ram's place on the base and the stroke are assumed, and the 12 ton jack's regular price was not read (a member coupon price was).",
      "- The guides are new on 2026-12-26 (3 x 3 x 3/8 in angles on 9 in wings, set behind the apron's front face). The fillet around the wider foot is checked by hand only; the guide's long leg now runs beside the arms at the same clearance as beside the apron, and the arms' edges against it are not checked; no carriage has been built with them.",
      "- TJ4's rating is held while the mast wall's reading under the sleeve's real play is looked at: on a trial build its highest node keeps rising with a finer mesh while the mean over a 1/2 in patch around it eases. Rereads of the kept results are not back.",
      "- The trial builds (front bar, arms, sleeve length, collars) are on two meshes at most and none is adopted.",
      "- A version with no welds was screened by hand and is a different tool: it needs a square mast, a sleeve built of two cheek plates with cross bolts in place of the pipe, and a rolled angle for the toe. None of the solid models here apply to it; it is not a build."]
from osj.units import dual
(DOC / "toe_carriage.md").write_text(dual("\n".join(L) + "\n")); print("wrote docs/tools/toe_carriage.md")
