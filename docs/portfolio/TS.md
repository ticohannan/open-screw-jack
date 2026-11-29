# TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Tall build with the most margin: 2 in pipe telescoping in 2-1/2 in pipe on a 5/8 in pin, with a 1-1/4 in Acme screw for the last few inches. One unit covers about 6 to 9 ft. Heavy at about 70 lb.

| | |
|---|---|
| Allowable, held at both ends, at 8 ft | **7,100 lb** (column: buckling with bow, eccentricity and the soft screw) |
| Allowable at 7 / 8 / 9 ft | 8,283 / 7,100 / 5,828 lb |
| Screw may be turned under | 6,548 lb |
| Height at full extension | 96.0 in (builds from about 6 to 9 ft) |
| Weight | 71 lb |
| Material cost each, batch of 4 / 10 / 16 | $263 / $201 / $192 (with surplus steel $104 / $96 / $95) |

## Where it is safe

- Tall lifts to about 8.3 kip at 7 ft and 5.9 kip at 9 ft, lagged at both ends and braced.
- Where the height must change between set-ups.

## Where it is not

- Standing free.
- Less than 12 in of overlap between the pipes.
- A pin smaller than 5/8 in.

## Views

![TS outside and half section](../../cad/img/TS.png)

![TS four views](img/TS_views.png)

CAD: [`TS.step`](../../cad/step/TS.step) with pad and beam, [`TS_jack_only.step`](../../cad/step/TS_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![TS section](img/TS_section.png)

![TS flat parts](img/TS_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 1/2 x 8 | 8 | 4 x 7/16 holes, 0.75 in from each edge | 8 x 8 x 0.5 plate | 9.08 |
| body pipe | 1 | 2-1/2" Sch 40 pipe | 60 |  | 2-1/2" Sch 40 pipe, square ends | 29 |
| inner pipe | 1 | 2" Sch 40 pipe | 58 | 19 x 0.688 cross holes at 3 in | 2" Sch 40 pipe, 0.688 cross holes at 3 in | 17.7 |
| pin | 1 | bolt 5/8 x 5 Gr 5 | 6 |  | 0.625 in bolt used as the pin | 0.4 |
| cap plate | 1 | flat bar 1/2 x 4 | 4 | 1 x 1.312 hole, centred | 4 x 4 x 0.5 plate | 2.27 |
| guide sleeve | 1 | 1-1/4" Sch 80 pipe | 5 |  | 1-1/4" Sch 80 pipe (ID 1.278) | 1.25 |
| jacking nut | 2 | heavy hex nut 1-1/4"-5 Acme | 0 |  | two 1-1/4"-5 Acme heavy hex nuts, tack-welded together on the screw | 1.52 |
| jack screw | 1 | 1-1/4"-5 Acme rod | 13 |  | 1-1/4"-5 Acme rod | 4 |
| stop nut | 1 | stop collar | 0 |  | nut or collar welded on the bottom of the screw (over-travel stop) | 0.2 |
| head plate | 1 | flat bar 1/2 x 4 | 8 | 2 x 7/16 holes on the long centre line, 3/4 in from each end | 4 x 8 x 0.5 head plate | 4.54 |
| lag screws | 6 | lag 3/8 x 4 | 0 |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.72 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| body pipe to base plate, all round | 3/16 in fillet | 9 |
| cap plate to pipe, all round | 5/32 in fillet | 7.5 |
| guide sleeve to the underside of the cap plate, all round | 3/16 in fillet | 5.2 |
| stop nut or collar to the screw end | 1/8 in fillet | 3.9 |
| two jacking nuts to each other, 3 tacks | 1/8 in fillet | 1.5 |
| head plate to the screw end, all round | 1/4 in fillet | 3.9 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): one 1-5/16 in hole in the centre of the cap plate; four 7/16 in holes in the base plate, 3/4 in in from each edge; two 7/16 in holes in the head or cap plate on its long centre line, 3/4 in from each end; 11/16 in cross holes through the inner pipe every 3 in, and one through the outer pipe 2 in below its top.
3. **Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.
4. **Guide:** centre the 1-1/4" Sch 80 sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all round.
5. **Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below and the guide, then thread the jacking nut on from the top (two nuts run together and tack-welded to each other in three places).
6. **Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.
7. **Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round. Keep spatter off the threads with a wet rag or anti-spatter.
8. **Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.
9. **Welds:** E7018 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
10. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
11. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 1/2 x 8 | 1 x 10 ft | 198.10 | listed | SSLP |
| 2-1/2" Sch 40 pipe | 5 x 10.5 ft | 608.90 | listed | SSLP |
| 2" Sch 40 pipe | 5 x 10.5 ft | 409.45 | listed | SSLP |
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | SSLP |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | SSLP |
| 1-1/4"-5 Acme rod | 10.8 ft cut to length | 203.99 | listed | ROTON |
| bolt 5/8 x 5 Gr 5 | 10 each | 35 | estimate | typical; no listing read |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.6 | excerpt | ZORO |
| stop collar | 10 each | 5 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 60 each | 65.4 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 75.9 | estimate | see osj/cost.py |

Total $2,006 for 10, or $201 each; 6 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![TS results](img/TS_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| threads: turning under load | 6,548 | 1 | 6,548 |
| column: with bow, off-centre load and the soft screw | 29,851 | - | 7,100 |
| telescope: pin double shear | 16,567 | 2 | 8,283 |
| top: bearing on wood | 17,726 | - | 11,356 |
| head plate: first yield in bending | 11,739 | 1 | 11,739 |
| telescope: pin bearing in inner pipe holes | 25,780 | 2 | 12,890 |
| screw: yield/buckling | 24,467 | 1.67 | 14,651 |
| telescope: inner pipe net section at holes | 28,253 | 1.67 | 16,918 |
| telescope: pin bearing in outer pipe holes | 33,982 | 2 | 16,991 |
| base: bearing on wood block | 41,949 | - | 25,119 |
| weld: pipe to plates | 50,287 | 2 | 25,144 |
| nut seat: bearing on cap plate | 115,903 | 2 | 57,951 |
| threads: stripping | 180,513 | 2 | 90,257 |

**Reading.** Column: buckling with bow, eccentricity and the soft screw sets the allowable at 7,100 lb; the next limit is telescope: pin double shear at 8,283 lb. Buckling gives little warning: watch the bow.

### 2. Standing free (closed-form rocking estimate only)

| height, ft | tips at, deg, 1,000 lb loose | lagged | 2,000 lb loose | 2,000 lb lagged |
|---|---|---|---|---|
| 7 | 3.3 | 22.3 | 3 | 4 |
| 8 | 2.8 | 19.7 | 2.6 | 3.5 |
| 9 | 2.4 | 17.6 | 2.2 | 3 |

**Reading.** One degree is about 1-5/8 in of lean in 8 ft. A tall jack that is not held at the top tips within a degree or two of that, so it is never rated to stand free. Lagging the plates raises the tipping lean at light load; it does not replace braces.

### 3. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 41 | 27.4 | yes |
| 0.15 | 3,000 | 61.5 | 41 | yes |
| 0.15 | 6,000 | 123 | 82.1 | yes |
| 0.3 | 2,000 | 77 | 51.3 | yes |
| 0.3 | 3,000 | 116 | 77 | yes |
| 0.3 | 6,000 | 231 | 154 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,548 lb. That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 24,800 in-lb at the base and 5,449 in-lb at the head to the tipping resistance under 3,040 lb.

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

### 4. Column with bow, off-centre load and the soft screw (AISC 360 H1 for pipe, NDS 15.4 for the post)

| height, ft | allowable, lb | governed by | elastic buckling load, lb | bow at allowable, in | bow at 1,500 lb, in | bow at 1,500 lb left on (creep 1.5), in |
|---|---|---|---|---|---|---|
| 7 | 8,283 | telescope: pin double shear | 41,998 | 0.38 | 0.23 | - |
| 8 | 7,100 | column: buckling with bow, eccentricity and the soft screw | 29,851 | 0.5 | 0.3 | - |
| 9 | 5,828 | column: buckling with bow, eccentricity and the soft screw | 21,729 | 0.67 | 0.42 | - |

**Reading.** The column, not the screw or the bearing, sets the load at these heights. Initial bow is taken as length/500 plus the slop of the slip joint. A bow that keeps growing as load goes on is the warning to stop.

## Against the McIlhenny house demands

- Eave top-plate lift, a post every 4 ft, roof and ceiling only: 660 lb per post. Allowable 7,100 lb at 8 ft: meets it.
- A post every 8 ft, leading, with the wall hanging from the plate: 3,120 lb per post: meets it.

## Assumed

- 5/8 in A307 bolt as the pin
- inner pipe 58 in long, cross holes every 3 in

## Changes that address the weak points

- Tack or shim the joint once the height is set to take out the slop between the pipes.
- Weld a tab with a 1/2 in hole at mid-height of the outer pipe for a 2x4 brace.
