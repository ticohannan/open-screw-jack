# D3-M: Mini threaded-rod jack: 3/4" pipe, 3/4"-10 rod

Source: Everlast forum. Calculated, not tested. Units: inches and pounds.

**Verdict.** A positioning screw, not a house jack: the nut head limits it to under 1 kip against wood.

| | |
|---|---|
| Allowable, plumb with the house braced | **826 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 830 / **830** / 320 / 0 lb |
| Screw may be turned under | 1,108 lb |
| Height at full extension | 13.8 in |
| Weight | 3 lb |
| Material cost each, batch of 4 / 10 / 16 | $37 / $22 / $20 (with surplus steel $25 / $17 / $16) |
| Ranking among the short jacks | 16 of 17: safety 2.1, usability 6.3, cost 9.0 |

## Where it is safe

- Holding a shim gap or a light joist while a block is fitted.

## Where it is not

- Any pier load.

## Views

![D3-M outside and half section](../../cad/img/D3-M.png)

![D3-M four views](img/D3-M_views.png)

CAD: [`D3-M.step`](../../cad/step/D3-M.step) with pad and beam, [`D3-M_jack_only.step`](../../cad/step/D3-M_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D3-M section](img/D3-M_section.png)

![D3-M flat parts](img/D3-M_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/4 x 3 | 3 |  | 3 x 3 x 0.25 plate | 0.64 |
| body pipe | 1 | 3/4" Sch 40 pipe | 8 |  | 3/4" Sch 40 pipe, square ends | 0.75 |
| cap plate | 1 | flat bar 1/4 x 2 | 2 | 1 x 0.812 hole, centred | 2 x 2 x 0.25 plate | 0.28 |
| jacking nut | 1 | hex nut 3/4"-10 UNC | 0 |  | 3/4"-10 UNC hex nut | 0.13 |
| jack screw | 1 | 3/4"-10 UNC rod | 8.91 |  | 3/4"-10 UNC rod | 0.99 |
| stop nut | 1 | hex nut 3/4"-10 UNC | 0 |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 |
| head nut | 1 | hex nut 3/4"-10 UNC | 0 |  | 3/4"-10 UNC nut welded flush with the screw end | 0.13 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 1/8 in fillet | 3.3 |
| cap plate to pipe, all round | 1/8 in fillet | 3.3 |
| stop nut or collar to the screw end | 1/8 in fillet | 2.4 |
| head nut to the screw end, all round | 3/16 in fillet | 2.4 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 13/16 in hole in the centre of the cap plate.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top.
5. **Head:** run the second nut flush with the top of the screw and weld it all round.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
7. **Welds:** E6011 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 1.81 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 2.8 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 15 to 18 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/4 x 3 | 1 x 4 ft | 19.4 | listed | SSLP |
| 3/4" Sch 40 pipe | 1 x 10.5 ft | 24.4 | estimate | by weight at the 2 to 3 in pipe price |
| flat bar 1/4 x 2 | 1 x 4 ft | 11.5 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| 3/4"-10 UNC rod | 4 x 3 ft | 80 | excerpt | USCC |
| hex nut 3/4"-10 UNC | 30 each | 21 | excerpt | ZORO-CN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 60.3 | estimate | see osj/cost.py |

Total $217 for 10, or $22 each; 44 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D3-M results](img/D3-M_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| top: bearing on wood | 1,034 | - | 826 |
| threads: turning under load | 1,108 | 1 | 1,108 |
| body pipe: column, sway mode | 7,458 | 1.67 | 4,466 |
| weld: pipe to plates | 9,487 | 2 | 4,744 |
| screw: yield/buckling | 9,242 | 1.67 | 5,534 |
| base: bearing on wood block | 8,492 | - | 5,721 |
| body pipe: column, top held (K=1.0) | 10,015 | 1.67 | 5,997 |
| nut seat: bearing on cap plate | 30,815 | 2 | 15,407 |
| threads: stripping | 34,532 | 2 | 17,266 |

**Reading.** Top: bearing on wood sets the allowable at 826 lb; the next limit is body pipe: column, sway mode at 4,466 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 2.53 | - | 7.7 |
| 2,000 | 2.45 | 0.87 | 6.1 |
| 3,000 | 1.99 | 0.66 | 4.5 |
| 4,000 | 1.4 | 0.54 | 2.7 |
| 6,000 | 0.76 | 0.36 | 0.8 |
| 8,000 | 0.27 | 0.26 | 0.1 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 830 | 830 | 830 | 320 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 2.0 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 830 lb standing alone, against 826 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 4.2 | 3.8 | 2.1 | -1.4 |
| 6,000 | 0.6 | - | - | - |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 826 | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in wide) | 826 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 826 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 826 | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 826 lb, not enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 24.8 | 16.5 | yes |
| 0.15 | 3,000 | 37.1 | 24.8 | yes |
| 0.15 | 6,000 | 74.3 | 49.5 | yes |
| 0.3 | 2,000 | 47 | 31.3 | yes |
| 0.3 | 3,000 | 70.5 | 47 | yes |
| 0.3 | 6,000 | 141 | 94 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 1,108 lb. That is below the 4,560 lb of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 826 lb against 6,080 lb (a pier with both neighbours unloaded): short of it.
- Free-standing allowable at 2 degrees 830 lb against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,108 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 3/4 in rod and 3/4 in pipe (from a search excerpt; not in the page text on refetch)
- plate sizes
- 8 in pipe, 4 in rod exposed

## Changes that address the weak points

- None worth making; build D3-B or M1 instead.
