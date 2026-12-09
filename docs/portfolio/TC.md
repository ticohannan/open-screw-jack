# TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Lowest-cost tall build: a treated 4x4 post standing on a 1 in (25.4 mm) screw foot, with a steel cap lagged to the member above. It is a column that buckles about its 3-1/2 in (88.9 mm) dimension, so its load falls quickly with height, and it must be held at both ends.

|  |  |
|---|---|
| Allowable, held at both ends, at 8 ft (2.44 m) | **2,751 lb (12.2 kN)** (column: buckling with bow, eccentricity and the soft screw) |
| Allowable at 7 / 8 / 9 ft (2.74 m) | 3,212 / 2,751 / 2,364 lb (14.3 / 12.2 / 10.5 kN) |
| Screw may be turned under | 6,230 lb (27.7 kN) |
| Height at full extension | 96.0 in (2,438 mm) (builds from about 5 to 9 ft (2.74 m)) |
| Weight | 47 lb (209 N) |
| Material cost each, batch of 4 / 10 / 16 | $128 / $96 / $88 (with surplus steel $79 / $72 / $70) |

## Where it is safe

- Lifting or holding a wall top plate, rafter plate or ceiling beam at 7 to 9 ft (2.74 m), to about 3.2 kip (14.2 kN) at 7 ft (2.13 m) and 2.4 kip (10.7 kN) at 9 ft (2.74 m), lagged at both ends and braced in two directions.
- One post every 4 to 6 ft (1.83 m) under the McIlhenny eave plate.

## Where it is not

- Standing free at any load.
- A post with more than about 3/8 in (9.5 mm) of bow at 8 ft (2.44 m), or with a large knot near mid-height.
- Leaving a loaded timber shore for weeks: timber creeps.

## Views

![TC outside and half section](../../cad/img/TC.png)

![TC four views](img/TC_views.png)

CAD: [`TC.step`](../../cad/step/TC.step) with pad and beam, [`TC_jack_only.step`](../../cad/step/TC_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![TC section](img/TC_section.png)

![TC flat parts](img/TC_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 6 | 6 (152) | 4 x 7/16 holes, 0.75 in (19 mm) from each edge | 6 x 6 x 0.375 plate | 3.83 (1.74) |
| jack screw | 1 | 1"-8 UNC rod | 12 (305) |  | 1"-8 UNC rod, welded to the base plate | 2.36 (1.07) |
| jacking nut | 1 | coupling nut 1"-8 UNC | 0 (0) |  | 1"-8 UNC coupling nut, 2.75 long, carries the socket | 0.9 (0.408) |
| socket plate | 1 | flat bar 3/8 x 4 | 4.5 (114) | 1 x 1.125 hole | 3/8 plate under the socket, clearance hole | 2.15 (0.975) |
| post socket | 4 | flat bar 1/4 x 4 | 6 (152) |  | socket box: four 1/4 x 4 flats, 6 long, welded square around the post | 6.81 (3.09) |
| top cap plate | 1 | flat bar 3/8 x 4 | 8 (203) | 2 x 7/16 holes on the long center line, 3/4 in (19 mm) from each end | 4 x 8 x 3/8 plate on top of the post, long side along the beam | 3.4 (1.54) |
| top cap straps | 4 | flat bar 1/4 x 4 | 4 (102) | 1 x 5/16 hole each (screw into the post) | four 1/4 x 4 flats, 4 long, welded square under the cap plate around the post | 4.54 (2.06) |
| post | 1 | 4x4 treated Southern Pine | 89.2 (2,266) |  | 3.5 x 3.5 post, 1.125 hole 9 deep in the lower end | 22.2 (10.1) |
| lag screws | 6 | lag 3/8 x 4 | 0 (0) |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.72 (0.327) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| screw to base plate, all around | 1/4 in (6.3 mm) fillet | 3.1 (78.7) |
| socket box corners and box to socket plate | 3/16 in (4.8 mm) fillet | 40 (1,016) |
| top cap straps: corners and straps to cap plate | 3/16 in (4.8 mm) fillet | 32 (813) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): four 7/16 in (11.1 mm) holes in the base plate, 3/4 in (19 mm) in from each edge; two 7/16 in (11.1 mm) holes in the head or cap plate on its long center line, 3/4 in (19 mm) from each end; a 1-1/8 in (28.6 mm) hole 9 in (229 mm) deep in the center of the post's lower end (so the screw can be run right down), and the same hole through the socket plate.
3. **Foot:** stand the screw on the center of the base plate, check it is square both ways and weld all around.
4. **Socket:** weld four 1/4 x 4 flats into a box 3-5/8 in square inside, weld the box to the socket plate, and set it on the jacking nut over the screw.
5. **Top cap:** weld four 1/4 x 4 x 4 flats into the same size box under the 4 x 8 cap plate; fix it to the post top with one screw through each strap.
6. **Post:** cut the post to length (overall height less the foot), square both ends, and stand it in the socket over the screw.
7. **Welds:** E7018 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 6 | 1 x 10 ft | 111.22 | listed | SSLP |
| 1"-8 UNC rod | 5 x 3 ft | 164.95 | excerpt | BOLTDEPOT |
| flat bar 3/8 x 4 | 3 x 4 ft | 125.25 | listed | SSLP |
| flat bar 1/4 x 4 | 9 x 4 ft | 171.00 | listed | SSLP |
| 4x4 treated Southern Pine | 10 x 8 ft | 107.80 | excerpt | HD |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | ZORO-CN |
| lag 3/8 x 4 | 60 each | 65.4 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 104.40 | estimate | see osj/cost.py |

Total $964 for 10, or $96 each; 11 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![TC results](img/TC_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| column: with bow, off-center load and the soft screw | 17,812 (79.2) | - | 2,751 (12.2) |
| top: bearing on wood | 7,744 (34.4) | - | 5,134 (22.8) |
| threads: turning under load | 6,230 (27.7) | 1 | 6,230 (27.7) |
| base: bearing on wood block | 14,578 (64.8) | - | 9,411 (41.9) |
| screw: yield/buckling | 17,112 (76.1) | 1.67 | 10,247 (45.6) |
| threads: stripping | 194,976 (867) | 2 | 97,488 (434) |

**Reading.** Column: buckling with bow, eccentricity and the soft screw sets the allowable at 2,751 lb (12.2 kN); the next limit is top: bearing on wood at 5,134 lb (22.8 kN). Buckling gives little warning: watch the bow.

### 2. Standing free (closed-form rocking estimate only)

| height, ft (m) | tips at, deg, 1,000 lb (4.45 kN) loose | lagged | 2,000 lb (8.90 kN) loose | 2,000 lb (8.90 kN) lagged |
|---|---|---|---|---|
| 7 (2.13) | 2.3 | 6.1 | 2 | 3.2 |
| 8 (2.44) | 2 | 5.3 | 1.8 | 2.8 |
| 9 (2.74) | 1.8 | 4.7 | 1.6 | 2.5 |

**Reading.** One degree is about 1-5/8 in (41.3 mm) of lean in 8 ft (2.44 m). A tall jack that is not held at the top tips within a degree or two of that, so it is never rated to stand free. Lagging the plates raises the tipping lean at light load; it does not replace braces.

### 3. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 31.9 (43.3) | 21.3 (0.0947) | yes |
| 0.15 | 3,000 (13.3) | 47.9 (64.9) | 31.9 (0.142) | yes |
| 0.15 | 6,000 (26.7) | 95.8 (130) | 63.9 (0.284) | yes |
| 0.3 | 2,000 (8.90) | 60.8 (82.4) | 40.5 (0.180) | yes |
| 0.3 | 3,000 (13.3) | 91.1 (124) | 60.8 (0.270) | yes |
| 0.3 | 6,000 (26.7) | 182 (247) | 122 (0.543) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,230 lb (27.7 kN). That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb (1.71 kN) sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb (13.5 kN) jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 11,943 in-lb (1,350 N-m) at the base and 2,618 in-lb (296 N-m) at the head to the tipping resistance under 3,040 lb (13.5 kN).

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

### 4. Column with bow, off-center load and the soft screw (AISC 360 H1 for pipe, NDS 15.4 for the post)

| height, ft (m) | allowable, lb (kN) | governed by | elastic buckling load, lb (kN) | bow at allowable, in (mm) | bow at 1,500 lb (6.67 kN), in (mm) | bow at 1,500 lb (6.67 kN) left on (creep 1.5), in (mm) |
|---|---|---|---|---|---|---|
| 7 (2.13) | 3,212 (14.3) | column: buckling with bow, eccentricity and the soft screw | 22,517 (100) | 0.53 (13.5) | 0.43 (10.9) | 0.47 (11.9) |
| 8 (2.44) | 2,751 (12.2) | column: buckling with bow, eccentricity and the soft screw | 17,812 (79.2) | 0.61 (15.5) | 0.5 (12.7) | 0.56 (14.2) |
| 9 (2.74) | 2,364 (10.5) | column: buckling with bow, eccentricity and the soft screw | 14,324 (63.7) | 0.68 (17.3) | 0.59 (15) | 0.67 (17) |

**Reading.** The column, not the screw or the bearing, sets the load at these heights. Initial bow is taken as length/240 and the treated post is taken as wet. A bow that keeps growing as load goes on is the warning to stop.

## Against the McIlhenny house demands

- Eave top-plate lift, a post every 4 ft (1.22 m), roof and ceiling only: 660 lb (2.94 kN) per post. Allowable 2,751 lb (12.2 kN) at 8 ft (2.44 m): meets it.
- A post every 8 ft (2.44 m), leading, with the wall hanging from the plate: 3,120 lb (13.9 kN) per post: short of it.

## Assumed

- No.2 Southern Pine 4x4, pressure treated (wet-service values used)
- 1 in-8 coupling nut 2-3/4 in (69.8 mm) long

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| Head plate bending under the beam | does not apply to this build |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [A beam whose underside is not level](../evidence.md#slope) | hand: `results/tables/tall_slope.csv`: 1 row<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/cost_tall.csv`: 3 rows<br>model: `results/tables/cost_tall.csv`: 3 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/TC/`](../../solidworks/parts/TC/) |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- A 4x6 braced at mid-height in its weak direction, or TS, for more load.
- Buying the screw foot (an Ellis-type 4x4 jack) costs about the same as building it.
