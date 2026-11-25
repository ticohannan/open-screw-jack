# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 17 - Coring press: making the hole under an X1 pad with the beam as the reaction
# Run from the repo root:  `python analysis/17_coring_cup.py`   (after 15)
# Writes `docs/coring_press.md` and `results/tables/coring_*.csv`.
#
# An open steel cup is screwed down into the clay under the beam and backed out with its core.
# The screw turns in a nut welded under a reaction plate; drilled wood pucks between the plate
# and the beam take up the height as the hole deepens. The cup turns with the screw, so it cuts
# as it goes down.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import designs as dz
from osj.drawings import frac
TAB, DOC = ROOT / "results/tables", ROOT / "docs"

GAP = 5.0                      # soil surface to the underside of the beam, in (the sunken-pier case)
PAD = 1.5                      # 2x12 pad laid after the hole is made
X1 = dz.BY_KEY["X1"]
HOLE_MIN = dz.pad_hole_d(X1)   # the hanging nut's corners plus clearance, in
DEPTH = X1.below[1] - PAD + 0.5      # the nut and screw end plus 1/2 in for loose soil

# cup: 1-1/2 in Sch 40 pipe, outside edge bevelled sharp at the bottom, 1/4 in disc welded on top
CUP_OD, CUP_ID, CUP_L, DISC_T = 1.900, 1.610, 1.5, 0.25
PLATE_T, NUT_H = 0.375, 0.859  # 4 x 4 x 3/8 reaction plate; 1"-8 hex nut (55/64 in high, ASME B18.2.2 nominal)
PUCK = 1.5                     # 2x scrap, 4 x 4, drilled 1-1/8 in through the middle
SCREW_L = GAP - CUP_L - DISC_T  # 1"-8 rod welded to the disc, top flush with the beam at the start (pucks below it)

# soil, recalled values (no site test): stiff clay undrained shear strength 1,000-2,000 psf
CU_PSF = (1000.0, 2000.0)
NC, ALPHA = 9.0, 0.5           # end bearing factor (deep, clay) and adhesion factor, textbook values
K_TORQUE = 0.20                # nut factor, greased 1"-8 steel thread (estimate, see docs/low_clearance.md)

# %% [markdown]
# ## Stages
# Heights from the soil surface (z = 0) up; the beam is at z = GAP. With pucks of total height P:
# the plate is under the pucks (and stays above the soil surface; the nut may go down into the hole), the nut under the plate, the disc under the nut. The cup's depth d can run
# from the depth at which the disc touches the nut up to the depth at which the screw top leaves the nut.

# %%
def d_range(P):
    nut_bottom = GAP - P - PLATE_T - NUT_H
    lo = CUP_L + DISC_T - nut_bottom                       # disc against the nut
    hi = CUP_L + DISC_T + SCREW_L - (GAP - P - PLATE_T)    # screw top level with the nut top
    return max(0.0, lo), hi


stages, d, P = [], 0.0, 0.0
while d < DEPTH - 1e-9:
    # most pucks that still let the cup start from the bottom of the hole, in whole pucks
    while d_range(P + PUCK)[0] <= d + 1e-9 and P + PUCK + PLATE_T <= GAP:
        P += PUCK
    lo, hi = d_range(P)
    d_new = min(hi, d + CUP_L, DEPTH)                       # the cup holds CUP_L of core
    if d_new <= d + 1e-6:
        if P + 0.25 + PLATE_T > GAP:                        # the plate would go below the soil surface
            raise SystemExit(f"cannot reach {DEPTH:g} in: stuck at {d:.2f} in")
        P += 0.25                                           # add a 1/4 in plywood shim and try again
        continue
    stages.append(dict(stage=len(stages) + 1, pucks_in=P, start_in=d, end_in=d_new, turns=round((d_new - d) * 8, 1)))
    d = d_new
st = pd.DataFrame(stages)
st.to_csv(TAB / "coring_stages.csv", index=False)

# %% [markdown]
# ## Force and torque (estimate)

# %%
ann = math.pi / 4 * (CUP_OD**2 - CUP_ID**2)
full = math.pi / 4 * CUP_OD**2
side = math.pi * (CUP_OD + CUP_ID) * CUP_L               # outside and inside walls, one cupful
rows = []
for cu_psf in CU_PSF:
    cu = cu_psf / 144
    open_f = NC * cu * ann + ALPHA * cu * side
    plug_f = NC * cu * full + ALPHA * cu * math.pi * CUP_OD * CUP_L
    F = max(open_f, plug_f)
    T = K_TORQUE * F * 1.0 + ALPHA * cu * side * CUP_OD / 2   # screw thread + cup twisting in the clay, in-lb
    rows.append({"clay cu, psf": cu_psf, "push, open cup, lb": round(open_f), "push, plugged cup, lb": round(plug_f),
                 "torque, in-lb": round(T), "torque, ft-lb": round(T / 12, 1), "on a 12 in bar, lb": round(T / 12)})
fz = pd.DataFrame(rows); fz.to_csv(TAB / "coring_force.csv", index=False)
print(st.to_string(index=False)); print(fz.to_string(index=False))

# %%
BUY = [("1-1/2\" Sch 40 black pipe offcut, 2 in", 2.00, "estimate", "shop scrap or a nipple; cut the threads off"),
       ("1/4 x 2 in disc and 3/8 x 4 x 4 plate", 3.00, "estimate", "flat-bar offcuts [SSLP]"),
       ("1\"-8 plain rod, 3-1/4 in", 3.40, "excerpt", "offcut of the X1 stick, Bolt Depot 23615 [BOLTDEPOT]"),
       ("1\"-8 plain hex nut", 1.39, "excerpt", "US Cargo Control HNG2-100 [USCC]"),
       ("three 2x4 x 4 in pucks, 1-1/8 hole", 0.0, "estimate", "scrap"),
       ("3/8 steel bar, 12 in (turning bar)", 2.00, "estimate", "any 3/8 rod or a long bolt")]
by = pd.DataFrame(BUY, columns=["item", "cost, $", "status", "source"])
tot = by["cost, $"].sum()

L = ["# Coring press for the X1 hole", "",
     f"X1's nut hangs below its base plate, so its pad needs a hole in the ground at least {frac(HOLE_MIN)} in across and "
     f"{frac(DEPTH)} in deep (docs/low_clearance.md rounds this to 5 in). Under a beam with a {GAP:g} in gap there is no room to drive a tool straight down, so the beam is the reaction: "
     "a cup on a short screw is turned down into the clay, then backed out with the core in it.", "",
     "## The tool", "",
     f"- **Cup:** {CUP_L:g} in of 1-1/2 in Sch 40 pipe ({CUP_OD:.3f} OD, {CUP_ID:.3f} ID), outside edge at the bottom ground to a sharp bevel, "
     f"a 1/4 in disc welded on top. It cuts a {CUP_OD:.1f} in hole; X1 needs {frac(HOLE_MIN)} in. Two 3/8 in holes across the cup just under the disc take the turning bar.",
     f"- **Screw:** {SCREW_L:g} in of 1\"-8 plain all-thread (an X1 offcut), welded upright in the middle of the disc. The cup turns with it.",
     f"- **Reaction plate:** 4 x 4 x 3/8 with a 1-1/8 in hole and a 1\"-8 plain hex nut welded underneath, on the hole.",
     f"- **Pucks:** 4 x 4 pieces of 2x ({PUCK:g} in), each drilled 1-1/8 in through the middle so the screw can rise into them, plus 1/4 in plywood shims.",
     f"- **Cost:** about ${tot:.0f} in offcuts and one nut; see the table below.", "",
     "## How to use it", "",
     "1. Clear the soil surface where the pad will go; mark the jack's centre under the beam's centre line.",
     "2. Stand the cup on the mark, screw it up through the nut, and slide the plate and pucks in above it, the top puck against the beam (shims to fit).",
     "3. Turn the cup with the bar: each turn takes it 1/8 in down. Stop when the stage below says, or when it stalls.",
     "4. Turn it back up: the screw pulls the cup out of the hole. Knock the core out, add the pucks for the next stage and repeat.",
     "5. When the hole is deep enough, lay the 2x12 pad (drilled to match) and set X1 with its nut in the hole.", "",
     "If the clay is wet the core may stay in the hole: push it down with the cup and core again, or let it dry. "
     "Do not lift the beam with this tool; it only pushes down into the soil.", "",
     "## Stages", "", "| stage | pucks above the plate, in | cup from, in | to, in | turns |", "|---|---|---|---|---|"]
for _, r in st.iterrows():
    L.append(f"| {int(r.stage)} | {r.pucks_in:g} | {r.start_in:g} | {r.end_in:g} | {r.turns:g} |")
L += ["", f"Each stage stops at a full cup ({CUP_L:g} in of core) or where the screw leaves the nut. Puck heights are whole 2x pieces plus 1/4 in shims.", "",
      "## Push and torque (estimate)", "",
      "Undrained shear strength of the clay is not measured; the range is a textbook stiff-clay range, recalled, not looked up. "
      f"End bearing {NC:g} cu on the cup's ring (or its whole end if the core jams), adhesion {ALPHA:g} cu on the walls; "
      f"thread torque with a nut factor of {K_TORQUE:g} (greased).", "",
      "| " + " | ".join(fz.columns) + " |", "|" + "---|" * len(fz.columns)]
for _, r in fz.iterrows():
    L.append("| " + " | ".join(f"{v:,g}" for v in r.values) + " |")
L += ["", "The push is a few hundred pounds at most, well under the dead load on a McIlhenny pier (about 3 kip), so the beam will not lift. "
      "A pocket penetrometer reading on the clay would replace the assumed range.", "",
      "## Parts", "", "| item | cost, $ | status | source |", "|---|---|---|---|"]
for _, r in by.iterrows():
    L.append(f"| {r['item']} | {r['cost, $']:.2f} | {r.status} | {r.source} |")
L += ["", "## X2", "",
      f"X2 needs a {frac(dz.pad_hole_d(dz.BY_KEY['X2']))} in hole. 2-1/2 in Sch 40 pipe (2.875 OD) is exactly that size with no clearance; "
      "a cup of 3 in Sch 40 (3.5 OD) works, at roughly twice the push. Not worked out here.", ""]
(DOC / "coring_press.md").write_text("\n".join(L))
print("wrote docs/coring_press.md")
