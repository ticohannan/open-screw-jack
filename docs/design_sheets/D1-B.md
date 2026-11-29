# D1-B: Welded pipe jack, heavy build: 2" pipe, 4 x 1/2 plates, 1"-8 bolt

Source: Mother Earth News. Overall height at full extension: 18.4 in (467 mm).

**Verdict.** The best of the as-published builds. About 8.6 kip (38.3 kN) against a 4x beam when the house is braced; about 3.7 kip (16.5 kN) if it has to stand on its own at 2 degrees of lean.

![D1-B](../../cad/img/D1-B.png)

CAD: [`cad/step/D1-B.step`](../../cad/step/D1-B.step) (with pad and beam for context), [`cad/step/D1-B_jack_only.step`](../../cad/step/D1-B_jack_only.step).

## Where it is safe

- Holding typical piers (up to about 3.5 kip (15.6 kN)) on a wood pad or solid block, free-standing with up to 2 degrees of lean.
- Holding up to about 8.6 kip (38.3 kN) only where the beam cannot move sideways.

## Where it is not

- Lifting by turning the nut above about 2 kip (8.90 kN) (V-thread galling).
- Standing on a single 4x4 block or an in-line stack of blocks when free-standing.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **8,650 lb (38.5 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 5,460 lb (24.3 kN) |
| free-standing, 1 degree out of plumb | 4,920 lb (21.9 kN) |
| free-standing, 2 degrees out of plumb | 3,670 lb (16.3 kN) |
| free-standing, 3 degrees out of plumb | 2,700 lb (12.0 kN) |
| free-standing, 4 degrees out of plumb | 2,130 lb (9.47 kN) |
| free-standing, 5 degrees out of plumb | 1,630 lb (7.25 kN) |
| free-standing, 7.5 degrees out of plumb | 240 lb (1.07 kN) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 1,980 lb (8.81 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 1,982 (8.82) | 1 | 1,982 (8.82) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| top: bearing on wood (side grain) | 13,210 (58.8) | - | 8,652 (38.5) | effective footprint 3.50 x 4.00 in (88.9 x 102 mm) (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.5) |
| screw: yield/buckling (K=2.0) | 18,125 (80.6) | 1.67 | 10,853 (48.3) | root dia 0.847 in (21.5 mm), free length 4.88 in (124 mm) |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 29,245 (130) | 2 | 14,623 (65.0) | 0.154 in (3.9 mm) effective leg, E6011 |
| head plate: first yield in bending | 16,790 (74.7) | 1 | 16,790 (74.7) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in (12.7 mm), overhang 1.58 in (40.1 mm) |
| body pipe: column, sway mode (K=2.1 on full height) | 31,112 (138) | 1.67 | 18,630 (82.9) | 2" Sch 40, KL = 39 in (991 mm) |
| body pipe: column, top held (K=1.0) | 34,188 (152) | 1.67 | 20,472 (91.1) | KL = 18 in (457 mm) |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 (194) | 1.67 | 26,077 (116) | t = 0.5 in (12.7 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip (387 kN) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) | seat area 0.88 in (22.4 mm)^2 |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) | engaged length 0.88 in (22.4 mm), nut Fu 60 ksi (414 MPa) assumed |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 7.34 | - | 16 |
| 2,000 (8.90) | 6.94 | 0.66 | 14.3 |
| 3,000 (13.3) | 6.02 | 0.51 | 12.6 |
| 4,000 (17.8) | 5.05 | 0.41 | 10.7 |
| 6,000 (26.7) | 3.45 | 0.31 | 7.9 |
| 8,000 (35.6) | 2.39 | 0.26 | 5.8 |
| 10,000 (44.5) | 1.72 | 0.2 | 3.9 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 12.4 | 12.1 | 10.7 | 7.3 |
| 6,000 | 7.9 | 6.6 | 4.9 | 1.4 |

## Cap plate check by solid FEA

- von Mises in the plate: 1,512 psi (10.4 MPa) per kip; first yield at 23,810 lb (106 kN).
- Hand formulas: yield line 43,550 lb (194 kN) (simply supported) to 87,100 lb (387 kN) (clamped); punching shear 50,890 lb (226 kN).

![cap plate stress](../../results/figs/L3_cap_D1-B.png)

## Turning effort

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on 18 in (457 mm) wrench, lb (kN) | screw von Mises, psi (MPa) | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 32.7185 (44.4) | 21.8123 (0.0970) | 4,594 (31.7) | True |
| 0.15 | 4,000 (17.8) | 65.437 (88.7) | 43.6247 (0.194) | 9,189 (63.4) | True |
| 0.15 | 6,000 (26.7) | 98.1555 (133) | 65.437 (0.291) | 13,783 (95.0) | True |
| 0.3 | 2,000 (8.90) | 62.3252 (84.5) | 41.5501 (0.185) | 6,367 (43.9) | True |
| 0.3 | 4,000 (17.8) | 125 (169) | 83.1002 (0.370) | 12,735 (87.8) | True |
| 0.3 | 6,000 (26.7) | 187 (254) | 125 (0.556) | 19,102 (132) | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 4 x 4 x 0.5 plate | 2.27 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 1"-8 UNC
- A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in (152 mm) bolt has only about 2-1/4 in (57.1 mm) of thread
- 12 in (305 mm) pipe

## Changes that address the weak points

- A stouter screw held in a guide (M1-F) is what raises sideways resistance: here the 1 in (25.4 mm) bolt hinging at the nut and at the head, not the base plate, is the limit above about 2 kip (8.90 kN).
- A wider base alone (M2) gains only a few percent.
- Keep the exposed screw to 3 in (76.2 mm) or less: the welded head plate bends the screw at well under 1 degree of racking.
