# D3-B: Threaded-rod jack with the wider base added: 6 x 3/8 base, 4 x 3/8 head plate

Source: Everlast forum. Overall height at full extension: 22.4 in (569 mm).

**Verdict.** With the wider base and a head plate this is a sound hold-only jack to about 8.6 kip (38.3 kN). The 1-1/4 in (31.8 mm) rod is strong, but 8 in (203 mm) of it exposed starts to yield in bending near half a degree of racking at 5 kip (22.2 kN).

![D3-B](../../cad/img/D3-B.png)

CAD: [`cad/step/D3-B.step`](../../cad/step/D3-B.step) (with pad and beam for context), [`cad/step/D3-B_jack_only.step`](../../cad/step/D3-B_jack_only.step).

## Where it is safe

- Holding piers to about 6 kip (26.7 kN) on a pad or crib when braced.
- Free-standing to about 4.6 kip (20.5 kN) at 2 degrees of lean.

## Where it is not

- Running the rod out 8 in (203 mm) when a taller pipe would do.
- Turning the rod under more than about 3.5 kip (15.6 kN).

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **8,650 lb (38.5 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 8,650 lb (38.5 kN) |
| free-standing, 1 degree out of plumb | 6,000 lb (26.7 kN) |
| free-standing, 2 degrees out of plumb | 4,630 lb (20.6 kN) |
| free-standing, 3 degrees out of plumb | 3,880 lb (17.3 kN) |
| free-standing, 4 degrees out of plumb | 3,200 lb (14.2 kN) |
| free-standing, 5 degrees out of plumb | 2,390 lb (10.6 kN) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 3,570 lb (15.9 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 3,567 (15.9) | 1 | 3,567 (15.9) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| top: bearing on wood (side grain) | 13,210 (58.8) | - | 8,652 (38.5) | effective footprint 3.50 x 4.00 in (88.9 x 102 mm) (plate 4 x 0.375) |
| head plate: first yield in bending | 10,975 (48.8) | 1 | 10,975 (48.8) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.375 in (9.5 mm), overhang 1.46 in (37.1 mm) |
| cap plate: bending under the nut (yield line, simply supported edge) | 20,339 (90.5) | 1.67 | 12,179 (54.2) | t = 0.375 in (9.5 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 40.7 kip (181 kN) |
| screw: yield/buckling (K=2.0) | 25,445 (113) | 1.67 | 15,236 (67.8) | root dia 1.075 in (27.3 mm), free length 9.25 in (235 mm) |
| base: bearing on wood block (side grain) | 33,968 (151) | - | 20,340 (90.5) | effective footprint 6.00 x 6.00 in (152 x 152 mm) (plate 6 x 0.375) |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 52,474 (233) | 2 | 26,237 (117) | 0.188 in (4.8 mm) effective leg, E6011 |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| body pipe: column, sway mode (K=2.1 on full height) | 67,083 (298) | 1.67 | 40,170 (179) | 3" Sch 40, KL = 47 in (1,194 mm) |
| body pipe: column, top held (K=1.0) | 71,516 (318) | 1.67 | 42,824 (190) | KL = 22 in (559 mm) |
| threads: stripping | 112,268 (499) | 2 | 56,134 (250) | engaged length 1.25 in (31.8 mm), nut Fu 60 ksi (414 MPa) assumed |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) | seat area 1.79 in (45.5 mm)^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 6.67 | - | 17.7 |
| 2,000 (8.90) | 6.34 | - | 16.7 |
| 3,000 (13.3) | 6 | - | 15.8 |
| 4,000 (17.8) | 5.67 | 0.77 | 15 |
| 6,000 (26.7) | 4.99 | 0.36 | 13.4 |
| 8,000 (35.6) | 4 | 0.2 | 11.7 |
| 10,000 (44.5) | 2.82 | 0.2 | 9.6 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 15.8 | 14.7 | 13 | 9.5 |
| 6,000 | 13.2 | 11.8 | 10.1 | 6.6 |

## Cap plate check by solid FEA

- von Mises in the plate: 2,069 psi (14.3 MPa) per kip; first yield at 17,400 lb (77.4 kN).
- Hand formulas: yield line 20,340 lb (90.5 kN) (simply supported) to 40,680 lb (181 kN) (clamped); punching shear 50,890 lb (226 kN).
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 43,320 lb (193 kN).

![cap plate stress](../../results/figs/L3_cap_D3-B.png)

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
| base_plate | A36 | 6 x 6 x 0.375 plate | 3.83 |
| body_pipe | A53-B | 3" Sch 40 x 12 long | 7.58 |
| cap_plate | A36 | 4 x 4 x 0.375 plate, 1.312 hole | 1.56 |
| jacking_nut | steel | 1-1/4"-7 UNC heavy hex nut, 1.25 tall | 0.79 |
| jack_screw | LCROD | 1-1/4"-7 UNC rod x 13.6 long | 4.74 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.4 |
| head_plate | A36 | 4 x 4 x 0.375 head plate welded to the screw | 1.7 |

## Assumed where the source is silent

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- loose 4 x 3/8 plate on the welded top nut

## Changes that address the weak points

- A 1/2 in (12.7 mm) cap plate.
- A guide sleeve under the cap plate so the rod cannot rock on its nut (M1).
