# Cribs, the seat under a jack on a crib, and the bearing plate under a post

Calculated, not tested. Written by `analysis/tools/T04_cribs.py`; hand checks in `osj/tools/cribs.py`; tables `results/tools/crib_builds.csv` and `crib_checks.csv`. The crib pieces and their layout are defined in [`docs/site_kit.md`](../site_kit.md); sources in [`docs/bibliography.md`](../bibliography.md).

![crib](../../results/figs/T04_crib.png)

## Cut list and cost

| crib | 4x4 layers | height with the base | pieces to cut | to buy | lumber priced | load allowed, 2 deg out of level | side force that starts to move it | hand figure and solid ratio; second model |
|---|---|---|---|---|---|---|---|---|
| short crib | 4 | 15.5 in (394 mm) | 2 x 2x12 at 18 in; 8 x 4x4 at 18 in | 2x12: not priced; 2 x 4x4 8 ft at $10.78 [HD] | $21.56 | 15,000 lb (66.7 kN) | 0.29 of the load | 0.357 x 0.98 = 0.350 (solid model of this crib, lowest of 5 pushes); rigid pieces on crushing strips under the load allowed: 0.291, the lower, used |
| short crib | 8 | 29.5 in (749 mm) | 2 x 2x12 at 18 in; 16 x 4x4 at 18 in | 2x12: not priced; 4 x 4x4 8 ft at $10.78 [HD] | $43.12 | 12,591 lb (56.0 kN) | 0.13 of the load | 0.179 x 0.77 = 0.137 (solid model of this crib, lowest of 7 pushes); rigid pieces on crushing strips under the load allowed: 0.128, the lower, used |
| long crib | 8 and a solid top layer | 33 in (838 mm) | 2 x 2x12 at 24 in; 16 x 4x4 at 24 in; 3 x 4x4 at 24 in | 2x12: not priced; 7 x 4x4 8 ft at $10.78 [HD] | $75.46 | 14,528 lb (64.6 kN) | 0.18 of the load | 0.254 x 0.70 = 0.178 (solid model of this crib, tipping onset (windward crossings unload; a lower bound), lowest of 5 pushes); rigid pieces on crushing strips under the load allowed: 0.202 |
| long crib | 12 and a solid top layer | 47 in (1194 mm) | 2 x 2x12 at 24 in; 24 x 4x4 at 24 in; 3 x 4x4 at 24 in | 2x12: not priced; 9 x 4x4 8 ft at $10.78 [HD] | $97.02 | 13,251 lb (58.9 kN) | 0.13 of the load | 0.176 x 0.74 = 0.130 (solid model of this crib, tipping onset (windward crossings unload; a lower bound), lowest of 10 pushes); rigid pieces on crushing strips under the load allowed: 0.142 |

- Lumber: pressure-treated Southern Pine No.2, ground contact, from The Home Depot (Houston stores) [HD] or a lumber yard in [`docs/supplies.md`](../supplies.md). The 2x12 base boards are not priced: no listing price was read for them.
- Lengths in the cut column are in inches: 18 in (457 mm) for the short crib, 24 in (610 mm) for the long one.
- **Load allowed** is the load at which the hardest of the four base crossings reaches the wet bearing value across the grain, with the crib 2 deg out of level and a side load of 2 % of the load. Level and with no side load it is the capacity in the site kit.
- **Side force that tips it** is taken about the edge of the base crossings; a layer slides at 0.4* of the load (assumed friction, wood on wood), so every crib taller than about 4 layers tips before it slides.

## The two plates

| plate | size | cut from | weight | steel at the yard's rate | where it goes |
|---|---|---|---|---|---|
| crib seat | 6 x 6 x 0.375 in (152 x 152 x 9.5 mm) | 0.375 x 6 in A36 flat bar, 6 in (152 mm) long | 3.8 lb (1.7 kg) | $5.63 | under any jack that stands on a crib, on a solid top layer of 4x4s |
| post bearing plate | 3.5 x 7.5 x 0.375 in (89 x 190 x 9.5 mm) | 0.375 x 4 in A36 flat bar, 7.5 in (190 mm) long | 2.8 lb (1.3 kg) | $4.10 | between the end of a 4x4 post and the side grain of a header or sole; long way along the header |

Flat bar from Steel Supply, L.P., Houston, cut to length at the counter; priced by weight at $1.47/lb [SSLP]. Knock the sharp corners off with a grinder; no holes, no welding.

## Build

1. Cut the pieces square to the lengths in the table. Mark each crib piece 4 in (102 mm) from both ends.
2. Level the ground and lay the two base boards side by side.
3. First layer: two pieces across the base boards' grain, their outer faces on the 4 in (102 mm) marks of the layer to come.
4. Every layer above at right angles to the one below, each piece on the marks, so every piece runs 4 in (102 mm) past the pieces it crosses [CRIB].
5. Sight down each corner as it goes up: the four stacks of crossings must stand plumb, one directly over the other.
6. Under a jack: finish with a solid layer (pieces side by side) wherever the two top pieces are more than 5 in (127 mm) apart, which is always the case on the long crib, and put the seat plate on it, centered. On the short crib the seat spans the two top pieces and bears 1-1/2 in (38 mm) on each.

## Use

1. A crib stands beside the jack and follows the beam up, so the beam can be let down onto it at any time. Add a layer for every 3-1/2 in (89 mm) of lift.
2. Height: no more than 3 times the usable width (the site kit's table). Check it with a level; rebuild a crib that is more than 2 deg out (about 3/8 in over 12 in, 10 mm over 305 mm).
3. Load it through wood or the seat plate on the crossings, never between them.
4. Nothing pushes on a crib sideways: jacks stand plumb, and nobody pries against it. The table's side force is where a crib under load starts to rock or slide: the hand figure times the solid model's ratio (checks below).
5. Pre-load a new crib (let the beam down on it and lift off again) before trusting its height: gaps between rough pieces close.
6. A 4x4 post that stands on, or under, the side grain of a header or sole gets a post bearing plate at that end when it carries more than the bare-post figure below.
7. On soft or wet clay the ground under the base boards holds less than the crib: read the crib-base row on [`soil.md`](../soil.md) for the soil at hand and load the crib no higher. To carry more, scrape down to firm undisturbed soil and set the crib on pad C of the site kit ([`site_kit.md`](../site_kit.md)) or on a wider base of crossed 2x12s; after rain check that the base has not sunk or tilted before lifting again.

## Checks behind it

| check | case | hand | solid model | solid / hand | note |
|---|---|---|---|---|---|
| hardest crossing, share of the load | long crib, 8 layers | 0.319 | 0.308 | 0.97 | mesh 1 in |
| hardest crossing, share of the load | long crib, 12 layers | 0.350 | 0.338 | 0.97 | mesh 1 in |
| hardest crossing, share of the load | short crib, 4 layers | 0.309 | 0.285 | 0.92 | mesh 0.5 in |
| hardest crossing, share of the load | short crib, 8 layers | 0.368 | 0.340 | 0.92 | mesh 1 in |
| hardest crossing, share of the load | short crib, 12 layers | 0.427 | 0.398 | 0.93 | mesh 0.7 in |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces | 0.254 | 0.249 | 0.98 | hand: tips. Knee of the push curve at 0.31 in of travel; pushed 1 in, side share 0.255 at the end |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in of 1 in, still stiff (side share 0.173): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.25 in of 1 in, still stiff (side share 0.146): no reading |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces | 0.357 | 0.389 | 1.09 | hand: tips. Knee of the push curve at 0.17 in of travel; pushed 1 in, side share 0.366 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces | 0.179 | 0.151 | 0.84 | hand: tips. Knee of the push curve at 0.18 in of travel; pushed 3 in, side share 0.283 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces | 0.119 | 0.091 | 0.77 | hand: tips. Knee of the push curve at 0.34 in of travel; pushed 3 in, side share 0.163 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.16 in of 1 in, still stiff (side share 0.194): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.254 | 0.252 | 0.99 | hand: tips. Knee of the push curve at 0.31 in of travel; pushed 0.4718 in, side share 0.254 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, load 14,528 lb | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.34 in of 1 in, still stiff (side share 0.178): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.14 in of 1 in, still stiff (side share 0.190): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 15 lb/in | 0.254 | 0.251 | 0.99 | hand: tips. Knee of the push curve at 0.31 in of travel; pushed 1 in, side share 0.263 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.20 in of 1 in, still stiff (side share 0.224): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.254 | 0.282 | 1.11 | hand: tips. Knee of the push curve at 0.31 in of travel; pushed 1 in, side share 0.371 at the end |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 0.5 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in of 1 in, still stiff (side share 0.173): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, with the pieces' own weight | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in of 1 in, still stiff (side share 0.175): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed across the base pieces | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.27 in of 1 in, still stiff (side share 0.186): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 15 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.20 in of 1 in, still stiff (side share 0.167): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 50 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.20 in of 1 in, still stiff (side share 0.174): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed across the base pieces, springs 50 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.24 in of 1 in, still stiff (side share 0.192): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 150 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 1.00 in of 1 in, still stiff (side share 0.342): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, finer crossings | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in of 0.8 in, still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.176 | 0.140 | 0.80 | hand: tips. Knee of the push curve at 0.24 in of travel; pushed 1 in, side share 0.160 at the end |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.24 in of 1 in, still stiff (side share 0.143): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.36 in of 1 in, still stiff (side share 0.130): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 1.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in of 1 in, still stiff (side share 0.146): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, load 3,040 lb | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.13 in of 1 in, still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in of 1 in, still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in of 1 in, still stiff (side share 0.155): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in of 1 in, still stiff (side share 0.152): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.24 in of 1 in, still stiff (side share 0.145): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.176 | 0.177 | 1.01 | hand: tips. Knee of the push curve at 0.34 in of travel; pushed 1 in, side share 0.218 at the end |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, springs 50 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in of 1 in, still stiff (side share 0.166): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 1.00 in of 1 in, still stiff (side share 0.328): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, springs 150 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 1.00 in of 1 in, still stiff (side share 0.327): no reading |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.357 | 0.387 | 1.08 | hand: tips. Knee of the push curve at 0.14 in of travel; pushed 0.1766 in, side share 0.390 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight | 0.357 | 0.388 | 1.09 | hand: tips. Knee of the push curve at 0.14 in of travel; pushed 0.1766 in, side share 0.390 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, wood crushing at 632 psi, load 15,000 lb | 0.357 | 0.286 | 0.80 | hand: tips. Knee of the push curve at 0.28 in of travel; pushed 0.7966 in, side share 0.289 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, load 15,000 lb | 0.357 | 0.367 | 1.03 | hand: tips. Knee of the push curve at 0.32 in of travel; pushed 1 in, side share 0.348 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed across the base pieces, with the pieces' own weight | 0.357 | 0.350 | 0.98 | hand: tips. Knee of the push curve at 0.14 in of travel; pushed 1 in, side share 0.363 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.179 | 0.152 | 0.85 | hand: tips. Knee of the push curve at 0.19 in of travel; pushed 1 in, side share 0.183 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.179 | 0.151 | 0.84 | hand: tips. Knee of the push curve at 0.18 in of travel; pushed 0.2373 in, side share 0.155 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.179 | 0.152 | 0.85 | hand: tips. Knee of the push curve at 0.18 in of travel; pushed 1 in, side share 0.187 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, wood crushing at 632 psi, load 12,591 lb | 0.179 | not reached | not reached | hand: tips. The push stopped at 0.34 in of 1 in, still stiff (side share 0.138): no reading |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, load 12,591 lb | 0.179 | 0.146 | 0.82 | hand: tips. Knee of the push curve at 0.42 in of travel; pushed 1 in, side share 0.159 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.179 | 0.139 | 0.78 | hand: tips. Knee of the push curve at 0.16 in of travel; pushed 1 in, side share 0.182 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed across the base pieces | 0.179 | 0.137 | 0.77 | hand: tips. Knee of the push curve at 0.16 in of travel; pushed 1 in, side share 0.180 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.179 | 0.163 | 0.91 | hand: tips. Knee of the push curve at 0.24 in of travel; pushed 0.4366 in, side share 0.179 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.179 | 0.179 | 1.00 | hand: tips. Knee of the push curve at 0.24 in of travel; pushed 0.3366 in, side share 0.195 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, dynamic solve | 0.119 | not reached | not reached | hand: tips. The push stopped at 0.00 in of 0.8 in, still stiff (side share 0.518): no reading |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.119 | 0.092 | 0.77 | hand: tips. Knee of the push curve at 0.36 in of travel; pushed 1 in, side share 0.101 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.119 | 0.090 | 0.76 | hand: tips. Knee of the push curve at 0.34 in of travel; pushed 1 in, side share 0.100 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.119 | 0.093 | 0.78 | hand: tips. Knee of the push curve at 0.36 in of travel; pushed 1 in, side share 0.106 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.119 | 0.095 | 0.80 | hand: tips. Knee of the push curve at 0.48 in of travel; pushed 0.5566 in, side share 0.097 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed across the base pieces | 0.119 | 0.093 | 0.78 | hand: tips. Knee of the push curve at 0.48 in of travel; pushed 1 in, side share 0.102 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.119 | 0.102 | 0.86 | hand: tips. Knee of the push curve at 0.50 in of travel; pushed 1 in, side share 0.116 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.119 | not reached | not reached | hand: tips. The push stopped at 1.00 in of 1 in, still stiff (side share 0.155): no reading |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.119 | not reached | not reached | hand: tips. The push stopped at 1.00 in of 1 in, still stiff (side share 0.258): no reading |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces | 0.198 | 0.249 | 1.26 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces | 0.163 | 0.173 | 1.06 | solid: where the push stopped (0.22 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces | 0.138 | 0.146 | 1.06 | solid: where the push stopped (0.25 in) |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces | 0.232 | 0.389 | 1.68 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces | 0.116 | 0.151 | 1.30 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces | 0.077 | 0.091 | 1.18 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.198 | 0.194 | 0.98 | solid: where the push stopped (0.16 in) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.198 | 0.252 | 1.27 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, load 14,528 lb | 0.198 | 0.178 | 0.90 | solid: where the push stopped (0.34 in) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.198 | 0.190 | 0.96 | solid: where the push stopped (0.14 in) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 15 lb/in | 0.198 | 0.251 | 1.27 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.198 | 0.224 | 1.13 | solid: where the push stopped (0.20 in) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.198 | 0.282 | 1.42 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 0.5 lb/in | 0.163 | 0.173 | 1.06 | solid: where the push stopped (0.22 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, with the pieces' own weight | 0.163 | 0.175 | 1.07 | solid: where the push stopped (0.22 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed across the base pieces | 0.163 | 0.186 | 1.14 | solid: where the push stopped (0.27 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 15 lb/in | 0.163 | 0.167 | 1.02 | solid: where the push stopped (0.20 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 50 lb/in | 0.163 | 0.174 | 1.07 | solid: where the push stopped (0.20 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed across the base pieces, springs 50 lb/in | 0.163 | 0.192 | 1.18 | solid: where the push stopped (0.24 in) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 150 lb/in | 0.163 | 0.342 | 2.10 | solid: where the push stopped (1.00 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, finer crossings | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.26 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.138 | 0.140 | 1.01 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.138 | 0.143 | 1.04 | solid: where the push stopped (0.24 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.138 | 0.130 | 0.94 | solid: where the push stopped (0.36 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 1.5 lb/in | 0.138 | 0.146 | 1.06 | solid: where the push stopped (0.26 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, load 3,040 lb | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.13 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.26 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.138 | 0.155 | 1.12 | solid: where the push stopped (0.28 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces | 0.138 | 0.152 | 1.10 | solid: where the push stopped (0.28 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.138 | 0.145 | 1.05 | solid: where the push stopped (0.24 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.138 | 0.177 | 1.28 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, springs 50 lb/in | 0.138 | 0.166 | 1.20 | solid: where the push stopped (0.28 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.138 | 0.328 | 2.38 | solid: where the push stopped (1.00 in) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, springs 150 lb/in | 0.138 | 0.327 | 2.37 | solid: where the push stopped (1.00 in) |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.232 | 0.387 | 1.67 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight | 0.232 | 0.388 | 1.67 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, wood crushing at 632 psi, load 15,000 lb | 0.232 | 0.286 | 1.23 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, load 15,000 lb | 0.232 | 0.367 | 1.58 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed across the base pieces, with the pieces' own weight | 0.232 | 0.350 | 1.51 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.116 | 0.152 | 1.31 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.116 | 0.151 | 1.30 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.116 | 0.152 | 1.31 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, wood crushing at 632 psi, load 12,591 lb | 0.116 | 0.138 | 1.19 | solid: where the push stopped (0.34 in) |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, load 12,591 lb | 0.116 | 0.146 | 1.26 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.116 | 0.139 | 1.20 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed across the base pieces | 0.116 | 0.137 | 1.18 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.116 | 0.163 | 1.41 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.116 | 0.179 | 1.54 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.077 | 0.092 | 1.20 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.077 | 0.090 | 1.17 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.077 | 0.093 | 1.21 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.077 | 0.095 | 1.23 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed across the base pieces | 0.077 | 0.093 | 1.21 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.077 | 0.102 | 1.32 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.077 | 0.155 | 2.01 | solid: where the push stopped (1.00 in) |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.077 | 0.258 | 3.35 | solid: where the push stopped (1.00 in) |

Solid model: every piece its own body resting on the next through contact, so a crossing can lift (case f17, [`docs/solid_cases.md`](../solid_cases.md)). On the crossing loads the hand check is on the safe side. On the side force it is not, for the taller cribs: pushed sideways at the seat, the solid crib stops being stiff (the knee: slope under 10% of the starting slope) below the hand figure, because the crossings on the far side unload one after another before the whole crib tips, and because the load has moved sideways with the seat by then. The side force in the build table is the hand figure (tipping about the crossings' outer edge, or sliding at friction 0.4*, whichever is less) times the ratio here, capped at 1; a crib with no reading of its own takes the ratio of the short crib with the same layers, which is the more slender. After the knee the model's force creeps up again as the push goes on. That is not counted: the wood in the push model is elastic, so piece edges never crush, and each loose piece is held by a soft spring (5 lb/in) so the solver can start. The long cribs' pushes that stop early stop where the windward crossings unload: the side force times the height reaches the load times the crossings' distance from the middle (6.25 in (159 mm) on the long crib, against 8 in (203 mm) to their outer edge for tipping). Across the long-crib pushes that stopped early (standard springs) the stop is 0.90 to 1.14 of that figure. At that point the stack changes from resting on four crossings to rocking on two, all at once, and the static solve cannot follow it; the crib has not tipped. The pushes that got past it (the 8-layer crib) went on to near the hand tipping figure. The rows of that check are in the table above. **A push that stopped there is read as the crib's tipping onset**: the side force at which the windward crossings unload, a lower bound on what the crib holds sideways, and the build table rates each crib on the lowest such reading or knee among its pushes (springs at 5 lb/in or softer). Past that point the crib can still carry more until it tips or slides; that margin is not counted.

### Past the tipping onset: the crib as rigid pieces on bearing strips

A second method (`cribs.block_push`, script `T14_crib_blocks.py`): every piece is a rigid body in the plane of the push, every crossing a strip of springs that only push, with friction 0.4* and the pieces' true rotations, so the load's lean is in the answer. It has a few dozen unknowns and runs through the unloading of the windward crossings to its peak, which the solid pushes of the long cribs do not. Pushed at the top as in the solid model, under the solid pushes' load and under the load the build table allows. Method level: a model, not a solid; its strips are as stiff as a 4x4 squeezed across its grain, and its crushing strips go flat at the mean crushing stress of wet lumber (632 psi (4.36 MPa); a mean for judging margin, never an allowable) with a slope of 2% of the elastic one after that*.

| crib | strips | load | windward crossings unload at (side force / load) | hand figure for that | peak (side force / load) | at travel | gain past the onset | hand tipping figure | solid push (case f17): knee, or where it stopped | rated side force / load | rated / this peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| short crib, 4 layers | elastic | 6,080 lb (27.0 kN) | 0.293 at 0.054 in (1.37 mm) | 0.232 | 0.311 | 0.229 in (5.82 mm) | +6% | 0.357 | 0.389 (knee) | 0.29 | 0.94 |
| short crib, 4 layers | crushing | 6,080 lb (27.0 kN) | 0.293 at 0.054 in (1.37 mm) | 0.232 | 0.311 | 0.229 in (5.82 mm) | +6% | 0.357 | 0.389 (knee) | 0.29 | 0.94 |
| short crib, 4 layers | crushing, at the load allowed | 15,000 lb (66.7 kN) | 0.291 at 0.185 in (4.70 mm) | 0.232 | 0.291 | 0.185 in (4.70 mm) | +0% | 0.357 | 0.389 (knee) | 0.29 | 1.00 |
| short crib, 8 layers | elastic | 6,080 lb (27.0 kN) | 0.132 at 0.122 in (3.10 mm) | 0.116 | 0.146 | 0.445 in (11.30 mm) | +11% | 0.179 | 0.151 (knee) | 0.13 | 0.88 |
| short crib, 8 layers | crushing | 6,080 lb (27.0 kN) | 0.132 at 0.122 in (3.10 mm) | 0.116 | 0.146 | 0.445 in (11.30 mm) | +11% | 0.179 | 0.151 (knee) | 0.13 | 0.88 |
| short crib, 8 layers | crushing, at the load allowed | 12,591 lb (56.0 kN) | 0.127 at 0.256 in (6.50 mm) | 0.116 | 0.128 | 0.331 in (8.41 mm) | +1% | 0.179 | 0.151 (knee) | 0.13 | 1.00 |
| short crib, 12 layers | elastic | 6,080 lb (27.0 kN) | 0.083 at 0.237 in (6.02 mm) | 0.077 | 0.090 (still rising at the end of the push) | 0.550 in (13.97 mm) | +9% | 0.119 | 0.091 (knee) | - | - |
| short crib, 12 layers | crushing | 6,080 lb (27.0 kN) | 0.083 at 0.237 in (6.02 mm) | 0.077 | 0.090 (still rising at the end of the push) | 0.550 in (13.97 mm) | +9% | 0.119 | 0.091 (knee) | - | - |
| short crib, 12 layers | crushing, at the load allowed | 10,849 lb (48.3 kN) | 0.078 at 0.425 in (10.79 mm) | 0.077 | 0.079 | 0.594 in (15.09 mm) | +1% | 0.119 | 0.091 (knee) | - | - |
| long crib, 8 layers | elastic | 6,080 lb (27.0 kN) | 0.218 at 0.098 in (2.49 mm) | 0.198 | 0.228 | 0.362 in (9.19 mm) | +4% | 0.254 | 0.249 (knee) | 0.18 | 0.78 |
| long crib, 8 layers | crushing | 6,080 lb (27.0 kN) | 0.218 at 0.098 in (2.49 mm) | 0.198 | 0.228 | 0.362 in (9.19 mm) | +4% | 0.254 | 0.249 (knee) | 0.18 | 0.78 |
| long crib, 8 layers | crushing, at the load allowed | 14,528 lb (64.6 kN) | 0.202 at 0.614 in (15.60 mm) | 0.198 | 0.202 | 0.564 in (14.33 mm) | +0% | 0.254 | 0.249 (knee) | 0.18 | 0.88 |
| long crib, 10 layers | elastic | 6,080 lb (27.0 kN) | 0.175 at 0.120 in (3.05 mm) | 0.162 | 0.184 | 0.484 in (12.29 mm) | +5% | 0.208 | 0.173 (stopped) | - | - |
| long crib, 10 layers | crushing | 6,080 lb (27.0 kN) | 0.175 at 0.120 in (3.05 mm) | 0.162 | 0.184 | 0.484 in (12.29 mm) | +5% | 0.208 | 0.173 (stopped) | - | - |
| long crib, 10 layers | crushing, at the load allowed | 13,860 lb (61.7 kN) | 0.169 at 0.323 in (8.20 mm) | 0.162 | 0.169 | 0.375 in (9.52 mm) | +0% | 0.208 | 0.173 (stopped) | - | - |
| long crib, 12 layers | elastic | 6,080 lb (27.0 kN) | 0.146 at 0.153 in (3.89 mm) | 0.137 | 0.154 | 0.565 in (14.35 mm) | +6% | 0.176 | 0.146 (stopped) | 0.13 | 0.84 |
| long crib, 12 layers | crushing | 6,080 lb (27.0 kN) | 0.146 at 0.153 in (3.89 mm) | 0.137 | 0.154 | 0.565 in (14.35 mm) | +6% | 0.176 | 0.146 (stopped) | 0.13 | 0.84 |
| long crib, 12 layers | crushing, at the load allowed | 13,251 lb (58.9 kN) | 0.141 at 0.345 in (8.76 mm) | 0.137 | 0.142 | 0.464 in (11.79 mm) | +0% | 0.176 | 0.146 (stopped) | 0.13 | 0.92 |

The unloading here is the windward strip of the base losing all of its load, which comes a little after the hand figure (the load's line reaching the middle of the leeward crossings). Past it the long cribs gain 4% to 6% with crushing strips (4% to 6% with elastic ones) before the lean of the load takes the side force down again: the stack rocks on its leeward crossings, and the load's line cannot move far toward their outer edge before they crush or the stack has leaned. So the tipping onset the long cribs are rated on is close to the most they hold sideways, not a distant lower bound, and nothing is added to the rating for what lies past it. For the short cribs this model's peak is below the solid pushes' knee: the solid model's wood is elastic, so its edges carry whatever the tipping asks of them, and it was pushed under 6,080 lb, less than half of what the build table allows. Under the load allowed the leeward crossings are near their crushing stress as soon as the windward ones unload, and the load's line cannot move out toward their edge. A hand figure agrees with this model: tipping about the middle of the strip the load needs at the crushing stress (load / (crushing stress x bearing length) wide, at the base and at the first crossings) gives 0.34 for the 4-layer short crib under 6,080 lb and 0.31 under its allowed load, before the lean of the load is taken off. **The build table's side force is the lower of the solid reading and this model's peak with crushing strips under the load allowed.**

Bearing across the grain, from the solid model with the wood crushing (case f15):

| bearing | allowable by hand | load at which the load-squeeze curve bends | ratio | plate first yields at |
|---|---|---|---|---|
| one crossing of two 4x4s, wet | 4,637 lb (20.6 kN) | 8,120 lb (36.1 kN) | 1.75 | - |
| 4x4 post on the side grain of a 4x6, wet | 5,134 lb (22.8 kN) | 10,370 lb (46.1 kN) | 2.02 | - |
| the same with the post bearing plate | 9,937 lb (44.2 kN) | 18,490 lb (82.2 kN) | 1.86 | 18,460 lb (82.1 kN) |
| jack base (4 x 4 in) on a solid layer of 4x4s, wet | 6,057 lb (26.9 kN) | 15,180 lb (67.5 kN) | 2.51 | - |
| the same on the crib seat | 13,628 lb (60.6 kN) | 30,340 lb (135.0 kN) | 2.23 | 36,260 lb (161.3 kN) |

The allowable is the wet design value across the grain times the bearing area; the wood starts to crush at about twice that. The plates raise the allowable by spreading the load over more wood, and stay below first yield well past it.

## Sources

[CRIB] crib layout and height rule; [HD] lumber prices; [SSLP] flat bar price; friction of wood on wood 0.4* is assumed. All in [`docs/bibliography.md`](../bibliography.md).

