# C1A: Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts

Source: this study (design search). Calculated, not tested. Units: inches and pounds.

**Verdict.** C1 with its 1 in (25.4 mm) all-thread and coupling nut swapped for a 1-1/4 in (31.8 mm) Acme screw in two stacked heavy hex nuts. Same pipe, plates and head. It costs a little less than C1 at Zoro's 12-pack nut price and stands a third more sideways load, so it is now the first cost pick. Calculated, not tested.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **9,197 lb (40.9 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 5,420 / **4,830** / 4,130 / 2,770 lb (18.4 / 12.3 kN) |
| Screw may be turned under | 6,548 lb (29.1 kN) |
| Height at full extension | 18.6 in (472 mm) |
| Weight | 15 lb (67 N) |
| Material cost each, batch of 4 / 10 / 16 | $79 / $56 / $50 (with surplus steel $47 / $40 / $38) |
| Ranking among the short jacks | 1 of 18: safety 9.6, usability 7.4, cost 5.7 |

## Where it is safe

- Lifting and holding the McIlhenny piers (about 3 kip (13.3 kN) each, up to 6 kip (26.7 kN) when leading) with the house braced or cribbed.
- Free-standing to about 4.8 kip (21.4 kN) at 2 degrees of lean.

## Where it is not

- A single 2x joist on edge above about 3.9 kip (17.3 kN): use a spreader.
- B7 alloy Acme rod: it needs preheat to weld the stop nut. Buy plain low-carbon rod.
- More than 3 in (76.2 mm) of screw exposed.

## Views

![C1A outside and half section](../../cad/img/C1A.png)

![C1A four views](img/C1A_views.png)

CAD: [`C1A.step`](../../cad/step/C1A.step) with pad and beam, [`C1A_jack_only.step`](../../cad/step/C1A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![C1A section](img/C1A_section.png)

![C1A flat parts](img/C1A_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 4 | 4 (102) |  | 4 x 4 x 0.375 plate | 1.7 (0.771) |
| body pipe | 1 | 2" Sch 40 pipe | 12 (305) |  | 2" Sch 40 pipe, square ends | 3.66 (1.66) |
| cap plate | 1 | flat bar 3/8 x 4 | 4 (102) | 1 x 1.312 hole, centered | 4 x 4 x 0.375 plate | 1.7 (0.771) |
| jacking nut | 2 | heavy hex nut 1-1/4"-5 Acme | 0 (0) |  | two 1-1/4"-5 Acme heavy hex nuts, tack-welded together on the screw | 1.52 (0.689) |
| jack screw | 1 | 1-1/4"-5 Acme rod | 9.88 (251) |  | 1-1/4"-5 Acme rod | 3.04 (1.38) |
| stop nut | 1 | stop collar | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head plate | 1 | flat bar 3/8 x 4 | 6 (152) | 2 x 7/16 holes on the long center line, 3/4 in (19 mm) from each end | 4 x 6 x 0.375 head plate | 2.55 (1.16) |
| lag screws | 2 | lag 3/8 x 4 | 0 (0) |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.24 (0.109) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| cap plate to pipe, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.9 (99.1) |
| two jacking nuts to each other, 3 tacks | 1/8 in (3.2 mm) fillet | 1.5 (38.1) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.9 (99.1) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in (33.3 mm) hole in the center of the cap plate; two 7/16 in (11.1 mm) holes in the head or cap plate on its long center line, 3/4 in (19 mm) from each end.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top (two nuts run together and tack-welded to each other in three places).
5. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E7018 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 3.62 in (91.9 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 4.6 in (117 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 17 to 19 in (483 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| 1-1/4"-5 Acme rod | 8.2 ft cut to length | 154.96 | listed | ROTON |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.6 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 20 each | 21.8 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 66.9 | estimate | see osj/cost.py |

Total $559 for 10, or $56 each; 13 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![C1A results](img/C1A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 6,548 (29.1) | 1 | 6,548 (29.1) |
| top: bearing on wood | 14,120 (62.8) | - | 9,197 (40.9) |
| head plate: first yield in bending | 9,349 (41.6) | 1 | 9,349 (41.6) |
| base: bearing on wood block | 15,097 (67.2) | - | 9,888 (44.0) |
| screw: yield/buckling | 25,478 (113) | 1.67 | 15,257 (67.9) |
| weld: pipe to plates | 34,120 (152) | 2 | 17,060 (75.9) |
| body pipe: column, sway mode | 31,009 (138) | 1.67 | 18,568 (82.6) |
| body pipe: column, top held (K=1.0) | 34,162 (152) | 1.67 | 20,456 (91.0) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) |
| threads: stripping | 180,513 (803) | 2 | 90,257 (401) |

**Reading.** Top: bearing on wood sets the allowable at 9,197 lb (40.9 kN); the next limit is head plate: first yield in bending at 9,349 lb (41.6 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 8.03 | - | 15.9 |
| 2,000 (8.90) | 7.65 | - | 14.6 |
| 3,000 (13.3) | 7.28 | 0.82 | 13.2 |
| 4,000 (17.8) | 6.9 | 0.61 | 11.8 |
| 6,000 (26.7) | 5.84 | 0.51 | 9.1 |
| 8,000 (35.6) | 4.22 | 0.41 | 6.5 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 5,710 | 5,420 | 4,830 | 4,130 | 3,370 | 2,770 | 960 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 7.3 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 4,830 lb (21.5 kN) standing alone, against 9,197 lb (40.9 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 13.1 | 12.3 | 10.7 | 7.3 |
| 6,000 | 9 | 8.2 | 6.6 | 3.2 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 9,197 (40.9) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 3,942 (17.5) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 7,883 (35.1) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 9,197 (40.9) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 3,942 lb (17.5 kN), enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41 (55.6) | 27.4 (0.122) | yes |
| 0.15 | 3,000 (13.3) | 61.5 (83.4) | 41 (0.182) | yes |
| 0.15 | 6,000 (26.7) | 123 (167) | 82.1 (0.365) | yes |
| 0.3 | 2,000 (8.90) | 77 (104) | 51.3 (0.228) | yes |
| 0.3 | 3,000 (13.3) | 116 (157) | 77 (0.343) | yes |
| 0.3 | 6,000 (26.7) | 231 (313) | 154 (0.685) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,548 lb (29.1 kN). That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 115.2 kip (512 kN), beam model 118.7 kip (528 kN) (ratio 0.97). The screw alone yields at 28.2 kip (125 kN).

![buckling mode](../../results/figs/L3_buckle_C1A.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb (1.71 kN) sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb (13.5 kN) jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 0 in-lb (0 N-m) at the base and 5,212 in-lb (589 N-m) at the head to the tipping resistance under 3,040 lb (13.5 kN).

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

## Against the McIlhenny house demands

- Braced allowable 9,197 lb (40.9 kN) against 6,080 lb (a pier with both neighbors unloaded): meets it.
- Free-standing allowable at 2 degrees 4,830 lb (21.5 kN) against 3,040 lb (one pier while lifting): meets it.
- Turning limit 6,548 lb (29.1 kN) against 4,560 lb (leading the lift): meets it.

## Assumed

- two 1-1/4 in-5 Acme heavy hex nuts, 2 in (50.8 mm) across flats, 1-1/4 in (31.8 mm) thick each, plain Grade 5 (Zoro G222604021, sold in 12s)
- low-carbon Acme rod at 36 ksi (248 MPa) yield; not B7 alloy rod, which needs preheat to weld

## Notes

- same plates, pipe and head as C1; the 2 in (50.8 mm) nuts bear on the cap plate just inside the pipe wall

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 4 rows, finest mesh 0.0625 in (1.6 mm), up to 461,220 nodes |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_cap_collapse_seat.csv`: 2 rows, finest mesh 0.085 in (2.2 mm), up to 123,225 nodes, all ran to the end |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row<br>solid FE: `results/tables/fea_rocking.csv`: 12 rows, finest mesh 0.2 in (5.1 mm), up to 110,885 nodes, 0 of 12 ran to the end of the load step |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 35 rows, finest mesh 0.1 in (2.5 mm), up to 186,776 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 36,385 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/C1A/`](../../solidworks/parts/C1A/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_c1a_fused_buckling`, `osj_c1a_head_plate`); results in [`solidworks/comparison/`](../../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- The strength build (S1) where a jack may have to stand alone under a heavy pier.
- C1 if the 12-pack of nuts is out of stock and the only single nut is the maker's ($20).
