# A temporary stud wall

Written by `analysis/tools/T12_walls.py`. Formulas: `osj/tools/walls.py`. Hand calculation, not tested.

A temporary wall stands under the ceiling joists a few feet inside a bearing wall and carries the ceiling and roof while that wall, its plate or its sill is opened. For the worked house the line carries 165 lb/ft (2.41 kN/m) of dead weight, 435 lb/ft (6.35 kN/m) with the roof's live load on it ([`mcilhenny.md`](../mcilhenny.md)).

![temporary wall](../../results/figs/T12_temp_wall.png)

## The studs

2x4 Southern Pine No.2 studs between one bottom plate and a double top plate, dry wood. A 2x4 is slender its narrow way: without a row of blocking or a nailed brace it is past the slenderness a wood column is allowed (50 [NDS-SLENDER]*).

| wall height | rows of blocking | slenderness | allowed | one stud holds | set by | line held at 16 in | line held at 24 in | carries the dead load | carries it with roof live load |
|---|---|---|---|---|---|---|---|---|---|
| 96 in (2438 mm) | 0 | 61 | no | 582 lb (2.6 kN) | buckling the narrow way | 436 lb/ft (6.37 kN/m) | 291 lb/ft (4.24 kN/m) | no / no | no / no |
| 96 in (2438 mm) | 1 | 30 | yes | 2,189 lb (9.7 kN) | buckling the narrow way | 1,642 lb/ft (23.96 kN/m) | 1,095 lb/ft (15.97 kN/m) | yes / yes | yes / yes |
| 96 in (2438 mm) | 2 | 26 | yes | 2,872 lb (12.8 kN) | buckling the wide way | 2,154 lb/ft (31.43 kN/m) | 1,436 lb/ft (20.95 kN/m) | yes / yes | yes / yes |
| 114 in (2896 mm) | 0 | 73 | no | 408 lb (1.8 kN) | buckling the narrow way | 306 lb/ft (4.47 kN/m) | 204 lb/ft (2.98 kN/m) | no / no | no / no |
| 114 in (2896 mm) | 1 | 36 | yes | 1,570 lb (7.0 kN) | buckling the narrow way | 1,178 lb/ft (17.18 kN/m) | 785 lb/ft (11.46 kN/m) | yes / yes | yes / yes |
| 114 in (2896 mm) | 2 | 31 | yes | 2,090 lb (9.3 kN) | buckling the wide way | 1,568 lb/ft (22.87 kN/m) | 1,045 lb/ft (15.25 kN/m) | yes / yes | yes / yes |

The last two columns are for studs at 16 in / 24 in. Method: the wood column formula each way, and crushing of the plate under the stud's end.

- With one row of blocking the studs are far stronger than the load (1,570 lb (7.0 kN) a stud against 580 lb (2.6 kN)). The wall is governed by staying upright and by what it stands on, not by the studs.
- Top plate: two 2x4 laid flat, a joist landing midway between studs at 24 in bends it to 1,326 psi (9.1 MPa), against 1,100 psi (7.6 MPa) allowable.

## The floor under it

The wall's bottom plate loads the floor joists (16 in apart, spanning 12 ft to the middle beam in the worked house) at its distance from the outside beam. Floor taken with its dead weight and 10 psf of contents, not a full live load, while the work goes on.

| floor joist | wall's distance from the beam | bending / allowable, dead | bending / allowable, with roof live load | shear / allowable, with roof live load |
|---|---|---|---|---|
| 2x8 | over the beam | 0.41 | 0.41 | 0.58 |
| 2x8 | 24 in (610 mm) | 0.60 | 1.06 **over** | 0.51 |
| 2x8 | 36 in (914 mm) | 0.73 | 1.43 **over** | 0.47 |
| 2x8 | 48 in (1219 mm) | 0.87 | 1.69 **over** | 0.43 |
| 2x10 | over the beam | 0.29 | 0.29 | 0.46 |
| 2x10 | 24 in (610 mm) | 0.43 | 0.75 | 0.40 |
| 2x10 | 36 in (914 mm) | 0.52 | 1.02 **over** | 0.37 |
| 2x10 | 48 in (1219 mm) | 0.62 | 1.20 **over** | 0.34 |

- On 2x8 floor joists the wall is within the joists' strength only close to the beam: with the roof's live load it is over at 24 in (610 mm) and beyond. Set the wall as close to the beam as the work allows, or put a line of cribs or shores ([`cribs.md`](cribs.md), [`shores.md`](shores.md)) under the floor joists below it.
- A floor that is itself on jacks is not a base for a temporary wall: carry the wall's line down to the ground first.

## Cut list: 24 ft of wall, 114 in (2896 mm) high

| # | piece | size | count | where bought |
|---|---|---|---|---|
| 1 | bottom plate | 2x4, 12 ft | 2 | Home Depot (8 ft is $3.98; longer lengths not priced) |
| 2 | studs | 2x4 Southern Pine No.2, 10 ft, cut to 109-1/4 in (2775 mm) | 19 | the same |
| 3 | blocking | 2x4, 14-1/2 in, one between each pair of studs at mid height | 18 | cut from 3 x 8 ft |
| 4 | brace | 1x4 or 2x4, 12 ft, nailed flat across the studs corner to corner, one each way | 2 | the same |
| 5 | top plate | 2x4, 12 ft, two layers with joints staggered | 4 | the same |
| 6 | shims | pairs of wood shingle shims over each stud | 19 pairs | Home Depot |
| 7 | nails | 16d common for plates and studs, 8d for braces and blocking | about 212 | Home Depot |

## Build steps

1. Mark the wall's line on the floor and the ceiling, parallel to the bearing wall, across the joists, as near the beam below as the work allows.
2. Lay a strip of plywood or carpet under the bottom plate to save the floor; nail the double top plate together.
3. Cut the studs 1/4 in short (109-1/4 in (2775 mm)). Frame the wall flat on the floor: studs at 16 in, blocking row at mid height, then tilt it up under the ceiling joists.
4. Plumb it. Drive a pair of shims over every stud between the top plate and the ceiling until snug: tight enough to carry, not so tight the ceiling lifts.
5. Nail the braces across the studs in both directions; tack the top plate to the ceiling joists and the bottom plate to the floor so nothing can walk.

## Use steps

1. Before opening the bearing wall, go along the shims: every one snug.
2. Keep people and stored material off the roof and out of the attic while the wall carries it; the with-roof-load columns above are for a roof someone must walk on.
3. Take it down only after the permanent wall carries again: back the shims out along the wall a little at a time.

## Limits

- The roof is taken to come down through the ceiling joists at the wall plate; a roof with purlin braces or a ridge beam has other load paths to find first.
- Sideways strength is by the braces and the ceiling, by rule, not calculated. Wind on a house with a bearing wall open is on [`wind.md`](wind.md).
- Values marked * are written from memory. Not built, no test.
