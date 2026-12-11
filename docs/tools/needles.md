# Needle beams under a wall

A needle is a timber passed under a wall, square to it, and carried by a jack outside and a jack inside. It holds the wall while the beam or sill under it is cut out, where the floor joists run along the wall and give nothing to lift from. Calculated, not tested. Written by `analysis/tools/T06_needles.py`; formulas in `osj/tools/needles.py`.

![needle beam](../../results/figs/T06_needle.png)

The wall's rim joist is doubled over the needle and blocked to the next joist, so the wall bears on the needle through 3 in (76 mm) of wood [FHB-NEEDLE]. The outside jack stands 24 in (610 mm) from the wall line and the inside jack 36 in (914 mm), clear of the trench for the new sill; the needle runs 6 in (152 mm) past each jack.

## How far apart

Line loads of the worked house (`osj/house.py`): the gable end wall holds 158 lb/ft (236 kg/m) and the eave wall 748 lb/ft (1,112 kg/m) with people in the house (138 lb/ft (206 kg/m) and 380 lb/ft (566 kg/m) to lift). The spacing is the smallest of three limits: the needle's own checks below, its sag under the wall (0.25 in (6.3 mm), a working figure that still lets a new sill be fitted), and the load the outside jack may take, which is 0.60 of the wall load on the needle.

Two jack positions: wide (24 in (610 mm) outside, 36 in (914 mm) inside, as drawn) and close (12 in (305 mm) and 18 in (457 mm)), the nearest a jack's pad can stand to a trench under the wall.

| needle | jacks | wall | jack carrying up to | needles no farther apart than | set by | wall load on one needle | outside jack | inside jack |
|---|---|---|---|---|---|---|---|---|
| one 4x6 on edge | wide | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 7.7 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| one 4x6 on edge | wide | eave wall | 3,040 lb | 1.6 ft (0.50 m) | the needle (bending under the wall) | 1,225 lb (5.5 kN) | 735 lb (3,271 N) | 490 lb (2,180 N) |
| one 4x6 on edge | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 15.5 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| one 4x6 on edge | close | eave wall | 3,040 lb | 3.3 ft (1.00 m) | the needle (bending under the wall) | 2,451 lb (10.9 kN) | 1,470 lb (6.5 kN) | 980 lb (4,361 N) |
| one 6x6 | wide | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 10.3 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| one 6x6 | wide | eave wall | 3,040 lb | 2.2 ft (0.67 m) | the needle (bending under the wall) | 1,637 lb (7.3 kN) | 982 lb (4,368 N) | 655 lb (2,912 N) |
| one 6x6 | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 20.7 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| one 6x6 | close | eave wall | 3,040 lb | 4.4 ft (1.33 m) | the needle (bending under the wall) | 3,274 lb (14.6 kN) | 1,964 lb (8.7 kN) | 1,309 lb (5.8 kN) |
| two 2x8 on edge, nailed together | wide | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 10.7 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x8 on edge, nailed together | wide | eave wall | 3,040 lb | 2.3 ft (0.69 m) | the needle (bending under the wall) | 1,688 lb (7.5 kN) | 1,013 lb (4.5 kN) | 675 lb (3,004 N) |
| two 2x8 on edge, nailed together | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 21.3 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x8 on edge, nailed together | close | eave wall | 3,040 lb | 4.5 ft (1.38 m) | the needle (bending under the wall) | 3,376 lb (15.0 kN) | 2,026 lb (9.0 kN) | 1,351 lb (6.0 kN) |
| two 2x10 on edge, nailed together | wide | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 15.0 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x10 on edge, nailed together | wide | eave wall | 3,040 lb | 3.2 ft (0.97 m) | the needle (bending under the wall) | 2,377 lb (10.6 kN) | 1,426 lb (6.3 kN) | 951 lb (4,229 N) |
| two 2x10 on edge, nailed together | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 24.2 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x10 on edge, nailed together | close | eave wall | 3,040 lb | 5.1 ft (1.56 m) | the needle (needle crushed under the wall's rim) | 3,833 lb (17.0 kN) | 2,300 lb (10.2 kN) | 1,533 lb (6.8 kN) |
| two 2x12 on edge, nailed together | wide | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 20.8 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x12 on edge, nailed together | wide | eave wall | 3,040 lb | 4.4 ft (1.34 m) | the needle (bending under the wall) | 3,296 lb (14.7 kN) | 1,978 lb (8.8 kN) | 1,318 lb (5.9 kN) |
| two 2x12 on edge, nailed together | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 24.2 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| two 2x12 on edge, nailed together | close | eave wall | 3,040 lb | 5.1 ft (1.56 m) | the needle (needle crushed under the wall's rim) | 3,833 lb (17.0 kN) | 2,300 lb (10.2 kN) | 1,533 lb (6.8 kN) |
| one 4x4 | wide | gable end wall | 3,040 lb | 3.4 ft (1.05 m) | the needle (bending under the wall) | 546 lb (2,428 N) | 328 lb (1,457 N) | 218 lb (971 N) |
| one 4x4 | wide | eave wall | 3,040 lb | 0.7 ft (0.22 m) | the needle (bending under the wall) | 546 lb (2,428 N) | 328 lb (1,457 N) | 218 lb (971 N) |
| one 4x4 | close | gable end wall | 3,040 lb | 6.0 ft (1.83 m) | the 6 ft cap (the needle allows 6.9 ft) | 951 lb (4,230 N) | 571 lb (2,538 N) | 380 lb (1,692 N) |
| one 4x4 | close | eave wall | 3,040 lb | 1.5 ft (0.45 m) | the needle (bending under the wall) | 1,092 lb (4.9 kN) | 655 lb (2,914 N) | 437 lb (1,942 N) |

Method: hand, a simple beam on two supports with one load, NDS allowable stresses for Southern Pine No.2 used wet, no increase for a short load. With jacks held to 3,040 lb (13.5 kN) (the worked pier load, `kit.DEMAND_WORK`) a 4x6 needle goes every 1.6 ft (0.50 m) under the eave wall and every 6.0 ft (1.83 m) under the gable end wall with the jacks wide: bending of the needle sets it, and a 4x6 is a needle for the light gable wall only. Under the eave wall, which carries the roof, the best timber needle here is two 2x12 on edge, nailed together with the jacks close, every 5.1 ft (1.56 m) (the needle (needle crushed under the wall's rim)). Published practice is a support about every 6 ft (1.83 m) [FHB-NEEDLE]. How far the wall's own plates and studs can bridge between needles is not checked here, so the table stops at that 6 ft.

## The needle's checks

Stress per 1,000 lb (4.4 kN) of wall load on the needle with the jacks wide, against its allowable. The largest ratio sets the needle's own limit.

| needle | check | stress per 1,000 lb | allowable | ratio per 1,000 lb | governs |
|---|---|---|---|---|---|
| one 4x6 on edge | bending under the wall | 816 psi (5.63 MPa) | 1,000 psi (6.89 MPa) | 0.82 | yes |
| one 4x6 on edge | shear at the outside jack | 47 psi (0.32 MPa) | 170 psi (1.17 MPa) | 0.28 |  |
| one 4x6 on edge | needle crushed under the wall's rim | 95 psi (0.66 MPa) | 426 psi (2.94 MPa) | 0.22 |  |
| one 4x6 on edge | rim crushed on the needle | 95 psi (0.66 MPa) | 419 psi (2.89 MPa) | 0.23 |  |
| one 4x6 on edge | needle crushed on the outside jack's head | 29 psi (0.20 MPa) | 379 psi (2.61 MPa) | 0.08 |  |
| one 6x6 | bending under the wall | 519 psi (3.58 MPa) | 850 psi (5.86 MPa) | 0.61 | yes |
| one 6x6 | shear at the outside jack | 30 psi (0.21 MPa) | 170 psi (1.17 MPa) | 0.18 |  |
| one 6x6 | needle crushed under the wall's rim | 61 psi (0.42 MPa) | 283 psi (1.95 MPa) | 0.21 |  |
| one 6x6 | rim crushed on the needle | 61 psi (0.42 MPa) | 404 psi (2.79 MPa) | 0.15 |  |
| one 6x6 | needle crushed on the outside jack's head | 25 psi (0.17 MPa) | 251 psi (1.73 MPa) | 0.10 |  |
| two 2x8 on edge, nailed together | bending under the wall | 548 psi (3.78 MPa) | 925 psi (6.38 MPa) | 0.59 | yes |
| two 2x8 on edge, nailed together | shear at the outside jack | 41 psi (0.29 MPa) | 170 psi (1.17 MPa) | 0.24 |  |
| two 2x8 on edge, nailed together | needle crushed under the wall's rim | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x8 on edge, nailed together | rim crushed on the needle | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x8 on edge, nailed together | needle crushed on the outside jack's head | 33 psi (0.23 MPa) | 379 psi (2.61 MPa) | 0.09 |  |
| two 2x10 on edge, nailed together | bending under the wall | 337 psi (2.32 MPa) | 800 psi (5.52 MPa) | 0.42 | yes |
| two 2x10 on edge, nailed together | shear at the outside jack | 32 psi (0.22 MPa) | 170 psi (1.17 MPa) | 0.19 |  |
| two 2x10 on edge, nailed together | needle crushed under the wall's rim | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x10 on edge, nailed together | rim crushed on the needle | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x10 on edge, nailed together | needle crushed on the outside jack's head | 33 psi (0.23 MPa) | 379 psi (2.61 MPa) | 0.09 |  |
| two 2x12 on edge, nailed together | bending under the wall | 228 psi (1.57 MPa) | 750 psi (5.17 MPa) | 0.30 | yes |
| two 2x12 on edge, nailed together | shear at the outside jack | 27 psi (0.18 MPa) | 170 psi (1.17 MPa) | 0.16 |  |
| two 2x12 on edge, nailed together | needle crushed under the wall's rim | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x12 on edge, nailed together | rim crushed on the needle | 111 psi (0.77 MPa) | 426 psi (2.94 MPa) | 0.26 |  |
| two 2x12 on edge, nailed together | needle crushed on the outside jack's head | 33 psi (0.23 MPa) | 379 psi (2.61 MPa) | 0.09 |  |
| one 4x4 | bending under the wall | 2,015 psi (13.89 MPa) | 1,100 psi (7.58 MPa) | 1.83 | yes |
| one 4x4 | shear at the outside jack | 73 psi (0.51 MPa) | 170 psi (1.17 MPa) | 0.43 |  |
| one 4x4 | needle crushed under the wall's rim | 95 psi (0.66 MPa) | 426 psi (2.94 MPa) | 0.22 |  |
| one 4x4 | rim crushed on the needle | 95 psi (0.66 MPa) | 419 psi (2.89 MPa) | 0.23 |  |
| one 4x4 | needle crushed on the outside jack's head | 29 psi (0.20 MPa) | 379 psi (2.61 MPa) | 0.08 |  |

| needle | jacks | own limit | load at the sag limit | sag per 1,000 lb | depth over width |
|---|---|---|---|---|---|
| one 4x6 on edge | wide | 1,225 lb (5.5 kN) | 3,686 lb (16.4 kN) | 0.068 in (1.72 mm) | 1.6 |
| one 4x6 on edge | close | 2,451 lb (10.9 kN) | 29,486 lb (131.2 kN) | 0.008 in (0.22 mm) | 1.6 |
| one 6x6 | wide | 1,637 lb (7.3 kN) | 4,965 lb (22.1 kN) | 0.050 in (1.28 mm) | 1.0 |
| one 6x6 | close | 3,274 lb (14.6 kN) | 39,716 lb (176.7 kN) | 0.006 in (0.16 mm) | 1.0 |
| two 2x8 on edge, nailed together | wide | 1,688 lb (7.5 kN) | 7,236 lb (32.2 kN) | 0.035 in (0.88 mm) | 2.4 |
| two 2x8 on edge, nailed together | close | 3,376 lb (15.0 kN) | 57,889 lb (257.5 kN) | 0.004 in (0.11 mm) | 2.4 |
| two 2x10 on edge, nailed together | wide | 2,377 lb (10.6 kN) | 15,029 lb (66.9 kN) | 0.017 in (0.42 mm) | 3.1 |
| two 2x10 on edge, nailed together | close | 3,833 lb (17.0 kN) | 120,229 lb (534.8 kN) | 0.002 in (0.05 mm) | 3.1 |
| two 2x12 on edge, nailed together | wide | 3,296 lb (14.7 kN) | 27,037 lb (120.3 kN) | 0.009 in (0.23 mm) | 3.8 |
| two 2x12 on edge, nailed together | close | 3,833 lb (17.0 kN) | 216,293 lb (962.1 kN) | 0.001 in (0.03 mm) | 3.8 |
| one 4x4 | wide | 546 lb (2,428 N) | 950 lb (4,225 N) | 0.263 in (6.69 mm) | 1.0 |
| one 4x4 | close | 1,092 lb (4.9 kN) | 7,599 lb (33.8 kN) | 0.033 in (0.84 mm) | 1.0 |

Bending strengths of the 4x6, 6x6, 2x8, 2x10 and 2x12 are recalled values* (`house.FB`); the 4x4's is confirmed [SP-DV]. Bearing across the grain uses the wet value with the bearing-area factor [NDS-Cb] where the bearing is shorter than 6 in. The built-up needles are 2.4 to 3.8 times deeper than wide: hold their ends from rolling (a block each side at each jack). Check of the formulas: moment and sag from `needles.check` against a numerical integration of the same beam agree within 0.00 % (`results/tools/needle_formula_check.csv`).

## Cut list, one needle position

| needle | part | stock | cut | qty | what it is |
|---|---|---|---|---|---|
| one 4x6 on edge | needle | 4x6 | 72 in (1829 mm) | 1 | one 4x6 on edge, square ends |
| one 4x6 on edge | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| one 4x6 on edge | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |
| one 6x6 | needle | 6x6 | 72 in (1829 mm) | 1 | one 6x6, square ends |
| one 6x6 | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| one 6x6 | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |
| two 2x8 on edge, nailed together | needle | 2x8 | 72 in (1829 mm) | 2 | two 2x8 on edge, nailed together, square ends |
| two 2x8 on edge, nailed together | nails | 16d common |  | 14 | two rows at 12 in, staggered, clinched or driven from both sides |
| two 2x8 on edge, nailed together | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| two 2x8 on edge, nailed together | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |
| two 2x10 on edge, nailed together | needle | 2x10 | 72 in (1829 mm) | 2 | two 2x10 on edge, nailed together, square ends |
| two 2x10 on edge, nailed together | nails | 16d common |  | 14 | two rows at 12 in, staggered, clinched or driven from both sides |
| two 2x10 on edge, nailed together | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| two 2x10 on edge, nailed together | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |
| two 2x12 on edge, nailed together | needle | 2x12 | 72 in (1829 mm) | 2 | two 2x12 on edge, nailed together, square ends |
| two 2x12 on edge, nailed together | nails | 16d common |  | 14 | two rows at 12 in, staggered, clinched or driven from both sides |
| two 2x12 on edge, nailed together | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| two 2x12 on edge, nailed together | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |
| one 4x4 | needle | 4x4 | 72 in (1829 mm) | 1 | one 4x4, square ends |
| one 4x4 | second rim | 2x8 | 32 in (813 mm) | 1 | spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8) |
| one 4x4 | blocks | 2x8 | 14-1/2 in (368 mm) | 2 | solid blocks between the doubled rim and the next joist, one each side of the needle |

| needle | to buy | cost | price | source |
|---|---|---|---|---|
| one 4x6 on edge | 1 x 4x6, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $19.68 | excerpt | [LOWES] |
| one 4x6 on edge | 1 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $9.60 | estimate | [HD-2X8] |
| one 6x6 | 1 x 6x6, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $36.48 | excerpt | [HD] |
| one 6x6 | 1 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $9.60 | estimate | [HD-2X8] |
| two 2x8 on edge, nailed together | 3 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $28.80 | estimate | [HD-2X8] |
| two 2x10 on edge, nailed together | 2 x 2x10, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $24.48 | estimate | [HD-2X8] |
| two 2x10 on edge, nailed together | 1 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $9.60 | estimate | [HD-2X8] |
| two 2x12 on edge, nailed together | 2 x 2x12, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $29.78 | estimate | [HD-2X8] |
| two 2x12 on edge, nailed together | 1 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $9.60 | estimate | [HD-2X8] |
| one 4x4 | 1 x 4x4, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $10.78 | excerpt | [HD] |
| one 4x4 | 1 x 2x8, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | $9.60 | estimate | [HD-2X8] |

Lumber from The Home Depot or Lowe's in Houston ([HD], [LOWES], [HD-2X8]); 16d common nails from the same counter. Two jacks, their pads and a crib are those of [`site_kit.md`](../site_kit.md) and [`cribs.md`](cribs.md).

## Build steps

1. Find the joist next to the wall and mark each needle position on the wall, no farther apart than the table and never more than 6 ft (1.83 m).
2. At each position spike the second rim piece to the inside face of the rim joist with 16d nails at 6 in (152 mm) in two rows, and fit a solid block each side of the needle's line between the doubled rim and the next joist, nailed through both.
3. Cut the needle 72 in (1829 mm) long for jacks set wide (42 in (1067 mm) for jacks set close), ends square. For a built-up needle, nail the two pieces face to face with 16d nails at 12 in (305 mm) in two rows, staggered.
4. Cut or dig a pocket under the rim just deep enough to pass the needle, beside the length of sill that will come out, not through sound sill that is to stay.

## Use steps

1. Probe the rim and the joist where the needle will bear; move the position if the wood is soft.
2. Pass the needle through, square to the wall, with the outside and inside jacks at the distances of the row of the table being used. Set each jack on its pad or crib, head plate long side along the needle, centered under it.
3. Run both jacks up until the needle touches the doubled rim along its whole width. Shim with one plywood shim if it does not.
4. Take the load a quarter turn at a time, outside and inside jack in turn, and each needle along the wall in turn, until the wall just lifts off the sill. Watch the plaster and the door heads above.
5. Cut out and replace the sill or beam. Keep a crib snug under the rim beside each needle while anyone works under the wall.
6. Let the wall down onto the new sill a quarter turn at a time, in the reverse order, and take the needles out.

## Not checked

- The wall above: its plates and studs bridging from needle to needle, and the rim's nails. The 6 ft (1.83 m) cap is practice, not a calculation.
- The jacks standing free under a needle that can move sideways: each jack is taken at a load it carries standing free; brace the needle to the floor framing if it can roll or slide.
- The soil under the outside jack's pad when it stands in a wet trench (`site_kit.md` gives the pad sizes for 1,500 psf (72 kPa)).
- A steel needle. No solid model. No test.

