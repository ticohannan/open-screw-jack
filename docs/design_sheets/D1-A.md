# D1-A: Welded pipe jack, minimum build: 2" pipe, 3 x 1/4 plates, 1"-8 bolt

Source: Mother Earth News. Overall height at full extension: 17.6 in (447 mm).

**Verdict.** Light duty. The 3 in (76.2 mm) plates crush pine at about 5.7 kip (25.4 kN) and the 1/4 in (6.3 mm) head plate is at the limit of what it can spread. Fine for interior floor piers when plumb.

![D1-A](../../cad/img/D1-A.png)

CAD: [`cad/step/D1-A.step`](../../cad/step/D1-A.step) (with pad and beam for context), [`cad/step/D1-A_jack_only.step`](../../cad/step/D1-A_jack_only.step).

## Where it is safe

- Holding interior floor-beam piers up to about 2.5 kip (11.1 kN), on a solid pad, with the house otherwise supported.
- Up to about 5.5 kip (24.5 kN) only where the beam cannot move sideways.

## Where it is not

- Perimeter or bearing-wall piers when free-standing.
- Turning the nut under more than about 2 kip (8.90 kN): lift with a bottle jack first.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,110 lb (22.7 kN)** (head plate: first yield in bending) |
| free-standing, 0.5 degrees out of plumb | 3,190 lb (14.2 kN) |
| free-standing, 1 degree out of plumb | 3,020 lb (13.4 kN) |
| free-standing, 2 degrees out of plumb | 2,680 lb (11.9 kN) |
| free-standing, 3 degrees out of plumb | 2,330 lb (10.4 kN) |
| free-standing, 4 degrees out of plumb | 1,980 lb (8.81 kN) |
| free-standing, 5 degrees out of plumb | 1,580 lb (7.03 kN) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 1,980 lb (8.81 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 1,982 (8.82) | 1 | 1,982 (8.82) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| head plate: first yield in bending | 5,112 (22.7) | 1 | 5,112 (22.7) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.25 in (6.3 mm), overhang 1.07 in (27.2 mm) |
| top: bearing on wood (side grain) | 8,401 (37.4) | - | 5,663 (25.2) | effective footprint 2.98 x 2.98 in (75.7 x 75.7 mm) (plate 3 x 0.25) |
| base: bearing on wood block (side grain) | 8,492 (37.8) | - | 5,721 (25.4) | effective footprint 3.00 x 3.00 in (76.2 x 76.2 mm) (plate 3 x 0.25) |
| cap plate: bending under the nut (yield line, simply supported edge) | 10,887 (48.4) | 1.67 | 6,519 (29.0) | t = 0.25 in (6.3 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 21.8 kip (97.0 kN) |
| screw: yield/buckling (K=2.0) | 18,125 (80.6) | 1.67 | 10,853 (48.3) | root dia 0.847 in (21.5 mm), free length 4.88 in (124 mm) |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 29,245 (130) | 2 | 14,623 (65.0) | 0.154 in (3.9 mm) effective leg, E6011 |
| cap plate: punching shear around the nut | 25,447 (113) | 1.5 | 16,965 (75.5) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| body pipe: column, sway mode (K=2.1 on full height) | 31,417 (140) | 1.67 | 18,813 (83.7) | 2" Sch 40, KL = 37 in (940 mm) |
| body pipe: column, top held (K=1.0) | 34,263 (152) | 1.67 | 20,517 (91.3) | KL = 18 in (457 mm) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) | seat area 0.88 in (22.4 mm)^2 |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) | engaged length 0.88 in (22.4 mm), nut Fu 60 ksi (414 MPa) assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 6.68 | - | 12 |
| 2,000 (8.90) | 6.11 | 1.17 | 10 |
| 3,000 (13.3) | 5.54 | 0.77 | 8.1 |
| 4,000 (17.8) | 4.97 | 0.71 | 6.2 |
| 6,000 (26.7) | 2.81 | 0.66 | 2.8 |
| 8,000 (35.6) | 0.46 | - | 0.4 |
| 10,000 (44.5) | 0 | - | 0 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8 | 7.3 | 5.7 | 2.2 |
| 6,000 | 2.7 | 1.4 | -0.2 | -3.7 |

## Cap plate check by solid FEA

- von Mises in the plate: 3,260 psi (22.5 MPa) per kip; first yield at 11,040 lb (49.1 kN).
- Hand formulas: yield line 10,890 lb (48.4 kN) (simply supported) to 21,770 lb (96.8 kN) (clamped); punching shear 25,450 lb (113 kN).
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 24,370 lb (108 kN).

![cap plate stress](../../results/figs/L3_cap_D1-A.png)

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
| base_plate | A36 | 3 x 3 x 0.25 plate | 0.64 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 3 x 3 x 0.25 plate, 1.062 hole | 0.58 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 3 x 3 x 0.25 head plate welded to the screw | 0.64 |

## Assumed where the source is silent

- 1"-8 UNC taken for the article's '10 threads per inch'
- A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in (152 mm) bolt has only about 2-1/4 in (57.1 mm) of thread
- 12 in (305 mm) pipe
- 3/16 fillet, E6011

## Changes that address the weak points

- 4 x 4 x 1/2 cap and head plates (this is D1-B).
- A 6 x 6 x 1/2 base (this is M2).
