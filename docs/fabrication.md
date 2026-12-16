# Fabrication sheets, thread profiles and drill templates

Made by `analysis/25_fabrication.py` from the build definitions (`osj/fab.py`). One PDF per recommended build, in US Letter and in A4. Calculated designs, not load-tested: read the notice on the [guide](guide.md) first.

Each PDF holds, in this order:

1. **General arrangement:** a section through the center line with numbered parts and numbered welds, the parts list (what each piece is, its cut length, its holes) and the weld schedule (joint, fillet leg, length).
2. **Plates, cut and drill:** every plate in plan with its holes lettered and a table giving each hole's distance from the left and bottom edges, its diameter and how to make it.
3. **Assembly order:** the build steps, in the order they are done, with the wrenches the build needs.
4. **Screw thread:** the real profile of the build's thread, enlarged, with its dimensions and how the calculations and models treat it.
5. **Drill templates, full size:** one page per plate that has holes or a circle to scribe. Print at 100 %, check the two scale bars with a ruler, cut on the outline, tape it to the plate, center-punch the crosses.

| build | what it is | US Letter | A4 | pages | plates with a full-size template |
|---|---|---|---|---|---|
| [C1](portfolio/C1.md) | Cost build: 2" pipe, 1"-8 all-thread, coupling nut, 4 x 3/8 plates, 4 x 6 head | [PDF](fab/C1_letter.pdf) | [PDF](fab/C1_a4.pdf) | 7 | base plate, cap plate, head plate |
| [C1A](portfolio/C1A.md) | Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts | [PDF](fab/C1A_letter.pdf) | [PDF](fab/C1A_a4.pdf) | 7 | base plate, cap plate, head plate |
| [S1](portfolio/S1.md) | Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head | [PDF](fab/S1_letter.pdf) | [PDF](fab/S1_a4.pdf) | 8 | base plate, cap plate, head plate |
| [X1](portfolio/X1.md) | Low-clearance cost build: 1"-8 all-thread in a coupling nut recessed through a 4 x 3/8 base, loose 4 x 6 head | [PDF](fab/X1_letter.pdf) | [PDF](fab/X1_a4.pdf) | 6 | base plate, head plate |
| [X2](portfolio/X2.md) | Low-clearance strength build: 1-1/2"-4 Acme in two nuts recessed through a 6 x 1/2 base, loose 4 x 8 x 3/4 head | [PDF](fab/X2_letter.pdf) | [PDF](fab/X2_a4.pdf) | 7 | base plate, head plate |
| [J1](portfolio/J1.md) | Joist jack, sized to the joist: 1-1/4" pipe, 3/4"-10 all-thread, coupling nut, channel head for one 2x, lag hole each side | [PDF](fab/J1_letter.pdf) | [PDF](fab/J1_a4.pdf) | 7 | base plate, cap plate, saddle lug (2 off) |
| [J1-C](portfolio/J1-C.md) | Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side | [PDF](fab/J1-C_letter.pdf) | [PDF](fab/J1-C_a4.pdf) | 7 | base plate, cap plate, saddle lug (2 off) |
| [J1L](head_options.md) | Joist jack, sized to the joist: 1-1/4" pipe, 3/4"-10 all-thread, coupling nut, loose channel head for one 2x, lag hole each side | [PDF](fab/J1L_letter.pdf) | [PDF](fab/J1L_a4.pdf) | 8 | base plate, cap plate, head plate, saddle lug (2 off) |
| [J1-CL](head_options.md) | Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, loose channel head for one 2x, lag hole each side | [PDF](fab/J1-CL_letter.pdf) | [PDF](fab/J1-CL_a4.pdf) | 8 | base plate, cap plate, head plate, saddle lug (2 off) |
| [C1R](head_options.md) | Cost build: 2" pipe, 1"-8 all-thread, coupling nut, 4 x 3/8 plates, 4 x 6 head, with a rocker head | [PDF](fab/C1R_letter.pdf) | [PDF](fab/C1R_a4.pdf) | 7 | base plate, cap plate, top plate |
| [C1AR](head_options.md) | Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts, with a rocker head | [PDF](fab/C1AR_letter.pdf) | [PDF](fab/C1AR_a4.pdf) | 7 | base plate, cap plate, top plate |
| [S1R](head_options.md) | Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head, with a rocker head | [PDF](fab/S1R_letter.pdf) | [PDF](fab/S1R_a4.pdf) | 8 | base plate, cap plate, top plate |
| [TC](portfolio/TC.md) | Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap | [PDF](fab/TC_letter.pdf) | [PDF](fab/TC_a4.pdf) | 9 | base plate, socket plate, top cap plate, top cap strap (4 off) |
| [TS](portfolio/TS.md) | Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base | [PDF](fab/TS_letter.pdf) | [PDF](fab/TS_a4.pdf) | 9 | base plate, cap plate, head plate |

A plate too wide for the paper is split into two half templates with a match line.
Text on the sheets sits in tables and numbered balloons, so labels cannot run over each other or over the drawing; each sheet was rendered and read for that before it was published.

CAD files of the same builds (STEP) are in [`cad/step/`](../cad/step/); SolidWorks files are under [`solidworks/`](../solidworks/README.md) with their own license.

## Threads in use

![thread profiles](../results/figs/FAB_threads.png)

| thread | standard | threads per inch | pitch | major diameter | pitch diameter | root diameter | thread depth | included angle | flat at crest | flat at root | root area | builds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1"-8 UNC | Unified (ASME B1.1) | 8 | 0.1250 in (3.2 mm) | 1.0000 in (25.4 mm) | 0.9188 in (23.3 mm) | 0.8466 in (21.5 mm) | 0.0767 in (1.9 mm) | 60 deg | 0.0156 in (0.4 mm) | 0.0208 in (0.5 mm) | 0.5630 in2 | C1, X1, J1-C, J1-CL, C1R, TC |
| 1-1/4"-5 Acme | General Purpose Acme (ASME B1.5) | 5 | 0.2000 in (5.1 mm) | 1.2500 in (31.8 mm) | 1.1500 in (29.2 mm) | 0.9990 in (25.4 mm) | 0.1255 in (3.2 mm) | 29 deg | 0.0741 in (1.9 mm) | 0.0609 in (1.5 mm) | 0.7838 in2 | C1A, C1AR, TS |
| 1-1/2"-4 Acme | General Purpose Acme (ASME B1.5) | 4 | 0.2500 in (6.3 mm) | 1.5000 in (38.1 mm) | 1.3750 in (34.9 mm) | 1.1960 in (30.4 mm) | 0.1520 in (3.9 mm) | 29 deg | 0.0927 in (2.4 mm) | 0.0787 in (2 mm) | 1.1234 in2 | S1, X2, S1R |
| 3/4"-10 UNC | Unified (ASME B1.1) | 10 | 0.1000 in (2.5 mm) | 0.7500 in (19 mm) | 0.6850 in (17.4 mm) | 0.6273 in (15.9 mm) | 0.0613 in (1.6 mm) | 60 deg | 0.0125 in (0.3 mm) | 0.0167 in (0.4 mm) | 0.3091 in2 | J1, J1L |

Method: the basic profile of each standard (`osj.data.Thread`, `fab.thread_profile`); standards as cited in [`bibliography.md`](bibliography.md). A bought rod or nut is made slightly inside these dimensions. The hand checks take the root area and the thread shear and bearing areas from this profile. The solid models carry the screw as a plain cylinder of the root diameter bonded to its nut, with no helix, so they do not give stress at the thread roots. The SolidWorks models show a cosmetic thread where the kit's thread table has the size and a plain cylinder otherwise ([`solidworks/README.md`](../solidworks/README.md)).

## Wrenches

The wrench each build needs is on its assembly-order sheet; the full list is under [Wrenches on the supplies page](supplies.md#wrenches).

## Not on these sheets yet

- Toe-jack carriage: sheets [TJ4 Letter](fab/TJ4_letter.pdf), [TJ4 A4](fab/TJ4_a4.pdf), [TJ12 Letter](fab/TJ12_letter.pdf), [TJ12 A4](fab/TJ12_a4.pdf), written with its page ([`tools/toe_carriage.md`](tools/toe_carriage.md)). Welded shore saddles: [three bolts Letter](fab/SJ-saddle_letter.pdf), [A4](fab/SJ-saddle_a4.pdf), [four bolts Letter](fab/SJ-saddle4_letter.pdf), [A4](fab/SJ-saddle4_a4.pdf), written with theirs ([`tools/shores.md`](tools/shores.md)); the drilled straps are the template for the post. The wood tools (cribs, rakers, needles, pads) have cut lists and drawings on their pages and no print sheet.
- Wood tools (pads, packers, cribs, shores) and the coring press: cut lists and steps are on their own pages ([`site_kit.md`](site_kit.md), [`tools/`](tools/README.md), [`coring_press.md`](coring_press.md)); no PDF sheet.
- Tolerances beyond those in the build steps (pipe ends square within 1/16 in (1.6 mm), head square to the screw within 1/16 in (1.6 mm) across the plate).
