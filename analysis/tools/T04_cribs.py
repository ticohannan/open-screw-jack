# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T04 - Cribs as built, the seat under a jack on a crib, and the bearing plate under a timber post
# Run from the repo root:  `python analysis/tools/T04_cribs.py`   (after 03, 19 and 20 for the solid-model tables)
# Writes `docs/tools/cribs.md`, `results/tools/crib_builds.csv`, `results/tools/crib_checks.csv`, `results/figs/T04_crib.png`.
#
# Calculated, not tested. The crib pieces and layout are defined in `osj/kit.py` (`docs/site_kit.md`); the plates and the
# hand checks in `osj/tools/cribs.py`; the solid-model results are those of cases f15 and f17 (`docs/solid_cases.md`).

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from osj import kit, cost
from osj.tools.fmt import lb as lbf, din
from osj.tools import cribs as cb
TAB, DOC, FIG, RT = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs", ROOT / "results/tables"
TAB.mkdir(parents=True, exist_ok=True); DOC.mkdir(parents=True, exist_ok=True)
MM = 25.4
usd = lambda v: f"${v:,.2f}"
inmm = lambda x: f"{x:g} in ({x * MM:.0f} mm)"
rd = lambda n: pd.read_csv(RT / n) if (RT / n).exists() else pd.DataFrame()
LAYERS = {"short": (4, 8), "long": (8, 12)}            # builds listed: 4x4 layers above the base boards

# %% [markdown]
# ## Builds: pieces, sticks to buy, cost

# %%
brow = []
for k, cr in kit.CRIBS.items():
    top = cb.needs_top_layer(cr)
    for n in LAYERS[k]:
        cut = cb.pieces(cr, n, top)
        buy, total = cb.lumber_cost(cut)
        h = cr.height(n + (1 if top else 0))
        brow.append(dict(crib=cr.name, layers=n, solid_top_layer=top, height_in=h,
                         cut="; ".join(f"{c} x {nom} at {L:g} in" for c, nom, L, _ in cut),
                         buy="; ".join(f"{b[1]} x {b[0]} {b[2] / 12:g} ft at {usd(b[3])} [{b[4]}]" if b[1] else f"{b[0]}: not priced" for b in buy),
                         priced_usd=round(total, 2), hardest_share=round(cb.hardest_crossing_share(cr, n, top), 3),
                         allowable_lb=round(cr.capacity / 4 / cb.hardest_crossing_share(cr, n, top)),
                         tip_share=round(cb.side_share_to_tip(cr, n, top), 3)))
builds = pd.DataFrame(brow)
_cp = pd.read_csv(ROOT / "results/tables/fea_crib_push.csv") if (ROOT / "results/tables/fea_crib_push.csv").exists() else pd.DataFrame()
_ck = pd.read_csv(ROOT / "results/tables/fea_crib_push_checks.csv") if (ROOT / "results/tables/fea_crib_push_checks.csv").exists() else None
_pr = cb.push_readings(ROOT / "results/tables", _cp, _ck)
_sr = [cb.side_ratio(_pr, r.crib, r.layers) for r in builds.itertuples()]
builds["side_hand_share"] = [round(min(r.tip_share, cb.MU_WOOD), 3) for r in builds.itertuples()]      # hand: tips or slides, whichever is less
builds["side_ratio"] = [round(a, 3) for a, _ in _sr]; builds["side_ratio_from"] = [b for _, b in _sr]
builds["side_solid_share"] = (builds.side_hand_share * builds.side_ratio).round(3)                      # from the solid pushes (at their load, elastic wood)
_bp = pd.read_csv(TAB / "crib_block_push.csv") if (TAB / "crib_block_push.csv").exists() else pd.DataFrame()   # written by T14_crib_blocks.py
_al = _bp[_bp.strips == cb.BLOCK_AT_ALLOWED].set_index(["crib", "layers"]).peak_share if len(_bp) else pd.Series(dtype=float)
builds["side_block_share"] = [float(_al.get((r.crib, r.layers), float("nan"))) for r in builds.itertuples()]   # the rigid-piece model with crushing strips under the build's allowed load
builds["side_share"] = builds[["side_solid_share", "side_block_share"]].min(axis=1).round(3)             # the rated side force / load: the lower of the two
builds.to_csv(TAB / "crib_builds.csv", index=False)
print(builds.to_string(index=False))

# %% [markdown]
# ## Checks against the solid models

# %%
ct, cp, wb = rd("fea_crib_tower.csv"), rd("fea_crib_push.csv"), rd("fea_wood_bearing.csv")
crow = []
if len(ct):
    for (c, n), g in ct.groupby(["crib", "layers"], sort=False):
        r = g.sort_values("mesh_h_in").iloc[0]
        if pd.notna(r.get("fe_hardest_share")):
            crow.append(dict(check="hardest crossing, share of the load", case=f"{c}, {n} layers", hand=r.hand_hardest_share, solid=r.fe_hardest_share,
                             solid_over_hand=round(r.fe_hardest_share / r.hand_hardest_share, 3), note=f"mesh {r.mesh_h_in:g} in"))
pr = cb.push_readings(ROOT / "results/tables", cp, _ck)
pr.to_csv(TAB / "crib_push_readings.csv", index=False)
for r in pr.itertuples():
    hand = min(r.hand_tip_share, r.hand_slide_share); what = "tips" if r.hand_tip_share < r.hand_slide_share else "slides"
    if pd.isna(r.knee_share):
        crow.append(dict(check="side force at which the crib starts to move, share of the load", case=f"{r.crib}, {r.layers} layers, pushed {r.run}", hand=hand, solid=float("nan"), solid_over_hand=float("nan"),
                         note=f"hand: {what}. The push stopped at {r.travel_end_in:.2f} in of {r.push_in:g} in, still stiff (side share {r.end_share:.3f}): no reading"))
    else:
        crow.append(dict(check="side force at which the crib starts to move, share of the load", case=f"{r.crib}, {r.layers} layers, pushed {r.run}", hand=hand, solid=r.knee_share,
                         solid_over_hand=round(r.knee_share / hand, 3),
                         note=f"hand: {what}. Knee of the push curve at {r.knee_travel_in:.2f} in of travel; pushed {r.travel_end_in:g} in, side share {r.end_share:.3f} at the end"))
for r in pr.itertuples():                                              # the knee against the windward crossings unloading (6.25 in on the long crib, 3.25 in on the short)
    if r.travel_end_in < cb.MIN_PUSH_TRAVEL:                           # a push that never got going reads nothing (its row stays in the table above)
        continue
    v = r.knee_share if pd.notna(r.knee_share) else r.end_share
    crow.append(dict(check="side force at which the windward crossings unload, share of the load", case=f"{r.crib}, {r.layers} layers, pushed {r.run}", hand=r.hand_unload_share, solid=v,
                     solid_over_hand=round(v / r.hand_unload_share, 3), note="solid: knee of the push curve" if pd.notna(r.knee_share) else f"solid: where the push stopped ({r.travel_end_in:.2f} in)"))
checks = pd.DataFrame(crow); checks.to_csv(TAB / "crib_checks.csv", index=False)
un = checks[checks.check.str.startswith("side force at which the windward")]
un = un[un.case.str.contains("long crib") & ~un.case.str.contains("springs") & un.note.str.startswith("solid: where the push stopped")]
fine = lambda key: wb[wb.key == key].sort_values("mesh_h_in").iloc[0] if len(wb) and (wb.key == key).any() else None
print(checks.to_string(index=False))

# %% [markdown]
# ## Drawing

# %%
cr = kit.CRIB_SHORT; W4 = cr.layer_t; Lp = cr.length; cc = (cr.usable_width - W4) / 2; n = 4
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.6))
for sg in (-1, 1):                                                       # plan: top layer along x, the one below along y
    a1.add_patch(plt.Rectangle((sg * cc - W4 / 2, -Lp / 2), W4, Lp, fc="#f1e6cf", ec="k"))
for sg in (-1, 1):
    a1.add_patch(plt.Rectangle((-Lp / 2, sg * cc - W4 / 2), Lp, W4, fc="#e6cfa0", ec="k"))
a1.add_patch(plt.Rectangle((-3, -3), 6, 6, fc="#c9ccd1", ec="k", alpha=0.9)); a1.text(0, 0, "seat\n6 x 6 x 3/8", ha="center", va="center", fontsize=8)
a1.annotate("", (-Lp / 2, -Lp / 2 - 1.5), (Lp / 2, -Lp / 2 - 1.5), arrowprops=dict(arrowstyle="<->")); a1.text(0, -Lp / 2 - 3.2, inmm(Lp), ha="center", fontsize=8)
a1.annotate("", (Lp / 2 + 1.5, cc + W4 / 2), (Lp / 2 + 1.5, Lp / 2), arrowprops=dict(arrowstyle="<->")); a1.text(Lp / 2 + 2.2, (cc + W4 / 2 + Lp / 2) / 2, "4 in\n(102 mm)", va="center", fontsize=8)
a1.set_title("plan: short crib, top layer and the one below", fontsize=9)
a1.set_xlim(-Lp / 2 - 4, Lp / 2 + 9); a1.set_ylim(-Lp / 2 - 5, Lp / 2 + 3); a1.set_aspect("equal"); a1.axis("off")
bw = cr.base.width
a2.add_patch(plt.Rectangle((-bw / 2, -cr.base.t), bw, cr.base.t, fc="#e6cfa0", ec="k"))
for k_ in range(n):
    z = k_ * W4
    if k_ % 2 == 0:
        a2.add_patch(plt.Rectangle((-Lp / 2, z), Lp, W4, fc="#e6cfa0", ec="k"))
    else:
        for sg in (-1, 1):
            a2.add_patch(plt.Rectangle((sg * cc - W4 / 2, z), W4, W4, fc="#f1e6cf", ec="k"))
a2.add_patch(plt.Rectangle((-3, n * W4), 6, 0.375, fc="#c9ccd1", ec="k"))
a2.annotate("", (-bw / 2 - 1.5, -cr.base.t), (-bw / 2 - 1.5, n * W4), arrowprops=dict(arrowstyle="<->"))
a2.text(-bw / 2 - 2.2, n * W4 / 2, inmm(cr.height(n)), rotation=90, va="center", ha="right", fontsize=8)
a2.text(0, -cr.base.t - 2.2, f"base: two 2x12, {inmm(bw)} wide", ha="center", fontsize=8)
a2.text(0, n * W4 + 1.3, "jack stands on the seat", ha="center", fontsize=8)
a2.set_title(f"elevation: {n} layers", fontsize=9)
a2.set_xlim(-bw / 2 - 6, bw / 2 + 3); a2.set_ylim(-cr.base.t - 4, n * W4 + 4); a2.set_aspect("equal"); a2.axis("off")
fig.tight_layout(); fig.savefig(FIG / "T04_crib.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Page

# %%
pl = lambda p: f"{p['size'][0]:g} x {p['size'][1]:g} x {p['size'][2]:g} in ({p['size'][0] * MM:.0f} x {p['size'][1] * MM:.0f} x {p['size'][2] * MM:.1f} mm)"
pcost = lambda p: cb.plate_weight(p) * cost.RETAIL_LB
L = ["# Cribs, the seat under a jack on a crib, and the bearing plate under a post", "",
     "Calculated, not tested. Written by `analysis/tools/T04_cribs.py`; hand checks in `osj/tools/cribs.py`; tables `results/tools/crib_builds.csv` and `crib_checks.csv`. "
     "The crib pieces and their layout are defined in [`docs/site_kit.md`](../site_kit.md); sources in [`docs/bibliography.md`](../bibliography.md).", "",
     "![crib](../../results/figs/T04_crib.png)", "",
     "## Cut list and cost", "",
     "| crib | 4x4 layers | height with the base | pieces to cut | to buy | lumber priced | load allowed, 2 deg out of level | side force that starts to move it | hand figure and solid ratio; second model |", "|---|---|---|---|---|---|---|---|---|"]
for r in builds.itertuples():
    L.append(f"| {r.crib} | {r.layers}{' and a solid top layer' if r.solid_top_layer else ''} | {inmm(r.height_in)} | {r.cut.replace(' in', ' in')} | {r.buy} | {usd(r.priced_usd)} | "
             f"{lbf(r.allowable_lb)} | {r.side_share:.2f} of the load | {r.side_hand_share:.3f} x {r.side_ratio:.2f} = {r.side_solid_share:.3f} ({r.side_ratio_from})"
             + (f"; rigid pieces on crushing strips under the load allowed: {r.side_block_share:.3f}" + (", the lower, used" if r.side_block_share < r.side_solid_share else "") if pd.notna(r.side_block_share) else "") + " |")
L += ["",
      "- Lumber: pressure-treated Southern Pine No.2, ground contact, from The Home Depot (Houston stores) [HD] or a lumber yard in [`docs/supplies.md`](../supplies.md). "
      "The 2x12 base boards are not priced: no listing price was read for them.",
      f"- Lengths in the cut column are in inches: {inmm(kit.CRIB_SHORT.length)} for the short crib, {inmm(kit.CRIB_LONG.length)} for the long one.",
      f"- **Load allowed** is the load at which the hardest of the four base crossings reaches the wet bearing value across the grain, with the crib {cb.TILT_DEG:g} deg out of level "
      f"and a side load of {100 * cb.SIDE_SHARE:g} % of the load. Level and with no side load it is the capacity in the site kit.",
      f"- **Side force that tips it** is taken about the edge of the base crossings; a layer slides at {cb.MU_WOOD:g}* of the load (assumed friction, wood on wood), so every crib taller than about 4 layers tips before it slides.",
      "", "## The two plates", "",
      "| plate | size | cut from | weight | steel at the yard's rate | where it goes |", "|---|---|---|---|---|---|"]
for p in (cb.SEAT, cb.POST_PLATE):
    L.append(f"| {p['name']} | {pl(p)} | {p['stock'][1]:g} x {p['stock'][2]:g} in A36 flat bar, {inmm(p['cut'])} long | {cb.plate_weight(p):.1f} lb ({cb.plate_weight(p) * 0.4536:.1f} kg) | "
             f"{usd(pcost(p))} | {p['use']} |")
L += ["", f"Flat bar from Steel Supply, L.P., Houston, cut to length at the counter; priced by weight at {usd(cost.RETAIL_LB)}/lb [SSLP]. Knock the sharp corners off with a grinder; no holes, no welding.", "",
      "## Build", "",
      "1. Cut the pieces square to the lengths in the table. Mark each crib piece 4 in (102 mm) from both ends.",
      "2. Level the ground and lay the two base boards side by side.",
      "3. First layer: two pieces across the base boards' grain, their outer faces on the 4 in (102 mm) marks of the layer to come.",
      "4. Every layer above at right angles to the one below, each piece on the marks, so every piece runs 4 in (102 mm) past the pieces it crosses [CRIB].",
      "5. Sight down each corner as it goes up: the four stacks of crossings must stand plumb, one directly over the other.",
      f"6. Under a jack: finish with a solid layer (pieces side by side) wherever the two top pieces are more than {inmm(cb.SEAT['size'][0] - 1.0)} apart, which is always the case on the long crib, and put the seat plate on it, centered. "
      "On the short crib the seat spans the two top pieces and bears 1-1/2 in (38 mm) on each.", "",
      "## Use", "",
      "1. A crib stands beside the jack and follows the beam up, so the beam can be let down onto it at any time. Add a layer for every 3-1/2 in (89 mm) of lift.",
      f"2. Height: no more than 3 times the usable width (the site kit's table). Check it with a level; rebuild a crib that is more than {cb.TILT_DEG:g} deg out (about 3/8 in over 12 in, 10 mm over 305 mm).",
      "3. Load it through wood or the seat plate on the crossings, never between them.",
      "4. Nothing pushes on a crib sideways: jacks stand plumb, and nobody pries against it. The table's side force is where a crib under load starts to rock or slide: the hand figure times the solid model's ratio (checks below).",
      "5. Pre-load a new crib (let the beam down on it and lift off again) before trusting its height: gaps between rough pieces close.",
      "6. A 4x4 post that stands on, or under, the side grain of a header or sole gets a post bearing plate at that end when it carries more than the bare-post figure below.",
      "7. On soft or wet clay the ground under the base boards holds less than the crib: read the crib-base row on [`soil.md`](../soil.md) for the soil at hand and load the crib no higher. "
      "To carry more, scrape down to firm undisturbed soil and set the crib on pad C of the site kit ([`site_kit.md`](../site_kit.md)) or on a wider base of crossed 2x12s; "
      "after rain check that the base has not sunk or tilted before lifting again.", "",
      "## Checks behind it", ""]
if len(checks):
    L += ["| check | case | hand | solid model | solid / hand | note |", "|---|---|---|---|---|---|"]
    _g = lambda v, nd: f"{v:.{nd}f}" if pd.notna(v) else "not reached"
    L += [f"| {r.check} | {r.case} | {_g(r.hand, 3)} | {_g(r.solid, 3)} | {_g(r.solid_over_hand, 2)} | {r.note} |" for r in checks.itertuples()]
    L += ["", "Solid model: every piece its own body resting on the next through contact, so a crossing can lift (case f17, [`docs/solid_cases.md`](../solid_cases.md)). "
          "On the crossing loads the hand check is on the safe side. On the side force it is not, for the taller cribs: pushed sideways at the seat, the solid crib stops being stiff "
          f"(the knee: slope under {cb.KNEE_STIFFNESS:.0%} of the starting slope) below the hand figure, because the crossings on the far side unload one after another before the whole crib tips, "
          "and because the load has moved sideways with the seat by then. The side force in the build table is the hand figure (tipping about the crossings' outer edge, or sliding at friction 0.4*, whichever is less) times the ratio here, capped at 1; a crib with no reading of its own takes the ratio of the short crib with the same layers, which is the more slender. "
          "After the knee the model's force creeps up again as the push goes on. That is not counted: the wood in the push model is elastic, so piece edges never crush, "
          "and each loose piece is held by a soft spring (5 lb/in) so the solver can start. "
          + (f"The long cribs' pushes that stop early stop where the windward crossings unload: the side force times the height reaches the load times the crossings' distance from the middle "
             f"(6.25 in (159 mm) on the long crib, against 8 in (203 mm) to their outer edge for tipping). Across the long-crib pushes that stopped early (standard springs) the stop is {un.solid_over_hand.min():.2f} to {un.solid_over_hand.max():.2f} of that figure. "
             "At that point the stack changes from resting on four crossings to rocking on two, all at once, and the static solve cannot follow it; the crib has not tipped. "
             "The pushes that got past it (the 8-layer crib) went on to near the hand tipping figure. The rows of that check are in the table above. "
             "**A push that stopped there is read as the crib's tipping onset**: the side force at which the windward crossings unload, a lower bound on what the crib holds sideways, "
             "and the build table rates each crib on the lowest such reading or knee among its pushes (springs at 5 lb/in or softer). Past that point the crib can still carry more until it tips or slides; that margin is not counted." if len(un) else ""), ""]
def _crush_tip(cr, n, top, P, fc):
    """Side force / load to tip a crib whose bearing strips go flat at fc: the load's line can reach no nearer a strip's outer edge than half the width the load needs there. Lowest of the base (pieces bearing their whole length) and the first crossings."""
    w = cr.layer_t; cc = (cr.usable_width - w) / 2; H = (n + (1 if top else 0)) * w
    return min((cc + w / 2 - P / (fc * min(cr.length, cr.base.width)) / 2) / H, (cc + w / 2 - P / (fc * 2 * w) / 2) / (H - w))
if len(_bp):
    _fc = float(_bp.crush_psi.dropna().iloc[0]); _s4 = builds[(builds.crib == kit.CRIB_SHORT.name)].sort_values("layers").iloc[0]
    _hand_crush = (_crush_tip(kit.CRIB_SHORT, int(_s4.layers), bool(_s4.solid_top_layer), 6080.0, _fc), _crush_tip(kit.CRIB_SHORT, int(_s4.layers), bool(_s4.solid_top_layer), float(_s4.allowable_lb), _fc))
    L += ["### Past the tipping onset: the crib as rigid pieces on bearing strips", "",
          "A second method (`cribs.block_push`, script `T14_crib_blocks.py`): every piece is a rigid body in the plane of the push, every crossing a strip of springs that only push, "
          "with friction 0.4* and the pieces' true rotations, so the load's lean is in the answer. It has a few dozen unknowns and runs through the unloading of the windward crossings to its peak, "
          f"which the solid pushes of the long cribs do not. Pushed at the top as in the solid model, under the solid pushes' load and under the load the build table allows. "
          "Method level: a model, not a solid; its strips are as stiff as a 4x4 squeezed across its grain, and its crushing strips go flat at the mean crushing stress of wet lumber "
          f"({kit.psi(float(_bp.crush_psi.dropna().iloc[0]))}; a mean for judging margin, never an allowable) with a slope of {cb.BLOCK_HARDEN:.0%} of the elastic one after that*.", "",
          "| crib | strips | load | windward crossings unload at (side force / load) | hand figure for that | peak (side force / load) | at travel | gain past the onset | hand tipping figure | solid push (case f17): knee, or where it stopped | rated side force / load | rated / this peak |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    _std = pr[(pr.spring_lb_in == cb.HOLD_SPRING) & (pr.run == "along the base pieces")] if len(pr) else pr
    _rng = lambda a, b: f"{a:.0%}" if f"{a:.0%}" == f"{b:.0%}" else f"{a:.0%} to {b:.0%}"
    for r in _bp.itertuples():
        so = _std[(_std.crib == r.crib) & (_std.layers == r.layers)] if len(_std) else _std
        solid = "-" if not len(so) else (f"{so.knee_share.iloc[0]:.3f} (knee)" if pd.notna(so.knee_share.iloc[0]) else f"{so.end_share.iloc[0]:.3f} (stopped)")
        bd = builds[(builds.crib == r.crib) & (builds.layers == r.layers)]
        rated = f"{bd.side_share.iloc[0]:.2f}" if len(bd) else "-"; rr = f"{bd.side_share.iloc[0] / r.peak_share:.2f}" if len(bd) else "-"
        ons = f"{r.onset_share:.3f} at {din(r.onset_travel_in)}" if pd.notna(r.onset_share) else "they crush first: no unloading before the peak"
        L.append(f"| {r.crib}, {r.layers} layers | {r.strips} | {lbf(r.load_lb)} | {ons} | {r.hand_unload_share:.3f} | {r.peak_share:.3f}{' (still rising at the end of the push)' if r.peak_at_end else ''} | "
                 f"{din(r.peak_travel_in)} | {f'{r.gain_past_onset:+.0%}' if pd.notna(r.gain_past_onset) else '-'} | {r.hand_tip_share:.3f} | {solid} | {rated} | {rr} |")
    _lc = _bp[(_bp.crib == "long crib") & (_bp.strips == "crushing")]; _sa = _bp[_bp.strips == cb.BLOCK_AT_ALLOWED]; _le = _bp[(_bp.crib == "long crib") & (_bp.strips == "elastic")]
    L += ["", "The unloading here is the windward strip of the base losing all of its load, which comes a little after the hand figure (the load's line reaching the middle of the leeward crossings)."
          + (f" Past it the long cribs gain {_rng(_lc.gain_past_onset.min(), _lc.gain_past_onset.max())} with crushing strips ({_rng(_le.gain_past_onset.min(), _le.gain_past_onset.max())} with elastic ones) "
             "before the lean of the load takes the side force down again: the stack rocks on its leeward crossings, and the load's line cannot move far toward their outer edge before they crush or the stack has leaned. "
             "So the tipping onset the long cribs are rated on is close to the most they hold sideways, not a distant lower bound, and nothing is added to the rating for what lies past it. "
             "For the short cribs this model's peak is below the solid pushes' knee: the solid model's wood is elastic, so its edges carry whatever the tipping asks of them, and it was pushed under 6,080 lb, less than half of what the build table allows. "
             "Under the load allowed the leeward crossings are near their crushing stress as soon as the windward ones unload, and the load's line cannot move out toward their edge. "
             "A hand figure agrees with this model: tipping about the middle of the strip the load needs at the crushing stress (load / (crushing stress x bearing length) wide, at the base and at the first crossings) "
             f"gives {_hand_crush[0]:.2f} for the 4-layer short crib under 6,080 lb and {_hand_crush[1]:.2f} under its allowed load, before the lean of the load is taken off. "
             "**The build table's side force is the lower of the solid reading and this model's peak with crushing strips under the load allowed.**" if len(_lc) and len(_le) else ""), ""]
rows = [("one crossing of two 4x4s, wet", fine("cross_wet")), ("4x4 post on the side grain of a 4x6, wet", fine("post_bare")), ("the same with the post bearing plate", fine("post_plate")),
        ("jack base (4 x 4 in) on a solid layer of 4x4s, wet", fine("seat_bare")), ("the same on the crib seat", fine("seat_plate"))]
if any(r is not None for _, r in rows):
    L += ["Bearing across the grain, from the solid model with the wood crushing (case f15):", "",
          "| bearing | allowable by hand | load at which the load-squeeze curve bends | ratio | plate first yields at |", "|---|---|---|---|---|"]
    for name, r in rows:
        if r is not None:
            L.append(f"| {name} | {lbf(r.hand_allow_lb)} | {lbf(r.bend_lb)} | {r.bend_over_hand:.2f} | {lbf(r.plate_first_yield_lb) if pd.notna(r.plate_first_yield_lb) else '-'} |")
    L += ["", "The allowable is the wet design value across the grain times the bearing area; the wood starts to crush at about twice that. "
          "The plates raise the allowable by spreading the load over more wood, and stay below first yield well past it.", ""]
L += ["## Sources", "", "[CRIB] crib layout and height rule; [HD] lumber prices; [SSLP] flat bar price; friction of wood on wood 0.4* is assumed. All in [`docs/bibliography.md`](../bibliography.md).", ""]
(DOC / "cribs.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/cribs.md")
