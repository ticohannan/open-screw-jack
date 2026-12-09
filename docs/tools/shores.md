# Timber shores: one 4x4 post, and two 4x4s lapped and clamped

Calculated, not tested. Written by `analysis/tools/T03_shores.py`; model in `osj/tools/shores.py`; table `results/tools/shores.csv`. Sources in [`docs/bibliography.md`](../bibliography.md).

## What was modeled

- Posts: SP No.2 2x4/4x4, 3.5 x 3.5 in (89 x 89 mm), wet, minimum modulus, pinned at the foot and held sideways at the head, no initial bow (the column factor Cp already allows for crookedness).
- Lapped pair: the two posts side by side, so the load steps 3.5 in (89 mm) from one to the other; two clamps 3 in (76 mm) from the ends of the lap. Each end of the shore is held on its own post's center line, as it is when the header sits on the upper post and the lower post on its sole.
- Clamp slip along the posts: a power law through the published test, 0.005 in at 2,000 lb (8.9 kN) and 0.319 in at 9,000 lb (40.0 kN) on the pair [ELLIS-CLAMP]. Clamp stiffness across the posts 100,000 lb/in*.
- Allowable: the load where (fc/Fc*)^2 + fb/Fb reaches 1.0 for either post (the combined check of NDS 3.9.2 [NDS]), with the second-order moments taken from the model; Fc* = Fc Cp for the full height.

## Results

| height | build | allowable | NDS column formula, single post | share of the single post | clamp side force at the allowable | clamp slip at the allowable |
|---|---|---|---|---|---|---|
| 4 ft (1.22 m) | single post | 11,948 lb (53.1 kN) | 11,948 lb (53.1 kN) | 1.00 | - | - |
| 4 ft (1.22 m) | lapped, clamps 12 in apart | 4,860 lb (21.6 kN) | 11,948 lb (53.1 kN) | 0.41 | 91 lb (405 N) | 0.059 in (1.50 mm) |
| 4 ft (1.22 m) | lapped, clamps 18 in apart | 5,433 lb (24.2 kN) | 11,948 lb (53.1 kN) | 0.45 | 198 lb (881 N) | 0.079 in (2.01 mm) |
| 4 ft (1.22 m) | lapped, clamps 30 in apart | 7,323 lb (32.6 kN) | 11,948 lb (53.1 kN) | 0.61 | 1,026 lb (4.6 kN) | 0.162 in (4.11 mm) |
| 6 ft (1.83 m) | single post | 8,446 lb (37.6 kN) | 8,446 lb (37.6 kN) | 1.00 | - | - |
| 6 ft (1.83 m) | lapped, clamps 12 in apart | 4,000 lb (17.8 kN) | 8,446 lb (37.6 kN) | 0.47 | 514 lb (2,286 N) | 0.031 in (0.79 mm) |
| 6 ft (1.83 m) | lapped, clamps 18 in apart | 4,058 lb (18.1 kN) | 8,446 lb (37.6 kN) | 0.48 | 118 lb (525 N) | 0.036 in (0.91 mm) |
| 6 ft (1.83 m) | lapped, clamps 30 in apart | 4,832 lb (21.5 kN) | 8,446 lb (37.6 kN) | 0.57 | 117 lb (520 N) | 0.057 in (1.45 mm) |
| 8 ft (2.44 m) | single post | 5,462 lb (24.3 kN) | 5,462 lb (24.3 kN) | 1.00 | - | - |
| 8 ft (2.44 m) | lapped, clamps 12 in apart | 3,169 lb (14.1 kN) | 5,462 lb (24.3 kN) | 0.58 | 525 lb (2,335 N) | 0.015 in (0.38 mm) |
| 8 ft (2.44 m) | lapped, clamps 18 in apart | 3,236 lb (14.4 kN) | 5,462 lb (24.3 kN) | 0.59 | 583 lb (2,593 N) | 0.016 in (0.41 mm) |
| 8 ft (2.44 m) | lapped, clamps 30 in apart | 3,459 lb (15.4 kN) | 5,462 lb (24.3 kN) | 0.63 | 60 lb (267 N) | 0.023 in (0.58 mm) |
| 10 ft (3.05 m) | single post | 3,675 lb (16.3 kN) | 3,675 lb (16.3 kN) | 1.00 | - | - |
| 10 ft (3.05 m) | lapped, clamps 12 in apart | 2,505 lb (11.1 kN) | 3,675 lb (16.3 kN) | 0.68 | 227 lb (1,010 N) | 0.009 in (0.23 mm) |
| 10 ft (3.05 m) | lapped, clamps 18 in apart | 2,542 lb (11.3 kN) | 3,675 lb (16.3 kN) | 0.69 | 37 lb (165 N) | 0.010 in (0.25 mm) |
| 10 ft (3.05 m) | lapped, clamps 30 in apart | 2,612 lb (11.6 kN) | 3,675 lb (16.3 kN) | 0.71 | 38 lb (169 N) | 0.011 in (0.28 mm) |

## What it means

- The single post has no bending, so the model returns the column formula itself; the lapped rows differ from it only by the bending at the lap.
- **A lapped pair is weaker than one continuous post of the same height,** carrying 41% to 71% of it. The 3.5 in (88.9 mm) step in the load path bends the posts at the lap; the doubled section there does not make up for it. At 10 ft (3.05 m): single 3,675 lb (16.3 kN), lapped with the clamps 30 in (762 mm) apart 2,612 lb (11.6 kN).
- Clamps farther apart help, most at short heights; the maker's 12 in (305 mm) spacing is the weakest row of each height.
- Clamp slip is small at these loads (the slip column); the pair slips 1/16 in (1.6 mm) at 4,989 lb (22.2 kN), and 0.016 in (0.40 mm) at the working pier load of 3,040 lb (13.5 kN). Slip does not govern; the bending at the lap does.
- None of the lapped shores taller than 8 ft carries the working pier load of 3,040 lb (13.5 kN) by this check. Use them for the light supports around a repair; put the jacks under the heavy points.
- The maker's ratings for its clamp shores are higher because they come from load tests on dry Douglas fir No.1 with a 2.5:1 factor on failure [ELLIS]; these are allowable-stress figures for wet Southern Pine No.2.

## The shore as built

Two 4x4s side by side and two shore clamps, fixed the maker's way [ELLIS-CAT]: both clamps nailed to the lower post, the top one 2 in (51 mm) below its top and the second 12 in (305 mm) below that, center to center. The upper post slides through both clamps and locks where it is left. Drawn for 8 ft (2.44 m):

![shore](../../results/figs/T03_shore.png)

### Cut list and cost

| shore | lower post | upper post | reach | 4x4 to buy | two clamps | total | allowable (table above, clamps 12 in (305 mm) apart) |
|---|---|---|---|---|---|---|---|
| 6 ft (1.83 m) | 4 ft (1.22 m) | 4 ft (1.22 m) | 4.2 to 6.5 ft (1.27 to 1.98 m) | 8 ft, $10.78 [HD] | $28.64 [OCM-CLAMP] | $39.42 | 4,000 lb (17.8 kN) |
| 8 ft (2.44 m) | 6 ft (1.83 m) | 4 ft (1.22 m) | 6.2 to 8.5 ft (1.88 to 2.59 m) | 10 ft, $16.78 [HD] | $28.64 [OCM-CLAMP] | $45.42 | 3,169 lb (14.1 kN) |
| 10 ft (3.05 m) | 8 ft (2.44 m) | 4 ft (1.22 m) | 8.2 to 10.5 ft (2.49 to 3.20 m) | two 8 ft, $21.56 [HD] | $28.64 [OCM-CLAMP] | $50.20 | 2,505 lb (11.1 kN) |

- The allowable is for the shore at its named height. Set taller than that, take the next taller row's figure; do not use the last 6 in (152 mm) of reach of the 10 ft shore.
- Lumber: pressure-treated Southern Pine No.2 4x4, ground contact, from The Home Depot (Houston stores) or a lumber yard in [`docs/supplies.md`](../supplies.md). Pick straight sticks with no large edge knots.
- Clamps: 4x4 shore clamps, $14.32 each online [OCM-CLAMP]. No Houston counter was found that stocks them; a concrete-forming supplier is the place to ask.
- Nails: 16d duplex (double-headed) nails, one in every nail hole of each clamp, and two more as safety nails (below). Count the holes on the clamps bought*.
- Sole: pad A of the site kit ([`docs/site_kit.md`](../site_kit.md)). Head: the shore bears on the underside of a 4x6 header or the beam itself; a 4x4 end on wet side grain is good for more than any lapped shore here ([`cribs.md`](cribs.md), post bearing).

### Build

1. Cut the two posts square. Mark the lower post 2 in (51 mm) and 14 in (356 mm) below its top.
2. Nail the first clamp to the lower post with its center on the upper mark and the second on the lower mark, both opening to the same side, with duplex nails [ELLIS-CAT].
3. Check: the upper post slides through both clamps by hand and stays where it is let go.

### Use

1. Lay the sole on firm, level ground under the point to be held. Stand the lower post on it, plumb both ways.
2. Slide the upper post up through the clamps until it is tight under the header. It must pass through both clamps with at least 3 in (76 mm) showing below the lower one.
3. Seat each clamp with a hammer on its lug, then drive a safety nail into the upper post just above each clamp; the nail carries no load, it keeps the clamp from working loose [ELLIS-CAT].
4. Toe-nail or cleat the head to the header and the foot to the sole so neither can be kicked out ([`fasteners.md`](fasteners.md)).
5. Check plumb again. A shore out of plumb by more than 1 in over 8 ft (25 mm over 2.4 m) is reset, not loaded.
6. Load: no more than the allowable in the table for its height. These shores are for the light supports around a repair (joists, a ledger, a temporary header); a pier's working load of 3,040 lb (13.5 kN) goes on a jack or a crib.
7. To take it down: carry the load on something else first, pull the safety nails, knock the clamps up to free them, and lower the upper post by hand.

### Check behind it

The allowable column is the frame model above at the maker's clamp spacing. A solid model of both posts with contact at the lap (case f18, [`docs/solid_cases.md`](../solid_cases.md)) was loaded to the frame model's allowable; its largest combined stress ratio in a post, away from the clamps, is 0.80 to 1.01 over 27 runs where the frame model has 1.00, and 0.80 to 0.99 for the 11 runs at the maker's spacing (4 ft (1.22 m), 6 ft (1.83 m), 8 ft (2.44 m), 10 ft (3.05 m) tall). The frame model is on the safe side, or within 1 %, in every run; the shortest shores differ most, and the ratios do not move with the mesh (two or three meshes a row). Nothing here has been load-tested; the maker's own ratings are for dry Douglas fir and are higher [ELLIS-CAT].

