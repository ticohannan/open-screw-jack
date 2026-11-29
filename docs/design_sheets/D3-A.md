# D3-A: Threaded-rod jack as first built: 3" pipe, 1-1/4"-7 rod, 4 x 1/4 plates

Source: Everlast forum. Overall height at full extension: 23.0 in (584 mm).

**Verdict.** The builder called the first ones under-engineered, and the numbers agree: a bare top nut crushes pine at about 2.3 kip (10.2 kN), and the 1/4 in (6.3 mm) cap plate on a 3 in (76.2 mm) pipe is the weak steel part.

![D3-A](../../cad/img/D3-A.png)

CAD: [`cad/step/D3-A.step`](../../cad/step/D3-A.step) (with pad and beam for context), [`cad/step/D3-A_jack_only.step`](../../cad/step/D3-A_jack_only.step).

## Where it is safe

- Inside a crib tower as a fine-adjustment screw under about 2 kip (8.90 kN), with a steel plate over the top nut.

## Where it is not

- Direct bearing of the top nut on wood.
- More than about 5 kip (22.2 kN) on the 1/4 in (6.3 mm) cap plate.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **2,320 lb (10.3 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 2,320 lb (10.3 kN) |
| free-standing, 1 degree out of plumb | 2,320 lb (10.3 kN) |
| free-standing, 2 degrees out of plumb | 2,320 lb (10.3 kN) |
| free-standing, 3 degrees out of plumb | 1,120 lb (4.98 kN) |
| free-standing, 4 degrees out of plumb | 620 lb (2.76 kN) |
| free-standing, 5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 3,570 lb (15.9 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 3,268 (14.5) | - | 2,324 (10.3) | effective footprint 2.00 x 1.73 in (50.8 x 43.9 mm) (nut 2.0 x 1.25) |
| threads: turning under load (wear/galling) | 3,567 (15.9) | 1 | 3,567 (15.9) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| cap plate: bending under the nut (yield line, simply supported edge) | 9,039 (40.2) | 1.67 | 5,413 (24.1) | t = 0.25 in (6.3 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 18.1 kip (80.5 kN) |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.25) |
| screw: yield/buckling (K=2.0) | 25,445 (113) | 1.67 | 15,236 (67.8) | root dia 1.075 in (27.3 mm), free length 9.25 in (235 mm) |
| cap plate: punching shear around the nut | 33,929 (151) | 1.5 | 22,619 (101) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 52,474 (233) | 2 | 26,237 (117) | 0.188 in (4.8 mm) effective leg, E6011 |
| body pipe: column, sway mode (K=2.1 on full height) | 66,770 (297) | 1.67 | 39,982 (178) | 3" Sch 40, KL = 48 in (1,219 mm) |
| body pipe: column, top held (K=1.0) | 71,440 (318) | 1.67 | 42,778 (190) | KL = 23 in (584 mm) |
| threads: stripping | 112,268 (499) | 2 | 56,134 (250) | engaged length 1.25 in (31.8 mm), nut Fu 60 ksi (414 MPa) assumed |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) | seat area 1.79 in (45.5 mm)^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 4.45 | - | 9.4 |
| 2,000 (8.90) | 3.65 | - | 7.9 |
| 3,000 (13.3) | 2.85 | - | 6.3 |
| 4,000 (17.8) | 2.63 | - | 5.4 |
| 6,000 (26.7) | 2.63 | - | 4.3 |
| 8,000 (35.6) | 2.3 | 0.61 | 3.2 |
| 10,000 (44.5) | 1.78 | 0.61 | 2 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 5.9 | 4.2 | 2.5 | -1 |
| 6,000 | 3.7 | 2.1 | 0.3 | -3.2 |

## Cap plate check by solid FEA

- von Mises in the plate: 3,257 psi (22.5 MPa) per kip; first yield at 11,050 lb (49.2 kN).
- Hand formulas: yield line 9,040 lb (40.2 kN) (simply supported) to 18,080 lb (80.4 kN) (clamped); punching shear 33,930 lb (151 kN).
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 27,140 lb (121 kN).

![cap plate stress](../../results/figs/L3_cap_D3-A.png)

## Turning effort

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on 18 in (457 mm) wrench, lb (kN) | screw von Mises, psi (MPa) | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41.3359 (56.0) | 27.5572 (0.123) | 2,821 (19.5) | True |
| 0.15 | 4,000 (17.8) | 82.6717 (112) | 55.1145 (0.245) | 5,641 (38.9) | True |
| 0.15 | 6,000 (26.7) | 124 (168) | 82.6717 (0.368) | 8,462 (58.3) | True |
| 0.3 | 2,000 (8.90) | 79.1148 (107) | 52.7432 (0.235) | 3,899 (26.9) | True |
| 0.3 | 4,000 (17.8) | 158 (214) | 105 (0.467) | 7,797 (53.8) | True |
| 0.3 | 6,000 (26.7) | 237 (321) | 158 (0.703) | 11,696 (80.6) | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 4 x 4 x 0.25 plate | 1.13 |
| body_pipe | A53-B | 3" Sch 40 x 12 long | 7.58 |
| cap_plate | A36 | 4 x 4 x 0.25 plate, 1.312 hole | 1.04 |
| jacking_nut | steel | 1-1/4"-7 UNC heavy hex nut, 1.25 tall | 0.79 |
| jack_screw | LCROD | 1-1/4"-7 UNC rod x 13.5 long | 4.7 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.4 |
| head_nut | steel | 1-1/4"-7 UNC nut welded flush with the screw end | 0.79 |

## Assumed where the source is silent

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- 12 in (305 mm) pipe, 8 in (203 mm) rod exposed
- welded top nut is the head

## Changes that address the weak points

- A 3/8 to 1/2 in (12.7 mm) cap plate, a wider base and a head plate (D3-B).
