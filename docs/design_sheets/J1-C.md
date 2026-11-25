# J1-C: Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side

Source: this study. Overall height at full extension: 18.9 in.

**Verdict.** The joist jack built from C1 stock: C1 with the channel head. Stronger than the joist needs (the 2x edge still limits it to about 5.1 kip), and it costs about as much as a C1.

![J1-C](../../cad/img/J1-C.png)

CAD: [`cad/step/J1-C.step`](../../cad/step/J1-C.step) (with pad and beam for context), [`cad/step/J1-C_jack_only.step`](../../cad/step/J1-C_jack_only.step).

## Where it is safe

- The same joist work as J1, with a screw that may be turned under about 6.2 kip.
- A shop that is already cutting C1 parts: no new stock except the 1/4 x 2 flat for the lugs.

## Where it is not

- Piers and beams with the channel head: the lugs keep it off a 4x beam.
- Forcing a set sag out: fit the sister to the joist instead.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,080 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 5,000 lb |
| free-standing, 1 degree out of plumb | 3,720 lb |
| free-standing, 2 degrees out of plumb | 2,650 lb |
| free-standing, 3 degrees out of plumb | 2,010 lb |
| free-standing, 4 degrees out of plumb | 540 lb |
| free-standing, 5 degrees out of plumb | 0 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 6,230 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 8,492 | - | 5,085 | effective footprint 1.50 x 6.00 in (plate 4 x 0.375) |
| threads: turning under load (wear/galling) | 6,230 | 1 | 6,230 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| base: bearing on wood block (side grain) | 15,097 | - | 9,888 | effective footprint 4.00 x 4.00 in (plate 4 x 0.375) |
| screw: yield/buckling (K=2.0) | 17,350 | 1.67 | 10,389 | root dia 0.847 in, free length 5.75 in |
| cap plate: bending under the nut (yield line, simply supported edge) | 20,877 | 1.67 | 12,501 | t = 0.375 in; allowable stays below first yield in the solid FE models; clamped-edge bound 41.8 kip |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 34,120 | 2 | 17,060 | 0.154 in effective leg, E7018 |
| body pipe: column, sway mode (K=2.1 on full height) | 30,904 | 1.67 | 18,505 | 2" Sch 40, KL = 40 in |
| nut seat: bearing on cap plate | 38,767 | 2 | 19,383 | seat area 0.60 in^2 |
| body pipe: column, top held (K=1.0) | 34,135 | 1.67 | 20,440 | KL = 19 in |
| cap plate: punching shear around the nut | 34,989 | 1.5 | 23,326 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| threads: stripping | 194,976 | 2 | 97,488 | engaged length 2.75 in, nut Fu 60 ksi assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 4.09 | - | 10.6 |
| 2,000 | 3.82 | - | 9.5 |
| 3,000 | 3.55 | - | 8.5 |
| 4,000 | 3.29 | - | 7.5 |
| 6,000 | 2.35 | 0.41 | 5.8 |
| 8,000 | 1.3 | 0.31 | 3.8 |
| 10,000 | 0.84 | 0.2 | 161 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8.4 | 7.3 | 5.7 | 2.3 |
| 6,000 | 5.5 | 4 | 2.3 | -1.1 |

## Turning effort

| friction | load, lb | torque, ft-lb | pull on 18 in wrench, lb | screw von Mises, psi | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 | 31.9373 | 21.2915 | 4,594 | True |
| 0.15 | 4,000 | 63.8745 | 42.583 | 9,189 | True |
| 0.15 | 6,000 | 95.8118 | 63.8745 | 13,783 | True |
| 0.3 | 2,000 | 60.7627 | 40.5085 | 6,367 | True |
| 0.3 | 4,000 | 122 | 81.0169 | 12,735 | True |
| 0.3 | 6,000 | 182 | 122 | 19,102 | True |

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

- joists 1-1/2 to 2 in thick: the 2-1/8 in channel is packed with shims
- low-carbon plain all-thread at 36 ksi yield

## Changes that address the weak points

- None needed.
