# D3-B: Threaded-rod jack with the wider base added: 6 x 3/8 base, 4 x 3/8 head plate

Source: Everlast forum. Overall height at full extension: 22.4 in.

**Verdict.** With the wider base and a head plate this is a sound hold-only jack to about 8.6 kip. The 1-1/4 in rod is strong, but 8 in of it exposed starts to yield in bending near half a degree of racking at 5 kip.

![D3-B](../../cad/img/D3-B.png)

CAD: [`cad/step/D3-B.step`](../../cad/step/D3-B.step) (with pad and beam for context), [`cad/step/D3-B_jack_only.step`](../../cad/step/D3-B_jack_only.step).

## Where it is safe

- Holding piers to about 6 kip on a pad or crib when braced.
- Free-standing to about 4.6 kip at 2 degrees of lean.

## Where it is not

- Running the rod out 8 in when a taller pipe would do.
- Turning the rod under more than about 3.5 kip.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **8,650 lb** (top: bearing on wood (side grain)) |
| free-standing, 0.5 degrees out of plumb | 8,650 lb |
| free-standing, 1 degree out of plumb | 6,000 lb |
| free-standing, 2 degrees out of plumb | 4,630 lb |
| free-standing, 3 degrees out of plumb | 3,880 lb |
| free-standing, 4 degrees out of plumb | 3,200 lb |
| free-standing, 5 degrees out of plumb | 2,390 lb |
| free-standing, 7.5 degrees out of plumb | 0 lb |
| free-standing, 10 degrees out of plumb | 0 lb |
| turning the screw under load | 3,570 lb |

Free-standing values are the lesser of the plumb allowable and the tip-over load divided by 2.5. "Free-standing" means nothing but the jack keeps the beam from moving sideways.

## Limit states (plumb, concentric)

| failure mode | expected onset, lb | safety factor | allowable, lb | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 3,567 | 1 | 3,567 | flank pressure limit 1450 psi; holding a static load is not limited by this |
| top: bearing on wood (side grain) | 13,210 | - | 8,652 | effective footprint 3.50 x 4.00 in (plate 4 x 0.375) |
| head plate: first yield in bending | 10,975 | 1 | 10,975 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.375 in, overhang 1.46 in |
| cap plate: bending under the nut (yield line, simply supported edge) | 20,339 | 1.67 | 12,179 | t = 0.375 in; allowable stays below first yield in the solid FE models; clamped-edge bound 40.7 kip |
| screw: yield/buckling (K=2.0) | 25,445 | 1.67 | 15,236 | root dia 1.075 in, free length 9.25 in |
| base: bearing on wood block (side grain) | 33,968 | - | 20,340 | effective footprint 6.00 x 6.00 in (plate 6 x 0.375) |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 52,474 | 2 | 26,237 | 0.188 in effective leg, E6011 |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| body pipe: column, sway mode (K=2.1 on full height) | 67,083 | 1.67 | 40,170 | 3" Sch 40, KL = 47 in |
| body pipe: column, top held (K=1.0) | 71,516 | 1.67 | 42,824 | KL = 22 in |
| threads: stripping | 112,268 | 2 | 56,134 | engaged length 1.25 in, nut Fu 60 ksi assumed |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 | seat area 1.79 in^2 |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 6.67 | - | 17.7 |
| 2,000 | 6.34 | - | 16.7 |
| 3,000 | 6 | - | 15.8 |
| 4,000 | 5.67 | 0.77 | 15 |
| 6,000 | 4.99 | 0.36 | 13.4 |
| 8,000 | 4 | 0.2 | 11.7 |
| 10,000 | 2.82 | 0.2 | 9.6 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 15.8 | 14.7 | 13 | 9.5 |
| 6,000 | 13.2 | 11.8 | 10.1 | 6.6 |

## Cap plate check by solid FEA

- von Mises in the plate: 2,069 psi per kip; first yield at 17,400 lb.
- Hand formulas: yield line 20,340 lb (simply supported) to 40,680 lb (clamped); punching shear 50,890 lb.
- Elastic-plastic CalculiX run: deflection reaches three times the elastic line at 43,320 lb.

![cap plate stress](../../results/figs/L3_cap_D3-B.png)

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
| base_plate | A36 | 6 x 6 x 0.375 plate | 3.83 |
| body_pipe | A53-B | 3" Sch 40 x 12 long | 7.58 |
| cap_plate | A36 | 4 x 4 x 0.375 plate, 1.312 hole | 1.56 |
| jacking_nut | steel | 1-1/4"-7 UNC heavy hex nut, 1.25 tall | 0.79 |
| jack_screw | LCROD | 1-1/4"-7 UNC rod x 13.6 long | 4.74 |
| stop_nut | steel | stop nut welded to the bottom of the screw (over-travel stop) | 0.4 |
| head_plate | A36 | 4 x 4 x 0.375 head plate welded to the screw | 1.7 |

## Assumed where the source is silent

- 3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)
- 1-1/4"-7 UNC low-carbon all-thread
- plate sizes
- loose 4 x 3/8 plate on the welded top nut

## Changes that address the weak points

- A 1/2 in cap plate.
- A guide sleeve under the cap plate so the rod cannot rock on its nut (M1).
