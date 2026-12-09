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

# cup: 1-1/2 in Sch 40 pipe, outside edge beveled sharp at the bottom, 1/4 in disc welded on top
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
BUY = [("1-1/2\" Sch 40 black pipe cutoff, 2 in", 2.00, "estimate", "shop scrap or a nipple; cut the threads off"),
       ("1/4 x 2 in disc and 3/8 x 4 x 4 plate", 3.00, "estimate", "flat-bar cutoffs [SSLP]"),
       ("1\"-8 plain rod, 3-1/4 in", 3.40, "excerpt", "cutoff of the X1 stick, Bolt Depot 23615 [BOLTDEPOT]"),
       ("1\"-8 plain hex nut", 1.39, "excerpt", "US Cargo Control HNG2-100 [USCC]"),
       ("three 2x4 x 4 in pucks, 1-1/8 hole", 0.0, "estimate", "scrap"),
       ("3/8 steel bar, 12 in (turning bar)", 2.00, "estimate", "any 3/8 rod or a long bolt")]
by = pd.DataFrame(BUY, columns=["item", "cost, $", "status", "source"])
tot = by["cost, $"].sum()

# %% [markdown]
# ## Drawing: the press at the start of the first stage

# %%
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from osj import kit
from osj.kit import inch, lbf
FIG = ROOT / "results/figs"
P0 = float(st.pucks_in.iloc[0])
fig, ax = plt.subplots(figsize=(5.2, 5.6))
ax.add_patch(Rectangle((-6, -6), 12, 6, fc="#c9b79c", ec="none")); ax.text(-5.7, -5.6, "ground", fontsize=8)
ax.add_patch(Rectangle((-6, GAP), 12, 1.6, fc="#e8cfa8", ec="k")); ax.text(-5.7, GAP + 0.6, "beam", fontsize=8)
zc = 0.0                                                    # cup standing on the ground
ax.add_patch(Rectangle((-CUP_OD / 2, zc), CUP_OD, CUP_L, fc="#9aa4ad", ec="k")); ax.add_patch(Rectangle((-CUP_ID / 2, zc), CUP_ID, CUP_L, fc="w", ec="k", lw=0.5))
ax.add_patch(Rectangle((-1, zc + CUP_L), 2, DISC_T, fc="#6f7b85", ec="k"))
ax.add_patch(Rectangle((-0.5, zc + CUP_L + DISC_T), 1, SCREW_L, fc="#b8c0c7", ec="k"))
zp = GAP - P0 - PLATE_T
ax.add_patch(Rectangle((-2, zp), 4, PLATE_T, fc="#6f7b85", ec="k")); ax.add_patch(Rectangle((-0.75, zp - NUT_H), 1.5, NUT_H, fc="#555", ec="k"))
ax.add_patch(Rectangle((-2, zp + PLATE_T), 4, P0, fc="#d9b38c", ec="k"))
for txt, z in (("pucks", zp + PLATE_T + P0 / 2), ("reaction plate", zp + PLATE_T / 2), ("nut welded under the plate", zp - NUT_H / 2),
               ("screw", zc + CUP_L + DISC_T + 0.5), ("disc", zc + CUP_L + DISC_T / 2), ("cup, beveled edge down", zc + CUP_L / 2)):
    ax.annotate(txt, (2.1 if "pl" in txt or "puck" in txt else 1.1, z), (3.0, z), fontsize=8, va="center", arrowprops=dict(arrowstyle="-", lw=0.5))
ax.plot([-6, 6], [0, 0], "k", lw=1); ax.set_xlim(-6, 6.5); ax.set_ylim(-5.5, GAP + 1.6); ax.set_aspect("equal")
ax.set_ylabel("in above the ground"); ax.set_xlabel("in"); ax.set_title(f"Coring press under a {GAP:g} in gap, stage 1", fontsize=9)
fig.tight_layout(); fig.savefig(FIG / "CP_press.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## CAD: the two weldments as STEP
# `cad/step/coring_press.step`: the cup with its disc and screw, and the reaction plate with its nut, placed as at the
# start of stage 1. Plain cylinders for the threads; the bevel on the cup is modeled.

# %%
import cadquery as cq
from osj import cad as ocad
bev = 0.5 * (CUP_OD - CUP_ID) - 0.02
cup = ocad.tube(CUP_OD, CUP_ID, CUP_L).cut(
    cq.Workplane("XZ").polyline([(CUP_OD / 2, 0), (CUP_OD / 2, bev / math.tan(math.radians(30))), (CUP_OD / 2 - bev, 0)]).close().revolve(360, (0, 0, 0), (0, 1, 0)).val())
bar = cq.Workplane("YZ").circle(0.375 / 2).extrude(CUP_OD + 1, both=True).translate((0, 0, CUP_L - 0.5)).val()
cup = cup.cut(bar)
disc = cq.Workplane("XY").rect(2, 2).extrude(DISC_T).edges("|Z").chamfer(0.25).val().translate((0, 0, CUP_L))
screw = ocad.rod(1.0, SCREW_L).translate((0, 0, CUP_L + DISC_T))
zp = GAP - P0 - PLATE_T
rplate = ocad.plate(4, PLATE_T, hole=1.125).translate((0, 0, zp))
rnut = ocad.hexnut(1.0, 1.5, NUT_H).translate((0, 0, zp - NUT_H))
asm = cq.Assembly(name="coring_press")
for nm, sh, col in (("cup", cup, (0.6, 0.64, 0.68)), ("disc", disc, (0.43, 0.48, 0.52)), ("screw", screw, (0.72, 0.75, 0.78)),
                    ("reaction_plate", rplate, (0.43, 0.48, 0.52)), ("nut", rnut, (0.33, 0.33, 0.33))):
    asm.add(sh, name=nm, color=cq.Color(*col, 1.0))
(ROOT / "cad/step").mkdir(parents=True, exist_ok=True)
asm.save(str(ROOT / "cad/step/coring_press.step"))
steel_lb = sum(x.Volume() for x in (cup, disc, screw, rplate, rnut)) * 0.2836
print(f"wrote cad/step/coring_press.step; steel {steel_lb:.1f} lb")

# %%
HG = dz.ground_hole_d(X1); HP = dz.pad_hole_d(X1)
A, B = kit.PAD_A, kit.PAD_B
def mm(x): return f"{x * 25.4:.0f} mm"
L = ["# Coring press for the X1 hole", "",
     f"X1's nut hangs below its base plate, so the pad needs a {inch(HP)} hole and the ground under it a hole {HG:g} in ({mm(HG)}) across and "
     f"{frac(DEPTH)} in ({mm(DEPTH)}) deep; other pages around the depth to 5 in. Under a beam with a {inch(GAP)} gap there is no room to drive a tool straight down, so the beam is the reaction: "
     "a cup on a short screw is turned down into the clay, then backed out with the core in it. "
     "Pads, packers and cribs named here are defined in [`docs/site_kit.md`](site_kit.md); the jack is in [`docs/low_clearance.md`](low_clearance.md).", "",
     "![press](../results/figs/CP_press.png)", "",
     f"CAD: [`cad/step/coring_press.step`](../cad/step/coring_press.step) (cup with disc and screw; reaction plate with nut; {steel_lb:.1f} lb ({steel_lb * 0.4536:.1f} kg) of steel).", "",
     "## Cut list", "",
     "| piece | material | size | work |", "|---|---|---|---|",
     f"| cup | 1-1/2 in Sch 40 black pipe ({CUP_OD:.3f} in OD, {CUP_ID:.3f} in ID; {mm(CUP_OD)} / {mm(CUP_ID)}) | {inch(CUP_L)} long, ends square | grind the outside of one end to a sharp edge, about 30 degrees, leaving the bore untouched; "
     "drill two 3/8 in (10 mm) holes through both walls, 1/2 in (13 mm) below the other end, for the turning bar |",
     f"| disc | 1/4 in flat bar | 2 x 2 in ({mm(2)}), corners knocked off | none |",
     f"| screw | 1\"-8 plain all-thread (an X1 cutoff) | {inch(SCREW_L, 0)} long | chamfer both ends so the nut starts |",
     "| reaction plate | 3/8 in flat bar | 4 x 4 in (102 x 102 mm) | drill 1-1/8 in (29 mm) in the middle |",
     "| nut | 1\"-8 plain hex nut | | none |",
     f"| pucks | treated 2x4 or 2x6 cutoff | three, 4 x 4 in ({mm(4)}) by {inch(PUCK)} | drill 1-1/8 in (29 mm) through the middle of each |",
     f"| shims | 1/4 in plywood | two, 4 x 4 in | drill 1-1/8 in (29 mm) |",
     "| turning bar | 3/8 in steel rod or a long 3/8 bolt | 12 in (305 mm) | none |", "",
     "## Build", "",
     "1. Tack the disc on the square end of the cup, centered. Weld all around with a 1/8 in (3 mm) fillet.",
     "2. Stand the screw upright in the middle of the disc. Check it square to the disc from two sides, tack, check again, then weld all around with a 3/16 in (5 mm) fillet. "
     "The cup must run true when the screw turns: spin it in the nut and look for wobble before the final weld.",
     "3. Thread the nut onto a spare piece of rod, pass the rod through the plate's hole, and hold the nut against the plate so the two are in line. Weld the nut to the plate on three flats. Remove the rod.",
     "4. Clean spatter off the thread; run the nut over the full length of the screw. Grease the thread.",
     "5. Check: with the cup on the bench and the plate screwed down to the disc, the plate's top is "
     f"{inch(CUP_L + DISC_T + NUT_H + PLATE_T, 1)} above the bench, so the press goes under a {inch(GAP)} gap with room for the first puck.", "",
     "## Using it under a sunken beam", "",
     f"The steps are for a {inch(GAP)} gap between the ground and the underside of the beam, the lowest case. One person can do it lying beside the beam; nobody goes under it.", "",
     "1. **Check the beam is carried.** The piers either side still hold it; if one has failed, build a short crib beside it first (`docs/site_kit.md`).",
     f"2. **Clear and level** the ground for the pad: {inch(A.layers[0].length)} across the beam and {inch(A.layers[0].width, 0)} along it for pad A. "
     f"For pad B under this gap, scrape a recess {inch(B.layers[1].width, 0)} across by {inch(B.layers[1].length)} along the beam and {inch(B.layers[1].t)} deep with a flat spade or a hoe worked from the side, "
     "and lay the two lower boards in it with their notches together; core through the notch.",
     "3. **Mark the center** under the beam's center line.",
     f"4. **Set the press:** stand the cup on the mark, bevel down, with the plate screwed down close to the disc. Slide the first pucks in on top of the plate and turn the plate up by hand until the top puck is tight against the beam. Use shims to take up the last {inch(0.25, 0)}.",
     "5. **Core:** put the bar through the cup and turn it clockwise seen from above. The plate cannot turn (it is pinned between the pucks and the beam by the push), so the screw winds the cup down, 1/8 in (3 mm) a turn. "
     "Count turns and stop at the number in the stage table, or sooner if it stalls.",
     "6. **Pull the core:** turn the other way until the cup is out of the ground and the pucks are loose. Take the press out, knock the core out of the cup with the bar.",
     "7. **Next stage:** put the cup back in the hole, add pucks as the table says, tighten against the beam and core again. Repeat to full depth.",
     f"8. **Check the hole:** {HG:g} in ({mm(HG)}) across, {frac(DEPTH)} in ({mm(DEPTH)}) deep or more, sides clean. Lay pad A over it, hole over hole, grain across the beam, and set X1 with its nut hanging in the hole (`docs/low_clearance.md`).", "",
     "If the clay is wet the core may stay in the hole: push the cup down over it again, or let the hole dry for a day. If the cup will not start, wet the surface and try again; do not hammer on it. "
     "Do not lift the beam with this tool: it only pushes down into the soil, and its thread is not rated for a pier's load.", "",
     "## Stages", "", "| stage | pucks above the plate | cup from | to | turns |", "|---|---|---|---|---|"]
for _, r in st.iterrows():
    L.append(f"| {int(r.stage)} | {r.pucks_in:g} in ({mm(r.pucks_in)}) | {r.start_in:g} in ({mm(r.start_in)}) | {r.end_in:g} in ({mm(r.end_in)}) | {r.turns:g} |")
L += ["", f"Each stage stops at a full cup ({inch(CUP_L)} of core) or where the screw leaves the nut. Puck heights are whole 2x pieces plus 1/4 in shims.", "",
      "## Push and torque (estimate)", "",
      "The clay's undrained shear strength has not been measured on site. The range used is \"stiff\" clay, 0.5 to 1.0 ton per sq ft "
      "(1,000 to 2,000 psf; 48 to 96 kPa), from the consistency table of the TxDOT Geotechnical Manual [TXDOT-GEO]; the same table gives 1.0 to 2.0 ton per sq ft for very stiff clay, "
      "which doubles the figures below. "
      f"End bearing {NC:g} cu on the cup's ring (or its whole end if the core jams) and adhesion {ALPHA:g} cu on the walls are textbook pile factors for clay, recalled and not re-read*; "
      f"thread torque uses a nut factor of {K_TORQUE:g} (greased).", "",
      "| clay cu | push, open cup | push, plugged cup | torque | on a 12 in (305 mm) bar |", "|---|---|---|---|---|"]
for _, r in fz.iterrows():
    L.append(f"| {r['clay cu, psf']:,.0f} psf ({r['clay cu, psf'] * 0.04788:.0f} kPa) | {lbf(r['push, open cup, lb'])} | {lbf(r['push, plugged cup, lb'])} | "
             f"{r['torque, ft-lb']:g} ft-lb ({r['torque, ft-lb'] * 1.3558:.0f} N-m) | {r['on a 12 in bar, lb']:g} lb ({r['on a 12 in bar, lb'] * 4.448:.0f} N) |")
L += ["", f"The push is a few hundred pounds at most, well under the dead load on a McIlhenny pier ({lbf(kit.DEMAND_WORK)}), so the beam will not lift. "
      "A pocket penetrometer reading on the clay would replace the assumed range.", "",
      "## Parts", "", "| item | cost, $ | status | source |", "|---|---|---|---|"]
for _, r in by.iterrows():
    L.append(f"| {r['item']} | {r['cost, $']:.2f} | {r.status} | {r.source} |")
X2_ = dz.BY_KEY["X2"]
L += ["", f"About ${tot:.0f} for cutoffs and one nut.", "",
      "## X2", "",
      f"X2 needs a {dz.ground_hole_d(X2_):g} in ({mm(dz.ground_hole_d(X2_))}) hole in the ground and a {inch(dz.pad_hole_d(X2_))} hole in the pad. "
      f"The cup is 2-1/2 in Sch 40 pipe (2.875 in OD), which clears the nut's corners ({X2_.af / math.cos(math.radians(30)):.2f} in) by about 1/8 in on the diameter. "
      "Its push is roughly twice X1's. The stage table and the screw for it are not worked out here.", "",
      "## Sources", "", "[TXDOT-GEO] clay consistency and strength; [SSLP], [BOLTDEPOT], [USCC] prices. Full entries in `docs/bibliography.md`.", ""]
(DOC / "coring_press.md").write_text("\n".join(L))
print("wrote docs/coring_press.md")
