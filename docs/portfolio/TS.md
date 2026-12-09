# TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Tall build with the most margin: 2 in (50.8 mm) pipe telescoping in 2-1/2 in (63.5 mm) pipe on a 5/8 in (15.9 mm) pin, with a 1-1/4 in (31.8 mm) Acme screw for the last few inches. One unit covers about 6 to 9 ft (2.74 m). Heavy at about 70 lb (311 N).

|  |  |
|---|---|
| Allowable, held at both ends, at 8 ft (2.44 m) | **7,100 lb (31.6 kN)** (column: buckling with bow, eccentricity and the soft screw) |
| Allowable at 7 / 8 / 9 ft (2.74 m) | 8,283 / 7,100 / 5,828 lb (36.8 / 31.6 / 25.9 kN) |
| Screw may be turned under | 6,548 lb (29.1 kN) |
| Height at full extension | 96.0 in (2,438 mm) (builds from about 6 to 9 ft (2.74 m)) |
| Weight | 71 lb (316 N) |
| Material cost each, batch of 4 / 10 / 16 | $263 / $201 / $192 (with surplus steel $104 / $96 / $95) |

## Where it is safe

- Tall lifts to about 8.3 kip (36.9 kN) at 7 ft (2.13 m) and 5.9 kip (26.2 kN) at 9 ft (2.74 m), lagged at both ends and braced.
- Where the height must change between set-ups.

## Where it is not

- Standing free.
- Less than 12 in (305 mm) of overlap between the pipes.
- A pin smaller than 5/8 in (15.9 mm).

## Views

![TS outside and half section](../../cad/img/TS.png)

![TS four views](img/TS_views.png)

CAD: [`TS.step`](../../cad/step/TS.step) with pad and beam, [`TS_jack_only.step`](../../cad/step/TS_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![TS section](img/TS_section.png)

![TS flat parts](img/TS_plates.png)

### Cut list

| part | qty | stock | length, in (mm) | holes | description | weight, lb (kg) |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 8 | 8 (203) | 4 x 7/16 holes, 0.75 in (19 mm) from each edge | 8 x 8 x 0.5 plate | 9.08 (4.12) |
| body pipe | 1 | 2-1/2" Sch 40 pipe | 60 (1,524) |  | 2-1/2" Sch 40 pipe, square ends | 29 (13.2) |
| inner pipe | 1 | 2" Sch 40 pipe | 58 (1,473) | 19 x 0.688 cross holes at 3 in (76.2 mm) | 2" Sch 40 pipe, 0.688 cross holes at 3 in (76.2 mm) | 17.7 (8.03) |
| pin | 1 | bolt 5/8 x 5 Gr 5 | 6 (152) |  | 0.625 in (15.9 mm) bolt used as the pin | 0.4 (0.181) |
| cap plate | 1 | flat bar 1/2 x 4 | 4 (102) | 1 x 1.312 hole, centered | 4 x 4 x 0.5 plate | 2.27 (1.03) |
| guide sleeve | 1 | 1-1/4" Sch 80 pipe | 5 (127) |  | 1-1/4" Sch 80 pipe (ID 1.278) | 1.25 (0.567) |
| jacking nut | 2 | heavy hex nut 1-1/4"-5 Acme | 0 (0) |  | two 1-1/4"-5 Acme heavy hex nuts, tack-welded together on the screw | 1.52 (0.689) |
| jack screw | 1 | 1-1/4"-5 Acme rod | 13 (330) |  | 1-1/4"-5 Acme rod | 4 (1.81) |
| stop nut | 1 | stop collar | 0 (0) |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 (0.0907) |
| head plate | 1 | flat bar 1/2 x 4 | 8 (203) | 2 x 7/16 holes on the long center line, 3/4 in (19 mm) from each end | 4 x 8 x 0.5 head plate | 4.54 (2.06) |
| lag screws | 6 | lag 3/8 x 4 | 0 (0) |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.72 (0.327) |

### Weld schedule

| joint | size | length, in (mm) |
|---|---|---|
| body pipe to base plate, all around | 3/16 in (4.8 mm) fillet | 9 (229) |
| cap plate to pipe, all around | 5/32 in (4 mm) fillet | 7.5 (190) |
| guide sleeve to the underside of the cap plate, all around | 3/16 in (4.8 mm) fillet | 5.2 (132) |
| stop nut or collar to the screw end | 1/8 in (3.2 mm) fillet | 3.9 (99.1) |
| two jacking nuts to each other, 3 tacks | 1/8 in (3.2 mm) fillet | 1.5 (38.1) |
| head plate to the screw end, all around | 1/4 in (6.3 mm) fillet | 3.9 (99.1) |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in (1.6 mm) gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in (33.3 mm) hole in the center of the cap plate; four 7/16 in (11.1 mm) holes in the base plate, 3/4 in (19 mm) in from each edge; two 7/16 in (11.1 mm) holes in the head or cap plate on its long center line, 3/4 in (19 mm) from each end; 11/16 in (17.5 mm) cross holes through the inner pipe every 3 in (76.2 mm), and one through the outer pipe 2 in (50.8 mm) below its top.
3. **Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.
4. **Guide:** center the 1-1/4" Sch 80 sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all around.
5. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below and the guide, then thread the jacking nut on from the top (two nuts run together and tack-welded to each other in three places).
6. **Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.
7. **Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads with a wet rag or anti-spatter.
8. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.
9. **Welds:** E7018 1/8 in (3.2 mm) stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in (25.4 mm) back from the joint and weld outdoors.
10. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
11. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in (1.6 mm) across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 8 | 1 x 10 ft | 198.10 | listed | SSLP |
| 2-1/2" Sch 40 pipe | 5 x 10.5 ft | 608.90 | listed | SSLP |
| 2" Sch 40 pipe | 5 x 10.5 ft | 409.45 | listed | SSLP |
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | SSLP |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | SSLP |
| 1-1/4"-5 Acme rod | 10.8 ft cut to length | 203.99 | listed | ROTON |
| bolt 5/8 x 5 Gr 5 | 10 each | 35 | estimate | typical; no listing read |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.6 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 60 each | 65.4 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 75.9 | estimate | see osj/cost.py |

Total $2,006 for 10, or $201 each; 6 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![TS results](img/TS_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) |
|---|---|---|---|
| threads: turning under load | 6,548 (29.1) | 1 | 6,548 (29.1) |
| column: with bow, off-center load and the soft screw | 29,851 (133) | - | 7,100 (31.6) |
| telescope: pin double shear | 16,567 (73.7) | 2 | 8,283 (36.8) |
| top: bearing on wood | 17,726 (78.8) | - | 11,356 (50.5) |
| head plate: first yield in bending | 11,739 (52.2) | 1 | 11,739 (52.2) |
| telescope: pin bearing in inner pipe holes | 25,780 (115) | 2 | 12,890 (57.3) |
| screw: yield/buckling | 24,467 (109) | 1.67 | 14,651 (65.2) |
| telescope: inner pipe net section at holes | 28,253 (126) | 1.67 | 16,918 (75.3) |
| telescope: pin bearing in outer pipe holes | 33,982 (151) | 2 | 16,991 (75.6) |
| base: bearing on wood block | 41,949 (187) | - | 25,119 (112) |
| weld: pipe to plates | 50,287 (224) | 2 | 25,144 (112) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) |
| threads: stripping | 180,513 (803) | 2 | 90,257 (401) |

**Reading.** Column: buckling with bow, eccentricity and the soft screw sets the allowable at 7,100 lb (31.6 kN); the next limit is telescope: pin double shear at 8,283 lb (36.8 kN). Buckling gives little warning: watch the bow.

### 2. Standing free (closed-form rocking estimate only)

| height, ft (m) | tips at, deg, 1,000 lb (4.45 kN) loose | lagged | 2,000 lb (8.90 kN) loose | 2,000 lb (8.90 kN) lagged |
|---|---|---|---|---|
| 7 (2.13) | 3.3 | 22.3 | 3 | 4 |
| 8 (2.44) | 2.8 | 19.7 | 2.6 | 3.5 |
| 9 (2.74) | 2.4 | 17.6 | 2.2 | 3 |

**Reading.** One degree is about 1-5/8 in (41.3 mm) of lean in 8 ft (2.44 m). A tall jack that is not held at the top tips within a degree or two of that, so it is never rated to stand free. Lagging the plates raises the tipping lean at light load; it does not replace braces.

### 3. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi (10.00 MPa))

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41 (55.6) | 27.4 (0.122) | yes |
| 0.15 | 3,000 (13.3) | 61.5 (83.4) | 41 (0.182) | yes |
| 0.15 | 6,000 (26.7) | 123 (167) | 82.1 (0.365) | yes |
| 0.3 | 2,000 (8.90) | 77 (104) | 51.3 (0.228) | yes |
| 0.3 | 3,000 (13.3) | 116 (157) | 77 (0.343) | yes |
| 0.3 | 6,000 (26.7) | 231 (313) | 154 (0.685) | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,548 lb (29.1 kN). That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb (1.71 kN) sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb (13.5 kN) jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 24,800 in-lb (2,800 N-m) at the base and 5,449 in-lb (616 N-m) at the head to the tipping resistance under 3,040 lb (13.5 kN).

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

### 4. Column with bow, off-center load and the soft screw (AISC 360 H1 for pipe, NDS 15.4 for the post)

| height, ft (m) | allowable, lb (kN) | governed by | elastic buckling load, lb (kN) | bow at allowable, in (mm) | bow at 1,500 lb (6.67 kN), in (mm) | bow at 1,500 lb (6.67 kN) left on (creep 1.5), in (mm) |
|---|---|---|---|---|---|---|
| 7 (2.13) | 8,283 (36.8) | telescope: pin double shear | 41,998 (187) | 0.38 (9.7) | 0.23 (5.8) | - |
| 8 (2.44) | 7,100 (31.6) | column: buckling with bow, eccentricity and the soft screw | 29,851 (133) | 0.5 (12.7) | 0.3 (7.6) | - |
| 9 (2.74) | 5,828 (25.9) | column: buckling with bow, eccentricity and the soft screw | 21,729 (96.7) | 0.67 (17) | 0.42 (10.7) | - |

**Reading.** The column, not the screw or the bearing, sets the load at these heights. Initial bow is taken as length/500 plus the slop of the slip joint. A bow that keeps growing as load goes on is the warning to stop.

## Against the McIlhenny house demands

- Eave top-plate lift, a post every 4 ft (1.22 m), roof and ceiling only: 660 lb (2.94 kN) per post. Allowable 7,100 lb (31.6 kN) at 8 ft (2.44 m): meets it.
- A post every 8 ft (2.44 m), leading, with the wall hanging from the plate: 3,120 lb (13.9 kN) per post: meets it.

## Assumed

- 5/8 in (15.9 mm) A307 bolt as the pin
- inner pipe 58 in (1,473 mm) long, cross holes every 3 in (76.2 mm)

## What was checked for this build, and what was not

Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps on [`evidence.md`](../evidence.md). Nothing was load-tested.

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](../evidence.md#plumb) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Head plate bending under the beam](../evidence.md#head) | solid FE: `results/tables/fea_head_plate.csv`: 4 rows, finest mesh 0.0833 in (2.1 mm), up to 303,540 nodes |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](../evidence.md#wood) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](../evidence.md#threads) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Welds](../evidence.md#welds) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Lean, racking and tipping when the jack stands free](../evidence.md#lean) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [A beam whose underside is not level](../evidence.md#slope) | hand: `results/tables/tall_slope.csv`: 1 row<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](../evidence.md#buckling) | hand: `results/tables/cost_tall.csv`: 3 rows<br>model: `results/tables/cost_tall.csv`: 3 rows<br>solid FE: `results/tables/fea_ts_buckling.csv`: 2 rows, finest mesh 0.25 in (6.3 mm), up to 193,633 nodes, all ran to the end |
| [Pin through telescoping pipes (TS)](../evidence.md#pin) | solid FE: `results/tables/fea_ts_pin.csv`: 4 rows, finest mesh 0.045 in (1.1 mm), up to 292,000 nodes, 0 of 4 ran to the end of the load step |
| [Geometry and mass](../evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/TS/`](../../solidworks/parts/TS/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_ts_fused_buckling`, `osj_ts_head_plate`); results in [`solidworks/comparison/`](../../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level. Threads and welds are hand checks only, for every build.

## Changes that address the weak points

- Tack or shim the joint once the height is set to take out the slop between the pipes.
- Weld a tab with a 1/2 in (12.7 mm) hole at mid-height of the outer pipe for a 2x4 brace.
