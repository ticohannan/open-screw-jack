# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T13 - Ties: a chain from the beam to pickets in the ground
# Run from the repo root:  `python analysis/tools/T13_ties.py`  (after `T10_wind.py` and `T07_rakers.py`)
# Writes `docs/tools/ties.md`, `results/tools/tie_*.csv` and `results/figs/T13_tie.png`.
#
# A tie pulls where a raker pushes: a chain from the beam down to a holdfast of steel pickets, tightened with a ratchet
# binder. Push from `osj/tools/wind.py`; holdfast figures from the Navy and Army rigging manuals. Formulas in
# `osj/tools/ties.py`. Hand calculation, not tested.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from osj import house
from osj.kit import inch, lbf
from osj.plotstyle import use, MUTED, INK2
from osj.tools import ties as ti, wind as wd
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
H = house.House()
BEAM_H = 2.5                       # ft, the beam's underside above the ground on its lifted supports (a crawl space of 2 ft plus the lift)
RUN = 8.0                          # ft, from the beam to the first picket
LENGTH_FT = 40.0
SPEEDS = (40, 50, 60, 70, 80, 90)
ft = lambda v: f"{v:g} ft ({v * 0.3048:.2f} m)"
mph = lambda v: f"{v:.0f} mph ({v * 1.609:.0f} km/h)"

# %% [markdown]
# ## One tie on each holdfast

# %%
rows = []
for hk in ti.HOLDFASTS:
    for sf, sn in ((1.0, "undisturbed loam (ordinary soil)"), (ti.SAND_FACTOR, "sand")):
        r = ti.tie(BEAM_H, RUN, hk, sf)
        rows.append(dict(holdfast=hk, name=ti.HOLDFASTS[hk]["name"], pickets=ti.HOLDFASTS[hk]["pickets"], soil=sn, manual_pull_lb=ti.HOLDFASTS[hk]["pull"] * sf, pull_lb=r["pull_lb"],
                         governs=r["governs"], hold_lb=r["hold_lb"], down_lb=r["down_lb"], angle_deg=r["angle_deg"], length_ft=r["length_ft"]))
one = pd.DataFrame(rows); one.to_csv(TAB / "tie_holds.csv", index=False)

# %% [markdown]
# ## Ties for the wind's push, beside rakers

# %%
rk = pd.read_csv(ROOT / "results/tools/wind_rakers.csv")
nrow = []
for r in one[one.soil != "sand"].itertuples():
    for V in SPEEDS:
        nrow.append(dict(holdfast=r.holdfast, gust_mph=V, ties=ti.ties_needed(H, LENGTH_FT, V, "B", r.hold_lb), pickets=ti.ties_needed(H, LENGTH_FT, V, "B", r.hold_lb) * r.pickets))
need = pd.DataFrame(nrow); need.to_csv(TAB / "tie_counts.csv", index=False)
flat = [dict(run_over_rise=k, angle_deg=math.degrees(math.atan(1 / k)), sideways_share=math.cos(math.atan(1 / k)), down_share=math.sin(math.atan(1 / k))) for k in (1, 2, 3, 4, 6)]
flat = pd.DataFrame(flat); flat.to_csv(TAB / "tie_angles.csv", index=False)

# %% [markdown]
# ## Checks

# %%
t0 = ti.tie(BEAM_H, RUN, "1-1-1")
assert abs(math.hypot(t0["hold_lb"], t0["down_lb"]) - t0["pull_lb"]) < 1e-6                       # the two parts make the pull
f60 = wd.house_forces(H, 60, "B")
chk_n = f60["push_plf"] * LENGTH_FT * ti.TIE_SF / t0["hold_lb"]
assert math.ceil(chk_n) == int(need[(need.holdfast == "1-1-1") & (need.gust_mph == 60)].ties.iloc[0])

# %% [markdown]
# ## Drawing

# %%
use(); fig, ax = plt.subplots(figsize=(9.5, 3.9)); bh = BEAM_H * 12
ax.plot([-40, 190], [0, 0], color=MUTED, lw=1.0)
ax.add_patch(Rectangle((-18, 0), 18, bh, fc="#e7c79a", ec="k", lw=0.7, hatch="++", alpha=0.6))
ax.add_patch(Rectangle((-14, bh), 5.5, 5.5, fc="#d9b48a", ec="k", lw=0.9)); ax.add_patch(Rectangle((-36, bh + 5.5), 44, 6, fc="#eef0f3", ec="k", lw=0.7))
x1 = RUN * 12; lean = math.radians(ti.PICKET["lean_deg"])
for i in range(3):
    xb = x1 + i * 42                                                     # where the picket enters the ground; its head leans away from the house
    ax.plot([xb + 12 * math.sin(lean), xb - 36 * math.sin(lean)], [12 * math.cos(lean), -36 * math.cos(lean)], color="#555", lw=3.5, solid_capstyle="round")
    if i < 2:
        ax.plot([xb + 11 * math.sin(lean), xb + 42], [11 * math.cos(lean), 1.5], color="#8c6239", lw=1.6)
ax.plot([-8.5, x1], [bh + 0.5, 1.5], color="k", lw=1.6)
xm = 0.45 * x1; ym = bh + 0.5 + (3 - bh - 0.5) * 0.45 + 2
ax.add_patch(Rectangle((xm - 8, ym - 4.5), 16, 3, fc="#c9ced6", ec="k", lw=0.7, angle=-math.degrees(math.atan2(bh, x1))))
for t, xy, xt in (("1 chain, choked around the beam,\n   a 2x4 block on the corner", (-8.5, bh + 1), (-36, bh + 22)), ("2 ratchet binder", (xm, ym - 2), (xm + 4, bh + 16)),
                  ("3 pickets, 1 in x 4 ft, driven 3 ft,\n   heads leaning away from the house", (x1 - 4, -14), (x1 - 92, -24)), ("4 lashing, head of one picket\n   to the foot of the next", (x1 + 22, 6), (x1 + 44, 26)),
                  ("beam", (-11, bh + 3), (-40, bh - 6)), ("crib or jack", (-16, bh / 2), (-44, bh / 2 - 8))):
    ax.annotate(t, xy, xt, fontsize=8.5, color=INK2, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.annotate("", (x1 * 0.75, bh + 30), (x1 * 0.25, bh + 30), arrowprops=dict(arrowstyle="<-", color="#2b6cb0", lw=1.4)); ax.text(x1 * 0.5, bh + 33, "the house wants to go this way", ha="center", color="#2b6cb0", fontsize=8.5)
ax.set_xlim(-45, 195); ax.set_ylim(-40, bh + 40); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(f"A tie to a 1-1-1 picket holdfast, {RUN:g} ft out from a beam {BEAM_H:g} ft up (side view)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T13_tie.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Write the page

# %%
t3 = one[(one.holdfast == "1-1-1") & (one.soil != "sand")].iloc[0]
L = ["# Ties: a chain from the beam to pickets in the ground", "",
     "Written by `analysis/tools/T13_ties.py`. Formulas: `osj/tools/ties.py`. Hand calculation, not tested.", "",
     "A tie holds a house sideways by pulling, where a raker ([`rakers.md`](rakers.md)) holds by pushing. It is a chain choked around a beam, run down and out to a holdfast of steel pickets driven into the ground, "
     "and tightened with a ratchet load binder. Ties go on the side the house would move away from, so they are set in opposing pairs: one each way along every line that is braced. "
     "The push they are counted against is the wind's ([`wind.md`](wind.md)).", "",
     "![tie](../../results/figs/T13_tie.png)", "",
     "## What one tie holds", "",
     f"The chain is {ti.CHAIN['name']} (working load {lbf(ti.CHAIN['wll'])}) with a {ti.BINDER['name']} ({lbf(ti.BINDER['wll'])}, {ti.BINDER['take_up_in']:.1f} in of take-up) [HF-BINDER]. "
     f"The holdfast figures are the pulls the rigging manuals say each arrangement can stand in undisturbed loam [NAVY-HOLDFAST], divided by {ti.HOLDFAST_SF:g} here; sand holds about half [PICKET-SOIL]. "
     f"Beam {ft(BEAM_H)} above the ground, first picket {ft(RUN)} out.", "",
     "| holdfast | pickets | soil | the manuals' pull | pull used | set by | holds sideways | presses down on the beam's supports |", "|---|---|---|---|---|---|---|---|"]
for r in one.itertuples():
    L.append(f"| {r.holdfast}: {r.name} | {r.pickets} | {r.soil} | {lbf(r.manual_pull_lb)} | {lbf(r.pull_lb)} | {r.governs} | {lbf(r.hold_lb)} | {lbf(r.down_lb)} |")
L += ["", f"- The ground governs every row: the chain and binder are {ti.CHAIN['wll'] / one.pull_lb.max():.1f} or more times stronger than the best holdfast here. Spend effort on the pickets, not on heavier chain.",
      "- No figure is given for soft or wet clay: the manuals' soils are loam and sand, and one of them says clay and gravel mixtures hold less than ordinary soil [PICKET-SOIL]. On the clays of [`soil.md`](../soil.md) drive the full holdfast, tighten the binder hard once as a trial, and watch the first picket; one that leans or lifts means a longer line of pickets or a raker instead.",
      "", "### How flat the tie should be", "",
      "| holdfast distance / beam height | angle from the ground | share of the pull that holds sideways | share that presses down |", "|---|---|---|---|",
      *[f"| {r.run_over_rise:g} | {r.angle_deg:.0f} deg | {r.sideways_share:.2f} | {r.down_share:.2f} |" for r in flat.itertuples()], "",
      f"Set the first picket at least {ti.RUN_OVER_RISE:g} times the beam's height out. A steep tie pulls the beam down onto its jacks more than it holds it; the downward part adds to the jack's load and must be counted against the jack's rating.", "",
      f"## Ties for the wind's push on {LENGTH_FT:g} ft of eave wall", "",
      f"Number of ties on each side, with {ti.TIE_SF:g} on the push and no help from friction, in a town (exposure B), on undisturbed loam. Rakers for the same push are on [`wind.md`](wind.md).", "",
      "| holdfast | holds sideways | " + " | ".join(f"{V} mph" for V in SPEEDS) + " |", "|---|---|" + "---|" * len(SPEEDS)]
for hk in ti.HOLDFASTS:
    q = need[need.holdfast == hk]; hold = float(one[(one.holdfast == hk) & (one.soil != "sand")].hold_lb.iloc[0])
    L.append(f"| {hk} | {lbf(hold)} | " + " | ".join(f"{int(r.ties)} ({int(r.pickets)} pickets)" for r in q.itertuples()) + " |")
r60 = rk[(rk.soil_key == "clay") & (rk.gust_mph == 60)].iloc[0]; n60 = int(need[(need.holdfast == "1-1-1") & (need.gust_mph == 60)].ties.iloc[0])
L += ["", f"- At 60 mph: {n60} ties on 1-1-1 holdfasts a side ({n60 * 3} pickets), or {int(r60.n)} rakers on code clay. A raker holds more ({lbf(r60.per_raker_lb)}) but needs a wall to push on and room for its sole; "
      "a tie needs only a beam to wrap and ground to drive into, and it works under a house too low to shore from outside.",
      "- Ties and rakers are not added together on one side unless both are snug: the stiffer one takes the push first.", "",
      "## Cut list: one tie on a 1-1-1 holdfast", "",
      "| # | piece | size | count | where bought |", "|---|---|---|---|---|",
      "| 1 | chain | 3/8 in Grade 43, 20 ft, a grab hook each end | 1 | Harbor Freight or a farm store (price not read) |",
      f"| 2 | binder | {ti.BINDER['name']}, for 5/16 in Grade 70 or 3/8 in Grade 43 chain | 1 | Harbor Freight [HF-BINDER] (price not read) |",
      f"| 3 | pickets | 1 in round steel bar, {ti.PICKET['length_ft']:g} ft, one end ground to a blunt point | 3 | a steel yard, cut to length (price not read) |",
      "| 4 | lashing | 3/8 in chain or 1/2 in rope, 6 ft, from the head of each picket to the foot of the one behind | 2 | the same counters |",
      "| 5 | corner block | 2x4, 8 in, under the chain where it turns the beam's corner | 2 | Home Depot |", "",
      "## Build steps", "",
      f"1. Pick the line: square to the beam, the first picket at least {ti.RUN_OVER_RISE:g} times the beam's height out ({ft(BEAM_H * ti.RUN_OVER_RISE)} for a beam {ft(BEAM_H)} up), clear of buried pipes and wires (call 811 before driving anything).",
      f"2. Drive the first picket {ti.PICKET['driven_ft']:g} ft into undisturbed ground, its head leaning {ti.PICKET['lean_deg']:g} degrees away from the house. Drive the second and third 3 to 6 ft behind it on the same line, the same way.",
      "3. Lash the head of the first picket to the foot of the second, and the head of the second to the foot of the third; twist each lashing tight with a bar and stake the bar.",
      "4. Choke the chain around the beam beside a jack or crib ([`cribs.md`](cribs.md), [`site_kit.md`](../site_kit.md)), a block under it at each corner, and hook it back on itself.",
      "5. Run the chain to the foot of the first picket, hook it around the picket at the ground, and put the binder in the run.", "",
      "## Use steps", "",
      "1. Set the opposing tie on the other side of the house before tightening either. Tighten the pair a few strokes at a time, turn about, until both are snug: a tie pulled hard alone drags the beam off its supports.",
      "2. Snug is enough. The binder can pull far more than the holdfast holds; stop when the chain is straight and the first picket has not moved.",
      "3. Slacken both ties of a pair before every lift and snug them after it: a lift stretches one and loosens the other.",
      "4. Check pickets and lashings each morning and after rain. A picket that has leaned toward the house has let go: reset the holdfast farther out or add pickets.",
      "5. Keep people out of the line of a tight chain.", "",
      "## Checks", "",
      f"- The sideways and downward parts make the pull: {t3.hold_lb:,.0f} and {t3.down_lb:,.0f} lb from {t3.pull_lb:,.0f} lb at {t3.angle_deg:.0f} degrees.",
      f"- Count at 60 mph on 1-1-1 holdfasts by hand: push {f60['push_plf']:,.0f} lb/ft x {LENGTH_FT:g} ft x {ti.TIE_SF:g} / {t3.hold_lb:,.0f} lb = {chk_n:.1f}, so {math.ceil(chk_n)}.", "",
      "## Limits", "",
      f"- The holdfast figures are field-manual rules for loam, read as the pull at which the ground gives and divided by {ti.HOLDFAST_SF:g}; they are not tests in Houston clay. Wet ground holds less.",
      "- The beam between the tie and its supports, the choke on an old beam, and the house racking above the beam are not checked. A cable puller in place of the binder, buried deadmen and screw anchors are not on this page.",
      "- Prices not read."]
(DOC / "ties.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/ties.md")
