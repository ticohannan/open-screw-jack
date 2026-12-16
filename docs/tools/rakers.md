# Raker shores against a wall

A raker is a sloping 4x4 from a sole on the ground to a plate on a wall. It holds a wall that leans or has lost its footing against a sideways push while the sill or the foot of the wall is rebuilt; the jacks push up, a raker pushes across. Layout after the solid-sole raker of [DHS-BIPS08]. Calculated, not tested. Written by `analysis/tools/T07_rakers.py`; formulas in `osj/tools/rakers.py`.

![raker shore](../../results/figs/T07_raker.png)

## What one raker holds

The horizontal push at the insertion point that the weakest part may take. Method: hand, the three forces at the insertion point (push, raker, wall plate) and each joint in turn. Nails: 16d common through a 2x4 cleat, yield-limit value 154 lb (683 N) each [NDS-12], times 0.7 for wet wood [AWC-CONN], no increase for a short load. Raker: a 4x4 column of its own length by the NDS column formula, wet (`shores._post_limits`). The wall plate is a 2x6 laid flat on the wall over a stud and nailed to it every 3 in (76 mm); the siding between plate and stud is not counted as a gap. Raker and sole are Southern Pine No.2 4x4.

| insertion height | angle | raker length | sole's run | one raker holds | set by | force along the raker | uplift on the wall plate | of the published 2,500 lb | same, dry wood |
|---|---|---|---|---|---|---|---|---|---|
| 4 ft (1.22 m) | 60 deg | 55-7/16 in (1408 mm) | 27-11/16 in (704 mm) | 993 lb (4,418 N) | wall plate's nails to the stud | 1,986 lb (8.8 kN) | 1,720 lb (7.7 kN) | 0.40 | 1,419 lb (6.3 kN) |
| 4 ft (1.22 m) | 45 deg | 67-7/8 in (1724 mm) | 48 in (1219 mm) | 1,505 lb (6.7 kN) | bottom cleat's nails | 2,129 lb (9.5 kN) | 1,505 lb (6.7 kN) | 0.60 | 2,150 lb (9.6 kN) |
| 6 ft (1.83 m) | 60 deg | 83-1/8 in (2112 mm) | 41-9/16 in (1056 mm) | 1,241 lb (5.5 kN) | top cleat's nails | 2,483 lb (11.0 kN) | 2,150 lb (9.6 kN) | 0.50 | 1,773 lb (7.9 kN) |
| 6 ft (1.83 m) | 45 deg | 101-13/16 in (2586 mm) | 72 in (1829 mm) | 1,505 lb (6.7 kN) | bottom cleat's nails | 2,129 lb (9.5 kN) | 1,505 lb (6.7 kN) | 0.60 | 2,150 lb (9.6 kN) |
| 8 ft (2.44 m) | 60 deg | 110-7/8 in (2816 mm) | 55-7/16 in (1408 mm) | 1,241 lb (5.5 kN) | top cleat's nails | 2,483 lb (11.0 kN) | 2,150 lb (9.6 kN) | 0.50 | 1,773 lb (7.9 kN) |
| 8 ft (2.44 m) | 45 deg | 135-3/4 in (3448 mm) (brace at mid length) | 96 in (2438 mm) | 1,505 lb (6.7 kN) | bottom cleat's nails | 2,129 lb (9.5 kN) | 1,505 lb (6.7 kN) | 0.60 | 2,150 lb (9.6 kN) |

The published rating of a 4x4 solid-sole raker is 2,500 lb (11.1 kN) [DHS-BIPS08], on a 2:1 basis against failure with nail values raised 60 % for emergency work. With ordinary nail values in wet wood the 60 degree raker at 8 ft (2.44 m) holds 1,241 lb (5.5 kN), 0.50 of that, and its top cleat's nails set it. A repair keeps a raker up for weeks, so the figures of this table are the ones to use. Raker length by the field rule (insertion height in feet times 14 at 60 degrees, times 17 at 45) is within 1 % of the exact length.

### Each part

| insertion height | angle | part | horizontal push it may take | governs |
|---|---|---|---|---|
| 4 ft (1.22 m) | 60 deg | raker as a column | 5,488 lb (24.4 kN) |  |
| 4 ft (1.22 m) | 60 deg | top cleat's nails | 1,241 lb (5.5 kN) |  |
| 4 ft (1.22 m) | 60 deg | bottom cleat's nails | 1,505 lb (6.7 kN) |  |
| 4 ft (1.22 m) | 60 deg | wall plate's nails to the stud | 993 lb (4,418 N) | yes |
| 4 ft (1.22 m) | 60 deg | wall plate crushed by the raker's end | 9,274 lb (41.3 kN) |  |
| 4 ft (1.22 m) | 45 deg | raker as a column | 6,418 lb (28.6 kN) |  |
| 4 ft (1.22 m) | 45 deg | top cleat's nails | 1,505 lb (6.7 kN) |  |
| 4 ft (1.22 m) | 45 deg | bottom cleat's nails | 1,505 lb (6.7 kN) | yes |
| 4 ft (1.22 m) | 45 deg | wall plate's nails to the stud | 1,720 lb (7.7 kN) |  |
| 4 ft (1.22 m) | 45 deg | wall plate crushed by the raker's end | 6,558 lb (29.2 kN) |  |
| 6 ft (1.83 m) | 60 deg | raker as a column | 3,446 lb (15.3 kN) |  |
| 6 ft (1.83 m) | 60 deg | top cleat's nails | 1,241 lb (5.5 kN) | yes |
| 6 ft (1.83 m) | 60 deg | bottom cleat's nails | 1,505 lb (6.7 kN) |  |
| 6 ft (1.83 m) | 60 deg | wall plate's nails to the stud | 1,490 lb (6.6 kN) |  |
| 6 ft (1.83 m) | 60 deg | wall plate crushed by the raker's end | 9,274 lb (41.3 kN) |  |
| 6 ft (1.83 m) | 45 deg | raker as a column | 3,490 lb (15.5 kN) |  |
| 6 ft (1.83 m) | 45 deg | top cleat's nails | 1,505 lb (6.7 kN) |  |
| 6 ft (1.83 m) | 45 deg | bottom cleat's nails | 1,505 lb (6.7 kN) | yes |
| 6 ft (1.83 m) | 45 deg | wall plate's nails to the stud | 2,580 lb (11.5 kN) |  |
| 6 ft (1.83 m) | 45 deg | wall plate crushed by the raker's end | 6,558 lb (29.2 kN) |  |
| 8 ft (2.44 m) | 60 deg | raker as a column | 2,123 lb (9.4 kN) |  |
| 8 ft (2.44 m) | 60 deg | top cleat's nails | 1,241 lb (5.5 kN) | yes |
| 8 ft (2.44 m) | 60 deg | bottom cleat's nails | 1,505 lb (6.7 kN) |  |
| 8 ft (2.44 m) | 60 deg | wall plate's nails to the stud | 1,986 lb (8.8 kN) |  |
| 8 ft (2.44 m) | 60 deg | wall plate crushed by the raker's end | 9,274 lb (41.3 kN) |  |
| 8 ft (2.44 m) | 45 deg | raker as a column | 2,065 lb (9.2 kN) |  |
| 8 ft (2.44 m) | 45 deg | top cleat's nails | 1,505 lb (6.7 kN) |  |
| 8 ft (2.44 m) | 45 deg | bottom cleat's nails | 1,505 lb (6.7 kN) | yes |
| 8 ft (2.44 m) | 45 deg | wall plate's nails to the stud | 3,440 lb (15.3 kN) |  |
| 8 ft (2.44 m) | 45 deg | wall plate crushed by the raker's end | 6,558 lb (29.2 kN) |  |

## The foot

The push arrives at the sole as the same horizontal force, and the raker presses the sole down with the uplift's twin. Friction alone holds the sole only if it reaches 0.58 at 60 degrees and 1.00 at 45; a wood sole on soil is taken between 0.3 and 0.6*, so the sole is always staked: steel pickets or stakes driven behind it, or the sole butted against something fixed. The stakes must hold the whole figure of the table; their hold in Houston clay is not calculated here.

## Cut list, one raker, 6 ft (1.83 m) at 60 degrees

| part | stock | cut | qty | what it is |
|---|---|---|---|---|
| wall plate | 2x6 | 108 in (2743 mm) | 1 | flat against the wall over a stud, from the sole to above the top cleat |
| raker | 4x4 | 84 in (2134 mm) | 1 | both ends cut to bear flat: 60 deg at the foot, 30 deg at the top |
| sole | 4x4 | 78 in (1981 mm) | 1 | on the ground from the wall plate's foot to 3 ft behind the raker's foot |
| top cleat | 2x4 | 30 in (762 mm) | 1 | on the wall plate above the raker's end, 20 nails in two rows |
| bottom cleat | 2x4 | 24 in (610 mm) | 1 | on the sole behind the raker's foot, 14 nails in two rows |
| wedges | 2x4 | 12 in (305 mm) | 2 | a pair of 2x4 wedges 12 in long between the raker's foot and the bottom cleat |
| nails | 16d common |  | 58 | cleats, and the wall plate to its stud every 3 in |

| to buy | cost | price | source |
|---|---|---|---|
| 1 x 2x6 (10 ft), pressure-treated Southern Pine No.2 | $9.10 | estimate | [HD] |
| 2 x 4x4 (8 ft, 8 ft), pressure-treated Southern Pine No.2 | $21.56 | excerpt | [HD] |
| 1 x 2x4 (8 ft), pressure-treated Southern Pine No.2 | $3.98 | excerpt | [HD] |
| total lumber | $34.64 | | |

Lumber and 16d common nails from The Home Depot in Houston [HD]. Stakes: 3/4 in (19 mm) or larger steel form stakes, 24 in (610 mm) or longer, from the same counter; at least two behind the sole.

## Build steps

1. Cut the raker to length with both ends cut to bear flat (60 degrees at the foot, 30 at the top for a 60 degree raker). Cut the wall plate, sole and cleats.
2. Nail the top cleat to the wall plate with its lower end where the raker's top will bear: 20 nails in two rows 1-1/2 in (38 mm) apart, staggered.
3. Nail the bottom cleat to the sole with 14 nails in two rows, leaving room for the wedge pair between it and the raker's foot.

## Use steps

1. Find a stud; stand the wall plate flat against the wall over it, on the sole, and nail it to the stud through the siding, one nail every 3 in (76 mm), staggered a little off the stud's center line.
2. Lay the sole square to the wall and drive two stakes behind its far end.
3. Set the raker under the top cleat and on the sole, and drive the wedge pair between its foot and the bottom cleat until the raker is tight. Do not drive the wall back with the wedges unless that is the job; tight is enough to hold.
4. Nail the raker to the wall plate and to the sole with two toe nails each side so it cannot kick out sideways.
5. Rakers no farther apart than 8 ft (2.44 m) along the wall [DHS-BIPS08]; brace a raker longer than 11 ft (3.35 m) at mid length, and tie neighboring rakers together with a 2x4 across them.
6. Check the wedges every day and after rain.
7. On soft or wet clay the ground under the sole, not the raker, sets what it holds: read the raker-sole table on [`soil.md`](../soil.md) for the soil at hand. Where the ground holds less than the raker, lay a 2x12 flat under the sole or a second 4x4 beside it before setting the raker, scrape off mud and fill down to firm soil first, and count more rakers at the lower figure rather than driving the wedges harder.

## Not checked

- How much push the wall puts on the raker: this page gives what a raker holds, not what a leaning wall needs.
- The stakes in the ground, the wall's studs and sheathing behind the wall plate, and the raker kicking out sideways.
- A screw foot in place of the wedges, and a steel raker. No frame model, no solid model. No test.

