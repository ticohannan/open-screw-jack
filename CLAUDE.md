# Working in open-screw-jack

- Setup: `pip install -r requirements.txt` (Linux also needs `calculix-ccx libglu1-mesa libgl1 libosmesa6`; Windows steps in `docs/methods.md`).
- Run: the numbered scripts in `analysis/` in the order listed under "Reproduce" in `README.md` (later ones read earlier results). One solid FEA case: `python analysis/03_solid_fea.py f6`.
- Checks: `analysis/01_hand_checks.py` and `analysis/04_cross_checks.py`; rerun them after changing `osj/`. Pages: `python tools/doc_check.py --strict`.
- Layout: `osj/` package, `analysis/` scripts, `results/` outputs, `docs/` write-ups, `handoff/solidworks/` specs for the SolidWorks kit, `cad/`.
- Tools also kept generically in sw-claude-kit are listed in its `docs/tool_copies.json`; this repo's copies stay independent and this repo never imports kit code (sw-claude-kit `docs/TOOL_COPIES.md`).
- Shoring and repair tools (cribs, shores, rakers, ledgers, wedges, their fasteners) live in `osj/tools/`, `analysis/tools/` (scripts `T01`...), `docs/tools/`, `results/tools/`, `notebooks/tools/`. They import `osj`; nothing in `osj` imports them. Shared pieces stay in `osj/kit.py`. Solid cases for them are cases of `analysis/03_solid_fea.py`. The documentation rules below apply to them unchanged.
- Licenses (`LICENSING.md`): everything is BSD-3-Clause except `solidworks/` (CC BY-NC 4.0). Files SolidWorks saved, exported, rendered or computed, and tables holding its numbers, go only under `solidworks/`; never copy them into `cad/`, `results/` or `docs/`. Comparisons with SolidWorks are worded as results for the jack (`solidworks/README.md`); no run times, program rankings or tolerance tables grading SolidWorks. Run `python tools/origin_check.py --strict` before committing.
- `handoff/solidworks/` and the SolidWorks + Claude kit wording are allowed here by `repo-policy/policy.yml`.

## Documentation rules
- Pages in `docs/` are written by the scripts in `analysis/`. Change the script or the code it reads, never the page. Numbers on a page come from a table in `results/tables/` or a named constant in `osj/`; no hand-typed figures.
- One definition per thing. Pads, packers and cribs are in `osj/kit.py` (`docs/site_kit.md`); holes are `designs.pad_hole_d` and `designs.ground_hole_d`. A page that uses one links the page that defines it.
- Anything a person is told to use or build names every piece with size, material or species and grade, where it is bought, and the check behind it. A tool or fixture gets its own page: cut list, build steps, use steps, a drawing.
- Lumber and hardware in instructions must be buyable over the counter in Houston; give the seller and cite it in `docs/bibliography.md`.
- Units: build dimensions, loads and pressures are written imperial first with metric in parentheses (`osj/kit.py`: `inch`, `lbf`, `psf`, `psi`). Simulation tables may be metric first with imperial beside it. Trade names of sizes (2x12, 1"-8, 1-1/2 in Sch 40) stay as sold.
- Ratings are first yield. A collapse load is reported only as margin, never as a load to use.
- Sources: every figure taken from outside has a tag in `docs/bibliography.md` with its status. A value written from memory is marked `*` on the page that uses it until it is confirmed.
- `docs/methods.md` describes the method as it is now. History goes in its changelog section, not in new addenda.
- Every script in `analysis/` has a notebook in `notebooks/`, made from the script (`jupytext`), never edited by hand. Heavy cases have a small setting that runs on a laptop; published fine-mesh tables say which run made them. Nothing in a notebook needs SolidWorks.
- After a design change: rerun the scripts that read it (the README's Reproduce list), then `python tools/doc_check.py --strict` and `python tools/origin_check.py --strict`, before committing.

## Engineering record rules
These keep the reasoning on the pages as the work is done, so nobody has to rebuild it later from code or tables.
- **Every item has a row.** A new jack, tool, plate or fixture is added to `osj/evidence.py` in the same commit as its definition: jacks in the build list of `analysis/23_evidence.py`, tools in `evidence.TOOLS` with what was done and what is missing. `tools/doc_check.py` fails when a suggested build or a tool page is absent from `docs/evidence.md`.
- **Every check has a consideration.** A new kind of check (a hand formula, a model, a solid case) is added to `evidence.C` with its question, method, assumptions and what it leaves out, and names the result tables it writes. A solid case with no entry is not finished.
- **Say what is missing when you add what is done.** Each entry's `missing` text is updated in the commit that adds a result. An item that does not apply to a build goes in `evidence.NOT_APPLICABLE`; anything else without a result shows as **none** on the page, and stays that way until it is run.
- **Record the turn, not only the outcome.** When a result changes a design, a rating or a model, or shows an earlier result was wrong, add one entry to `evidence.HISTORY` in that commit: date, item, kind (`design`, `rating`, `model error`, `result corrected`, `result confirmed`), what the pages said before, what they say now, why, and the page. Wrong results are recorded, not erased.
- **Alternatives that were dropped stay visible.** A design or option that was analyzed and rejected keeps its row and its reason (the as-published builds in the decision table are the pattern); it is not deleted from the tables.
- **Runs that stop early are results.** A solid run that did not reach the end of its load step is kept with `finished = False` and read up to where it stopped; the page says so. Never drop the row and never resubmit it unchanged.
- **A page says how each number was obtained.** Next to a table: the method level (hand, model, solid FE), the mesh or the formula, what it was compared with and the ratio. A reader must not need the script to tell a hand estimate from a converged solid result.
- After any of the above: `python analysis/23_evidence.py`, `python analysis/22_guide.py`, then the checks.

## Authorship and pushing
- Commit as Tico Hannan <327236309+ticohannan@users.noreply.github.com>. Tico is the author: no Co-Authored-By, Claude-Session or "Generated with" lines in commits, files, reports or comments.
- When Tico asks for a push, commit straight to main and push main: no branch and no pull request unless he asks. If the push is rejected, pull with rebase, rerun the tests and push again. Never force-push or rewrite history.
- AI-use statement: none. Published text names no vendor or model.
- Published text has no AI-workflow or chat-session talk and no responsibility boilerplate; refer to Tico as "Tico". Copyright "Tico Hannan", BSD-3-Clause.
