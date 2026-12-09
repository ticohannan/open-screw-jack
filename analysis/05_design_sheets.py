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
from osj.units import dual          # metric values in parentheses after inch-pound ones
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
            if isinstance(v, (int, np.integer)) and not isinstance(v, bool):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (floatfmt.format(v) if abs(v) >= 100 else f"{v:g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def kip(x):
    return f"{x / 1000:.1f} kip"


from osj.notes import NOTES

dec = []
for j in dz.VARIANTS:
    k = j.key
    sub = ls[ls.variant == k].sort_values("allowable")
    braced = float(l1.loc[k, "allow_lb"])
    row = dict(variant=k, height_in=l1.loc[k, "height_in"], braced_plumb=braced, governs=l1.loc[k, "governs"])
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
            S.append(f"| free-standing, {c.replace(' deg', ' degree' if c == '1 deg' else ' degrees')} out of plumb | {float(lean.loc[k, c]):,.0f} lb |")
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
    (DOC / "design_sheets" / f"{k}.md").write_text(dual("\n".join(S)))

dec = pd.DataFrame(dec)
dec.to_csv(TAB / "decision_table.csv", index=False)
show = dec.copy()
show.insert(1, "standing", [dz.standing(k)[1] for k in show.variant])
show["variant"] = [f"[{k}](docs/design_sheets/{k}.md)" for k in show.variant]
show.columns = ["variant", "standing", "height, in", "plumb and braced, lb", "governed by", "free-standing 1 deg, lb", "2 deg, lb", "3 deg, lb", "5 deg, lb", "turn under load, lb"]
table = md(show)
(DOC / "decision_table.md").write_text(dual(table.replace("docs/design_sheets/", "design_sheets/")) + "\n")
readme = ROOT / "README.md"
if readme.exists():
    txt = readme.read_text()
    a, b = "<!-- DECISION_TABLE_START -->", "<!-- DECISION_TABLE_END -->"
    if a in txt and b in txt:
        txt = txt[:txt.index(a) + len(a)] + "\n" + table + "\n" + txt[txt.index(b):]
        readme.write_text(txt)
print(dec.to_string(index=False))
