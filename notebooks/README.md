# Notebooks

These are the scripts in `analysis/` converted with `jupytext --to ipynb analysis/*.py`.
`01`, `02` and `04` are stored executed, with their printed tables; the others are stored without outputs.
Open one in Jupyter from the repo root and run all cells to regenerate the tables in `results/tables/`
and the figures in `results/figs/` (figures are written to disk, not shown inline).

| Notebook | Content | Run time |
|---|---|---|
| `00_cad.ipynb` | CadQuery parts and assemblies, STEP export, renders, cut list | 15 s |
| `01_hand_checks.ipynb` | Closed-form limit states, torque, plate and post charts, Ellis benchmark | 5 s |
| `02_stack_stability.ipynb` | OpenSeesPy racking and lean sweeps, cribbing and tall-lift studies | 5 min |
| `03_solid_fea.ipynb` | Gmsh + CalculiX solid models | 25 min |
| `04_cross_checks.ipynb` | Solver-against-solver and solver-against-theory table | 5 s |
| `05_design_sheets.ipynb` | Writes the design sheets and the decision table | 2 s |
| `06_explorer.ipynb` | Writes the browser explorer page | 1 s |
| `07_findings.ipynb` | Writes `docs/findings.md` from the tables | 1 s |

Start Jupyter in the repository root so that `import osj` resolves.
