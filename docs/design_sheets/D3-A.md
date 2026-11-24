# D3-A: Threaded-rod jack as first built: 3" pipe, 1-1/4"-7 rod, 4 x 1/4 plates

Source: Everlast forum. Overall height at full extension: 23.0 in.

**Verdict.** The builder called the first ones under-engineered, and the numbers agree: a bare top nut crushes pine at about 2.3 kip, and the 1/4 in cap plate on a 3 in pipe is the weak steel part.

![D3-A](../../cad/img/D3-A.png)

CAD: [`cad/step/D3-A.step`](../../cad/step/D3-A.step) (with pad and beam for context), [`cad/step/D3-A_jack_only.step`](../../cad/step/D3-A_jack_only.step).

## Where it is safe

- Inside a crib tower as a fine-adjustment screw under about 2 kip, with a steel plate over the top nut.

## Where it is not

- Direct bearing of the top nut on wood.
- More than about 5 kip on the 1/4 in cap plate.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **2,320 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 2,320 lb |
| free-standing, 1 degree out of plumb | 2,320 lb |
| free-standing, 2 degrees out of plumb | 2,320 lb |
| free-standing, 3 degrees out of plumb | 1,120 lb |
| free-standing, 4 degrees out of plumb | 620 lb |
| free-standing, 5 degrees out of plumb | 0 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 3,570 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| top: bearing on wood (side grain) | 3,268 | - | 2,324 | effective footprint 2.00 x 1.73 in (nut 2.0 x 1.25) |
| threads: turning under load (wear/galling) | 3,567 | 1 | 3,567 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| cap plate: bending under the nut (yield line, simply supported edge) | 9,039 | 1.67 | 5,413 | t = 0.25 in; allowable stays below first yield in the solid FE models; clamped-edge bound 18.1 kip |
| base: bearing on wood block (side grain) | 15,097 | - | 9,888 | effective footprint 4.00 x 4.00 in (plate 4 x 0.25) |
| screw: yield/buckling (K=2.0) | 25,445 | 1.67 | 15,236 | root dia 1.075 in, free length 9.25 in |
| cap plate: punching shear around the nut | 33,929 | 1.5 | 22,619 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 52,474 | 2 | 26,237 | 0.188 in effective leg, E6011 |
| body pipe: column, sway mode (K=2.1 on full height) | 66,770 | 1.67 | 39,982 | 3" Sch 40, KL = 48 in |
| body pipe: column, top held (K=1.0) | 71,440 | 1.67 | 42,778 | KL = 23 in |
| threads: stripping | 112,268 | 2 | 56,134 | engaged length 1.25 in, nut Fu 60 ksi assumed |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 | seat area 1.79 in^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 4.45 | - | 9.4 |
| 2,000 | 3.65 | - | 7.9 |
| 3,000 | 2.85 | - | 6.3 |
| 4,000 | 2.63 | - | 5.4 |
| 6,000 | 2.63 | - | 4.3 |
| 8,000 | 2.3 | 0.61 | 3.2 |
| 10,000 | 1.78 | 0.61 | 2 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 5.9 | 4.2 | 2.5 | -1 |
| 6,000 | 3.7 | 2.1 | 0.3 | -3.2 |

## Cap plate check by solid FEA

- von Mises in the plate: 3,257 psi per kip; first yield at 11,050 lb.
- Hand formulas: yield line 9,040 lb (simply supported) to 18,080 lb (clamped); punching shear 33,930 lb.
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 27,140 lb.

![cap plate stress](../../results/figs/L3_cap_D3-A.png)

## Turning effort

| friction | load, lb | torque, ft-lb | pull on 18 in wrench, lb | screw von Mises, psi | self-locking |
|---|---|---|---|---|---|
| 0.15 | 2,000 | 41.3359 | 27.5572 | 2,821 | True |
| 0.15 | 4,000 | 82.6717 | 55.1145 | 5,641 | True |
| 0.15 | 6,000 | 124 | 82.6717 | 8,462 | True |
| 0.3 | 2,000 | 79.1148 | 52.7432 | 3,899 | True |
| 0.3 | 4,000 | 158 | 105 | 7,797 | True |
| 0.3 | 6,000 | 237 | 158 | 11,696 | True |

Friction 0.15 is a greased thread and seat; 0.30 is dry or rusty.

## Cut list

| part | material | description | weight_lb |
|---|---|---|---|
| base_plate | A36 | 4 x 4 x 0.25 plate | 1.13 |
| body_pipe | A53-B | 3" Sch 40 x 12 long | 7.58 |
| cap_plate | A36 | 4 x 4 x 0.25 plate, 1.312 hole | 1.04 |
| jacking_nut | steel | 1-1/4"-7 UNC heavy hex nut, 1.25 tall | 0.79 |
| jack_screw | LCROD | 1-1/4"-7 UNC rod x 13.5 long | 4.7 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.4 |
| head_nut | steel | 1-1/4"-7 UNC nut welded flush with the screw end | 0.79 |

## Assumed where the source is silent

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- 12 in pipe, 8 in rod exposed
- welded top nut is the head

## Changes that address the weak points

- A 3/8 to 1/2 in cap plate, a wider base and a head plate (D3-B).
