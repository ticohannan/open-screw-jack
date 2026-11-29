# Notebooks

Every script in `analysis/` as a notebook, made by `python tools/make_notebooks.py` (jupytext). They are not edited by hand: change the script and run the tool again.
The quick ones are stored run, with their printed tables; the others are stored without outputs.

Start Jupyter in the repository root so that `import osj` resolves, after `pip install -r requirements.txt` (Linux also needs `calculix-ccx` for notebook 03; see `docs/methods.md`, section 4).
Run them in number order the first time: later ones read the tables earlier ones write. Figures are written to `results/figs/`, not shown inline.

Nothing here needs SolidWorks. Notebook 14 only writes the files a SolidWorks user would start from; the results of that second analysis are in `solidworks/` under their own licence.

| Notebook | Content | Run time (one 4-core machine) |
|---|---|---|
| `00_cad.ipynb` | CadQuery parts and assemblies, STEP export, renders, cut list | 30 s |
| `01_hand_checks.ipynb` | Closed-form limit states, torque, plate and post charts, Ellis benchmark | 5 s, stored run |
| `02_stack_stability.ipynb` | OpenSeesPy racking and lean sweeps, cribbing and tall-lift studies | 5 min |
| `03_solid_fea.ipynb` | Gmsh + CalculiX solid models. In a notebook the laptop set runs (pipe benchmark and head plates at a coarse mesh) | a few minutes for the laptop set; hours for everything |
| `04_cross_checks.ipynb` | Solver-against-solver and solver-against-theory table | 5 s, stored run |
| `05_design_sheets.ipynb` | Design sheets and the decision table | 1 s |
| `06_explorer.ipynb` | Browser explorer page | 1 s |
| `07_findings.ipynb` | `docs/findings.md` from the tables | 1 s |
| `08_tall_lifts.ipynb` | Tall lifts: telescoping and timber-post jacks | 2 min |
| `09_mcilhenny.ipynb` | Load take-down and jack demands for the worked house | 2 s |
| `10_optimize.ipynb` | Design search over the grid of parts | 10 s |
| `11_cost_ranking.ipynb` | Costs for 4, 10 and 16 jacks and the ranking | 1 s |
| `12_portfolio.ipynb` | Build pages for every design | 30 s |
| `13_site.ipynb` | The one-page website (run 06 first) | 15 s |
| `14_solidworks_handoff.ipynb` | Specs, studies and requests for a second analysis in SolidWorks; runs without SolidWorks | 1 s |
| `15_low_clearance.ipynb` | Low-clearance and joist jacks, turning effort | 2 s |
| `16_supplies.ipynb` | What to buy and where, wrench and hole sizes | 3 s |
| `17_coring_cup.ipynb` | Coring press: stages, push and torque, the page | 5 s, stored run |
| `18_cad_crosscheck.ipynb` | Mass and volume of the CAD against the cut list | 2 s |
| `19_site_kit.ipynb` | Pads, packers and cribs: sizes, checks, the page | 5 s, stored run |
| `20_solid_cases.ipynb` | Solid-model results page from the tables | 1 s, stored run |

## Solid models on a laptop

Notebook 03 holds every solid case. Run from a notebook it does only the laptop set (`v1` and `f12`, coarse meshes, a few minutes, under 2 GB of memory). To run other cases set `OSJ_CASES` before starting Jupyter, for example `OSJ_CASES="f2d f6c"`, or `OSJ_CASES=all` for everything (hours, and the fine meshes need 16 GB or more). Each case's header lists its mesh options. The published tables come from finer meshes than the laptop set; `docs/solid_cases.md` shows the mesh behind each figure, so a coarse rerun should land within the spread shown there, not on the last digit.
