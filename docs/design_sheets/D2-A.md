# D2-A: Telescoping jack: 2" in 2-1/2" pipe, 1/2 in pin resting on the outer rim

Source: Mother Earth News. Overall height at full extension: 42.4 in.

**Verdict.** The 1/2 in A307 pin in double shear limits the jack to about 5.3 kip, and the slip joint adds about 0.4 degree of built-in lean.

![D2-A](../../cad/img/D2-A.png)

CAD: [`cad/step/D2-A.step`](../../cad/step/D2-A.step) (with pad and beam for context), [`cad/step/D2-A_jack_only.step`](../../cad/step/D2-A_jack_only.step).

## Where it is safe

- Braced conditions up to about 5 kip.
- Coarse height adjustment where a one-piece pipe cannot be cut to length.

## Where it is not

- Free-standing use with more than about 2 degrees of lean above 1.6 kip.
- Resting the pin on the cut rim of the outer pipe for anything left in place.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,300 lb** (telescope: pin double shear) |
| free-standing, 0.5 degrees out of plumb | 4,220 lb |
| free-standing, 1 degree out of plumb | 2,920 lb |
| free-standing, 2 degrees out of plumb | 1,620 lb |
| free-standing, 3 degrees out of plumb | 440 lb |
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
| telescope: pin double shear | 10,603 | 2 | 5,301 | 0.5 in A307 pin |
| telescope: pin bearing on outer pipe rim | 11,894 | 2 | 5,947 | pin rests on the cut rim (two line contacts) |
| top: bearing on wood (side grain) | 13,210 | - | 8,652 | effective footprint 3.50 x 4.00 in (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 | - | 9,888 | effective footprint 4.00 x 4.00 in (plate 4 x 0.5) |
| telescope: pin bearing in inner pipe holes | 20,624 | 2 | 10,312 | - |
| screw: yield/buckling (K=2.0) | 18,125 | 1.67 | 10,853 | root dia 0.847 in, free length 4.88 in |
| telescope: inner pipe column (K=2.1 on full height) | 18,379 | 1.67 | 11,005 | 2" Sch 40 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in, overhang 1.58 in |
| telescope: inner pipe net section at holes | 29,506 | 1.67 | 17,669 | - |
| body pipe: column, sway mode (K=2.1 on full height) | 35,657 | 1.67 | 21,352 | 2-1/2" Sch 40, KL = 89 in |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 43,103 | 2 | 21,552 | 0.188 in effective leg, E6011 |
| cap plate: bending under the nut (yield line, simply supported edge) | 43,549 | 1.67 | 26,077 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 87.1 kip |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 | seat area 0.88 in^2 |
| body pipe: column, top held (K=1.0) | 50,385 | 1.67 | 30,171 | KL = 42 in |
| threads: stripping | 64,177 | 2 | 32,088 | engaged length 0.88 in, nut Fu 60 ksi assumed |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 3.02 | - | 5.3 |
| 2,000 | 2.84 | - | 4.5 |
| 3,000 | 2.44 | 0.68 | 3.7 |
| 4,000 | 2.02 | 0.59 | 3.1 |
| 6,000 | 1.32 | 0.45 | 2.2 |
| 8,000 | 0.86 | 0.36 | 1.5 |
| 10,000 | 0.57 | 0.28 | 0.8 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.6 | 2.1 | 0.2 | -3.9 |
| 6,000 | 1.8 | 0.4 | -1.4 | -5 |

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
| body_pipe | A53-B | 2-1/2" Sch 40 x 24 long | 11.6 |
| inner_pipe | A53-B | 2" Sch 40 x 25 long, 0.562 holes at 6 in | 7.53 |
| pin | A307 | 0.5 in bolt x 6 long resting on outer pipe rim | 0.27 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 24 in outer, 25 in inner, extended 12 in
- 1/2 in A307 bolt as pin

## Changes that address the weak points

- Pin through both pipes (D2-B).
- A 5/8 in pin, or a 1/2 in Grade 8 bolt with the unthreaded shank in the shear planes.
- Keep at least 12 in of overlap between the pipes.
