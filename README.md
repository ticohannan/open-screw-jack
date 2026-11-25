# open-screw-jack

Open analysis of shop-built screw jacks for leveling single-storey pier-and-beam houses:
CAD, closed-form checks, nonlinear stability sweeps and solid finite elements, all scripted in Python
and reproducible on Linux or Windows.

**Status: analysis only.** Nothing here has been load-tested. Every load figure is a calculation for
code-minimum material and sound welds, not a rating. Proof-load a jack before trusting it, keep cribbing
beside every jack, and crib or block the load at once after raising it (OSHA 1926.305).

Three things are covered:

- **Short crawl-space jacks** (under about 4 ft): the table below, [`docs/findings.md`](docs/findings.md) and one
  page per design in [`docs/portfolio/`](docs/portfolio/README.md) with drawings, cut list, weld schedule, build steps,
  every analysis result with a chart and a reading, and cost.
- **Tall extensions** (a screw jack on a pipe or timber post, for lifting a wall plate, roof framing or an upper beam):
  [`docs/tall_lifts.md`](docs/tall_lifts.md), and for 7 to 9 ft [`docs/mcilhenny.md`](docs/mcilhenny.md). Buckling and
  sideways bow govern, and a tall jack must be held at both ends.
- **A worked house** ([`docs/mcilhenny.md`](docs/mcilhenny.md)): 24 ft wide, 1920, 4x6 perimeter beams, 6x6 spine,
  cinderblock piers at 6 or 8 ft. Loads per pier, bearing against 2x and 4x lumber, spreader boards, ground pads,
  and lag screws through the plate holes as minimal bracing.

Start here:

| If you want | Read |
|---|---|
| which jack to build | [`docs/ranking.md`](docs/ranking.md): C1 (cost build) and S1 (strength build) are the two that meet every demand of the worked house |
| how to build it | [`docs/portfolio/C1.md`](docs/portfolio/C1.md), [`docs/portfolio/S1.md`](docs/portfolio/S1.md), tall: [`TC`](docs/portfolio/TC.md), [`TS`](docs/portfolio/TS.md) |
| what it costs for 4, 10 or 16 | [`docs/cost.md`](docs/cost.md), Houston prices read 2026-11-24 |
| why those two | [`docs/optimization.md`](docs/optimization.md) |
| to repeat it in SolidWorks | [`handoff/solidworks/`](handoff/solidworks/README.md) |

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
| [M1](docs/design_sheets/M1.md) | 19.8 | 10,630 | top: bearing on wood (side grain) | 5,170 | 3,560 | 2,500 | 1,560 | 3,270 |
| [M1-F](docs/design_sheets/M1-F.md) | 19.8 | 10,630 | top: bearing on wood (side grain) | 6,860 | 5,450 | 4,510 | 2,980 | 3,270 |
| [M1-H](docs/design_sheets/M1-H.md) | 20 | 14,930 | top: bearing on wood (side grain) | 8,130 | 5,890 | 4,490 | 2,950 | 3,270 |
| [M2](docs/design_sheets/M2.md) | 17.4 | 8,650 | top: bearing on wood (side grain) | 5,060 | 3,800 | 2,820 | 1,760 | 1,980 |
| [C1](docs/design_sheets/C1.md) | 18.9 | 8,800 | top: bearing on wood (side grain) | 4,970 | 3,600 | 2,650 | 1,570 | 6,230 |
| [S1](docs/design_sheets/S1.md) | 19.5 | 15,330 | top: bearing on wood (side grain) | 9,300 | 8,430 | 7,350 | 5,090 | 9,400 |
<!-- DECISION_TABLE_END -->

Demand in the worked house: about 3.0 kip on a pier while lifting, 4.6 kip on the jack leading the lift, and 6.1 kip
as the bound when both neighbours unload (`docs/mcilhenny.md`). C1 and S1 are the only designs whose screws may be
turned under a leading pier; the others hold, and are raised with a bottle jack.

Each design has a portfolio page in [`docs/portfolio/`](docs/portfolio/README.md) and a shorter sheet in
[`docs/design_sheets/`](docs/design_sheets/).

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
7. **The screw diameter is what buys stability.** A design search over about 13,000 combinations of stock sizes
   (`docs/optimization.md`) shows tipping is governed by the screw bending at both ends of its exposed length.
   A wider base, a heavier pipe or a guide sleeve changes little; a guide's clearance even costs some lean.
8. **Two builds come out of the search.** C1 (2 in pipe, 1 in-8 all-thread, coupling nut, 3/8 in plates): 8.8 kip
   braced, 3.6 kip free-standing at 2 degrees, about $48 each in a batch of 10. S1 (2 in pipe, 1-1/2 in-4 Acme,
   two nuts, 4 x 8 x 3/4 head): 15.3 kip braced, 8.4 kip free-standing at 2 degrees, about $90 each.
   The earlier M1 proposals (3 in pipe, guided 1-1/4 in Acme) cost more and carry less sideways.
9. **A long nut is what lets a screw lift.** A coupling nut or two nuts run together raises the turning limit from
   2 to 3 kip to 6 to 9 kip for a few dollars.
10. **Against a 2x on edge a flat head carries less than half.** An 8 in saddle with side lugs brings a single joist
    to 6.8 kip; a 4x6 on edge is the spreader for two or three joists; a 2x laid flat is not a spreader.
11. **Lag screws through the plate holes stop kick-out; they do not brace the house.** Two 3/8 in lags hold about
    380 lb sideways. They add little tipping resistance to a short jack and a useful amount to a tall post.
12. **Tall builds for 7 to 9 ft:** a treated 4x4 on a screw foot (TC) is allowed 3.2 kip at 7 ft and 2.4 kip at 9 ft;
    2 in pipe telescoping in 2-1/2 in (TS) is allowed 8.3 kip and 5.9 kip. Both held at both ends.

## Repository map

| Path | Content |
|---|---|
| `osj/` | Python package: `data.py` (materials, pipe, threads, lumber), `designs.py` (the variants and Layer 1 evaluation), `checks.py` (closed-form formulas, lag screws), `stack.py` (OpenSeesPy stack model), `fea.py` (Gmsh + CalculiX), `cad.py` (CadQuery), `tall.py` (tall columns), `house.py` (load take-down, pads, spreaders), `cutlist.py`, `cost.py`, `drawings.py` |
| `analysis/` | Numbered scripts `00` to `14`, one per step, Jupytext percent format |
| `notebooks/` | Some of the scripts as executed `.ipynb` |
| `cad/step/` | STEP assemblies, with and without the pad and beam shown for context |
| `cad/img/` | Renders: outside view and half section |
| `results/tables/` | Every number as CSV or JSON |
| `results/figs/` | Every figure |
| `results/fea/` | CalculiX input decks (`.inp`), `.dat` and `.sta` output for each solid case |
| `docs/` | `mcilhenny.md`, `ranking.md`, `cost.md`, `optimization.md`, `tall_lifts.md`, `findings.md`, `methods.md`, `bibliography.md`, `portfolio/`, `design_sheets/`, `decision_table.md` |
| `docs/explorer/` | `index.html`: one browsable page with the selector, every portfolio page, the house loads, cost and ranking, tall lifts and the SolidWorks hand-off. Open it locally in any browser. |
| `handoff/solidworks/` | Part, assembly and study specs for the SolidWorks + Claude kit, checked with that kit's offline tools; the kit tools still to build; a test matrix |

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
python analysis/09_mcilhenny.py
python analysis/10_optimize.py
python analysis/11_cost_ranking.py
python analysis/12_portfolio.py
python analysis/13_site.py
python analysis/14_solidworks_handoff.py
```

`10_optimize.py` reads the demand written by `09`; `11` and `12` read the tables of `01`, `02` and `09`; run `06` again before `13`.

Validation of each tool against a known answer is in `results/tables/validation_cross_solver.csv`.

## Sources

All sources, what was taken from each and how far each was verified: [`docs/bibliography.md`](docs/bibliography.md).

## License

BSD 3-Clause. Copyright (c) 2026, Tico Hannan. See `LICENSE`.
