# D1-A: Welded pipe jack, minimum build: 2" pipe, 3 x 1/4 plates, 1"-8 bolt

Source: Mother Earth News. Overall height at full extension: 17.6 in.

**Verdict.** Light duty. The 3 in plates crush pine at about 5.7 kip and the 1/4 in head plate is at the limit of what it can spread. Fine for interior floor piers when plumb.

![D1-A](../../cad/img/D1-A.png)

CAD: [`cad/step/D1-A.step`](../../cad/step/D1-A.step) (with pad and beam for context), [`cad/step/D1-A_jack_only.step`](../../cad/step/D1-A_jack_only.step).

## Where it is safe

- Holding interior floor-beam piers up to about 2.5 kip, on a solid pad, with the house otherwise supported.
- Up to about 5.5 kip only where the beam cannot move sideways.

## Where it is not

- Perimeter or bearing-wall piers when free-standing.
- Turning the nut under more than about 2 kip: lift with a bottle jack first.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,110 lb** (head plate: first yield in bending) |
| free-standing, 0.5 degrees out of plumb | 3,190 lb |
| free-standing, 1 degree out of plumb | 3,020 lb |
| free-standing, 2 degrees out of plumb | 2,680 lb |
| free-standing, 3 degrees out of plumb | 2,330 lb |
| free-standing, 4 degrees out of plumb | 1,980 lb |
| free-standing, 5 degrees out of plumb | 1,580 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 1,980 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 1,982 | 1 | 1,982 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| head plate: first yield in bending | 5,112 | 1 | 5,112 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.25 in, overhang 1.07 in |
| top: bearing on wood (side grain) | 8,401 | - | 5,663 | effective footprint 2.98 x 2.98 in (plate 3 x 0.25) |
| base: bearing on wood block (side grain) | 8,492 | - | 5,721 | effective footprint 3.00 x 3.00 in (plate 3 x 0.25) |
| cap plate: bending under the nut (yield line, simply supported edge) | 10,887 | 1.67 | 6,519 | t = 0.25 in; allowable stays below first yield in the solid FE models; clamped-edge bound 21.8 kip |
| screw: yield/buckling (K=2.0) | 18,125 | 1.67 | 10,853 | root dia 0.847 in, free length 4.88 in |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 29,245 | 2 | 14,623 | 0.154 in effective leg, E6011 |
| cap plate: punching shear around the nut | 25,447 | 1.5 | 16,965 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| body pipe: column, sway mode (K=2.1 on full height) | 31,417 | 1.67 | 18,813 | 2" Sch 40, KL = 37 in |
| body pipe: column, top held (K=1.0) | 34,263 | 1.67 | 20,517 | KL = 18 in |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 | seat area 0.88 in^2 |
| threads: stripping | 64,177 | 2 | 32,088 | engaged length 0.88 in, nut Fu 60 ksi assumed |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 6.68 | - | 12 |
| 2,000 | 6.11 | 1.17 | 10 |
| 3,000 | 5.54 | 0.77 | 8.1 |
| 4,000 | 4.97 | 0.71 | 6.2 |
| 6,000 | 2.81 | 0.66 | 2.8 |
| 8,000 | 0.46 | - | 0.4 |
| 10,000 | 0 | - | 0 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8 | 7.3 | 5.7 | 2.2 |
| 6,000 | 2.7 | 1.4 | -0.2 | -3.7 |

## Cap plate check by solid FEA

- von Mises in the plate: 3,260 psi per kip; first yield at 11,040 lb.
- Hand formulas: yield line 10,890 lb (simply supported) to 21,770 lb (clamped); punching shear 25,450 lb.
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 24,370 lb.

![cap plate stress](../../results/figs/L3_cap_D1-A.png)

## Turning effort

| friction | load, lb | torque, ft-lb | pull on 18 in wrench, lb | screw von Mises, psi | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 | 32.7185 | 21.8123 | 4,594 | True |
| 0.15 | 4,000 | 65.437 | 43.6247 | 9,189 | True |
| 0.15 | 6,000 | 98.1555 | 65.437 | 13,783 | True |
| 0.3 | 2,000 | 62.3252 | 41.5501 | 6,367 | True |
| 0.3 | 4,000 | 125 | 83.1002 | 12,735 | True |
| 0.3 | 6,000 | 187 | 125 | 19,102 | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 3 x 3 x 0.25 plate | 0.64 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 3 x 3 x 0.25 plate, 1.062 hole | 0.58 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 3 x 3 x 0.25 head plate welded to the screw | 0.64 |

## Assumed where the source is silent

- 1"-8 UNC taken for the article's '10 threads per inch'
- A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in bolt has only about 2-1/4 in of thread
- 12 in pipe
- 3/16 fillet, E6011

## Changes that address the weak points

- 4 x 4 x 1/2 cap and head plates (this is D1-B).
- A 6 x 6 x 1/2 base (this is M2).
