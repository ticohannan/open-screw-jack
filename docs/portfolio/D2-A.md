# D2-A: Telescoping jack: 2" in 2-1/2" pipe, 1/2 in pin resting on the outer rim

Source: Mother Earth News. Calculated, not tested. Units: inches and pounds.

**Verdict.** The 1/2 in A307 pin in double shear limits the jack to about 5.3 kip, and the slip joint adds about 0.4 degree of built-in lean.

| | |
|---|---|
| Allowable, plumb with the house braced | **5,301 lb** (telescope: pin double shear) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 2,920 / **1,620** / 440 / 0 lb |
| Screw may be turned under | 1,982 lb |
| Height at full extension | 42.4 in |
| Weight | 28 lb |
| Material cost each, batch of 4 / 10 / 16 | $97 / $76 / $78 (with surplus steel $42 / $37 / $36) |
| Ranking among the short jacks | 14 of 18: safety 6.9, usability 5.7, cost 3.7 |

## Where it is safe

- Braced conditions up to about 5 kip.
- Coarse height adjustment where a one-piece pipe cannot be cut to length.

## Where it is not

- Free-standing use with more than about 2 degrees of lean above 1.6 kip.
- Resting the pin on the cut rim of the outer pipe for anything left in place.

## Views

![D2-A outside and half section](../../cad/img/D2-A.png)

![D2-A four views](img/D2-A_views.png)

CAD: [`D2-A.step`](../../cad/step/D2-A.step) with pad and beam, [`D2-A_jack_only.step`](../../cad/step/D2-A_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D2-A section](img/D2-A_section.png)

![D2-A flat parts](img/D2-A_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 plate | 2.27 |
| body pipe | 1 | 2-1/2" Sch 40 pipe | 24 |  | 2-1/2" Sch 40 pipe, square ends | 11.6 |
| inner pipe | 1 | 2" Sch 40 pipe | 25 | 4 x 0.562 cross holes at 6 in | 2" Sch 40 pipe, 0.562 cross holes at 6 in | 7.62 |
| pin | 1 | bolt 1/2 x 6 A307 | 6 |  | 0.5 in bolt used as the pin | 0.4 |
| cap plate | 1 | flat bar 1/2 x 4 | 4 | 1 x 1.062 hole, centred | 4 x 4 x 0.5 plate | 2.27 |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 |  | 1"-8 UNC hex nut | 0.3 |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 |
| head plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 head plate | 2.27 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 3/16 in fillet | 9 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.1 |
| head plate to the screw end, all round | 1/4 in fillet | 3.1 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in hole in the centre of the cap plate; 9/16 in cross holes through the inner pipe every 6 in.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.
5. **Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.
6. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Keep spatter off the threads with a wet rag or anti-spatter.
7. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
8. **Welds:** E6011 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
9. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
10. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### Body length for the space you have

Closed height = pipe length + 2.38 in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less 3.4 in (that leaves 1 in of screw to start on). The pipe must be at least 5 in long to swallow the screw. The 12 in pipe drawn here suits 15 to 18 in of clear height.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | SSLP |
| 2-1/2" Sch 40 pipe | 2 x 10.5 ft | 243.56 | listed | SSLP |
| 2" Sch 40 pipe | 2 x 10.5 ft | 163.78 | listed | SSLP |
| bolt 1/2 x 6 A307 | 10 each | 25 | estimate | typical; no listing read |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 67.2 | estimate | see osj/cost.py |

Total $765 for 10, or $76 each; 20 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D2-A results](img/D2-A_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 1,982 | 1 | 1,982 |
| telescope: pin double shear | 10,603 | 2 | 5,301 |
| telescope: pin bearing on outer pipe rim | 11,894 | 2 | 5,947 |
| top: bearing on wood | 13,210 | - | 8,652 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| telescope: pin bearing in inner pipe holes | 20,624 | 2 | 10,312 |
| screw: yield/buckling | 18,125 | 1.67 | 10,853 |
| telescope: inner pipe column | 18,379 | 1.67 | 11,005 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 |
| telescope: inner pipe net section at holes | 29,506 | 1.67 | 17,669 |
| body pipe: column, sway mode | 35,657 | 1.67 | 21,352 |
| weld: pipe to plates | 43,103 | 2 | 21,552 |
| cap plate: bending under the nut | 43,549 | 1.67 | 26,077 |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 |
| body pipe: column, top held (K=1.0) | 50,385 | 1.67 | 30,171 |
| threads: stripping | 64,177 | 2 | 32,088 |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 |

**Reading.** Telescope: pin double shear sets the allowable at 5,301 lb; the next limit is telescope: pin bearing on outer pipe rim at 5,947 lb. This is a steel limit: it gives less warning than wood crushing.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 3.02 | - | 5.3 |
| 2,000 | 2.84 | - | 4.5 |
| 3,000 | 2.44 | 0.68 | 3.7 |
| 4,000 | 2.02 | 0.59 | 3.1 |
| 6,000 | 1.32 | 0.45 | 2.2 |
| 8,000 | 0.86 | 0.36 | 1.5 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 4,220 | 2,920 | 1,620 | 440 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 2.4 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,620 lb standing alone, against 5,301 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.6 | 2.1 | 0.2 | -3.9 |
| 6,000 | 1.8 | 0.4 | -1.4 | -5 |

### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)

| against | allowable, lb | governed by |
|---|---|---|
| 4x beam (3.5 in wide) | 5,301 | telescope: pin double shear |
| 2x joist or rafter on edge (1.5 in wide) | 3,708 | top: bearing on wood |
| doubled 2x on edge (3 in wide) | 5,301 | telescope: pin double shear |
| 2x4 wall plate, flat (3.5 in wide) | 5,301 | telescope: pin double shear |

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

### 5. Solid finite-element checks

No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).

## Against the McIlhenny house demands

- Braced allowable 5,301 lb against 6,080 lb (a pier with both neighbours unloaded): short of it.
- Free-standing allowable at 2 degrees 1,620 lb against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 24 in outer, 25 in inner, extended 12 in
- 1/2 in A307 bolt as pin

## Changes that address the weak points

- Pin through both pipes (D2-B).
- A 5/8 in pin, or a 1/2 in Grade 8 bolt with the unthreaded shank in the shear planes.
- Keep at least 12 in of overlap between the pipes.
