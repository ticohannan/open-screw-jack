# Working in open-screw-jack

- Setup: `pip install -r requirements.txt` (Linux also needs `calculix-ccx libglu1-mesa libgl1 libosmesa6`; Windows steps in `docs/methods.md`).
- Run: the numbered scripts in `analysis/` in the order listed under "Reproduce" in `README.md` (later ones read earlier results). One solid FEA case: `python analysis/03_solid_fea.py f6`.
- Checks: `analysis/01_hand_checks.py` and `analysis/04_cross_checks.py`; rerun them after changing `osj/`.
- Layout: `osj/` package, `analysis/` scripts, `results/` outputs, `docs/` write-ups, `handoff/solidworks/` specs for the SolidWorks kit, `cad/`.
- Licenses (`LICENSING.md`): everything is BSD-3-Clause except `solidworks/` (CC BY-NC 4.0). Files SolidWorks saved, exported, rendered or computed, and tables holding its numbers, go only under `solidworks/`; never copy them into `cad/`, `results/` or `docs/`. Comparisons with SolidWorks are worded as results for the jack (`solidworks/README.md`); no run times, program rankings or tolerance tables grading SolidWorks. Run `python tools/origin_check.py --strict` before committing.
- `handoff/solidworks/` and the SolidWorks + Claude kit wording are allowed here by `repo-policy/policy.yml`.

## Authorship and pushing
- Commit as Tico Hannan <327236309+ticohannan@users.noreply.github.com>. Tico is the author: no Co-Authored-By, Claude-Session or "Generated with" lines in commits, files, reports or comments.
- When Tico asks for a push, commit straight to main and push main: no branch and no pull request unless he asks. If the push is rejected, pull with rebase, rerun the tests and push again. Never force-push or rewrite history.
- AI-use statement: none. Published text names no vendor or model.
- Published text has no AI-workflow or chat-session talk and no responsibility boilerplate; refer to Tico as "Tico". Copyright "Tico Hannan", BSD-3-Clause.
