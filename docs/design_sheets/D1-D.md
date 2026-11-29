# D1-D: Welded pipe jack, heavy build, 36 in pipe

Source: Mother Earth News. Overall height at full extension: 42.4 in.

**Verdict.** Same strength as D1-B when the house is braced, but at 42 in tall on a 4 in base it has little tolerance for lean when free-standing.

![D1-D](../../cad/img/D1-D.png)

CAD: [`cad/step/D1-D.step`](../../cad/step/D1-D.step) (with pad and beam for context), [`cad/step/D1-D_jack_only.step`](../../cad/step/D1-D_jack_only.step).

## Where it is safe

- Braced conditions only (top lagged to the beam, or the house held by other supports), up to about 8.6 kip plumb.

## Where it is not

- Free-standing use beyond 2 degrees of lean above about 1.8 kip; none at all beyond 4 degrees.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **8,650 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 4,740 lb |
| free-standing, 1 degree out of plumb | 3,310 lb |
| free-standing, 2 degrees out of plumb | 1,830 lb |
| free-standing, 3 degrees out of plumb | 820 lb |
| free-standing, 4 degrees out of plumb | 0 lb |
| free-standing, 5 degrees out of plumb | 0 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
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
| body pipe: column, sway mode (K=2.1 on full height) | 18,379 | 1.67 | 11,005 | 2" Sch 40, KL = 89 in |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 29,245 | 2 | 14,623 | 0.154 in effective leg, E6011 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in, overhang 1.58 in |
| body pipe: column, top held (K=1.0) | 30,341 | 1.67 | 18,168 | KL = 42 in |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 | 1.67 | 26,077 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 | seat area 0.88 in^2 |
| threads: stripping | 64,177 | 2 | 32,088 | engaged length 0.88 in, nut Fu 60 ksi assumed |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 3.2 | - | 5.5 |
| 2,000 | 3.02 | - | 4.8 |
| 3,000 | 2.62 | 0.66 | 4 |
| 4,000 | 2.2 | 0.61 | 3.4 |
| 6,000 | 1.5 | 0.46 | 2.4 |
| 8,000 | 1.04 | 0.41 | 1.6 |
| 10,000 | 0.74 | 0.36 | 1 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.9 | 2.4 | 0.4 | -3.6 |
| 6,000 | 2.1 | 0.7 | -1.1 | -4.7 |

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
| body_pipe | A53-B | 2" Sch 40 x 36 long | 10.97 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 1"-8 UNC
- A307 hex bolt
- 36 in pipe

## Changes that address the weak points

- Base plate at least 8 x 8 x 1/2 with gussets, or stand it inside a crib tower as the Everlast builder did.
- Use 3 in pipe if the jack is to stay in place (the IRC minimum for a steel column).
