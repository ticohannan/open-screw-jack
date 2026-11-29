# D2-B: Telescoping jack: 2-1/2" in 3" pipe, pinned through both pipes

Source: Mother Earth News (editor's variant). Overall height at full extension: 42.4 in.

**Verdict.** As D2-A but pinned through both pipes, so there is no rim bearing; the pin still limits it to about 5.3 kip. The looser 2-1/2 in 3 in fit adds about 0.9 degree of built-in lean.

![D2-B](../../cad/img/D2-B.png)

CAD: [`cad/step/D2-B.step`](../../cad/step/D2-B.step) (with pad and beam for context), [`cad/step/D2-B_jack_only.step`](../../cad/step/D2-B_jack_only.step).

## Where it is safe

- Braced conditions up to about 5 kip.

## Where it is not

- Free-standing use beyond 2 degrees of lean above about 1.4 kip.

## Allowable load

| condition | allowable load |
|---|---|
| plumb, house braced sideways | **5,300 lb** (telescope: pin double shear) |
| free-standing, 0.5 degrees out of plumb | 3,700 lb |
| free-standing, 1 degree out of plumb | 2,620 lb |
| free-standing, 2 degrees out of plumb | 1,450 lb |
| free-standing, 3 degrees out of plumb | 0 lb |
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
| top: bearing on wood (side grain) | 13,210 | - | 8,652 | effective footprint 3.50 x 4.00 in (plate 4 x 0.5) |
| base: bearing on wood block (side grain) | 15,097 | - | 9,888 | effective footprint 4.00 x 4.00 in (plate 4 x 0.5) |
| screw: yield/buckling (K=2.0) | 18,125 | 1.67 | 10,853 | root dia 0.847 in, free length 4.88 in |
| telescope: pin bearing in inner pipe holes | 27,186 | 2 | 13,593 | - |
| telescope: pin bearing in outer pipe holes | 28,927 | 2 | 14,463 | - |
| head plate: first yield in bending | 16,790 | 1 | 16,790 | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in, overhang 1.58 in |
| cap plate: bending under the nut (yield line, simply supported edge) | 32,231 | 1.67 | 19,300 | t = 0.5 in; allowable stays below first yield in the solid FE models; clamped-edge bound 64.5 kip |
| telescope: inner pipe column (K=2.1 on full height) | 35,657 | 1.67 | 21,352 | 2-1/2" Sch 40 |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 52,474 | 2 | 26,237 | 0.188 in effective leg, E6011 |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 | seat area 0.88 in^2 |
| telescope: inner pipe net section at holes | 48,328 | 1.67 | 28,939 | - |
| threads: stripping | 64,177 | 2 | 32,088 | engaged length 0.88 in, nut Fu 60 ksi assumed |
| body pipe: column, sway mode (K=2.1 on full height) | 54,157 | 1.67 | 32,429 | 3" Sch 40, KL = 89 in |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 | solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value |
| body pipe: column, top held (K=1.0) | 68,128 | 1.67 | 40,795 | KL = 42 in |

Rows with no safety factor are wood bearing: the allowable is the NDS value and the onset is the estimated mean crushing load.

## Lean and racking (free to sway, mean wood strength, no safety factor)

| load, lb | lean at tip-over, deg | lean at first screw yield, deg | peak sideways resistance, % of load |
|---|---|---|---|
| 1,000 | 2.84 | - | 5 |
| 2,000 | 2.66 | 1.04 | 4.2 |
| 3,000 | 2.26 | 0.69 | 3.4 |
| 4,000 | 1.84 | 0.6 | 2.8 |
| 6,000 | 1.14 | 0.47 | 1.9 |
| 8,000 | 0.68 | 0.34 | 1.2 |
| 10,000 | 0.39 | 0.27 | 0.5 |

Sideways force the jack returns to the house (positive) or needs from it (negative), % of vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.4 | 1.9 | -0.1 | -4.1 |
| 6,000 | 1.5 | 0.1 | -1.7 | -5.2 |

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
| body_pipe | A53-B | 3" Sch 40 x 24 long | 15.17 |
| inner_pipe | A53-B | 2-1/2" Sch 40 x 25 long, 0.562 holes at 6 in | 11.97 |
| pin | A307 | 0.5 in bolt x 6 long through both pipes | 0.31 |
| cap_plate | A36 | 4 x 4 x 0.5 plate, 1.062 hole | 2.14 |
| jacking_nut | steel | 1"-8 UNC hex nut, 0.88 tall | 0.29 |
| jack_bolt | A307 | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.67 |
| head_plate | A36 | 4 x 4 x 0.5 head plate welded to the screw | 2.27 |

## Assumed where the source is silent

- 24 in outer, 25 in inner, extended 12 in
- 1/2 in A307 bolt as pin

## Changes that address the weak points

- A 5/8 in or Grade 8 pin.
- Shim or tack the joint once the height is set to take out the slop.
