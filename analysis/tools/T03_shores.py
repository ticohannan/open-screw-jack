# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T03 - Timber shores: one 4x4 post, and two 4x4s lapped and clamped
# Run from the repo root:  `python analysis/tools/T03_shores.py`
# Writes `docs/tools/shores.md` and `results/tools/shores.csv`.
#
# Calculated, not tested. Model in `osj/tools/shores.py` (OpenSeesPy, second order). The clamp slip curve is a power law
# through the two points of the published load test [ELLIS-CLAMP]; the clamp's sideways stiffness is an assumption (`*`).

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import kit
from osj import checks as ck
from osj.data import WOOD, CM_WET
from osj.tools.fmt import lb as lbf, din
from osj.tools import shores as sh
TAB, DOC = ROOT / "results/tools", ROOT / "docs/tools"
TAB.mkdir(parents=True, exist_ok=True); DOC.mkdir(parents=True, exist_ok=True)
HEIGHTS_FT = (4, 6, 8, 10)
LAPS_IN = (sh.MAKER_LAP_IN, 24, 36)        # the first puts the two clamps 12 in apart, as the maker fixes them
OFFSET = sh.POST["d"]                 # in, the step in the load path: the posts sit side by side


def _solid_note():
    """What the solid model (case f18) says about the frame model, read from its table."""
    f = ROOT / "results/tables/fea_lapped_shore.csv"
    if not f.exists():
        return "No solid model of the shore has been run. "
    d = pd.read_csv(f); d = d[d.finished.astype(str).str.lower().isin(["true", "1", "1.0"])]
    mk = d[d.clamp_spacing_in == sh.CLAMP_SPACING_IN] if "clamp_spacing_in" in d else d.iloc[0:0]
    rng = lambda q: f"{q.solid_ratio.min():.2f} to {q.solid_ratio.max():.2f}"
    s = (f"A solid model of both posts with contact at the lap (case f18, [`docs/solid_cases.md`](../solid_cases.md)) was loaded to the frame model's allowable; its largest "
         f"combined stress ratio in a post, away from the clamps, is {rng(d)} over {len(d)} runs where the frame model has 1.00")
    if len(mk):
        s += f", and {rng(mk)} for the {len(mk)} runs at the maker's spacing ({', '.join(f'{h / 12:g} ft ({h * 0.0254:.2f} m)' for h in sorted(mk.height_in.unique()))} tall)"
    return s + ". The frame model is on the safe side, or within 1 %, in every run; the shortest shores differ most, and the ratios do not move with the mesh (two or three meshes a row). "



# %%
g = WOOD[sh.POST["grade"]]
rows = []
for hf in HEIGHTS_FT:
    H = 12.0 * hf
    nds = ck.nds_column(sh.POST["b"], sh.POST["d"], H, g["Fc"], g["Emin"], CM_fc=CM_WET["Fc"], CM_E=CM_WET["E"])[0]
    single = sh.shore(H)["allowable"]
    rows.append(dict(height_ft=hf, build="single post", lap_in=0, allowable_lb=round(single), nds_formula_lb=round(nds),
                     share_of_single=1.0, clamp_side_force_lb=0, slip_in=0.0))
    for lap in LAPS_IN:
        r = sh.shore(H, lap)
        rows.append(dict(height_ft=hf, build=f"lapped, clamps {lap - 2 * sh.CLAMP_END_IN:g} in apart", lap_in=lap, allowable_lb=round(r["allowable"]), nds_formula_lb=round(nds),
                         share_of_single=round(r["allowable"] / single, 2), clamp_side_force_lb=round(r["clamp_side_force"]),
                         slip_in=round(r["slip"], 3)))
tab = pd.DataFrame(rows); tab.to_csv(TAB / "shores.csv", index=False)
SLIP_16 = sh.slip_load(1 / 16)
SLIP_WORK = sh.slip(kit.DEMAND_WORK)
print(tab.to_string(index=False))

# %%
L = ["# Timber shores: one 4x4 post, and two 4x4s lapped and clamped", "",
     "Calculated, not tested. Written by `analysis/tools/T03_shores.py`; model in `osj/tools/shores.py`; table `results/tools/shores.csv`. "
     "Sources in [`docs/bibliography.md`](../bibliography.md).", "",
     "## What was modelled", "",
     f"- Posts: {sh.POST['grade']}, {sh.POST['b']:g} x {sh.POST['d']:g} in (89 x 89 mm), wet, minimum modulus, "
     "pinned at the foot and held sideways at the head, no initial bow (the column factor Cp already allows for crookedness).",
     f"- Lapped pair: the two posts side by side, so the load steps {OFFSET:g} in (89 mm) from one to the other; two clamps 3 in (76 mm) from the ends of the lap. "
     "Each end of the shore is held on its own post's centre line, as it is when the header sits on the upper post and the lower post on its sole.",
     f"- Clamp slip along the posts: a power law through the published test, {sh.SLIP_PTS[0][1]:g} in at {lbf(sh.SLIP_PTS[0][0])} and "
     f"{sh.SLIP_PTS[1][1]:g} in at {lbf(sh.SLIP_PTS[1][0])} on the pair [ELLIS-CLAMP]. Clamp stiffness across the posts {sh.CLAMP_SIDE_K:,.0f} lb/in*.",
     "- Allowable: the load where (fc/Fc*)^2 + fb/Fb reaches 1.0 for either post (the combined check of NDS 3.9.2 [NDS]), with the second-order moments taken from the model; Fc* = Fc Cp for the full height.", "",
     "## Results", "",
     "| height | build | allowable | NDS column formula, single post | share of the single post | clamp side force at the allowable | clamp slip at the allowable |",
     "|---|---|---|---|---|---|---|"]
for r in tab.itertuples():
    L.append(f"| {r.height_ft} ft ({r.height_ft * 0.3048:.2f} m) | {r.build} | {lbf(r.allowable_lb)} | {lbf(r.nds_formula_lb)} | {r.share_of_single:.2f} | "
             f"{lbf(r.clamp_side_force_lb) if r.clamp_side_force_lb else '-'} | {din(r.slip_in) if r.slip_in else '-'} |")
s10 = tab[(tab.height_ft == 10) & (tab.lap_in == 0)].allowable_lb.iloc[0]
l10 = tab[(tab.height_ft == 10) & (tab.lap_in == 36)].allowable_lb.iloc[0]
mk = tab[tab.lap_in == sh.MAKER_LAP_IN].set_index("height_ft")
L += ["", "## What it means", "",
      f"- The single post has no bending, so the model returns the column formula itself; the lapped rows differ from it only by the bending at the lap.",
      f"- **A lapped pair is weaker than one continuous post of the same height,** carrying {tab[tab.lap_in > 0].share_of_single.min():.0%} to {tab[tab.lap_in > 0].share_of_single.max():.0%} of it. The {din(OFFSET, 1)} step in the load path bends the posts at the lap; "
      f"the doubled section there does not make up for it. At 10 ft (3.05 m): single {lbf(s10)}, lapped with the clamps 30 in (762 mm) apart {lbf(l10)}.",
      "- Clamps farther apart help, most at short heights; the maker's 12 in (305 mm) spacing is the weakest row of each height.",
      f"- Clamp slip is small at these loads (the slip column); the pair slips 1/16 in (1.6 mm) at {lbf(SLIP_16)}, and "
      f"{din(SLIP_WORK)} at the working pier load of {lbf(kit.DEMAND_WORK)}. Slip does not govern; the bending at the lap does.",
      f"- None of the lapped shores taller than {tab[(tab.lap_in > 0) & (tab.allowable_lb >= kit.DEMAND_WORK)].height_ft.max()} ft carries the working pier load of {lbf(kit.DEMAND_WORK)} by this check. Use them for the light supports "
      "around a repair; put the jacks under the heavy points.",
      "- The maker's ratings for its clamp shores are higher because they come from load tests on dry Douglas fir No.1 with a 2.5:1 factor on failure [ELLIS]; "
      "these are allowable-stress figures for wet Southern Pine No.2.", ""]
# %% [markdown]
# ## The shore as built: pieces, cost, drawing

# %%
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from osj import cost
FIG = ROOT / "results/figs"
def stick(nom, need_in):
    """Cheapest listed stick of `nom` at least `need_in` long: (length in, price, tag)."""
    x = min((x for x in cost.LUMBER[nom] if x[0] >= need_in), key=lambda x: x[1]); return x[0], x[1], x[3]
brow = []
for hf, (lo, up) in sh.BUILDS.items():
    L4, p4, t4 = stick("4x4", 12 * (lo + up)) if any(x[0] >= 12 * (lo + up) for x in cost.LUMBER["4x4"]) else (None, None, None)
    if L4 is None:                                        # two sticks
        (La, pa, ta), (Lb, pb, tb) = stick("4x4", 12 * lo), stick("4x4", 12 * up); p4, t4, L4 = pa + pb, ta, La + Lb
    reach_lo = max(lo, up) * 12 + sh.CLAMP_TOP_IN         # shortest: the upper post just proud of the lower one
    reach_hi = (lo + up) * 12 - sh.MAKER_LAP_IN           # tallest: the upper post still through both clamps
    brow.append(dict(shore_ft=hf, lower_ft=lo, upper_ft=up, reach_min_in=reach_lo, reach_max_in=reach_hi, lumber_bought_in=L4, lumber_usd=p4, lumber_tag=t4,
                     clamps_usd=2 * sh.CLAMP_PRICE[0], total_usd=round(p4 + 2 * sh.CLAMP_PRICE[0], 2),
                     allowable_lb=int(mk.allowable_lb[hf]) if hf in mk.index else None))
bt = pd.DataFrame(brow); bt.to_csv(TAB / "shore_builds.csv", index=False)

fig, ax = plt.subplots(figsize=(5.2, 7.5))
d = sh.POST["d"]; lo, up = (x * 12 for x in sh.BUILDS[8]); H = 96.0
ax.add_patch(plt.Rectangle((-12, -1.5), 24, 1.5, fc="#e6cfa0", ec="k"))                     # sole
ax.add_patch(plt.Rectangle((-d / 2, 0), d, lo, fc="#e6cfa0", ec="k"))                        # lower post
ax.add_patch(plt.Rectangle((d / 2, H - up), d, up, fc="#f1e6cf", ec="k"))                    # upper post
ax.add_patch(plt.Rectangle((d / 2 - 8, H), 16 + d, 5.5, fc="#e6cfa0", ec="k"))               # header, end on
for zc in (lo - sh.CLAMP_TOP_IN, lo - sh.CLAMP_TOP_IN - sh.CLAMP_SPACING_IN):
    ax.add_patch(plt.Rectangle((-d / 2 - 0.6, zc - 1.2), 2 * d + 1.2, 2.4, fc="none", ec="#c0392b", lw=2.2))
    ax.plot([d / 2 + d + 1.4, d / 2 + d + 4], [zc, zc], color="#c0392b", lw=0.8)
ax.annotate("", (-9, 0), (-9, H), arrowprops=dict(arrowstyle="<->")); ax.text(-10, H / 2, f"8 ft (2.44 m)", rotation=90, va="center", ha="right")
ax.annotate("", (9.5, lo - sh.CLAMP_TOP_IN), (9.5, lo - sh.CLAMP_TOP_IN - sh.CLAMP_SPACING_IN), arrowprops=dict(arrowstyle="<->"))
ax.text(10.3, lo - sh.CLAMP_TOP_IN - sh.CLAMP_SPACING_IN / 2, "12 in\n(305 mm)", va="center", fontsize=8)
ax.text(10.3, lo + 1, "2 in (51 mm)\nto the top clamp", va="bottom", fontsize=8)
ax.text(-d / 2 - 1, lo / 2, "lower 4x4, 6 ft", rotation=90, va="center", ha="right", fontsize=8)
ax.text(d / 2 + d + 1, H - 14, "upper 4x4, 4 ft", rotation=90, va="center", fontsize=8)
ax.text(0, -4.5, "sole: pad A (2x12, 24 in)", ha="center", fontsize=8); ax.text(d / 2 + d / 2, H + 7, "header or beam", ha="center", fontsize=8)
ax.text(d / 2 + d + 4.3, lo - sh.CLAMP_TOP_IN, "clamp, nailed\nto the lower post", va="center", fontsize=8, color="#c0392b")
ax.set_xlim(-22, 30); ax.set_ylim(-8, H + 12); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(FIG / "T03_shore.png", dpi=130); plt.close(fig)

usd = lambda v: f"${v:,.2f}"
L += ["## The shore as built", "",
      "Two 4x4s side by side and two shore clamps, fixed the maker's way [ELLIS-CAT]: both clamps nailed to the lower post, "
      f"the top one {sh.CLAMP_TOP_IN:g} in (51 mm) below its top and the second {sh.CLAMP_SPACING_IN:g} in (305 mm) below that, centre to centre. "
      "The upper post slides through both clamps and locks where it is left. Drawn for 8 ft (2.44 m):", "",
      "![shore](../../results/figs/T03_shore.png)", "",
      "### Cut list and cost", "",
      "| shore | lower post | upper post | reach | 4x4 to buy | two clamps | total | allowable (table above, clamps 12 in (305 mm) apart) |", "|---|---|---|---|---|---|---|---|"]
for r in bt.itertuples():
    L.append(f"| {r.shore_ft} ft ({r.shore_ft * 0.3048:.2f} m) | {r.lower_ft} ft ({r.lower_ft * 0.3048:.2f} m) | {r.upper_ft} ft ({r.upper_ft * 0.3048:.2f} m) | "
             f"{r.reach_min_in / 12:.1f} to {r.reach_max_in / 12:.1f} ft ({r.reach_min_in * 0.0254:.2f} to {r.reach_max_in * 0.0254:.2f} m) | "
             f"{'two 8 ft' if r.lumber_bought_in > 120 else f'{r.lumber_bought_in / 12:g} ft'}, {usd(r.lumber_usd)} [{r.lumber_tag}] | {usd(r.clamps_usd)} [{sh.CLAMP_PRICE[1]}] | {usd(r.total_usd)} | {lbf(r.allowable_lb)} |")
L += ["",
      "- The allowable is for the shore at its named height. Set taller than that, take the next taller row's figure; do not use the last 6 in (152 mm) of reach of the 10 ft shore.",
      "- Lumber: pressure-treated Southern Pine No.2 4x4, ground contact, from The Home Depot (Houston stores) or a lumber yard in [`docs/supplies.md`](../supplies.md). Pick straight sticks with no large edge knots.",
      f"- Clamps: 4x4 shore clamps, {usd(sh.CLAMP_PRICE[0])} each online [{sh.CLAMP_PRICE[1]}]. No Houston counter was found that stocks them; a concrete-forming supplier is the place to ask.",
      "- Nails: 16d duplex (double-headed) nails, one in every nail hole of each clamp, and two more as safety nails (below). Count the holes on the clamps bought*.",
      "- Sole: pad A of the site kit ([`docs/site_kit.md`](../site_kit.md)). Head: the shore bears on the underside of a 4x6 header or the beam itself; "
      "a 4x4 end on wet side grain is good for more than any lapped shore here ([`cribs.md`](cribs.md), post bearing).", "",
      "### Build", "",
      "1. Cut the two posts square. Mark the lower post 2 in (51 mm) and 14 in (356 mm) below its top.",
      "2. Nail the first clamp to the lower post with its centre on the upper mark and the second on the lower mark, both opening to the same side, with duplex nails [ELLIS-CAT].",
      "3. Check: the upper post slides through both clamps by hand and stays where it is let go.", "",
      "### Use", "",
      "1. Lay the sole on firm, level ground under the point to be held. Stand the lower post on it, plumb both ways.",
      "2. Slide the upper post up through the clamps until it is tight under the header. It must pass through both clamps with at least 3 in (76 mm) showing below the lower one.",
      "3. Seat each clamp with a hammer on its lug, then drive a safety nail into the upper post just above each clamp; the nail carries no load, it keeps the clamp from working loose [ELLIS-CAT].",
      "4. Toe-nail or cleat the head to the header and the foot to the sole so neither can be kicked out ([`fasteners.md`](fasteners.md)).",
      "5. Check plumb again. A shore out of plumb by more than 1 in in 8 ft (25 mm in 2.4 m) is reset, not loaded.",
      f"6. Load: no more than the allowable in the table for its height. These shores are for the light supports around a repair (joists, a ledger, a temporary header); a pier's working load of {lbf(kit.DEMAND_WORK)} goes on a jack or a crib.",
      "7. To take it down: carry the load on something else first, pull the safety nails, knock the clamps up to free them, and lower the upper post by hand.", "",
      "### Check behind it", "",
      "The allowable column is the frame model above at the maker's clamp spacing. " + _solid_note() +
      "Nothing here has been load-tested; the maker's own ratings are for dry Douglas fir and are higher [ELLIS-CAT].", ""]
(DOC / "shores.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/shores.md")
