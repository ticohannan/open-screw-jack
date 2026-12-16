# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T02 - What holds by friction: wedge pairs, post feet, a beam pushed along its pier
# Run from the repo root:  `python analysis/tools/T02_sliding.py`
# Writes `docs/tools/sliding.md` and `results/tools/sliding_*.csv`.
#
# Calculated, not tested. Formulas in `osj/tools/sliding.py`. Friction values are assumptions (`*`) until confirmed.

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import kit
from osj.tools.fmt import lb as lbf
from osj.tools import sliding as sl
TAB, DOC = ROOT / "results/tools", ROOT / "docs/tools"
TAB.mkdir(parents=True, exist_ok=True); DOC.mkdir(parents=True, exist_ok=True)
MU_WOOD = (0.2, 0.3, 0.4, 0.5)      # wood on wood: 0.3 to 0.5 dry and smooth [WH-FRIC]; 0.2 is this page's allowance for water standing on the joint
MU_FOOT = (0.3, 0.4, 0.5, 0.6)      # a wood sole on soil or on a pad [FRIC-SOIL]*
MU_PIER = (0.4, 0.5, 0.6)           # a wood beam on a masonry pier [FRIC-MAS]*
SIDE = 0.02                         # sideways force as a share of the load (the bracing rule of thumb)
VIB = 0.5                           # share of the friction left under hammering or vibration (assumption*)
LIFT_POST = 260.0 * 4               # lb, one post of a ledger lifting 260 lb/ft with posts 4 ft apart

# %%
rows = []
for name, taper in (("1:6", 1 / 6), ("1:8", 1 / 8)):
    need, need_s = sl.wedge_friction_needed(taper), sl.wedge_friction_needed(taper, SIDE)
    for mu in MU_WOOD:
        rows.append(dict(wedge=name, friction=mu, needed=round(need, 3), needed_with_side_load=round(need_s, 3), margin=round(mu / need, 2), margin_with_side_load=round(mu / need_s, 2),
                         margin_vibration=round(VIB * mu / need_s, 2), holds=mu > need_s, holds_vibration=VIB * mu > need_s))
wedge = pd.DataFrame(rows); wedge.to_csv(TAB / "sliding_wedges.csv", index=False)
rows = []
for ang in (60, 70, 75, 80):
    along, push = sl.post_forces(LIFT_POST, ang); need = sl.foot_friction_needed(ang)
    rows.append(dict(angle_deg=ang, lift_lb=LIFT_POST, along_post_lb=round(along), push_lb=round(push), friction_needed=round(need, 2),
                     **{f"holds_at_{mu:g}": mu > need for mu in MU_FOOT}))
feet = pd.DataFrame(rows); feet.to_csv(TAB / "sliding_feet.csv", index=False)
rows = []
for share, label in ((1.0, "full load on the pier"), (0.2, "20 % of the load left on the pier")):
    for mu in MU_PIER:
        rows.append(dict(case=label, on_pier_lb=round(share * kit.DEMAND_WORK), friction=mu, force_to_slide_lb=round(sl.slide_force(share * kit.DEMAND_WORK, mu))))
pier = pd.DataFrame(rows); pier.to_csv(TAB / "sliding_beam.csv", index=False)
print(wedge.to_string(index=False)); print(feet.to_string(index=False)); print(pier.to_string(index=False))

# %% [markdown]
# ## What each check looks like (schematic)

# %%
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Circle
FIG = ROOT / "results/figs"
WOODC, WOOD2, STEELC, REDC = "#e6cfa5", "#d9b98a", "#c9ced6", "#c62828"


def _arr(ax, p, q, txt="", dx=0.12, dy=0.0, **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=REDC, lw=1.6, **kw))
    if txt:
        ax.text(q[0] + dx, q[1] + dy, txt, color=REDC, fontsize=8.5, va="center")


def _panel(ax, title, cap, xl, yl):
    import textwrap
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_title(title, fontsize=10, loc="left")
    ax.text(0.0, -0.03, "\n".join(textwrap.wrap(cap, 52)), fontsize=8, va="top", color="0.2", transform=ax.transAxes)

fig, axs = plt.subplots(1, 3, figsize=(13.5, 5.6))
ax = axs[0]; _panel(ax, "1. A pair of folding wedges under load", "Two wedges driven against each other. The load presses the sloping joint together; the pair holds while friction on the joint is more than the taper, with a side force and hammering allowed for.", (-3.4, 3.4), (-2.9, 3.2))
ax.add_patch(Rectangle((-3.0, 1.2), 6.0, 0.9, fc=WOOD2, ec="k")); ax.add_patch(Rectangle((-3.0, -1.6), 6.0, 0.6, fc=WOOD2, ec="k"))
ax.add_patch(Polygon([(-2.6, -1.0), (2.6, -1.0), (2.6, -0.3), (-2.6, 0.6)], closed=True, fc=WOODC, ec="k")); ax.add_patch(Polygon([(-2.6, 0.6), (2.6, -0.3), (2.6, 1.2), (-2.6, 1.2)], closed=True, fc="#f0dfbf", ec="k"))
_arr(ax, (0, 3.0), (0, 2.15), "load", dy=0.5); _arr(ax, (-3.3, 0.9), (-2.65, 0.9)); _arr(ax, (3.3, -0.65), (2.65, -0.65)); ax.text(-3.3, 0.3, "driven", color=REDC, fontsize=8.5); ax.text(-0.9, 0.42, "sloping joint: taper against friction", fontsize=7.5, rotation=-9.8)
ax = axs[1]; _panel(ax, "2. Foot of a leaning post", "A post that leans pushes its foot sideways. The foot stays put while friction under the sole is more than the tangent of the lean; otherwise it needs a cleat or a stake.", (-3.4, 3.4), (-2.9, 3.2))
ax.add_patch(Rectangle((-3.2, -1.9), 6.4, 0.5, fc="#b9a37e", ec="k")); ax.add_patch(Rectangle((-2.2, -1.4), 2.6, 0.35, fc=WOOD2, ec="k"))
t = math.radians(20); c, s_ = math.cos(t), math.sin(t)
ax.add_patch(Polygon([(-1.2, -1.05), (-0.7, -1.05), (-0.7 + 4.2 * s_, -1.05 + 4.2 * c), (-1.2 + 4.2 * s_, -1.05 + 4.2 * c)], closed=True, fc=WOODC, ec="k"))
_arr(ax, (0.6, 3.1), (0.6 - 0.9 * s_, 3.1 - 0.9 * c)); ax.text(0.75, 2.9, "load down the post", color=REDC, fontsize=8.5)
_arr(ax, (-0.95, -1.22), (-2.1, -1.22)); ax.text(-3.3, -0.85, "foot pushes sideways", color=REDC, fontsize=8.5); _arr(ax, (-3.0, -1.65), (-1.9, -1.65)); ax.text(-0.2, -2.25, "friction under the sole", color=REDC, fontsize=8.5)
ax.plot([-0.95, -0.95], [-1.05, 2.0], color="0.4", lw=0.5, ls=(0, (6, 3))); ax.text(-0.85, 1.2, "lean", fontsize=8, color="0.3")
ax = axs[2]; _panel(ax, "3. A beam pushed sideways on its pier", "A beam resting on a pier with nothing but its weight to hold it. It slides when the sideways push is more than friction times the load on the pier.", (-3.4, 3.4), (-2.9, 3.2))
ax.add_patch(Rectangle((-1.0, -1.9), 2.0, 1.9, fc="#c9b9a6", ec="k", hatch="..")); ax.add_patch(Rectangle((-0.9, 0.0), 1.8, 1.7, fc=WOODC, ec="k"))
_arr(ax, (0, 3.0), (0, 1.75), "load on the pier", dy=0.7); _arr(ax, (-2.6, 0.85), (-0.95, 0.85)); ax.text(-3.3, 1.25, "sideways push", color=REDC, fontsize=8.5); _arr(ax, (1.6, -0.05), (0.5, -0.05)); ax.text(1.1, 0.25, "friction", color=REDC, fontsize=8.5)
ax.text(1.15, -1.2, "pier", fontsize=8); ax.text(1.0, 1.0, "beam, end on", fontsize=8)
fig.suptitle("What is checked on this page (schematic, not to scale)", fontsize=11)
fig.tight_layout(rect=(0, 0.2, 1, 0.95)); fig.savefig(FIG / "T02_checks.png", dpi=130); plt.close(fig)

# %%
yn = lambda b: "yes" if b else "no"
L = ["# What holds by friction: wedges, post feet, a beam on its pier", "",
     "Calculated, not tested. Written by `analysis/tools/T02_sliding.py`; formulas in `osj/tools/sliding.py`; tables in `results/tools/`. "
     "Every friction value here is an assumption (`*`) with its tag in [`docs/bibliography.md`](../bibliography.md); none has been measured on this lumber.", "",
     "![what is checked](../../results/figs/T02_checks.png)", "",
     "All three are statics with an assumed friction value, by hand; none is a solid model and none was tested.", "",
     "## A pair of folding wedges under load", "",
     f"The pair holds while the friction on its sloping joint is more than the taper. A sideways force of {100 * SIDE:.0f} % of the load is added; hammering nearby is taken to leave {100 * VIB:.0f} % of the friction*.", "",
     "| taper | friction on the joint* | friction needed | with the side load | margin with the side load | holds | margin while hammering | holds while hammering |", "|---|---|---|---|---|---|---|---|"]
for r in wedge.itertuples():
    L.append(f"| {r.wedge} | {r.friction:g} | {r.needed:.3f} | {r.needed_with_side_load:.3f} | {r.margin_with_side_load:.2f} | {yn(r.holds)} | {r.margin_vibration:.2f} | {yn(r.holds_vibration)} |")
L += ["", "A wedge pair that is nailed or cleated once it is tight does not depend on these margins.", "",
      "## Foot of a leaning post", "",
      f"A post lifting {lbf(LIFT_POST)} (a ledger carrying 260 lb/ft (387 kg/m) with posts 4 ft (1.22 m) apart), with nothing but friction under its foot.", "",
      "| angle from the ground | load along the post | push into the wall and out at the foot | friction needed | " + " | ".join(f"holds at {mu:g}*" for mu in MU_FOOT) + " |", "|---|---|---|---|" + "---|" * len(MU_FOOT)]
for r in feet.to_dict("records"):
    L.append(f"| {r['angle_deg']} deg | {lbf(r['along_post_lb'])} | {lbf(r['push_lb'])} | {r['friction_needed']:.2f} | " + " | ".join(yn(r[f'holds_at_{mu:g}']) for mu in MU_FOOT) + " |")
L += ["", "Where the answer is no, the foot needs a stake, a cleat or a strut back to something fixed, sized for the push in the third column.", "",
      "## A beam pushed sideways on its pier", "",
      f"Pier load {lbf(kit.DEMAND_WORK)} (`osj/kit.py`, `DEMAND_WORK`).", "",
      "| case | load on the pier | friction* | force to slide the beam |", "|---|---|---|---|"]
for r in pier.itertuples():
    L.append(f"| {r.case} | {lbf(r.on_pier_lb)} | {r.friction:g} | {lbf(r.force_to_slide_lb)} |")
L += ["", "The strut that pushes the beam, and whatever the strut bears against, must take the force in the last column.", ""]
(DOC / "sliding.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/sliding.md")
