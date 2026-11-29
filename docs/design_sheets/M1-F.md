# M1-F: Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate

Source: this study. Overall height at full extension: 19.8 in.

**Verdict.** Proposed build with a fixed 5 x 5 x 1/2 head plate. About 10.6 kip plumb, and about 5.1 kip free-standing at 2 degrees of lean.

![M1-F](../../cad/img/M1-F.png)

CAD: [`cad/step/M1-F.step`](../../cad/step/M1-F.step) (with pad and beam for context), [`cad/step/M1-F_jack_only.step`](../../cad/step/M1-F_jack_only.step).

## Where it is safe

- General holding to about 10 kip plumb.
- Free-standing holds to about 5 kip with up to 2 degrees of lean.

## Where it is not

- Leaving it racked: the screw starts to yield near half a degree of racking at 5 kip, so re-plumb rather than force it.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **10,630 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 7,590 lb |
| free-standing, 1 degree out of plumb | 6,440 lb |
| free-standing, 2 degrees out of plumb | 5,090 lb |
| free-standing, 3 degrees out of plumb | 3,930 lb |
| free-standing, 4 degrees out of plumb | 3,120 lb |
| free-standing, 5 degrees out of plumb | 2,580 lb |
| free-standing, 7.5 degrees out of plumb | 1,730 lb |
| free-standing, 10 degrees out of plumb | 1,150 lb |
| turning the screw under load | 3,270 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 3,274 | 1 | 3,274 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| top: bearing on wood (side grain) | 16,512 | - | 10,629 | effective footprint 3.50 x 5.00 in (plate 5 x 0.5) |
| screw: yield/buckling (K=2.0) | 24,732 | 1.67 | 14,809 | root dia 0.999 in, free length 6.25 in |
| head plate: first yield in bending | 16,296 | 1 | 16,296 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in, overhang 2.00 in |
| base: bearing on wood block (side grain) | 33,968 | - | 20,340 | effective footprint 6.00 x 6.00 in (plate 6 x 0.5) |
| cap plate: bending under the nut (yield line, simply supported edge) | 36,158 | 1.67 | 21,651 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 72.3 kip |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 61,219 | 2 | 30,610 | 0.188 in effective leg, E7018 |
| body pipe: column, sway mode (K=2.1 on full height) | 68,321 | 1.67 | 40,911 | 3" Sch 40, KL = 41 in |
| body pipe: column, top held (K=1.0) | 71,813 | 1.67 | 43,002 | KL = 20 in |
| threads: stripping | 90,257 | 2 | 45,128 | engaged length 1.25 in, nut Fu 60 ksi assumed |
| cap plate: punching shear around the nut | 67,858 | 1.5 | 45,239 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 | seat area 1.79 in^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 12.88 | - | 20.3 |
| 2,000 | 12.35 | - | 19.3 |
| 3,000 | 9.67 | 0.77 | 18.3 |
| 4,000 | 7.94 | 0.46 | 17.4 |
| 6,000 | 5.4 | 0.31 | 15.5 |
| 8,000 | 3.87 | 0.2 | 13.8 |
| 10,000 | 2.92 | 0.15 | 12.3 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.3 | 17.4 | 15.8 | 12.4 |
| 6,000 | 15.5 | 14.5 | 12.9 | 9.5 |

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
| head_plate | A36 | 5 x 5 x 0.5 head plate welded to the screw | 3.54 |

## Changes that address the weak points

- A 4 x 8 x 3/4 head plate along the beam (M1-H) raises the wood-bearing limit to about 15 kip.
- A second nut run up against the first and tack-welded to it doubles the load the screw may be turned under (to about 6.5 kip).
- The design search (S1) shows a 1-1/2 in Acme screw without a guide carries more sideways for less money.
