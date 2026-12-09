# Contributing to open-screw-jack

Corrections, independent checks and test data are the most useful things to send. A measured load, a failed
weld, a number that does not reproduce: open an issue with the page, the figure and what you found.

Everything here is a calculation. Read the notice at the top of the [README](README.md) before using any of it.

## How the repo is put together

- `osj/` holds the definitions: every jack (`designs.py`), the site kit (`kit.py`), the shoring tools (`tools/`),
  the checks (`checks.py`), the solid-model wrapper (`fea.py`) and the engineering record (`evidence.py`).
- `analysis/` holds numbered scripts. Each reads the definitions, writes tables to `results/` and writes one or more
  pages in `docs/`. Pages are never edited by hand: change the script or the definition and run it again.
- `notebooks/` are made from the scripts by `tools/make_notebooks.py`.
- `tools/doc_check.py` and `tools/origin_check.py` must pass before a change is merged.

Set-up and the order to run the scripts are in the README under "Reproduce".

## The rules a change has to meet

1. **Numbers come from tables or named constants.** No hand-typed figure on a page.
2. **Ratings are first yield.** A collapse load may be shown as margin, never as a load to use.
3. **Imperial first, metric in parentheses** for anything a person builds or loads.
4. **Anything a person is told to build** has a cut list, build steps, use steps, a drawing and the check behind it,
   with every piece buyable over the counter and its seller cited in `docs/bibliography.md`.
5. **Every outside figure has a source tag** with its status (read, recalled, assumed). A recalled value is marked `*`.
6. **The record is written with the work** (next section).

## Keeping the engineering record

[`docs/evidence.md`](docs/evidence.md) tells a reader what was checked for each build, how, and what was not. It is
written from `osj/evidence.py` and from the result tables, so it cannot claim a check that has no table behind it.

- A new jack, tool or plate gets its entry in the same commit as its definition.
- A new kind of check gets a consideration: the question, the method, what it assumes, what it leaves out, and the
  tables it writes.
- When you add a result, update what is still missing.
- When a result changes a design, a rating or a model, or shows an earlier result was wrong, add a row to
  `evidence.HISTORY`: what the pages said before, what they say now, and why. Mistakes that were found stay in the record.
- A design that was analyzed and rejected keeps its row and its reason.
- A solid run that stopped early is kept and marked; it is never dropped and never resubmitted unchanged.

## Adding a jack

1. Define it in `osj/designs.py` (copy the nearest build and change what differs). Give it `assumed` entries for
   anything not confirmed, and a verdict in `osj/notes.py`: where it is safe, where it is not, what would fix it.
2. Run the hand checks and the stability sweep: `analysis/01_hand_checks.py`, `analysis/02_stack_stability.py`.
   Read the governing limit state before going further; most designs are settled here.
3. If a part is outside what the hand checks cover (a new plate shape, a new joint), add a solid case to
   `analysis/03_solid_fea.py`. Prove it on a coarse mesh first, compare it with a hand number, then refine on three
   meshes. Add the case to `docs/methods.md` and a consideration to `osj/evidence.py`.
4. Add the build to `BUILDS` in `analysis/23_evidence.py` if it is one a reader should choose, and to
   `analysis/22_guide.py` if it belongs in the guide.
5. Price it: parts and sellers in `osj/cost.py` and `osj/supplies.py`, each price with its date.
6. Run the scripts in the README's Reproduce list from `05` on, then `tools/make_notebooks.py`, then the two checkers.

## Adding a shoring tool

1. Put its model in `osj/tools/<name>.py` and its script in `analysis/tools/T<nn>_<name>.py`, which writes
   `docs/tools/<name>.md` with a cut list, build steps, use steps, a drawing and the check behind it.
2. Read the maker's instructions for any bought part before modeling it, and cite them.
3. Add the tool to `evidence.TOOLS` with what was done and what is missing. `doc_check` fails without it.
4. Solid cases for tools are cases of `analysis/03_solid_fea.py`, as for jacks.

## SolidWorks output

Files that SolidWorks saved, exported, rendered or computed go only under `solidworks/`, which has its own license
([`LICENSING.md`](LICENSING.md)). Everything else is BSD-3-Clause. `tools/origin_check.py --strict` checks the split.

## License of contributions

By sending a change you agree that it is published under the repo's licenses: BSD-3-Clause, and CC BY-NC 4.0 for
anything under `solidworks/`.
