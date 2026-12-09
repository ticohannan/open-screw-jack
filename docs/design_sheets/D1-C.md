# D1-C: Welded pipe jack, heavy build, second nut as the head (no top plate)

Source: Mother Earth News. Overall height at full extension: 18.8 in (478 mm).

**Verdict.** Do not use against wood. A bare nut as the head has under 2 square inches of bearing and crushes pine at about 1.4 kip (6.23 kN) allowable.

![D1-C](../../cad/img/D1-C.png)

CAD: [`cad/step/D1-C.step`](../../cad/step/D1-C.step) (with pad and beam for context), [`cad/step/D1-C_jack_only.step`](../../cad/step/D1-C_jack_only.step).

## Where it is safe

- Only against steel, or with a separate steel plate at least 4 x 4 x 1/2 between the nut and the wood (which makes it D1-B).

## Where it is not

- Direct bearing on any lumber.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **1,380 lb (6.14 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 1,380 lb (6.14 kN) |
| free-standing, 1 degree out of plumb | 1,380 lb (6.14 kN) |
| free-standing, 2 degrees out of plumb | 1,380 lb (6.14 kN) |
| free-standing, 3 degrees out of plumb | 550 lb (2.45 kN) |
| free-standing, 4 degrees out of plumb | 240 lb (1.07 kN) |
| free-standing, 5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 1,980 lb (8.81 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 1,839 (8.18) | - | 1,376 (6.12) | effective footprint 1.50 x 1.30 in (38.1 x 33 mm) (nut 1.5 x 0.875) |
| threads: turning under load (wear/galling) | 1,982 (8.82) | 1 | 1,982 (8.82) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.5) |
| screw: yield/buckling (K=2.0) | 18,125 (80.6) | 1.67 | 10,853 (48.3) | root dia 0.847 in (21.5 mm), free length 4.88 in (124 mm) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 29,245 (130) | 2 | 14,623 (65.0) | 0.154 in (3.9 mm) effective leg, E6011 |
| body pipe: column, sway mode (K=2.1 on full height) | 30,956 (138) | 1.67 | 18,537 (82.5) | 2" Sch 40, KL = 39 in (991 mm) |
| body pipe: column, top held (K=1.0) | 34,149 (152) | 1.67 | 20,448 (91.0) | KL = 19 in (483 mm) |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 (194) | 1.67 | 26,077 (116) | t = 0.5 in (12.7 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip (387 kN) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) | seat area 0.88 in (22.4 mm)^2 |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) | engaged length 0.88 in (22.4 mm), nut Fu 60 ksi (414 MPa) assumed |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 3.49 | - | 10 |
| 2,000 (8.90) | 2.4 | - | 8 |
| 3,000 (13.3) | 2.4 | - | 7.4 |
| 4,000 (17.8) | 2.4 | - | 6.8 |
| 6,000 (26.7) | 1.77 | 0.36 | 5.4 |
| 8,000 (35.6) | 1.23 | 0.31 | 4 |
| 10,000 (44.5) | 0.88 | 0.26 | 2.6 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 7.1 | 5.5 | 3.7 | 0.2 |
| 6,000 | 4.9 | 3.3 | 1.5 | -2 |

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
| head_nut | steel | 1"-8 UNC nut welded flush with the screw end | 0.29 |

## Assumed where the source is silent

- 1"-8 UNC
- A307 hex bolt

## Changes that address the weak points

- Weld on or insert a 4 x 4 x 1/2 head plate.
