# Permanent piers: block, pad, cap and shims

Written by `analysis/tools/T09_piers.py`. Formulas: `osj/tools/piers.py`. Calculated, not tested.

What goes back under the beam when the jacks come out. The pier is dry-stacked 8 x 8 x 16 concrete block on a cast concrete pad, with a solid cap, plates to fill the gap and a pair of shims. Its limits here are those of the federal installation standard for manufactured homes [HUD-3285] (Texas has the same pier in 10 TAC 80.23 [TX-TAC-80.23]). That standard is not written for a site-built house: a permanent foundation repair is the building department's and an engineer's call, and this page is the arithmetic to bring to them.

## The pier

- **Single stack**, blocks with their cells vertical and their long side across the beam, less than 36 in (914 mm) high: 8,000 lb (35.6 kN).
- **Double stack**, two blocks a course, each course turned across the one below, for 36 to 67 in (1702 mm): 16,000 lb (71.2 kN).
- Mortar is not required by the standard. A solid cap spreads the load over the hollow blocks.
- The worked house's pier carries 5,980 lb (26.6 kN) in service with live load ([`mcilhenny.md`](../mcilhenny.md)): 0.75 of a single stack.

## The pad, by soil

A square pad of plain cast concrete, sized so the soil stays at its allowable ([`soil.md`](../soil.md)) and thick enough that the concrete beyond the block does not crack in bending (tension kept to 0.6 x 5 sqrt(f'c) with f'c = 2,500 psi under 1.6 times the load, counting 2 in less than the pad's thickness because it is cast against soil [ACI318-PLAIN]). Bags are 80 lb bags of concrete mix at 0.6 cu ft a bag [QUIKRETE-1101].

| soil | allowable | 4,000 lb (17.8 kN) | 5,980 lb (26.6 kN) | 8,000 lb (35.6 kN) |
|---|---|---|---|---|
| sand or gravelly soil (code value) | 2,000 psf (96 kPa) | 20 in square x 6 in (508 x 152 mm), 3 bags | 24 in square x 8 in (610 x 203 mm), 5 bags | 24 in square x 8 in (610 x 203 mm), 5 bags |
| clay or silt (code value) | 1,500 psf (72 kPa) | 20 in square x 6 in (508 x 152 mm), 3 bags | 24 in square x 8 in (610 x 203 mm), 5 bags | 30 in square x 8 in (762 x 203 mm), 7 bags |
| Houston upland clay, typical | 2,409 psf (115 kPa) | 16 in square x 6 in (406 x 152 mm), 2 bags | 20 in square x 8 in (508 x 203 mm), 4 bags | 24 in square x 8 in (610 x 203 mm), 5 bags |
| Houston upland clay, worst | 1,086 psf (52 kPa) | 24 in square x 6 in (610 x 152 mm), 4 bags | 30 in square x 8 in (762 x 203 mm), 7 bags | 36 in square x 10 in (914 x 254 mm), 13 bags |
| Houston bayou or gully edge | 666 psf (32 kPa) | 30 in square x 8 in (762 x 203 mm), 7 bags | 36 in square x 8 in (914 x 203 mm), 10 bags | 42 in square x 10 in (1067 x 254 mm), 18 bags |

The kit's wood pads ([`site_kit.md`](../site_kit.md)) are for lifting, not for leaving: treated wood in the ground lasts years, not the life of the house.

## The stack, by height

Height from the top of the pad to the underside of the beam, for 5,980 lb (26.6 kN). Fill pieces are those the standard allows: 4 in and 2 in solid block, hardwood or treated plates no thicker than 2 in nominal, then one pair of shims (nominal 4 x 6 x 1 wedges, driven from both sides) taking up no more than 1 in (25 mm).

| height | stack | blocks | caps | fill between cap and beam | shims take up | limit | load / limit | blocks and caps |
|---|---|---|---|---|---|---|---|---|
| 12 in (305 mm) | single | 1 | 1 | none | 0.750 in (19 mm) | 8,000 lb (35.6 kN) | 0.75 | $4.54 |
| 16 in (406 mm) | single | 1 | 1 | 1 x 4 in solid block; 1 x 1x hardwood or treated plate | 0.375 in (10 mm) | 8,000 lb (35.6 kN) | 0.75 | $4.54 |
| 20 in (508 mm) | single | 2 | 1 | 1 x 1x hardwood or treated plate | 0.375 in (10 mm) | 8,000 lb (35.6 kN) | 0.75 | $6.90 |
| 24 in (610 mm) | single | 2 | 1 | 1 x 4 in solid block; 1 x 1x hardwood or treated plate | 0.750 in (19 mm) | 8,000 lb (35.6 kN) | 0.75 | $6.90 |
| 30 in (762 mm) | single | 3 | 1 | 1 x 2 in solid cap block; 1 x 2x hardwood or treated plate | 0.375 in (10 mm) | 8,000 lb (35.6 kN) | 0.75 | $9.26 |
| 35 in (889 mm) | single | 4 | 1 | none | 0.875 in (22 mm) | 8,000 lb (35.6 kN) | 0.75 | $11.62 |
| 40 in (1016 mm) | double | 8 | 2 | 1 x 4 in solid block; 1 x 2x hardwood or treated plate | 0.750 in (19 mm) | 16,000 lb (71.2 kN) | 0.37 | $23.24 |
| 48 in (1219 mm) | double | 10 | 2 | 1 x 4 in solid block; 1 x 2 in solid cap block | 1.000 in (25 mm) | 16,000 lb (71.2 kN) | 0.37 | $27.96 |

Block prices: 8 x 8 x 16 block $2.36, 4 x 8 x 16 solid block $2.18 [HD-CMU]. Concrete mix, plates and shims not priced.

![pier](../../results/figs/T09_pier.png)

## Cut list: one pier 24 in high on the worst Houston clay

| # | piece | size | count | where bought |
|---|---|---|---|---|
| 1 | pad | cast concrete 30 in (762 mm) square x 8 in (203 mm), formed 8 in (203 mm) deep | 7 bags of 80 lb concrete mix | Home Depot or a masonry yard (price not read) |
| 2 | block | 8 x 8 x 16 concrete block (ASTM C90) | 2 | Home Depot [HD-CMU] |
| 3 | cap | 4 x 8 x 16 solid concrete block | 1 | Home Depot [HD-CMU] |
| 4 | fill | 4 in solid block | 1 | Home Depot or a lumber yard |
| 5 | fill | 1x hardwood or treated plate, 8 x 16 in | 1 | Home Depot or a lumber yard |
| 6 | shims | hardwood or treated wedges, nominal 4 x 6 x 1 | 2 | lumber yard, or cut from a treated 2x4 |

## Build steps

1. With the beam on jacks ([`lift_plan.md`](lift_plan.md)), dig to firm undisturbed soil at the pier's place, at least the pad's size, bottom level. Do not set a pad on fill or on roots.
2. Form and cast the pad (30 in (762 mm) square x 8 in (203 mm) on the worst Houston clay; the table above for other soils), top level and troweled flat. Keep it damp and let it cure 7 days before loading it (the mix reaches the strength taken here at 7 days [QUIKRETE-1101]).
3. Stack the blocks dry, cells up, long side across the beam, each bearing fully on the one below. No block that rocks: rub its bed or change it.
4. Set the solid cap, then the fill pieces, largest at the bottom.
5. Drive the pair of shims in from both sides until tight under the beam, keeping them within the cap's edges and no more than 1 in high together.
6. Let the jacks down a quarter turn at a time until the pier carries the beam; check the shims are still tight, then take the jacks out.

## Use steps (looking after it)

1. After the first wet season and the first dry one, check each pier: shims tight, blocks not cracked or leaning, pad not tilted. Clay near here moves with water ([`soil.md`](../soil.md)).
2. Re-shim with the beam on a jack, never by driving wedges against a loaded pier.
3. Keep roof water and plumbing leaks away from the pads.

## Leaving a screw jack in place

- A jack of this repo left under a beam is a steel post with a thread in it. Its rating does not change with time (first yield; [`decision_table.md`](../decision_table.md)), but the things around it do.
- It must stand on a concrete pad sized as above, not on the wood kit pad, and be painted or galvanized against rust in a crawlspace.
- Lock the screw: a jam nut run down hard, or the nut tack-welded to the screw once the height is final.
- A jack that stands free relies on the load to stay put ([`step_load.md`](../step_load.md)); fix its head to the beam and its base to the pad if it stays.
- Many building departments require adjustable steel columns to be listed products with the adjustment disabled*: ask before leaving a shop-built jack as a permanent support.

## Checks

- Pad area: the soil pressure at the load is at or under the allowable in every row (largest 1.00 of it).
- Pad thickness: the thickness needed is 5.0 to 8.5 in across the table; every pad is the next stock form depth up.
- Stack: heights of 12 to 48 in fill to within the 1 in the shims may take (8 of 8 heights).

## Limits

- The block limits are a standard for manufactured homes, used as a rule of thumb for a house. Block prices are a national listing, not a Houston shelf price.
- No sideways load on the pier (wind on a house standing on dry-stacked piers is carried elsewhere), no frost depth (none in Houston), no flood scour.
- Old piers left in place are not checked here: their pads are usually the unknown ([`soil.md`](../soil.md), piers on soft ground).
