# D3-B: Threaded-rod jack with the wider base added: 6 x 3/8 base, 4 x 3/8 head plate

Source: Everlast forum. Calculated, not tested. Units: inches and pounds.

**Verdict.** With the wider base and a head plate this is a sound hold-only jack to about 8.6 kip (38.3 kN). The 1-1/4 in (31.8 mm) rod is strong, but 8 in (203 mm) of it exposed starts to yield in bending near half a degree of racking at 5 kip (22.2 kN).

|  |  |
|---|---|
| Allowable, plumb with the house braced | **8,652 lb (38.5 kN)** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 6,000 / **4,630** / 3,880 / 2,390 lb (17.3 / 10.6 kN) |
| Screw may be turned under | 3,567 lb (15.9 kN) |
| Height at full extension | 22.4 in (569 mm) |
| Weight | 20 lb (89 N) |
| Material cost each, batch of 4 / 10 / 16 | $120 / $72 / $70 (with surplus steel $54 / $49 / $48) |
| Ranking among the short jacks | 6 of 18: safety 9.4, usability 7.0, cost 4.1 |

## Where it is safe

- Holding piers to about 6 kip (26.7 kN) on a pad or crib when braced.
- Free-standing to about 4.6 kip (20.5 kN) at 2 degrees of lean.

## Where it is not

- Running the rod out 8 in (203 mm) when a taller pipe would do.
- Turning the rod under more than about 3.5 kip (15.6 kN).

## Views

![D3-B outside and half section](../../cad/img/D3-B.png)

![D3-B four views](img/D3-B_views.png)

CAD: [`D3-B.step`](../../cad/step/D3-B.step) with pad and beam, [`D3-B_jack_only.step`](../../cad/step/D3-B_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D3-B section](img/D3-B_section.png)

![D3-B flat parts](img/D3-B_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 6 | 6 (152) |  | 6 x 6 x 0.375 plate | 3.83 (1.74) |
| body pipe | 1 | 3" Sch 40 pipe | 12 (305) |  | 3" Sch 40 pipe, square ends | 7.58 (3.44) |
| cap plate | 1 | flat bar 3/8 x 4 | 4 (102) | 1 x 1.312 hole, centered | 4 x 4 x 0.375 plate | 1.7 (0.771) |
| jacking nut | 1 | heavy hex nut 1-1/4"-7 UNC | 0 (0) |  | 1-1/4"-7 UNC heavy hex nut | 0.76 (0.345) |
| jack screw | 1 | 1-1/4"-7 UNC rod | 13.6 (345) |  | 1-1/4"-7 UNC rod | 4.19 (1.90) |
| stop nut | 1 | hex nut 1-1/4"-7 UNC | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head plate | 1 | flat bar 3/8 x 4 | 4 (102) |  | 4 x 4 x 0.375 head plate | 1.7 (0.771) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| cap plate to pipe, all around | 3/16 in (4.8 mm) fillet | 11 (279) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.9 (99.1) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.9 (99.1) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in (33.3 mm) hole in the center of the cap plate.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top.
5. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
7. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.38 in (60.5 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.4 in (86.4 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 15 to 22 in (559 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 6 | 1 x 10 ft | 111.22 | listed | SSLP |
| 3" Sch 40 pipe | 1 x 10.5 ft | 155.59 | listed | SSLP |
| flat bar 3/8 x 4 | 1 x 10 ft | 76.2 | listed | SSLP |
| 1-1/4"-7 UNC rod | 5 x 3 ft | 231.95 | excerpt | ZORO |
| heavy hex nut 1-1/4"-7 UNC | 10 each | 44.5 | excerpt | ZORO |
| hex nut 1-1/4"-7 UNC | 10 each | 30 | estimate | typical; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 69.4 | estimate | see osj/cost.py |

Total $719 for 10, or $72 each; 14 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D3-B results](img/D3-B_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 3,567 (15.9) | 1 | 3,567 (15.9) |
| top: bearing on wood | 13,210 (58.8) | - | 8,652 (38.5) |
| head plate: first yield in bending | 10,975 (48.8) | 1 | 10,975 (48.8) |
| cap plate: bending under the nut | 20,339 (90.5) | 1.67 | 12,179 (54.2) |
| screw: yield/buckling | 25,445 (113) | 1.67 | 15,236 (67.8) |
| base: bearing on wood block | 33,968 (151) | - | 20,340 (90.5) |
| weld: pipe to plates | 52,474 (233) | 2 | 26,237 (117) |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) |
| body pipe: column, sway mode | 67,083 (298) | 1.67 | 40,170 (179) |
| body pipe: column, top held (K=1.0) | 71,516 (318) | 1.67 | 42,824 (190) |
| threads: stripping | 112,268 (499) | 2 | 56,134 (250) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) |

**Reading.** Top: bearing on wood sets the allowable at 8,652 lb (38.5 kN); the next limit is head plate: first yield in bending at 10,975 lb (48.8 kN). Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 6.67 | - | 17.7 |
| 2,000 (8.90) | 6.34 | - | 16.7 |
| 3,000 (13.3) | 6 | - | 15.8 |
| 4,000 (17.8) | 5.67 | 0.77 | 15 |
| 6,000 (26.7) | 4.99 | 0.36 | 13.4 |
| 8,000 (35.6) | 4 | 0.2 | 11.7 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 8,650 | 6,000 | 4,630 | 3,880 | 3,200 | 2,390 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 6.0 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 4,630 lb (20.6 kN) standing alone, against 8,652 lb (38.5 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 15.8 | 14.7 | 13 | 9.5 |
| 6,000 | 13.2 | 11.8 | 10.1 | 6.6 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 8,652 (38.5) | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 3,708 (16.5) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 7,416 (33.0) | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 8,652 (38.5) | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 3,708 lb (16.5 kN), enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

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

- von Mises stress in the plate: 2,069 psi (14.3 MPa) per kip; first yield at 17,400 lb (77.4 kN). This model fuses the nut to the plate.
- Hand yield-line value 20,340 lb (simply supported) to 40,680 lb (clamped); punching shear 50,890 lb (226 kN).

![cap plate](../../results/figs/L3_cap_D3-B.png)

**Reading.** The allowable used for the cap plate stays below first yield in the solid model, so the hand formula is on the safe side here.

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 55.2 kip (246 kN), beam model 60.9 kip (271 kN) (ratio 0.91). The screw alone yields at 32.7 kip (145 kN).

![buckling mode](../../results/figs/L3_buckle_D3-B.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

## Against the McIlhenny house demands

- Braced allowable 8,652 lb (38.5 kN) against 6,080 lb (a pier with both neighbors unloaded): meets it.
- Free-standing allowable at 2 degrees 4,630 lb (20.6 kN) against 3,040 lb (one pier while lifting): meets it.
- Turning limit 3,567 lb (15.9 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- loose 4 x 3/8 plate on the welded top nut

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_cap_plate.csv`: 1 row, up to 53,835 nodes |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 47,703 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- A 1/2 in (12.7 mm) cap plate.
- A guide sleeve under the cap plate so the rod cannot rock on its nut (M1).
