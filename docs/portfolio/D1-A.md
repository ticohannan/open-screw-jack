# D1-A: Welded pipe jack, minimum build: 2" pipe, 3 x 1/4 plates, 1"-8 bolt

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** Light duty. The 3 in (76.2 mm) plates crush pine at about 5.7 kip (25.4 kN) and the 1/4 in (6.3 mm) head plate is at the limit of what it can spread. Fine for interior floor piers when plumb.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **5,112 lb (22.7 kN)** (head plate: first yield in bending) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 3,020 / **2,680** / 2,330 / 1,580 lb (10.4 / 7.03 kN) |
| Screw may be turned under | 1,982 lb (8.82 kN) |
| Height at full extension | 17.6 in (447 mm) |
| Weight | 7 lb (31 N) |
| Material cost each, batch of 4 / 10 / 16 | $44 / $26 / $27 (with surplus steel $23 / $18 / $17) |
| Ranking among the short jacks | 10 of 18: safety 8.2, usability 6.6, cost 8.6 |

## Where it is safe

- Holding interior floor-beam piers up to about 2.5 kip (11.1 kN), on a solid pad, with the house otherwise supported.
- Up to about 5.5 kip (24.5 kN) only where the beam cannot move sideways.

## Where it is not

- Perimeter or bearing-wall piers when free-standing.
- Turning the nut under more than about 2 kip (8.90 kN): lift with a bottle jack first.

## Views

![D1-A outside and half section](../../cad/img/D1-A.png)

![D1-A four views](img/D1-A_views.png)

CAD: [`D1-A.step`](../../cad/step/D1-A.step) with pad and beam, [`D1-A_jack_only.step`](../../cad/step/D1-A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D1-A section](img/D1-A_section.png)

![D1-A flat parts](img/D1-A_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/4 x 3 | 3 (76.2) |  | 3 x 3 x 0.25 plate | 0.64 (0.290) |
| body pipe | 1 | 2" Sch 40 pipe | 12 (305) |  | 2" Sch 40 pipe, square ends | 3.66 (1.66) |
| cap plate | 1 | flat bar 1/4 x 3 | 3 (76.2) | 1 x 1.062 hole, centered | 3 x 3 x 0.25 plate | 0.64 (0.290) |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 (0) |  | 1"-8 UNC hex nut | 0.3 (0.136) |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 (152) |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 (0.649) |
| head plate | 1 | flat bar 1/4 x 3 | 3 (76.2) |  | 3 x 3 x 0.25 head plate | 0.64 (0.290) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| cap plate to pipe, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.1 (78.7) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.1 (78.7) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in (27 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 1.62 in (41.1 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 2.6 in (66 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 15 to 18 in (457 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/4 x 3 | 2 x 4 ft | 38.8 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 62.8 | estimate | see osj/cost.py |

Total $257 for 10, or $26 each; 48 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D1-A results](img/D1-A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 1,982 (8.82) | 1 | 1,982 (8.82) |
| head plate: first yield in bending | 5,112 (22.7) | 1 | 5,112 (22.7) |
| top: bearing on wood | 8,401 (37.4) | - | 5,663 (25.2) |
| base: bearing on wood block | 8,492 (37.8) | - | 5,721 (25.4) |
| cap plate: bending under the nut | 10,887 (48.4) | 1.67 | 6,519 (29.0) |
| screw: yield/buckling | 18,125 (80.6) | 1.67 | 10,853 (48.3) |
| weld: pipe to plates | 29,245 (130) | 2 | 14,623 (65.0) |
| cap plate: punching shear around the nut | 25,447 (113) | 1.5 | 16,965 (75.5) |
| body pipe: column, sway mode | 31,417 (140) | 1.67 | 18,813 (83.7) |
| body pipe: column, top held (K=1.0) | 34,263 (152) | 1.67 | 20,517 (91.3) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) |

**Reading.** Head plate: first yield in bending sets the allowable at 5,112 lb (22.7 kN); the next limit is top: bearing on wood at 5,663 lb (25.2 kN). This is a steel limit: it gives less warning than wood crushing.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 6.68 | - | 12 |
| 2,000 (8.90) | 6.11 | 1.17 | 10 |
| 3,000 (13.3) | 5.54 | 0.77 | 8.1 |
| 4,000 (17.8) | 4.97 | 0.71 | 6.2 |
| 6,000 (26.7) | 2.81 | 0.66 | 2.8 |
| 8,000 (35.6) | 0.46 | - | 0.4 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 3,190 | 3,020 | 2,680 | 2,330 | 1,980 | 1,580 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 5.5 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 2,680 lb (11.9 kN) standing alone, against 5,112 lb (22.7 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8 | 7.3 | 5.7 | 2.2 |
| 6,000 | 2.7 | 1.4 | -0.2 | -3.7 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 5,112 (22.7) | head plate: first yield in bending |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 2,847 (12.7) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 5,112 (22.7) | head plate: first yield in bending |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 5,112 (22.7) | head plate: first yield in bending |

**Reading.** Against a single 2x on edge the allowable is 2,847 lb (12.7 kN), not enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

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

### 5. Cap plate under the nut (CalculiX solid model, 10-node tetrahedra)

- von Mises stress in the plate: 3,260 psi (22.5 MPa) per kip; first yield at 11,040 lb (49.1 kN). This model fuses the nut to the plate.
- Hand yield-line value 10,890 lb (simply supported) to 21,770 lb (clamped); punching shear 25,450 lb (113 kN).

![cap plate](../../results/figs/L3_cap_D1-A.png)

**Reading.** The allowable used for the cap plate stays below first yield in the solid model, so the hand formula is on the safe side here.

## Against the McIlhenny house demands

- Braced allowable 5,112 lb (22.7 kN) against 6,080 lb (a pier with both neighbors unloaded): short of it.
- Free-standing allowable at 2 degrees 2,680 lb (11.9 kN) against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb (8.82 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 1"-8 UNC taken for the article's '10 threads per inch'
- A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in (152 mm) bolt has only about 2-1/4 in (57.1 mm) of thread
- 12 in (305 mm) pipe
- 3/16 fillet, E6011

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_cap_plate.csv`: 1 row, up to 33,963 nodes |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- 4 x 4 x 1/2 cap and head plates (this is D1-B).
- A 6 x 6 x 1/2 base (this is M2).
