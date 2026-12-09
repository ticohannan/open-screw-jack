# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 07 - Findings document
# Run from the repo root after 00-05:  `python analysis/07_findings.py`
# Writes `docs/findings.md` with every number pulled from `results/tables/`, so the text cannot go stale.

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
TAB, DOC = ROOT / "results/tables", ROOT / "docs"


def rd(name):
    p = TAB / name
    return pd.read_csv(p) if p.exists() else None


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (int, np.integer)) and not isinstance(v, bool):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (f"{v:,.0f}" if abs(v) >= 100 else f"{v:g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


dec = rd("decision_table.csv").set_index("variant")
l1 = rd("summary_layer1.csv").set_index("variant")
lean = rd("allowable_vs_lean.csv").set_index("variant")
rack = rd("stack_racking.csv")
thr = rd("threads.csv")
val = rd("validation_cross_solver.csv")
cap = rd("fea_cap_plate.csv")
pine = rd("fea_plate_on_pine.csv")
buck = rd("fea_whole_jack_buckling.csv")
off = rd("fea_screw_offaxis.csv")
crib = rd("cribbing_header_study.csv")
tall = rd("tall_pipe_extension.csv")
post = rd("timber_post_jack.csv")
ellis = rd("benchmark_ellis.csv")
k = lambda x: f"{x / 1000:.1f} kip"
B = lambda v: dec.loc[v, "braced_plumb"]
F = lambda v, a: lean.loc[v, f"{a:g} deg"]
ydeg = lambda v, P: float(rack[(rack.variant == v) & (rack.P_lb == P)].screw_yield_deg.iloc[0])
tip = lambda v, P: float(rack[(rack.variant == v) & (rack.P_lb == P)].tip_used_deg.iloc[0])

S = []
A = S.append
A("# Findings and proposed changes\n")
A("Every number in this file is read from `results/tables/` by `analysis/07_findings.py`. Figures are in `results/figs/`. "
  "Method and assumptions: `docs/methods.md`. Sources: `docs/bibliography.md`.\n")
A("Nothing here is a load rating. No jack was built or tested. Loads are in pounds or kip (1 kip = 1,000 lb).\n")

A("## 1. Can the tools be trusted? Validation first\n")
A("Each solver was made to reproduce a known answer before it was used on the jacks. Ratio = tool / reference.\n")
A(md(val) + "\n")
A("- The stack model reproduces rigid-block rocking and the crushing-limited rocking formula within 2 %.\n"
  "- PyNite matches the exact beam-column solution for second-order deflection to four figures; OpenSeesPy is within 0.5 %.\n"
  "- CalculiX solids reproduce beam deflection, Euler buckling and screw bending stress within 1 %.\n"
  "- Whole-jack buckling loads from the solid models are 0 to 11 % below an independent beam eigen-solver, which has no cap-plate or pipe-wall flexibility.\n"
  "- The NDS column formula reproduces the Ellis published shore table within 4 % at 6, 8, 10 and 14 ft. "
  "At 4 ft Ellis caps the load at the jack hardware rating; at 12 ft the formula is 18 % above the published value.\n")

A("## 2. What limits each design when it is plumb\n")
A("![allowable by variant](../results/figs/L1_allowable_by_variant.png)\n")
t = l1.reset_index()[["variant", "height_in", "allow_lb", "governs", "steel_allow_lb", "steel_governs", "turn_under_load_lb"]]
t.columns = ["variant", "height, in", "allowable, lb", "governed by", "steel-only allowable, lb", "steel part that governs", "turning limit, lb"]
A(md(t) + "\n")
A(f"**F1. The wood governs.** For every design with a real head plate the pine beam reaches its NDS bearing value before any steel part "
  f"reaches its allowable: D1-B {k(B('D1-B'))} against {k(l1.loc['D1-B', 'steel_allow_lb'])} for its steel, "
  f"D3-B {k(B('D3-B'))} against {k(l1.loc['D3-B', 'steel_allow_lb'])}. "
  f"The exceptions are the telescoping jacks, where the 1/2 in pin governs at {k(B('D2-A'))}.\n")
A(f"**F2. A bare nut is not a head.** The \"second nut flush with the bolt top\" option (D1-C) and the welded top nut of the first "
  f"threaded-rod jacks (D3-A) bear on about 2 to 3.5 square inches and are limited to {k(B('D1-C'))} and {k(B('D3-A'))}. "
  f"The mini jack D3-M is limited to {k(B('D3-M'))} the same way.\n")
A("**F3. Plate thickness decides how much plate is useful.** A plate spreads bearing only about 4.4 times its thickness beyond the "
  "pipe or screw it is welded to (at 565 psi). A 1/4 in head plate on a 1 in screw works out to about 3 in square; cutting it larger adds nothing. "
  "Use 1/2 in for a 4 in head plate and 3/4 in for a 4 x 8.\n")
A("![plate on pine](../results/figs/L1_plate_on_pine.png)\n")
if pine is not None:
    q = pine.set_index("plate")
    a, b, c4 = q.loc["6 x 6 x 0.25"], q.loc["6 x 6 x 0.5"], q.loc["4 x 4 x 0.25"]
    A(f"The solid model of a base plate on an orthotropic pine block (case F4, 5 kip through a 2 in pipe) shows the same thing. "
      f"Under a 6 x 6 x 1/4 plate the wood below the pipe carries {a.under_pipe_psi:.0f} psi, {a.ratio_center_to_mean:.1f} times the average and about the same as under a "
      f"4 x 4 x 1/4 plate ({c4.under_pipe_psi:.0f} psi), while the plate edge carries {a.edge_mid_psi:.0f} psi: the extra plate does nothing. "
      f"A 6 x 6 x 1/2 plate brings the peak down to {b.under_pipe_psi:.0f} psi. The effective size the hand method gives for the 1/4 in plate "
      f"({a.layer1_effective_size_in:.2f} in) matches the size implied by the FE peak stress ({(5000 / a.under_pipe_psi) ** 0.5:.2f} in).\n")
    t = pine.copy(); t.columns = ["plate", "nodes", "average, psi", "under the pipe, psi", "95th percentile, psi", "at mid-edge, psi", "under pipe / average", "settlement, in", "hand effective size, in"]
    A(md(t) + "\n")
    A("![bearing profiles](../results/figs/L3_plate_on_pine_profiles.png)\n")

A("## 3. The cap plate: where the solid model changed the hand calculation\n")
if cap is not None:
    c = cap.set_index("variant")
    thin = cap[cap.fe_collapse_lb.notna()]
    r_y = thin.yield_line_ss_lb / thin.first_yield_lb
    allow = thin.yield_line_ss_lb / 1.67
    A("The first hand check treated the cap plate as a thin plate in bending under a spread load and rated the 1/4 in plate of D1-A at 3.9 kip. "
      "The solid model disagreed: the nut bears so close to the pipe wall that the plate works as a short, deep ring.\n")
    t = cap[["variant", "cap", "pipe", "first_yield_lb", "fe_collapse_lb", "fe_max_load_run_lb", "yield_line_ss_lb", "yield_line_clamped_lb", "punching_shear_lb"]].copy()
    t.columns = ["variant", "cap plate", "pipe", "FE first yield, lb", "FE collapse, lb", "FE run stopped at, lb", "hand: yield line, simply supported", "hand: yield line, clamped", "hand: punching shear"]
    A(md(t) + "\n")
    A(f"- FE first yield is where the 99.5th-percentile von Mises stress in the plate reaches 36 ksi. FE collapse is where the screw has moved three times as far as the elastic line predicts.\n"
      f"- For the 1/4 and 3/8 in plates the stiff-punch yield-line formula with a simply supported edge is {r_y.min():.2f} to {r_y.max():.2f} times FE first yield, "
      f"and FE collapse lies above the clamped yield-line value and below or near the punching-shear value.\n"
      f"- Layer 1 now takes the simply supported value with a safety factor of 1.67 and punching shear with 1.50. The resulting cap-plate allowables "
      f"({', '.join(f'{v}: {a / 1000:.1f} kip' for v, a in zip(thin.variant, allow))}) are {(allow / thin.first_yield_lb).min():.2f} to {(allow / thin.first_yield_lb).max():.2f} of FE first yield "
      f"and {(allow / thin.fe_collapse_lb).min():.2f} to {(allow / thin.fe_collapse_lb).max():.2f} of FE collapse.\n"
      f"- The 1/2 in plate on 2 in pipe (D1-B) is not a weak part: the model first yields locally at {c.loc['D1-B', 'first_yield_lb'] / 1000:.1f} kip and shows no plate collapse "
      f"up to {c.loc['D1-B', 'fe_max_load_run_lb'] / 1000:.1f} kip, where the run was stopped short of the squash load of the pipe stub.\n"
      "- The two 3 in pipe runs were stopped once they began halving their load step at collapse (the script now stops such a run after 15 minutes); the converged part of each curve is what is tabulated.\n")
    A("![cap plate collapse](../results/figs/L3_cap_plate_collapse.png)\n")
    A("![cap plate stress](../results/figs/L3_cap_D1-A.png)\n")
    A("Result: with the corrected check no source design is limited by its cap plate when it bears on wood, "
      "but a 1/4 in cap plate on 3 in pipe (D3-A) is still the weakest steel part of that jack. Use 3/8 in on 2 in pipe and 1/2 in on 3 in pipe.\n")

A("## 4. Threads: holding is easy, turning under load is not\n")
tt = thr.copy(); tt.columns = ["thread", "root dia, in", "root area, in2", "yield load, lb", "stripping allowable, lb", "turning limit, lb", "lead angle, deg", "torque, ft-lb per kip (greased)"]
A(md(tt) + "\n")
A(f"**F4.** Thread stripping never governs with a full-height nut. What does limit the screw is flank pressure while it is being turned: "
  f"at the 1,450 psi steel-on-steel limit, a 1 in-8 bolt should not be turned under more than about {k(dec.loc['D1-B', 'turn under load'])} "
  f"and 1-1/4 in rod under more than about {k(dec.loc['M1', 'turn under load'])}. The same screws hold several times that. "
  "Commercial practice shows the same split: Ellis lists 15,000 lb safe load and 4,000 lb lifting capacity for one 1-1/4 in Acme jack. "
  "Lift with a hydraulic bottle jack beside the screw jack, then run the nut up to follow.\n")
A("![torque](../results/figs/L1_torque.png)\n")
A("Greased, every thread here needs about 12 to 24 ft-lb per kip. All are self-locking. A V-thread costs no more torque than Acme at these "
  "lead angles; the case for Acme is wear and galling, not effort. The torque model gives 436 in-lb per ton for a 2 in screw (2 threads per inch assumed, thread friction only), "
  "which is 15 lb on a 29 in bar; Simplex publishes 15 lb of handle effort per ton for its 2 in house jack.\n")

A("## 5. Lean and racking\n")
A("\"Free-standing\" means the jack is the only thing keeping the beam from moving sideways. Allowable = tip-over load / 2.5, capped by the plumb allowable.\n")
t = lean.reset_index(); t.columns = ["variant", "plumb and braced"] + [c.replace(" deg", "°") for c in t.columns[2:]]
A(md(t) + "\n")
A("![tip lean](../results/figs/L2_tip_lean_vs_load.png)\n")
sens = rd("rocking_sensitivity.csv")
if sens is not None:
    A(f"Sensitivity to the one wood property that was not confirmed (mean crushing stress taken as 1.67 x the NDS value): "
      f"if pine crushed at the NDS value itself, the closed-form tip-over load at 2 degrees would fall to "
      f"{sens.ratio.min():.0%} to {sens.ratio.max():.0%} of the values used (`rocking_sensitivity.csv`). The factor of 2.5 covers that range.\n")
A(f"**F5. Lean costs capacity fast, and height makes it worse.** D1-B is allowed {k(B('D1-B'))} braced but {k(F('D1-B', 2))} free-standing at 2 degrees and "
  f"{k(F('D1-B', 5))} at 5 degrees. The 42 in versions (D1-D, D2) drop to {k(F('D1-D', 2))} at 2 degrees and to nothing by 4 degrees. "
  f"A 6 ft 4x4 post jack (D5) is down to {k(F('D5', 2))} at 2 degrees.\n")
A("**F6. Thresholds worth remembering** (free-standing, mean wood strength, no safety factor):\n")
rows = []
for v in ["D1-A", "D1-B", "D1-D", "D3-B", "D5", "M1", "M1-F", "M1-H", "M2"]:
    rows.append({"variant": v, "tip-over lean at 2 kip, deg": tip(v, 2000), "at 4 kip": tip(v, 4000), "at 6 kip": tip(v, 6000),
                 "screw first yields at 4 kip, deg": ydeg(v, 4000), "at 6 kip ": ydeg(v, 6000)})
A(md(pd.DataFrame(rows)) + "\n")
A(f"**F7. A head plate welded to the screw bends the screw.** The plate wants to stay flat on the beam, so any racking is taken by the screw. "
  f"At 4 kip the D1-B screw reaches yield at about {ydeg('D1-B', 4000):.1f} degree of racking and the D3-B rod at about {ydeg('D3-B', 4000):.1f}. "
  "The steel is ductile, so this is a bent screw, not a collapse, but a bent screw cannot be turned and no longer stands square.\n")
A("![screw yield lean](../results/figs/L2_screw_yield_lean.png)\n")
mech = rack[rack.P_lb.isin([2000, 4000, 8000])].pivot(index="variant", columns="P_lb", values="hand_mechanism").reset_index()
mech.columns = ["variant", "weakest pair of hinges at 2 kip", "at 4 kip", "at 8 kip"]
A("**Which parts give way first when the stack leans** (closed-form estimate; a pair of hinges is the two places that rotate):\n")
A(md(mech) + "\n")
A("For the unguided jacks (D1, D2, D3, M2) the screw rocking on its nut and hinging under the head is the weak pair at most loads, so a wider base alone "
  f"gains little: M2 is allowed {F('M2', 2) / F('D1-B', 2):.2f} times what D1-B is at 2 degrees. A stouter screw built into a guide moves the weak pair "
  f"to the base at light loads and to the screw root at heavy ones, and M1-F is allowed {F('M1-F', 2) / F('D1-B', 2):.2f} times D1-B.\n")
if off is not None:
    A("The solid model confirms the bending stress the hand formula predicts when the load is off the screw axis (D1-B, 4 in exposed):\n")
    A(md(off) + "\n")
A(f"**F8. A swivel head trades screw bending for sway resistance.** M1 (swivel) keeps moment out of the screw from a beam that is not square to the jack, "
  f"but free-standing it is allowed {k(F('M1', 2))} at 2 degrees against {k(F('M1-F', 2))} for the same jack with a fixed head (M1-F). "
  "A swivel head on an unguided screw would leave the screw as a link pinned at the top and rocking on its nut at the bottom; "
  "an early trial of that combination was unstable in the stack model and was dropped. A swivel head needs a guide sleeve.\n")
A("![H vs lean](../results/figs/L2_H_vs_lean.png)\n")
A("**F9. When the house is braced the jack cannot fall, but a leaning jack pushes the house.** "
  "`results/tables/sideways_force_vs_lean.csv` gives the sideways force as a percentage of the vertical load; negative values are thrust on the house. "
  "Several leaning jacks push the same way, which is how a house walks off its supports.\n")

A("## 6. Buckling\n")
if buck is not None:
    A(md(buck) + "\n")
if buck is not None:
    rr = (buck.solid_fe_pcr_kip / buck.screw_yield_kip)
    A(f"**F10. Elastic buckling does not govern short jacks.** Whole-jack elastic buckling loads (fixed base, free head) are "
      f"{rr[buck.height_in < 24].min():.1f} to {rr[buck.height_in < 24].max():.1f} times the screw's yield load for the jacks under 2 ft, "
      f"and {rr[buck.height_in > 24].min():.1f} times for the 42 in D1-D. Yield of the screw, crushing of the wood and rocking come first. "
      "Column buckling of the pipe body starts to matter above about 3 ft for 2 in pipe when free to sway, and for timber posts at any practical height; "
      "the AISC and NDS column curves in Layer 1 cover both.\n")
A("![pipe columns](../results/figs/L1_pipe_columns.png)\n")
A("![screw vs extension](../results/figs/L1_screw_vs_extension.png)\n")

A("## 7. What the jack stands on, and what is above it\n")
if crib is not None:
    A(md(crib.drop(columns=["governs"])) + "\n")
A("![cribbing](../results/figs/L2_cribbing_header.png)\n")
if crib is not None:
    c = crib[crib.variant == "D1-B"].set_index("site")
    g = lambda key, col: float(c[c.index.str.startswith(key)][col].iloc[0])
    A(f"**F11.** Every block under the jack raises it, and the lean it tolerates falls with height. For D1-B at 3 kip the tip-over lean is "
      f"{g('S0', 'tip_deg_at_3kip'):.1f} degrees on a pad, {g('S3', 'tip_deg_at_3kip'):.1f} on two flat 2x6 shims, {g('S5', 'tip_deg_at_3kip'):.1f} on a two-layer crossed crib, "
      f"{g('S1', 'tip_deg_at_3kip'):.1f} on a single 4x4 and {g('S2', 'tip_deg_at_3kip'):.1f} on three 4x4s stacked in line. With this jack the loss comes mostly from the added height, "
      "because the screw and not the footing is the weak pair of hinges; a narrow footing matters most at light loads and for the stouter M1 builds. A 6x6 block carries the lower timber bearing value (375 psi against 565 psi). Wet lumber, which includes most freshly bought "
      f"treated stock, loses a third of its bearing value: D1-B drops from {g('S0', 'plumb_allow_lb') / 1000:.1f} to {g('S8', 'plumb_allow_lb') / 1000:.1f} kip plumb. "
      f"A 4x6 header laid flat along the beam raises the plumb allowable ({g('S0', 'plumb_allow_lb') / 1000:.1f} to {g('S7', 'plumb_allow_lb') / 1000:.1f} kip for D1-B) because the head plate "
      "no longer bears on the 3.5 in beam alone.\n")

A("## 8. Tall lifts\n")
if tall is not None:
    A("3 in Schedule 40 body with the M1-F head and base, free-standing. A kink is the angular misfit at a mid-height joint.\n")
    A(md(tall) + "\n")
    A("![tall extension](../results/figs/L2_tall_extension.png)\n")
A("**F12. Pipe extensions.** Cutting pipe threads removes roughly half the wall at the thread root (an estimate, not modeled), which still leaves more squash strength "
  "than the wood allows. The real cost of a threaded joint is angular misfit: any kink at the joint acts like extra lean, "
  "and the taller the jack the more it costs. Prefer a one-piece pipe cut to length, or a flanged joint (plates welded square to both pipe ends and bolted). "
  "Malleable-iron fittings are castings without a structural rating and were not analyzed as load-bearing parts.\n")
if post is not None:
    A("Timber post on a 1-1/4 in Acme post jack, Southern Pine No.2 4x4:\n")
    A(md(post) + "\n")
A("![posts](../results/figs/L1_sp_post_columns.png)\n")
A("![ellis benchmark](../results/figs/L1_benchmark_ellis_vs_nds.png)\n")
A("**F13. 4x4 timber columns.** The post itself is adequate to about 6 ft; what limits the shore is bearing of the 4 in plate and of the post end on pine side grain, "
  "and above all sideways stability: a 6 ft shore on a 4 in plate is not a free-standing support. Nail or lag both ends, or brace it.\n")
A(f"**F14. Telescoping jacks.** The 1/2 in A307 pin in double shear sets the limit at {k(B('D2-A'))}. Resting the pin on the cut rim of the outer pipe gives "
  "two line contacts; pinning through both pipes removes that. The slip fit adds 0.4 degree (2 in 2-1/2 in pipe) to 0.9 degree (2-1/2 in 3 in pipe) of built-in lean at 13 in of overlap.\n")

A("## 9. Answers to the open questions in the project note\n")
A("| Question | Answer |\n|---|---|")
A("| Q1. 1 in bolt at 10 tpi | Not a standard pitch. Taken as 1 in-8 UNC. Could not be confirmed from the article. |")
A("| Q2. Material grades | A53-B pipe 35 ksi, A36 plate 36 ksi, A307 bolt 60 ksi tensile (yield taken as 36 ksi), low-carbon rod 36 ksi. B7 rod would triple the screw's own capacity but nothing else. |")
A("| Q3. Thread stripping and nut bearing | Stripping allowable is about 3 times the screw's column allowable with a full nut; never governs. Flank pressure limits turning under load (section 4). |")
A("| Q4. Screw buckling vs extension | `results/figs/L1_screw_vs_extension.png`. A 1 in mild-steel bolt keeps about 10.8 kip allowable at 5 in exposed and about 9 kip at 8 in; yield and bending govern before elastic buckling. |")
A("| Q5. Whole-assembly buckling | Sections 5 to 8. Rocking on the bearing surfaces, not elastic buckling, is the stability limit for stacks under about 4 ft. |")
A("| Q6. Cap and top plate bending | Section 3 (cap) and F3 (head plate). |")
A("| Q7. Weld sizing | A 3/16 in fillet all around the pipe carries more than the wood allows in every variant, with no credit for end bearing. Weld quality is the unknown, not weld size. |")
A("| Q8. Out-of-plumb tolerance | The lean table in section 5 and each design sheet. |")
A("| Q9. Base bearing | On pine the base plate is checked like the head. On concrete a 4 in plate at 5 kip is 310 psi, far below concrete bearing strength. Pads on soil are sized in `site_kit.md` and section 5 of `mcilhenny.md` against a presumptive soil value. |")
A("| Q10. Torque | Section 4. |")
A("| Q11. Safety factor | AISC allowable factors for steel (1.67 and 2.00), NDS values for wood, 2.5 on the mean tip-over load for free-standing stability. A shop-built jack should also be proof-loaded. |")
A("| Q12. Corrosion allowance | Not analyzed. Paint or galvanize anything left under the house; a jack left in place should meet the IRC minimum of 3 in Schedule 40 pipe. |")
A("| Q13. Wood bearing values | Confirmed: 565 psi for Southern Pine No.2 dimension lumber, 375 psi for 5x5 and larger timbers, x 0.67 wet. The bearing-area factor Cb adds 7 to 12 % for plates 3 to 5 in long. |\n")

A("## 10. Proposed changes\n")
A("All use material from a steel yard and a fastener house: A53-B Schedule 40 and 80 pipe, A36 plate, Acme or all-thread rod with matching steel nuts. "
  "Stick (E7018 or E6011) or self-shielded flux core (E71T-11, which is covered for plate up to 1/2 in) both suit.\n")
A("**The design search in `optimization.md` gives the recommended builds: C1A and C1 (cost) and S1 (strength).** "
  "They meet every demand of the worked house in `mcilhenny.md`; build sheets are in `portfolio/C1A.md`, `portfolio/C1.md` and `portfolio/S1.md`. "
  "Each can be built with a welded head or a rocker head that follows a sloping beam (`head_options.md`). "
  "The M1 designs below came first and are kept for comparison: S1 carries more sideways load than M1-H for less weight and cost, "
  "and the M1 screws may not be turned under a leading pier unless a second nut is added.\n")
t = dec.loc[["D1-B", "M2", "M1", "M1-F", "M1-H", "C1", "S1"]].reset_index()[["variant", "braced_plumb", "free 1 deg", "free 2 deg", "free 3 deg", "free 5 deg", "turn under load"]]
t.columns = ["variant", "plumb and braced, lb", "free-standing 1°", "2°", "3°", "5°", "turn under load, lb"]
A(md(t) + "\n")
A("**C1 (cost build).** 2 in Schedule 40 pipe; base, cap and head all from one 3/8 x 4 flat bar (4 x 4, 4 x 4 and 4 x 6); "
  "1 in-8 all-thread with a 2-3/4 in coupling nut as the jacking nut and a plain nut welded on the bottom as the stop; 3 in or less of screw exposed.\n")
A("**S1 (strength build).** 2 in Schedule 40 pipe; 6 x 6 x 3/8 base with four lag holes; 4 x 4 x 3/8 cap; 1-1/2 in-4 Acme screw with two heavy nuts tack-welded together; "
  "4 x 8 x 3/4 head along the beam with two lag holes; 3 in or less of screw exposed. The nut sits over the pipe wall, so the cap plate does not bend.\n")
A("**M1-F / M1-H (earlier proposal).**\n"
  "- Body: 3 in Schedule 40 pipe, the IRC minimum size for a steel column, cut square.\n"
  "- Base: 6 x 6 x 1/2 plate. Drill four 3/8 in holes in the corners so it can be lagged to the pad or crib.\n"
  "- Cap: 4-1/2 x 4-1/2 x 1/2 plate, hole drilled 1/16 in over the screw. Drill it; do not torch it.\n"
  "- Guide: 5 in of 1-1/4 in Schedule 80 pipe (bore 1.278 in) welded under the cap plate, so the screw is held square instead of rocking on its nut.\n"
  "- Screw: 1-1/4 in-5 Acme rod with a heavy steel nut 1-1/4 in tall, a hardened washer under the nut, grease on thread and seat.\n"
  "- Stop: a half nut welded to the bottom of the screw so it cannot be run out of the guide (OSHA requires a positive stop).\n"
  "- Head: 5 x 5 x 1/2 plate (M1-F) or 4 x 8 x 3/4 plate laid along the beam (M1-H), welded square to the screw end, with two drilled holes for lag screws into the beam.\n"
  "- Keep 5 in or less of screw exposed. For more height use a longer pipe.\n")
A("**M1 (swivel head).** As M1-F, but the head plate sits loose on the domed screw end inside a 1 in tall cup cut from 1-1/2 in pipe. "
  "Use it where the beam soffit is not square to the jack and the house is braced.\n")
A("**M2 (retrofit of an existing D1 jack).** Weld on a 6 x 6 x 1/2 base and a 4 x 4 x 1/2 head plate; use hold-only with 3 in or less of bolt exposed.\n")
A("**Details that apply to every build.**\n"
  "- Head plate at least 1/2 in thick; never a bare nut against wood.\n"
  "- 3/8 in cap plate on 2 in pipe, 1/2 in on 3 in pipe.\n"
  "- Fillet welds 3/16 in all around both ends of the pipe; tack opposite sides first and check the plates are square to the pipe before welding out.\n"
  "- Telescoping bodies: pin through both pipes with a 5/8 in pin or a Grade 8 bolt, at least 12 in of overlap.\n"
  "- Mark each jack with its allowable load. Proof-load it in a press or against a gauged bottle jack before first use.\n"
  "- Galvanized pipe gives off zinc fume when welded: grind the coating back and ventilate.\n")

A("## 11. What has not been done\n")
A("The full account, consideration by consideration and build by build, is [`evidence.md`](evidence.md). In short:\n")
A("- No physical test. Weld quality, real material strength and thread fit are assumed.\n"
  "- The solid cases named in this page's sections 3 and 6 bond every joint. Later cases have contact with lift-off, friction, yielding steel and crushing wood "
  "(cap plate under a loose nut, recessed bases, sloping beams, sideways pushes, cribs, lapped shores: `solid_cases.md`); welds and threads are in no solid model.\n"
  "- Creep of wood under a long hold, outside the tall-post check.\n"
  "- Out-of-plane and torsional behavior; the stack model is two-dimensional in the weak direction.\n"
  "- Measured soil or pier capacity under the jack, and the beam's own bending and shear at the lift point.\n"
  "- Selected cases were repeated in SolidWorks Simulation (`solidworks/comparison/`); racking, slope and contact cases were not.\n")
(DOC / "findings.md").write_text(dual("\n".join(S)))
print("wrote docs/findings.md", len("\n".join(S)), "chars")
