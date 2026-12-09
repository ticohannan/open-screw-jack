# J1-C: Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side

Source: this study. Overall height at full extension: 18.9 in (480 mm).

**Verdict.** The joist jack built from C1 stock: C1 with the channel head. Stronger than the joist needs (the 2x edge still limits it to about 5.1 kip (22.7 kN)), and it costs about as much as a C1.

![J1-C](../../cad/img/J1-C.png)

CAD: [`cad/step/J1-C.step`](../../cad/step/J1-C.step) (with pad and beam for context), [`cad/step/J1-C_jack_only.step`](../../cad/step/J1-C_jack_only.step).

## Where it is safe

- The same joist work as J1, with a screw that may be turned under about 6.2 kip (27.6 kN).
- A shop that is already cutting C1 parts: no new stock except the 1/4 x 2 flat for the lugs.

## Where it is not

- Piers and beams with the channel head: the lugs keep it off a 4x beam.
- Forcing a set sag out: fit the sister to the joist instead.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,080 lb (22.6 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 5,000 lb (22.2 kN) |
| free-standing, 1 degree out of plumb | 3,720 lb (16.5 kN) |
| free-standing, 2 degrees out of plumb | 2,650 lb (11.8 kN) |
| free-standing, 3 degrees out of plumb | 2,010 lb (8.94 kN) |
| free-standing, 4 degrees out of plumb | 540 lb (2.40 kN) |
| free-standing, 5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 6,230 lb (27.7 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 8,492 (37.8) | - | 5,085 (22.6) | effective footprint 1.50 x 6.00 in (38.1 x 152 mm) (plate 4 x 0.375) |
| threads: turning under load (wear/galling) | 6,230 (27.7) | 1 | 6,230 (27.7) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| base: bearing on wood block (side grain) | 15,097 (67.2) | - | 9,888 (44.0) | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.375) |
| screw: yield/buckling (K=2.0) | 17,350 (77.2) | 1.67 | 10,389 (46.2) | root dia 0.847 in (21.5 mm), free length 5.75 in (146 mm) |
| cap plate: bending under the nut (yield line, simply supported edge) | 20,877 (92.9) | 1.67 | 12,501 (55.6) | t = 0.375 in (9.5 mm); allowable stays below first yield in the solid FE models; clamped-edge bound 41.8 kip (186 kN) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 34,120 (152) | 2 | 17,060 (75.9) | 0.154 in (3.9 mm) effective leg, E7018 |
| body pipe: column, sway mode (K=2.1 on full height) | 30,904 (137) | 1.67 | 18,505 (82.3) | 2" Sch 40, KL = 40 in (1,016 mm) |
| nut seat: bearing on cap plate | 38,767 (172) | 2 | 19,383 (86.2) | seat area 0.60 in (15.2 mm)^2 |
| body pipe: column, top held (K=1.0) | 34,135 (152) | 1.67 | 20,440 (90.9) | KL = 19 in (483 mm) |
| cap plate: punching shear around the nut | 34,989 (156) | 1.5 | 23,326 (104) | solid FE collapse of the 1/4 in (6.3 mm) plates falls between the clamped yield-line value and this value |
| threads: stripping | 194,976 (867) | 2 | 97,488 (434) | engaged length 2.75 in (69.8 mm), nut Fu 60 ksi (414 MPa) assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 4.09 | - | 10.6 |
| 2,000 (8.90) | 3.82 | - | 9.5 |
| 3,000 (13.3) | 3.55 | - | 8.5 |
| 4,000 (17.8) | 3.29 | - | 7.5 |
| 6,000 (26.7) | 2.35 | 0.41 | 5.8 |
| 8,000 (35.6) | 1.3 | 0.31 | 3.8 |
| 10,000 (44.5) | 0.84 | 0.2 | 161 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8.4 | 7.3 | 5.7 | 2.3 |
| 6,000 | 5.5 | 4 | 2.3 | -1.1 |

## Turning effort

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on 18 in (457 mm) wrench, lb (kN) | screw von Mises, psi (MPa) | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 31.9373 (43.3) | 21.2915 (0.0947) | 4,594 (31.7) | True |
| 0.15 | 4,000 (17.8) | 63.8745 (86.6) | 42.583 (0.189) | 9,189 (63.4) | True |
| 0.15 | 6,000 (26.7) | 95.8118 (130) | 63.8745 (0.284) | 13,783 (95.0) | True |
| 0.3 | 2,000 (8.90) | 60.7627 (82.4) | 40.5085 (0.180) | 6,367 (43.9) | True |
| 0.3 | 4,000 (17.8) | 122 (165) | 81.0169 (0.360) | 12,735 (87.8) | True |
| 0.3 | 6,000 (26.7) | 182 (247) | 122 (0.543) | 19,102 (132) | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 4 x 4 x 0.375 plate | 1.7 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 4 x 4 x 0.375 plate, 1.062 hole | 1.61 |
| jacking_nut | steel | 1"-8 UNC coupling nut, 2.75 tall | 0.66 |
| jack_screw | LCROD | 1"-8 UNC rod x 10.1 long | 2.26 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.12 |
| head_plate | A36 | 4 x 6 x 0.375 head plate welded to the screw | 2.55 |
| saddle_lug_a | A36 | 0.25 x 2 flat on edge, 6 long | 0.85 |
| saddle_lug_b | A36 | 0.25 x 2 flat on edge, 6 long | 0.85 |

## Assumed where the source is silent

- joists 1-1/2 to 2 in (50.8 mm) thick: the 2-1/8 in (54 mm) channel is packed with shims
- low-carbon plain all-thread at 36 ksi (248 MPa) yield

## Changes that address the weak points

- None needed.
