# D3-M: Mini threaded-rod jack: 3/4" pipe, 3/4"-10 rod

Source: Everlast forum. Overall height at full extension: 13.8 in (351 mm).

**Verdict.** A positioning screw, not a house jack: the nut head limits it to under 1 kip (4.45 kN) against wood.

![D3-M](../../cad/img/D3-M.png)

CAD: [`cad/step/D3-M.step`](../../cad/step/D3-M.step) (with pad and beam for context), [`cad/step/D3-M_jack_only.step`](../../cad/step/D3-M_jack_only.step).

## Where it is safe

- Holding a shim gap or a light joist while a block is fitted.

## Where it is not

- Any pier load.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **830 lb (3.69 kN)** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 830 lb (3.69 kN) |
| free-standing, 1 degree out of plumb | 830 lb (3.69 kN) |
| free-standing, 2 degrees out of plumb | 830 lb (3.69 kN) |
| free-standing, 3 degrees out of plumb | 320 lb (1.42 kN) |
| free-standing, 4 degrees out of plumb | 0 lb (0 N) |
| free-standing, 5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 7.5 degrees out of plumb | 0 lb (0 N) |
| free-standing, 10 degrees out of plumb | 0 lb (0 N) |
| turning the screw under load | 1,110 lb (4.94 kN) |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 1,034 (4.60) | - | 826 (3.67) | effective footprint 1.12 x 0.97 in (28.4 x 24.6 mm) (nut 1.125 x 0.66) |
| threads: turning under load (wear/galling) | 1,108 (4.93) | 1 | 1,108 (4.93) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| body pipe: column, sway mode (K=2.1 on full height) | 7,458 (33.2) | 1.67 | 4,466 (19.9) | 3/4" Sch 40, KL = 29 in (737 mm) |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 9,487 (42.2) | 2 | 4,744 (21.1) | 0.113 in (2.9 mm) effective leg, E6011 |
| screw: yield/buckling (K=2.0) | 9,242 (41.1) | 1.67 | 5,534 (24.6) | root dia 0.627 in (15.9 mm), free length 4.66 in (118 mm) |
| base: bearing on wood block (side grain) | 8,492 (37.8) | - | 5,721 (25.4) | effective footprint 3.00 x 3.00 in (76.2 x 76.2 mm) (plate 3 x 0.25) |
| body pipe: column, top held (K=1.0) | 10,015 (44.5) | 1.67 | 5,997 (26.7) | KL = 14 in (356 mm) |
| nut seat: bearing on cap plate | 30,815 (137) | 2 | 15,407 (68.5) | seat area 0.48 in (12.2 mm)^2 |
| threads: stripping | 34,532 (154) | 2 | 17,266 (76.8) | engaged length 0.66 in (16.8 mm), nut Fu 60 ksi (414 MPa) assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb (kN) | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 (4.45) | 2.53 | - | 7.7 |
| 2,000 (8.90) | 2.45 | 0.87 | 6.1 |
| 3,000 (13.3) | 1.99 | 0.66 | 4.5 |
| 4,000 (17.8) | 1.4 | 0.54 | 2.7 |
| 6,000 (26.7) | 0.76 | 0.36 | 0.8 |
| 8,000 (35.6) | 0.27 | 0.26 | 0.1 |
| 10,000 (44.5) | 0 | - | 0 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 4.2 | 3.8 | 2.1 | -1.4 |
| 6,000 | 0.6 | - | - | - |

## Turning effort

| friction | load, lb (kN) | torque, ft-lb (N-m) | pull on 18 in (457 mm) wrench, lb (kN) | screw von Mises, psi (MPa) | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 (8.90) | 24.7515 (33.6) | 16.501 (0.0734) | 8,442 (58.2) | True |
| 0.15 | 4,000 (17.8) | 49.503 (67.1) | 33.002 (0.147) | 16,883 (116) | True |
| 0.15 | 6,000 (26.7) | 74.2546 (101) | 49.503 (0.220) | 25,325 (175) | True |
| 0.3 | 2,000 (8.90) | 47.0139 (63.7) | 31.3426 (0.139) | 11,723 (80.8) | True |
| 0.3 | 4,000 (17.8) | 94.0278 (127) | 62.6852 (0.279) | 23,445 (162) | True |
| 0.3 | 6,000 (26.7) | 141 (191) | 94.0278 (0.418) | 35,168 (242) | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 3 x 3 x 0.25 plate | 0.64 |
| body_pipe | A53-B | 3/4" Sch 40 x 8 long | 0.75 |
| cap_plate | A36 | 2 x 2 x 0.25 plate, 0.812 hole | 0.25 |
| jacking_nut | steel | 3/4"-10 UNC hex nut, 0.66 tall | 0.12 |
| jack_screw | LCROD | 3/4"-10 UNC rod x 8.9 long | 1.12 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.07 |
| head_nut | steel | 3/4"-10 UNC nut welded flush with the screw end | 0.12 |

## Assumed where the source is silent

- 3/4 in (19 mm) rod and 3/4 in (19 mm) pipe (from a search excerpt; not in the page text on refetch)
- plate sizes
- 8 in (203 mm) pipe, 4 in (102 mm) rod exposed

## Changes that address the weak points

- None worth making; build D3-B or M1 instead.
