# C1A: Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts

Source: this study (design search). Calculated, not tested. Units: inches and pounds.

**Verdict.** C1 with its 1 in all-thread and coupling nut swapped for a 1-1/4 in Acme screw in two stacked heavy hex nuts. Same pipe, plates and head. It costs a little less than C1 at Zoro's 12-pack nut price and stands a third more sideways load, so it is now the first cost pick. Calculated, not tested.

| | |
|---|---|
| Allowable, plumb with the house braced | **9,197 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 5,420 / **4,830** / 4,130 / 2,770 lb |
| Screw may be turned under | 6,548 lb |
| Height at full extension | 18.6 in |
| Weight | 15 lb |
| Material cost each, batch of 4 / 10 / 16 | $79 / $56 / $50 (with surplus steel $47 / $40 / $38) |
| Ranking among the short jacks | 1 of 18: safety 9.6, usability 7.4, cost 5.7 |

## Where it is safe

- Lifting and holding the McIlhenny piers (about 3 kip each, up to 6 kip when leading) with the house braced or cribbed.
- Free-standing to about 4.8 kip at 2 degrees of lean.

## Where it is not

- A single 2x joist on edge above about 3.9 kip: use a spreader.
- B7 alloy Acme rod: it needs preheat to weld the stop nut. Buy plain low-carbon rod.
- More than 3 in of screw exposed.

## Views

![C1A outside and half section](../../cad/img/C1A.png)

![C1A four views](img/C1A_views.png)

CAD: [`C1A.step`](../../cad/step/C1A.step) with pad and beam, [`C1A_jack_only.step`](../../cad/step/C1A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![C1A section](img/C1A_section.png)

![C1A flat parts](img/C1A_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 4 | 4 |  | 4 x 4 x 0.375 plate | 1.7 |
| body pipe | 1 | 2" Sch 40 pipe | 12 |  | 2" Sch 40 pipe, square ends | 3.66 |
| cap plate | 1 | flat bar 3/8 x 4 | 4 | 1 x 1.312 hole, centred | 4 x 4 x 0.375 plate | 1.7 |
| jacking nut | 2 | heavy hex nut 1-1/4"-5 Acme | 0 |  | two 1-1/4"-5 Acme heavy hex nuts, tack-welded together on the screw | 1.52 |
| jack screw | 1 | 1-1/4"-5 Acme rod | 9.88 |  | 1-1/4"-5 Acme rod | 3.04 |
| stop nut | 1 | stop collar | 0 |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 |
| head plate | 1 | flat bar 3/8 x 4 | 6 | 2 x 7/16 holes on the long centre line, 3/4 in from each end | 4 x 6 x 0.375 head plate | 2.55 |
| lag screws | 2 | lag 3/8 x 4 | 0 |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.24 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 5/32 in fillet | 7.5 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.9 |
| two jacking nuts to each other, 3 tacks | 1/8 in fillet | 1.5 |
| head plate to the screw end, all round | 1/4 in fillet | 3.9 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in hole in the centre of the cap plate; two 7/16 in holes in the head or cap plate on its long centre line, 3/4 in from each end.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below, then thread the jacking nut on from the top (two nuts run together and tack-welded to each other in three places).
5. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Keep spatter off the threads with a wet rag or anti-spatter.
6. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
7. **Welds:** E7018 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 3.62 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 4.6 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 17 to 19 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | SSLP |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.9 | listed | SSLP |
| 1-1/4"-5 Acme rod | 8.2 ft cut to length | 154.96 | listed | ROTON |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.6 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 20 each | 21.8 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 66.9 | estimate | see osj/cost.py |

Total $559 for 10, or $56 each; 13 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![C1A results](img/C1A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 6,548 | 1 | 6,548 |
| top: bearing on wood | 14,120 | - | 9,197 |
| head plate: first yield in bending | 9,349 | 1 | 9,349 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| screw: yield/buckling | 25,478 | 1.67 | 15,257 |
| weld: pipe to plates | 34,120 | 2 | 17,060 |
| body pipe: column, sway mode | 31,009 | 1.67 | 18,568 |
| body pipe: column, top held (K=1.0) | 34,162 | 1.67 | 20,456 |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 |
| threads: stripping | 180,513 | 2 | 90,257 |

**Reading.** Top: bearing on wood sets the allowable at 9,197 lb; the next limit is head plate: first yield in bending at 9,349 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 8.03 | - | 15.9 |
| 2,000 | 7.65 | - | 14.6 |
| 3,000 | 7.28 | 0.82 | 13.2 |
| 4,000 | 6.9 | 0.61 | 11.8 |
| 6,000 | 5.84 | 0.51 | 9.1 |
| 8,000 | 4.22 | 0.41 | 6.5 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 5,710 | 5,420 | 4,830 | 4,130 | 3,370 | 2,770 | 960 | 0 |

**Reading.** Under 3,000 lb it tips at 7.3 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 4,830 lb standing alone, against 9,197 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 13.1 | 12.3 | 10.7 | 7.3 |
| 6,000 | 9 | 8.2 | 6.6 | 3.2 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 9,197 | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in wide) | 3,942 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 7,883 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 9,197 | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 3,942 lb, enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 41 | 27.4 | yes |
| 0.15 | 3,000 | 61.5 | 41 | yes |
| 0.15 | 6,000 | 123 | 82.1 | yes |
| 0.3 | 2,000 | 77 | 51.3 | yes |
| 0.3 | 3,000 | 116 | 77 | yes |
| 0.3 | 6,000 | 231 | 154 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,548 lb. That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 115.2 kip, beam model 118.7 kip (ratio 0.97). The screw alone yields at 28.2 kip.

![buckling mode](../../results/figs/L3_buckle_C1A.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 0 in-lb at the base and 5,212 in-lb at the head to the tipping resistance under 3,040 lb.

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

## Against the McIlhenny house demands

- Braced allowable 9,197 lb against 6,080 lb (a pier with both neighbours unloaded): meets it.
- Free-standing allowable at 2 degrees 4,830 lb against 3,040 lb (one pier while lifting): meets it.
- Turning limit 6,548 lb against 4,560 lb (leading the lift): meets it.

## Assumed

- two 1-1/4 in-5 Acme heavy hex nuts, 2 in across flats, 1-1/4 in thick each, plain Grade 5 (Zoro G222604021, sold in 12s)
- low-carbon Acme rod at 36 ksi yield; not B7 alloy rod, which needs preheat to weld

## Notes

- same plates, pipe and head as C1; the 2 in nuts bear on the cap plate just inside the pipe wall

## Changes that address the weak points

- The strength build (S1) where a jack may have to stand alone under a heavy pier.
- C1 if the 12-pack of nuts is out of stock and the only single nut is the maker's ($20).
