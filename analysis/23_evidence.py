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
ROCKER = {"C1": "C1R", "C1A": "C1AR", "S1": "S1R"}
_cache = {}


def tab(name):
    if name not in _cache:
        p = TAB / f"{name}.csv"
        _cache[name] = pd.read_csv(p) if p.exists() else pd.DataFrame()
    return _cache[name]


def rows_for(name, col, build):
    """Rows of a table that belong to a build. A generic table (col None) belongs to every build."""
    d = tab(name)
    if d.empty:
        return d
    if col is None:
        return d
    first = d[col].astype(str).str.split().str[0]                       # 'C1A pivot 2.75' -> 'C1A'
    return d[first.isin([build, ROCKER.get(build, "~")])]


def describe(name, d):
    """One line on what a table holds for a build: runs, finest mesh, largest model, how many finished."""
    bits = [f"{len(d)} row{'s' if len(d) != 1 else ''}"]
    for c in ("mesh_h_in", "plate_h_in"):
        if c in d and d[c].notna().any():
            bits.append(f"finest mesh {d[c].min():g} in"); break
    if "nodes" in d and d.nodes.notna().any():
        bits.append(f"up to {int(d.nodes.max()):,} nodes")
    if "finished" in d:
        f = d.finished.astype(str).str.lower().isin(["true", "1", "1.0"])
        bits.append("all ran to the end" if f.all() else f"{int(f.sum())} of {len(d)} ran to the end of the load step")
    return f"`results/tables/{name}.csv`: " + ", ".join(bits)


# %% [markdown]
# ## Coverage matrix: build by consideration

# %%
cover, detail, word = {}, {}, {}
for c in ev.C:
    for b in BUILDS:
        lv, lines, own_lv = [], [], set()
        for level in ev.LEVELS:
            for name, col in c["tables"].get(level, []):
                d = rows_for(name, col, b)
                if len(d):
                    if level not in lv: lv.append(level)
                    if col is not None: own_lv.add(level)
                    lines.append(f"{ev.LEVEL_WORD[level]}{' (generic case, not this build)' if col is None else ''}: {describe(name, d)}")
        word[(c["id"], b)] = " + ".join(ev.LEVEL_WORD[l] + ("" if l in own_lv else " (generic case)") for l in lv); cover[(c["id"], b)] = lv; detail[(c["id"], b)] = lines
na = lambda c, b: ev.NOT_APPLICABLE.get(c["id"], lambda _: False)(b)
M = pd.DataFrame([["n/a" if na(c, b) else (word[(c["id"], b)] or "**none**") for b in BUILDS] for c in ev.C], columns=BUILDS, index=[c["title"] for c in ev.C])
M["load test"] = "none"
M.to_csv(TAB / "evidence_matrix.csv"); print(M.to_string())

# %% [markdown]
# ## The page

# %%
ls = tab("limit_states_all"); dec = tab("decision_table").set_index("variant")
P = lambda k: f"[{k}](portfolio/{k}.md)"
L = ["# What was checked, how, and what is missing", "", f"> {notes.DISCLAIMER}", "",
     "This page is for an engineer deciding how far to trust these designs. It lists every consideration that was analysed, the method and its assumptions, "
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
     "**none** means the consideration applies to the build and was not analysed. n/a means the build has no such part.", "",
     "| consideration | " + " | ".join(P(b) for b in BUILDS) + " | load test |", "|---|" + "---|" * (len(BUILDS) + 1)]
for c, (_, r) in zip(ev.C, M.iterrows()):
    L.append(f"| [{c['title']}](#{c['id']}) | " + " | ".join(r[b] for b in BUILDS) + " | none |")

L += ["", "## Each consideration", ""]
for c in ev.C:
    have = [b for b in BUILDS if cover[(c["id"], b)]]
    solid = [b for b in BUILDS if "solid" in cover[(c["id"], b)] and any("generic" not in x for x in detail[(c["id"], b)] if x.startswith("solid"))]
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
        L += [f"Hand checks: {len(g)} strength limit states plus the turning limit. Lowest allowable {gov.allowable:,.0f} lb ({gov['mode']}); next {nxt.allowable:,.0f} lb ({nxt['mode']}). "
              f"Full list on its [portfolio page](portfolio/{b}.md) and [design sheet](design_sheets/{b}.md).", ""]
    L += ["| consideration | what exists | ", "|---|---|"]
    gaps = []
    for c in ev.C:
        lines = detail[(c["id"], b)]
        own = [x for x in lines if "generic" not in x]
        if na(c, b):
            L.append(f"| {c['title']} | does not apply to this build |"); continue
        L.append(f"| {c['title']} | " + ("<br>".join(lines) if lines else "**not analysed**") + " |")
        if not any(x.startswith("solid") and "generic" not in x for x in lines) and c["id"] not in ("threads", "welds", "geometry", "plumb"):
            gaps.append(c["title"].split(":")[0].lower())
    sw = ROOT / "solidworks/parts" / b.replace("-", "")
    if sw.exists():
        L.append(f"| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/{sw.name}/`](../solidworks/parts/{sw.name}/) |")
    L += ["", ("No solid model of this build for: " + "; ".join(gaps) + "." if gaps else "Every consideration that has a solid case was run for this build."),
          "Hand only, for every build: threads and welds. No load test.", ""]

sh = pd.read_csv(TAB / "fea_lapped_shore.csv"); cp = pd.read_csv(TOOLS / "crib_checks.csv")
L += ["## The tools that go with the jacks", "", "| tool | what was done | what is missing | page |", "|---|---|---|---|"]
for t in ev.TOOLS:
    L.append(f"| {t['title']} | {t['done']} | {t['missing']} | [`{t['page']}`]({t['page']}) |")
fin = sh[sh.finished.astype(str).str.lower().isin(["true", "1", "1.0"])] if "finished" in sh else sh
if "frame_ratio" in fin and "solid_ratio" in fin and len(fin):
    q = (fin.solid_ratio / fin.frame_ratio).dropna()
    L += ["", f"Lapped shore: {len(q)} solid runs loaded to the frame model's allowable; largest combined stress ratio in a post {q.min():.2f} to {q.max():.2f} where the frame model has 1.00 (`results/tables/fea_lapped_shore.csv`)."]
L += ["", "Crib, solid model against hand check (`results/tools/crib_checks.csv`):", "", "| check | case | hand | solid | solid / hand | note |", "|---|---|---|---|---|---|"]
L += [f"| {r.check} | {r.case} | {r.hand:g} | {r.solid:g} | {r.solid_over_hand:g} | {r.note} |" for r in cp.itertuples()]

L += ["", "## How the designs got here", "",
      "Each row is a point where an analysis result changed a design, a rating or a model, or showed that an earlier result was wrong. Newest first.", "",
      "| date | item | kind | before | after | why |", "|---|---|---|---|---|---|"]
L += [f"| {h['date']} | {h['item']} | {h['kind']} | {h['was']} | {h['now']} | {h['why']} See [`{h['page']}`]({h['page']}). |" for h in ev.HISTORY]
L += ["", "## Not done for anything on these pages", "", "| | |", "|---|---|"] + [f"| **{a}** | {b_} |" for a, b_ in ev.NOT_DONE]
L += ["", "Sources and their status (read, recalled, assumed) are in [`bibliography.md`](bibliography.md). A value written from memory is marked `*` on the page that uses it.", ""]
(DOC / "evidence.md").write_text(dual("\n".join(L))); print("wrote docs/evidence.md", len(L), "lines")
