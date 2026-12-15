# Pads, packers and cribs

The wood that goes with a jack on site, with one size for each piece and the check behind it. Other pages refer to these pieces by name. Sizes are defined in `osj/kit.py`; this page is written by `analysis/19_site_kit.py`.

![pieces](../results/figs/KIT_pieces.png)

## Lumber

Ground-contact pressure-treated Southern Yellow Pine, No.2 or better, as sold over the counter at Home Depot and lumber yards in Houston [HD-PT]. Read the end tag: it must say Ground Contact. Use hot-dip galvanized or coated deck screws in it.

| nominal | actual |
|---|---|
| 2x4 | 1-1/2 in (38 mm) x 3-1/2 in (89 mm) |
| 2x6 | 1-1/2 in (38 mm) x 5-1/2 in (140 mm) |
| 2x8 | 1-1/2 in (38 mm) x 7-1/4 in (184 mm) |
| 2x12 | 1-1/2 in (38 mm) x 11-1/4 in (286 mm) |
| 4x4 | 3-1/2 in (89 mm) x 3-1/2 in (89 mm) |

Treated lumber is sold wet. Bearing across the grain is therefore taken at 379 psi (2.61 MPa): the Southern Pine No.2 value (565 psi (3.90 MPa)) times the wet-service factor 0.67 [SP-DV].

## Loads used here

The worked example is one pier of the McIlhenny house (`docs/mcilhenny.md`): 3,040 lb (13.5 kN) on the jack, and twice that, 6,080 lb (27.0 kN), as the braced demand (`docs/low_clearance.md`). Soil: 1,500 psf (72 kPa) presumptive bearing for clay [IRC-SOIL], a value for permanent footings. For another load, scale the soil pressures in proportion.

## Pads under X1 and X2

| piece | cut | notes |
|---|---|---|
| Pad A | one 2x12, 24 in (610 mm) long | grain across the beam; hole in the middle: 2 in (51 mm) for X1, 3 in (76 mm) for X2 (hole saw) |
| Pad B | pad A, plus two 2x12 27 in (686 mm) long | the two lower boards lie side by side, grain along the beam, the joint under the middle of pad A; cut a half-round 2 in (51 mm) notch (X2: 3 in (76 mm)) in each board's edge at mid-length so the hole goes through; fasten pad A to them with eight 2-1/2 in deck screws, clear of the hole |
| Pad C | pad B, plus two 2x12 36 in (914 mm) long under it | for soft clay: the bottom boards lie side by side across the beam, under pad B's boards; cut the same notches; screw pad B's boards to them with eight 2-1/2 in deck screws. 4-1/2 in (114 mm) thick: bed the lower layers into the ground where the gap is small |

The hole in the ground under the pad is 1.9 in (48 mm) across for X1 and 2.875 in (73 mm) for X2, 5 in (127 mm) deep below the top of the ground under pad A; see `docs/coring_press.md`.

| jack | pad | thickness | bearing on the soil | soil pressure, working load | soil pressure, braced demand |
|---|---|---|---|---|---|
| X1 | A | 1-1/2 in (38 mm) | 21.3 x 11.2 in (540 x 286 mm) | 1,854 psf (89 kPa) **over** | 3,708 psf (178 kPa) **over** |
| X1 | B | 3 in (76 mm) | 22.5 x 27.0 in (572 x 686 mm) | 724 psf (35 kPa) ok | 1,449 psf (69 kPa) ok |
| X1 | C | 4-1/2 in (114 mm) | 36.0 x 22.5 in (914 x 572 mm) | 543 psf (26 kPa) ok | 1,085 psf (52 kPa) ok |
| X2 | A | 1-1/2 in (38 mm) | 23.3 x 11.2 in (591 x 286 mm) | 1,719 psf (82 kPa) **over** | 3,438 psf (165 kPa) **over** |
| X2 | B | 3 in (76 mm) | 22.5 x 27.0 in (572 x 686 mm) | 729 psf (35 kPa) ok | 1,458 psf (70 kPa) ok |
| X2 | C | 4-1/2 in (114 mm) | 36.0 x 22.5 in (914 x 572 mm) | 545 psf (26 kPa) ok | 1,090 psf (52 kPa) ok |

Each board spreads load along its grain only as far as it can before it bends or shears: 8.6 in (219 mm) past the piece above for a 2x laid flat (`osj/house.py`); across its grain it is counted over its full width.

- **Pad B is the standard pad.** It keeps the soil at or under 1,500 psf (72 kPa) at the braced demand. It is 3 in (76 mm) thick.
- **Pad C is for soft clay.** It holds the braced demand at 1,090 psf (52 kPa). What each pad and crib carries on weaker ground, Houston's clay among it, is on [`soil.md`](soil.md).
- **Pad A is for the lowest beams.** It is 1-1/2 in (38 mm) thick and is over the presumptive soil value even at the working load, so it beds into the ground: expect to lose part of the first stroke, re-shim, and do not leave a pier on it.
- **Under a 5 in (127 mm) gap:** X1 stands 2 in (51 mm) on its pad. Pad A and X1 take 3-1/2 in (89 mm) and leave 1-1/2 in (38 mm) for the packer. Pad B and X1 take 5 in (127 mm): scrape a flat recess 22-1/2 in (572 mm) x 27 in (686 mm) and 1-1/2 in (38 mm) deep for the two lower boards, so that pad A sits at ground level, or use pad B only where the gap is 5-1/4 in (133 mm) or more.

## Packer

One 2x6, 8 in (203 mm) long, laid flat between the head plate and the beam, its length along the beam so that it covers the whole head plate. It makes up 1-1/2 in (38 mm) of height. For less, use 1/4 in (6.3 mm) plywood shims the size of the head plate, no more than 3 loose (3/4 in (19 mm)); beyond that change to a 2x. The shim limit is this project's rule, not a code value.

## Cribs

A crib stands beside the jack and is built up as the beam rises, so that the beam can be let down onto it. Pieces are short so they can be placed by hand under a low beam.

| piece | cut | notes |
|---|---|---|
| Crib base | two 2x12, 18 in (457 mm) long | side by side on leveled ground, 22-1/2 in (572 mm) x 18 in (457 mm) |
| Short crib piece | 4x4, 18 in (457 mm) long | five from one 8 ft 4x4; two per layer |
| Long crib piece | 4x4, 24 in (610 mm) long | four from one 8 ft 4x4; two per layer; base boards 24 in (610 mm) long |

Build: first layer of two pieces across the base boards' grain, each 4 in (102 mm) from the base's ends; every layer above at right angles to the one below, each piece running 4 in (102 mm) past the pieces it crosses [CRIB]. Top it with 2x6 flats and plywood shims to follow the beam, never more than 1/2 in (13 mm) behind it.

| crib | capacity | tallest | 4x4 layers to that | soil under the base, working load | soil, braced demand |
|---|---|---|---|---|---|
| short crib | 18,550 lb (82.5 kN) | 30 in (762 mm) | 8 | 1,081 psf (52 kPa) | 2,162 psf (104 kPa) |
| long crib | 18,550 lb (82.5 kN) | 48 in (1219 mm) | 13 | 811 psf (39 kPa) | 1,621 psf (78 kPa) |

- **Capacity** is bearing across the grain where the pieces cross: 4 crossings of 12.25 sq in at 379 psi (2.61 MPa). Rescue-shoring practice counts 6,000 lb per 4x4 crossing [CRIB]; the wet-wood value used here is lower.
- **Height** is limited to 3 times the usable width (the piece length less the two 4 in (102 mm) overhangs) [CRIB].
- **A crib carries the pier's working load, not the braced demand:** the beam rests on it with nobody lifting. The short crib's base keeps the soil under 1,500 psf (72 kPa) at 3,040 lb (13.5 kN).
- **Under a 5 in (127 mm) gap** the crib is the base and one layer: 5 in (127 mm). Add a layer for every 3-1/2 in (89 mm) of lift.

## Holding the head: what "braced" means on these pages

A braced value applies when the top of the jack cannot move sideways: the head plate is lagged to the beam with the lag screws listed on the design's sheet (`docs/design_sheets/`), and the floor above is still tied to the rest of the house. A jack that is only standing under a beam uses the free-standing value. Lag screws hold the jack to the house; they do not hold the house (`docs/mcilhenny.md`).

## Sources

[HD-PT] lumber sizes and treatment; [SP-DV] Southern Pine design values and wet-service factor; [IRC-SOIL] presumptive soil bearing (IRC Table R401.4.1); [CRIB] crib capacity per crossing, overhang and height rule. Full entries in `docs/bibliography.md`.
