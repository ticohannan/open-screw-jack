# Timber shores: one 4x4 post, and two 4x4s lapped and clamped

Calculated, not tested. Written by `analysis/tools/T03_shores.py`; model in `osj/tools/shores.py`; table `results/tools/shores.csv`. Sources in [`docs/bibliography.md`](../bibliography.md).

## What was modelled

- Posts: SP No.2 2x4/4x4, 3.5 x 3.5 in (89 x 89 mm), wet, minimum modulus, pinned at the foot and held sideways at the head, no initial bow (the column factor Cp already allows for crookedness).
- Lapped pair: the two posts side by side, so the load steps 3.5 in (89 mm) from one to the other; two clamps 3 in (76 mm) from the ends of the lap. Each end of the shore is held on its own post's centre line, as it is when the header sits on the upper post and the lower post on its sole.
- Clamp slip along the posts: a power law through the published test, 0.005 in at 2,000 lb (8.9 kN) and 0.319 in at 9,000 lb (40.0 kN) on the pair [ELLIS-CLAMP]. Clamp stiffness across the posts 100,000 lb/in*.
- Allowable: the load where (fc/Fc*)^2 + fb/Fb reaches 1.0 for either post (the combined check of NDS 3.9.2 [NDS]), with the second-order moments taken from the model; Fc* = Fc Cp for the full height.

## Results

| height | build | allowable | NDS column formula, single post | share of the single post | clamp side force at the allowable | clamp slip at the allowable |
|---|---|---|---|---|---|---|
| 4 ft (1.22 m) | single post | 11,948 lb (53.1 kN) | 11,948 lb (53.1 kN) | 1.00 | - | - |
| 4 ft (1.22 m) | lapped 24 in | 5,433 lb (24.2 kN) | 11,948 lb (53.1 kN) | 0.45 | 198 lb (881 N) | 0.079 in (2.01 mm) |
| 4 ft (1.22 m) | lapped 36 in | 7,323 lb (32.6 kN) | 11,948 lb (53.1 kN) | 0.61 | 1,026 lb (4.6 kN) | 0.162 in (4.11 mm) |
| 6 ft (1.83 m) | single post | 8,446 lb (37.6 kN) | 8,446 lb (37.6 kN) | 1.00 | - | - |
| 6 ft (1.83 m) | lapped 24 in | 4,058 lb (18.1 kN) | 8,446 lb (37.6 kN) | 0.48 | 118 lb (525 N) | 0.036 in (0.91 mm) |
| 6 ft (1.83 m) | lapped 36 in | 4,832 lb (21.5 kN) | 8,446 lb (37.6 kN) | 0.57 | 117 lb (520 N) | 0.057 in (1.45 mm) |
| 8 ft (2.44 m) | single post | 5,462 lb (24.3 kN) | 5,462 lb (24.3 kN) | 1.00 | - | - |
| 8 ft (2.44 m) | lapped 24 in | 3,236 lb (14.4 kN) | 5,462 lb (24.3 kN) | 0.59 | 583 lb (2,593 N) | 0.016 in (0.41 mm) |
| 8 ft (2.44 m) | lapped 36 in | 3,459 lb (15.4 kN) | 5,462 lb (24.3 kN) | 0.63 | 60 lb (267 N) | 0.023 in (0.58 mm) |
| 10 ft (3.05 m) | single post | 3,675 lb (16.3 kN) | 3,675 lb (16.3 kN) | 1.00 | - | - |
| 10 ft (3.05 m) | lapped 24 in | 2,542 lb (11.3 kN) | 3,675 lb (16.3 kN) | 0.69 | 37 lb (165 N) | 0.010 in (0.25 mm) |
| 10 ft (3.05 m) | lapped 36 in | 2,612 lb (11.6 kN) | 3,675 lb (16.3 kN) | 0.71 | 38 lb (169 N) | 0.011 in (0.28 mm) |

## What it means

- The single post has no bending, so the model returns the column formula itself; the lapped rows differ from it only by the bending at the lap.
- **A lapped pair is weaker than one continuous post of the same height,** carrying 45% to 71% of it. The 3.5 in (88.9 mm) step in the load path bends the posts at the lap; the doubled section there does not make up for it. At 10 ft (3.05 m): single 3,675 lb (16.3 kN), lapped 36 in 2,612 lb (11.6 kN).
- A longer lap helps, most at short heights.
- Clamp slip is small at these loads (the slip column); the pair slips 1/16 in (1.6 mm) at 4,989 lb (22.2 kN), and 0.016 in (0.40 mm) at the working pier load of 3,040 lb (13.5 kN). Slip does not govern; the bending at the lap does.
- None of the lapped shores taller than 8 ft carries the working pier load of 3,040 lb (13.5 kN) by this check. Use them for the light supports around a repair; put the jacks under the heavy points.
- The maker's ratings for its clamp shores are higher because they come from load tests on dry Douglas fir No.1 with a 2.5:1 factor on failure [ELLIS]; these are allowable-stress figures for wet Southern Pine No.2.

