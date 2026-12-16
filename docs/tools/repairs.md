# Joist and beam repairs made while the jacks hold the floor

Written by `analysis/tools/T11_repairs.py`. Formulas: `osj/tools/repairs.py`. Hand calculation, not tested.

For Southern Pine No.2 joists and beams under a floor of 10 psf dead and 40 psf live load [IRC-LOADS]. Allowable bending from the grade's design values ([`bibliography.md`](../bibliography.md), SP-DV; sizes over 2x4 recalled*) times 1.15 for joists that share load [NDS-ADJ]*, shear 175 psi, live-load sag held to span/360 [IRC-DEFL]*. Nails are taken as in wet wood (crawl space): one 16d common through a 2x into a 2x holds 108 lb (0.5 kN) sideways ([`fasteners.md`](fasteners.md)).

Lift the joist or beam back to line first ([`lift_plan.md`](lift_plan.md); the joist jack in the [design portfolio](../portfolio/README.md)), fasten the repair with the load on the jack, then let down.

## How far a joist spans alone

This is also the table for a **full-length sister**: a new joist of the same depth beside the old one, bearing on both beams, sized as if the old one were not there.

| joist | at 16 in (406 mm) | set by | at 24 in (610 mm) | set by |
|---|---|---|---|---|
| 2x6 | 9.3 ft (2.84 m) | live-load sag | 7.6 ft (2.32 m) | bending |
| 2x8 | 11.8 ft (3.60 m) | bending | 9.7 ft (2.94 m) | bending |
| 2x10 | 14.0 ft (4.28 m) | bending | 11.5 ft (3.49 m) | bending |
| 2x12 | 16.5 ft (5.04 m) | bending | 13.5 ft (4.11 m) | bending |

Method: one joist on two supports, uniform load; bending, shear and live-load sag by beam formulas. A span longer than its row is over-stressed already, new wood or old: add a beam line or deeper sisters rather than patching.

Nails for a full-length sister: 3 x 16d in a line every 16 in (406 mm), staggered top and bottom, plus construction adhesive if wanted. They only tie the two together; each joist carries its own share to its own bearing, so the count is common practice, not a calculated number.

## A nailed scab over a crack

A scab is a short piece of the joist's own size nailed over a crack or a bad notch. The joist carries no bending at the crack, so the scabs carry all of it there, and the nails on each side of the crack hand it back to the joist as a twist on the nail group. Two rows of 16d at 3 in (76 mm), 1-1/4 in (32 mm) from the edges, crack at mid span (the worst place), joists at 16 in.

| joist | span | scabs | bending at the crack | shortest scab | nails each side of the crack, each face | all nails | most loaded nail / its value | bending in the scab / allowable |
|---|---|---|---|---|---|---|---|---|
| 2x6 | 9.0 ft (2.74 m) | one face | 675 lb-ft (0.92 kN-m) | 5 ft (1.52 m) | 18 | 36 | 0.81 | 1.07 **over** |
| 2x6 | 9.0 ft (2.74 m) | both faces | 675 lb-ft (0.92 kN-m) | 4 ft (1.22 m) | 14 | 56 | 0.64 | 0.54 |
| 2x8 | 10.0 ft (3.05 m) | one face | 833 lb-ft (1.13 kN-m) | 5 ft (1.52 m) | 18 | 36 | 0.96 | 0.82 |
| 2x8 | 10.0 ft (3.05 m) | both faces | 833 lb-ft (1.13 kN-m) | 4 ft (1.22 m) | 14 | 56 | 0.74 | 0.41 |
| 2x8 | 11.5 ft (3.51 m) | one face | 1,102 lb-ft (1.49 kN-m) | 6 ft (1.83 m) | 22 | 44 | 0.89 | 1.09 **over** |
| 2x8 | 11.5 ft (3.51 m) | both faces | 1,102 lb-ft (1.49 kN-m) | 4 ft (1.22 m) | 14 | 56 | 0.98 | 0.54 |
| 2x10 | 12.0 ft (3.66 m) | one face | 1,200 lb-ft (1.63 kN-m) | 6 ft (1.83 m) | 22 | 44 | 0.92 | 0.84 |
| 2x10 | 12.0 ft (3.66 m) | both faces | 1,200 lb-ft (1.63 kN-m) | 4 ft (1.22 m) | 14 | 56 | 0.97 | 0.42 |
| 2x10 | 14.0 ft (4.27 m) | one face | 1,633 lb-ft (2.21 kN-m) | 7 ft (2.13 m) | 26 | 52 | 0.93 | 1.15 **over** |
| 2x10 | 14.0 ft (4.27 m) | both faces | 1,633 lb-ft (2.21 kN-m) | 5 ft (1.52 m) | 18 | 72 | 0.88 | 0.57 |
| 2x12 | 16.0 ft (4.88 m) | one face | 2,133 lb-ft (2.89 kN-m) | 8 ft (2.44 m) | 30 | 60 | 0.91 | 1.08 **over** |
| 2x12 | 16.0 ft (4.88 m) | both faces | 2,133 lb-ft (2.89 kN-m) | 6 ft (1.83 m) | 22 | 88 | 0.77 | 0.54 |

- A scab on one face is over its own bending strength in 4 of 6 rows: it is one board doing the joist's whole job with no help. Use both faces, or a full-length sister.
- A scab is 4 to 6 ft long and takes 56 to 88 nails. A full-length sister on the 2x8 at 11.5 ft takes about 27: the sister is less nailing, has no joint that can creep, and is the repair to prefer wherever it can be slid in.
- Method: elastic nail group, each nail's force in proportion to its distance from the group's center; checked against the group formula of the fasteners module (ratio 1.000). Splitting of the old joist by this many nails is not checked: pre-drill dry old pine.

![scab](../../results/figs/T11_repairs.png)

## A beam joint over a pier

Beams are joined only over a pier, each end bearing on it, never between piers. With the service load of the worked house on the pier (5,980 lb (26.6 kN)), half to each end:

| beam | pier | bearing needed, each end | bearing there, each end | fits |
|---|---|---|---|---|
| 4x6 | single stack, long side across the beam | 1.510 in (38 mm) | 3-13/16 in (97 mm) | yes |
| 4x6 | double stack | 1.510 in (38 mm) | 7-13/16 in (198 mm) | yes |
| 6x6 | single stack, long side across the beam | 0.960 in (24 mm) | 3-13/16 in (97 mm) | yes |
| 6x6 | double stack | 0.960 in (24 mm) | 7-13/16 in (198 mm) | yes |

A single-stack block pier ([`piers.md`](piers.md)) is turned with its long side across the beam, which leaves under 4 in (102 mm) along the beam for each end of a joint: enough for bearing, little for error. Put a double stack, or a solid cap laid along the beam on a double stack, under a joint. Tie the two ends with a 2x on each side, 3 ft long, nailed like a sister; the side pieces keep the ends in line and carry no bending.

## A notched joist end

A joist notched on its bottom at the bearing loses shear strength faster than it loses depth (the remaining depth squared over the full depth) [NDS-NOTCH]*. With the deepest notch the code allows at an end, 0.25 of the depth [IRC-R502.8]*:

| joist | span | end reaction | whole joist holds | notched joist holds | notch ok | bearing length needed |
|---|---|---|---|---|---|---|
| 2x6 | 9.3 ft (2.84 m) | 311 lb (1.4 kN) | 962 lb (4.3 kN) | 406 lb (1.8 kN) | yes | 0.370 in (9 mm) (code minimum 1-1/2 in (38 mm) [IRC-R502.6]*) |
| 2x8 | 11.8 ft (3.60 m) | 394 lb (1.8 kN) | 1,269 lb (5.6 kN) | 535 lb (2.4 kN) | yes | 7/15 in (12 mm) (code minimum 1-1/2 in (38 mm) [IRC-R502.6]*) |
| 2x10 | 14.0 ft (4.28 m) | 468 lb (2.1 kN) | 1,619 lb (7.2 kN) | 683 lb (3.0 kN) | yes | 0.550 in (14 mm) (code minimum 1-1/2 in (38 mm) [IRC-R502.6]*) |
| 2x12 | 16.5 ft (5.04 m) | 551 lb (2.4 kN) | 1,969 lb (8.8 kN) | 831 lb (3.7 kN) | yes | 0.650 in (17 mm) (code minimum 1-1/2 in (38 mm) [IRC-R502.6]*) |

A joist with a deeper notch, or a split running from the notch, gets a full-length sister or a joist hanger on the beam; a scab does not help at an end.

## Cut list: one cracked 2x8 joist spanning 11.5 ft

| # | piece | size | count | where bought |
|---|---|---|---|---|
| 1 | sister (preferred) | 2x8 Southern Pine No.2, 12 ft, cut to bear on both beams | 1 | Home Depot or a lumber yard (price not read) |
| 2 | or scabs | 2x8 Southern Pine No.2, 4 ft | 2 | the same |
| 3 | nails | 16d common, 3-1/2 in | 27 for the sister, 56 for the scabs | Home Depot |
| 4 | adhesive (optional) | construction adhesive, one tube | 1 | Home Depot |

## Build steps

1. Find why it broke: a knot, a plumber's notch, rot, or a span too long for the size (first table). Rot is cut back to sound wood and the wet source fixed first.
2. Jack the joist to line next to the damage with a pad or a spreader under it, in small steps.
3. Sister: cut the new joist to bear at least 1-1/2 in on each beam, crown up, slide it in, clamp it to the old one, nail in lines every 16 in from the middle outward.
4. Scabs: center a 4 ft piece on the crack on each face, clamp, and nail two rows at 3 in (76 mm) from both faces, nails staggered so they do not meet.
5. Let the jack down and check the floor above for a hump or a gap.

## Use steps (looking after it)

1. Look at the repair after a season: nails tight, no new split from the nail rows, no sag at the scab's ends.
2. Do not notch or drill a sister or a scab for pipes or wires.

## Limits

- Uniform floor load only: a wall, a tub or a piano on the joist is a point load and needs its own check.
- Old lumber is often a true 2 in thick and denser than new; the tables use today's dressed sizes and No.2 values, so they are for the new wood, and the old joist is not credited.
- Values marked * are written from memory. Nail splitting, long-term creep of a nailed joint and decay are not modeled.
