# open-screw-jack

Open analysis of shop-built screw jacks for leveling single-storey pier-and-beam houses:
CAD, closed-form checks, nonlinear stability sweeps and solid finite elements, all scripted in Python
and reproducible on Linux or Windows.

<!-- DISCLAIMER_START -->
> **Read this first.** Tico Hannan is an engineer, but he is not your engineer and you are not his client. These pages are calculations shared for study: not a design for your house and not professional advice. Nothing here has been load-tested. Before you build any of it or put it under a real structure, hire a licensed engineer under contract for your job, and test and validate what you build.
<!-- DISCLAIMER_END -->

**Status: analysis only.** Nothing here has been load-tested. Every load figure is a calculation for
code-minimum material and sound welds, not a rating. Proof-load a jack before trusting it, keep cribbing
beside every jack, and crib or block the load at once after raising it (OSHA 1926.305).

Five things are covered:

- **Short crawl-space jacks** (under about 4 ft (1.22 m)): the table below, [`docs/findings.md`](docs/findings.md) and one
  page per design in [`docs/portfolio/`](docs/portfolio/README.md) with drawings, cut list, weld schedule, build steps,
  every analysis result with a chart and a reading, and cost.
- **Tall extensions** (a screw jack on a pipe or timber post, for lifting a wall plate, roof framing or an upper beam):
  [`docs/tall_lifts.md`](docs/tall_lifts.md), and for 7 to 9 ft (2.74 m) [`docs/mcilhenny.md`](docs/mcilhenny.md). Buckling and
  sideways bow govern, and a tall jack must be held at both ends.
- **Low gaps and joists** ([`docs/low_clearance.md`](docs/low_clearance.md)): two jacks that start a lift from a 5 in (127 mm) gap
  under a beam (X1, X2), and a joist jack with a channel head for one 2x (J1, J1-C).
- **Shoring tools that go with the jacks** ([`docs/tools/`](docs/tools/README.md)): cribs and the steel seat under a jack on a crib,
  timber shores (one post, and two lapped and clamped), nails and lags, and what holds by friction.
- **A worked house** ([`docs/mcilhenny.md`](docs/mcilhenny.md)): 24 ft (7.32 m) wide, 1920, 4x6 perimeter beams, 6x6 spine,
  cinderblock piers at 6 or 8 ft (2.44 m). Loads per pier, bearing against 2x and 4x lumber, spreader boards, ground pads,
  and lag screws through the plate holes as minimal bracing.

Start here:

| If you want | Read |
|---|---|
| the whole picture first: one lift at one pier, every piece, the figure that limits it | [`docs/guide.md`](docs/guide.md) |
| what was checked for each build, by which method, and what was not | [`docs/evidence.md`](docs/evidence.md) |
| to add a jack or a tool, or send a correction | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| which jack to build | [`docs/ranking.md`](docs/ranking.md): C1A and C1 (cost builds) and S1 (strength build) are the three pier jacks that meet every demand of the worked house |
| how to build it | [`docs/portfolio/C1A.md`](docs/portfolio/C1A.md), [`docs/portfolio/C1.md`](docs/portfolio/C1.md), [`docs/portfolio/S1.md`](docs/portfolio/S1.md); low gaps: [`X1`](docs/portfolio/X1.md), [`X2`](docs/portfolio/X2.md), [coring press](docs/coring_press.md) for X1's hole; joists: [`J1`](docs/portfolio/J1.md), [`J1-C`](docs/portfolio/J1-C.md); tall: [`TC`](docs/portfolio/TC.md), [`TS`](docs/portfolio/TS.md) |
| what to buy and where, which wrench, which grease | [`docs/supplies.md`](docs/supplies.md): sellers and item numbers for each build; plain-finish rod and nuts for anything welded |
| what it costs for 4, 10 or 16 | [`docs/cost.md`](docs/cost.md), prices read 2026-11-24 and 2026-11-25 |
| why those two | [`docs/optimization.md`](docs/optimization.md) |
| to start from a 5 in (127 mm) gap, or lift a joist | [`docs/low_clearance.md`](docs/low_clearance.md) |
| what the solid models say, case by case | [`docs/solid_cases.md`](docs/solid_cases.md) |
| pads, packers and cribs: sizes and cut lists | [`docs/site_kit.md`](docs/site_kit.md) |
| welded head or rocker head for C1, C1A and S1: slope limits, pieces, build and use steps | [`docs/head_options.md`](docs/head_options.md) |
| shoring and repair tools that go with the jacks (nails, lags, ledgers, wedges, sliding, timber shores, cribs and bearing plates) | [`docs/tools/README.md`](docs/tools/README.md) |
| to make the hole under an X1 pad | [`docs/coring_press.md`](docs/coring_press.md) |
| to repeat it in SolidWorks | [`handoff/solidworks/HANDOVER.md`](handoff/solidworks/HANDOVER.md), the step-by-step runbook; overview in [`handoff/solidworks/`](handoff/solidworks/README.md) |

## Which design is safe where

Loads in pounds. "Plumb and braced" means the beam cannot move sideways (the house is still on other piers
or cribbing, or the jack is lagged top and bottom). "Free-standing" means the jack is the only thing keeping
the beam from moving sideways, at the stated lean. "Turn under load" is the load above which a steel screw
in a steel nut should not be turned (lift with a bottle jack and run the nut up instead).

<!-- DECISION_TABLE_START -->
| variant | height, in (mm) | plumb and braced, lb (kN) | governed by | free-standing 1 deg, lb (kN) | 2 deg, lb (kN) | 3 deg, lb (kN) | 5 deg, lb (kN) | turn under load, lb (kN) |
|---|---|---|---|---|---|---|---|---|
| [D1-A](docs/design_sheets/D1-A.md) | 17.6 (447) | 5,110 (22.7) | head plate: first yield in bending | 3,020 (13.4) | 2,680 (11.9) | 2,330 (10.4) | 1,580 (7.03) | 1,980 (8.81) |
| [D1-B](docs/design_sheets/D1-B.md) | 18.4 (467) | 8,650 (38.5) | top: bearing on wood (side grain) | 4,920 (21.9) | 3,670 (16.3) | 2,700 (12.0) | 1,630 (7.25) | 1,980 (8.81) |
| [D1-C](docs/design_sheets/D1-C.md) | 18.8 (478) | 1,380 (6.14) | top: bearing on wood (side grain) | 1,380 (6.14) | 1,380 (6.14) | 550 (2.45) | 0 (0) | 1,980 (8.81) |
| [D1-D](docs/design_sheets/D1-D.md) | 42.4 (1,077) | 8,650 (38.5) | top: bearing on wood (side grain) | 3,310 (14.7) | 1,830 (8.14) | 820 (3.65) | 0 (0) | 1,980 (8.81) |
| [D2-A](docs/design_sheets/D2-A.md) | 42.4 (1,077) | 5,300 (23.6) | telescope: pin double shear | 2,920 (13.0) | 1,620 (7.21) | 440 (1.96) | 0 (0) | 1,980 (8.81) |
| [D2-B](docs/design_sheets/D2-B.md) | 42.4 (1,077) | 5,300 (23.6) | telescope: pin double shear | 2,620 (11.7) | 1,450 (6.45) | 0 (0) | 0 (0) | 1,980 (8.81) |
| [D3-A](docs/design_sheets/D3-A.md) | 23 (584) | 2,320 (10.3) | top: bearing on wood (side grain) | 2,320 (10.3) | 2,320 (10.3) | 1,120 (4.98) | 0 (0) | 3,570 (15.9) |
| [D3-B](docs/design_sheets/D3-B.md) | 22.4 (569) | 8,650 (38.5) | top: bearing on wood (side grain) | 6,000 (26.7) | 4,630 (20.6) | 3,880 (17.3) | 2,390 (10.6) | 3,570 (15.9) |
| [D3-M](docs/design_sheets/D3-M.md) | 13.8 (351) | 830 (3.69) | top: bearing on wood (side grain) | 830 (3.69) | 830 (3.69) | 320 (1.42) | 0 (0) | 1,110 (4.94) |
| [D4](docs/design_sheets/D4.md) | 5.9 (150) | 720 (3.20) | top: bearing on wood (side grain) | - | - | - | - | 270 (1.20) |
| [D5](docs/design_sheets/D5.md) | 71.8 (1,824) | 6,400 (28.5) | base: bearing on wood block (side grain) | 2,450 (10.9) | 1,020 (4.54) | 0 (0) | 0 (0) | 3,270 (14.5) |
| [M1](docs/design_sheets/M1.md) | 19.8 (503) | 10,230 (45.5) | head plate: first yield in bending | 4,920 (21.9) | 3,060 (13.6) | 2,170 (9.65) | 1,360 (6.05) | 3,270 (14.5) |
| [M1-F](docs/design_sheets/M1-F.md) | 19.8 (503) | 10,630 (47.3) | top: bearing on wood (side grain) | 6,440 (28.6) | 5,090 (22.6) | 3,930 (17.5) | 2,580 (11.5) | 3,270 (14.5) |
| [M1-H](docs/design_sheets/M1-H.md) | 20 (508) | 14,810 (65.9) | screw: yield/buckling (K=2.0) | 7,340 (32.6) | 5,190 (23.1) | 3,900 (17.3) | 2,550 (11.3) | 3,270 (14.5) |
| [M2](docs/design_sheets/M2.md) | 17.4 (442) | 8,650 (38.5) | top: bearing on wood (side grain) | 5,060 (22.5) | 3,800 (16.9) | 2,820 (12.5) | 1,760 (7.83) | 1,980 (8.81) |
| [C1](docs/design_sheets/C1.md) | 18.9 (480) | 8,800 (39.1) | top: bearing on wood (side grain) | 4,970 (22.1) | 3,600 (16.0) | 2,650 (11.8) | 1,490 (6.63) | 6,230 (27.7) |
| [C1A](docs/design_sheets/C1A.md) | 18.6 (472) | 9,200 (40.9) | top: bearing on wood (side grain) | 5,420 (24.1) | 4,830 (21.5) | 4,130 (18.4) | 2,770 (12.3) | 6,550 (29.1) |
| [S1](docs/design_sheets/S1.md) | 19.5 (495) | 15,330 (68.2) | top: bearing on wood (side grain) | 9,220 (41.0) | 8,250 (36.7) | 6,770 (30.1) | 4,480 (19.9) | 9,400 (41.8) |
| [X1](docs/design_sheets/X1.md) | 5.5 (140) | 7,110 (31.6) | base plate: first yield round the nut (uniform pad pressure) | 5,460 (24.3) | 4,830 (21.5) | 3,910 (17.4) | 2,700 (12.0) | 6,230 (27.7) |
| [X2](docs/design_sheets/X2.md) | 6.5 (165) | 14,410 (64.1) | base plate: first yield round the nut (uniform pad pressure) | 9,870 (43.9) | 9,090 (40.4) | 8,320 (37.0) | 6,210 (27.6) | 9,400 (41.8) |
| [J1](docs/design_sheets/J1.md) | 18 (457) | 5,080 (22.6) | top: bearing on wood (side grain) | 2,550 (11.3) | 1,640 (7.30) | 1,130 (5.03) | 0 (0) | 3,800 (16.9) |
| [J1-C](docs/design_sheets/J1-C.md) | 18.9 (480) | 5,080 (22.6) | top: bearing on wood (side grain) | 3,720 (16.5) | 2,650 (11.8) | 2,010 (8.94) | 0 (0) | 6,230 (27.7) |
<!-- DECISION_TABLE_END -->

Demand in the worked house: about 3.0 kip (13.3 kN) on a pier while lifting, 4.6 kip (20.5 kN) on the jack leading the lift, and 6.1 kip (27.1 kN)
as the bound when both neighbours unload (`docs/mcilhenny.md`). C1A, C1, S1, X1 and X2 are the only designs whose screws may be
turned under a leading pier; the others hold, and are raised with a bottle jack. J1 and J1-C are rated under one 2x joist on edge, not a beam.

Each design has a portfolio page in [`docs/portfolio/`](docs/portfolio/README.md) and a shorter sheet in
[`docs/design_sheets/`](docs/design_sheets/).

## What the analysis found

The full list with numbers and figures is in [`docs/findings.md`](docs/findings.md). In short:

1. **Wood governs, not steel.** For every source design that has a real head plate, the pine beam crushes
   before any steel part reaches its allowable. A bare nut used as the head is unusable against wood.
2. **Plate thickness matters more than plate size.** A plate only spreads load about 4.4 times its thickness
   past the pipe or screw. A 1/4 in (6.3 mm) head plate on a 1 in (25.4 mm) screw is worth about 3 in (76.2 mm) square however big it is cut.
3. **Lean is the real hazard.** A short jack on a 4 in (102 mm) base loses about half its free-standing capacity by
   3 degrees; a 42 in (1,067 mm) jack or a 6 ft (1.83 m) post on the same base has nothing left by 3 to 4 degrees.
4. **A head plate welded to the screw bends the screw** at well under 1 degree of racking, and at a quarter to a third of a degree
   of beam slope under a pier load. A rocker head (a top plate on a 1 in (25.4 mm) bar) follows the slope with no yield to 1.5 degrees
   (`docs/head_options.md`). A swivel head avoids the bending but gives up sideways resistance.
5. **Hold with the screw, lift with something else.** Thread flank pressure limits turning under load to about
   2 kip (8.90 kN) for a 1 in (25.4 mm) bolt and about 3.3 kip (14.7 kN) for 1-1/4 in (31.8 mm) rod, far below what the same screw can hold.
6. **The solid FE layer corrected a hand formula.** A thin-plate bending formula under-rated the cap plate by
   about 40 %. Under the nut the plate works as a short, deep ring and finally fails in punching shear.
   The hand check was replaced with one that stays on the safe side of the FE result.
7. **The screw diameter is what buys stability.** A design search over about 13,000 combinations of stock sizes
   (`docs/optimization.md`) shows tipping is governed by the screw bending at both ends of its exposed length.
   A wider base, a heavier pipe or a guide sleeve changes little; a guide's clearance even costs some lean.
8. **Two builds come out of the search.** C1 (2 in (50.8 mm) pipe, 1 in-8 all-thread, coupling nut, 3/8 in (9.5 mm) plates): 8.8 kip (39.1 kN)
   braced, 3.6 kip (16.0 kN) free-standing at 2 degrees, about $58 each in a batch of 10. S1 (2 in (50.8 mm) pipe, 1-1/2 in-4 Acme,
   two nuts, 4 x 8 x 3/4 head): 15.3 kip (68.1 kN) braced, 8.2 kip (36.5 kN) free-standing at 2 degrees, about $114 each.
   C1A is C1 with a 1-1/4 in-5 Acme screw in two heavy hex nuts: 4.8 kip (21.4 kN) free-standing at 2 degrees, about $56 each,
   on a 12-pack of nuts at $3.19 each; it is now the first cost build.
   The earlier M1 proposals (3 in (76.2 mm) pipe, guided 1-1/4 in (31.8 mm) Acme) cost more and carry less sideways.
9. **A long nut is what lets a screw lift.** A coupling nut or two nuts run together raises the turning limit from
   2 to 3 kip (13.3 kN) to 6 to 9 kip (40.0 kN) for a few dollars.
10. **Against a 2x on edge a flat head carries less than half.** An 8 in (203 mm) saddle with side lugs brings a single joist
    to 6.8 kip (30.2 kN); a 4x6 on edge is the spreader for two or three joists; a 2x laid flat is not a spreader.
11. **Lag screws through the plate holes stop kick-out; they do not brace the house.** Two 3/8 in (9.5 mm) lags hold about
    380 lb (1.69 kN) sideways. They add little tipping resistance to a short jack and a useful amount to a tall post.
12. **Tall builds for 7 to 9 ft (2.74 m):** a treated 4x4 on a screw foot (TC) is allowed 3.2 kip (14.2 kN) at 7 ft (2.13 m) and 2.4 kip (10.7 kN) at 9 ft (2.74 m);
    2 in (50.8 mm) pipe telescoping in 2-1/2 in (63.5 mm) (TS) is allowed 8.3 kip (36.9 kN) and 5.9 kip (26.2 kN). Both held at both ends.

13. **A 5 in (127 mm) gap needs the nut below the plate.** A screw standing above its nut gets about 1-3/4 in (44.4 mm) of lift from a 4-3/8 in (111 mm) jack.
    X1 welds a coupling nut through the base plate so it hangs in a hole through the pad: 2 in (50.8 mm) above the pad, 3-1/2 in (88.9 mm) of lift,
    7.1 kip (31.6 kN) braced, about $43 each at ten. X2 is the same with the 1-1/2 in (38.1 mm) Acme screw. Both need a hole in the ground; a coring press turned down against the beam makes X1's (`docs/coring_press.md`).
14. **A joist jack can be light.** Six inches of a 2x edge takes 5.1 kip (22.7 kN), and a 12 ft (3.66 m) joist reaches its own bending limit before the jack
    sees about 1.3 kip (5.78 kN). J1 (1-1/4 in (31.8 mm) pipe, 3/4 in-10 rod, channel head) is sized to that, about $38 each at ten.
    A sag that has set cannot be jacked out; the sister is fitted to the joist.
15. **Weld plain steel only.** The rod first priced was zinc-plated. Plain-finish rod and nuts are specified for every welded part,
    with sellers and item numbers in `docs/supplies.md`. A moly EP grease is the thread lubricant; SAE 30 oil works with more effort.

## Repository map

| Path | Content |
|---|---|
| `osj/` | Python package: `data.py` (materials, pipe, threads, lumber), `designs.py` (the variants and Layer 1 evaluation), `checks.py` (closed-form formulas, lag screws), `stack.py` (OpenSeesPy stack model), `fea.py` (Gmsh + CalculiX), `cad.py` (CadQuery), `tall.py` (tall columns), `house.py` (load take-down, pads, spreaders, joist props), `supplies.py` (sellers and item numbers), `cutlist.py`, `cost.py`, `drawings.py` |
| `analysis/` | Numbered scripts `00` to `21`, one per step, Jupytext percent format |
| `osj/tools/`, `analysis/tools/`, `docs/tools/`, `results/tools/` | Checks for the shoring and repair tools; they use `osj` and nothing in `osj` uses them |
| `notebooks/` | Every script as a notebook (`tools/make_notebooks.py`); the laptop-size solid run is described in `notebooks/README.md` |
| `cad/step/` | STEP assemblies, with and without the pad and beam shown for context |
| `cad/img/` | Renders: outside view and half section |
| `results/tables/` | Every number as CSV or JSON |
| `results/figs/` | Every figure |
| `results/fea/` | CalculiX input decks (`.inp`), `.dat` and `.sta` output for each solid case |
| `docs/` | `mcilhenny.md`, `low_clearance.md`, `supplies.md`, `ranking.md`, `cost.md`, `optimization.md`, `tall_lifts.md`, `findings.md`, `methods.md`, `bibliography.md`, `portfolio/`, `design_sheets/`, `decision_table.md` |
| `docs/explorer/` | `index.html`: one browsable page with the selector, every portfolio page, the house loads, cost and ranking, low gaps and joists, tall lifts, supplies and the SolidWorks hand-off. Open it locally in any browser. |
| `tools/` | `doc_check.py` and `origin_check.py` (run before every commit), `make_notebooks.py`, and `build_site.py`, which turns the Markdown pages into the web site (`python tools/build_site.py`, output in `_site/`, not committed) |
| `osj/evidence.py`, `docs/evidence.md` | The engineering record: each consideration, its method and gaps, coverage per build, how the designs changed |
| `handoff/solidworks/` | `HANDOVER.md` (the runbook), part, assembly and study specs for the SolidWorks + Claude kit, checked with that kit's offline tools; a copy script; the kit tools still to build; a test matrix |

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
python analysis/15_low_clearance.py
python analysis/16_supplies.py
python analysis/12_portfolio.py
python analysis/13_site.py
python analysis/14_solidworks_handoff.py
python analysis/17_coring_cup.py
python analysis/18_cad_crosscheck.py
python analysis/19_site_kit.py
python analysis/20_solid_cases.py
python analysis/21_head_options.py
python analysis/tools/T01_fasteners.py
python analysis/tools/T02_sliding.py
python analysis/tools/T03_shores.py
python analysis/tools/T04_cribs.py
python analysis/22_guide.py
python analysis/23_evidence.py
python analysis/tools/T99_index.py
```

`10_optimize.py` reads the demand written by `09`; `11`, `12` and `15` read the tables of `01`, `02`, `03` and `09`; `16` reads `15`; run `06` again before `13`; `22` reads the tables of `08`, `19`, `21`, `T03` and `T04`.
`python analysis/03_solid_fea.py f6` runs one solid case alone (here the recessed-nut base plates); `OSJ_F2_KEYS=C1` limits the cap-plate case to one design, and `OSJ_STACK_KEYS=C1A` reruns the stack model for one design.

The plastic and contact cases (`f2e`, `f6e`, `f10`, `f11`) and the tall bonded model (`f5t`) are heavy; each case's header in `analysis/03_solid_fea.py` lists its options, and `docs/solid_cases.md` shows which mesh made each published figure.

Validation of each tool against a known answer is in `results/tables/validation_cross_solver.csv`.

## Sources

All sources, what was taken from each and how far each was verified: [`docs/bibliography.md`](docs/bibliography.md).

## License

BSD 3-Clause. Copyright (c) 2026, Tico Hannan. See `LICENSE`. The one exception is the folder
[`solidworks/`](solidworks/README.md): copies of the designs and re-runs of the analyses made with SOLIDWORKS on an
education seat, under CC BY-NC 4.0 (non-commercial). Which file is under which: [`LICENSING.md`](LICENSING.md).
