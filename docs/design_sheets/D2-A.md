# D2-A: Telescoping jack: 2" in 2-1/2" pipe, 1/2 in (12.7 mm) pin resting on the outer rim

Source: Mother Earth News. Overall height at full extension: 42.4 in (1,077 mm).

**Verdict.** The 1/2 in (12.7 mm) A307 pin in double shear limits the jack to about 5.3 kip (23.6 kN), and the slip joint adds about 0.4 degree of built-in lean.

![D2-A](../../cad/img/D2-A.png)

CAD: [`cad/step/D2-A.step`](../../cad/step/D2-A.step) (with pad and beam for context), [`cad/step/D2-A_jack_only.step`](../../cad/step/D2-A_jack_only.step).

## Where it is safe

- Braced conditions up to about 5 kip (22.2 kN).
- Coarse height adjustment where a one-piece pipe cannot be cut to length.

## Where it is not

- Free-standing use with more than about 2 degrees of lean above 1.6 kip (7.12 kN).
- Resting the pin on the cut rim of the outer pipe for anything left in place.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,300 lb (23.6 kN)** (telescope: pin double shear) |
| free-standing, 0.5 degrees out of plumb | 4,220 lb (18.8 kN) |
| free-standing, 1 degree out of plumb | 2,920 lb (13.0 kN) |
| free-standing, 2 degrees out of plumb | 1,620 lb (7.21 kN) |
| free-standing, 3 degrees out of plumb | 440 lb (1.96 kN) |
| free-standing, 4 degrees out of plumb | 0 lb (0 N) |
| free-standing, 5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 1,980 lb (8.81 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 1,982 (8.82) | 1 | 1,982 (8.82) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| telescope: pin double shear | 10,603 (47.2) | 2 | 5,301 (23.6) | 0.5 in (12.7 mm) A307 pin |
| telescope: pin bearing on outer pipe rim | 11,894 (52.9) | 2 | 5,947 (26.5) | pin rests on the cut rim (two line contacts) |
| top: bearing on wood (side grain) | 13,210 (58.8) | - | 8,652 (38.5) | effective footprint 3.50 x 4.00 in (88.9 x 102 mm) (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.5) |
| telescope: pin bearing in inner pipe holes | 20,624 (91.7) | 2 | 10,312 (45.9) | - |
| screw: yield/buckling (K=2.0) | 18,125 (80.6) | 1.67 | 10,853 (48.3) | root dia 0.847 in (21.5 mm), free length 4.88 in (124 mm) |
| telescope: inner pipe column (K=2.1 on full height) | 18,379 (81.8) | 1.67 | 11,005 (49.0) | 2" Sch 40 |
| head plate: first yield in bending | 16,790 (74.7) | 1 | 16,790 (74.7) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in (12.7 mm), overhang 1.58 in (40.1 mm) |
| telescope: inner pipe net section at holes | 29,506 (131) | 1.67 | 17,669 (78.6) | - |
| body pipe: column, sway mode (K=2.1 on full height) | 35,657 (159) | 1.67 | 21,352 (95.0) | 2-1/2" Sch 40, KL = 89 in (2,261 mm) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 43,103 (192) | 2 | 21,552 (95.9) | 0.188 in (4.8 mm) effective leg, E6011 |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 (194) | 1.67 | 26,077 (116) | t = 0.5 in (12.7 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip (387 kN) |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) | seat area 0.88 in (22.4 mm)^2 |
| body pipe: column, top held (K=1.0) | 50,385 (224) | 1.67 | 30,171 (134) | KL = 42 in (1,067 mm) |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) | engaged length 0.88 in (22.4 mm), nut Fu 60 ksi (414 MPa) assumed |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 3.02 | - | 5.3 |
| 2,000 (8.90) | 2.84 | - | 4.5 |
| 3,000 (13.3) | 2.44 | 0.68 | 3.7 |
| 4,000 (17.8) | 2.02 | 0.59 | 3.1 |
| 6,000 (26.7) | 1.32 | 0.45 | 2.2 |
| 8,000 (35.6) | 0.86 | 0.36 | 1.5 |
| 10,000 (44.5) | 0.57 | 0.28 | 0.8 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.6 | 2.1 | 0.2 | -3.9 |
| 6,000 | 1.8 | 0.4 | -1.4 | -5 |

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
| body_pipe | A53-B | 2-1/2" Sch 40 x 24 long | 11.6 |
| inner_pipe | A53-B | 2" Sch 40 x 25 long, 0.562 holes at 6 in (152 mm) | 7.53 |
| pin | A307 | 0.5 in (12.7 mm) bolt x 6 long resting on outer pipe rim | 0.27 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 24 in (610 mm) outer, 25 in (635 mm) inner, extended 12 in (305 mm)
- 1/2 in (12.7 mm) A307 bolt as pin

## Changes that address the weak points

- Pin through both pipes (D2-B).
- A 5/8 in (15.9 mm) pin, or a 1/2 in (12.7 mm) Grade 8 bolt with the unthreaded shank in the shear planes.
- Keep at least 12 in (305 mm) of overlap between the pipes.
