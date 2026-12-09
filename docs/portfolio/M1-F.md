# M1-F: Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Proposed build with a fixed 5 x 5 x 1/2 head plate. About 10.6 kip (47.2 kN) plumb, and about 5.1 kip (22.7 kN) free-standing at 2 degrees of lean.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **10,629 lb (47.3 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 6,440 / **5,090** / 3,930 / 2,580 lb (17.5 / 11.5 kN) |
| Screw may be turned under | 3,274 lb (14.6 kN) |
| Height at full extension | 19.8 in (503 mm) |
| Weight | 25 lb (111 N) |
| Material cost each, batch of 4 / 10 / 16 | $198 / $94 / $83 (with surplus steel $59 / $48 / $47) |
| Ranking among the short jacks | 7 of 18: safety 9.9, usability 6.2, cost 2.0 |

## Where it is safe

- General holding to about 10 kip (44.5 kN) plumb.
- Free-standing holds to about 5 kip (22.2 kN) with up to 2 degrees of lean.

## Where it is not

- Leaving it racked: the screw starts to yield near half a degree of racking at 5 kip (22.2 kN), so re-plumb rather than force it.

## Views

![M1-F outside and half section](../../cad/img/M1-F.png)

![M1-F four views](img/M1-F_views.png)

CAD: [`M1-F.step`](../../cad/step/M1-F.step) with pad and beam, [`M1-F_jack_only.step`](../../cad/step/M1-F_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![M1-F section](img/M1-F_section.png)

![M1-F flat parts](img/M1-F_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 6 | 6 (152) |  | 6 x 6 x 0.5 plate | 5.1 (2.31) |
| body pipe | 1 | 3" Sch 40 pipe | 12 (305) |  | 3" Sch 40 pipe, square ends | 7.58 (3.44) |
| cap plate | 1 | flat bar 1/2 x 4.5 | 4.5 (114) | 1 x 1.312 hole, centered | 4.5 x 4.5 x 0.5 plate | 2.87 (1.30) |
| guide sleeve | 1 | 1-1/4" Sch 80 pipe | 5 (127) |  | 1-1/4" Sch 80 pipe (ID 1.278) | 1.25 (0.567) |
| jacking nut | 1 | heavy hex nut 1-1/4"-5 Acme | 0 (0) |  | 1-1/4"-5 Acme heavy hex nut | 0.76 (0.345) |
| jack screw | 1 | 1-1/4"-5 Acme rod | 12.8 (325) |  | 1-1/4"-5 Acme rod | 3.92 (1.78) |
| stop nut | 1 | stop collar | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head plate | 1 | flat bar 1/2 x 5 | 5 (127) |  | 5 x 5 x 0.5 head plate | 3.55 (1.61) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| cap plate to pipe, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| guide sleeve to the underside of the cap plate, all around | 3/16 in (4.8 mm) fillet | 5.2 (132) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.9 (99.1) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.9 (99.1) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in (33.3 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Guide:** center the 1-1/4" Sch 80 sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all around.
5. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below and the guide, then thread the jacking nut on from the top.
6. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
7. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
8. **Welds:** E7018 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
9. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
10. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.75 in (69.8 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.8 in (96.5 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 7 in (178 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 16 to 20 in (508 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 6 | 1 x 10 ft | 149.84 | listed | SSLP |
| 3" Sch 40 pipe | 1 x 10.5 ft | 155.59 | listed | SSLP |
| flat bar 1/2 x 4.5 | 1 x 4 ft | 51.8 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | SSLP |
| 1-1/4"-5 Acme rod | 10.6 ft cut to length | 200.07 | listed | ROTON |
| flat bar 1/2 x 5 | 1 x 10 ft | 126.02 | listed | SSLP |
| heavy hex nut 1-1/4"-5 Acme | 12 each | 38.3 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| electrodes, cut-off wheels, paint, one large drill bit |  | 74.1 | estimate | see osj/cost.py |

Total $937 for 10, or $94 each; 14 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![M1-F results](img/M1-F_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 3,274 (14.6) | 1 | 3,274 (14.6) |
| top: bearing on wood | 16,512 (73.4) | - | 10,629 (47.3) |
| screw: yield/buckling | 24,732 (110) | 1.67 | 14,809 (65.9) |
| head plate: first yield in bending | 16,296 (72.5) | 1 | 16,296 (72.5) |
| base: bearing on wood block | 33,968 (151) | - | 20,340 (90.5) |
| cap plate: bending under the nut | 36,158 (161) | 1.67 | 21,651 (96.3) |
| weld: pipe to plates | 61,219 (272) | 2 | 30,610 (136) |
| body pipe: column, sway mode | 68,321 (304) | 1.67 | 40,911 (182) |
| body pipe: column, top held (K=1.0) | 71,813 (319) | 1.67 | 43,002 (191) |
| threads: stripping | 90,257 (401) | 2 | 45,128 (201) |
| cap plate: punching shear around the nut | 67,858 (302) | 1.5 | 45,239 (201) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) |

**Reading.** Top: bearing on wood sets the allowable at 10,629 lb (47.3 kN); the next limit is screw: yield/buckling at 14,809 lb (65.9 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 12.9 | - | 20.3 |
| 2,000 (8.90) | 12.3 | - | 19.3 |
| 3,000 (13.3) | 9.67 | 0.77 | 18.3 |
| 4,000 (17.8) | 7.94 | 0.46 | 17.4 |
| 6,000 (26.7) | 5.4 | 0.31 | 15.5 |
| 8,000 (35.6) | 3.87 | 0.2 | 13.8 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 7,590 | 6,440 | 5,090 | 3,930 | 3,120 | 2,580 | 1,730 | 1,150 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 9.7 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 5,090 lb (22.6 kN) standing alone, against 10,629 lb (47.3 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.3 | 17.4 | 15.8 | 12.4 |
| 6,000 | 15.5 | 14.5 | 12.9 | 9.5 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 10,629 (47.3) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 4,555 (20.3) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 9,111 (40.5) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 10,629 (47.3) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 4,555 lb (20.3 kN), enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41 (55.6) | 27.4 (0.122) | yes |
| 0.15 | 3,000 (13.3) | 61.5 (83.4) | 41 (0.182) | yes |
| 0.15 | 6,000 (26.7) | 123 (167) | 82.1 (0.365) | yes |
| 0.3 | 2,000 (8.90) | 77 (104) | 51.3 (0.228) | yes |
| 0.3 | 3,000 (13.3) | 116 (157) | 77 (0.343) | yes |
| 0.3 | 6,000 (26.7) | 231 (313) | 154 (0.685) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 3,274 lb (14.6 kN). That is below the 4,560 lb (2,070 kg) of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 92.8 kip (413 kN), beam model 103.8 kip (462 kN) (ratio 0.90). The screw alone yields at 28.2 kip (125 kN).

![buckling mode](../../results/figs/L3_buckle_M1-F.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

## Against the McIlhenny house demands

- Braced allowable 10,629 lb (47.3 kN) against 6,080 lb (a pier with both neighbors unloaded): meets it.
- Free-standing allowable at 2 degrees 5,090 lb (22.6 kN) against 3,040 lb (one pier while lifting): meets it.
- Turning limit 3,274 lb (14.6 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 50,511 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- A 4 x 8 x 3/4 head plate along the beam (M1-H) raises the wood-bearing limit to about 15 kip (66.7 kN).
- A second nut run up against the first and tack-welded to it doubles the load the screw may be turned under (to about 6.5 kip (28.9 kN)).
- The design search (S1) shows a 1-1/2 in (38.1 mm) Acme screw without a guide carries more sideways for less money.
