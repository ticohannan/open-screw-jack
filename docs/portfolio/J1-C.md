# J1-C: Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** The joist jack built from C1 stock: C1 with the channel head. Stronger than the joist needs (the 2x edge still limits it to about 5.1 kip), and it costs about as much as a C1.

| | |
|---|---|
| Allowable, under one 2x joist on edge, lagged to it | **5,085 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 3,720 / **2,650** / 2,010 / 0 lb |
| Screw may be turned under | 6,230 lb |
| Height at full extension | 18.9 in |
| Weight | 15 lb |
| Material cost each, batch of 4 / 10 / 16 | $91 / $61 / $54 (with surplus steel $54 / $43 / $40) |

## Where it is safe

- The same joist work as J1, with a screw that may be turned under about 6.2 kip.
- A shop that is already cutting C1 parts: no new stock except the 1/4 x 2 flat for the lugs.

## Where it is not

- Piers and beams with the channel head: the lugs keep it off a 4x beam.
- Forcing a set sag out: fit the sister to the joist instead.

## Views

![J1-C outside and half section](../../cad/img/J1-C.png)

![J1-C four views](img/J1-C_views.png)

CAD: [`J1-C.step`](../../cad/step/J1-C.step) with pad and beam, [`J1-C_jack_only.step`](../../cad/step/J1-C_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![J1-C section](img/J1-C_section.png)

![J1-C flat parts](img/J1-C_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 4 | 4 |  | 4 x 4 x 0.375 plate | 1.7 |
| body pipe | 1 | 2" Sch 40 pipe | 12 |  | 2" Sch 40 pipe, square ends | 3.66 |
| cap plate | 1 | flat bar 3/8 x 4 | 4 | 1 x 1.062 hole, centred | 4 x 4 x 0.375 plate | 1.7 |
| jacking nut | 1 | coupling nut 1"-8 UNC | 0 |  | 1"-8 UNC coupling nut, 2.75 long | 0.9 |
| jack screw | 1 | 1"-8 UNC rod | 10.1 |  | 1"-8 UNC rod | 1.99 |
| stop nut | 1 | hex nut 1"-8 UNC | 0 |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 |
| head plate | 1 | flat bar 3/8 x 4 | 6 |  | 4 x 6 x 0.375 head plate | 2.55 |
| saddle lug | 2 | flat bar 1/4 x 2 | 6 | 1 x 5/16 hole each, centred | 0.25 x 2 flat on edge, 2.125 in clear between the pair | 1.7 |
| joist lags | 2 | lag 1/4 x 1-1/2 | 0 |  | 1/4 x 1-1/2 hex lag screws, one through each lug into the joist | 0.04 |
| side shims | 1 | shim set | 0 |  | strips 2 x 6: two each of 1/16, 1/8 and 1/4 (sheet metal, hardboard, plywood) | 0.2 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 5/32 in fillet | 7.5 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.1 |
| head plate to the screw end, all round | 1/4 in fillet | 3.1 |
| saddle lugs to the head plate, both sides | 3/16 in fillet | 24 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 5/16 in hole in the centre of each lug; one 1-1/16 in hole in the centre of the cap plate.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top.
5. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Weld the two lugs on edge along the plate, 2-1/8 in clear between them and square to it: a 2x offcut with a shim each side makes the spacer. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
7. **Welds:** E7018 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 3.88 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 4.9 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 17 to 19 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| 1"-8 UNC rod | 4 x 3 ft | 127.04 | excerpt | BOLTDEPOT |
| flat bar 1/4 x 2 | 3 x 4 ft | 34.5 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | ZORO-CN |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| lag 1/4 x 1-1/2 | 20 each | 1.8 | excerpt | ZORO-CN |
| shim set | 10 each | 5 | estimate | offcuts of sheet metal, hardboard and plywood |
| electrodes, cut-off wheels, paint, one large drill bit |  | 78.7 | estimate | see osj/cost.py |

Total $609 for 10, or $61 each; 19 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![J1-C results](img/J1-C_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| top: bearing on wood | 8,492 | - | 5,085 |
| threads: turning under load | 6,230 | 1 | 6,230 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| screw: yield/buckling | 17,350 | 1.67 | 10,389 |
| cap plate: bending under the nut | 20,877 | 1.67 | 12,501 |
| weld: pipe to plates | 34,120 | 2 | 17,060 |
| body pipe: column, sway mode | 30,904 | 1.67 | 18,505 |
| nut seat: bearing on cap plate | 38,767 | 2 | 19,383 |
| body pipe: column, top held (K=1.0) | 34,135 | 1.67 | 20,440 |
| cap plate: punching shear around the nut | 34,989 | 1.5 | 23,326 |
| threads: stripping | 194,976 | 2 | 97,488 |

**Reading.** Top: bearing on wood sets the allowable at 5,085 lb; the next limit is base: bearing on wood block at 9,888 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 4.09 | - | 10.6 |
| 2,000 | 3.82 | - | 9.5 |
| 3,000 | 3.55 | - | 8.5 |
| 4,000 | 3.29 | - | 7.5 |
| 6,000 | 2.35 | 0.41 | 5.8 |
| 8,000 | 1.3 | 0.31 | 3.8 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 5,000 | 3,720 | 2,650 | 2,010 | 540 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 3.5 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 2,650 lb standing alone, against 5,085 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 8.4 | 7.3 | 5.7 | 2.3 |
| 6,000 | 5.5 | 4 | 2.3 | -1.1 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 9,888 | base: bearing on wood block |
| 2x joist or rafter on edge (1.5 in wide) | 5,085 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 9,888 | base: bearing on wood block |
| 2x4 wall plate, flat (3.5 in wide) | 9,888 | base: bearing on wood block |

**Reading.** Against a single 2x on edge the allowable is 5,085 lb, enough for a 3,040 lb pier. For joists use the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 31.9 | 21.3 | yes |
| 0.15 | 3,000 | 47.9 | 31.9 | yes |
| 0.15 | 6,000 | 95.8 | 63.9 | yes |
| 0.3 | 2,000 | 60.8 | 40.5 | yes |
| 0.3 | 3,000 | 91.1 | 60.8 | yes |
| 0.3 | 6,000 | 182 | 122 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,230 lb. That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against joist loads (estimated)

- 2x6 at 24 in centres spanning 12 ft: 750 lb holds it level under 50 psf; the joist reaches its own allowable bending stress 0.52 in past level, at 992 lb on the jack. Turning limit 6,230 lb and allowable 5,085 lb both cover that.
- 2x8 at 24 in centres spanning 12 ft: 750 lb holds it level under 50 psf; the joist reaches its own allowable bending stress 0.36 in past level, at 1,138 lb on the jack. Turning limit 6,230 lb and allowable 5,085 lb both cover that.
- 2x10 at 24 in centres spanning 12 ft: 750 lb holds it level under 50 psf; the joist reaches its own allowable bending stress 0.25 in past level, at 1,297 lb on the jack. Turning limit 6,230 lb and allowable 5,085 lb both cover that.

Worked through in [`docs/low_clearance.md`](../low_clearance.md).

## Assumed

- joists 1-1/2 to 2 in thick: the 2-1/8 in channel is packed with shims
- low-carbon plain all-thread at 36 ksi yield

## Notes

- C1 with a channel head: same pipe, flat bar, rod and coupling nut, so one stock list builds both

## Changes that address the weak points

- None needed.
