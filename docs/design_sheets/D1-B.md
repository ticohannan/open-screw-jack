# D1-B: Welded pipe jack, heavy build: 2" pipe, 4 x 1/2 plates, 1"-8 bolt

Source: Mother Earth News. Overall height at full extension: 18.4 in.

**Verdict.** The best of the as-published builds. About 8.6 kip against a 4x beam when the house is braced; about 3.7 kip if it has to stand on its own at 2 degrees of lean.

![D1-B](../../cad/img/D1-B.png)

CAD: [`cad/step/D1-B.step`](../../cad/step/D1-B.step) (with pad and beam for context), [`cad/step/D1-B_jack_only.step`](../../cad/step/D1-B_jack_only.step).

## Where it is safe

- Holding typical piers (up to about 3.5 kip) on a wood pad or solid block, free-standing with up to 2 degrees of lean.
- Holding up to about 8.6 kip only where the beam cannot move sideways.

## Where it is not

- Lifting by turning the nut above about 2 kip (V-thread galling).
- Standing on a single 4x4 block or an in-line stack of blocks when free-standing.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **8,650 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 5,460 lb |
| free-standing, 1 degree out of plumb | 4,920 lb |
| free-standing, 2 degrees out of plumb | 3,670 lb |
| free-standing, 3 degrees out of plumb | 2,700 lb |
| free-standing, 4 degrees out of plumb | 2,130 lb |
| free-standing, 5 degrees out of plumb | 1,630 lb |
| free-standing, 7.5 degrees out of plumb | 240 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 1,980 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 1,982 | 1 | 1,982 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| top: bearing on wood (side grain) | 13,210 | - | 8,652 | effective footprint 3.50 x 4.00 in (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 | - | 9,888 | effective footprint 4.00 x 4.00 in (plate 4 x 0.5) |
| screw: yield/buckling (K=2.0) | 18,125 | 1.67 | 10,853 | root dia 0.847 in, free length 4.88 in |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 29,245 | 2 | 14,623 | 0.154 in effective leg, E6011 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in, overhang 1.58 in |
| body pipe: column, sway mode (K=2.1 on full height) | 31,112 | 1.67 | 18,630 | 2" Sch 40, KL = 39 in |
| body pipe: column, top held (K=1.0) | 34,188 | 1.67 | 20,472 | KL = 18 in |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 | 1.67 | 26,077 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 | seat area 0.88 in^2 |
| threads: stripping | 64,177 | 2 | 32,088 | engaged length 0.88 in, nut Fu 60 ksi assumed |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 7.34 | - | 16 |
| 2,000 | 6.94 | 0.66 | 14.3 |
| 3,000 | 6.02 | 0.51 | 12.6 |
| 4,000 | 5.05 | 0.41 | 10.7 |
| 6,000 | 3.45 | 0.31 | 7.9 |
| 8,000 | 2.39 | 0.26 | 5.8 |
| 10,000 | 1.72 | 0.2 | 3.9 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 12.4 | 12.1 | 10.7 | 7.3 |
| 6,000 | 7.9 | 6.6 | 4.9 | 1.4 |

## Cap plate check by solid FEA

- von Mises in the plate: 1,512 psi per kip; first yield at 23,810 lb.
- Hand formulas: yield line 43,550 lb (simply supported) to 87,100 lb (clamped); punching shear 50,890 lb.

![cap plate stress](../../results/figs/L3_cap_D1-B.png)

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
| base_plate | A36 | 4 x 4 x 0.5 plate | 2.27 |
| body_pipe | A53-B | 2" Sch 40 x 12 long | 3.66 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 1"-8 UNC
- A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in bolt has only about 2-1/4 in of thread
- 12 in pipe

## Changes that address the weak points

- A stouter screw held in a guide (M1-F) is what raises sideways resistance: here the 1 in bolt hinging at the nut and at the head, not the base plate, is the limit above about 2 kip.
- A wider base alone (M2) gains only a few percent.
- Keep the exposed screw to 3 in or less: the welded head plate bends the screw at well under 1 degree of racking.
