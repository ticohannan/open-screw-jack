# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 23 - Evidence: what was checked for each build, by which method, and what was not
# Run from the repo root:  `python analysis/23_evidence.py`   (after 20, T03 and T04; reads tables, runs no solver)
# Writes `docs/evidence.md` and `results/tables/evidence_matrix.csv`.

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj.units import dual
from osj import designs as dz, evidence as ev, notes
TAB, TOOLS, DOC = ROOT / "results/tables", ROOT / "results/tools", ROOT / "docs"
BUILDS = ["X1", "X2", "C1A", "C1", "S1", "J1", "J1-C", "TC", "TS"]


# %% [markdown]
# ## Coverage matrix: build by consideration

# %%
cov = {b: ev.coverage(b) for b in BUILDS}
M = pd.DataFrame([[cov[b][c["id"]][1] for b in BUILDS] for c in ev.C], columns=BUILDS, index=[c["title"] for c in ev.C])
M.loc["Second analysis in SolidWorks Simulation"] = [f"{len(ev.solidworks_studies(b))} studies" if ev.solidworks_studies(b) else "**none**" for b in BUILDS]
M["load test"] = "none"
M.to_csv(TAB / "evidence_matrix.csv"); print(M.to_string())
tab = ev._tab

# %% [markdown]
# ## The page

# %%
ls = tab("limit_states_all"); dec = tab("decision_table").set_index("variant")
P = lambda k: f"[{k}](portfolio/{k}.md)"
L = ["# What was checked, how, and what is missing", "", f"> {notes.DISCLAIMER}", "",
     "This page is for an engineer deciding how far to trust these designs. It lists every consideration that was analyzed, the method and its assumptions, "
     "which builds it was run for, and what was left out. Nothing here was measured or load-tested: every entry is a calculation.",
     "", "Three levels of method are named throughout:", "",
     "- **hand**: a closed-form check (AISC 360, NDS, plate and contact formulas), coded in `osj/checks.py` and run for every build.",
     "- **model**: a beam, frame or stack model (OpenSeesPy, PyNite, a beam eigen-solver).",
     "- **solid FE**: CalculiX solid elements, with contact, yielding steel and crushing wood where the case needs them. Every solid case reports its mesh, "
     "its node count and whether the run reached the end of its load step. A run that stopped early is kept and counted here; it still gives a result up to "
     "where it stopped (a push to tipping is meant to stop), and the page of the case says how it is read.",
     "", "Each solver was first made to reproduce a known answer (beam deflection, Euler buckling, rigid-block rocking, a clamped plate, a pipe hinge); "
     "those ratios are in [`findings.md`](findings.md) section 1 and [`solid_cases.md`](solid_cases.md).",
     "", "## Coverage at a glance", "",
     "**none** means the consideration applies to the build and was not analyzed. n/a means the build has no such part.", "",
     "| consideration | " + " | ".join(P(b) for b in BUILDS) + " | load test |", "|---|" + "---|" * (len(BUILDS) + 1)]
for c in ev.C:
    L.append(f"| [{c['title']}](#{c['id']}) | " + " | ".join(M.loc[c["title"], b] for b in BUILDS) + " | none |")
L.append("| [Second analysis in SolidWorks Simulation](../solidworks/comparison/README.md) | " + " | ".join(M.loc["Second analysis in SolidWorks Simulation", b] for b in BUILDS) + " | none |")

L += ["", "## Each consideration", ""]
for c in ev.C:
    have = [b for b in BUILDS if cov[b][c["id"]][0] and cov[b][c["id"]][1] != "n/a"]
    solid = [b for b in BUILDS if any(x.startswith("solid") and "generic" not in x for x in cov[b][c["id"]][2])]
    L += [f'<a id="{c["id"]}"></a>', f"### {c['title']}", "",
          f"**Question.** {c['question']}", "", f"**How it was checked.** {c['how']}", "", f"**Assumes.** {c['assumes']}", "",
          f"**Not covered.** {c['missing']}", "",
          f"**Run for.** {', '.join(have) or 'none of the suggested builds'}." + (f" Solid model of the build itself: {', '.join(solid)}." if solid else ""),
          "", f"Worked out on [`{c['page']}`]({c['page']}).", ""]

L += ["## Each build", ""]
for b in BUILDS:
    j = dz.BY_KEY[b]
    L += [f"### {b}: {j.title}", ""]
    g = ls[(ls.variant == b) & ~ls["mode"].str.contains("turning") & (ls.kind.fillna("") != "info")].dropna(subset=["allowable"]).sort_values("allowable")
    if len(g):
        gov, nxt = g.iloc[0], g.iloc[1]
        L += [f"Hand checks: {len(g)} strength limit states plus the turning limit. Lowest allowable {gov.allowable:,.0f} lb ({gov.allowable * 4.448222e-3:.3g} kN), {gov['mode']}; next {nxt.allowable:,.0f} lb ({nxt.allowable * 4.448222e-3:.3g} kN), {nxt['mode']}. "
              f"Full list on its [portfolio page](portfolio/{b}.md) and [design sheet](design_sheets/{b}.md).", ""]
    L += ev.build_table(b) + [""]

sh = pd.read_csv(TAB / "fea_lapped_shore.csv"); cp = pd.read_csv(TOOLS / "crib_checks.csv")
L += ["## The tools that go with the jacks", "", "Pads, packers and cribs are defined on [`site_kit.md`](site_kit.md); the tools below have a page each.", "", "| tool | what was done | what is missing | page |", "|---|---|---|---|"]
for t in ev.TOOLS:
    L.append(f"| {t['title']} | {t['done']} | {t['missing']} | [`{t['page']}`]({t['page']}) |")
fin = sh[sh.finished.astype(str).str.lower().isin(["true", "1", "1.0"])] if "finished" in sh else sh
if "frame_ratio" in fin and "solid_ratio" in fin and len(fin):
    q = (fin.solid_ratio / fin.frame_ratio).dropna()
    L += ["", f"Lapped shore: {len(q)} solid runs loaded to the frame model's allowable; largest combined stress ratio in a post {q.min():.2f} to {q.max():.2f} where the frame model has 1.00 (`results/tables/fea_lapped_shore.csv`)."]
L += ["", "Crib, solid model against hand check (`results/tools/crib_checks.csv`):", "", "| check | case | hand | solid | solid / hand | note |", "|---|---|---|---|---|---|"]
_g = lambda v: f"{v:g}" if pd.notna(v) else "not reached"
L += [f"| {r.check} | {r.case} | {_g(r.hand)} | {_g(r.solid)} | {_g(r.solid_over_hand)} | {r.note} |" for r in cp.itertuples()]

L += ["", "## How the designs got here", "",
      "Each row is a point where an analysis result changed a design, a rating or a model, or showed that an earlier result was wrong. Newest first.", "",
      "| date | item | kind | before | after | why |", "|---|---|---|---|---|---|"]
L += [f"| {h['date']} | {h['item']} | {h['kind']} | {h['was']} | {h['now']} | {h['why']} See [`{h['page']}`]({h['page']}). |" for h in ev.HISTORY]
L += ["", "## Not done for anything on these pages", "", "| | |", "|---|---|"] + [f"| **{a}** | {b_} |" for a, b_ in ev.NOT_DONE]
L += ["", "Sources and their status (read, recalled, assumed) are in [`bibliography.md`](bibliography.md). A value written from memory is marked `*` on the page that uses it.", ""]
(DOC / "evidence.md").write_text(dual("\n".join(L))); print("wrote docs/evidence.md", len(L), "lines")
