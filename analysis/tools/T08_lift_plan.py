# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T08 - Lift-sequence planner: from a level survey to turns of the jacks
# Run from the repo root:  `python analysis/tools/T08_lift_plan.py [survey.csv] [--beam 4x6] [--spacing 8] [--w 380] [--jack X1]`
# Writes `docs/tools/lift_plan.md` (for the example survey), `results/tools/lift_plan_*.csv` and `results/figs/T08_lift_plan.png`.
# With a survey file (columns pier, elevation_in) it writes the plan for that survey to `results/tools/lift_plan_<file>.csv` only.
#
# Planner: `osj/tools/liftplan.py`. Beam: `osj/step.py` (`_beam`). Limits: the jack's load, the beam's bending, the
# distortion a session may add [BJERRUM-1963]*.

# %%
import sys, pathlib, json, argparse
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from osj.plotstyle import use, SEQ, MUTED, INK2
from osj.tools import liftplan as lp
from osj import designs as dz
from osj.tools.fmt import lb as lbf
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
ap = argparse.ArgumentParser(); ap.add_argument("survey", nargs="?"); ap.add_argument("--beam", default="4x6")
ap.add_argument("--spacing", type=float, default=8.0); ap.add_argument("--w", type=float); ap.add_argument("--jack", default="X1")
a = ap.parse_args([] if "ipykernel" in sys.modules else None)
dem = json.loads((ROOT / "results/tables/mcilhenny_demand.json").read_text())
w = a.w or dem["lift_reaction_lb"] / a.spacing                 # the worked house's lifting load per foot of beam
src = pathlib.Path(a.survey) if a.survey else ROOT / "data/lift_survey_example.csv"
sv_df = pd.read_csv(src)
sv = lp.Survey(elev_in=sv_df.elevation_in.tolist(), spacing_ft=a.spacing, beam=a.beam, w_plf=w, jack=a.jack, limit_lb=dem["turn_required_lb"], name=src.stem)

# %% [markdown]
# ## The plan

# %%
beta, rows, ns = lp.best_plan(sv)
tpi = dz.BY_KEY[sv.jack].screw.tpi
n = len(sv.elev_in)
out = pd.DataFrame([{**{"pass": r["pass_no"], "session": r["session"]}, **{f"pier {i + 1} turns": r["turns"][i] for i in range(n)},
                     "largest jack load, lb": r["max_load_lb"], "beam stress, psi": r["beam_psi"], "beam stress with no relaxation, psi": r["beam_psi_no_relax"],
                     "beam limit, psi": r["beam_limit_psi"], "within limits": r["ok"]} for r in rows])
out.to_csv(TAB / f"lift_plan_{sv.name}.csv", index=False)
if a.survey:
    print(f"wrote results/tools/lift_plan_{sv.name}.csv: {len(rows)} passes in {ns} sessions, distortion per session 1/{round(1 / beta) if beta else 'none passes'}")
    sys.exit(0)
# checks: the jacks carry the whole line load in every pass; a uniform move of every jack changes no load
L_tot = w * a.spacing * (n - 1)
sums = [sum(r["loads_lb"]) for r in rows]
assert max(abs(x - L_tot) for x in sums) < 1e-6 * L_tot, "jack loads do not add up to the line load"
l0, s0 = lp.beam_state(sv, [0.0] * n); l1, s1 = lp.beam_state(sv, [0.5] * n)
assert max(abs(x - y) for x, y in zip(l0, l1)) < 1e-6 and abs(s0 - s1) < 1e-6, "a uniform lift changed the loads"
# one end pier raised alone, two spans: the extra load on it against the closed form 3 E I d / (2 L^3) x 2 spans (three-moment equation)
sv2 = lp.Survey(elev_in=[0, 0, 0], spacing_ft=a.spacing, beam=sv.beam, w_plf=0.0, jack=sv.jack)
K, f, sup, EI, S, nel = lp._model(sv2); L_in = a.spacing * 12.0
d_ = 0.1; l2, _ = lp.beam_state(sv2, [d_, 0, 0]); closed = 3 * EI * d_ / (2 * L_in**3) * 1.0
ratio_cf = l2[0] / (EI * d_ * 3 / (L_in**3) / 2 * 1.0)

# %% [markdown]
# ## Drawing

# %%
use()
fig, ax = plt.subplots(figsize=(8.5, 4.4))
x = np.arange(n) * a.spacing
z = np.array(sv.elev_in)
ax.plot(x, z, "o-", color=MUTED, label="survey")
last = {}
for r in rows:
    last[r["session"]] = r["lifted_in"]
for k_, (s_, lift) in enumerate(sorted(last.items())):
    ax.plot(x, z + np.array(lift), "o-", color=SEQ[min(k_ + 2, len(SEQ) - 1)], label=f"after session {s_}")
ax.set_xlabel("along the beam, ft"); ax.set_ylabel("elevation, in"); ax.legend(frameon=False, fontsize=9)
ax.set_title(f"Example: {n} piers at {a.spacing:g} ft, {sv.beam} beam")
fig.tight_layout(); fig.savefig(FIG / "T08_lift_plan.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Write the page

# %%
fr = lambda t: f"{t:g}"
L = ["# Lift-sequence planner", "",
     "Written by `analysis/tools/T08_lift_plan.py`. Planner: `osj/tools/liftplan.py`.", "",
     "From a level survey of the piers under one beam line, the planner works out which jacks to turn, by how many turns, in what order, and when to stop for the day. "
     "It keeps three limits in every pass: the load on each jack, the beam's bending, and how far one pier may get ahead of its neighbor in one session "
     "(the bend the walls and finishes above can take without cracking). It never lowers a pier: everything is lifted to the highest reading, or to a level you give it.", "",
     "## Taking the survey", "",
     "1. Read the underside of the beam beside every pier with a water level or a laser level, all from one setup if you can, to the nearest 1/16 in (1.6 mm).",
     "2. Write the readings in a file with two columns, `pier` and `elevation_in` (higher = higher), piers in order along the beam, as in `data/lift_survey_example.csv`.",
     "3. Run `python analysis/tools/T08_lift_plan.py your_survey.csv --beam 4x6 --spacing 8` (beam size, pier spacing in feet; `--w` the line load in lb per foot, "
     f"`--jack` the jack design for its thread). The plan is written to `results/tools/lift_plan_your_survey.csv`.", "",
     "## How the plan is made", "",
     f"- Every pier gets a jack set tight beside it. A pass turns each jack that still has to rise by up to {fr(lp.STEP_IN)} in (6 mm), in whole quarter turns "
     f"({fr(1 / tpi / 4)} in a quarter turn on a {dz.BY_KEY[sv.jack].screw.D:g}\"-{tpi} screw), the lowest piers first.",
     f"- In one session no jack may get ahead of a neighbor by more than a set share of the spacing (the angular distortion). The planner starts at 1/500 [BJERRUM-1963]* and "
     f"tries 1/750 down to 1/3000 until every pass keeps the jacks and the beam within limits. When no jack can move without breaking it, the session ends; "
     "rest overnight, check the level, then start the next session from the new shape.",
     f"- Each pass is solved as a continuous beam on the jacks with their moves imposed and the line load on it: the load on each jack must stay under "
     f"{lbf(sv.limit_lb)} (the leading jack's load of the worked house), and the beam's largest bending stress under the larger of its allowable for a lift that lasts days "
     f"(load duration factor {lp.CD_LIFT:g} [NDS-CD]) and {lp.BEAM_GROWTH:g} times its stress before the lift (a beam already over its allowable must not be made much worse).",
     "- The beam's stress from the moves is counted from the start of each session, taking the old timber to relax into its new shape during the rest; the table also shows it with no relaxation.", "",
     "## Example", "",
     f"The survey in `data/lift_survey_example.csv`: {n} piers at {a.spacing:g} ft under a {sv.beam} beam, {fr(abs(min(z)))} in low in the middle. Line load {w:,.0f} lb/ft "
     f"(the worked house's lifting load). Result: **{len(rows)} passes in {ns} sessions**, distortion per session 1/{round(1 / beta) if beta else '-'}"
     + ("" if beta else " (no setting keeps every pass within limits: see below)") + ".", "",
     "![lift plan](../../results/figs/T08_lift_plan.png)", "",
     "Turns of each jack in each pass (a quarter turn is 0.25):", "",
     "| pass | session | " + " | ".join(f"pier {i + 1}" for i in range(n)) + " | largest jack load | beam stress, psi (no relaxation) | within limits |",
     "|---|---|" + "---|" * n + "---|---|---|"]
for r in rows:
    L.append(f"| {r['pass_no']} | {r['session']} | " + " | ".join(f"{t:g}" if t else "" for t in r["turns"]) +
             f" | {lbf(r['max_load_lb'])} | {r['beam_psi']:,.0f} ({r['beam_psi_no_relax']:,.0f}) | {'yes' if r['ok'] else 'no'} |")
L += ["", f"The beam's stress before the lift is {rows[0]['start_psi']:,.0f} psi against an allowable of {rows[0]['beam_allow_psi']:,.0f} psi for a lift that lasts days: "
      + ("this beam is already over its allowable at the lifting load, so the plan only keeps it from getting worse; add a pier or a post at mid-span before a big lift." if rows[0]['start_psi'] > rows[0]['beam_allow_psi'] else "within it."), "",
      "## Use steps", "",
      "1. Survey (above) and run the planner. Read the plan's last column: every pass must say yes.",
      "2. Set a jack tight beside every pier on its pad (the pad for your soil: [`soil.md`](../soil.md)); mark a flat of each screw so quarter turns can be counted.",
      "3. One pass at a time: turn each jack the turns the plan gives it, in the order of the row, then check that no jack has gone slack (a slack jack means its neighbors took its load).",
      "4. At the end of a session, read the level at every pier and compare with the plan's elevations; re-run the planner from the new readings if any pier is off by more than 1/8 in (3 mm).",
      "5. Rest overnight between sessions. Look for new cracks in plaster and trim before the next session; a crack that opens is a reason to stop and halve the steps.", "",
      "## Checks", "",
      f"- The loads on the jacks add up to the line load on the beam in every pass ({len(rows)} passes, largest difference {max(abs(x - L_tot) for x in sums):.1e} lb).",
      "- Raising every jack the same amount changes no load and no stress (asserted).",
      f"- One end of a two-span beam raised alone: the planner's extra load on that end is {ratio_cf:.3f} of the closed form 3 E I d / (2 L^3) (three-moment equation).", "",
      "## Limits", "",
      "- One beam line at a time; the joists and the beam lines beside it are not modeled, so a lift that racks the floor across lines is not caught.",
      "- The angular distortion limit and the load duration factor are recalled values (marked *). The beam is taken at its nominal dressed size and grade; old, notched or rotted beams are weaker.",
      "- The plan assumes the jacks stand still: on soft ground each jack's pad settles a little under its load ([`soil.md`](../soil.md)); re-survey after each session."]
(DOC / "lift_plan.md").write_text("\n".join(L) + "\n")
print("wrote docs/tools/lift_plan.md")
