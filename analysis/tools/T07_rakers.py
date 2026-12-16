# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T07 - Raker shores against a wall
# Run from the repo root:  `python analysis/tools/T07_rakers.py`
# Writes `docs/tools/rakers.md`, `results/tools/raker_*.csv` and `results/figs/T07_raker.png`.
#
# A raker is a sloping 4x4 from a sole on the ground to a plate on a wall. It holds a wall against a sideways push
# while its foot or sill is rebuilt. Calculated, not tested. Formulas in `osj/tools/rakers.py`; nail values from
# `osj/tools/fasteners.py`, the raker as a column from `osj/tools/shores.py`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
from osj import cost
from osj.drawings import frac
from osj.plotstyle import use, MUTED, INK2
from osj.tools.fmt import lb as lbf
from osj.tools import rakers as rk, fasteners as fa, needles as nd
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
MM = 25.4
usd = lambda v: f"${v:,.2f}"
inmm = lambda x: f"{frac(round(x * 16) / 16)} in ({x * MM:.0f} mm)"
ftm = lambda v: f"{v:g} ft ({v * 0.3048:.2f} m)"
HEIGHTS = (4.0, 6.0, 8.0)        # ft, insertion point above the sole

# %% [markdown]
# ## What one raker holds
# The horizontal push at the insertion point that each part may take, for three heights and two angles.

# %%
rows, lrows = [], []
for h in HEIGHTS:
    for deg in (60, 45):
        c = rk.check(h, deg)
        rows.append(dict(height_ft=h, angle_deg=deg, raker_in=c["length_in"], rule_in=c["rule_in"], run_in=c["run_in"], holds_lb=c["H_allow"], governs=c["governs"],
                         along_raker_lb=c["along_raker"], uplift_lb=c["uplift"], friction_needed=c["friction_needed"], needs_brace=c["needs_brace"],
                         share_of_dhs=c["H_allow"] / rk.DHS_RATING, dry_lb=rk.check(h, deg, wet=False)["H_allow"]))
        for nm, v in c["limits"].items():
            lrows.append(dict(height_ft=h, angle_deg=deg, part=nm, holds_lb=v, governs=nm == c["governs"]))
tab = pd.DataFrame(rows); tab.to_csv(TAB / "raker_holds.csv", index=False)
lim = pd.DataFrame(lrows); lim.to_csv(TAB / "raker_limits.csv", index=False)
print(tab.to_string(index=False))

# %% [markdown]
# ## Check: statics of the triangle
# The raker's axial force and the uplift on the wall plate from `rakers.check`, against a direct solution of the
# three-force triangle at the insertion point.

# %%
c = rk.check(8.0, 60); H = c["H_allow"]; a = math.radians(60)
import numpy as np
sol = np.linalg.solve(np.array([[math.cos(a), 0.0], [math.sin(a), -1.0]]), np.array([H, 0.0]))     # raker force N, plate uplift V: N cos = H, N sin = V
chk = pd.DataFrame([dict(quantity="force along the raker, lb", formula=c["along_raker"], solved=sol[0], ratio=c["along_raker"] / sol[0]),
                    dict(quantity="uplift on the wall plate, lb", formula=c["uplift"], solved=sol[1], ratio=c["uplift"] / sol[1])])
chk.to_csv(TAB / "raker_statics_check.csv", index=False); assert abs(chk.ratio - 1).max() < 1e-9

# %% [markdown]
# ## Cut list and cost, 6 ft at 60 degrees

# %%
EX_H = 6.0
P = pd.DataFrame(rk.pieces(EX_H, 60)); P.to_csv(TAB / "raker_pieces.csv", index=False)
buy = []
for stock, g in P[P.cut_in > 0].groupby("stock", sort=False):
    sticks = rk.LUMBER[stock]; need = sorted([r.cut_in for r in g.itertuples() for _ in range(r.qty)], reverse=True)
    n = 0; tot = 0.0; lens = []
    for cut in need:                                                 # first fit into sticks of the shortest length that takes the cut
        for i, (Ls, left) in enumerate(lens):
            if left >= cut:
                lens[i] = (Ls, left - cut); break
        else:
            Ls, price, status, tag = next((s for s in sticks if s[0] >= cut), sticks[-1])
            lens.append((Ls, Ls - cut)); tot += price; n += 1
    buy.append(dict(stock=stock, sticks=n, lengths=", ".join(f"{int(l[0] / 12)} ft" for l in lens), cost=tot, status="estimate" if any(l[0] > 96 and stock == "2x6" for l in lens) else sticks[0][2], source=sticks[0][3]))
buy = pd.DataFrame(buy); buy.to_csv(TAB / "raker_buy.csv", index=False)

# %% [markdown]
# ## Drawing

# %%
use()
fig, ax = plt.subplots(figsize=(8.5, 5.6))
h = 96.0; a = math.radians(60); run = h / math.tan(a); W = "#d9c7a3"
ax.add_patch(Rectangle((-7, -3.5), 5.5, h + 44, fc="#efe6d2", ec=INK2, lw=0.8)); ax.text(-4.2, h * 0.7, "wall", ha="center", fontsize=8, color=INK2, rotation=90)
ax.add_patch(Rectangle((-1.5, 0), 1.5, h + 36, fc=W, ec=INK2, lw=1.0)); ax.text(4.5, h * 0.22, "wall plate", ha="center", va="center", fontsize=7.5, color=INK2, rotation=90)
ax.add_patch(Rectangle((-1.5, -3.5), run + 36 + 1.5, 3.5, fc=W, ec=INK2, lw=1.0)); ax.text(run * 0.45, -1.75, "sole", ha="center", va="center", fontsize=7.5, color=INK2)
d = 3.5; ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
p0 = (run, 0.0); p1 = (0.0, h)
ax.add_patch(Polygon([(p0[0] - d / uy, 0), (p0[0], 0), (0, h), (0, h - d / ux)], closed=True, fc=W, ec=INK2, lw=1.0))
ax.text(run * 0.52, h * 0.44, "raker", fontsize=8, color=INK2, rotation=-60, ha="center", va="center")
ax.add_patch(Rectangle((0, h), 1.5, 30, fc="#c9b68f", ec=INK2, lw=0.8)); ax.text(3.0, h + 15, f"top cleat, {rk.TOP[60][1]} nails", fontsize=7.5, color=INK2, va="center")
ax.add_patch(Rectangle((run + 4, 0), 24, 1.5, fc="#c9b68f", ec=INK2, lw=0.8)); ax.text(run + 16, 3.4, f"bottom cleat, {rk.BOTTOM[1]} nails", fontsize=7.5, color=INK2, ha="center")
ax.add_patch(Polygon([(run, 0), (run + 4, 0), (run + 4, 1.5)], closed=True, fc="#8a6f3c", ec=INK2, lw=0.6)); ax.text(run + 1, -7.5, "wedges", fontsize=7.5, color=INK2, ha="center")
for xs in (run + 30, run + 34):
    ax.plot([xs, xs + 3], [2, -26], color="#4a4f58", lw=2.2)
ax.text(run + 38, -20, "stakes or pickets\nhold the sole", fontsize=7.5, color=INK2)
ax.plot([-20, run + 70], [-3.5, -3.5], color=MUTED, lw=0.8)
ax.annotate("", (-22, h), (-7.5, h), arrowprops=dict(arrowstyle="<-", color="#e34948", lw=1.4)); ax.text(-16, h + 3, "push", fontsize=8, color="#e34948", ha="right")
ax.text(run - 22, 4, "60 deg", fontsize=7.5, color=INK2)
ax.annotate("", (-18, 0), (-18, h), arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.8)); ax.text(-19.5, h / 2, "insertion height", rotation=90, va="center", ha="right", fontsize=7.5, color=INK2)
ax.set_xlim(-34, run + 80); ax.set_ylim(-32, h + 44); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(FIG / "T07_raker.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## The page

# %%
r8 = tab[(tab.height_ft == 8.0) & (tab.angle_deg == 60)].iloc[0]
L = ["# Raker shores against a wall", "",
     "A raker is a sloping 4x4 from a sole on the ground to a plate on a wall. It holds a wall that leans or has lost its footing against a sideways push while the sill or the foot of the wall is rebuilt; "
     "the jacks push up, a raker pushes across. Layout after the solid-sole raker of [DHS-BIPS08]. Calculated, not tested. Written by `analysis/tools/T07_rakers.py`; formulas in `osj/tools/rakers.py`.", "",
     "![raker shore](../../results/figs/T07_raker.png)", "",
     "## What one raker holds", "",
     f"The horizontal push at the insertion point that the weakest part may take. Method: hand, the three forces at the insertion point (push, raker, wall plate) and each joint in turn. "
     f"Nails: {rk.NAIL} through a 2x4 cleat, yield-limit value {lbf(rk.check(8.0, 60, wet=False)['nail_Z'])} each [NDS-12], times {fa.CM_DOWEL:g} for wet wood [AWC-CONN], no increase for a short load. "
     f"Raker: a 4x4 column of its own length by the NDS column formula, wet (`shores._post_limits`). The wall plate is a {rk.PLATE} laid flat on the wall over a stud and nailed to it every {inmm(rk.PLATE_NAIL_PITCH)}; "
     "the siding between plate and stud is not counted as a gap. Raker and sole are Southern Pine No.2 4x4.", "",
     "| insertion height | angle | raker length | sole's run | one raker holds | set by | force along the raker | uplift on the wall plate | of the published 2,500 lb | same, dry wood |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in tab.itertuples():
    L.append(f"| {ftm(r.height_ft)} | {r.angle_deg} deg | {inmm(r.raker_in)}{' (brace at mid length)' if r.needs_brace else ''} | {inmm(r.run_in)} | {lbf(r.holds_lb)} | {r.governs} | {lbf(r.along_raker_lb)} | {lbf(r.uplift_lb)} | {r.share_of_dhs:.2f} | {lbf(r.dry_lb)} |")
L += ["", f"The published rating of a 4x4 solid-sole raker is {lbf(rk.DHS_RATING)} [DHS-BIPS08], on a 2:1 basis against failure with nail values raised 60 % for emergency work. "
      f"With ordinary nail values in wet wood the 60 degree raker at {ftm(8.0)} holds {lbf(r8.holds_lb)}, {r8.share_of_dhs:.2f} of that, and its {r8.governs} set it. "
      "A repair keeps a raker up for weeks, so the figures of this table are the ones to use. "
      f"Raker length by the field rule (insertion height in feet times {rk.LENGTH_RULE[60]:g} at 60 degrees, times {rk.LENGTH_RULE[45]:g} at 45) is within {100 * abs(tab.rule_in / tab.raker_in - 1).max():.0f} % of the exact length.", "",
      "### Each part", "",
      "| insertion height | angle | part | horizontal push it may take | governs |", "|---|---|---|---|---|"]
for r in lim.itertuples():
    L.append(f"| {ftm(r.height_ft)} | {r.angle_deg} deg | {r.part} | {lbf(r.holds_lb)} | {'yes' if r.governs else ''} |")
L += ["", "## The foot", "",
      f"The push arrives at the sole as the same horizontal force, and the raker presses the sole down with the uplift's twin. Friction alone holds the sole only if it reaches "
      f"{tab[tab.angle_deg == 60].friction_needed.iloc[0]:.2f} at 60 degrees and {tab[tab.angle_deg == 45].friction_needed.iloc[0]:.2f} at 45; a wood sole on soil is taken between {rk.MU_SOIL[0]:g} and {rk.MU_SOIL[1]:g}*, "
      "so the sole is always staked: steel pickets or stakes driven behind it, or the sole butted against something fixed. The stakes must hold the whole figure of the table; their hold in Houston clay is not calculated here.", "",
      f"## Cut list, one raker, {ftm(EX_H)} at 60 degrees", "",
      "| part | stock | cut | qty | what it is |", "|---|---|---|---|---|"]
for r in P.itertuples():
    L.append(f"| {r.part} | {r.stock} | {inmm(r.cut_in) if r.cut_in else ''} | {r.qty} | {r.what} |")
L += ["", "| to buy | cost | price | source |", "|---|---|---|---|"]
for r in buy.itertuples():
    L.append(f"| {r.sticks} x {r.stock} ({r.lengths}), pressure-treated Southern Pine No.2 | {usd(r.cost)} | {r.status} | [{r.source}] |")
L += [f"| total lumber | {usd(buy.cost.sum())} | | |", "",
      "Lumber and 16d common nails from The Home Depot in Houston [HD]. Stakes: 3/4 in (19 mm) or larger steel form stakes, 24 in (610 mm) or longer, from the same counter; at least two behind the sole.", "",
      "## Build steps", "",
      "1. Cut the raker to length with both ends cut to bear flat (60 degrees at the foot, 30 at the top for a 60 degree raker). Cut the wall plate, sole and cleats.",
      f"2. Nail the top cleat to the wall plate with its lower end where the raker's top will bear: {rk.TOP[60][1]} nails in two rows 1-1/2 in (38 mm) apart, staggered.",
      f"3. Nail the bottom cleat to the sole with {rk.BOTTOM[1]} nails in two rows, leaving room for the wedge pair between it and the raker's foot.", "",
      "## Use steps", "",
      f"1. Find a stud; stand the wall plate flat against the wall over it, on the sole, and nail it to the stud through the siding, one nail every {inmm(rk.PLATE_NAIL_PITCH)}, staggered a little off the stud's center line.",
      "2. Lay the sole square to the wall and drive two stakes behind its far end.",
      "3. Set the raker under the top cleat and on the sole, and drive the wedge pair between its foot and the bottom cleat until the raker is tight. Do not drive the wall back with the wedges unless that is the job; tight is enough to hold.",
      "4. Nail the raker to the wall plate and to the sole with two toe nails each side so it cannot kick out sideways.",
      f"5. Rakers no farther apart than 8 ft (2.44 m) along the wall [DHS-BIPS08]; brace a raker longer than {ftm(rk.MID_BRACE_FT)} at mid length, and tie neighboring rakers together with a 2x4 across them.",
      "6. Check the wedges every day and after rain.",
      "7. On soft or wet clay the ground under the sole, not the raker, sets what it holds: read the raker-sole table on [`soil.md`](../soil.md) for the soil at hand. Where the ground holds less than the raker, "
      "lay a 2x12 flat under the sole or a second 4x4 beside it before setting the raker, scrape off mud and fill down to firm soil first, and count more rakers at the lower figure rather than driving the wedges harder.", "",
      "## Not checked", "",
      "- How much push the wall puts on the raker: this page gives what a raker holds, not what a leaning wall needs.",
      "- The stakes in the ground, the wall's studs and sheathing behind the wall plate, and the raker kicking out sideways.",
      "- A screw foot in place of the wedges, and a steel raker. No frame model, no solid model. No test.", ""]
(DOC / "rakers.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/rakers.md")
