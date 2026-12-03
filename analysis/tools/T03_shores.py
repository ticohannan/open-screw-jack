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
LAPS_IN = (24, 36)
OFFSET = sh.POST["d"]                 # in, the step in the load path: the posts sit side by side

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
        rows.append(dict(height_ft=hf, build=f"lapped {lap} in", lap_in=lap, allowable_lb=round(r["allowable"]), nds_formula_lb=round(nds),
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
L += ["", "## What it means", "",
      f"- The single post has no bending, so the model returns the column formula itself; the lapped rows differ from it only by the bending at the lap.",
      f"- **A lapped pair is weaker than one continuous post of the same height,** carrying {tab[tab.lap_in > 0].share_of_single.min():.0%} to {tab[tab.lap_in > 0].share_of_single.max():.0%} of it. The {din(OFFSET, 1)} step in the load path bends the posts at the lap; "
      f"the doubled section there does not make up for it. At 10 ft (3.05 m): single {lbf(s10)}, lapped 36 in {lbf(l10)}.",
      "- A longer lap helps, most at short heights.",
      f"- Clamp slip is small at these loads (the slip column); the pair slips 1/16 in (1.6 mm) at {lbf(SLIP_16)}, and "
      f"{din(SLIP_WORK)} at the working pier load of {lbf(kit.DEMAND_WORK)}. Slip does not govern; the bending at the lap does.",
      f"- None of the lapped shores taller than {tab[(tab.lap_in > 0) & (tab.allowable_lb >= kit.DEMAND_WORK)].height_ft.max()} ft carries the working pier load of {lbf(kit.DEMAND_WORK)} by this check. Use them for the light supports "
      "around a repair; put the jacks under the heavy points.",
      "- The maker's ratings for its clamp shores are higher because they come from load tests on dry Douglas fir No.1 with a 2.5:1 factor on failure [ELLIS]; "
      "these are allowable-stress figures for wet Southern Pine No.2.", ""]
(DOC / "shores.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/shores.md")
