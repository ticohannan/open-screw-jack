# M1-H: Proposed: as M1-F with a 4 x 8 x 3/4 head plate laid along the beam

Source: this study. Overall height at full extension: 20.0 in (508 mm).

**Verdict.** Proposed build for the heaviest piers: the 4 x 8 x 3/4 head plate spreads the load along the beam, so the allowable rises to about 15 kip (66.7 kN) and the screw becomes the next limit.

![M1-H](../../cad/img/M1-H.png)

CAD: [`cad/step/M1-H.step`](../../cad/step/M1-H.step) (with pad and beam for context), [`cad/step/M1-H_jack_only.step`](../../cad/step/M1-H_jack_only.step).

## Where it is safe

- Holding perimeter and bearing-wall piers.
- Free-standing holds to about 5 kip (22.2 kN) where a couple of degrees of lean cannot be ruled out.

## Where it is not

- Leaving it racked: re-plumb rather than force it.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **14,810 lb (65.9 kN)** (screw: yield/buckling (K=2.0)) |
| free-standing, 0.5 degrees out of plumb | 8,690 lb (38.7 kN) |
| free-standing, 1 degree out of plumb | 7,340 lb (32.6 kN) |
| free-standing, 2 degrees out of plumb | 5,190 lb (23.1 kN) |
| free-standing, 3 degrees out of plumb | 3,900 lb (17.3 kN) |
| free-standing, 4 degrees out of plumb | 3,090 lb (13.7 kN) |
| free-standing, 5 degrees out of plumb | 2,550 lb (11.3 kN) |
| free-standing, 7.5 degrees out of plumb | 1,770 lb (7.87 kN) |
| free-standing, 10 degrees out of plumb | 1,180 lb (5.25 kN) |
| turning the screw under load | 3,270 lb (14.5 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 3,274 (14.6) | 1 | 3,274 (14.6) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| screw: yield/buckling (K=2.0) | 24,732 (110) | 1.67 | 14,809 (65.9) | root dia 0.999 in (25.4 mm), free length 6.25 in (159 mm) |
| top: bearing on wood (side grain) | 24,938 (111) | - | 14,933 (66.4) | effective footprint 3.50 x 7.55 in (88.9 x 192 mm) (plate 8 x 0.75) |
| base: bearing on wood block (side grain) | 33,968 (151) | - | 20,340 (90.5) | effective footprint 6.00 x 6.00 in (152 x 152 mm) (plate 6 x 0.5) |
| cap plate: bending under the nut (yield line, simply supported edge) | 36,158 (161) | 1.67 | 21,651 (96.3) | t = 0.5 in (12.7 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 72.3 kip (322 kN) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 61,219 (272) | 2 | 30,610 (136) | 0.188 in (4.8 mm) effective leg, E7018 |
| head plate: first yield in bending | 33,035 (147) | 1 | 33,035 (147) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.75 in (19 mm), overhang 3.28 in (83.3 mm) |
| body pipe: column, sway mode (K=2.1 on full height) | 68,209 (303) | 1.67 | 40,843 (182) | 3" Sch 40, KL = 42 in (1,067 mm) |
| body pipe: column, top held (K=1.0) | 71,786 (319) | 1.67 | 42,986 (191) | KL = 20 in (508 mm) |
| threads: stripping | 90,257 (401) | 2 | 45,128 (201) | engaged length 1.25 in (31.8 mm), nut Fu 60 ksi (414 MPa) assumed |
| cap plate: punching shear around the nut | 67,858 (302) | 1.5 | 45,239 (201) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) | seat area 1.79 in (45.5 mm)^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 12.82 | - | 20.4 |
| 2,000 (8.90) | 12.39 | - | 19.4 |
| 3,000 (13.3) | 9.85 | 0.66 | 18.5 |
| 4,000 (17.8) | 8.23 | 0.41 | 17.6 |
| 6,000 (26.7) | 5.33 | 0.26 | 15.8 |
| 8,000 (35.6) | 3.82 | 0.2 | 14 |
| 10,000 (44.5) | 2.88 | 0.15 | 12.5 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.5 | 17.6 | 16 | 12.6 |
| 6,000 | 15.7 | 14.7 | 13.1 | 9.6 |

## Turning effort

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on 18 in (457 mm) wrench, lb (kN) | screw von Mises, psi (MPa) | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 41.0306 (55.6) | 27.3537 (0.122) | 3,342 (23.0) | True |
| 0.15 | 4,000 (17.8) | 82.0612 (111) | 54.7074 (0.243) | 6,684 (46.1) | True |
| 0.15 | 6,000 (26.7) | 123 (167) | 82.0612 (0.365) | 10,026 (69.1) | True |
| 0.3 | 2,000 (8.90) | 77.0182 (104) | 51.3455 (0.228) | 4,561 (31.4) | True |
| 0.3 | 4,000 (17.8) | 154 (209) | 103 (0.458) | 9,123 (62.9) | True |
| 0.3 | 6,000 (26.7) | 231 (313) | 154 (0.685) | 13,684 (94.3) | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 6 x 6 x 0.5 plate | 5.1 |
| body_pipe | A53-B | 3" Sch 40 x 12 long | 7.58 |
| cap_plate | A36 | 4.5 x 4.5 x 0.5 plate, 1.312 hole | 2.68 |
| guide_sleeve | A53-B | 1-1/4" Sch 80 x 5 guide sleeve (ID 1.278) | 1.25 |
| jacking_nut | steel | 1-1/4"-5 Acme heavy hex nut, 1.25 tall | 0.79 |
| jack_screw | ACME-LC | 1-1/4"-5 Acme rod x 12.8 long | 4.44 |
| stop_nut | steel | 1.75 od x 1/4 round collar welded to the bottom of the screw (over-travel stop) | 0.08 |
| head_plate | A36 | 8 x 4 x 0.75 head plate welded to the screw | 6.81 |

## Changes that address the weak points

- A second nut tack-welded to the first doubles the load the screw may be turned under.
- S1 is this design with a 1-1/2 in (38.1 mm) Acme screw on a 2 in (50.8 mm) pipe: more sideways capacity, less weight.
