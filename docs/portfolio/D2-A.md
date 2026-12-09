# D2-A: Telescoping jack: 2" in 2-1/2" pipe, 1/2 in (12.7 mm) pin resting on the outer rim

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** The 1/2 in (12.7 mm) A307 pin in double shear limits the jack to about 5.3 kip (23.6 kN), and the slip joint adds about 0.4 degree of built-in lean.

|  |  |
|---|---|
| Allowable, plumb with the house braced | **5,301 lb (23.6 kN)** (telescope: pin double shear) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 2,920 / **1,620** / 440 / 0 lb (1.96 / 0 kN) |
| Screw may be turned under | 1,982 lb (8.82 kN) |
| Height at full extension | 42.4 in (1,077 mm) |
| Weight | 28 lb (125 N) |
| Material cost each, batch of 4 / 10 / 16 | $97 / $76 / $78 (with surplus steel $42 / $37 / $36) |
| Ranking among the short jacks | 14 of 18: safety 6.9, usability 5.7, cost 3.7 |

## Where it is safe

- Braced conditions up to about 5 kip (22.2 kN).
- Coarse height adjustment where a one-piece pipe cannot be cut to length.

## Where it is not

- Free-standing use with more than about 2 degrees of lean above 1.6 kip (7.12 kN).
- Resting the pin on the cut rim of the outer pipe for anything left in place.

## Views

![D2-A outside and half section](../../cad/img/D2-A.png)

![D2-A four views](img/D2-A_views.png)

CAD: [`D2-A.step`](../../cad/step/D2-A.step) with pad and beam, [`D2-A_jack_only.step`](../../cad/step/D2-A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D2-A section](img/D2-A_section.png)

![D2-A flat parts](img/D2-A_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 (102) |  | 4 x 4 x 0.5 plate | 2.27 (1.03) |
| body pipe | 1 | 2-1/2" Sch 40 pipe | 24 (610) |  | 2-1/2" Sch 40 pipe, square ends | 11.6 (5.26) |
| inner pipe | 1 | 2" Sch 40 pipe | 25 (635) | 4 x 0.562 cross holes at 6 in (152 mm) | 2" Sch 40 pipe, 0.562 cross holes at 6 in (152 mm) | 7.62 (3.46) |
| pin | 1 | bolt 1/2 x 6 A307 | 6 (152) |  | 0.5 in (12.7 mm) bolt used as the pin | 0.4 (0.181) |
| cap plate | 1 | flat bar 1/2 x 4 | 4 (102) | 1 x 1.062 hole, centered | 4 x 4 x 0.5 plate | 2.27 (1.03) |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 (0) |  | 1"-8 UNC hex nut | 0.3 (0.136) |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 (152) |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 (0.649) |
| head plate | 1 | flat bar 1/2 x 4 | 4 (102) |  | 4 x 4 x 0.5 head plate | 2.27 (1.03) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 3/16 in (4.8 mm) fillet | 9 (229) |
| cap plate to pipe, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.1 (78.7) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.1 (78.7) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in (27 mm) hole in the center of the cap plate; 9/16 in (14.3 mm) cross holes through the inner pipe every 6 in (152 mm).
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.
6. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
7. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
8. **Welds:** E6011 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
9. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
10. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.38 in (60.5 mm) of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.4 in (86.4 mm) (that leaves 1 in (25.4 mm) of screw to start on). The pipe must be at least 5 in (127 mm) long to swallow the screw. The 12 in (305 mm) pipe drawn here suits 15 to 18 in (457 mm) of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | SSLP |
| 2-1/2" Sch 40 pipe | 2 x 10.5 ft | 243.56 | listed | SSLP |
| 2" Sch 40 pipe | 2 x 10.5 ft | 163.78 | listed | SSLP |
| bolt 1/2 x 6 A307 | 10 each | 25 | estimate | typical; no listing read |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 67.2 | estimate | see osj/cost.py |

Total $765 for 10, or $76 each; 20 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D2-A results](img/D2-A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 1,982 (8.82) | 1 | 1,982 (8.82) |
| telescope: pin double shear | 10,603 (47.2) | 2 | 5,301 (23.6) |
| telescope: pin bearing on outer pipe rim | 11,894 (52.9) | 2 | 5,947 (26.5) |
| top: bearing on wood | 13,210 (58.8) | - | 8,652 (38.5) |
| base: bearing on wood block | 15,097 (67.2) | - | 9,888 (44.0) |
| telescope: pin bearing in inner pipe holes | 20,624 (91.7) | 2 | 10,312 (45.9) |
| screw: yield/buckling | 18,125 (80.6) | 1.67 | 10,853 (48.3) |
| telescope: inner pipe column | 18,379 (81.8) | 1.67 | 11,005 (49.0) |
| head plate: first yield in bending | 16,790 (74.7) | 1 | 16,790 (74.7) |
| telescope: inner pipe net section at holes | 29,506 (131) | 1.67 | 17,669 (78.6) |
| body pipe: column, sway mode | 35,657 (159) | 1.67 | 21,352 (95.0) |
| weld: pipe to plates | 43,103 (192) | 2 | 21,552 (95.9) |
| cap plate: bending under the nut | 43,549 (194) | 1.67 | 26,077 (116) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) |
| body pipe: column, top held (K=1.0) | 50,385 (224) | 1.67 | 30,171 (134) |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) |

**Reading.** Telescope: pin double shear sets the allowable at 5,301 lb (23.6 kN); the next limit is telescope: pin bearing on outer pipe rim at 5,947 lb (26.5 kN). This is a steel limit: it gives less warning than wood crushing.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb (kN) | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 (4.45) | 3.02 | - | 5.3 |
| 2,000 (8.90) | 2.84 | - | 4.5 |
| 3,000 (13.3) | 2.44 | 0.68 | 3.7 |
| 4,000 (17.8) | 2.02 | 0.59 | 3.1 |
| 6,000 (26.7) | 1.32 | 0.45 | 2.2 |
| 8,000 (35.6) | 0.86 | 0.36 | 1.5 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 4,220 | 2,920 | 1,620 | 440 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb (13.3 kN) it tips at 2.4 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,620 lb (7.21 kN) standing alone, against 5,301 lb (23.6 kN) braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.6 | 2.1 | 0.2 | -3.9 |
| 6,000 | 1.8 | 0.4 | -1.4 | -5 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb (kN) | governed by |
|---|---|---|
| 4x beam (3.5 in (88.9 mm) wide) | 5,301 (23.6) | telescope: pin double shear |
| 2x joist or rafter on edge (1.5 in (38.1 mm) wide) | 3,708 (16.5) | top: bearing on wood |
| doubled 2x on edge (3 in (76.2 mm) wide) | 5,301 (23.6) | telescope: pin double shear |
| 2x4 wall plate, flat (3.5 in (88.9 mm) wide) | 5,301 (23.6) | telescope: pin double shear |

**Reading.** Against a single 2x on edge the allowable is 3,708 lb (16.5 kN), enough for a 3,040 lb (13.5 kN) pier. For joists use a joist jack (J1), the 8 in (203 mm) saddle head (6,780 lb (30.2 kN) on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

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

- Braced allowable 5,301 lb (23.6 kN) against 6,080 lb (a pier with both neighbors unloaded): short of it.
- Free-standing allowable at 2 degrees 1,620 lb (7.21 kN) against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb (8.82 kN) against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 24 in (610 mm) outer, 25 in (635 mm) inner, extended 12 in (305 mm)
- 1/2 in (12.7 mm) A307 bolt as pin

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Head plate bending under the beam](../evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Cap plate under the nut (pier jacks)](../evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 17 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](../evidence.md#slope) | solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Pin through telescoping pipes (TS)](../evidence.md#pin) | hand: `results/tables/limit_states_all.csv`: 17 rows |
| [Geometry and mass](../evidence.md#geometry) | **not analyzed** |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: head plate bending under the beam; cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts; pin through telescoping pipes (ts). Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- Pin through both pipes (D2-B).
- A 5/8 in (15.9 mm) pin, or a 1/2 in (12.7 mm) Grade 8 bolt with the unthreaded shank in the shear planes.
- Keep at least 12 in (305 mm) of overlap between the pipes.
