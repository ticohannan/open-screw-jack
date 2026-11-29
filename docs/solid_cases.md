# Solid-model results as they stand

Written by `analysis/20_solid_cases.py` from the tables in `results/tables/`. Each figure is from the finest finished mesh; the series beside it runs coarse to fine. What each case models is in [`docs/methods.md`](methods.md), section 5. **Ratings are first yield; collapse loads are shown only as margin.** Loads are in lb with kN in brackets; stresses are per 1,000 lb of load.

## Head plate in bending (case f12)

| design | head plate | support | first yield, finest mesh | over the meshes run, lb | plate elements through the thickness | allowable now |
|---|---|---|---|---|---|---|
| C1 | 4 x 6 x 0.375 in | screw end, welded | 9,680 lb (43.1 kN) | 9,760 / 9,660 / 9,700 / 9,680 | 2.5 / 3.0 / 4.5 / 6.0 | 8,800 lb (39.1 kN) |
| C1A | 4 x 6 x 0.375 in | screw end, welded | 10,240 lb (45.5 kN) | 10,330 / 10,300 / 10,230 / 10,240 | 2.5 / 3.0 / 4.5 / 6.0 | 9,200 lb (40.9 kN) |
| S1 | 4 x 8 x 0.75 in | screw end, welded | 17,070 lb (75.9 kN) | 16,690 / 17,210 / 16,180 / 17,460 / 17,070 | 3.0 / 4.5 / 5.0 / 6.0 / 8.0 | 15,330 lb (68.2 kN) |
| TS | 4 x 8 x 0.5 in | screw end, welded | 12,760 lb (56.8 kN) | 12,660 / 12,250 / 13,150 / 12,760 | 3.0 / 3.3 / 4.5 / 6.0 |  |
| X1 | 4 x 6 x 0.375 in (not the design) | one edge of the 1.5 in nut | 5,660 lb (25.2 kN) | 5,660 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | rounded screw end, 0.5 in contact | 4,700 lb (20.9 kN) | 4,700 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | screw end at root diameter | 6,790 lb (30.2 kN) | 6,630 / 6,670 / 6,810 / 6,790 | 2.5 / 3.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | top of the 1.5 in nut | 11,360 lb (50.5 kN) | 11,360 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | one edge of the 1.5 in nut | 7,930 lb (35.3 kN) | 7,960 / 8,000 / 7,940 / 7,930 | 3.0 / 4.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | one edge of the 1.5 in nut, plate with its screw hole | 5,980 lb (26.6 kN) | 5,980 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | rounded screw end, 0.5 in contact | 7,720 lb (34.3 kN) | 7,720 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | top of the 1.5 in nut | 14,740 lb (65.6 kN) | 14,940 / 14,810 / 14,790 / 14,740 | 3.0 / 4.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | top of the 1.5 in nut, plate with its screw hole | 12,520 lb (55.7 kN) | 12,520 | 4.0 | 7,110 lb (31.6 kN) |
| X2 | 4 x 8 x 0.75 in | one edge of the 2.375 in nut | 15,740 lb (70.0 kN) | 15,990 / 15,330 / 14,280 / 15,740 | 3.0 / 4.0 / 4.5 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | one edge of the 2.375 in nut, plate with its screw hole | 11,890 lb (52.9 kN) | 11,890 | 4.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | rounded screw end, 0.5 in contact | 11,720 lb (52.1 kN) | 11,720 | 4.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | screw end at root diameter | 15,080 lb (67.1 kN) | 13,490 / 13,510 / 12,960 / 15,080 | 3.0 / 4.5 / 5.0 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | top of the 2.375 in nut | 25,300 lb (112.5 kN) | 24,180 / 25,710 / 25,440 / 25,300 | 3.0 / 4.0 / 4.5 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | top of the 2.375 in nut, plate with its screw hole | 23,230 lb (103.3 kN) | 23,230 | 4.0 | 14,410 lb (64.1 kN) |

Welded heads sit on the screw end; the loose heads of X1 and X2 sit on their wrench nut, and the row that sets their check is "one edge of the nut" (a beam out of square). Rows marked "screw end at root diameter" for X1 and X2, and rows marked "not the design", are kept for comparison only.

## C1 cap plate under the nut (cases f2d, f10, f2e)

| model | stress under the plate, 3 mm keep-out | first local yield | meshes |
|---|---|---|---|
| load on a thin seat the nut's size (f2d), lower bound | 19.4 MPa (2.82 ksi) per kip | 12,766 lb (56.8 kN) | plate mesh 0.14 / 0.09 in |
| nut as a separate body in contact (f10) | 16.2 MPa (2.35 ksi) per kip | 15,320 lb (68.1 kN) | 16,960 / 16,020 / 15,610 / 15,320 lb at 0.2 / 0.14 / 0.09 / 0.065 in |

| design | seat | plastic collapse (margin only) | largest load run | meshes |
|---|---|---|---|---|
| C1 | seat, nut loose | 25,620 lb (114.0 kN) | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |
| C1 | seat, nut loose, seat yields | 23,020 lb (102.4 kN) | 34,810 lb (154.8 kN) | 0.14 in |
| C1A | seat, nut loose, seat yields | none up to the largest load run | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |
| S1 | seat, nut loose, seat yields | none up to the largest load run | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |

## X1 and X2 base plates round the recessed nut (cases f6c, f6e)

| design | stress on the top face, 3 mm keep-out | first yield | plastic collapse (margin only) | collapse over the meshes, lb |
|---|---|---|---|---|
| X1 | 24.9 MPa (3.61 ksi) per kip | 9,961 lb (44.3 kN) | 19,050 lb (84.7 kN) | 20,070 / 19,360 / 19,050 |
| X2 | 14.2 MPa (2.06 ksi) per kip | 17,518 lb (77.9 kN) | 37,870 lb (168.5 kN) | 38,600 / 37,870 |

The rating of each X jack is the design check's first yield (`docs/low_clearance.md`), not the collapse load.

## Whole-jack elastic buckling, every joint bonded (cases f5, f5t)

| design | height | solid model | stepped beam | ratio |
|---|---|---|---|---|
| D1-B | 18.4 in (467 mm) | 61,400 lb (273.1 kN) | 66,100 lb (294.0 kN) | 0.93 |
| D1-D | 42.4 in (1077 mm) | 24,900 lb (110.8 kN) | 24,800 lb (110.3 kN) | 1.00 |
| D3-B | 22.4 in (569 mm) | 55,200 lb (245.5 kN) | 60,900 lb (270.9 kN) | 0.91 |
| M1-F | 19.8 in (503 mm) | 92,800 lb (412.8 kN) | 103,800 lb (461.7 kN) | 0.90 |
| C1 | 18.9 in (480 mm) | 74,400 lb (330.9 kN) | 84,200 lb (374.5 kN) | 0.88 |
| C1A | 18.6 in (472 mm) | 115,200 lb (512.4 kN) | 118,700 lb (528.0 kN) | 0.97 |
| S1 | 19.5 in (495 mm) | 120,600 lb (536.5 kN) | 120,400 lb (535.6 kN) | 1.00 |
| J1 | 18 in (457 mm) | 25,300 lb (112.5 kN) | 27,500 lb (122.3 kN) | 0.92 |
| TS | 96 in (2438 mm) | 12,037 lb (53.5 kN) | 12,024 lb (53.5 kN) | 1.00 |

Elastic buckling of a bonded model is an upper bound; the ratings use the column formulas of Layer 1.

## Rocking under a sideways push (case f11)

| design | load | wood | run | tips at, solid model | tips at, formula | reached without tipping |
|---|---|---|---|---|---|---|
| C1 | 6,000 lb (26.7 kN) | columns | steel yields | 1.50 in (38 mm), 4.5 deg | 1.11 in (28 mm), 3.4 deg |  |
| C1 | 6,000 lb (26.7 kN) | linear | steel yields | 1.48 in (38 mm), 4.5 deg | 1.11 in (28 mm), 3.4 deg |  |
| C1 | 9,000 lb (40.0 kN) | columns | steel yields | 1.15 in (29 mm), 3.5 deg | 0.65 in (16 mm), 2.0 deg |  |
| C1 | 9,000 lb (40.0 kN) | linear | steel yields | 1.14 in (29 mm), 3.5 deg | 0.65 in (16 mm), 2.0 deg |  |
| C1 | 10,000 lb (44.5 kN) | columns | steel yields | 1.07 in (27 mm), 3.2 deg | 0.55 in (14 mm), 1.7 deg |  |
| C1 | 11,000 lb (48.9 kN) | columns | steel yields | not reached | 0.47 in (12 mm), 1.4 deg | no sideways step converged |
| C1 | 12,000 lb (53.4 kN) | columns | steel yields | not reached | 0.39 in (10 mm), 1.2 deg | no sideways step converged |
| C1 | 12,000 lb (53.4 kN) | columns | steel kept elastic | not reached | 0.39 in (10 mm), 1.2 deg | 1.04 in |
| C1 | 12,000 lb (53.4 kN) | linear | steel yields | not reached | 0.39 in (10 mm), 1.2 deg | no sideways step converged |
| C1A | 9,000 lb (40.0 kN) | columns | steel yields | not reached | 1.19 in (30 mm), 3.7 deg | 0.37 in |
| C1A | 9,000 lb (40.0 kN) | columns | steel kept elastic | not reached | 1.19 in (30 mm), 3.7 deg | 0.43 in |
| C1A | 9,000 lb (40.0 kN) | columns | steel yields, steps a quarter the size | not reached | 1.19 in (30 mm), 3.7 deg | 0.50 in |
| C1A | 9,000 lb (40.0 kN) | linear | steel yields | 2.05 in (52 mm), 6.3 deg | 1.19 in (30 mm), 3.7 deg |  |
| S1 | 9,000 lb (40.0 kN) | columns | steel yields | not reached | 2.17 in (55 mm), 6.3 deg | 0.48 in |
| S1 | 9,000 lb (40.0 kN) | columns | steel kept elastic | not reached | 2.17 in (55 mm), 6.3 deg | 0.28 in |
| S1 | 9,000 lb (40.0 kN) | columns | steel yields, steps a quarter the size | not reached | 2.17 in (55 mm), 6.3 deg | 0.47 in |
| S1 | 9,000 lb (40.0 kN) | linear | steel yields | not reached | 2.17 in (55 mm), 6.3 deg | 0.19 in |

Where the solid model tips, it tips later than the formula. The free-standing ratings use the formula.

## Benchmarks for the plastic set-up (cases f8, f9)

- Plastic hinge of the 36 in pipe: 3,629.7 N in the solid model against 3,628.8 N from beam theory.
- Clamped disc under pressure: `results/tables/fea_plate_benchmark.csv`.

A second analysis of the cases marked in `handoff/solidworks/TEST_MATRIX.md` is in `solidworks/comparison/`.
