# D3-A: Threaded-rod jack as first built: 3" pipe, 1-1/4"-7 rod, 4 x 1/4 plates

Source: Everlast forum. Calculated, not tested. Units: inches and pounds.

**Verdict.** The builder called the first ones under-engineered, and the numbers agree: a bare top nut crushes pine at about 2.3 kip (10.2 kN), and the 1/4 in (6.3 mm) cap plate on a 3 in (76.2 mm) pipe is the weak steel part.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **2,324 lb (10.3 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 2,320 / **2,320** / 1,120 / 0 lb (4.98 / 0 kN) |
| Screw may be turned under | 3,567 lb (15.9 kN) |
| Height at full extension | 23.0 in (584 mm) |
| Weight | 16 lb (71 N) |
| Material cost each, batch of 4 / 10 / 16 | $91 / $61 / $63 (with surplus steel $55 / $49 / $48) |
| Ranking among the short jacks | 13 of 18: safety 5.1, usability 7.3, cost 5.2 |

## Where it is safe

- Inside a crib tower as a fine-adjustment screw under about 2 kip (8.90 kN), with a steel plate over the top nut.

## Where it is not

- Direct bearing of the top nut on wood.
- More than about 5 kip (22.2 kN) on the 1/4 in (6.3 mm) cap plate.

## Views

![D3-A outside and half section](../../cad/img/D3-A.png)

![D3-A four views](img/D3-A_views.png)

CAD: [`D3-A.step`](../../cad/step/D3-A.step) with pad and beam, [`D3-A_jack_only.step`](../../cad/step/D3-A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D3-A section](img/D3-A_section.png)

![D3-A flat parts](img/D3-A_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/4 x 4 | 4 (102) |  | 4 x 4 x 0.25 plate | 1.13 (0.513) |
| body pipe | 1 | 3" Sch 40 pipe | 12 (305) |  | 3" Sch 40 pipe, square ends | 7.58 (3.44) |
| cap plate | 1 | flat bar 1/4 x 4 | 4 (102) | 1 x 1.312 hole, centered | 4 x 4 x 0.25 plate | 1.13 (0.513) |
| jacking nut | 1 | heavy hex nut 1-1/4"-7 UNC | 0 (0) |  | 1-1/4"-7 UNC heavy hex nut | 0.76 (0.345) |
| jack screw | 1 | 1-1/4"-7 UNC rod | 13.5 (343) |  | 1-1/4"-7 UNC rod | 4.15 (1.88) |
| stop nut | 1 | hex nut 1-1/4"-7 UNC | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head nut | 1 | heavy hex nut 1-1/4"-7 UNC | 0 (0) |  | 1-1/4"-7 UNC nut welded flush with the screw end | 0.76 (0.345) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| cap plate to pipe, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.9 (99.1) |
| head nut to the screw end, all around | 3/16 in (4.8 mm) fillet | 3.9 (99.1) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in (33.3 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top.
5. **Head:** run the second nut flush with the top of the screw and weld it all around.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 3.00 in (76.2 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 4.0 in (102 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 16 to 23 in (584 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/4 x 4 | 1 x 7.66667 ft | 35.1 | listed | SSLP |
| 3" Sch 40 pipe | 1 x 10.5 ft | 155.59 | listed | SSLP |
| 1-1/4"-7 UNC rod | 5 x 3 ft | 231.95 | excerpt | ZORO |
| heavy hex nut 1-1/4"-7 UNC | 20 each | 89 | excerpt | ZORO |
| hex nut 1-1/4"-7 UNC | 10 each | 30 | estimate | typical; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 65.2 | estimate | see osj/cost.py |

Total $607 for 10, or $61 each; 16 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D3-A results](img/D3-A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| top: bearing on wood | 3,268 (14.5) | - | 2,324 (10.3) |
| threads: turning under load | 3,567 (15.9) | 1 | 3,567 (15.9) |
| cap plate: bending under the nut | 9,039 (40.2) | 1.67 | 5,413 (24.1) |
| base: bearing on wood block | 15,097 (67.2) | - | 9,888 (44.0) |
| screw: yield/buckling | 25,445 (113) | 1.67 | 15,236 (67.8) |
| cap plate: punching shear around the nut | 33,929 (151) | 1.5 | 22,619 (101) |
| weld: pipe to plates | 52,474 (233) | 2 | 26,237 (117) |
| body pipe: column, sway mode | 66,770 (297) | 1.67 | 39,982 (178) |
| body pipe: column, top held (K=1.0) | 71,440 (318) | 1.67 | 42,778 (190) |
| threads: stripping | 112,268 (499) | 2 | 56,134 (250) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) |

**Reading.** Top: bearing on wood sets the allowable at 2,324 lb (10.3 kN); the next limit is cap plate: bending under the nut at 5,413 lb (24.1 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 4.45 | - | 9.4 |
| 2,000 (8.90) | 3.65 | - | 7.9 |
| 3,000 (13.3) | 2.85 | - | 6.3 |
| 4,000 (17.8) | 2.63 | - | 5.4 |
| 6,000 (26.7) | 2.63 | - | 4.3 |
| 8,000 (35.6) | 2.3 | 0.61 | 3.2 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 2,320 | 2,320 | 2,320 | 1,120 | 620 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 2.9 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 2,320 lb (10.3 kN) standing alone, against 2,324 lb (10.3 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 5.9 | 4.2 | 2.5 | -1 |
| 6,000 | 3.7 | 2.1 | 0.3 | -3.2 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 2,324 (10.3) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 1,786 (7.94) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 2,324 (10.3) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 2,324 (10.3) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 1,786 lb (7.94 kN), not enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41.3 (56.0) | 27.6 (0.123) | yes |
| 0.15 | 3,000 (13.3) | 62 (84.1) | 41.3 (0.184) | yes |
| 0.15 | 6,000 (26.7) | 124 (168) | 82.7 (0.368) | yes |
| 0.3 | 2,000 (8.90) | 79.1 (107) | 52.7 (0.234) | yes |
| 0.3 | 3,000 (13.3) | 119 (161) | 79.1 (0.352) | yes |
| 0.3 | 6,000 (26.7) | 237 (321) | 158 (0.703) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 3,567 lb (15.9 kN). That is below the 4,560 lb (2,070 kg) of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Cap plate under the nut (CalculiX solid model, 10-node tetrahedra)

- von Mises stress in the plate: 3,257 psi (22.5 MPa) per kip; first yield at 11,050 lb (49.2 kN). This model fuses the nut to the plate.
- Hand yield-line value 9,040 lb (simply supported) to 18,080 lb (clamped); punching shear 33,930 lb (151 kN).

![cap plate](../../results/figs/L3_cap_D3-A.png)

**Reading.** The allowable used for the cap plate stays below first yield in the solid model, so the hand formula is on the safe side here.

## Against the McIlhenny house demands

- Braced allowable 2,324 lb (10.3 kN) against 6,080 lb (a pier with both neighbors unloaded): short of it.
- Free-standing allowable at 2 degrees 2,320 lb (10.3 kN) against 3,040 lb (one pier while lifting): short of it.
- Turning limit 3,567 lb (15.9 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- 12 in (305 mm) pipe, 8 in (203 mm) rod exposed
- welded top nut is the head

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_cap_plate.csv`: 1 row, up to 56,835 nodes |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- A 3/8 to 1/2 in (12.7 mm) cap plate, a wider base and a head plate (D3-B).
