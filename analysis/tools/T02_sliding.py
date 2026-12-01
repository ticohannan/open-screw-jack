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
MU_WOOD = (0.2, 0.3, 0.4, 0.5)      # wood on wood, from wet and planed to dry and rough [WH-FRIC]*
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

# %%
yn = lambda b: "yes" if b else "no"
L = ["# What holds by friction: wedges, post feet, a beam on its pier", "",
     "Calculated, not tested. Written by `analysis/tools/T02_sliding.py`; formulas in `osj/tools/sliding.py`; tables in `results/tools/`. "
     "Every friction value here is an assumption (`*`) with its tag in [`docs/bibliography.md`](../bibliography.md); none has been measured on this lumber.", "",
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
