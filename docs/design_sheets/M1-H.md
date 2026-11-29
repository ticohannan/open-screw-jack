# M1-H: Proposed: as M1-F with a 4 x 8 x 3/4 head plate laid along the beam

Source: this study. Overall height at full extension: 20.0 in.

**Verdict.** Proposed build for the heaviest piers: the 4 x 8 x 3/4 head plate spreads the load along the beam, so the allowable rises to about 15 kip and the screw becomes the next limit.

![M1-H](../../cad/img/M1-H.png)

CAD: [`cad/step/M1-H.step`](../../cad/step/M1-H.step) (with pad and beam for context), [`cad/step/M1-H_jack_only.step`](../../cad/step/M1-H_jack_only.step).

## Where it is safe

- Holding perimeter and bearing-wall piers.
- Free-standing holds to about 5 kip where a couple of degrees of lean cannot be ruled out.

## Where it is not

- Leaving it racked: re-plumb rather than force it.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **14,810 lb** (screw: yield/buckling (K=2.0)) |
| free-standing, 0.5 degrees out of plumb | 8,690 lb |
| free-standing, 1 degree out of plumb | 7,340 lb |
| free-standing, 2 degrees out of plumb | 5,190 lb |
| free-standing, 3 degrees out of plumb | 3,900 lb |
| free-standing, 4 degrees out of plumb | 3,090 lb |
| free-standing, 5 degrees out of plumb | 2,550 lb |
| free-standing, 7.5 degrees out of plumb | 1,770 lb |
| free-standing, 10 degrees out of plumb | 1,180 lb |
| turning the screw under load | 3,270 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 3,274 | 1 | 3,274 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| screw: yield/buckling (K=2.0) | 24,732 | 1.67 | 14,809 | root dia 0.999 in, free length 6.25 in |
| top: bearing on wood (side grain) | 24,938 | - | 14,933 | effective footprint 3.50 x 7.55 in (plate 8 x 0.75) |
| base: bearing on wood block (side grain) | 33,968 | - | 20,340 | effective footprint 6.00 x 6.00 in (plate 6 x 0.5) |
| cap plate: bending under the nut (yield line, simply supported edge) | 36,158 | 1.67 | 21,651 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 72.3 kip |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 61,219 | 2 | 30,610 | 0.188 in effective leg, E7018 |
| head plate: first yield in bending | 33,035 | 1 | 33,035 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.75 in, overhang 3.28 in |
| body pipe: column, sway mode (K=2.1 on full height) | 68,209 | 1.67 | 40,843 | 3" Sch 40, KL = 42 in |
| body pipe: column, top held (K=1.0) | 71,786 | 1.67 | 42,986 | KL = 20 in |
| threads: stripping | 90,257 | 2 | 45,128 | engaged length 1.25 in, nut Fu 60 ksi assumed |
| cap plate: punching shear around the nut | 67,858 | 1.5 | 45,239 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 | seat area 1.79 in^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 12.82 | - | 20.4 |
| 2,000 | 12.39 | - | 19.4 |
| 3,000 | 9.85 | 0.66 | 18.5 |
| 4,000 | 8.23 | 0.41 | 17.6 |
| 6,000 | 5.33 | 0.26 | 15.8 |
| 8,000 | 3.82 | 0.2 | 14 |
| 10,000 | 2.88 | 0.15 | 12.5 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.5 | 17.6 | 16 | 12.6 |
| 6,000 | 15.7 | 14.7 | 13.1 | 9.6 |

## Turning effort

| friction | load, lb | torque, ft-lb | pull on 18 in wrench, lb | screw von Mises, psi | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 | 41.0306 | 27.3537 | 3,342 | True |
| 0.15 | 4,000 | 82.0612 | 54.7074 | 6,684 | True |
| 0.15 | 6,000 | 123 | 82.0612 | 10,026 | True |
| 0.3 | 2,000 | 77.0182 | 51.3455 | 4,561 | True |
| 0.3 | 4,000 | 154 | 103 | 9,123 | True |
| 0.3 | 6,000 | 231 | 154 | 13,684 | True |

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
- S1 is this design with a 1-1/2 in Acme screw on a 2 in pipe: more sideways capacity, less weight.
