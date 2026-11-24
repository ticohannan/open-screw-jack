# D3-M: Mini threaded-rod jack: 3/4" pipe, 3/4"-10 rod

Source: Everlast forum. Overall height at full extension: 13.8 in.

**Verdict.** A positioning screw, not a house jack: the nut head limits it to under 1 kip against wood.

![D3-M](../../cad/img/D3-M.png)

CAD: [`cad/step/D3-M.step`](../../cad/step/D3-M.step) (with pad and beam for context), [`cad/step/D3-M_jack_only.step`](../../cad/step/D3-M_jack_only.step).

## Where it is safe

- Holding a shim gap or a light joist while a block is fitted.

## Where it is not

- Any pier load.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **830 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 830 lb |
| free-standing, 1 degree out of plumb | 830 lb |
| free-standing, 2 degrees out of plumb | 830 lb |
| free-standing, 3 degrees out of plumb | 320 lb |
| free-standing, 4 degrees out of plumb | 0 lb |
| free-standing, 5 degrees out of plumb | 0 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 1,110 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 1,034 | - | 826 | effective footprint 1.12 x 0.97 in (nut 1.125 x 0.66) |
| threads: turning under load (wear/galling) | 1,108 | 1 | 1,108 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| body pipe: column, sway mode (K=2.1 on full height) | 7,458 | 1.67 | 4,466 | 3/4" Sch 40, KL = 29 in |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 9,487 | 2 | 4,744 | 0.113 in effective leg, E6011 |
| screw: yield/buckling (K=2.0) | 9,242 | 1.67 | 5,534 | root dia 0.627 in, free length 4.66 in |
| base: bearing on wood block (side grain) | 8,492 | - | 5,721 | effective footprint 3.00 x 3.00 in (plate 3 x 0.25) |
| body pipe: column, top held (K=1.0) | 10,015 | 1.67 | 5,997 | KL = 14 in |
| nut seat: bearing on cap plate | 30,815 | 2 | 15,407 | seat area 0.48 in^2 |
| threads: stripping | 34,532 | 2 | 17,266 | engaged length 0.66 in, nut Fu 60 ksi assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 2.53 | - | 7.7 |
| 2,000 | 2.45 | 0.87 | 6.1 |
| 3,000 | 1.99 | 0.66 | 4.5 |
| 4,000 | 1.4 | 0.54 | 2.7 |
| 6,000 | 0.76 | 0.36 | 0.8 |
| 8,000 | 0.27 | 0.26 | 0.1 |
| 10,000 | 0 | - | 0 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 4.2 | 3.8 | 2.1 | -1.4 |
| 6,000 | 0.6 | - | - | - |

## Turning effort

| friction | load, lb | torque, ft-lb | pull on 18 in wrench, lb | screw von Mises, psi | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 | 24.7515 | 16.501 | 8,442 | True |
| 0.15 | 4,000 | 49.503 | 33.002 | 16,883 | True |
| 0.15 | 6,000 | 74.2546 | 49.503 | 25,325 | True |
| 0.3 | 2,000 | 47.0139 | 31.3426 | 11,723 | True |
| 0.3 | 4,000 | 94.0278 | 62.6852 | 23,445 | True |
| 0.3 | 6,000 | 141 | 94.0278 | 35,168 | True |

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

- 3/4 in rod and 3/4 in pipe (from a search excerpt; not in the page text on refetch)
- plate sizes
- 8 in pipe, 4 in rod exposed

## Changes that address the weak points

- None worth making; build D3-B or M1 instead.
