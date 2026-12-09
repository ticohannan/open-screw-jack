# How the designs got here

Made by `analysis/24_story.py` from the decision table, the ranking and the evidence record. Calculated, not tested.

## From free plans to the builds on these pages

**1. The plans people already use.** The work began with screw-jack plans that are free to read: Everlast forum, Fine Homebuilding, Mother Earth News. Each was modelled as written, with every assumption the source leaves open listed on its design sheet ([decision table](decision_table.md)). Against the three demands of the [worked house](mcilhenny.md) (carry 6,080 lb (27.0 kN) plumb and braced, 3,040 lb (13.5 kN) standing free at 2 deg of lean, and turn the screw under 4,560 lb (20.3 kN)), the published pier jacks (D1-A, D1-B, D1-C, D1-D, D2-A, D2-B, D3-A, D3-B, D3-M, D4) meet 0 to 2 of the three; none meets all three. Braced, they carry 720 lb (3.20 kN) to 8,650 lb (38.5 kN); their screws can be turned under 270 lb (1.20 kN) to 3,570 lb (15.9 kN).

What goes wrong in them, in the order it showed up:

- **The screw is not for turning under load.** A structural bolt in a plain nut wears and galls; these jacks hold a load a bottle jack lifted, they do not lift it.
- **Thin plates.** A 1/4 in (6.3 mm) head or base plate yields in bending, or crushes the wood under a small bearing area, long before the pipe or the screw is used up.
- **Nothing stops the head moving sideways.** A swivel or a bare nut under the beam lets the jack rock; standing free it tips at a few degrees of lean.
- **Long screws.** Capacity falls quickly with the length of screw showing above the nut.

**2. First repairs.** The earlier proposals (M1, M1-F, M1-H, M2) kept the published layouts and fixed one weak point each: a wider, thicker base, a welded head plate along the beam, a guided Acme screw. They meet 2 to 2 of the three demands and cost more than the builds that followed, so they stay in the tables as the record of what was tried.

**3. A search, then the recommended builds.** With the limits known, the parts were chosen by a search over stock sizes ([optimization](optimization.md)): C1, C1A, S1 meet all three demands (3 of 3 at the least). C1 and C1A are the cost builds, S1 the strength build. The same parts were then rearranged for jobs a pier jack cannot do: X1 and X2 for a 5 in (127 mm) gap, J1 and J1-C for one joist, TC and TS for tall lifts, rocker and loose heads for sloping wood ([head options](head_options.md)).

![the three demands](../results/figs/STORY_demands.png)

Bars: allowable load at first yield from the hand checks. Dashed line: what the worked house needs. Colours: where the build stands.

| build | standing | from | plumb and braced | standing free at 2 deg | screw turned under load | demands met |
|---|---|---|---|---|---|---|
| [D1-A](portfolio/D1-A.md) | published plan, not recommended | Mother Earth News | 5,110 lb (22.7 kN) | 2,680 lb (11.9 kN) | 1,980 lb (8.81 kN) | 0 of 3 |
| [D1-C](portfolio/D1-C.md) | published plan, not recommended | Mother Earth News | 1,380 lb (6.14 kN) | 1,380 lb (6.14 kN) | 1,980 lb (8.81 kN) | 0 of 3 |
| [D2-B](portfolio/D2-B.md) | published plan, not recommended | Mother Earth News (editor's variant) | 5,300 lb (23.6 kN) | 1,450 lb (6.45 kN) | 1,980 lb (8.81 kN) | 0 of 3 |
| [D2-A](portfolio/D2-A.md) | published plan, not recommended | Mother Earth News | 5,300 lb (23.6 kN) | 1,620 lb (7.21 kN) | 1,980 lb (8.81 kN) | 0 of 3 |
| [D3-A](portfolio/D3-A.md) | published plan, not recommended | Everlast forum | 2,320 lb (10.3 kN) | 2,320 lb (10.3 kN) | 3,570 lb (15.9 kN) | 0 of 3 |
| [D3-M](portfolio/D3-M.md) | published plan, not recommended | Everlast forum | 830 lb (3.69 kN) | 830 lb (3.69 kN) | 1,110 lb (4.94 kN) | 0 of 3 |
| [D4](portfolio/D4.md) | published plan, not recommended | Fine Homebuilding | 720 lb (3.20 kN) | - | 270 lb (1.20 kN) | 0 of 3 |
| [D1-D](portfolio/D1-D.md) | published plan, not recommended | Mother Earth News | 8,650 lb (38.5 kN) | 1,830 lb (8.14 kN) | 1,980 lb (8.81 kN) | 1 of 3 |
| [D5](portfolio/D5.md) | commercial reference | Ellis SJ-4 class | 6,400 lb (28.5 kN) | 1,020 lb (4.54 kN) | 3,270 lb (14.5 kN) | 1 of 3 |
| [D1-B](portfolio/D1-B.md) | published plan, not recommended | Mother Earth News | 8,650 lb (38.5 kN) | 3,670 lb (16.3 kN) | 1,980 lb (8.81 kN) | 2 of 3 |
| [D3-B](portfolio/D3-B.md) | published plan, not recommended | Everlast forum | 8,650 lb (38.5 kN) | 4,630 lb (20.6 kN) | 3,570 lb (15.9 kN) | 2 of 3 |
| [M1](portfolio/M1.md) | earlier proposal, superseded | this study | 10,230 lb (45.5 kN) | 3,060 lb (13.6 kN) | 3,270 lb (14.5 kN) | 2 of 3 |
| [M1-F](portfolio/M1-F.md) | earlier proposal, superseded | this study | 10,630 lb (47.3 kN) | 5,090 lb (22.6 kN) | 3,270 lb (14.5 kN) | 2 of 3 |
| [M1-H](portfolio/M1-H.md) | earlier proposal, superseded | this study | 14,810 lb (65.9 kN) | 5,190 lb (23.1 kN) | 3,270 lb (14.5 kN) | 2 of 3 |
| [M2](portfolio/M2.md) | earlier proposal, superseded | this study | 8,650 lb (38.5 kN) | 3,800 lb (16.9 kN) | 1,980 lb (8.81 kN) | 2 of 3 |
| [C1](portfolio/C1.md) | recommended | this study (design search) | 8,800 lb (39.1 kN) | 3,600 lb (16.0 kN) | 6,230 lb (27.7 kN) | 3 of 3 |
| [C1A](portfolio/C1A.md) | recommended | this study (design search) | 9,200 lb (40.9 kN) | 4,830 lb (21.5 kN) | 6,550 lb (29.1 kN) | 3 of 3 |
| [S1](portfolio/S1.md) | recommended | this study (design search) | 15,330 lb (68.2 kN) | 8,250 lb (36.7 kN) | 9,400 lb (41.8 kN) | 3 of 3 |

## The load cases, in pictures

Each recommended build was taken through the same list of questions. The pictures show what each question is about; the links go to the method, its assumptions and what it leaves out.

![load cases](../results/figs/STORY_cases.png)

| case | what it asks | where the method and the results are |
|---|---|---|
| 1. Plumb and braced | load straight down the screw: bearing on wood, plates, threads, welds, the screw as a column | [decision table](decision_table.md), [design sheets](decision_table.md); [what was checked for each build](evidence.md) |
| 2. Standing free, leaning | the jack rocks on its base and its head; the lean it tips at falls as load rises | [findings](findings.md), [solid cases](solid_cases.md); [what was checked for each build](evidence.md) |
| 3. Head off the screw's line | a beam that bears off centre bends the screw where it leaves the nut | [solid cases](solid_cases.md); [what was checked for each build](evidence.md) |
| 4. Buckling | long screw or long body: the whole jack bows before the steel yields | [findings](findings.md), [tall lifts](tall_lifts.md); [what was checked for each build](evidence.md) |
| 5. Sloping beam | a welded head must follow the beam's slope by bending the screw; a loose or rocker head turns instead | [head options](head_options.md); [what was checked for each build](evidence.md) |
| 6. Pushed sideways | wind, a bumped beam, uneven lifting: sideways load at the head | [solid cases](solid_cases.md); [what was checked for each build](evidence.md) |
| 7. Plates in bending | cap plate over the pipe, base plate on its pad, head plate under the beam | [solid cases](solid_cases.md); [what was checked for each build](evidence.md) |
| 8. Screw turned under load | threads wear and gall, torque twists the screw; hold-only screws fail this one | [decision table](decision_table.md), [supplies: wrenches and lubricant](supplies.md); [what was checked for each build](evidence.md) |

## Tools that go with the jacks

| tool or fixture | page |
|---|---|
| Cribs, the seat under a jack on a crib, and the bearing plate under a post | [`tools/cribs.md`](tools/cribs.md) |
| Nails and lags of the shoring tools | [`tools/fasteners.md`](tools/fasteners.md) |
| Timber shores: one 4x4 post, and two 4x4s lapped and clamped | [`tools/shores.md`](tools/shores.md) |
| What holds by friction: wedges, post feet, a beam on its pier | [`tools/sliding.md`](tools/sliding.md) |
| Toe-jack carriage for a bottle jack | [`tools/toe_carriage.md`](tools/toe_carriage.md) |
| Pads, packers and cribs: sizes and cut lists | [`site_kit.md`](site_kit.md) |
| Welded, rocker and loose heads | [`head_options.md`](head_options.md) |
| Coring press for the hole under an X1 pad | [`coring_press.md`](coring_press.md) |
| Fabrication sheets, thread profiles and drill templates | [`fabrication.md`](fabrication.md) |
