# D2-B: Telescoping jack: 2-1/2" in 3" pipe, pinned through both pipes

Source: Mother Earth News (editor's variant). Overall height at full extension: 42.4 in (1,077 mm).

**Verdict.** As D2-A but pinned through both pipes, so there is no rim bearing; the pin still limits it to about 5.3 kip (23.6 kN). The looser 2-1/2 in (63.5 mm) 3 in (76.2 mm) fit adds about 0.9 degree of built-in lean.

![D2-B](../../cad/img/D2-B.png)

CAD: [`cad/step/D2-B.step`](../../cad/step/D2-B.step) (with pad and beam for context), [`cad/step/D2-B_jack_only.step`](../../cad/step/D2-B_jack_only.step).

## Where it is safe

- Braced conditions up to about 5 kip (22.2 kN).

## Where it is not

- Free-standing use beyond 2 degrees of lean above about 1.4 kip (6.23 kN).

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,300 lb (23.6 kN)** (telescope: pin double shear) |
| free-standing, 0.5 degrees out of plumb | 3,700 lb (16.5 kN) |
| free-standing, 1 degree out of plumb | 2,620 lb (11.7 kN) |
| free-standing, 2 degrees out of plumb | 1,450 lb (6.45 kN) |
| free-standing, 3 degrees out of plumb | 0 lb (0 N) |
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
| top: bearing on wood (side grain) | 13,210 (58.8) | - | 8,652 (38.5) | effective footprint 3.50 x 4.00 in (88.9 x 102 mm) (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.5) |
| screw: yield/buckling (K=2.0) | 18,125 (80.6) | 1.67 | 10,853 (48.3) | root dia 0.847 in (21.5 mm), free length 4.88 in (124 mm) |
| telescope: pin bearing in inner pipe holes | 27,186 (121) | 2 | 13,593 (60.5) | - |
| telescope: pin bearing in outer pipe holes | 28,927 (129) | 2 | 14,463 (64.3) | - |
| head plate: first yield in bending | 16,790 (74.7) | 1 | 16,790 (74.7) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in (12.7 mm), overhang 1.58 in (40.1 mm) |
| cap plate: bending under the nut (yield line, simply supported edge) | 32,231 (143) | 1.67 | 19,300 (85.9) | t = 0.5 in (12.7 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 64.5 kip (287 kN) |
| telescope: inner pipe column (K=2.1 on full height) | 35,657 (159) | 1.67 | 21,352 (95.0) | 2-1/2" Sch 40 |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 52,474 (233) | 2 | 26,237 (117) | 0.188 in (4.8 mm) effective leg, E6011 |
| nut seat: bearing on cap plate | 57,057 (254) | 2 | 28,528 (127) | seat area 0.88 in (22.4 mm)^2 |
| telescope: inner pipe net section at holes | 48,328 (215) | 1.67 | 28,939 (129) | - |
| threads: stripping | 64,177 (285) | 2 | 32,088 (143) | engaged length 0.88 in (22.4 mm), nut Fu 60 ksi (414 MPa) assumed |
| body pipe: column, sway mode (K=2.1 on full height) | 54,157 (241) | 1.67 | 32,429 (144) | 3" Sch 40, KL = 89 in (2,261 mm) |
| cap plate: punching shear around the nut | 50,894 (226) | 1.5 | 33,929 (151) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| body pipe: column, top held (K=1.0) | 68,128 (303) | 1.67 | 40,795 (181) | KL = 42 in (1,067 mm) |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 2.84 | - | 5 |
| 2,000 (8.90) | 2.66 | 1.04 | 4.2 |
| 3,000 (13.3) | 2.26 | 0.69 | 3.4 |
| 4,000 (17.8) | 1.84 | 0.6 | 2.8 |
| 6,000 (26.7) | 1.14 | 0.47 | 1.9 |
| 8,000 (35.6) | 0.68 | 0.34 | 1.2 |
| 10,000 (44.5) | 0.39 | 0.27 | 0.5 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.4 | 1.9 | -0.1 | -4.1 |
| 6,000 | 1.5 | 0.1 | -1.7 | -5.2 |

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
| body_pipe | A53-B | 3" Sch 40 x 24 long | 15.17 |
| inner_pipe | A53-B | 2-1/2" Sch 40 x 25 long, 0.562 holes at 6 in (152 mm) | 11.97 |
| pin | A307 | 0.5 in (12.7 mm) bolt x 6 long through both pipes | 0.31 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 24 in (610 mm) outer, 25 in (635 mm) inner, extended 12 in (305 mm)
- 1/2 in (12.7 mm) A307 bolt as pin

## Changes that address the weak points

- A 5/8 in (15.9 mm) or Grade 8 pin.
- Shim or tack the joint once the height is set to take out the slop.
