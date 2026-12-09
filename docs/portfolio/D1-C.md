# D1-C: Welded pipe jack, heavy build, second nut as the head (no top plate)

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** Do not use against wood. A bare nut as the head has under 2 square inches of bearing and crushes pine at about 1.4 kip (6.23 kN) allowable.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **1,376 lb (6.12 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 1,380 / **1,380** / 550 / 0 lb (2.45 / 0 kN) |
| Screw may be turned under | 1,982 lb (8.82 kN) |
| Height at full extension | 18.8 in (478 mm) |
| Weight | 10 lb (44 N) |
| Material cost each, batch of 4 / 10 / 16 | $64 / $32 / $36 (with surplus steel $26 / $21 / $20) |
| Ranking among the short jacks | 15 of 18: safety 3.3, usability 6.7, cost 7.9 |

## Where it is safe

- Only against steel, or with a separate steel plate at least 4 x 4 x 1/2 between the nut and the wood (which makes it D1-B).

## Where it is not

- Direct bearing on any lumber.

## Views

![D1-C outside and half section](../../cad/img/D1-C.png)

![D1-C four views](img/D1-C_views.png)

CAD: [`D1-C.step`](../../cad/step/D1-C.step) with pad and beam, [`D1-C_jack_only.step`](../../cad/step/D1-C_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D1-C section](img/D1-C_section.png)

![D1-C flat parts](img/D1-C_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 (102) |  | 4 x 4 x 0.5 plate | 2.27 (1.03) |
| body pipe | 1 | 2" Sch 40 pipe | 12 (305) |  | 2" Sch 40 pipe, square ends | 3.66 (1.66) |
| cap plate | 1 | flat bar 1/2 x 4 | 4 (102) | 1 x 1.062 hole, centered | 4 x 4 x 0.5 plate | 2.27 (1.03) |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 (0) |  | 1"-8 UNC hex nut | 0.3 (0.136) |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 (152) |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 (0.649) |
| head nut | 1 | hex nut 1"-8 UNC | 0 (0) |  | 1"-8 UNC nut welded flush with the screw end | 0.3 (0.136) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| cap plate to pipe, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.1 (78.7) |
| head nut to the screw end, all around | 3/16 in (4.8 mm) fillet | 3.1 (78.7) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in (27 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Head:** run the second nut flush with the top of the screw and weld it all around.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.75 in (69.8 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.8 in (96.5 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 16 to 19 in (483 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 4 | 1 x 10 ft | 95.8 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| hex nut 1"-8 UNC | 20 each | 27.8 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 58.8 | estimate | see osj/cost.py |

Total $324 for 10, or $32 each; 37 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D1-C results](img/D1-C_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| top: bearing on wood | 1,839 (8.18) | - | 1,376 (6.12) |
| threads: turning under load | 1,982 (8.82) | 1 | 1,982 (8.82) |
| base: bearing on wood block | 15,097 (67.2) | - | 9,888 (44.0) |
| screw: yield/buckling | 18,125 (80.6) | 1.67 | 10,853 (48.3) |
| weld: pipe to plates | 29,245 (130) | 2 | 14,623 (65.0) |
| body pipe: column, sway mode | 30,956 (138) | 1.67 | 18,537 (82.5) |
| body pipe: column, top held (K=1.0) | 34,149 (152) | 1.67 | 20,448 (91.0) |
| cap plate: bending under the nut | 43,549 (194) | 1.67 | 26,077 (116) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) |

**Reading.** Top: bearing on wood sets the allowable at 1,376 lb (6.12 kN); the next limit is base: bearing on wood block at 9,888 lb (44.0 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 3.49 | - | 10 |
| 2,000 (8.90) | 2.4 | - | 8 |
| 3,000 (13.3) | 2.4 | - | 7.4 |
| 4,000 (17.8) | 2.4 | - | 6.8 |
| 6,000 (26.7) | 1.77 | 0.36 | 5.4 |
| 8,000 (35.6) | 1.23 | 0.31 | 4 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 1,380 | 1,380 | 1,380 | 550 | 240 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 2.4 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,380 lb (6.14 kN) standing alone, against 1,376 lb (6.12 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 7.1 | 5.5 | 3.7 | 0.2 |
| 6,000 | 4.9 | 3.3 | 1.5 | -2 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 1,376 (6.12) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 1,376 (6.12) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 1,376 (6.12) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 1,376 (6.12) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 1,376 lb (6.12 kN), not enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 32.7 (44.3) | 21.8 (0.0970) | yes |
| 0.15 | 3,000 (13.3) | 49.1 (66.6) | 32.7 (0.145) | yes |
| 0.15 | 6,000 (26.7) | 98.2 (133) | 65.4 (0.291) | yes |
| 0.3 | 2,000 (8.90) | 62.3 (84.5) | 41.6 (0.185) | yes |
| 0.3 | 3,000 (13.3) | 93.5 (127) | 62.3 (0.277) | yes |
| 0.3 | 6,000 (26.7) | 187 (254) | 125 (0.556) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 1,982 lb (8.82 kN). That is below the 4,560 lb (2,070 kg) of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 1,376 lb (6.12 kN) against 6,080 lb (a pier with both neighbors unloaded): short of it.
- Free-standing allowable at 2 degrees 1,380 lb (6.14 kN) against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb (8.82 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 1"-8 UNC
- A307 hex bolt

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 11 rows |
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

No solid model of this build itself for: head plate bending under the beam; cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- Weld on or insert a 4 x 4 x 1/2 head plate.
