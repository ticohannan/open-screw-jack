# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 05 - One-page design sheets and the decision table
# Run from the repo root after 00-04:  `python analysis/05_design_sheets.py`
# Reads the result tables and writes `docs/design_sheets/<variant>.md`, `docs/SUMMARY.md`
# and refreshes the decision table inside `README.md`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import designs as dz, checks as ck
TAB, DOC = ROOT / "results/tables", ROOT / "docs"
(DOC / "design_sheets").mkdir(parents=True, exist_ok=True)

ls = pd.read_csv(TAB / "limit_states_all.csv")
l1 = pd.read_csv(TAB / "summary_layer1.csv").set_index("variant")
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
rack = pd.read_csv(TAB / "stack_racking.csv")
thr = pd.read_csv(TAB / "sideways_force_vs_lean.csv")
bom = pd.read_csv(TAB / "bom.csv")
capfe = pd.read_csv(TAB / "fea_cap_plate.csv").set_index("variant") if (TAB / "fea_cap_plate.csv").exists() else None


def md(df, floatfmt="{:,.0f}"):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (floatfmt.format(v) if abs(v) >= 100 else f"{v:g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def kip(x):
    return f"{x / 1000:.1f} kip"


USE = [("hold 2 kip (light interior pier)", 2000), ("hold 4 kip (typical pier)", 4000), ("hold 6 kip (perimeter or bearing-wall pier)", 6000)]
NOTES = {
    "D1-A": dict(
        verdict="Light duty only. The 1/4 in cap plate is the weak steel part and the 3 in plates crush pine early.",
        use=["Holding interior floor-beam piers up to about 2.5 kip, plumb, on a solid pad, with the house otherwise supported."],
        dont=["Perimeter or bearing-wall piers.", "Any free-standing use with more than about 2 in of lean per foot of height equivalent (2 degrees).",
              "Turning the nut under more than about 2 kip: lift with a bottle jack first."],
        fix=["Replace the cap and head plates with 4 x 4 x 1/2 (this is D1-B).", "Add a 6 x 6 x 1/2 base (this is M2)."]),
    "D1-B": dict(
        verdict="The best of the as-published builds. Good to about 8.6 kip against a 4x beam when the house is braced; about 3.7 kip if it has to stand on its own at 2 degrees of lean.",
        use=["Holding typical piers (up to about 4 kip) on a wood pad or solid block.", "Holding up to 8.6 kip only where the beam cannot move sideways (house still on other piers or cribbing)."],
        dont=["Lifting by turning the nut above about 2 kip (V-thread galling).", "Standing on a single 4x4 block or an in-line stack of blocks when free-standing."],
        fix=["6 x 6 x 1/2 base plate (M2) roughly doubles the sideways resistance.", "Keep the exposed screw to 3 in or less: the welded head plate bends the screw at well under 1 degree of racking."]),
    "D1-C": dict(
        verdict="Do not use against wood. A bare nut as the head has under 2 square inches of bearing and crushes pine at about 1.4 kip allowable.",
        use=["Only against steel, or with a separate steel plate at least 4 x 4 x 1/2 between the nut and the wood (which makes it D1-B)."],
        dont=["Direct bearing on any lumber."], fix=["Weld on or insert a 4 x 4 x 1/2 head plate."]),
    "D1-D": dict(
        verdict="Same strength as D1-B when the house is braced, but at 42 in tall on a 4 in base it has almost no tolerance for lean when free-standing.",
        use=["Braced conditions only (top lagged to the beam, or house held by other supports), up to about 8.6 kip plumb."],
        dont=["Free-standing use beyond 1 degree of lean above about 3.3 kip; none at all beyond 4 degrees."],
        fix=["Base plate at least 8 x 8 x 1/2 with gussets, or stand it inside a crib tower as the Everlast builder did.", "Use 3 in pipe if the jack is to stay in place (IRC minimum for a steel column)."]),
    "D2-A": dict(
        verdict="The 1/2 in A307 pin in double shear limits the jack to about 5.3 kip, and the slip joint adds about 0.4 degree of built-in lean.",
        use=["Braced conditions up to about 5 kip.", "Coarse height adjustment where a one-piece pipe cannot be cut to length."],
        dont=["Free-standing use with more than about 2 degrees of lean above 1.8 kip.", "Resting the pin on the cut rim of the outer pipe for anything permanent."],
        fix=["Pin through both pipes (D2-B).", "5/8 in pin, or a 1/2 in Grade 8 bolt with the unthreaded shank in the shear planes.", "Keep at least 12 in of overlap between the pipes."]),
    "D2-B": dict(
        verdict="As D2-A but with the pin through both pipes: no rim bearing problem; the pin still limits it to about 5.3 kip. The looser 2-1/2-in-3 fit adds about 0.9 degree of built-in lean.",
        use=["Braced conditions up to about 5 kip."], dont=["Free-standing use beyond 2 degrees of lean above about 1.8 kip."],
        fix=["5/8 in pin or Grade 8 pin.", "Shim or tack the joint once the height is set to take out the slop."]),
    "D3-A": dict(
        verdict="As first built the builder judged these under-built, and the numbers agree: the 1/4 in cap plate on a 3 in pipe and the bare top nut are both weak links.",
        use=["Inside a crib tower as a fine-adjustment screw under about 2 kip, with a steel plate over the top nut."],
        dont=["Direct bearing of the top nut on wood.", "More than about 3.5 kip on the 1/4 in cap plate."],
        fix=["3/8 to 1/2 in cap plate, wider base, and a head plate (D3-B)."]),
    "D3-B": dict(
        verdict="With the wider base this is a sound hold-only jack to about 8 kip. The 1-1/4 in rod is strong; the 3/8 in cap plate is now the limit, and the 8 in of exposed rod yields in bending near 0.5 degree of racking at 5 kip.",
        use=["Holding piers to about 6 kip on a pad or crib.", "Free-standing to about 4.6 kip at 2 degrees of lean."],
        dont=["Running the rod out 8 in when a taller pipe would do.", "Turning the rod under more than about 3 kip."],
        fix=["1/2 in cap plate.", "Guide sleeve under the cap plate so the rod cannot rock on its nut (M1)."]),
    "D3-M": dict(
        verdict="A positioning screw, not a house jack: the 3/4 in pipe and the nut head limit it to well under 1 kip against wood.",
        use=["Holding a shim gap or a light joist while a permanent block is fitted."], dont=["Any pier load."], fix=["None worth making; build D3-B or M1 instead."]),
    "D4": dict(
        verdict="Light-duty positioning only, as its source says. About 0.7 kip allowable, limited by the fender washer crushing the 2x4 block.",
        use=["Fine adjustment of a stud, header or light beam while fastening."], dont=["House leveling of any kind."],
        fix=["A 3 x 3 x 1/4 steel plate in place of the fender washer raises the bearing limit; the 3/8 in rod then governs near 1.2 kip."]),
    "D5": dict(
        verdict="Benchmark for the commercial post-jack class on a Southern Pine No.2 4x4. The post end and the 4 in plate bearing on pine, not the screw, set the limit, and a 6 ft shore has almost no free-standing lean tolerance.",
        use=["Braced shores (nailed or lagged top and bottom) to about 6 kip at 6 ft."], dont=["Free-standing use: at 6 ft it loses equilibrium near 2 degrees even at 2 kip."],
        fix=["Nail or lag the plates to the pad and beam (the commercial plates are drilled for this).", "A steel or hardwood cap between post end and beam to spread the bearing."]),
    "M1": dict(
        verdict="Proposed build with a swivel head. The swivel keeps the screw from being bent when the beam and jack are not square, at the cost of some sideways resistance. Best where the house is braced.",
        use=["Holding piers to about 10 kip plumb against a 4x beam with the house braced.", "Free-standing to about 3.7 kip at 2 degrees of lean."],
        dont=["Free-standing above about 8 kip: the screw root then hinges at about 2 degrees."], fix=["Use the fixed head (M1-F) where the jack must resist sway on its own."]),
    "M1-F": dict(
        verdict="Proposed build with a fixed head plate. Highest sideways resistance of the set: about 5.5 kip at 2 degrees of lean and still 3 kip at 5 degrees.",
        use=["General holding to about 10 kip plumb.", "Free-standing holds to about 5 kip with up to 2 degrees of lean."],
        dont=["Leaving it racked: the screw starts to yield near 0.5 degree of racking at 5 kip, so re-plumb rather than force it."],
        fix=["4 x 8 x 3/4 head plate along the beam raises wood bearing above 14 kip (the cap plate then governs)."]),
    "M1-H": dict(
        verdict="Proposed build for the heaviest piers: the long 3/4 in head plate spreads the load along the beam so the wood no longer governs.",
        use=["Holding perimeter and bearing-wall piers.", "Free-standing holds where a few degrees of lean cannot be ruled out."],
        dont=["Leaving it racked: re-plumb rather than force it."],
        fix=["A 1-1/2 in Acme screw if more than about 5 in of extension is needed."]),
    "M2": dict(
        verdict="Cheap retrofit of an existing D1 jack: a 6 x 6 x 1/2 base and a 4 x 4 x 1/2 welded head plate, used hold-only with 3 in or less of screw exposed.",
        use=["Holding to about 8.6 kip plumb and braced; about 3.8 kip free-standing at 2 degrees."], dont=["Turning the nut under more than about 2 kip."],
        fix=["None needed for hold-only duty."]),
}

dec = []
for j in dz.VARIANTS:
    k = j.key
    sub = ls[ls.variant == k].sort_values("allowable")
    braced = float(l1.loc[k, "allow_lb"])
    row = dict(variant=k, height_in=l1.loc[k, "height_in"], braced_plumb=braced, governs=l1.loc[k, "governs"].split(":")[0])
    if k in lean.index:
        for c in ("1 deg", "2 deg", "3 deg", "5 deg"):
            row[f"free {c}"] = float(lean.loc[k, c])
    row["turn under load"] = float(l1.loc[k, "turn_under_load_lb"])
    dec.append(row)
    # ---------------- sheet ----------------
    n = NOTES[k]
    S = [f"# {k}: {j.title}", "",
         f"Source: {j.source}. Overall height at full extension: {j.height:.1f} in.", "",
         f"**Verdict.** {n['verdict']}", "",
         f"![{k}](../../cad/img/{k}.png)", "",
         f"CAD: [`cad/step/{k}.step`](../../cad/step/{k}.step) (with pad and beam for context), "
         f"[`cad/step/{k}_jack_only.step`](../../cad/step/{k}_jack_only.step).", "",
         "## Where it is safe", ""]
    S += [f"- {u}" for u in n["use"]]
    S += ["", "## Where it is not", ""] + [f"- {u}" for u in n["dont"]]
    S += ["", "## Allowable load", "",
          "| condition | allowable load |", "|---|---|",
          f"| plumb, house braced sideways | **{braced:,.0f} lb** ({l1.loc[k, 'governs']}) |"]
    if k in lean.index:
        for c in ("0.5 deg", "1 deg", "2 deg", "3 deg", "4 deg", "5 deg", "7.5 deg", "10 deg"):
            S.append(f"| free-standing, {c.replace(' deg', ' degrees')} out of plumb | {float(lean.loc[k, c]):,.0f} lb |")
    S += [f"| turning the screw under load | {float(l1.loc[k, 'turn_under_load_lb']):,.0f} lb |", "",
          "Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "
          "\"Free-standing\" means nothing but the jack keeps the beam from moving sideways.", "",
          "## Limit states (plumb, concentric)", ""]
    t = sub[["mode", "nominal", "omega", "allowable", "note"]].rename(columns=dict(
        mode="failure mode", nominal="expected onset, lb", omega="safety factor", allowable="allowable, lb"))
    S += [md(t), "", "Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.", ""]
    r = rack[rack.variant == k]
    if len(r):
        S += ["## Lean and racking (free to sway, mean wood strength, no safety factor)", ""]
        tt = r[r.P_lb.isin([1000, 2000, 3000, 4000, 6000, 8000, 10000])][["P_lb", "tip_used_deg", "screw_yield_deg", "H_peak_over_P"]].copy()
        tt["H_peak_over_P"] = (tt.H_peak_over_P * 100).round(1)
        tt.columns = ["load, lb", "lean at tip-over, deg", "lean at first screw yield, deg", "peak sideways resistance, % of load"]
        S += [md(tt), ""]
        h = thr[thr.variant == k]
        if len(h):
            S += ["Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:", "", md(h.drop(columns=["variant"])), ""]
    if capfe is not None and k in capfe.index:
        c = capfe.loc[k]
        S += ["## Cap plate check by solid FEA", "",
              f"- von Mises in the plate: {c.plate_vm_psi_per_kip:,.0f} psi per kip; first yield at {c.first_yield_lb:,.0f} lb.",
              f"- Hand formulas: yield line {c.yield_line_ss_lb:,.0f} lb (simply supported) to {c.yield_line_clamped_lb:,.0f} lb (clamped); punching shear {c.punching_shear_lb:,.0f} lb."]
        if "fe_collapse_lb" in c and not pd.isna(c.get("fe_collapse_lb", np.nan)):
            S += [f"- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at {c.fe_collapse_lb:,.0f} lb."]
        S += ["", f"![cap plate stress](../../results/figs/L3_cap_{k}.png)", ""]
    tq = pd.DataFrame(dz.torque_table(j, loads=(2000, 4000, 6000), fs=(0.15, 0.30)))
    tq = tq[["f", "P", "T_ftlb", "F_18in", "vm_psi", "self_locking"]]
    tq.columns = ["friction", "load, lb", "torque, ft-lb", "pull on 18 in wrench, lb", "screw von Mises, psi", "self-locking"]
    S += ["## Turning effort", "", md(tq, "{:,.0f}"), "", "Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.", "",
          "## Cut list", "", md(bom[bom.variant == k][["part", "material", "description", "weight_lb"]]), ""]
    if j.assumed:
        S += ["## Assumed where the source is silent", ""] + [f"- {a}" for a in j.assumed] + [""]
    S += ["## Changes that address the weak points", ""] + [f"- {f}" for f in n["fix"]] + [""]
    (DOC / "design_sheets" / f"{k}.md").write_text("\n".join(S))

dec = pd.DataFrame(dec)
dec.to_csv(TAB / "decision_table.csv", index=False)
show = dec.copy()
show["variant"] = [f"[{k}](docs/design_sheets/{k}.md)" for k in show.variant]
show.columns = ["variant", "height, in", "plumb and braced, lb", "governed by", "free-standing 1 deg, lb", "2 deg, lb", "3 deg, lb", "5 deg, lb", "turn under load, lb"]
table = md(show)
(DOC / "decision_table.md").write_text(table.replace("docs/design_sheets/", "design_sheets/") + "\n")
readme = ROOT / "README.md"
if readme.exists():
    txt = readme.read_text()
    a, b = "<!-- DECISION_TABLE_START -->", "<!-- DECISION_TABLE_END -->"
    if a in txt and b in txt:
        txt = txt[:txt.index(a) + len(a)] + "\n" + table + "\n" + txt[txt.index(b):]
        readme.write_text(txt)
print(dec.to_string(index=False))
