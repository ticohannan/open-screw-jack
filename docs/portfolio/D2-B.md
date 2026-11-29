# D2-B: Telescoping jack: 2-1/2" in 3" pipe, pinned through both pipes

Source: Mother Earth News (editor's variant). Calculated, not tested. Units: inches and pounds.

**Verdict.** As D2-A but pinned through both pipes, so there is no rim bearing; the pin still limits it to about 5.3 kip. The looser 2-1/2 in 3 in fit adds about 0.9 degree of built-in lean.

| | |
|---|---|
| Allowable, plumb with the house braced | **5,301 lb** (telescope: pin double shear) |
| Free-standing at 1, 2, 3, 5 degrees of lean | 2,620 / **1,450** / 0 / 0 lb |
| Screw may be turned under | 1,982 lb |
| Height at full extension | 42.4 in |
| Weight | 36 lb |
| Material cost each, batch of 4 / 10 / 16 | $115 / $91 / $97 (with surplus steel $49 / $44 / $42) |
| Ranking among the short jacks | 16 of 18: safety 6.8, usability 5.2, cost 2.2 |

## Where it is safe

- Braced conditions up to about 5 kip.

## Where it is not

- Free-standing use beyond 2 degrees of lean above about 1.4 kip.

## Views

![D2-B outside and half section](../../cad/img/D2-B.png)

![D2-B four views](img/D2-B_views.png)

CAD: [`D2-B.step`](../../cad/step/D2-B.step) with pad and beam, [`D2-B_jack_only.step`](../../cad/step/D2-B_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![D2-B section](img/D2-B_section.png)

![D2-B flat parts](img/D2-B_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 plate | 2.27 |
| body pipe | 1 | 3" Sch 40 pipe | 24 |  | 3" Sch 40 pipe, square ends | 15.2 |
| inner pipe | 1 | 2-1/2" Sch 40 pipe | 25 | 4 x 0.562 cross holes at 6 in | 2-1/2" Sch 40 pipe, 0.562 cross holes at 6 in | 12.1 |
| pin | 1 | bolt 1/2 x 6 A307 | 6 |  | 0.5 in bolt used as the pin | 0.4 |
| cap plate | 1 | flat bar 1/2 x 4 | 4 | 1 x 1.062 hole, centred | 4 x 4 x 0.5 plate | 2.27 |
| jacking nut | 1 | hex nut 1"-8 UNC | 0 |  | 1"-8 UNC hex nut | 0.3 |
| jack bolt | 1 | hex bolt 1"-8 UNC x 6 | 6 |  | 1"-8 UNC x 6 hex bolt, head down inside the pipe | 1.43 |
| head plate | 1 | flat bar 1/2 x 4 | 4 |  | 4 x 4 x 0.5 head plate | 2.27 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 3/16 in fillet | 11 |
| cap plate to pipe, all round | 3/16 in fillet | 9 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.1 |
| head plate to the screw end, all round | 1/4 in fillet | 3.1 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-1/16 in hole in the centre of the cap plate; 9/16 in cross holes through the inner pipe every 6 in, and one through the outer pipe 2 in below its top.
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
| 3" Sch 40 pipe | 2 x 10.5 ft | 311.18 | listed | SSLP |
| 2-1/2" Sch 40 pipe | 2 x 10.5 ft | 243.56 | listed | SSLP |
| bolt 1/2 x 6 A307 | 10 each | 25 | estimate | typical; no listing read |
| hex nut 1"-8 UNC | 10 each | 13.9 | excerpt | USCC |
| hex bolt 1"-8 UNC x 6 | 10 each | 60 | estimate | typical A307 bolt; no listing read |
| electrodes, cut-off wheels, paint, one large drill bit |  | 68.6 | estimate | see osj/cost.py |

Total $914 for 10, or $91 each; 17 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![D2-B results](img/D2-B_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 1,982 | 1 | 1,982 |
| telescope: pin double shear | 10,603 | 2 | 5,301 |
| top: bearing on wood | 13,210 | - | 8,652 |
| base: bearing on wood block | 15,097 | - | 9,888 |
| screw: yield/buckling | 18,125 | 1.67 | 10,853 |
| telescope: pin bearing in inner pipe holes | 27,186 | 2 | 13,593 |
| telescope: pin bearing in outer pipe holes | 28,927 | 2 | 14,463 |
| head plate: first yield in bending | 16,790 | 1 | 16,790 |
| cap plate: bending under the nut | 32,231 | 1.67 | 19,300 |
| telescope: inner pipe column | 35,657 | 1.67 | 21,352 |
| weld: pipe to plates | 52,474 | 2 | 26,237 |
| nut seat: bearing on cap plate | 57,057 | 2 | 28,528 |
| telescope: inner pipe net section at holes | 48,328 | 1.67 | 28,939 |
| threads: stripping | 64,177 | 2 | 32,088 |
| body pipe: column, sway mode | 54,157 | 1.67 | 32,429 |
| cap plate: punching shear around the nut | 50,894 | 1.5 | 33,929 |
| body pipe: column, top held (K=1.0) | 68,128 | 1.67 | 40,795 |

**Reading.** Telescope: pin double shear sets the allowable at 5,301 lb; the next limit is top: bearing on wood at 8,652 lb. This is a steel limit: it gives less warning than wood crushing.

### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)

| load, lb | tips at, deg | screw first yields at, deg | most sideways force it resists, % of load |
|---|---|---|---|
| 1,000 | 2.84 | - | 5 |
| 2,000 | 2.66 | 1.04 | 4.2 |
| 3,000 | 2.26 | 0.69 | 3.4 |
| 4,000 | 1.84 | 0.6 | 2.8 |
| 6,000 | 1.14 | 0.47 | 1.9 |
| 8,000 | 0.68 | 0.34 | 1.2 |

Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:

| 0.5 deg | 1 deg | 2 deg | 3 deg | 4 deg | 5 deg | 7.5 deg | 10 deg |
|---|---|---|---|---|---|---|---|
| 3,700 | 2,620 | 1,450 | 0 | 0 | 0 | 0 | 0 |

**Reading.** Under 3,000 lb it tips at 2.3 degrees of lean if nothing else holds the house. The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. At 2 degrees it is allowed 1,450 lb standing alone, against 5,301 lb braced.

Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:

| P_lb | H/P % at 1 deg | H/P % at 2 deg | H/P % at 3 deg | H/P % at 5 deg |
|---|---|---|---|---|
| 3,000 | 3.4 | 1.9 | -0.1 | -4.1 |
| 6,000 | 1.5 | 0.1 | -1.7 | -5.2 |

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
- Free-standing allowable at 2 degrees 1,450 lb against 3,040 lb (one pier while lifting): short of it.
- Turning limit 1,982 lb against 4,560 lb (leading the lift): short of it; lift with a bottle jack and use this jack to hold.

## Assumed

- 24 in outer, 25 in inner, extended 12 in
- 1/2 in A307 bolt as pin

## Changes that address the weak points

- A 5/8 in or Grade 8 pin.
- Shim or tack the joint once the height is set to take out the slop.
