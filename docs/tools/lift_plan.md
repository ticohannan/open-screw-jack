# Lift-sequence planner

Written by `analysis/tools/T08_lift_plan.py`. Planner: `osj/tools/liftplan.py`.

From a level survey of the piers under one beam line, the planner works out which jacks to turn, by how many turns, in what order, and when to stop for the day. It keeps three limits in every pass: the load on each jack, the beam's bending, and how far one pier may get ahead of its neighbor in one session (the bend the walls and finishes above can take without cracking). It never lowers a pier: everything is lifted to the highest reading, or to a level you give it.

## Taking the survey

1. Read the underside of the beam beside every pier with a water level or a laser level, all from one setup if you can, to the nearest 1/16 in (1.6 mm).
2. Write the readings in a file with two columns, `pier` and `elevation_in` (higher = higher), piers in order along the beam, as in `data/lift_survey_example.csv`.
3. Run `python analysis/tools/T08_lift_plan.py your_survey.csv --beam 4x6 --spacing 8` (beam size, pier spacing in feet; `--w` the line load in lb per foot, `--jack` the jack design for its thread). The plan is written to `results/tools/lift_plan_your_survey.csv`.

## How the plan is made

- Every pier gets a jack set tight beside it. A pass turns each jack that still has to rise by up to 0.25 in (6 mm), in whole quarter turns (0.03125 in a quarter turn on a 1"-8 screw), the lowest piers first.
- In one session no jack may get ahead of a neighbor by more than a set share of the spacing (the angular distortion). The planner starts at 1/500 [BJERRUM-1963]* and tries 1/750 down to 1/3000 until every pass keeps the jacks and the beam within limits. When no jack can move without breaking it, the session ends; rest overnight, check the level, then start the next session from the new shape.
- Each pass is solved as a continuous beam on the jacks with their moves imposed and the line load on it: the load on each jack must stay under 4,560 lb (20.3 kN) (the leading jack's load of the worked house), and the beam's largest bending stress under the larger of its allowable for a lift that lasts days (load duration factor 1.25 [NDS-CD]) and 1.1 times its stress before the lift (a beam already over its allowable must not be made much worse).
- The beam's stress from the moves is counted from the start of each session, taking the old timber to relax into its new shape during the rest; the table also shows it with no relaxation.

## Example

The survey in `data/lift_survey_example.csv`: 9 piers at 8 ft under a 4x6 beam, 1.5 in low in the middle. Line load 380 lb/ft (the worked house's lifting load). Result: **10 passes in 4 sessions**, distortion per session 1/500.

![lift plan](../../results/figs/T08_lift_plan.png)

Turns of each jack in each pass (a quarter turn is 0.25):

| pass | session | pier 1 | pier 2 | pier 3 | pier 4 | pier 5 | pier 6 | pier 7 | pier 8 | pier 9 | largest jack load | beam stress, psi (no relaxation) | within limits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 |  | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |  | 3,500 lb (15.6 kN) | 1,874 (1,874) | yes |
| 2 | 1 |  |  | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |  |  | 3,410 lb (15.2 kN) | 1,714 (1,714) | yes |
| 3 | 1 |  |  |  | 1.5 | 1.5 | 1.5 |  |  |  | 3,458 lb (15.4 kN) | 1,757 (1,757) | yes |
| 4 | 1 |  |  |  |  | 1.5 |  |  |  |  | 3,442 lb (15.3 kN) | 1,743 (1,743) | yes |
| 5 | 2 |  | 0.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 0.1 |  | 3,405 lb (15.1 kN) | 1,683 (1,678) | yes |
| 6 | 2 |  |  | 0.5 | 1.5 | 1.5 | 1.5 |  |  |  | 3,415 lb (15.2 kN) | 1,659 (1,654) | yes |
| 7 | 2 |  |  |  | 0.5 | 1.5 |  |  |  |  | 3,411 lb (15.2 kN) | 1,663 (1,852) | yes |
| 8 | 3 |  |  | 1 | 1.5 | 1.5 | 1.5 | 0.3 |  |  | 3,467 lb (15.4 kN) | 1,750 (1,811) | yes |
| 9 | 3 |  |  |  | 0.5 |  | 0.25 |  |  |  | 3,479 lb (15.5 kN) | 1,760 (1,702) | yes |
| 10 | 4 |  |  |  |  |  | 0.75 |  |  |  | 3,477 lb (15.5 kN) | 1,775 (1,672) | yes |

The beam's stress before the lift is 1,748 psi against an allowable of 1,250 psi for a lift that lasts days: this beam is already over its allowable at the lifting load, so the plan only keeps it from getting worse; add a pier or a post at mid-span before a big lift.

## Use steps

1. Survey (above) and run the planner. Read the plan's last column: every pass must say yes.
2. Set a jack tight beside every pier on its pad (the pad for your soil: [`soil.md`](../soil.md)); mark a flat of each screw so quarter turns can be counted.
3. One pass at a time: turn each jack the turns the plan gives it, in the order of the row, then check that no jack has gone slack (a slack jack means its neighbors took its load).
4. At the end of a session, read the level at every pier and compare with the plan's elevations; re-run the planner from the new readings if any pier is off by more than 1/8 in (3 mm).
5. Rest overnight between sessions. Look for new cracks in plaster and trim before the next session; a crack that opens is a reason to stop and halve the steps.

## Checks

- The loads on the jacks add up to the line load on the beam in every pass (10 passes, largest difference 2.1e-10 lb).
- Raising every jack the same amount changes no load and no stress (asserted).
- One end of a two-span beam raised alone: the planner's extra load on that end is 1.000 of the closed form 3 E I d / (2 L^3) (three-moment equation).

## Limits

- One beam line at a time; the joists and the beam lines beside it are not modeled, so a lift that racks the floor across lines is not caught.
- The angular distortion limit and the load duration factor are recalled values (marked *). The beam is taken at its nominal dressed size and grade; old, notched or rotted beams are weaker.
- The plan assumes the jacks stand still: on soft ground each jack's pad settles a little under its load ([`soil.md`](../soil.md)); re-survey after each session.
