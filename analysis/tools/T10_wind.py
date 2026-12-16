# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T10 - Wind on a house standing on jacks and cribs
# Run from the repo root:  `python analysis/tools/T10_wind.py`  (after `T04_cribs.py`, `T07_rakers.py` and `29_soil.py`)
# Writes `docs/tools/wind.md`, `results/tools/wind_*.csv` and `results/figs/T10_wind.png`.
#
# While the beams sit on jack heads and cribs nothing ties the house to the ground. This page puts the wind's push
# beside what holds: friction where the beams sit, supports that rock before they slide, and rakers.
# Formulas in `osj/tools/wind.py`. Hand calculation, not tested.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from osj import house, kit, designs, soil as sl
from osj.kit import inch, lbf, psf
from osj.plotstyle import use, MUTED, INK2
from osj.tools import wind as wd, cribs as cb
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
H = house.House(); W = wd.dead_plf(H)
SPEEDS = (30, 40, 50, 60, 70, 80, 90)
LENGTH_FT = 40.0                                   # a wall length to count rakers for
mph = lambda v: f"{v:.0f} mph ({v * 1.609:.0f} km/h)"
psf1 = lambda v: f"{v:.1f} psf ({v * 47.88:.0f} Pa)"
plf = lambda v: f"{v:,.0f} lb/ft ({v * 0.01459:.2f} kN/m)"

# %% [markdown]
# ## The wind's push at each gust speed

# %%
rows = []
for ex in wd.EXPOSURE:
    for V in SPEEDS:
        f = wd.house_forces(H, V, ex)
        rows.append(dict(exposure=ex, gust_mph=V, q_psf=f["q"], wall_psf=f["p"], push_plf=f["push_plf"], uplift_plf=f["uplift_plf"],
                         share=f["push_plf"] / (W - f["uplift_plf"]), gable_lb=f["gable_lb"]))
push = pd.DataFrame(rows); push.to_csv(TAB / "wind_push.csv", index=False)

# %% [markdown]
# ## What holds, and the gust at which it lets go

# %%
hold = []
for mu, what in ((0.2, "beam on a steel jack head, wet, or wood on wood with water standing on it [FRIC-WOOD-METAL] [WH-FRIC]"), (0.3, "wood on wood, dry and smooth, low [WH-FRIC]"),
                 (0.4, "wood on wood, middle; beam on a masonry pier, low [FRIC-MAS]*"), (0.5, "wood on wood, dry and smooth, high [WH-FRIC]")):
    hold.append(dict(kind="slides", what=f"friction {mu:g}: {what}", share=mu))
for key in ("C1A", "S1"):
    if key not in designs.BY_KEY: continue
    b = designs.BY_KEY[key].base[0]
    for h in (12.0, 24.0):
        hold.append(dict(kind="rocks", what=f"jack {key} standing free on its {b:g} in plate, {h:g} in tall", share=wd.rock_share(b, h)))
for c in kit.CRIBS.values():
    for n in (4, 8):
        hold.append(dict(kind="rocks", what=f"{c.name}, {n} layers", share=cb.side_share_to_tip(c, n)))
for r in hold:
    for ex in wd.EXPOSURE:
        r[f"lets_go_mph_{ex}"] = wd.speed_for_share(H, r["share"], ex)
        r[f"work_to_mph_{ex}"] = wd.speed_for_share(H, r["share"] / wd.SLIDE_SF, ex)
hold = pd.DataFrame(hold); hold.to_csv(TAB / "wind_holds.csv", index=False)
over = {ex: wd.overturn_speed(H, ex) for ex in wd.EXPOSURE}

# %% [markdown]
# ## Rakers for the push

# %%
rk = pd.read_csv(ROOT / "results/tables/soil_rakers.csv"); r0 = rk[(rk.height_ft == 6.0) & (rk.angle_deg == 45)].iloc[0]
S = sl.soils(); rrow = []
for s in S:
    per = min(r0.holds_lb, r0[s.key])
    for V in SPEEDS:
        f = wd.house_forces(H, V, "B")
        rrow.append(dict(soil=s.name, soil_key=s.key, per_raker_lb=per, gust_mph=V, n=math.ceil(f["push_plf"] * LENGTH_FT * wd.SLIDE_SF / per),
                         n_gable=math.ceil(f["gable_lb"] * wd.SLIDE_SF / per)))
rak = pd.DataFrame(rrow); rak.to_csv(TAB / "wind_rakers.csv", index=False)

# %% [markdown]
# ## Drawing

# %%
use(); fig, ax = plt.subplots(figsize=(8.2, 4.8))
w_, hw, rise, crawl = H.width_ft, H.wall_height_ft, wd.ROOF_RISE_PER_FT * H.width_ft / 2, 2.5
ax.plot([-8, w_ + 12], [0, 0], color=MUTED, lw=1.0)
ax.add_patch(Rectangle((0, crawl), w_, hw + 1, fc="#eef0f3", ec="k", lw=0.9))
ax.add_patch(Polygon([(-H.overhang_ft, crawl + hw + 1), (w_ / 2, crawl + hw + 1 + rise), (w_ + H.overhang_ft, crawl + hw + 1)], fc="#dfe2e7", ec="k", lw=0.9))
for x in (0.4, w_ / 2, w_ - 0.4):
    ax.add_patch(Rectangle((x - 0.35, 0), 0.7, crawl, fc="#b8bcc4", ec="k", lw=0.7))
for y in (crawl + 1.5, crawl + 5, crawl + 8.5):
    ax.annotate("", (0, y), (-6, y), arrowprops=dict(arrowstyle="->", color="#2b6cb0", lw=1.4))
ax.text(-7.6, crawl + 10.6, "wind", color="#2b6cb0", fontsize=9)
ax.annotate("", (w_ / 2, crawl - 0.2), (w_ / 2, crawl + 4.5), arrowprops=dict(arrowstyle="->", color=INK2, lw=1.4)); ax.text(w_ / 2 + 0.5, crawl + 3.0, "weight", fontsize=9, color=INK2)
ax.plot([w_, w_ + 6], [crawl + 6, 0], color="#8c6239", lw=3); ax.text(w_ + 4.2, 3.6, "raker on the\nfar side", fontsize=9, color=INK2)
ax.text(w_ * 0.26, 0.9, "jacks and cribs:\nfriction, or rocking", ha="center", fontsize=8.5, color=INK2)
ax.set_xlim(-9, w_ + 14); ax.set_ylim(-1, crawl + hw + rise + 3); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Wind on the eave wall of a house standing on jacks and cribs", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T10_wind.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Write the page

# %%
pb = push[push.exposure == "B"]; pc = push[push.exposure == "C"]
weak = hold.sort_values("share").iloc[0]; fr2 = hold[hold.share == 0.2].iloc[0]
L = ["# Wind on a house standing on jacks and cribs", "",
     "Written by `analysis/tools/T10_wind.py`. Formulas: `osj/tools/wind.py`. Hand calculation, not tested.", "",
     "While the beams sit on jack heads and cribs, nothing ties the house to the ground: it stays put by friction and by its own weight. "
     "This page puts the wind's push at a gust speed read from the forecast beside what holds, for the worked house "
     f"([`mcilhenny.md`](../mcilhenny.md): {H.width_ft:g} ft wide, walls {H.wall_height_ft:g} ft, a 6-in-12 roof assumed, {plf(W)} of dead weight along its length).", "",
     "![wind](../../results/figs/T10_wind.png)", "",
     "## The push", "",
     f"Method: velocity pressure 0.00256 Kz Kd V^2 at 15 ft (Kz {wd.kz('B'):.2f} in a town, exposure B; {wd.kz('C'):.2f} on open ground, exposure C; Kd {wd.KD:g}) [ASCE7-WIND], "
     f"times the gust factor {wd.G:g} and the windward and leeward wall coefficients {wd.CP_WIND:g} + {wd.CP_LEE:g} [ASCE7-CP], on the wall, the floor's depth and the roof's rise seen from the side. "
     f"Roof uplift ({wd.CP_ROOF_UP:g} of the pressure over the roof's plan [ASCE7-CP]) is taken off the weight. Level ground at sea level.", "",
     "| gust | pressure on the wall, town | push on the eave wall, town | push / weight left, town | push / weight left, open ground | push on a gable end, town |", "|---|---|---|---|---|---|"]
for b, c in zip(pb.itertuples(), pc.itertuples()):
    L.append(f"| {mph(b.gust_mph)} | {psf1(b.wall_psf)} | {plf(b.push_plf)} | {b.share:.3f} | {c.share:.3f} | {lbf(b.gable_lb)} |")
L += ["", f"The windward beam line would lift off its supports at about {mph(over['B'])} in a town and {mph(over['C'])} on open ground: sliding and rocking come long before the house overturns.", "",
      "A design wind for the weeks of the work: the basic wind speed of the site times " + f"{wd.SHORT_FACTOR:g} for work under six weeks [ASCE37]: "
      + "; ".join(f"{k}, {mph(v)} basic, {mph(v * wd.SHORT_FACTOR)} for the work" for k, v in wd.BASIC_MPH.items()) + " [HOU-WIND]"
      + ". Supports below with a working gust that high, of {len(hold)}: ".replace("{len(hold)}", str(len(hold)))
      + "; ".join(f"at {mph(v * wd.SHORT_FACTOR)}, {int((hold.work_to_mph_B >= v * wd.SHORT_FACTOR).sum())} in a town and {int((hold.work_to_mph_C >= v * wd.SHORT_FACTOR).sum())} on open ground" for v in wd.BASIC_MPH.values())
      + ". A house that stays up through a storm season is braced or let down, not left on friction.", "",
      "## What holds, and the gust at which it lets go", "",
      f"Each support lets go when the push reaches a share of the weight on it: its friction, or half its base over its height if it rocks first. "
      f"The working gust keeps {wd.SLIDE_SF:g} between the two.", "",
      "| support | lets go at push / weight | lets go at, town | work up to, town | work up to, open ground |", "|---|---|---|---|---|"]
for r in hold.sort_values("share").itertuples():
    L.append(f"| {r.what} ({r.kind}) | {r.share:.2f} | {mph(r.lets_go_mph_B)} | {mph(r.work_to_mph_B)} | {mph(r.work_to_mph_C)} |")
L += ["", f"- The weakest thing listed is the {weak.what.split(',')[0]}: tall, free-standing jacks rock before anything slides. A house on tall jacks alone is the case to avoid; cribs beside the jacks "
      "([`cribs.md`](cribs.md)) carry the sideways load because they are wide.",
      f"- With cribs snug under the beams and jacks only lifting, the limit is friction: at a friction of 0.2, work up to {mph(fr2.work_to_mph_B)} in a town, {mph(fr2.work_to_mph_C)} on open ground.",
      "- The whole house shares the push only if it moves as one: a beam line that is cut, or a wall lifted off its sill, has its own weight and its own share.", "",
      "## Rakers for the push", "",
      f"Rakers on the side the wind blows toward, 4x4 at 45 degrees to a point 6 ft up ([`rakers.md`](rakers.md)), each holding the lesser of its rating and what its sole can take on the soil "
      f"([`soil.md`](../soil.md)). Count for {LENGTH_FT:g} ft of eave wall with {wd.SLIDE_SF:g} on the push and no help from friction; the wind can come from either side, so the same count goes on both.", "",
      "| soil | one raker holds | " + " | ".join(f"{V} mph" for V in SPEEDS) + " |", "|---|---|" + "---|" * len(SPEEDS)]
for s in S:
    q = rak[rak.soil_key == s.key]
    L.append(f"| {s.name} | {lbf(q.per_raker_lb.iloc[0])} | " + " | ".join(str(int(n)) for n in q.n) + " |")
g60 = rak[(rak.soil_key == "hou_worst") & (rak.gust_mph == 60)].iloc[0]
L += ["", f"Gable ends on the worst Houston clay at 60 mph: {int(g60.n_gable)} rakers an end.", "",
      "## Use steps", "",
      "1. Read the forecast gust, not the mean wind, each morning and before leaving the house on jacks overnight.",
      f"2. Keep cribs snug under every beam line within a shim of the beam at all times, so the house rests on wide supports if a jack rocks. Lift in small steps ([`lift_plan.md`](lift_plan.md)) and follow with the cribs.",
      f"3. Forecast gusts above the working figure for the supports in use (table above): stop lifting, bring the house down onto the cribs, wedge them tight.",
      f"4. Forecast gusts above the friction figure ({mph(fr2.work_to_mph_B)} in a town): set rakers both sides and both ends in the count above before the wind arrives, or let the house down onto its piers.",
      "5. A named storm or a severe thunderstorm watch: the house goes down onto piers or full cribbing with rakers; nobody works under it.",
      "6. After any strong wind, check every crib and jack for having walked before lifting again.", "",
      "## Checks", "",
      f"- Velocity pressure at 100 mph in a town by the formula: {psf1(wd.q_psf(100, 'B'))}; Kz from the formula {wd.kz('B'):.3f} and {wd.kz('C'):.3f} against the tabulated 0.57 and 0.85.",
      f"- Sum of the eave-wall push over {LENGTH_FT:g} ft at 60 mph, {lbf(float(pb[pb.gust_mph == 60].push_plf.iloc[0]) * LENGTH_FT)}, against the weight on that length, {lbf(W * LENGTH_FT)}.", "",
      "## Limits", "",
      "- A static push from a code method meant for finished buildings; gust buffeting of a house that can rock, and wind under the raised floor, are not modeled.",
      "- The roof pitch and the unit weights of the house are assumptions to be measured; the leeward coefficient is the largest in the table, so the gable-end push is a little high.",
      "- Friction values are ranges from handbooks, not measured on these seats. Earthquake is not covered.",
      "- Chain ties to pickets in the ground are on [`ties.md`](ties.md); pipe struts and deadmen are not covered."]
(DOC / "wind.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/wind.md")
