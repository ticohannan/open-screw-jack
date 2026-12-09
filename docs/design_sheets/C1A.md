# C1A: Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts

Source: this study (design search). Overall height at full extension: 18.6 in (472 mm).

**Verdict.** C1 with its 1 in (25.4 mm) all-thread and coupling nut swapped for a 1-1/4 in (31.8 mm) Acme screw in two stacked heavy hex nuts. Same pipe, plates and head. It costs a little less than C1 at Zoro's 12-pack nut price and stands a third more sideways load, so it is now the first cost pick. Calculated, not tested.

![C1A](../../cad/img/C1A.png)

CAD: [`cad/step/C1A.step`](../../cad/step/C1A.step) (with pad and beam for context), [`cad/step/C1A_jack_only.step`](../../cad/step/C1A_jack_only.step).

## Where it is safe

- Lifting and holding the McIlhenny piers (about 3 kip (13.3 kN) each, up to 6 kip (26.7 kN) when leading) with the house braced or cribbed.
- Free-standing to about 4.8 kip (21.4 kN) at 2 degrees of lean.

## Where it is not

- A single 2x joist on edge above about 3.9 kip (17.3 kN): use a spreader.
- B7 alloy Acme rod: it needs preheat to weld the stop nut. Buy plain low-carbon rod.
- More than 3 in (76.2 mm) of screw exposed.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **9,200 lb (40.9 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 5,710 lb (25.4 kN) |
| free-standing, 1 degree out of plumb | 5,420 lb (24.1 kN) |
| free-standing, 2 degrees out of plumb | 4,830 lb (21.5 kN) |
| free-standing, 3 degrees out of plumb | 4,130 lb (18.4 kN) |
| free-standing, 4 degrees out of plumb | 3,370 lb (15.0 kN) |
| free-standing, 5 degrees out of plumb | 2,770 lb (12.3 kN) |
| free-standing, 7.5 degrees out of plumb | 960 lb (4.27 kN) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 6,550 lb (29.1 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 6,548 (29.1) | 1 | 6,548 (29.1) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| top: bearing on wood (side grain) | 14,120 (62.8) | - | 9,197 (40.9) | effective footprint 3.50 x 4.28 in (88.9 x 109 mm) (plate 4 x 0.375) |
| head plate: first yield in bending | 9,349 (41.6) | 1 | 9,349 (41.6) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.375 in (9.5 mm), overhang 1.64 in (41.7 mm) |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.375) |
| screw: yield/buckling (K=2.0) | 25,478 (113) | 1.67 | 15,257 (67.9) | root dia 0.999 in (25.4 mm), free length 5.50 in (140 mm) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 34,120 (152) | 2 | 17,060 (75.9) | 0.154 in (3.9 mm) effective leg, E7018 |
| body pipe: column, sway mode (K=2.1 on full height) | 31,009 (138) | 1.67 | 18,568 (82.6) | 2" Sch 40, KL = 39 in (991 mm) |
| body pipe: column, top held (K=1.0) | 34,162 (152) | 1.67 | 20,456 (91.0) | KL = 19 in (483 mm) |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) | seat area 1.79 in (45.5 mm)^2 |
| threads: stripping | 180,513 (803) | 2 | 90,257 (401) | engaged length 2.50 in (63.5 mm), nut Fu 60 ksi (414 MPa) assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 8.03 | - | 15.9 |
| 2,000 (8.90) | 7.65 | - | 14.6 |
| 3,000 (13.3) | 7.28 | 0.82 | 13.2 |
| 4,000 (17.8) | 6.9 | 0.61 | 11.8 |
| 6,000 (26.7) | 5.84 | 0.51 | 9.1 |
| 8,000 (35.6) | 4.22 | 0.41 | 6.5 |
| 10,000 (44.5) | 3.18 | 0.41 | 4.3 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 13.1 | 12.3 | 10.7 | 7.3 |
| 6,000 | 9 | 8.2 | 6.6 | 3.2 |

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
| base_plate | A36 | 4 x 4 x 0.375 plate | 1.7 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 4 x 4 x 0.375 plate, 1.312 hole | 1.56 |
| jacking_nut | steel | 1-1/4"-5 Acme heavy hex nut, lower of two | 0.79 |
| jacking_nut_2 | steel | 1-1/4"-5 Acme heavy hex nut, upper of two, tack-welded to the lower | 0.79 |
| jack_screw | ACME-LC | 1-1/4"-5 Acme rod x 9.9 long | 3.44 |
| stop_nut | steel | 1.75 od x 1/4 round collar welded to the bottom of the screw (over-travel stop) | 0.08 |
| head_plate | A36 | 4 x 6 x 0.375 head plate welded to the screw | 2.52 |

## Assumed where the source is silent

- two 1-1/4 in-5 Acme heavy hex nuts, 2 in (50.8 mm) across flats, 1-1/4 in (31.8 mm) thick each, plain Grade 5 (Zoro G222604021, sold in 12s)
- low-carbon Acme rod at 36 ksi (248 MPa) yield; not B7 alloy rod, which needs preheat to weld

## Changes that address the weak points

- The strength build (S1) where a jack may have to stand alone under a heavy pier.
- C1 if the 12-pack of nuts is out of stock and the only single nut is the maker's ($20).
