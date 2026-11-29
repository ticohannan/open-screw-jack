# M1-H: Proposed: as M1-F with a 4 x 8 x 3/4 head plate laid along the beam

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Proposed build for the heaviest piers: the 4 x 8 x 3/4 head plate spreads the load along the beam, so the allowable rises to about 15 kip and the screw becomes the next limit.

| | |
|---|---|
| Allowable, plumb with the house braced | **14,809 lb** (screw: yield/buckling) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 7,340 / **5,190** / 3,900 / 2,550 lb |
| Screw may be turned under | 3,274 lb |
| Height at full extension | 20.0 in |
| Weight | 28 lb |
| Material cost each, batch of 4 / 10 / 16 | $183 / $95 / $92 (with surplus steel $61 / $50 / $50) |
| Ranking among the short jacks | 8 of 18: safety 10.0, usability 6.1, cost 1.9 |

## Where it is safe

- Holding perimeter and bearing-wall piers.
- Free-standing holds to about 5 kip where a couple of degrees of lean cannot be ruled out.

## Where it is not

- Leaving it racked: re-plumb rather than force it.

## Views

![M1-H outside and half section](../../cad/img/M1-H.png)

![M1-H four views](img/M1-H_views.png)

CAD: [`M1-H.step`](../../cad/step/M1-H.step) with pad and beam, [`M1-H_jack_only.step`](../../cad/step/M1-H_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![M1-H section](img/M1-H_section.png)

![M1-H flat parts](img/M1-H_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 6 | 6 |  | 6 x 6 x 0.5 plate | 5.1 |
| body pipe | 1 | 3" Sch 40 pipe | 12 |  | 3" Sch 40 pipe, square ends | 7.58 |
| cap plate | 1 | flat bar 1/2 x 4.5 | 4.5 | 1 x 1.312 hole, centred | 4.5 x 4.5 x 0.5 plate | 2.87 |
| guide sleeve | 1 | 1-1/4" Sch 80 pipe | 5 |  | 1-1/4" Sch 80 pipe (ID 1.278) | 1.25 |
| jacking nut | 1 | heavy hex nut 1-1/4"-5 Acme | 0 |  | 1-1/4"-5 Acme heavy hex nut | 0.76 |
| jack screw | 1 | 1-1/4"-5 Acme rod | 12.8 |  | 1-1/4"-5 Acme rod | 3.92 |
| stop nut | 1 | stop collar | 0 |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 |
| head plate | 1 | flat bar 3/4 x 4 | 8 |  | 4 x 8 x 0.75 head plate | 6.81 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 3/16 in fillet | 11 |
| cap plate to pipe, all round | 3/16 in fillet | 11 |
| guide sleeve to the underside of the cap plate, all round | 3/16 in fillet | 5.2 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.9 |
| head plate to the screw end, all round | 1/4 in fillet | 3.9 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in hole in the centre of the cap plate.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Guide:** centre the 1-1/4" Sch 80 sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all round.
5. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below and the guide, then thread the jacking nut on from the top.
6. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Keep spatter off the threads with a wet rag or anti-spatter.
7. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
8. **Welds:** E7018 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
9. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
10. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 3.00 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 4.0 in (that leaves 1 in of screw to start on). The pipe must be at least 7 in long to swallow the screw. The 12 in pipe drawn here suits 16 to 20 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 6 | 1 x 10 ft | 149.84 | listed | SSLP |
| 3" Sch 40 pipe | 1 x 10.5 ft | 155.59 | listed | SSLP |
| flat bar 1/2 x 4.5 | 1 x 4 ft | 51.8 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | SSLP |
| 1-1/4"-5 Acme rod | 10.6 ft cut to length | 200.07 | listed | ROTON |
| flat bar 3/4 x 4 | 2 x 4 ft | 138.08 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| heavy hex nut 1-1/4"-5 Acme | 12 each | 38.3 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| electrodes, cut-off wheels, paint, one large drill bit |  | 74.1 | estimate | see osj/cost.py |

Total $949 for 10, or $95 each; 28 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![M1-H results](img/M1-H_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 3,274 | 1 | 3,274 |
| screw: yield/buckling | 24,732 | 1.67 | 14,809 |
| top: bearing on wood | 24,938 | - | 14,933 |
| base: bearing on wood block | 33,968 | - | 20,340 |
| cap plate: bending under the nut | 36,158 | 1.67 | 21,651 |
| weld: pipe to plates | 61,219 | 2 | 30,610 |
| head plate: first yield in bending | 33,035 | 1 | 33,035 |
| body pipe: column, sway mode | 68,209 | 1.67 | 40,843 |
| body pipe: column, top held (K=1.0) | 71,786 | 1.67 | 42,986 |
| threads: stripping | 90,257 | 2 | 45,128 |
| cap plate: punching shear around the nut | 67,858 | 1.5 | 45,239 |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 |

**Reading.** Screw: yield/buckling sets the allowable at 14,809 lb; the next limit is top: bearing on wood at 14,933 lb. This is a steel limit: it gives less warning than wood crushing.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 12.8 | - | 20.4 |
| 2,000 | 12.4 | - | 19.4 |
| 3,000 | 9.85 | 0.66 | 18.5 |
| 4,000 | 8.23 | 0.41 | 17.6 |
| 6,000 | 5.33 | 0.26 | 15.8 |
| 8,000 | 3.82 | 0.2 | 14 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 8,690 | 7,340 | 5,190 | 3,900 | 3,090 | 2,550 | 1,770 | 1,180 |

**Reading.** Under 3,000 lb it tips at 9.8 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 5,190 lb standing alone, against 14,809 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.5 | 17.6 | 16 | 12.6 |
| 6,000 | 15.7 | 14.7 | 13.1 | 9.6 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 14,809 | screw: yield/buckling |
| 2x joist or rafter on edge (1.5 in wide) | 6,400 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 12,800 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 14,809 | screw: yield/buckling |

**Reading.** Against a single 2x on edge the allowable is 6,400 lb, enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

### 4. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 41 | 27.4 | yes |
| 0.15 | 3,000 | 61.5 | 41 | yes |
| 0.15 | 6,000 | 123 | 82.1 | yes |
| 0.3 | 2,000 | 77 | 51.3 | yes |
| 0.3 | 3,000 | 116 | 77 | yes |
| 0.3 | 6,000 | 231 | 154 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 3,274 lb. That is below the 4,560 lb of a leading pier: raise the load with a bottle jack and run the nut up behind it. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 14,809 lb against 6,080 lb (a pier with both neighbours unloaded): meets it.
- Free-standing allowable at 2 degrees 5,190 lb against 3,040 lb (one pier while lifting): meets it.
- Turning limit 3,274 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Notes

- head plate 4 in across the beam, 8 in along it; the beam's 3.5 in width limits the bearing width

## Changes that address the weak points

- A second nut tack-welded to the first doubles the load the screw may be turned under.
- S1 is this design with a 1-1/2 in Acme screw on a 2 in pipe: more sideways capacity, less weight.
