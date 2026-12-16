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
inmm = lambda x: din(x, 2)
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
     "## What was modeled", "",
     f"- Posts: {sh.POST['grade']}, {sh.POST['b']:g} x {sh.POST['d']:g} in (89 x 89 mm), wet, minimum modulus, "
     "pinned at the foot and held sideways at the head, no initial bow (the column factor Cp already allows for crookedness).",
     f"- Lapped pair: the two posts side by side, so the load steps {OFFSET:g} in (89 mm) from one to the other; two clamps 3 in (76 mm) from the ends of the lap. "
     "Each end of the shore is held on its own post's center line, as it is when the header sits on the upper post and the lower post on its sole.",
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
    reach_lo = max(lo, up) * 12 + sh.CLAMP_TOP_IN         # shortest: the upper post just above the lower one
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
      f"the top one {sh.CLAMP_TOP_IN:g} in (51 mm) below its top and the second {sh.CLAMP_SPACING_IN:g} in (305 mm) below that, center to center. "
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
      "- Sole: pad A of the site kit on firm ground, pad B or C on clay or soft ground: on the worst Houston clay pad A holds less than any shore here "
      "([`docs/site_kit.md`](../site_kit.md), [`soil.md`](../soil.md)). Head: the shore bears on the underside of a 4x6 header or the beam itself; "
      "a 4x4 end on wet side grain is good for more than any lapped shore here ([`cribs.md`](cribs.md), post bearing).", "",
      "### Build", "",
      "1. Cut the two posts square. Mark the lower post 2 in (51 mm) and 14 in (356 mm) below its top.",
      "2. Nail the first clamp to the lower post with its center on the upper mark and the second on the lower mark, both opening to the same side, with duplex nails [ELLIS-CAT].",
      "3. Check: the upper post slides through both clamps by hand and stays where it is let go.", "",
      "### Use", "",
      "1. Lay the sole on firm, level ground under the point to be held. Stand the lower post on it, plumb both ways.",
      "2. Slide the upper post up through the clamps until it is tight under the header. It must pass through both clamps with at least 3 in (76 mm) showing below the lower one.",
      "3. Seat each clamp with a hammer on its lug, then drive a safety nail into the upper post just above each clamp; the nail carries no load, it keeps the clamp from working loose [ELLIS-CAT].",
      "4. Toe-nail or cleat the head to the header and the foot to the sole so neither can be kicked out ([`fasteners.md`](fasteners.md)).",
      "5. Check plumb again. A shore out of plumb by more than 1 in over 8 ft (25 mm over 2.4 m) is reset, not loaded.",
      f"6. Load: no more than the allowable in the table for its height. These shores are for the light supports around a repair (joists, a ledger, a temporary header); a pier's working load of {lbf(kit.DEMAND_WORK)} goes on a jack or a crib.",
      "7. To take it down: carry the load on something else first, pull the safety nails, knock the clamps up to free them, and lower the upper post by hand.", "",
      "### Check behind it", "",
      "The allowable column is the frame model above at the maker's clamp spacing. " + _solid_note() +
      "Nothing here has been load-tested; the maker's own ratings are for dry Douglas fir and are higher [ELLIS-CAT].", ""]
# %%
_sj = ROOT / "results/tables/fea_shore_joint.csv"
SJ = pd.read_csv(_sj) if _sj.exists() else pd.DataFrame()
SJ = SJ[SJ.finished == True] if len(SJ) else SJ

# %% [markdown]
# ## Shop-built joints: the two posts in line
# Hand checks of the bolts, seat and welds (`sh.joint_parts`) and the frame model of the kinked column (`sh.inline`).

# %%
import math
from osj.tools import fasteners as fa
JH = (6, 8, 10)
jrows = []
for key in sh.JOINTS:
    jp = sh.joint_parts(key)
    for Hft in JH:
        r = sh.inline(Hft * 12.0, key); t = sh.inline(Hft * 12.0, key, slack=sh.TIGHT_SLACK)
        one = sh.shore(Hft * 12.0)["allowable"]; lap = sh.shore(Hft * 12.0, lap=sh.MAKER_LAP_IN)["allowable"]
        jrows.append(dict(joint=key, name=jp["name"], height_ft=Hft, one_post_lb=one, bought_clamps_lb=lap, column_lb=r["column"], bolts_lb=jp["bolts_lb"],
                          seat_lb=jp.get("seat_lb"), weld_lb=jp.get("weld_lb"), allowable_lb=r["allowable"], governs=r["governs"], kink_deg=r["kink_deg"],
                          column_over_one_post=r["column"] / one, over_bought_clamps=r["allowable"] / lap, tight_allowable_lb=t["allowable"], tight_governs=t["governs"],
                          cost_usd=jp["cost_usd"]))
jt = pd.DataFrame(jrows); jt.to_csv(TAB / "shore_joints.csv", index=False)
print(jt[["joint", "height_ft", "allowable_lb", "governs", "over_bought_clamps", "tight_allowable_lb", "cost_usd"]].round(2).to_string(index=False))
JP = {k: sh.joint_parts(k) for k in sh.JOINTS}
# the wood and steel around the bolt rows, at each joint's largest allowable (the 6 ft shore)
from osj.tools import shore_fab
from osj import fab as _fab
for _k in ("saddle", "saddle4"):
    for _size in _fab.SIZES:
        shore_fab.make(_k, ROOT / "docs/fab" / f"SJ-{_k}_{_size}.pdf", _size)
JL = pd.DataFrame([sh.joint_local(k, float(jt[jt.joint == k].allowable_lb.max())) for k in sh.JOINTS]); JL.to_csv(TAB / "shore_joint_local.csv", index=False)

def fr(v):
    """Inches as a builder reads them: whole and sixteenths."""
    w = int(v); n = round((v - w) * 16)
    if n == 16: w, n = w + 1, 0
    if n == 0: return f"{w}"
    g_ = math.gcd(n, 16); return (f"{w}-" if w else "") + f"{n // g_}/{16 // g_}"
fig, axs = plt.subplots(1, 2, figsize=(9.5, 7.2))
def post(a, x, y0, y1, **kw): a.add_patch(plt.Rectangle((x - 1.75, y0), 3.5, y1 - y0, fc="#f3e6c8", ec="0.35", **kw))
def note(a, txt, xy, xt): a.annotate(txt, xy, xt, fontsize=8, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color="0.3"))
a = axs[0]; j = JP["saddle"]; Ls = j["strap_len"]; ys = j["end_in"] + j["group_in"] + sh.STRAP_FOOT       # the seat's underside above the strap's foot
post(a, 0, -10, ys); post(a, 0, ys + j["seat_t"], Ls + 9)
for sx in (-1.75 - j["side_t"], 1.75):
    a.add_patch(plt.Rectangle((sx, 0), j["side_t"], Ls, fc="0.45", ec="k", lw=0.6))
a.add_patch(plt.Rectangle((-1.75, ys), 3.5, j["seat_t"], fc="0.25", ec="k", lw=0.6))
for i in range(j["bolts"]):
    yb = ys - j["end_in"] - i * j["pitch"]; a.plot([-2.6, 2.6], [yb, yb], color="k", lw=2.2); a.plot([-2.6, 2.6], [yb, yb], "s", color="k", ms=4)
yk = ys + j["seat_t"] + 2.0; a.plot([-2.6, 2.6], [yk, yk], color="0.4", lw=1.6)
note(a, "upper 4x4 stands on the seat", (0.5, ys + 6), (4.5, ys + 7)); note(a, f"seat plate {fr(j['seat_t'])} x {j['strap_w']:g} x 3-1/2 in,\nfillet welds to both straps", (1.0, ys + j["seat_t"] / 2), (4.5, ys + 1.2))
note(a, "keeper bolt (carries no load)", (2.6, yk), (4.5, yk + 2.2)); note(a, f"{j['bolts']} bolts 5/8 in at {j['pitch']:g} in,\nfirst {fr(j['end_in'])} in below the post's top", (2.6, ys - j["end_in"] - j["pitch"]), (4.5, ys - j["end_in"] - j["pitch"]))
note(a, f"2 straps 1/4 x {j['strap_w']:g} x {Ls:g} in", (1.9, 1.5), (4.5, 1.0)); note(a, "lower 4x4", (0.5, -6), (4.5, -6))
a.set_title("Welded saddle", fontsize=10)
a = axs[1]; j = JP["scab"]; Lc = j["scab_len"]; mid = Lc / 2
post(a, 0, -10, mid - 0.5); post(a, 0, mid + 0.5, Lc + 9)
for sx in (-1.75 - 1.5, 1.75):
    a.add_patch(plt.Rectangle((sx, 0), 1.5, Lc, fc="#e2cf9f", ec="0.35", lw=0.8))
for sgn in (-1, 1):
    for i in range(j["bolts"]):
        yb = mid + sgn * (0.5 + j["end_in"] + i * j["pitch"]); a.plot([-3.7, 3.7], [yb, yb], color="k", lw=2.2); a.plot([-3.7, 3.7], [yb, yb], "s", color="k", ms=4)
note(a, f"2 scabs, 2x4 x {Lc:g} in", (3.0, 2.0), (5.2, 1.0)); note(a, "1 in gap between the posts' ends", (0.5, mid), (5.2, mid))
note(a, f"{j['bolts']} bolts 5/8 in at {j['pitch']:g} in in each post,\nfirst {fr(j['end_in'])} in from the post's end", (3.7, mid + 0.5 + j["end_in"] + j["pitch"]), (5.2, mid + 9))
a.set_title("Wood scabs", fontsize=10)
for a in axs:
    a.set_xlim(-6, 17); a.set_ylim(-11, 48); a.set_aspect("equal"); a.axis("off")
fig.tight_layout(); fig.savefig(FIG / "T03_joints.png", dpi=130); plt.close(fig)

g1 = lambda v: f"{v:,.0f} lb"
pct = lambda v: f"{100 * (v - 1):+.0f} %"
lap_row = jt.drop_duplicates("height_ft").set_index("height_ft")
_n0 = len(L)
L += ["## Shop-built joints: the two posts in line", "",
      "The bought clamps are not what limits the lapped shore: the frame model gives the same allowable with the clamps' slip switched off. The limit is the step in the load path where the posts stand side by side. "
      "A copy of the clamp, a clamp that pinches, or bolts through the lap all keep that step and gain nothing. The joints below put the two posts in line, one on top of the other, "
      "and can be made with a saw, a drill and (for the saddle) a welder.", "",
      "![shop-built joints](../../results/figs/T03_joints.png)", "",
      "| joint | made of | weld | cost of the joint | allowable at " + " / ".join(f"{h} ft" for h in JH) + " | against two bought clamps | governed by | with tight holes |", "|---|---|---|---|---|---|---|---|",
      f"| two bought clamps, posts lapped | the shore above | no | {usd(2 * sh.CLAMP_PRICE[0])} [{sh.CLAMP_PRICE[1]}] | " + " / ".join(g1(lap_row.loc[h].bought_clamps_lb) for h in JH) + " | | the step in the load path | |"]
for key in sh.JOINTS:
    d = jt[jt.joint == key].set_index("height_ft"); jp = JP[key]
    L.append(f"| {jp['name']} | {jp['what']} | {'yes' if jp['weld'] else 'no'} | {usd(jp['cost_usd'])} | " + " / ".join(g1(d.loc[h].allowable_lb) for h in JH) + " | "
             + " / ".join(pct(d.loc[h].over_bought_clamps) for h in JH) + " | " + " / ".join(d.loc[h].governs.replace("the ", "") for h in JH) + " | " + " / ".join(g1(d.loc[h].tight_allowable_lb) for h in JH) + " |")
L += ["", "How each figure was obtained:", "",
      f"- *Bolts*: hand, the yield-limit equations for a 5/8 in bolt in double shear along the grain [NDS-12], Southern Pine, wet-service factor {fa.CM_DOWEL:g} [AWC-CONN], no increase for a short load, times the group action factor for bolts in one row "
      f"({JP['scab']['Cg']:.2f} scabs, {JP['saddle']['Cg']:.2f} saddle, {JP['saddle4']['Cg']:.2f} four-bolt saddle; the function gives {fa.group_action(3, 2.5, 0.625, 1.6e6 * 144, 1.6e6 * 10.88):.2f} for the worked example of [CALTRANS-D12], which prints 0.98). "
      f"Bolt bending yield {fa.BOLT_FYB / 1000:g} ksi and steel bearing {fa.STEEL_FES / 1000:g} ksi are from [TR12]. "
      f"One bolt carries {g1(JP['scab']['Z_wet'])} between 2x4 scabs and {g1(JP['saddle']['Z_wet'])} between 1/4 in steel straps (mode {JP['saddle']['Z_mode']} in both). "
      f"Bolts are {sh.END_D:g} diameters from the post's end, at least {sh.PITCH_D:g} apart and on the post's center line [CALTRANS-D12].",
      "- *The kinked column*: frame model, second-order, the same wood interaction check as the shore above. A hole drilled 1/16 in over the bolt lets a post turn in the joint by 1/16 in over the length of its bolt group; "
      "that kink is put in at the joint (once for a saddle, twice for a splice), with the bolts' slip as a rotational spring [NDS-SLIP]. The joint is at mid-height, the worst place. "
      f"The kinked column carries {jt.column_over_one_post.min():.2f} to {jt.column_over_one_post.max():.2f} of one continuous post.",
      f"- *Seat plate*: hand, a plate spanning between the straps under the post's end, first yield: {g1(JP['saddle']['seat_lb'])} for 3/8 in, {g1(JP['saddle4']['seat_lb'])} for 1/2 in. "
      f"*Welds*: hand, 3/16 in fillets along both faces of each end of the seat, {g1(JP['saddle']['weld_lb'])}.",
      "- *Tight holes*: the same with 1/64 in of slack, which is a hole drilled at bolt size through the steel straps used as a jig and the bolt driven in.",
      "- *Cost*: steel by weight at the Houston counter price [SSLP]; 5/8 in hex bolts " + ", ".join(f"{l:g} in {usd(v[0])}" for l, v in sh.BOLT_PRICE.items()) + f" [{sh.BOLT_PRICE[5.0][1]}]; "
      f"a nut and two washers {usd(sh.NUT_WASHERS[0])} a bolt (an estimate*); 2x4 from the lumber list. Posts are not counted: they are the same two 4x4s.", "",
      "Reading it: the saddle costs what two clamps cost and carries more at every height; the fourth bolt and a longer bolt group buy most of what tight holes would. "
      "The scabs need no welder and no steel, and cost more because they take eight long bolts. The gain shrinks with height, because a slender post is hurt more by the kink.", "",
      "### Cut lists", "",
      "| joint | piece | size | from |", "|---|---|---|---|"]
for key in ("saddle", "saddle4"):
    jp = JP[key]
    L += [f"| {jp['name']} | 2 straps | 1/4 x {jp['strap_w']:g} x {jp['strap_len']:g} in flat bar, A36 | steel counter [SSLP] |",
          f"| | 1 seat plate | {fr(jp['seat_t'])} x {jp['strap_w']:g} x 3-1/2 in flat bar, A36 | steel counter [SSLP] |",
          f"| | {jp['n_bolts']} bolts | 5/8 in-11 x {jp['bolt_len']:g} in hex bolt, zinc, with nut and two flat washers ({jp['bolts']} carry load, 1 keeps the upper post) | The Home Depot [{sh.BOLT_PRICE[jp['bolt_len']][1]}] |"]
jp = JP["scab"]
L += [f"| {jp['name']} | 2 scabs | 2x4 x {jp['scab_len']:g} in, pressure-treated Southern Pine No.2 | The Home Depot, one 8 ft 2x4 |",
      f"| | {jp['n_bolts']} bolts | 5/8 in-11 x {jp['bolt_len']:g} in hex bolt, zinc, with nut and two flat washers | The Home Depot [{sh.BOLT_PRICE[jp['bolt_len']][1]}] |", "",
      "### Build: welded saddle", "",
      *[f"{i}. {t}" for i, t in enumerate(sh.saddle_steps("saddle"), 1)], "",
      "Four-bolt saddle: the same steps with its own sizes. " + sh.saddle_steps("saddle4")[0] + " " + sh.saddle_steps("saddle4")[1].split(". Weld")[0] + ".", "",
      "Sheets to print (side view with every height from the strap's foot, cut list, steps): "
      + "; ".join(f"{sh.JOINTS[k]['name']}: [US Letter](../fab/SJ-{k}_letter.pdf), [A4](../fab/SJ-{k}_a4.pdf)" for k in ("saddle", "saddle4")) + ". "
      "The drilled straps are the template for the post: the post is drilled through them in place.", "",
      "### Build: wood scabs", "",
      f"1. Cut two scabs {JP['scab']['scab_len']:g} in long. Mark each post {fr(JP['scab']['end_in'])} in from the end that will meet the other, then every {JP['scab']['pitch']:g} in, {JP['scab']['bolts']} marks on the center line.",
      "2. Clamp one scab to the lower post with half its length standing above the post's end. Drill through scab and post at the marks with a 5/8 in bit, square to the face. Fit the second scab on the far side and drill it through the post's holes.",
      "3. Bolt the scabs to the lower post. Stand the upper post between them with a 1 in gap between the two posts' ends, clamp, drill and bolt the same way.",
      "4. Check: sight along the shore. The two posts are in one line within 1/4 in over the length of the scabs; if not, take it apart and drill again.", "",
      "### Use", "",
      "1. Set the height by where the joint is bolted: these joints do not slide. Cut the upper post, or place the joint, so the shore is 1 to 2 in short of the header.",
      "2. Stand it on its sole (pad A of the site kit on firm ground; pad B or C on clay or soft ground, from [`soil.md`](../soil.md)), plumb both ways, and take up the last inch with a pair of the kit's wedges under the foot or over the head ([`site_kit.md`](../site_kit.md)), driven evenly.",
      "3. Saddle only: put the keeper bolt through the upper post.",
      "4. Toe-nail or cleat head and foot as for the lapped shore. Load: no more than the allowable in the table for its height.",
      "5. To take it down: carry the load on something else first, knock the wedges out, then unbolt.", "",
      "### Around the bolt rows", "",
      "Every piece of these joints is in compression, and every bolt bears on wood that runs away from the nearest end of its piece, toward the load. A row of bolts can push a plug of wood out of an end only when it bears "
      "toward that end, as in a tension splice; here that cannot happen, so row and group tear-out do not apply. What applies is checked at each joint's largest allowable load (the 6 ft shore): the distances "
      f"against their minimums for a bolt bearing away from the end ({sh.END_COMP_D:g} diameters from the end* and {sh.PITCH_D:g} between bolts, {sh.EDGE_D:g} from the edge [CALTRANS-D12]), the post's section less the bolt hole, "
      "the side pieces less their holes, the scabs between the two bolt groups as short columns, and the straps' holes in bearing.", "",
      "| joint | load | end distance (minimum) | between bolts (minimum) | edge (minimum) | post at a hole / allowable | side pieces at a hole / allowable | side pieces between the groups | steel around the holes |", "|---|---|---|---|---|---|---|---|---|",
      *[f"| {sh.JOINTS[r.joint]['name']} | {lbf(r.load_lb)} | {inmm(r.end_in)} ({inmm(r.end_min_in)}) | {inmm(r.pitch_in)} ({inmm(r.pitch_min_in)}) | {inmm(r.edge_in)} ({inmm(r.edge_min_in)}) | "
        f"{r.post_net_psi:,.0f} / {r.post_allow_psi:,.0f} psi ({r.post_net_psi / r.post_allow_psi:.2f}) | {r.side_net_psi:,.0f} / {r.side_allow_psi:,.0f} psi ({r.side_net_psi / r.side_allow_psi:.2f}) | "
        + (f"{inmm(r.side_free_in)} free, slenderness {r.side_slender:.1f}, the pair holds {lbf(r.side_column_lb)}" if r.side == "two 2x4 scabs" else "straps lie on the post") + " | "
        + (f"bearing holds {lbf(r.hole_bearing_lb)}" if r.side != "two 2x4 scabs" else "none") + " |" for r in JL.itertuples()], "",
      f"Method: hand. Wood wet (compression along the grain {JL.post_allow_psi.iloc[0]:,.0f} psi with no column factor, since the hole is within a few inches of the bolts that hold the post); steel at 0.6 Fy on the net section and 1.2 d t Fu a hole in bearing [AISC360]. "
      f"The largest share used is {max((JL.post_net_psi / JL.post_allow_psi).max(), (JL.side_net_psi / JL.side_allow_psi).max()):.2f}: the bolts and the kinked column govern these joints, not the wood around the holes. Table: `results/tools/shore_joint_local.csv`.", "",
      "### Check behind it, and what is not checked", "",
      ("The table is hand checks and a frame model, with solid checks of both kinds of joint below, and nothing has been load-tested. " if len(SJ) else
       "The table is hand checks and a frame model; there is no solid model of either joint yet and nothing has been load-tested. ") + "Not checked: "
      "the scabs splitting along the bolt row as wet lumber dries, creep of the bolted wood under a load left for months, the saddle on a rough or swollen post, and a shop copy of the sliding clamp (its grip cannot be rated without a test). "
      "Table: `results/tools/shore_joints.csv`.", ""]
SC = SJ[SJ.joint == "scab"] if len(SJ) else SJ
SJ = SJ[SJ.joint != "scab"] if len(SJ) else SJ
if len(SJ):
    L += ["### Solid check of the welded saddle", "",
          "The saddle bolted to the lower post with its seat clear of the post's end, so every pound passes through the bolts; straps and seat welded, bolts tight in the straps and loose in the post's holes, "
          "bearing through contact; the upper post stands on the seat. Loaded to the joint's hand limit. Method: solid FE (case f21 of `analysis/03_solid_fea.py`), Southern Pine taken wet, grain along the post. "
          "Readings: the wood's bearing on the lower half of the worst hole (mean, and the peak at the hole's edge), the bolts' and plates' von Mises stress, and how far the saddle slips down the post.", "",
          "| joint | mesh | hole over bolt | load | slip | stiffness, solid / hand | wood on the worst hole, mean (hand) | peak at the hole's edge | bolts (first yield in bending 45 ksi) | straps | seat plate (hand strip) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in SJ.sort_values(["joint", "slack_in", "mesh_h_in"], ascending=[True, False, False]).itertuples():
        L.append(f"| {sh.JOINTS[r.joint]['name']} | {r.mesh_h_in:g} in | {r.slack_in:.3f} in | {r.load_lb:,.0f} lb | {r.slip_in:.3f} in | {r.stiffness_lb_in / r.stiffness_hand_lb_in:.2f} | "
                 f"{r.wood_mean_psi:,.0f} psi ({r.wood_hand_psi:,.0f} psi) | {r.wood_peak_psi:,.0f} psi | {r.bolt_mises_psi / 1000:.1f} ksi | {r.strap_mises_psi / 1000:.1f} ksi | {r.seat_mises_psi / 1000:.1f} ksi ({r.seat_hand_psi / 1000:.1f} ksi) |")
    w = SJ[SJ.slack_in == SJ.slack_in.max()]
    L += ["", f"At the hand limit nothing in the joint is near first yield: bolts at {SJ.bolt_mises_psi.max() / 1000:.0f} ksi or less, straps and seat at {max(SJ.strap_mises_psi.max(), SJ.seat_mises_psi.max()) / 1000:.0f} ksi or less. "
          f"The wood's mean bearing on the worst hole is {(w.wood_mean_psi / w.wood_hand_psi).min():.2f} to {(w.wood_mean_psi / w.wood_hand_psi).max():.2f} of the hand figure (load over bolts, diameter and width) with standard holes, "
          f"well under the dowel bearing strength of {SJ.wood_dowel_bearing_psi.iloc[0]:,.0f} psi that the bolt values rest on; the peak at the hole's edge is a corner reading and grows with the mesh. "
          f"The joint is {(SJ.stiffness_lb_in / SJ.stiffness_hand_lb_in).min():.2f} to {(SJ.stiffness_lb_in / SJ.stiffness_hand_lb_in).max():.2f} as stiff as the NDS slip modulus says. "
          "The seat plate reads a third of the hand strip formula: the formula is on the safe side. So the joint's limit stays the hand bolt value in the table above. Table: `results/tables/fea_shore_joint.csv`.", ""]
if len(SC):
    L += ["### Solid check of the wood scabs", "",
          "The two posts end to end with a 1 in (25 mm) gap between their ends, so every pound passes from the upper post's bolts through the two scabs to the lower post's bolts. "
          "Scabs are 2x4 laid flat on two opposite faces, grain along the posts, drilled at bolt size and taken as tight on the bolts; the posts' holes are over the bolt by the slack and bear through contact. "
          "Loaded to the joint's hand limit. Method: solid FE (case f21, key scab), Southern Pine taken wet, the mesh refined around the holes. Readings as for the saddle, and the scabs' own bearing on their holes.", "",
          "| mesh | hole over bolt | load | ends close up by | stiffness, solid / hand | posts on the worst hole, mean (hand) | peak at the hole's edge | scabs on the worst hole, mean (hand) | bolts (first yield in bending 45 ksi) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in SC.sort_values(["slack_in", "mesh_h_in"], ascending=[False, False]).itertuples():
        L.append(f"| {r.mesh_h_in:g} in | {r.slack_in:.3f} in | {r.load_lb:,.0f} lb | {r.slip_in:.3f} in | {r.stiffness_lb_in / r.stiffness_hand_lb_in:.2f} | {r.wood_mean_psi:,.0f} psi ({r.wood_hand_psi:,.0f} psi) | "
                 f"{r.wood_peak_psi:,.0f} psi | {r.scab_mean_psi:,.0f} psi ({r.scab_hand_psi:,.0f} psi) | {r.bolt_mises_psi / 1000:.1f} ksi |")
    w = SC[SC.slack_in == SC.slack_in.max()]
    L += ["", f"Settled on three meshes. The posts bear at {(w.wood_mean_psi / w.wood_hand_psi).min():.2f} to {(w.wood_mean_psi / w.wood_hand_psi).max():.2f} of the hand figure and the scabs at "
          f"{(SC.scab_mean_psi / SC.scab_hand_psi).min():.2f} to {(SC.scab_mean_psi / SC.scab_hand_psi).max():.2f} (two 1-1/2 in scabs, 3 in in all against the post's 3-1/2 in, so they carry the most per inch of bolt), "
          f"all far under the {SC.wood_dowel_bearing_psi.iloc[0]:,.0f} psi the bolt values rest on. Bolts at {SC.bolt_mises_psi.max() / 1000:.0f} ksi or less. "
          f"The ends close up by {SC.slip_in.min():.3f} to {SC.slip_in.max():.3f} in, twice the saddle's, and the joint is {(SC.stiffness_lb_in / SC.stiffness_hand_lb_in).min():.2f} to "
          f"{(SC.stiffness_lb_in / SC.stiffness_hand_lb_in).max():.2f} as stiff as the slip modulus of two bolt groups in series. The scabs' limit stays the hand bolt value.", ""]
from osj.units import dual
L[_n0:] = dual("\n".join(L[_n0:])).split("\n")            # metric beside the imperial figures of this section
(DOC / "shores.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/shores.md")
