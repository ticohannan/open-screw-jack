# M1-F: Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Proposed build with a fixed 5 x 5 x 1/2 head plate. About 10.6 kip plumb, and about 5.1 kip free-standing at 2 degrees of lean.

| | |
|---|---|
| Allowable, plumb with the house braced | **10,629 lb** (top: bearing on wood) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 6,440 / **5,090** / 3,930 / 2,580 lb |
| Screw may be turned under | 3,274 lb |
| Height at full extension | 19.8 in |
| Weight | 25 lb |
| Material cost each, batch of 4 / 10 / 16 | $198 / $94 / $83 (with surplus steel $59 / $48 / $47) |
| Ranking among the short jacks | 7 of 18: safety 9.9, usability 6.2, cost 2.0 |

## Where it is safe

- General holding to about 10 kip plumb.
- Free-standing holds to about 5 kip with up to 2 degrees of lean.

## Where it is not

- Leaving it racked: the screw starts to yield near half a degree of racking at 5 kip, so re-plumb rather than force it.

## Views

![M1-F outside and half section](../../cad/img/M1-F.png)

![M1-F four views](img/M1-F_views.png)

CAD: [`M1-F.step`](../../cad/step/M1-F.step) with pad and beam, [`M1-F_jack_only.step`](../../cad/step/M1-F_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![M1-F section](img/M1-F_section.png)

![M1-F flat parts](img/M1-F_plates.png)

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
| head plate | 1 | flat bar 1/2 x 5 | 5 |  | 5 x 5 x 0.5 head plate | 3.55 |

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

Closed height = pipe length + 2.75 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.8 in (that leaves 1 in of screw to start on). The pipe must be at least 7 in long to swallow the screw. The 12 in pipe drawn here suits 16 to 20 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 6 | 1 x 10 ft | 149.84 | listed | SSLP |
| 3" Sch 40 pipe | 1 x 10.5 ft | 155.59 | listed | SSLP |
| flat bar 1/2 x 4.5 | 1 x 4 ft | 51.8 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | SSLP |
| 1-1/4"-5 Acme rod | 10.6 ft cut to length | 200.07 | listed | ROTON |
| flat bar 1/2 x 5 | 1 x 10 ft | 126.02 | listed | SSLP |
| heavy hex nut 1-1/4"-5 Acme | 12 each | 38.3 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| electrodes, cut-off wheels, paint, one large drill bit |  | 74.1 | estimate | see osj/cost.py |

Total $937 for 10, or $94 each; 14 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![M1-F results](img/M1-F_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 3,274 | 1 | 3,274 |
| top: bearing on wood | 16,512 | - | 10,629 |
| screw: yield/buckling | 24,732 | 1.67 | 14,809 |
| head plate: first yield in bending | 16,296 | 1 | 16,296 |
| base: bearing on wood block | 33,968 | - | 20,340 |
| cap plate: bending under the nut | 36,158 | 1.67 | 21,651 |
| weld: pipe to plates | 61,219 | 2 | 30,610 |
| body pipe: column, sway mode | 68,321 | 1.67 | 40,911 |
| body pipe: column, top held (K=1.0) | 71,813 | 1.67 | 43,002 |
| threads: stripping | 90,257 | 2 | 45,128 |
| cap plate: punching shear around the nut | 67,858 | 1.5 | 45,239 |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 |

**Reading.** Top: bearing on wood sets the allowable at 10,629 lb; the next limit is screw: yield/buckling at 14,809 lb. Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 12.9 | - | 20.3 |
| 2,000 | 12.3 | - | 19.3 |
| 3,000 | 9.67 | 0.77 | 18.3 |
| 4,000 | 7.94 | 0.46 | 17.4 |
| 6,000 | 5.4 | 0.31 | 15.5 |
| 8,000 | 3.87 | 0.2 | 13.8 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 7,590 | 6,440 | 5,090 | 3,930 | 3,120 | 2,580 | 1,730 | 1,150 |

**Reading.** Under 3,000 lb it tips at 9.7 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 5,090 lb standing alone, against 10,629 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 18.3 | 17.4 | 15.8 | 12.4 |
| 6,000 | 15.5 | 14.5 | 12.9 | 9.5 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 10,629 | top: bearing on wood |
| 2x joist or rafter on edge (1.5 in wide) | 4,555 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 9,111 | top: bearing on wood |
| 2x4 wall plate, flat (3.5 in wide) | 10,629 | top: bearing on wood |

**Reading.** Against a single 2x on edge the allowable is 4,555 lb, enough for a 3,040 lb pier. For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`).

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

### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)

- Solid model 92.8 kip, beam model 103.8 kip (ratio 0.90). The screw alone yields at 28.2 kip.

![buckling mode](../../results/figs/L3_buckle_M1-F.png)

**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.

## Against the McIlhenny house demands

- Braced allowable 10,629 lb against 6,080 lb (a pier with both neighbours unloaded): meets it.
- Free-standing allowable at 2 degrees 5,090 lb against 3,040 lb (one pier while lifting): meets it.
- Turning limit 3,274 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Changes that address the weak points

- A 4 x 8 x 3/4 head plate along the beam (M1-H) raises the wood-bearing limit to about 15 kip.
- A second nut run up against the first and tack-welded to it doubles the load the screw may be turned under (to about 6.5 kip).
- The design search (S1) shows a 1-1/2 in Acme screw without a guide carries more sideways for less money.
