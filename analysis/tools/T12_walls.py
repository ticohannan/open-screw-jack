# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T12 - Holding a wall's load: a ledger on leaning posts, and a temporary stud wall
# Run from the repo root:  `python analysis/tools/T12_walls.py`  (after `09_mcilhenny.py`, `T01_fasteners.py` and `T11_repairs.py`)
# Writes `docs/tools/ledger_posts.md`, `docs/tools/temp_wall.md`, `results/tools/ledger_posts.csv`, `results/tools/temp_wall_*.csv`
# and two figures.
#
# Formulas in `osj/tools/walls.py`. Hand calculation, not tested.

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from osj import house as hs, cost
from osj.kit import inch, lbf
from osj.plotstyle import use, MUTED, INK2
from osj.tools import walls as wl, repairs as rp
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
H = hs.House(); dem = json.loads((ROOT / "results/tables/mcilhenny_demand.json").read_text())
W_LEDGER = dem["top_plate_with_wall_plf"]          # roof, ceiling and wall hung from the ledger
W_DEAD = dem["top_plate_line_plf"]                 # roof and ceiling on a temporary wall
W_ROOF = W_DEAD + H.roof_live * (H.width_ft / 2 + H.overhang_ft)      # the same with the roof's live load on it
WALL_H = H.wall_height_ft * 12.0
POST_SP, LEDGER_H, WALL_LEN = 48.0, 84.0, 24.0
plf = lambda v: f"{v:,.0f} lb/ft ({v * 0.01459:.2f} kN/m)"
psi = lambda v: f"{v:,.0f} psi ({v * 0.006895:.1f} MPa)"
usd = lambda v: f"${v:,.2f}"
price = lambda size: cost.LUMBER[size][0][1]

# %% [markdown]
# ## Ledger on leaning posts

# %%
lift = W_LEDGER * POST_SP / 12.0
prow = [wl.post(lift, a, LEDGER_H) for a in wl.ANGLES]
for r in prow:
    r["stud_psi"] = wl.stud_push(r["push"], LEDGER_H, WALL_H, POST_SP / 16.0)
posts = pd.DataFrame(prow); posts.to_csv(TAB / "ledger_posts.csv", index=False)
led = pd.read_csv(TAB / "fastener_ledger.csv"); lr = led[(led.ledger == "2x10 on edge") & (led.stud_spacing_in == 16) & (led.post_spacing_in == POST_SP)].iloc[0]
n_posts = int(WALL_LEN * 12 / POST_SP) + 1; n_studs = int(WALL_LEN * 12 / 16) + 1

use(); fig, ax = plt.subplots(figsize=(6.4, 5.6)); a80 = math.radians(80); foot_x = LEDGER_H / math.tan(a80) + 5.5
ax.plot([-20, 70], [0, 0], color=MUTED, lw=1.0)
ax.add_patch(Rectangle((0, 14), 3.5, WALL_H, fc="#eef0f3", ec="k", lw=0.8)); ax.add_patch(Rectangle((-1, 8), 5.5, 6, fc="#c9a27a", ec="k", lw=0.8, hatch="//"))
ax.add_patch(Rectangle((3.5, 14 + LEDGER_H - 9.25), 1.5, 9.25, fc="#d9b48a", ec="k", lw=0.9))
ax.add_patch(Polygon([(5.0, 14 + LEDGER_H - 9.25), (8.5, 14 + LEDGER_H - 9.25), (foot_x + 3.5, 3), (foot_x, 3)], fc="#e7c79a", ec="k", lw=0.9))
ax.add_patch(Rectangle((foot_x - 14, 0), 34, 3, fc="#d9b48a", ec="k", lw=0.8)); ax.add_patch(Rectangle((foot_x + 4, 3), 10, 1.5, fc="#b98d5e", ec="k", lw=0.8))
for t, xy, xt in (("1 ledger, 2x10 on edge,\n   nailed to every stud", (5, 14 + LEDGER_H - 4), (22, 14 + LEDGER_H + 10)), ("2 post, 4x4, top cut to seat\n   under the ledger", (14, 60), (30, 66)),
                  ("3 sole, 2x10 flat", (foot_x + 16, 1.5), (foot_x + 18, 22)), ("4 cleat, nailed behind the foot", (foot_x + 9, 4), (foot_x + 18, 12)),
                  ("sill being replaced", (1.5, 10), (-19, 30)), ("wall (studs)", (1.5, 110), (-19, 122))):
    ax.annotate(t, xy, xt, fontsize=8.5, color=INK2, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.set_xlim(-22, 82); ax.set_ylim(-4, 14 + WALL_H + 6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Ledger on a leaning post at 80 degrees (section through the wall)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T12_ledger_posts.png", dpi=130); plt.close(fig)

p80 = posts[posts.angle == 80].iloc[0]
L = ["# A ledger on leaning posts", "",
     "Written by `analysis/tools/T12_walls.py`. Formulas: `osj/tools/walls.py`, `osj/tools/fasteners.py`. Hand calculation, not tested.", "",
     f"A ledger is a board nailed across the studs of a wall; posts under it lift the wall, with the roof and ceiling it carries, off a sill that is being replaced. For the worked house the ledger carries {plf(W_LEDGER)} "
     f"([`mcilhenny.md`](../mcilhenny.md)); posts every {POST_SP / 12:g} ft lift {lbf(lift)} each. The nails of the ledger are on [`fasteners.md`](fasteners.md); this page is the posts.", "",
     "![ledger](../../results/figs/T12_ledger_posts.png)", "",
     "## The post at each lean", "",
     f"A 4x4 post from a sole on the ground to the ledger {inch(LEDGER_H)} above it. A post that leans pushes the wall inward at the ledger and its own foot outward by the same force.", "",
     "| angle from the ground | post length | load along the post | post as a column holds | push on the wall and at the foot | friction needed at the foot | 16d nails in the cleat | bending in each stud from the push |", "|---|---|---|---|---|---|---|---|"]
for r in posts.itertuples():
    L.append(f"| {r.angle} deg | {inch(round(r.length))} | {lbf(r.along)} | {lbf(r.column)} | {lbf(r.push)} | {r.friction_needed:.2f} | {r.cleat_nails} | {psi(r.stud_psi)} |")
L += ["", f"- Method: statics of a two-force member; the post as a column by the wood column formula, wet wood (slenderness {posts.slender.min():.0f} to {posts.slender.max():.0f}, limit {wl.SLENDER_MAX:g} [NDS-SLENDER]*); "
      f"the post's cut top bearing on the ledger's {inch(1.5)} edge holds {lbf(posts.seat.min())} or more; cleat nails at {lbf(p80.nail_Z)} each; the push shared by the {POST_SP / 16:g} studs between posts, each held at the floor and the ceiling.",
      f"- Keep the posts at 80 degrees or steeper. At 80 degrees the foot needs a friction of {p80.friction_needed:.2f}, which wet wood on soil cannot be trusted for ([`sliding.md`](sliding.md)): always nail the cleat.",
      "- The inward push has to go somewhere: the ceiling joists and the floor take it at the top and bottom of the studs. A wall with its ceiling removed or its studs cut gets posts on both faces, leaning toward each other.",
      f"- The ledger: 2x10 on edge, {int(lr.nails_needed_wet)} x 16d into every stud at 16 in with posts every {POST_SP / 12:g} ft (wet wood; [`fasteners.md`](fasteners.md)); ledger bending {psi(lr.ledger_psi)} of {psi(lr.ledger_allow_psi)}.", "",
      f"## Cut list: {WALL_LEN:g} ft of wall", "",
      "| # | piece | size | count | where bought |", "|---|---|---|---|---|",
      f"| 1 | ledger | 2x10 Southern Pine No.2, 12 ft, butted over a stud | 2 | Home Depot or a lumber yard (price not read) |",
      f"| 2 | post | 4x4 Southern Pine No.2, 8 ft, cut to {inch(round(p80.length))} long-point with the top seated | {n_posts} | Home Depot, {usd(price('4x4'))} each |",
      f"| 3 | sole | 2x10, 3 ft, flat on leveled ground, one under each post | {n_posts} | the same |",
      f"| 4 | cleat | 2x4, 10 in, nailed to the sole behind the post's foot with {int(p80.cleat_nails) + 2} x 16d | {n_posts} | Home Depot, cut from {math.ceil(n_posts * 10 / 96)} x 8 ft at {usd(price('2x4'))} |",
      f"| 5 | wedges | a pair of 2x4 wedges 12 in long under each post's foot | {n_posts} pairs | cut on site ([`sliding.md`](sliding.md)) |",
      f"| 6 | nails | 16d common | {n_studs * int(lr.nails_needed_wet) + n_posts * (int(p80.cleat_nails) + 2 + 4)} | Home Depot |", "",
      "## Build steps", "",
      "1. Find the studs. Snap a level line for the ledger's top, high enough to work under and below any window sill.",
      f"2. Nail the ledger to every stud with {int(lr.nails_needed_wet)} x 16d, through the siding into the stud, joints over a stud.",
      "3. Lay the soles on firm leveled ground; on soft clay size them from [`soil.md`](../soil.md).",
      "4. Cut each post with its top seated under the ledger and its foot square on the sole at 80 degrees or steeper. Stand it, nail the cleat behind the foot, toe-nail the top to the ledger.",
      "5. Drive the wedge pairs under the feet a little at a time along the wall, every post the same, until the wall just lifts off the sill. Nail the wedges.", "",
      "## Use steps", "",
      "1. Lift only enough to free the sill: about 1/8 in (3 mm). Watch the plaster and the window heads.",
      "2. Replace the sill in lengths of two post bays at a time, never the whole wall open at once.",
      "3. Check the wedges and cleats each morning and after rain; let down in the reverse order, a little at a time.", "",
      "## Limits", "",
      "- The wall is taken as sound above the ledger: rotten stud feet are cut off and sistered first ([`repairs.md`](repairs.md)).",
      "- Wind on the wall while it hangs on posts is on [`wind.md`](wind.md); these posts are not rakers.",
      "- Values marked * are written from memory. Not built, no test."]
(DOC / "ledger_posts.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/ledger_posts.md")

# %% [markdown]
# ## Temporary stud wall

# %%
srow = []
for h in (96.0, WALL_H):
    for br in (0, 1, 2):
        r = wl.stud(h, br)
        for sp in (16.0, 24.0):
            srow.append(dict(height_in=h, braces=br, spacing_in=sp, slender=r["slender"], slender_ok=r["slender_ok"], allow_lb=r["allow"], governs=r["governs"],
                             line_allow_plf=r["allow"] / sp * 12.0, dead_ok=r["slender_ok"] and r["allow"] / sp * 12 >= W_DEAD, roof_ok=r["slender_ok"] and r["allow"] / sp * 12 >= W_ROOF))
studs = pd.DataFrame(srow); studs.to_csv(TAB / "temp_wall_studs.csv", index=False)
frow = []
for size in ("2x8", "2x10"):
    for a in (0.0, 24.0, 36.0, 48.0):
        for nm, w in (("dead", W_DEAD), ("with roof live load", W_ROOF)):
            r = wl.floor_joist(size, H.width_ft / 2, 16.0, w, a, H.floor_dead, H.contents)
            frow.append(dict(joist=size, from_support_in=a, load=nm, line_plf=w, bend=r["bend"], shear=r["shear"]))
floor = pd.DataFrame(frow); floor.to_csv(TAB / "temp_wall_floor.csv", index=False)
tp = wl.top_plate(W_ROOF * 16 / 12.0, 24.0)

fig, ax = plt.subplots(figsize=(8.4, 4.4)); n = 7
ax.add_patch(Rectangle((0, 0), 96, 1.5, fc="#d9b48a", ec="k", lw=0.8)); ax.add_patch(Rectangle((0, WALL_H - 3), 96, 3, fc="#d9b48a", ec="k", lw=0.8))
for i in range(n):
    ax.add_patch(Rectangle((i * 16 - (0 if i == 0 else 0.75) + (0 if i else 0), 1.5), 1.5, WALL_H - 4.5, fc="#f0dcc0", ec="k", lw=0.7))
ax.add_patch(Rectangle((0, WALL_H / 2 - 1.75), 96, 3.5, fc="#e7c79a", ec="k", lw=0.7, alpha=0.9))
ax.plot([2, 94], [3, WALL_H - 5], color="#8c6239", lw=3, alpha=0.8)
for x in range(4, 96, 16):
    ax.add_patch(Rectangle((x, WALL_H), 1.5, 7, fc="#eef0f3", ec="k", lw=0.6))
for t, xy, xt in (("1 bottom plate, 2x4", (90, 0.75), (104, 6)), ("2 studs, 2x4 at 16 in", (80.75, 30), (104, 30)), ("3 blocking row at mid height", (90, WALL_H / 2), (104, WALL_H / 2)),
                  ("4 brace, 1x4 or 2x4, nailed\n   to every stud", (70, 3 + (WALL_H - 8) * 68 / 92), (104, 84)), ("5 top plate, two 2x4", (90, WALL_H - 1.5), (104, WALL_H - 4)), ("ceiling joists", (84.75, WALL_H + 4), (104, WALL_H + 8))):
    ax.annotate(t, xy, xt, fontsize=8.5, color=INK2, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.set_xlim(-4, 170); ax.set_ylim(-4, WALL_H + 14); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Temporary stud wall under the ceiling joists (8 ft of its length)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T12_temp_wall.png", dpi=130); plt.close(fig)

pick = studs[(studs.height_in == WALL_H) & (studs.braces == 1) & (studs.spacing_in == 16)].iloc[0]
n_st = int(WALL_LEN * 12 / 16) + 1; stud_len = math.ceil(wl.stud(WALL_H)["length"] / 12) * 12
L = ["# A temporary stud wall", "",
     "Written by `analysis/tools/T12_walls.py`. Formulas: `osj/tools/walls.py`. Hand calculation, not tested.", "",
     f"A temporary wall stands under the ceiling joists a few feet inside a bearing wall and carries the ceiling and roof while that wall, its plate or its sill is opened. For the worked house the line carries {plf(W_DEAD)} "
     f"of dead weight, {plf(W_ROOF)} with the roof's live load on it ([`mcilhenny.md`](../mcilhenny.md)).", "",
     "![temporary wall](../../results/figs/T12_temp_wall.png)", "",
     "## The studs", "",
     f"2x4 Southern Pine No.2 studs between one bottom plate and a double top plate, dry wood. A 2x4 is slender its narrow way: without a row of blocking or a nailed brace it is past the slenderness a wood column is allowed ({wl.SLENDER_MAX:g} [NDS-SLENDER]*).", "",
     "| wall height | rows of blocking | slenderness | allowed | one stud holds | set by | line held at 16 in | line held at 24 in | carries the dead load | carries it with roof live load |", "|---|---|---|---|---|---|---|---|---|---|"]
for (h, br), g in studs.groupby(["height_in", "braces"]):
    a, b = g[g.spacing_in == 16].iloc[0], g[g.spacing_in == 24].iloc[0]; yn = lambda v: "yes" if v else "no"
    L.append(f"| {inch(h)} | {int(br)} | {a.slender:.0f} | {yn(a.slender_ok)} | {lbf(a.allow_lb)} | {a.governs} | {plf(a.line_allow_plf)} | {plf(b.line_allow_plf)} | {yn(a.dead_ok)} / {yn(b.dead_ok)} | {yn(a.roof_ok)} / {yn(b.roof_ok)} |")
L += ["", "The last two columns are for studs at 16 in / 24 in. Method: the wood column formula each way, and crushing of the plate under the stud's end.", "",
      f"- With one row of blocking the studs are far stronger than the load ({lbf(pick.allow_lb)} a stud against {lbf(W_ROOF * 16 / 12)}). The wall is governed by staying upright and by what it stands on, not by the studs.",
      f"- Top plate: two 2x4 laid flat, a joist landing midway between studs at 24 in bends it to {psi(tp)}, against {psi(hs.FB['2x4'])} allowable.", "",
      "## The floor under it", "",
      f"The wall's bottom plate loads the floor joists (16 in apart, spanning {H.width_ft / 2:g} ft to the middle beam in the worked house) at its distance from the outside beam. Floor taken with its dead weight and {H.contents:g} psf of contents, not a full live load, while the work goes on.", "",
      "| floor joist | wall's distance from the beam | bending / allowable, dead | bending / allowable, with roof live load | shear / allowable, with roof live load |", "|---|---|---|---|---|"]
for (j, a), g in floor.groupby(["joist", "from_support_in"], sort=False):
    d_, r_ = g[g.load == "dead"].iloc[0], g[g.load != "dead"].iloc[0]
    L.append(f"| {j} | {inch(a) if a else 'over the beam'} | {d_.bend:.2f} | {r_.bend:.2f}{' **over**' if r_.bend > 1 else ''} | {r_.shear:.2f} |")
worst8 = floor[(floor.joist == "2x8") & (floor.load != "dead")]
L += ["", f"- On 2x8 floor joists the wall is within the joists' strength only close to the beam: with the roof's live load it is over at {inch(float(worst8[worst8.bend > 1].from_support_in.min()))} and beyond. "
      "Set the wall as close to the beam as the work allows, or put a line of cribs or shores ([`cribs.md`](cribs.md), [`shores.md`](shores.md)) under the floor joists below it.",
      "- A floor that is itself on jacks is not a base for a temporary wall: carry the wall's line down to the ground first.", "",
      f"## Cut list: {WALL_LEN:g} ft of wall, {inch(WALL_H)} high", "",
      "| # | piece | size | count | where bought |", "|---|---|---|---|---|",
      f"| 1 | bottom plate | 2x4, 12 ft | 2 | Home Depot (8 ft is {usd(price('2x4'))}; longer lengths not priced) |",
      f"| 2 | studs | 2x4 Southern Pine No.2, {stud_len // 12} ft, cut to {inch(wl.stud(WALL_H)['length'] - 0.25)} | {n_st} | the same |",
      f"| 3 | blocking | 2x4, 14-1/2 in, one between each pair of studs at mid height | {n_st - 1} | cut from {math.ceil((n_st - 1) * 14.5 / 96)} x 8 ft |",
      "| 4 | brace | 1x4 or 2x4, 12 ft, nailed flat across the studs corner to corner, one each way | 2 | the same |",
      "| 5 | top plate | 2x4, 12 ft, two layers with joints staggered | 4 | the same |",
      f"| 6 | shims | pairs of wood shingle shims over each stud | {n_st} pairs | Home Depot |",
      f"| 7 | nails | 16d common for plates and studs, 8d for braces and blocking | about {n_st * 8 + 60} | Home Depot |", "",
      "## Build steps", "",
      "1. Mark the wall's line on the floor and the ceiling, parallel to the bearing wall, across the joists, as near the beam below as the work allows.",
      "2. Lay a strip of plywood or carpet under the bottom plate to save the floor; nail the double top plate together.",
      f"3. Cut the studs 1/4 in short ({inch(wl.stud(WALL_H)['length'] - 0.25)}). Frame the wall flat on the floor: studs at 16 in, blocking row at mid height, then tilt it up under the ceiling joists.",
      "4. Plumb it. Drive a pair of shims over every stud between the top plate and the ceiling until snug: tight enough to carry, not so tight the ceiling lifts.",
      "5. Nail the braces across the studs in both directions; tack the top plate to the ceiling joists and the bottom plate to the floor so nothing can walk.", "",
      "## Use steps", "",
      "1. Before opening the bearing wall, go along the shims: every one snug.",
      "2. Keep people and stored material off the roof and out of the attic while the wall carries it; the with-roof-load columns above are for a roof someone must walk on.",
      "3. Take it down only after the permanent wall carries again: back the shims out along the wall a little at a time.", "",
      "## Limits", "",
      "- The roof is taken to come down through the ceiling joists at the wall plate; a roof with purlin braces or a ridge beam has other load paths to find first.",
      "- Sideways strength is by the braces and the ceiling, by rule, not calculated. Wind on a house with a bearing wall open is on [`wind.md`](wind.md).",
      "- Values marked * are written from memory. Not built, no test."]
(DOC / "temp_wall.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/temp_wall.md")
