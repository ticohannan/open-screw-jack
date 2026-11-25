# D1-C: Welded pipe jack, heavy build, second nut as the head (no top plate)

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** Do not use against wood. A bare nut as the head has under 2 square inches of bearing and crushes pine at about 1.4 kip allowable.

| | |
|---|---|
| Allowable, plumb with the house braced | **1,376 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 1,380 / **1,380** / 550 / 0 lb |
| Screw may be turned under | 1,982 lb |
| Height at full extension | 18.8 in |
| Weight | 10 lb |
| Material cost each, batch of 4 / 10 / 16 | $64 / $32 / $36 (with surplus steel $26 / $21 / $20) |
| Ranking among the short jacks | 14 of 17: safety 3.3, usability 6.7, cost 7.9 |

## Where it is safe

- Only against steel, or with a separate steel plate at least 4 x 4 x 1/2 between the nut and the wood (which makes it D1-B).

## Where it is not

- Direct bearing on any lumber.

## Views

![D1-C outside and half section](../../cad/img/D1-C.png)

![D1-C four views](img/D1-C_views.png)

CAD: [`D1-C.step`](../../cad/step/D1-C.step) with pad and beam, [`D1-C_jack_only.step`](../../cad/step/D1-C_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D1-C section](img/D1-C_section.png)

![D1-C flat parts](img/D1-C_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 plate | 2.27 |
| body pipe | 1 | 2" Sch 40 pipe | 12 |  | 2" Sch 40 pipe, square ends | 3.66 |
| cap plate | 1 | flat bar 1/2 x 4 | 4 | 1 x 1.062 hole, centred | 4 x 4 x 0.5 plate | 2.27 |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 |  | 1"-8 UNC hex nut | 0.3 |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 |
| head nut | 1 | hex nut 1"-8 UNC | 0 |  | 1"-8 UNC nut welded flush with the screw end | 0.3 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 5/32 in fillet | 7.5 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.1 |
| head nut to the screw end, all round | 3/16 in fillet | 3.1 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in hole in the centre of the cap plate.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Head:** run the second nut flush with the top of the screw and weld it all round.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
7. **Welds:** E6011 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.75 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.8 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 16 to 19 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 4 | 1 x 10 ft | 95.8 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| hex nut 1"-8 UNC | 20 each | 27.8 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 58.8 | estimate | see osj/cost.py |

Total $324 for 10, or $32 each; 37 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D1-C results](img/D1-C_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| top: bearing on wood | 1,839 | - | 1,376 |
| threads: turning under load | 1,982 | 1 | 1,982 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| screw: yield/buckling | 18,125 | 1.67 | 10,853 |
| weld: pipe to plates | 29,245 | 2 | 14,623 |
| body pipe: column, sway mode | 30,956 | 1.67 | 18,537 |
| body pipe: column, top held (K=1.0) | 34,149 | 1.67 | 20,448 |
| cap plate: bending under the nut | 43,549 | 1.67 | 26,077 |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 |
| threads: stripping | 64,177 | 2 | 32,088 |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 |

**Reading.** Top: bearing on wood sets the allowable at 1,376 lb; the next limit is base: bearing on wood block at 9,888 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 3.49 | - | 10 |
| 2,000 | 2.4 | - | 8 |
| 3,000 | 2.4 | - | 7.4 |
| 4,000 | 2.4 | - | 6.8 |
| 6,000 | 1.77 | 0.36 | 5.4 |
| 8,000 | 1.23 | 0.31 | 4 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 1,380 | 1,380 | 1,380 | 550 | 240 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 2.4 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,380 lb standing alone, against 1,376 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 7.1 | 5.5 | 3.7 | 0.2 |
| 6,000 | 4.9 | 3.3 | 1.5 | -2 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 1,376 | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in wide) | 1,376 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 1,376 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 1,376 | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 1,376 lb, not enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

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

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 1,376 lb against 6,080 lb (a pier with both neighbours unloaded): short of it.
- Free-standing allowable at 2 degrees 1,380 lb against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 1"-8 UNC
- A307 hex bolt

## Changes that address the weak points

- Weld on or insert a 4 x 4 x 1/2 head plate.
