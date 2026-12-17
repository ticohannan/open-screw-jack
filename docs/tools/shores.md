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
- Sole: pad A of the site kit on firm ground, pad B or C on clay or soft ground: on the worst Houston clay pad A holds less than any shore here ([`docs/site_kit.md`](../site_kit.md), [`soil.md`](../soil.md)). Head: the shore bears on the underside of a 4x6 header or the beam itself; a 4x4 end on wet side grain is good for more than any lapped shore here ([`cribs.md`](cribs.md), post bearing).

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

## Shop-built joints: the two posts in line

The bought clamps are not what limits the lapped shore: the frame model gives the same allowable with the clamps' slip switched off. The limit is the step in the load path where the posts stand side by side. A copy of the clamp, a clamp that pinches, or bolts through the lap all keep that step and gain nothing. The joints below put the two posts in line, one on top of the other, and can be made with a saw, a drill and (for the saddle) a welder.

![shop-built joints](../../results/figs/T03_joints.png)

| joint | made of | weld | cost of the joint | allowable at 6 ft / 8 ft / 10 ft | against two bought clamps | governed by | with tight holes |
|---|---|---|---|---|---|---|---|
| two bought clamps, posts lapped | the shore above | no | $28.64 [OCM-CLAMP] | 4,000 lb / 3,169 lb / 2,505 lb | | the step in the load path | |
| wood scabs | two 2x4 scabs, one each side, four 5/8 in bolts through each post | no | $55.18 | 5,109 lb / 4,015 lb / 2,742 lb | +28 % / +27 % / +9 % | bolts / kinked column / kinked column | 5,109 lb / 4,808 lb / 3,229 lb |
| welded saddle | two 1/4 x 3 in straps with a 3/8 in seat plate welded between them, three 5/8 in bolts through the lower post | yes | $29.83 | 5,128 lb / 4,231 lb / 2,874 lb | +28 % / +33 % / +15 % | bolts / kinked column / kinked column | 5,128 lb / 4,925 lb / 3,302 lb |
| welded saddle, four bolts | two 1/4 x 3 in straps with a 1/2 in seat plate welded between them, four 5/8 in bolts at 4 in through the lower post | yes | $38.52 | 6,491 lb / 4,668 lb / 3,143 lb | +62 % / +47 % / +25 % | bolts / kinked column / kinked column | 6,491 lb / 5,153 lb / 3,449 lb |

How each figure was obtained:

- *Bolts*: hand, the yield-limit equations for a 5/8 in (15.9 mm) bolt in double shear along the grain [NDS-12], Southern Pine, wet-service factor 0.7 [AWC-CONN], no increase for a short load, times the group action factor for bolts in one row (0.97 scabs, 0.97 saddle, 0.92 four-bolt saddle; the function gives 0.98 for the worked example of [CALTRANS-D12], which prints 0.98). Bolt bending yield 45 ksi (310 MPa) and steel bearing 87 ksi (600 MPa) are from [TR12]. One bolt carries 1,311 lb (5.83 kN) between 2x4 scabs and 1,761 lb (7.83 kN) between 1/4 in (6.3 mm) steel straps (mode IIIs in both). Bolts are 7 diameters from the post's end, at least 4 apart and on the post's center line [CALTRANS-D12].
- *The kinked column*: frame model, second-order, the same wood interaction check as the shore above. A hole drilled 1/16 in (1.6 mm) over the bolt lets a post turn in the joint by 1/16 in (1.6 mm) over the length of its bolt group; that kink is put in at the joint (once for a saddle, twice for a splice), with the bolts' slip as a rotational spring [NDS-SLIP]. The joint is at mid-height, the worst place. The kinked column carries 0.74 to 0.87 of one continuous post.
- *Seat plate*: hand, a plate spanning between the straps under the post's end, first yield: 5,786 lb (25.7 kN) for 3/8 in (9.5 mm), 10,286 lb (45.8 kN) for 1/2 in (12.7 mm). *Welds*: hand, 3/16 in (4.8 mm) fillets along both faces of each end of the seat, 33,406 lb (149 kN).
- *Tight holes*: the same with 1/64 in (0.4 mm) of slack, which is a hole drilled at bolt size through the steel straps used as a jig and the bolt driven in.
- *Cost*: steel by weight at the Houston counter price [SSLP]; 5/8 in (15.9 mm) hex bolts 5 in (127 mm) $2.89, 8 in (203 mm) $4.90 [HD-BOLT58]; a nut and two washers $1.50 a bolt (an estimate*); 2x4 from the lumber list. Posts are not counted: they are the same two 4x4s.

Reading it: the saddle costs what two clamps cost and carries more at every height; the fourth bolt and a longer bolt group buy most of what tight holes would. The scabs need no welder and no steel, and cost more because they take eight long bolts. The gain shrinks with height, because a slender post is hurt more by the kink.

### Cut lists

| joint | piece | size | from |
|---|---|---|---|
| welded saddle | 2 straps | 1/4 x 3 x 17 in (6.3 x 76.2 x 432 mm) flat bar, A36 | steel counter [SSLP] |
|  | 1 seat plate | 3/8 x 3 x 3-1/2 in (9.5 x 76.2 x 88.9 mm) flat bar, A36 | steel counter [SSLP] |
|  | 4 bolts | 5/8 in-11 x 5 in hex bolt, zinc, with nut and two flat washers (3 carry load, 1 keeps the upper post) | The Home Depot [HD-BOLT58] |
| welded saddle, four bolts | 2 straps | 1/4 x 3 x 23 in (6.3 x 76.2 x 584 mm) flat bar, A36 | steel counter [SSLP] |
|  | 1 seat plate | 1/2 x 3 x 3-1/2 in (12.7 x 76.2 x 88.9 mm) flat bar, A36 | steel counter [SSLP] |
|  | 5 bolts | 5/8 in-11 x 5 in hex bolt, zinc, with nut and two flat washers (4 carry load, 1 keeps the upper post) | The Home Depot [HD-BOLT58] |
| wood scabs | 2 scabs | 2x4 x 37 in, pressure-treated Southern Pine No.2 | The Home Depot, one 8 ft (2.44 m) 2x4 |
|  | 8 bolts | 5/8 in-11 x 8 in hex bolt, zinc, with nut and two flat washers | The Home Depot [HD-BOLT58] |

### Build: welded saddle

1. Cut the two straps (1/4 x 3 x 17 in (6.3 x 76.2 x 432 mm)) and the seat plate (3/8 x 3 x 3-1/2 in (9.5 x 76.2 x 88.9 mm)). Clamp the straps together and drill them as a pair on the center line: 3 holes of 5/8 in (15.9 mm) at 2, 5, 8 in (203 mm) from the foot of the strap, and one more at 14-3/4 in (375 mm) for the keeper bolt.
2. Stand the straps 3-1/2 in (88.9 mm) apart on a 4x4 cutoff. Tack the seat plate between them, its underside 12-3/8 in (314 mm) above the foot of the straps, square to both. Weld a 3/16 in (4.8 mm) fillet along both faces of each end of the seat.
3. Slide the saddle over the top of the lower post until the seat sits on the post's end. Drill the post through the straps' holes with a 5/8 in (15.9 mm) bit, from both sides to the middle, and drive the bolts. Washers under head and nut; tighten until the washers bite, no more.
4. Check: the saddle does not rock on the post by hand, and the upper post drops between the straps onto the seat.

Four-bolt saddle: the same steps with its own sizes. Cut the two straps (1/4 x 3 x 23 in (6.3 x 76.2 x 584 mm)) and the seat plate (1/2 x 3 x 3-1/2 in (12.7 x 76.2 x 88.9 mm)). Clamp the straps together and drill them as a pair on the center line: 4 holes of 5/8 in (15.9 mm) at 2, 6, 10, 14 in (356 mm) from the foot of the strap, and one more at 20-7/8 in (530 mm) for the keeper bolt. Stand the straps 3-1/2 in (88.9 mm) apart on a 4x4 cutoff. Tack the seat plate between them, its underside 18-3/8 in (467 mm) above the foot of the straps, square to both.

Sheets to print (side view with every height from the strap's foot, cut list, steps): welded saddle: [US Letter](../fab/SJ-saddle_letter.pdf), [A4](../fab/SJ-saddle_a4.pdf); welded saddle, four bolts: [US Letter](../fab/SJ-saddle4_letter.pdf), [A4](../fab/SJ-saddle4_a4.pdf). The drilled straps are the template for the post: the post is drilled through them in place.

### Build: wood scabs

1. Cut two scabs 37 in (940 mm) long. Mark each post 4-3/8 in (111 mm) from the end that will meet the other, then every 3 in (76.2 mm), 4 marks on the center line.
2. Clamp one scab to the lower post with half its length standing above the post's end. Drill through scab and post at the marks with a 5/8 in (15.9 mm) bit, square to the face. Fit the second scab on the far side and drill it through the post's holes.
3. Bolt the scabs to the lower post. Stand the upper post between them with a 1 in (25.4 mm) gap between the two posts' ends, clamp, drill and bolt the same way.
4. Check: sight along the shore. The two posts are in one line within 1/4 in (6.3 mm) over the length of the scabs; if not, take it apart and drill again.

### Use

1. Set the height by where the joint is bolted: these joints do not slide. Cut the upper post, or place the joint, so the shore is 1 to 2 in (50.8 mm) short of the header.
2. Stand it on its sole (pad A of the site kit on firm ground; pad B or C on clay or soft ground, from [`soil.md`](../soil.md)), plumb both ways, and take up the last inch with a pair of the kit's wedges under the foot or over the head ([`site_kit.md`](../site_kit.md)), driven evenly.
3. Saddle only: put the keeper bolt through the upper post.
4. Toe-nail or cleat head and foot as for the lapped shore. Load: no more than the allowable in the table for its height.
5. To take it down: carry the load on something else first, knock the wedges out, then unbolt.

### Around the bolt rows

Every piece of these joints is in compression, and every bolt bears on wood that runs away from the nearest end of its piece, toward the load. A row of bolts can push a plug of wood out of an end only when it bears toward that end, as in a tension splice; here that cannot happen, so row and group tear-out do not apply. What applies is checked at each joint's largest allowable load (the 6 ft (1.83 m) shore): the distances against their minimums for a bolt bearing away from the end (4 diameters from the end* and 4 between bolts, 1.5 from the edge [CALTRANS-D12]), the post's section less the bolt hole, the side pieces less their holes, the scabs between the two bolt groups as short columns, and the straps' holes in bearing.

| joint | load | end distance (minimum) | between bolts (minimum) | edge (minimum) | post at a hole / allowable | side pieces at a hole / allowable | side pieces between the groups | steel around the holes |
|---|---|---|---|---|---|---|---|---|
| wood scabs | 5,109 lb (22.7 kN) | 4.38 in (111.1 mm) (2.50 in (63.5 mm)) | 3.00 in (76.2 mm) (2.50 in (63.5 mm)) | 1.75 in (44.4 mm) (0.94 in (23.8 mm)) | 519 / 1,160 psi (3.58 / 8.00 MPa) (0.45) | 605 / 1,160 psi (4.17 / 8.00 MPa) (0.52) | 9.75 in (247.6 mm) free, slenderness 6.5, the pair holds 11,838 lb (52.7 kN) | none |
| welded saddle | 5,128 lb (22.8 kN) | 4.38 in (111.1 mm) (2.50 in (63.5 mm)) | 3.00 in (76.2 mm) (2.50 in (63.5 mm)) | 1.75 in (44.4 mm) (0.94 in (23.8 mm)) | 521 / 1,160 psi (3.59 / 8.00 MPa) (0.45) | 4,435 / 21,600 psi (30.6 / 149 MPa) (0.21) | straps lie on the post | bearing holds 65,250 lb (290.2 kN) |
| welded saddle, four bolts | 6,491 lb (28.9 kN) | 4.38 in (111.1 mm) (2.50 in (63.5 mm)) | 4.00 in (101.6 mm) (2.50 in (63.5 mm)) | 1.75 in (44.4 mm) (0.94 in (23.8 mm)) | 659 / 1,160 psi (4.54 / 8.00 MPa) (0.57) | 5,614 / 21,600 psi (38.7 / 149 MPa) (0.26) | straps lie on the post | bearing holds 87,000 lb (387.0 kN) |

Method: hand. Wood wet (compression along the grain 1,160 psi (8.00 MPa) with no column factor, since the hole is within a few inches of the bolts that hold the post); steel at 0.6 Fy on the net section and 1.2 d t Fu a hole in bearing [AISC360]. The largest share used is 0.57: the bolts and the kinked column govern these joints, not the wood around the holes. Table: `results/tools/shore_joint_local.csv`.

### Check behind it, and what is not checked

The table is hand checks and a frame model, with solid checks of both kinds of joint below, and nothing has been load-tested. Not checked: the scabs splitting along the bolt row as wet lumber dries, creep of the bolted wood under a load left for months, the saddle on a rough or swollen post, and a shop copy of the sliding clamp (its grip cannot be rated without a test). Table: `results/tools/shore_joints.csv`.

### Solid check of the welded saddle

The saddle bolted to the lower post with its seat clear of the post's end, so every pound passes through the bolts; straps and seat welded, bolts tight in the straps and loose in the post's holes, bearing through contact; the upper post stands on the seat. Loaded to the joint's hand limit. Method: solid FE (case f21 of `analysis/03_solid_fea.py`), Southern Pine taken wet, grain along the post. Readings: the wood's bearing on the lower half of the worst hole (mean, and the peak at the hole's edge), the bolts' and plates' von Mises stress, and how far the saddle slips down the post.

| joint | mesh | hole over bolt | load | slip | stiffness, solid / hand | wood on the worst hole, mean (hand) | peak at the hole's edge | bolts (first yield in bending 45 ksi (310 MPa)) | straps | seat plate (hand strip) |
|---|---|---|---|---|---|---|---|---|---|---|
| welded saddle | 0.3 in (7.6 mm) | 0.125 in (3.2 mm) | 5,128 lb (22.8 kN) | 0.009 in (0.2 mm) | 0.69 | 730 psi (5.03 MPa) (781 psi (5.38 MPa)) | 3,869 psi (26.7 MPa) | 19.4 ksi (134 MPa) | 9.5 ksi (65.5 MPa) | 9.4 ksi (64.8 MPa) (31.9 ksi (220 MPa)) |
| welded saddle | 0.2 in (5.1 mm) | 0.125 in (3.2 mm) | 5,128 lb (22.8 kN) | 0.009 in (0.2 mm) | 0.68 | 676 psi (4.66 MPa) (781 psi (5.38 MPa)) | 4,697 psi (32.4 MPa) | 19.4 ksi (134 MPa) | 9.5 ksi (65.5 MPa) | 9.7 ksi (66.9 MPa) (31.9 ksi (220 MPa)) |
| welded saddle | 0.3 in (7.6 mm) | 0.062 in (1.6 mm) | 5,128 lb (22.8 kN) | 0.009 in (0.2 mm) | 0.75 | 838 psi (5.78 MPa) (781 psi (5.38 MPa)) | 3,729 psi (25.7 MPa) | 19.0 ksi (131 MPa) | 9.3 ksi (64.1 MPa) | 9.4 ksi (64.8 MPa) (31.9 ksi (220 MPa)) |
| welded saddle | 0.2 in (5.1 mm) | 0.062 in (1.6 mm) | 5,128 lb (22.8 kN) | 0.009 in (0.2 mm) | 0.74 | 790 psi (5.45 MPa) (781 psi (5.38 MPa)) | 3,805 psi (26.2 MPa) | 19.0 ksi (131 MPa) | 9.5 ksi (65.5 MPa) | 9.7 ksi (66.9 MPa) (31.9 ksi (220 MPa)) |
| welded saddle | 0.2 in (5.1 mm) | 0.031 in (0.8 mm) | 5,128 lb (22.8 kN) | 0.008 in (0.2 mm) | 0.80 | 934 psi (6.44 MPa) (781 psi (5.38 MPa)) | 3,291 psi (22.7 MPa) | 18.6 ksi (128 MPa) | 9.3 ksi (64.1 MPa) | 9.6 ksi (66.2 MPa) (31.9 ksi (220 MPa)) |
| welded saddle, four bolts | 0.25 in (6.3 mm) | 0.125 in (3.2 mm) | 6,491 lb (28.9 kN) | 0.010 in (0.3 mm) | 0.62 | 722 psi (4.98 MPa) (742 psi (5.12 MPa)) | 4,654 psi (32.1 MPa) | 21.7 ksi (150 MPa) | 9.2 ksi (63.4 MPa) | 10.3 ksi (71.0 MPa) (22.7 ksi (157 MPa)) |
| welded saddle, four bolts | 0.2 in (5.1 mm) | 0.125 in (3.2 mm) | 6,491 lb (28.9 kN) | 0.010 in (0.3 mm) | 0.61 | 709 psi (4.89 MPa) (742 psi (5.12 MPa)) | 4,938 psi (34.0 MPa) | 21.7 ksi (150 MPa) | 9.1 ksi (62.7 MPa) | 10.1 ksi (69.6 MPa) (22.7 ksi (157 MPa)) |
| welded saddle, four bolts | 0.3 in (7.6 mm) | 0.062 in (1.6 mm) | 6,491 lb (28.9 kN) | 0.009 in (0.2 mm) | 0.67 | 868 psi (5.98 MPa) (742 psi (5.12 MPa)) | 3,962 psi (27.3 MPa) | 21.3 ksi (147 MPa) | 9.0 ksi (62.1 MPa) | 8.0 ksi (55.2 MPa) (22.7 ksi (157 MPa)) |
| welded saddle, four bolts | 0.2 in (5.1 mm) | 0.062 in (1.6 mm) | 6,491 lb (28.9 kN) | 0.009 in (0.2 mm) | 0.66 | 870 psi (6.00 MPa) (742 psi (5.12 MPa)) | 4,109 psi (28.3 MPa) | 21.3 ksi (147 MPa) | 9.1 ksi (62.7 MPa) | 10.1 ksi (69.6 MPa) (22.7 ksi (157 MPa)) |
| welded saddle, four bolts | 0.2 in (5.1 mm) | 0.031 in (0.8 mm) | 6,491 lb (28.9 kN) | 0.009 in (0.2 mm) | 0.71 | 952 psi (6.56 MPa) (742 psi (5.12 MPa)) | 3,577 psi (24.7 MPa) | 20.9 ksi (144 MPa) | 8.9 ksi (61.4 MPa) | 10.1 ksi (69.6 MPa) (22.7 ksi (157 MPa)) |

At the hand limit nothing in the joint is near first yield: bolts at 22 ksi (152 MPa) or less, straps and seat at 10 ksi (68.9 MPa) or less. The wood's mean bearing on the worst hole is 0.87 to 0.97 of the hand figure (load over bolts, diameter and width) with standard holes, well under the dowel bearing strength of 6,160 psi (42.5 MPa) that the bolt values rest on; the peak at the hole's edge is a corner reading and grows with the mesh. The joint is 0.61 to 0.80 as stiff as the NDS slip modulus says. The seat plate reads a third of the hand strip formula: the formula is on the safe side. So the joint's limit stays the hand bolt value in the table above. Table: `results/tables/fea_shore_joint.csv`.

### Solid check of the wood scabs

The two posts end to end with a 1 in (25 mm) gap between their ends, so every pound passes from the upper post's bolts through the two scabs to the lower post's bolts. Scabs are 2x4 laid flat on two opposite faces, grain along the posts, drilled at bolt size and taken as tight on the bolts; the posts' holes are over the bolt by the slack and bear through contact. Loaded to the joint's hand limit. Method: solid FE (case f21, key scab), Southern Pine taken wet, the mesh refined around the holes. Readings as for the saddle, and the scabs' own bearing on their holes.

| mesh | hole over bolt | load | ends close up by | stiffness, solid / hand | posts on the worst hole, mean (hand) | peak at the hole's edge | scabs on the worst hole, mean (hand) | bolts (first yield in bending 45 ksi (310 MPa)) |
|---|---|---|---|---|---|---|---|---|
| 0.3 in (7.6 mm) | 0.125 in (3.2 mm) | 5,109 lb (22.7 kN) | 0.022 in (0.6 mm) | 0.66 | 543 psi (3.74 MPa) (584 psi (4.03 MPa)) | 3,381 psi (23.3 MPa) | 837 psi (5.77 MPa) (681 psi (4.70 MPa)) | 18.7 ksi (129 MPa) |
| 0.25 in (6.3 mm) | 0.125 in (3.2 mm) | 5,109 lb (22.7 kN) | 0.022 in (0.6 mm) | 0.66 | 524 psi (3.61 MPa) (584 psi (4.03 MPa)) | 3,800 psi (26.2 MPa) | 821 psi (5.66 MPa) (681 psi (4.70 MPa)) | 18.2 ksi (125 MPa) |
| 0.4 in (10.2 mm) | 0.062 in (1.6 mm) | 5,109 lb (22.7 kN) | 0.020 in (0.5 mm) | 0.70 | 589 psi (4.06 MPa) (584 psi (4.03 MPa)) | 3,393 psi (23.4 MPa) | 840 psi (5.79 MPa) (681 psi (4.70 MPa)) | 17.9 ksi (123 MPa) |
| 0.3 in (7.6 mm) | 0.062 in (1.6 mm) | 5,109 lb (22.7 kN) | 0.021 in (0.5 mm) | 0.70 | 620 psi (4.27 MPa) (584 psi (4.03 MPa)) | 3,376 psi (23.3 MPa) | 839 psi (5.78 MPa) (681 psi (4.70 MPa)) | 18.2 ksi (125 MPa) |
| 0.25 in (6.3 mm) | 0.062 in (1.6 mm) | 5,109 lb (22.7 kN) | 0.021 in (0.5 mm) | 0.70 | 656 psi (4.52 MPa) (584 psi (4.03 MPa)) | 3,420 psi (23.6 MPa) | 825 psi (5.69 MPa) (681 psi (4.70 MPa)) | 17.8 ksi (123 MPa) |
| 0.3 in (7.6 mm) | 0.031 in (0.8 mm) | 5,109 lb (22.7 kN) | 0.019 in (0.5 mm) | 0.74 | 591 psi (4.07 MPa) (584 psi (4.03 MPa)) | 2,921 psi (20.1 MPa) | 822 psi (5.67 MPa) (681 psi (4.70 MPa)) | 17.6 ksi (121 MPa) |

Settled on three meshes. The posts bear at 0.90 to 0.93 of the hand figure and the scabs at 1.21 to 1.23 (two 1-1/2 in (38.1 mm) scabs, 3 in (76.2 mm) in all against the post's 3-1/2 in (88.9 mm), so they carry the most per inch of bolt), all far under the 6,160 psi (42.5 MPa) the bolt values rest on. Bolts at 19 ksi (131 MPa) or less. The ends close up by 0.019 to 0.022 in (0.6 mm), twice the saddle's, and the joint is 0.66 to 0.74 as stiff as the slip modulus of two bolt groups in series. The scabs' limit stays the hand bolt value.

