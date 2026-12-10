# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 27 - Finding the body that is not held
# Run from the repo root:
#   `python analysis/27_diagnose.py`                    the three small test models, then the page (a minute; needs CalculiX)
#   `python analysis/27_diagnose.py <run folder> ...`   read finished or stopped runs (no solving), add them to the tables, then the page
#   `python analysis/27_diagnose.py --page`             the page from the tables alone
# Writes `results/tables/diagnose_runs.csv`, `diagnose_bodies.csv` and `docs/diagnose.md`. The reader is `osj/diagnose.py`;
# it needs only the files CalculiX leaves in a run folder (.inp, .sta, .cvg, .frd).

# %%
import sys, pathlib, os
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import diagnose as dg
TAB, DOC, FEA = ROOT / "results/tables", ROOT / "docs", ROOT / "results/fea"
args = [a for a in sys.argv[1:] if not a.startswith("-") and not a.endswith(".json")] if "__file__" in globals() else []
PAGE_ONLY = "--page" in sys.argv
args = [str(f) for a in args for f in (sorted(ROOT.glob(a)) if "*" in a else [a]) if (pathlib.Path(f) / (pathlib.Path(f).name + ".inp")).exists()]

# %% [markdown]
# ## Three small models with a known answer
# A steel block stands on a fixed block, held by contact with friction 0.3 and pressed down by 100 lb. A side force is added.
# `held`: 20 lb sideways, less than friction can carry. `springs`: 60 lb sideways, more than friction can carry, with
# weak springs on the block so the solver finds an answer. `loose`: the same 60 lb with no springs.

# %%
def selftest():
    from osj import fea
    out = []
    for name, side, k in (("diag_held", 20.0, 0.0), ("diag_springs", 60.0, 20.0), ("diag_loose", 60.0, 0.0)):
        s = fea.Solid(name, FEA / name)
        s.box(-2, -2, 0, 4, 4, 1, "BASE", 0.5); s.box(-1, -1, 1, 2, 2, 1, "STEEL", 0.5)
        nn, ne = s.mesh(hmax=0.5)
        i5 = s.surfaces(lambda X, Y, Z: abs(Z - 1) < 1e-6 and abs(X) < 1 + 1e-6 and abs(Y) < 1 + 1e-6)
        m5, s5 = s.split(i5, {"STEEL"})
        cards = fea.Solid.contact_cards(m5, s5, k=1.0e7, mu=0.3, name="P")
        down, _ = s.traction(lambda X, Y, Z: abs(Z - 2) < 1e-6, (0, 0, -100.0)); push, _ = s.traction(lambda X, Y, Z: abs(Z - 2) < 1e-6, (side, 0, 0))
        both = {n: tuple(np.add(down.get(n, (0, 0, 0)), push.get(n, (0, 0, 0)))) for n in set(down) | set(push)}
        x, y, z = s.xyz.T
        if k:
            top = np.where((np.abs(z - 2) < 1e-6) & (np.abs(np.abs(x) - 1) < 1e-6) & (np.abs(np.abs(y) - 1) < 1e-6))[0][:4]
            e0 = int(max(int(ids.max()) for ids, _ in s.elems.values())) + 1
            cards = cards.rstrip("\n") + ("\n*ELEMENT, TYPE=SPRING1, ELSET=WKX\n" + "\n".join(f"{e0 + i}, {int(s.nid[t])}" for i, t in enumerate(top)) + f"\n*SPRING, ELSET=WKX\n1\n{k:.4f}\n"
                      + "*ELEMENT, TYPE=SPRING1, ELSET=WKY\n" + "\n".join(f"{e0 + 10 + i}, {int(s.nid[t])}" for i, t in enumerate(top)) + f"\n*SPRING, ELSET=WKY\n2\n{k:.4f}\n")
        job = s.write([fea.STEEL_EL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=BASE")], lambda X, Y, Z: abs(Z) < 1e-6,
                      [dict(kind="nl", loads=down, head="*STEP, INC=30\n*STATIC\n0.5, 1.0, 1e-4, 0.5"),
                       dict(kind="nl", loads=both, head="*STEP, INC=30\n*STATIC\n0.25, 1.0, 1e-4, 0.25")], extra=cards)
        rc = s.run(job, timeout=600); print(name, "solver exit", rc, flush=True)
        out.append(FEA / name)
    return out

# %% [markdown]
# ## Read the runs

# %%
def keep(folders):
    runs, bods = [], []
    for f in folders:
        f = pathlib.Path(f); r = dg.diagnose(f); c = r["convergence"]; s = r["springs"]
        fd = s["force_by_dof"]
        runs.append(dict(finished=c["finished"], steps=c["steps"], spring_fx=fd.get(1, 0.0), spring_fy=fd.get(2, 0.0), spring_fz=fd.get(3, 0.0), riding=sum(1 for m in r["motion"] if m.get("rides")),
                         job=r["job"], bodies=len(r["census"]), increments=c["increments"], last_step=c["last_step"], step_time=c["step_time"], cutbacks=c["cutbacks"],
                         first_inc=c["first_inc"], last_inc=c["last_inc"], unfinished_iterations=c["unfinished_iterations"], contact_swing=c["contact_swing"],
                         residual_last_max=c["residual_last_max"], spring_force=s["total"], applied=s["applied"], spring_share=s["share"], verdict=" | ".join(r["verdict"])))
        mot = {m["body"]: m for m in r["motion"]}
        for b in r["census"]:
            m = mot.get(b["body"], {})
            bods.append(dict(job=r["job"], body=b["body"], elset=b["elset"], nodes=b["nodes"], center=" ".join(f"{v:g}" for v in b["center"]), fixed_dofs=b["fixed_dofs"], contact_with=b["contact_with"],
                             springs=b["springs"], spring_k=b["spring_k"], held=b["held"], shift=m.get("shift"), turn_deg=m.get("turn_deg"), deformation=m.get("deformation"),
                             block_ratio=m.get("block_ratio"), share_of_largest=m.get("share_of_largest"),
                             least_travel=m.get("least_travel"), most_travel=m.get("most_travel"), rides=bool(m.get("rides", False))))
        print("==", r["job"]); [print("  >", v) for v in r["verdict"]]
    for nm, rows, key in (("diagnose_runs.csv", runs, ["job"]), ("diagnose_bodies.csv", bods, ["job", "body"])):
        new = pd.DataFrame(rows); old = pd.read_csv(TAB / nm) if (TAB / nm).exists() else new.iloc[:0]
        old = old[~old.job.isin(set(new.job))] if len(old) else old
        pd.concat([old, new], ignore_index=True).to_csv(TAB / nm, index=False)

if not PAGE_ONLY:
    keep(args if args else selftest())

# %% [markdown]
# ## The page

# %%
runs = pd.read_csv(TAB / "diagnose_runs.csv"); bods = pd.read_csv(TAB / "diagnose_bodies.csv")
g3 = lambda v: "none" if pd.isna(v) else f"{v:.3g}"
L = ["# Finding the body that is not held", "",
     "A contact model stops with \"too many cutbacks\" for several unlike reasons, and the message is the same for all of them. This page is the tool that tells them apart. "
     "It reads the files CalculiX leaves in a run folder and nothing else, so it works on any CalculiX model with solid elements, finished or stopped: `osj/diagnose.py`, run through `analysis/27_diagnose.py <run folder>`.", "",
     "## What it reads and what it says", "",
     "| reading | from | what it gives | what it flags |", "|---|---|---|---|",
     "| census | `.inp` | the bodies (connected pieces of mesh) and what holds each: fixed nodes, ties, contact pairs, springs | a body held by nothing; a body held by springs alone; a body that only friction stops from sliding |",
     "| convergence | `.sta`, `.cvg` | increments, cutbacks, first and last increment size, the contact count and residual over the last iterations | no increment at all (a failure at the start); "
     f"a contact count swinging by more than {100 * dg.SWING:.0f} % as it dies; residuals above 1,000 % |",
     "| motion | `.frd`, `.sta` | at the last converged state: for each body, the rigid shift and turn fitted to its displacements by least squares and the deformation left over; "
     "for every two bodies that touch, how far one has traveled against the other | a body that has traveled against everything it touches by at least "
     f"{dg.BLOCK_SHIFT:g} times its own deformation and at least {dg.BLOCK_SIZE:g} of its own size: it is riding, not straining. "
     "What the solver wrote after its last converged increment is left out: it is an iteration that failed, not a state |",
     f"| springs | `.inp`, `.frd` | the force in the holding springs against the applied load | springs carrying more than {100 * dg.SPRING_SHARE:g} % of the load: the helper is doing structural work |", "",
     "The census can be run before solving: it needs only the input file. The other three need a run, and work on one that stopped, read at its last saved state.", "",
     "## Three small models with a known answer", "",
     "A 2 in steel block stands on a fixed block, held by contact with a friction of 0.3 and pressed down by 100 lb, so friction can carry 30 lb sideways. "
     "`diag_held` pushes it sideways with 20 lb. `diag_springs` pushes with 60 lb and adds weak springs so the solver finds an answer. `diag_loose` pushes with 60 lb and no springs.", "",
     "| run | increments | ended at step, step time | cutbacks | springs' share of the load | what the tool says |", "|---|---|---|---|---|---|"]
for r in runs[runs.job.str.startswith("diag_")].itertuples():
    L.append(f"| `{r.job}` | {r.increments} | {r.last_step}, {r.step_time:.3g} | {r.cutbacks} | {'none' if pd.isna(r.spring_share) else format(100 * r.spring_share, '.1f') + ' %'} | {r.verdict.replace(' | ', ' ')} |")
L += ["", "| run | body | held by | shift | turn | deformation | travel against what it touches | riding |", "|---|---|---|---|---|---|---|---|"]
for r in bods[bods.job.str.startswith("diag_")].itertuples():
    L.append(f"| `{r.job}` | {r.body} ({r.elset}) | {r.held} | {g3(r.shift)} | {g3(r.turn_deg)} deg | {g3(r.deformation)} | {g3(r.least_travel)} | {'yes' if r.rides else 'no'} |")
L += ["", "Read together: the held block strains and does not ride. The sprung block rides on its springs, which carry a large share of the side load: the run finishes, and a reading taken from it would be a reading of the springs. "
      "The loose block has no answer: the solve cuts its increment back until it stops, the residuals run to thousands of per cent, and the census had already said that only friction holds it.", ""]
oth = runs[~runs.job.str.startswith("diag_")]
if len(oth):
    L += ["## Runs of this project read with it", "",
          "| run | bodies | increments | ended at step, step time | cutbacks | springs' share of the load | what the tool says |", "|---|---|---|---|---|---|---|"]
    for r in oth.itertuples():
        L.append(f"| `{r.job}` | {r.bodies} | {r.increments} | {r.last_step}, {r.step_time:.3g} | {r.cutbacks} | {'none' if pd.isna(r.spring_share) else format(100 * r.spring_share, '.1f') + ' %'} | {r.verdict.replace(' | ', ' ')} |")
    fl = bods[~bods.job.str.startswith("diag_") & (bods.rides == True)]
    if len(fl):
        L += ["", "Bodies riding in those runs:", "", "| run | body | center | held by | shift | turn | deformation | least travel against what it touches |", "|---|---|---|---|---|---|---|---|"]
        for r in fl.sort_values(["job", "least_travel"], ascending=[True, False]).itertuples():
            L.append(f"| `{r.job}` | {r.body} ({r.elset}) | {r.center} | {r.held} | {g3(r.shift)} | {g3(r.turn_deg)} deg | {g3(r.deformation)} | {g3(r.least_travel)} |")
    L += [""]
L += ["## How to use it on a model that stops", "",
      "1. Run the census on the input file. Fix anything held by nothing or by springs alone before solving.",
      "2. If the solve stops at once, the cause is in the census or the contact is open everywhere at the start. If it stops later, read where and how: a swinging contact count and a shrinking increment point at a body that is rocking or sliding.",
      "3. Read the motion at the last converged state. The body that rides, or the one that had traveled furthest against its neighbors when the solve stopped, is the one to look at; its row says what holds it.",
      "4. If holding springs were needed to get an answer, read their share. Above a few per cent, the answer belongs to the springs: rerun with them ten times softer and ten times stiffer, and rate on neither unless the two agree.",
      "5. Keep the run folder of a stopped run until it has been read; the reading costs seconds and no solve.", "",
      "What it does not do: it does not say why a held body is overloaded, and it reads only the last saved state unless the run saved more. Tables: `results/tables/diagnose_runs.csv`, `diagnose_bodies.csv`.", ""]
from osj.units import dual
(DOC / "diagnose.md").write_text(dual("\n".join(L) + "\n")); print("wrote docs/diagnose.md")
