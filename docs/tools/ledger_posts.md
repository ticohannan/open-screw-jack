# A ledger on leaning posts

Written by `analysis/tools/T12_walls.py`. Formulas: `osj/tools/walls.py`, `osj/tools/fasteners.py`. Hand calculation, not tested.

A ledger is a board nailed across the studs of a wall; posts under it lift the wall, with the roof and ceiling it carries, off a sill that is being replaced. For the worked house the ledger carries 260 lb/ft (3.79 kN/m) ([`mcilhenny.md`](../mcilhenny.md)); posts every 4 ft lift 1,040 lb (4.6 kN) each. The nails of the ledger are on [`fasteners.md`](fasteners.md); this page is the posts.

![ledger](../../results/figs/T12_ledger_posts.png)

## The post at each lean

A 4x4 post from a sole on the ground to the ledger 84 in (2134 mm) above it. A post that leans pushes the wall inward at the ledger and its own foot outward by the same force.

| angle from the ground | post length | load along the post | post as a column holds | push on the wall and at the foot | friction needed at the foot | 16d nails in the cleat | bending in each stud from the push |
|---|---|---|---|---|---|---|---|
| 90 deg | 84 in (2134 mm) | 1,040 lb (4.6 kN) | 6,784 lb (30.2 kN) | 0 lb (0.0 kN) | 0.00 | 0 | 0 psi (0.0 MPa) |
| 85 deg | 84 in (2134 mm) | 1,044 lb (4.6 kN) | 6,745 lb (30.0 kN) | 91 lb (0.4 kN) | 0.09 | 1 | 219 psi (1.5 MPa) |
| 80 deg | 85 in (2159 mm) | 1,056 lb (4.7 kN) | 6,625 lb (29.5 kN) | 183 lb (0.8 kN) | 0.18 | 2 | 441 psi (3.0 MPa) |
| 75 deg | 87 in (2210 mm) | 1,077 lb (4.8 kN) | 6,426 lb (28.6 kN) | 279 lb (1.2 kN) | 0.27 | 3 | 670 psi (4.6 MPa) |
| 70 deg | 89 in (2261 mm) | 1,107 lb (4.9 kN) | 6,148 lb (27.3 kN) | 379 lb (1.7 kN) | 0.36 | 4 | 911 psi (6.3 MPa) |
| 60 deg | 97 in (2464 mm) | 1,201 lb (5.3 kN) | 5,367 lb (23.9 kN) | 600 lb (2.7 kN) | 0.58 | 6 | 1,445 psi (10.0 MPa) |

- Method: statics of a two-force member; the post as a column by the wood column formula, wet wood (slenderness 24 to 28, limit 50 [NDS-SLENDER]*); the post's cut top bearing on the ledger's 1-1/2 in (38 mm) edge holds 2,200 lb (9.8 kN) or more; cleat nails at 108 lb (0.5 kN) each; the push shared by the 3 studs between posts, each held at the floor and the ceiling.
- Keep the posts at 80 degrees or steeper. At 80 degrees the foot needs a friction of 0.18, which wet wood on soil cannot be trusted for ([`sliding.md`](sliding.md)): always nail the cleat.
- The inward push has to go somewhere: the ceiling joists and the floor take it at the top and bottom of the studs. A wall with its ceiling removed or its studs cut gets posts on both faces, leaning toward each other.
- The ledger: 2x10 on edge, 4 x 16d into every stud at 16 in with posts every 4 ft (wet wood; [`fasteners.md`](fasteners.md)); ledger bending 184 psi (1.3 MPa) of 800 psi (5.5 MPa).

## Cut list: 24 ft of wall

| # | piece | size | count | where bought |
|---|---|---|---|---|
| 1 | ledger | 2x10 Southern Pine No.2, 12 ft, butted over a stud | 2 | Home Depot or a lumber yard (price not read) |
| 2 | post | 4x4 Southern Pine No.2, 8 ft, cut to 85 in (2159 mm) long-point with the top seated | 7 | Home Depot, $10.78 each |
| 3 | sole | 2x10, 3 ft, flat on leveled ground, one under each post | 7 | the same |
| 4 | cleat | 2x4, 10 in, nailed to the sole behind the post's foot with 4 x 16d | 7 | Home Depot, cut from 1 x 8 ft at $3.98 |
| 5 | wedges | a pair of 2x4 wedges 12 in long under each post's foot | 7 pairs | cut on site ([`sliding.md`](sliding.md)) |
| 6 | nails | 16d common | 132 | Home Depot |

## Build steps

1. Find the studs. Snap a level line for the ledger's top, high enough to work under and below any window sill.
2. Nail the ledger to every stud with 4 x 16d, through the siding into the stud, joints over a stud.
3. Lay the soles on firm leveled ground; on soft clay size them from [`soil.md`](../soil.md).
4. Cut each post with its top seated under the ledger and its foot square on the sole at 80 degrees or steeper. Stand it, nail the cleat behind the foot, toe-nail the top to the ledger.
5. Drive the wedge pairs under the feet a little at a time along the wall, every post the same, until the wall just lifts off the sill. Nail the wedges.

## Use steps

1. Lift only enough to free the sill: about 1/8 in (3 mm). Watch the plaster and the window heads.
2. Replace the sill in lengths of two post bays at a time, never the whole wall open at once.
3. Check the wedges and cleats each morning and after rain; let down in the reverse order, a little at a time.

## Limits

- The wall is taken as sound above the ledger: rotten stud feet are cut off and sistered first ([`repairs.md`](repairs.md)).
- Wind on the wall while it hangs on posts is on [`wind.md`](wind.md); these posts are not rakers.
- Values marked * are written from memory. Not built, no test.
