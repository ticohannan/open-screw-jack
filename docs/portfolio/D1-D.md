# D1-D: Welded pipe jack, heavy build, 36 in pipe

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** Same strength as D1-B when the house is braced, but at 42 in tall on a 4 in base it has little tolerance for lean when free-standing.

| | |
|---|---|
| Allowable, plumb with the house braced | **8,652 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 3,310 / **1,830** / 820 / 0 lb |
| Screw may be turned under | 1,982 lb |
| Height at full extension | 42.4 in |
| Weight | 20 lb |
| Material cost each, batch of 4 / 10 / 16 | $84 / $66 / $55 (with surplus steel $33 / $28 / $26) |
| Ranking among the short jacks | 11 of 18: safety 7.7, usability 6.4, cost 4.7 |

## Where it is safe

- Braced conditions only (top lagged to the beam, or the house held by other supports), up to about 8.6 kip plumb.

## Where it is not

- Free-standing use beyond 2 degrees of lean above about 1.8 kip; none at all beyond 4 degrees.

## Views

![D1-D outside and half section](../../cad/img/D1-D.png)

![D1-D four views](img/D1-D_views.png)

CAD: [`D1-D.step`](../../cad/step/D1-D.step) with pad and beam, [`D1-D_jack_only.step`](../../cad/step/D1-D_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D1-D section](img/D1-D_section.png)

![D1-D flat parts](img/D1-D_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 plate | 2.27 |
| body pipe | 1 | 2" Sch 40 pipe | 36 |  | 2" Sch 40 pipe, square ends | 11 |
| cap plate | 1 | flat bar 1/2 x 4 | 4 | 1 x 1.062 hole, centred | 4 x 4 x 0.5 plate | 2.27 |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 |  | 1"-8 UNC hex nut | 0.3 |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 |
| head plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 head plate | 2.27 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 5/32 in fillet | 7.5 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.1 |
| head plate to the screw end, all round | 1/4 in fillet | 3.1 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in hole in the centre of the cap plate.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
7. **Welds:** E6011 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.38 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.4 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 15 to 18 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | SSLP |
| 2" Sch 40 pipe | 4 x 10.5 ft | 327.56 | listed | SSLP |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 62.8 | estimate | see osj/cost.py |

Total $656 for 10, or $66 each; 19 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D1-D results](img/D1-D_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 1,982 | 1 | 1,982 |
| top: bearing on wood | 13,210 | - | 8,652 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| screw: yield/buckling | 18,125 | 1.67 | 10,853 |
| body pipe: column, sway mode | 18,379 | 1.67 | 11,005 |
| weld: pipe to plates | 29,245 | 2 | 14,623 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 |
| body pipe: column, top held (K=1.0) | 30,341 | 1.67 | 18,168 |
| cap plate: bending under the nut | 43,549 | 1.67 | 26,077 |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 |
| threads: stripping | 64,177 | 2 | 32,088 |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 |

**Reading.** Top: bearing on wood sets the allowable at 8,652 lb; the next limit is base: bearing on wood block at 9,888 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 3.2 | - | 5.5 |
| 2,000 | 3.02 | - | 4.8 |
| 3,000 | 2.62 | 0.66 | 4 |
| 4,000 | 2.2 | 0.61 | 3.4 |
| 6,000 | 1.5 | 0.46 | 2.4 |
| 8,000 | 1.04 | 0.41 | 1.6 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 4,740 | 3,310 | 1,830 | 820 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 2.6 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,830 lb standing alone, against 8,652 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.9 | 2.4 | 0.4 | -3.6 |
| 6,000 | 2.1 | 0.7 | -1.1 | -4.7 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 8,652 | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in wide) | 3,708 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 7,416 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 8,652 | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 3,708 lb, enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 32.7 | 21.8 | yes |
| 0.15 | 3,000 | 49.1 | 32.7 | yes |
| 0.15 | 6,000 | 98.2 | 65.4 | yes |
| 0.3 | 2,000 | 62.3 | 41.6 | yes |
| 0.3 | 3,000 | 93.5 | 62.3 | yes |
| 0.3 | 6,000 | 187 | 125 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 1,982 lb. That is below the 4,560 lb of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 24.9 kip, beam model 24.8 kip (ratio 1.00). The screw alone yields at 20.3 kip.

![buckling mode](../../results/figs/L3_buckle_D1-D.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

## Against the McIlhenny house demands

- Braced allowable 8,652 lb against 6,080 lb (a pier with both neighbours unloaded): meets it.
- Free-standing allowable at 2 degrees 1,830 lb against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 1"-8 UNC
- A307 hex bolt
- 36 in pipe

## Changes that address the weak points

- Base plate at least 8 x 8 x 1/2 with gussets, or stand it inside a crib tower as the Everlast builder did.
- Use 3 in pipe if the jack is to stay in place (the IRC minimum for a steel column).
