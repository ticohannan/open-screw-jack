# D3-M: Mini threaded-rod jack: 3/4" pipe, 3/4"-10 rod

Source: Everlast forum. Calculated, not tested. Units: inches and pounds.

**Verdict.** A positioning screw, not a house jack: the nut head limits it to under 1 kip (4.45 kN) against wood.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **826 lb (3.67 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 830 / **830** / 320 / 0 lb (1.42 / 0 kN) |
| Screw may be turned under | 1,108 lb (4.93 kN) |
| Height at full extension | 13.8 in (351 mm) |
| Weight | 3 lb (13 N) |
| Material cost each, batch of 4 / 10 / 16 | $37 / $21 / $20 (with surplus steel $24 / $17 / $15) |
| Ranking among the short jacks | 17 of 18: safety 2.1, usability 5.7, cost 9.0 |

## Where it is safe

- Holding a shim gap or a light joist while a block is fitted.

## Where it is not

- Any pier load.

## Views

![D3-M outside and half section](../../cad/img/D3-M.png)

![D3-M four views](img/D3-M_views.png)

CAD: [`D3-M.step`](../../cad/step/D3-M.step) with pad and beam, [`D3-M_jack_only.step`](../../cad/step/D3-M_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D3-M section](img/D3-M_section.png)

![D3-M flat parts](img/D3-M_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/4 x 3 | 3 (76.2) |  | 3 x 3 x 0.25 plate | 0.64 (0.290) |
| body pipe | 1 | 3/4" Sch 40 pipe | 8 (203) |  | 3/4" Sch 40 pipe, square ends | 0.75 (0.340) |
| cap plate | 1 | flat bar 1/4 x 2 | 2 (50.8) | 1 x 0.812 hole, centered | 2 x 2 x 0.25 plate | 0.28 (0.127) |
| jacking nut | 1 | hex nut 3/4"-10 UNC | 0 (0) |  | 3/4"-10 UNC hex nut | 0.13 (0.0590) |
| jack screw | 1 | 3/4"-10 UNC rod | 8.91 (226) |  | 3/4"-10 UNC rod | 0.99 (0.449) |
| stop nut | 1 | hex nut 3/4"-10 UNC | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head nut | 1 | hex nut 3/4"-10 UNC | 0 (0) |  | 3/4"-10 UNC nut welded flush with the screw end | 0.13 (0.0590) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 1/8 in (3.2 mm) fillet | 3.3 (83.8) |
| cap plate to pipe, all around | 1/8 in (3.2 mm) fillet | 3.3 (83.8) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 2.4 (61) |
| head nut to the screw end, all around | 3/16 in (4.8 mm) fillet | 2.4 (61) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 13/16 in (20.6 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top.
5. **Head:** run the second nut flush with the top of the screw and weld it all around.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 1.81 in (46 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 2.8 in (71.1 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 15 to 18 in (457 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/4 x 3 | 1 x 4 ft | 19.4 | listed | SSLP |
| 3/4" Sch 40 pipe | 1 x 10.5 ft | 24.4 | estimate | by weight at the 2 to 3 in pipe price |
| flat bar 1/4 x 2 | 1 x 4 ft | 11.5 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| 3/4"-10 UNC rod | 4 x 3 ft | 80 | excerpt | USCC |
| hex nut 3/4"-10 UNC | 30 each | 15 | excerpt | USCC |
| electrodes, cut-off wheels, paint, one large drill bit |  | 60.3 | estimate | see osj/cost.py |

Total $211 for 10, or $21 each; 46 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D3-M results](img/D3-M_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| top: bearing on wood | 1,034 (4.60) | - | 826 (3.67) |
| threads: turning under load | 1,108 (4.93) | 1 | 1,108 (4.93) |
| body pipe: column, sway mode | 7,458 (33.2) | 1.67 | 4,466 (19.9) |
| weld: pipe to plates | 9,487 (42.2) | 2 | 4,744 (21.1) |
| screw: yield/buckling | 9,242 (41.1) | 1.67 | 5,534 (24.6) |
| base: bearing on wood block | 8,492 (37.8) | - | 5,721 (25.4) |
| body pipe: column, top held (K=1.0) | 10,015 (44.5) | 1.67 | 5,997 (26.7) |
| nut seat: bearing on cap plate | 30,815 (137) | 2 | 15,407 (68.5) |
| threads: stripping | 34,532 (154) | 2 | 17,266 (76.8) |

**Reading.** Top: bearing on wood sets the allowable at 826 lb (3.67 kN); the next limit is body pipe: column, sway mode at 4,466 lb (19.9 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 2.53 | - | 7.7 |
| 2,000 (8.90) | 2.45 | 0.87 | 6.1 |
| 3,000 (13.3) | 1.99 | 0.66 | 4.5 |
| 4,000 (17.8) | 1.4 | 0.54 | 2.7 |
| 6,000 (26.7) | 0.76 | 0.36 | 0.8 |
| 8,000 (35.6) | 0.27 | 0.26 | 0.1 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 830 | 830 | 830 | 320 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 2.0 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 830 lb (3.69 kN) standing alone, against 826 lb (3.67 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 4.2 | 3.8 | 2.1 | -1.4 |
| 6,000 | 0.6 | - | - | - |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 826 (3.67) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 826 (3.67) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 826 (3.67) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 826 (3.67) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 826 lb (3.67 kN), not enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 24.8 (33.6) | 16.5 (0.0734) | yes |
| 0.15 | 3,000 (13.3) | 37.1 (50.3) | 24.8 (0.110) | yes |
| 0.15 | 6,000 (26.7) | 74.3 (101) | 49.5 (0.220) | yes |
| 0.3 | 2,000 (8.90) | 47 (63.7) | 31.3 (0.139) | yes |
| 0.3 | 3,000 (13.3) | 70.5 (95.6) | 47 (0.209) | yes |
| 0.3 | 6,000 (26.7) | 141 (191) | 94 (0.418) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 1,108 lb (4.93 kN). That is below the 4,560 lb (2,070 kg) of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 826 lb (3.67 kN) against 6,080 lb (a pier with both neighbors unloaded): short of it.
- Free-standing allowable at 2 degrees 830 lb (3.69 kN) against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,108 lb (4.93 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 3/4 in (19 mm) rod and 3/4 in (19 mm) pipe (from a search excerpt; not in the page text on refetch)
- plate sizes
- 8 in (203 mm) pipe, 4 in (102 mm) rod exposed

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 9 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 9 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- None worth making; build D3-B or M1 instead.
