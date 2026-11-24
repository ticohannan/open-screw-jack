# open-screw-jack

Open analysis of shop-built screw jacks for leveling single-storey pier-and-beam houses:
CAD, closed-form checks, nonlinear stability sweeps and solid finite elements, all scripted in Python
and reproducible on Linux or Windows.

**Status: analysis only.** Nothing here has been load-tested. Every load figure is a calculation for
code-minimum material and sound welds, not a rating. Proof-load a jack before trusting it, keep cribbing
beside every jack, and never work under a load held by a jack alone (OSHA 1926.305).

## Which design is safe where

Loads in pounds. "Plumb and braced" means the beam cannot move sideways (the house is still on other piers
or cribbing, or the jack is lagged top and bottom). "Free-standing" means the jack is the only thing keeping
the beam from moving sideways, at the stated lean. "Turn under load" is the load above which a steel screw
in a steel nut should not be turned (lift with a bottle jack and run the nut up instead).

<!-- DECISION_TABLE_START -->
<!-- DECISION_TABLE_END -->

Typical demand: interior floor pier about 1.8 to 3.2 kip, bearing-wall or perimeter pier about 4.8 to 6.4 kip,
and up to twice that at a jack that is lifting its point above its neighbours (`docs/methods.md`, section 3).

Each variant has a one-page sheet in [`docs/design_sheets/`](docs/design_sheets/) with the render, cut list,
every limit state, the lean table, turning effort, and where it is and is not safe to use.

## What the analysis found

The full list with numbers and figures is in [`docs/findings.md`](docs/findings.md). In short:

1. **Wood governs, not steel.** For every source design that has a real head plate, the pine beam crushes
   before any steel part reaches its allowable. A bare nut used as the head is unusable against wood.
2. **Plate thickness matters more than plate size.** A plate only spreads load about 4.4 times its thickness
   past the pipe or screw. A 1/4 in head plate on a 1 in screw is worth about 3 in square however big it is cut.
3. **Lean is the real hazard.** A short jack on a 4 in base loses roughly half its free-standing capacity by
   2 to 3 degrees; a 42 in jack or a 6 ft post on the same base has nothing left by 3 to 4 degrees.
4. **A head plate welded to the screw bends the screw** at well under 1 degree of racking. A swivel head
   avoids that but gives up sideways resistance. Both are quantified.
5. **Hold with the screw, lift with something else.** Thread flank pressure limits turning under load to about
   2 kip for a 1 in bolt and about 3.3 kip for 1-1/4 in rod, far below what the same screw can hold.
6. **The solid FE layer corrected a hand formula.** A thin-plate bending formula under-rated the cap plate by
   more than half; the cap plate under the nut works in punching shear. The hand check now matches the FE.
7. **Proposed builds** (M1, M1-F, M1-H, M2) use 3 in Schedule 40 pipe, 1/2 in plates, a guided 1-1/4 in Acme
   screw and a 6 in base, and roughly double the free-standing capacity of the best source design.

## Repository map

| Path | Content |
|---|---|
| `osj/` | Python package: `data.py` (materials, pipe, threads, lumber), `designs.py` (the variants and Layer 1 evaluation), `checks.py` (closed-form formulas), `stack.py` (OpenSeesPy stack model), `fea.py` (Gmsh + CalculiX), `cad.py` (CadQuery) |
| `analysis/` | Numbered scripts `00` to `05`, one per layer, Jupytext percent format |
| `notebooks/` | The same scripts as `.ipynb` |
| `cad/step/` | STEP assemblies, with and without the pad and beam shown for context |
| `cad/img/` | Renders: outside view and half section |
| `results/tables/` | Every number as CSV |
| `results/figs/` | Every figure |
| `results/fea/` | CalculiX input decks (`.inp`), `.dat` and `.sta` output for each solid case |
| `docs/` | `findings.md`, `methods.md`, `bibliography.md`, `design_sheets/`, `decision_table.md` |

## Reproduce

```bash
sudo apt-get install calculix-ccx libglu1-mesa libgl1 libosmesa6   # Linux; see docs/methods.md for Windows
pip install -r requirements.txt
python analysis/00_cad.py
python analysis/01_hand_checks.py
python analysis/02_stack_stability.py
python analysis/03_solid_fea.py
python analysis/04_cross_checks.py
python analysis/05_design_sheets.py
```

Validation of each tool against a known answer is in `results/tables/validation_cross_solver.csv`.

## Sources

All sources, what was taken from each and how far each was verified: [`docs/bibliography.md`](docs/bibliography.md).

## License

BSD 3-Clause. Copyright (c) 2026, Tico Hannan. See `LICENSE`.
