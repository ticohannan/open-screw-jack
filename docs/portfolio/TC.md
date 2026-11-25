# TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

Source: this study. Calculated, not tested. Units: inches and pounds.

**Verdict.** Lowest-cost tall build: a treated 4x4 post standing on a 1 in screw foot, with a steel cap lagged to the member above. It is a column that buckles about its 3-1/2 in dimension, so its load falls quickly with height, and it must be held at both ends.

| | |
|---|---|
| Allowable, held at both ends, at 8 ft | **2,751 lb** (column: buckling with bow, eccentricity and the soft screw) |
| Allowable at 7 / 8 / 9 ft | 3,212 / 2,751 / 2,364 lb |
| Screw may be turned under | 6,230 lb |
| Height at full extension | 96.0 in (builds from about 5 to 9 ft) |
| Weight | 47 lb |
| Material cost each, batch of 4 / 10 / 16 | $128 / $96 / $88 (with surplus steel $79 / $72 / $70) |

## Where it is safe

- Lifting or holding a wall top plate, rafter plate or ceiling beam at 7 to 9 ft, to about 3.2 kip at 7 ft and 2.4 kip at 9 ft, lagged at both ends and braced in two directions.
- One post every 4 to 6 ft under the McIlhenny eave plate.

## Where it is not

- Standing free at any load.
- A post with more than about 3/8 in of bow at 8 ft, or with a large knot near mid-height.
- Leaving a loaded timber shore for weeks: timber creeps.

## Views

![TC outside and half section](../../cad/img/TC.png)

![TC four views](img/TC_views.png)

CAD: [`TC.step`](../../cad/step/TC.step) with pad and beam, [`TC_jack_only.step`](../../cad/step/TC_jack_only.step). SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).

## Build

### Drawings

![TC section](img/TC_section.png)

![TC flat parts](img/TC_plates.png)

### Cut list

| part | qty | stock | length, in | holes | description | weight, lb |
|---|---|---|---|---|---|---|
| base plate | 1 | flat bar 3/8 x 6 | 6 | 4 x 7/16 holes, 0.75 in from each edge | 6 x 6 x 0.375 plate | 3.83 |
| jack screw | 1 | 1"-8 UNC rod | 12 |  | 1"-8 UNC rod, welded to the base plate | 2.36 |
| jacking nut | 1 | coupling nut 1"-8 UNC | 0 |  | 1"-8 UNC coupling nut, 2.75 long, carries the socket | 0.9 |
| socket plate | 1 | flat bar 3/8 x 4 | 4.5 | 1 x 1.125 hole | 3/8 plate under the socket, clearance hole | 2.15 |
| post socket | 4 | flat bar 1/4 x 4 | 6 |  | socket box: four 1/4 x 4 flats, 6 long, welded square around the post | 6.81 |
| top cap plate | 1 | flat bar 3/8 x 4 | 8 | 2 x 7/16 holes on the long centre line, 3/4 in from each end | 4 x 8 x 3/8 plate on top of the post, long side along the beam | 3.4 |
| top cap straps | 4 | flat bar 1/4 x 4 | 4 | 1 x 5/16 hole each (screw into the post) | four 1/4 x 4 flats, 4 long, welded square under the cap plate around the post | 4.54 |
| post | 1 | 4x4 treated Southern Pine | 89.2 |  | 3.5 x 3.5 post, 1.125 hole 9 deep in the lower end | 22.2 |
| lag screws | 6 | lag 3/8 x 4 | 0 |  | 3/8 x 4 hex lag screws with washers (used when the jack is fastened down) | 0.72 |

### Weld schedule

| joint | size | length, in |
|---|---|---|
| screw to base plate, all round | 1/4 in fillet | 3.1 |
| socket box corners and box to socket plate | 3/16 in fillet | 40 |
| top cap straps: corners and straps to cap plate | 3/16 in fillet | 32 |

### Steps

1. **Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.
2. **Drill** (do not torch): four 7/16 in holes in the base plate, 3/4 in in from each edge; two 7/16 in holes in the head or cap plate on its long centre line, 3/4 in from each end; a 1-1/8 in hole 9 in deep in the centre of the post's lower end (so the screw can be run right down), and the same hole through the socket plate.
3. **Foot:** stand the screw on the centre of the base plate, check it is square both ways and weld all round.
4. **Socket:** weld four 1/4 x 4 flats into a box 3-5/8 in square inside, weld the box to the socket plate, and set it on the jacking nut over the screw.
5. **Top cap:** weld four 1/4 x 4 x 4 flats into the same size box under the 4 x 8 cap plate; fix it to the post top with one screw through each strap.
6. **Post:** cut the post to length (overall height less the foot), square both ends, and stand it in the socket over the screw.
7. **Welds:** E7018 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.
8. **Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).
9. **Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.

### What to buy for 10

| item | buy | cost, $ | status | source |
|---|---|---|---|---|
| flat bar 3/8 x 6 | 1 x 10 ft | 111.22 | listed | SSLP |
| 1"-8 UNC rod | 5 x 3 ft | 164.95 | excerpt | BOLTDEPOT |
| flat bar 3/8 x 4 | 3 x 4 ft | 125.25 | listed | SSLP |
| flat bar 1/4 x 4 | 9 x 4 ft | 171.00 | listed | SSLP |
| 4x4 treated Southern Pine | 10 x 8 ft | 107.80 | excerpt | HD |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | ZORO-CN |
| lag 3/8 x 4 | 60 each | 65.4 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit |  | 104.40 | estimate | see osj/cost.py |

Total $964 for 10, or $96 each; 11 % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).

## Analysis results

![TC results](img/TC_results.png)

### 1. Limit states when plumb (hand checks to AISC 360 and NDS)

| failure mode | expected onset, lb | safety factor | allowable, lb |
|---|---|---|---|
| column: with bow, off-centre load and the soft screw | 17,812 | - | 2,751 |
| top: bearing on wood | 7,744 | - | 5,134 |
| threads: turning under load | 6,230 | 1 | 6,230 |
| base: bearing on wood block | 14,578 | - | 9,411 |
| screw: yield/buckling | 17,112 | 1.67 | 10,247 |
| threads: stripping | 194,976 | 2 | 97,488 |

**Reading.** Column: buckling with bow, eccentricity and the soft screw sets the allowable at 2,751 lb; the next limit is top: bearing on wood at 5,134 lb. Buckling gives little warning: watch the bow.

### 2. Standing free (closed-form rocking estimate only)

| height, ft | tips at, deg, 1,000 lb loose | lagged | 2,000 lb loose | 2,000 lb lagged |
|---|---|---|---|---|
| 7 | 2.3 | 6.1 | 2 | 3.2 |
| 8 | 2 | 5.3 | 1.8 | 2.8 |
| 9 | 1.8 | 4.7 | 1.6 | 2.5 |

**Reading.** One degree is about 1-5/8 in of lean in 8 ft. A tall jack that is not held at the top tips within a degree or two of that, so it is never rated to stand free. Lagging the plates raises the tipping lean at light load; it does not replace braces.

### 3. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)

| friction | load, lb | torque, ft-lb | pull on an 18 in wrench, lb | holds without creeping back |
|---|---|---|---|---|
| 0.15 | 2,000 | 31.9 | 21.3 | yes |
| 0.15 | 3,000 | 47.9 | 31.9 | yes |
| 0.15 | 6,000 | 95.8 | 63.9 | yes |
| 0.3 | 2,000 | 60.8 | 40.5 | yes |
| 0.3 | 3,000 | 91.1 | 60.8 | yes |
| 0.3 | 6,000 | 182 | 122 | yes |

**Reading.** Thread wear, not strength, limits turning under load to 6,230 lb. That covers a leading pier. Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.

### Lag screws through the plate holes

- Two 3/8 x 4 lags in the head hold 384 lb sideways (NDS yield-limit value, across the grain): the thrust of a 3,040 lb jack leaning 7.2 degrees.
- Counted at twice their reference withdrawal value they add 11,943 in-lb at the base and 2,618 in-lb at the head to the tipping resistance under 3,040 lb.

**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.

### 4. Column with bow, off-centre load and the soft screw (AISC 360 H1 for pipe, NDS 15.4 for the post)

| height, ft | allowable, lb | governed by | elastic buckling load, lb | bow at allowable, in | bow at 1,500 lb, in | bow at 1,500 lb left on (creep 1.5), in |
|---|---|---|---|---|---|---|
| 7 | 3,212 | column: buckling with bow, eccentricity and the soft screw | 22,517 | 0.53 | 0.43 | 0.47 |
| 8 | 2,751 | column: buckling with bow, eccentricity and the soft screw | 17,812 | 0.61 | 0.5 | 0.56 |
| 9 | 2,364 | column: buckling with bow, eccentricity and the soft screw | 14,324 | 0.68 | 0.59 | 0.67 |

**Reading.** The column, not the screw or the bearing, sets the load at these heights. Initial bow is taken as length/240 and the treated post is taken as wet. A bow that keeps growing as load goes on is the warning to stop.

## Against the McIlhenny house demands

- Eave top-plate lift, a post every 4 ft, roof and ceiling only: 660 lb per post. Allowable 2,751 lb at 8 ft: meets it.
- A post every 8 ft, leading, with the wall hanging from the plate: 3,120 lb per post: short of it.

## Assumed

- No.2 Southern Pine 4x4, pressure treated (wet-service values used)
- 1 in-8 coupling nut 2-3/4 in long

## Changes that address the weak points

- A 4x6 braced at mid-height in its weak direction, or TS, for more load.
- Buying the screw foot (an Ellis-type 4x4 jack) costs about the same as building it.
