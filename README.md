# open-screw-jack

Open analysis of shop-built screw jacks for leveling single-storey pier-and-beam houses:
CAD, closed-form checks, nonlinear stability sweeps and solid finite elements, all scripted in Python
and reproducible on Linux or Windows.

**Status: analysis only.** Nothing here has been load-tested. Every load figure is a calculation for
code-minimum material and sound welds, not a rating. Proof-load a jack before trusting it, keep cribbing
beside every jack, and crib or block the load at once after raising it (OSHA 1926.305).

Two use cases are covered:

- **Short crawl-space jacks** (under about 4 ft): the table below, [`docs/findings.md`](docs/findings.md) and the design sheets.
- **Tall extensions** (a screw jack on a 6 to 14 ft pipe or timber post, for lifting a roof truss or an upper beam):
  [`docs/tall_lifts.md`](docs/tall_lifts.md). There buckling and sideways bow govern, and a tall jack must be braced at both ends.

## Which design is safe where

Loads in pounds. "Plumb and braced" means the beam cannot move sideways (the house is still on other piers
or cribbing, or the jack is lagged top and bottom). "Free-standing" means the jack is the only thing keeping
the beam from moving sideways, at the stated lean. "Turn under load" is the load above which a steel screw
in a steel nut should not be turned (lift with a bottle jack and run the nut up instead).

<!-- DECISION_TABLE_START -->
| variant | height, in | plumb and braced, lb | governed by | free-standing 1 deg, lb | 2 deg, lb | 3 deg, lb | 5 deg, lb | turn under load, lb |
|---|---|---|---|---|---|---|---|---|
| [D1-A](docs/design_sheets/D1-A.md) | 17.6 | 5,660 | top: bearing on wood (side grain) | 3,020 | 2,680 | 2,330 | 1,580 | 1,980 |
| [D1-B](docs/design_sheets/D1-B.md) | 18.4 | 8,650 | top: bearing on wood (side grain) | 4,920 | 3,670 | 2,700 | 1,630 | 1,980 |
| [D1-C](docs/design_sheets/D1-C.md) | 18.8 | 1,380 | top: bearing on wood (side grain) | 1,380 | 1,380 | 550 | 0 | 1,980 |
| [D1-D](docs/design_sheets/D1-D.md) | 42.4 | 8,650 | top: bearing on wood (side grain) | 3,310 | 1,830 | 820 | 0 | 1,980 |
| [D2-A](docs/design_sheets/D2-A.md) | 42.4 | 5,300 | telescope: pin double shear | 2,920 | 1,620 | 440 | 0 | 1,980 |
| [D2-B](docs/design_sheets/D2-B.md) | 42.4 | 5,300 | telescope: pin double shear | 2,620 | 1,450 | 0 | 0 | 1,980 |
| [D3-A](docs/design_sheets/D3-A.md) | 23 | 2,320 | top: bearing on wood (side grain) | 2,320 | 2,320 | 1,120 | 0 | 3,570 |
| [D3-B](docs/design_sheets/D3-B.md) | 22.4 | 8,650 | top: bearing on wood (side grain) | 6,000 | 4,630 | 3,880 | 2,390 | 3,570 |
| [D3-M](docs/design_sheets/D3-M.md) | 13.8 | 830 | top: bearing on wood (side grain) | 830 | 830 | 320 | 0 | 1,110 |
| [D4](docs/design_sheets/D4.md) | 5.9 | 720 | top: bearing on wood (side grain) | - | - | - | - | 270 |
| [D5](docs/design_sheets/D5.md) | 71.8 | 6,400 | base: bearing on wood block (side grain) | 2,500 | 1,020 | 0 | 0 | 3,270 |
| [M1](docs/design_sheets/M1.md) | 19.8 | 10,630 | top: bearing on wood (side grain) | 5,300 | 3,720 | 2,580 | 1,590 | 3,270 |
| [M1-F](docs/design_sheets/M1-F.md) | 19.8 | 10,630 | top: bearing on wood (side grain) | 7,100 | 5,550 | 4,620 | 3,040 | 3,270 |
| [M1-H](docs/design_sheets/M1-H.md) | 20 | 14,930 | top: bearing on wood (side grain) | 8,380 | 6,090 | 4,610 | 3,010 | 3,270 |
| [M2](docs/design_sheets/M2.md) | 17.4 | 8,650 | top: bearing on wood (side grain) | 5,060 | 3,800 | 2,820 | 1,760 | 1,980 |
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
3. **Lean is the real hazard.** A short jack on a 4 in base loses about half its free-standing capacity by
   3 degrees; a 42 in jack or a 6 ft post on the same base has nothing left by 3 to 4 degrees.
4. **A head plate welded to the screw bends the screw** at well under 1 degree of racking. A swivel head
   avoids that but gives up sideways resistance. Both are quantified.
5. **Hold with the screw, lift with something else.** Thread flank pressure limits turning under load to about
   2 kip for a 1 in bolt and about 3.3 kip for 1-1/4 in rod, far below what the same screw can hold.
6. **The solid FE layer corrected a hand formula.** A thin-plate bending formula under-rated the cap plate by
   about 40 %. Under the nut the plate works as a short, deep ring and finally fails in punching shear.
   The hand check was replaced with one that stays on the safe side of the FE result.
7. **Proposed builds** (M1, M1-F, M1-H) use 3 in Schedule 40 pipe, 1/2 in plates, a guided 1-1/4 in Acme
   screw and a 6 in base. Against the best source builds (D1-B, D3-B) they raise the plumb allowable from
   8.6 kip to 10.6 to 14.9 kip and the free-standing allowable at 2 degrees from 3.7 to 4.6 kip up to
   5.5 to 6.1 kip. M2 is a low-cost retrofit of an existing D1 jack.

## Repository map

| Path | Content |
|---|---|
| `osj/` | Python package: `data.py` (materials, pipe, threads, lumber), `designs.py` (the variants and Layer 1 evaluation), `checks.py` (closed-form formulas), `stack.py` (OpenSeesPy stack model), `fea.py` (Gmsh + CalculiX), `cad.py` (CadQuery) |
| `analysis/` | Numbered scripts `00` to `07`, one per step, Jupytext percent format |
| `notebooks/` | The same scripts as `.ipynb` |
| `cad/step/` | STEP assemblies, with and without the pad and beam shown for context |
| `cad/img/` | Renders: outside view and half section |
| `results/tables/` | Every number as CSV |
| `results/figs/` | Every figure |
| `results/fea/` | CalculiX input decks (`.inp`), `.dat` and `.sta` output for each solid case |
| `docs/` | `tall_lifts.md`, `findings.md`, `methods.md`, `bibliography.md`, `design_sheets/`, `decision_table.md`, `solidworks_handoff.md` |
| `docs/explorer/` | `index.html`: a browser page to pick a design, a load and a lean and see whether it is within the allowable. Open it locally in any browser. |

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
python analysis/06_explorer.py
python analysis/07_findings.py
python analysis/08_tall_lifts.py
```

Validation of each tool against a known answer is in `results/tables/validation_cross_solver.csv`.

## Sources

All sources, what was taken from each and how far each was verified: [`docs/bibliography.md`](docs/bibliography.md).

## License

BSD 3-Clause. Copyright (c) 2026, Tico Hannan. See `LICENSE`.
