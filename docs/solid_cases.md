# Solid-model results as they stand

Written by `analysis/20_solid_cases.py` from the tables in `results/tables/`. Each figure is from the finest finished mesh; the series beside it runs coarse to fine. What each case models is in [`docs/methods.md`](methods.md), section 5. **Ratings are first yield; collapse loads are shown only as margin.** Loads are in lb with kN in parentheses; stresses are per 1,000 lb of load.

## Head plate in bending (case f12)

| design | head plate | support | first yield, finest mesh | over the meshes run, lb | plate elements through the thickness | allowable now |
|---|---|---|---|---|---|---|
| C1 | 4 x 6 x 0.375 in | screw end, welded | 9,680 lb (43.1 kN) | 9,760 / 9,660 / 9,700 / 9,680 | 2.5 / 3.0 / 4.5 / 6.0 | 8,800 lb (39.1 kN) |
| C1A | 4 x 6 x 0.375 in | screw end, welded | 10,240 lb (45.5 kN) | 10,330 / 10,300 / 10,230 / 10,240 | 2.5 / 3.0 / 4.5 / 6.0 | 9,200 lb (40.9 kN) |
| J1 | 4 x 6 x 0.25 in | screw end, welded, lugs on the plate | 5,950 lb (26.5 kN) | 6,080 / 6,000 / 5,970 / 5,960 / 5,950 | 1.7 / 2.0 / 3.0 / 4.0 / 5.0 | 5,080 lb (22.6 kN) |
| J1-C | 4 x 6 x 0.375 in | screw end, welded, lugs on the plate | 16,860 lb (75.0 kN) | 16,930 / 16,890 / 16,860 | 3.0 / 4.5 / 6.0 | 5,080 lb (22.6 kN) |
| S1 | 4 x 8 x 0.75 in | screw end, welded | 17,430 lb (77.5 kN) | 16,690 / 17,210 / 16,180 / 17,460 / 17,070 / 17,430 | 3.0 / 4.5 / 5.0 / 6.0 / 8.0 / 10.0 | 15,330 lb (68.2 kN) |
| TS | 4 x 8 x 0.5 in | screw end, welded | 12,760 lb (56.8 kN) | 12,660 / 12,250 / 13,150 / 12,760 | 3.0 / 3.3 / 4.5 / 6.0 |  |
| X1 | 4 x 6 x 0.375 in (not the design) | one edge of the 1.5 in nut | 5,660 lb (25.2 kN) | 5,660 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | rounded screw end, 0.5 in contact | 4,700 lb (20.9 kN) | 4,700 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | screw end at root diameter | 6,790 lb (30.2 kN) | 6,630 / 6,670 / 6,810 / 6,790 | 2.5 / 3.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.375 in (not the design) | top of the 1.5 in nut | 11,360 lb (50.5 kN) | 11,360 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | one edge of the 1.5 in nut | 7,880 lb (35.1 kN) | 7,960 / 8,000 / 7,940 / 7,930 / 7,900 / 7,880 | 3.0 / 4.0 / 4.5 / 6.0 / 8.0 / 10.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | one edge of the 1.5 in nut, plate with its screw hole | 5,860 lb (26.1 kN) | 5,990 / 5,980 / 5,940 / 5,890 / 5,860 | 3.0 / 4.0 / 4.5 / 6.0 / 8.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | rounded screw end, 0.5 in contact | 7,720 lb (34.3 kN) | 7,720 | 4.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | top of the 1.5 in nut | 14,740 lb (65.6 kN) | 14,940 / 14,810 / 14,790 / 14,740 | 3.0 / 4.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.5 in | top of the 1.5 in nut, plate with its screw hole | 12,270 lb (54.6 kN) | 12,630 / 12,520 / 12,430 / 12,270 | 3.0 / 4.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.625 in (not the design) | one edge of the 1.5 in nut, plate with its screw hole | 8,950 lb (39.8 kN) | 8,970 / 9,020 / 8,950 | 3.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.625 in (not the design) | top of the 1.5 in nut, plate with its screw hole | 16,030 lb (71.3 kN) | 16,950 / 16,210 / 16,030 | 3.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X1 | 4 x 6 x 0.75 in (not the design) | one edge of the 1.5 in nut, plate with its screw hole | 12,610 lb (56.1 kN) | 12,830 / 12,540 / 12,610 | 3.0 / 4.5 / 6.0 | 7,110 lb (31.6 kN) |
| X2 | 4 x 8 x 0.75 in | one edge of the 2.375 in nut | 15,630 lb (69.5 kN) | 15,990 / 15,330 / 14,280 / 15,740 / 15,660 / 15,630 | 3.0 / 4.0 / 4.5 / 6.0 / 8.0 / 10.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | one edge of the 2.375 in nut, plate with its screw hole | 12,220 lb (54.4 kN) | 11,000 / 11,890 / 11,280 / 11,310 / 12,220 | 3.0 / 4.0 / 4.5 / 6.0 / 8.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | rounded screw end, 0.5 in contact | 11,720 lb (52.1 kN) | 11,720 | 4.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | screw end at root diameter | 15,080 lb (67.1 kN) | 13,490 / 13,510 / 12,960 / 15,080 | 3.0 / 4.5 / 5.0 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | top of the 2.375 in nut | 27,960 lb (124.4 kN) | 24,180 / 25,710 / 25,440 / 25,300 / 27,960 | 3.0 / 4.0 / 4.5 / 6.0 / 8.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.75 in | top of the 2.375 in nut, plate with its screw hole | 20,590 lb (91.6 kN) | 22,510 / 23,230 / 23,690 / 20,590 | 3.0 / 4.0 / 4.5 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.875 in (not the design) | one edge of the 2.375 in nut | 21,230 lb (94.4 kN) | 21,510 / 19,310 / 21,230 / 21,230 | 3.0 / 4.5 / 6.0 / 8.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 0.875 in (not the design) | one edge of the 2.375 in nut, plate with its screw hole | 16,070 lb (71.5 kN) | 14,210 / 15,350 / 16,070 | 3.0 / 4.5 / 6.0 | 14,410 lb (64.1 kN) |
| X2 | 4 x 8 x 1 in (not the design) | one edge of the 2.375 in nut, plate with its screw hole | 19,240 lb (85.6 kN) | 19,020 / 18,020 / 19,240 | 3.0 / 4.5 / 6.0 | 14,410 lb (64.1 kN) |

Welded heads sit on the screw end; the loose heads of X1 and X2 sit on their wrench nut, and the row that sets their check is "one edge of the nut" (a beam out of square). Rows marked "screw end at root diameter" for X1 and X2, and rows marked "not the design", are kept for comparison only.

## C1 cap plate under the nut (cases f2d, f10, f2e)

| model | stress under the plate, 3 mm keep-out | first local yield | meshes |
|---|---|---|---|
| load on a thin seat the nut's size (f2d), lower bound | 19.4 MPa (2.82 ksi) per kip | 12,766 lb (56.8 kN) | plate mesh 0.14 / 0.09 in |
| nut as a separate body in contact (f10) | 16.3 MPa (2.37 ksi) per kip | 15,200 lb (67.6 kN) | 16,960 / 16,020 / 15,610 / 15,320 / 15,200 lb at 0.2 / 0.14 / 0.09 / 0.065 / 0.05 in |

| design | seat | plastic collapse (margin only) | largest load run | meshes |
|---|---|---|---|---|
| C1 | seat, nut loose | 25,620 lb (114.0 kN) | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |
| C1 | seat, nut loose, seat yields | 23,020 lb (102.4 kN) | 34,810 lb (154.8 kN) | 0.14 in |
| C1A | seat, nut loose, seat yields | none up to the largest load run | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |
| S1 | seat, nut loose, seat yields | none up to the largest load run | 34,810 lb (154.8 kN) | 0.14 / 0.085 in |

## X1 and X2 base plates around the recessed nut (cases f6c, f6e)

| design | stress on the top face, 3 mm keep-out | first yield | plastic collapse (margin only) | collapse over the meshes, lb |
|---|---|---|---|---|
| X1 | 24.9 MPa (3.61 ksi) per kip | 9,961 lb (44.3 kN) | 18,950 lb (84.3 kN) | 20,070 / 19,360 / 19,050 / 18,950 |
| X2 | 14.2 MPa (2.06 ksi) per kip | 17,518 lb (77.9 kN) | 37,650 lb (167.5 kN) | 38,600 / 37,870 / 37,650 |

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
| TS | 96 in (2438 mm) | 12,035 lb (53.5 kN) | 12,024 lb (53.5 kN) | 1.00 |

Elastic buckling of a bonded model is an upper bound; the ratings use the column formulas of Layer 1.

## Pin joint of the telescoping jack TS (case f13)

| pin double shear, allowable (the check) | pin double shear, nominal | load where the joint's drop is 3 times the elastic line (margin only) | over the meshes, lb | elastic drop |
|---|---|---|---|---|
| 8,283 lb (36.8 kN) | 16,567 lb (73.7 kN) | 10,580 lb (47.1 kN) | 10,730 / 10,640 / 10,600 / 10,580 at mesh 0.1 / 0.08 / 0.06 / 0.045 in | 0.57 thousandths of an inch per kip (14 micrometers) |

TS is rated by its inner pipe as a column (2,322 lb (10.3 kN)), far below the pin joint. The joint softens by local yielding at the holes and bending of the pin before the pin shears.

## Rocking under a sideways push (case f11)

| design | load | wood | run | tips at, solid model | tips at, formula | reached without tipping |
|---|---|---|---|---|---|---|
| C1 | 6,000 lb (26.7 kN) | columns | steel yields | 1.49 in (38 mm), 4.5 deg | 1.11 in (28 mm), 3.4 deg |  |
| C1 | 9,000 lb (40.0 kN) | columns | steel yields | 1.14 in (29 mm), 3.5 deg | 0.65 in (16 mm), 2.0 deg |  |
| C1 | 10,000 lb (44.5 kN) | columns | steel yields | 1.06 in (27 mm), 3.2 deg | 0.55 in (14 mm), 1.7 deg |  |

Where the solid model tips, it tips later than the formula. The free-standing ratings use the formula.

## Loose plates of the shoring tools (case f14)

| plate | first yield, finest mesh | over the meshes run, lb | plate elements through the thickness | strip formula |
|---|---|---|---|---|
| rocker top plate on a 1 in (25.4 mm) bar, 4 x 6 x 1/2 in | 13,770 lb (61.3 kN) | 12,490 / 12,100 / 13,280 / 14,050 / 13,770 | 3.0 / 4.0 / 6.0 / 8.0 / 10.0 | 10,020 lb (44.6 kN) |
| rocker top plate on a 1 in (25.4 mm) bar, 4 x 6 x 5/8 in | 20,950 lb (93.2 kN) | 19,400 / 18,220 / 19,030 / 19,880 / 20,950 | 3.0 / 4.0 / 6.0 / 8.0 / 10.0 | 15,650 lb (69.6 kN) |
| rocker top plate on a 1 in (25.4 mm) bar, 4 x 8 x 3/4 in | 17,410 lb (77.4 kN) | 16,170 / 17,550 / 16,720 / 18,040 / 17,410 | 3.0 / 4.0 / 6.0 / 8.0 / 10.0 | 15,330 lb (68.2 kN) |
| toe plate, load 1-1/2 in (38 mm) from the heel, 1 x 3 in | 9,590 lb (42.7 kN) | 10,010 / 11,750 / 10,300 / 9,750 / 9,590 | 3.0 / 4.0 / 5.0 / 6.0 / 8.0 | 12,000 lb (53.4 kN) |
| toe plate, load 1-1/2 in (38 mm) from the heel, 1 x 4 in | 12,540 lb (55.8 kN) | 15,720 / 13,200 / 12,540 | 4.0 / 6.0 / 8.0 | 16,000 lb (71.2 kN) |
| toe plate, load 1-1/2 in (38 mm) from the heel, 3/4 x 4 in | 8,340 lb (37.1 kN) | 9,690 / 8,090 / 7,860 / 7,980 / 8,340 | 3.0 / 4.0 / 5.0 / 6.0 / 8.0 | 9,000 lb (40.0 kN) |

These plates are not part of a jack; they are checked ahead of the shoring tools they belong to. The toe plate's largest stress is at the edge of the heel and still moves with the mesh.

## The rocker's pin in a half pipe (case f16)

| seat | first yield, finest mesh | over the meshes run, lb | contact pressure there | depth of the largest stress | stress at the edge of the joint then | Hertz first yield |
|---|---|---|---|---|---|---|
| 1 in (25.4 mm) bar in a half pipe of 1.049 in (26.6 mm) inside diameter | 24,310 lb (108.1 kN) | 24,890 / 24,450 / 24,210 / 24,400 / 24,310 | 49.1 ksi (339 MPa) | 0.036 in (0.91 mm) | 58.4 ksi (403 MPa) | 26,700 lb (118.8 kN) |
| 1 in (25.4 mm) bar in a half pipe of 1.082 in (27.5 mm) inside diameter | 19,530 lb (86.9 kN) | 19,420 / 19,200 / 19,500 / 19,530 | 53.6 ksi (370 MPa) | 0.033 in (0.84 mm) | 40.2 ksi (277 MPa) | 16,460 lb (73.2 kN) |

Loads are for a pin 3-1/2 in (89 mm) long. The depth is below the inside surface of the pipe. The edge of the joint between the half pipe and its plate is a sharp notch in the model; in the jack the flare-bevel welds fill it, so it is left out of the first-yield reading and its stress is listed beside it.

## A welded head under a beam sloped along its length (case f11 with a slope)

| jack | load | screw stress with the beam level | at 0.25 deg | at 0.5 deg | at 1 deg | slope where the screw first yields | mesh |
|---|---|---|---|---|---|---|---|
| C1 | 3,040 lb (13.5 kN) | 14.0 ksi (96 MPa) | 36.7 ksi (253 MPa) | 57.7 ksi (398 MPa) | 89.6 ksi (618 MPa) | 0.24 deg | 0.1 in (2.5 mm) |
| C1 | 6,080 lb (27.0 kN) | 27.9 ksi (192 MPa) | 49.4 ksi (341 MPa) | 73.2 ksi (505 MPa) | 115.1 ksi (793 MPa) | 0.11 deg | 0.1 in (2.5 mm) |
| C1 pivot 0 | 3,040 lb (13.5 kN) | 10.8 ksi (74 MPa) | 27.7 ksi (191 MPa) | 45.9 ksi (317 MPa) | 76.0 ksi (524 MPa) | 0.36 deg | 0.2 in (5.1 mm) |
| C1 pivot 0 | 6,080 lb (27.0 kN) | 21.5 ksi (148 MPa) | 36.5 ksi (251 MPa) | 55.4 ksi (382 MPa) | 91.8 ksi (633 MPa) | 0.24 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 | 3,040 lb (13.5 kN) | 10.0 ksi (69 MPa) | 38.2 ksi (264 MPa) | 61.3 ksi (422 MPa) | 84.7 ksi (584 MPa) | 0.23 deg | 0.15 in (3.8 mm) |
| C1 pivot 2.75 | 6,080 lb (27.0 kN) | 20.0 ksi (138 MPa) | 49.5 ksi (341 MPa) | 76.2 ksi (526 MPa) | 121.9 ksi (841 MPa) | 0.14 deg | 0.15 in (3.8 mm) |
| C1 pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 9.9 ksi (68 MPa) | 36.6 ksi (253 MPa) | 58.6 ksi (404 MPa) | 82.2 ksi (567 MPa) | 0.24 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 19.8 ksi (137 MPa) | 46.5 ksi (321 MPa) | 73.1 ksi (504 MPa) | 116.2 ksi (801 MPa) | 0.16 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 10.5 ksi (72 MPa) | 41.1 ksi (283 MPa) | 64.3 ksi (443 MPa) | 88.6 ksi (611 MPa) | 0.20 deg | 0.12 in (3.0 mm) |
| C1 pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 20.9 ksi (144 MPa) | 53.7 ksi (370 MPa) | 81.7 ksi (563 MPa) | 126.6 ksi (873 MPa) | 0.12 deg | 0.12 in (3.0 mm) |
| C1 pivot 2.75 bed4_t2 | 6,080 lb (27.0 kN) | 18.8 ksi (129 MPa) | 47.3 ksi (326 MPa) | 74.6 ksi (514 MPa) | 117.7 ksi (812 MPa) | 0.16 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 bed4_t4 | 6,080 lb (27.0 kN) | 18.8 ksi (129 MPa) | 47.3 ksi (326 MPa) | 74.6 ksi (514 MPa) | 117.7 ksi (812 MPa) | 0.16 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 bed4_t8 | 6,080 lb (27.0 kN) | 18.8 ksi (129 MPa) | 47.3 ksi (326 MPa) | 74.6 ksi (514 MPa) | 117.7 ksi (812 MPa) | 0.16 deg | 0.2 in (5.1 mm) |
| C1 pivot 2.75 pad | 6,080 lb (27.0 kN) | 21.5 ksi (148 MPa) | 35.3 ksi (244 MPa) | 53.1 ksi (366 MPa) | 87.9 ksi (606 MPa) | 0.26 deg | 0.2 in (5.1 mm) |
| C1 pivot 5.5 | 3,040 lb (13.5 kN) | 10.8 ksi (74 MPa) | 41.2 ksi (284 MPa) | 64.5 ksi (445 MPa) | 82.2 ksi (567 MPa) | 0.20 deg | 0.2 in (5.1 mm) |
| C1 pivot 5.5 | 6,080 lb (27.0 kN) | 21.5 ksi (148 MPa) | 53.0 ksi (365 MPa) | 82.3 ksi (568 MPa) | 128.1 ksi (883 MPa) | 0.13 deg | 0.2 in (5.1 mm) |
| C1A | 3,040 lb (13.5 kN) | 13.4 ksi (92 MPa) | 38.2 ksi (264 MPa) | 57.7 ksi (398 MPa) | 83.8 ksi (578 MPa) | 0.23 deg | 0.1 in (2.5 mm) |
| C1A | 6,080 lb (27.0 kN) | 26.8 ksi (184 MPa) | 52.6 ksi (362 MPa) | 76.3 ksi (526 MPa) | 114.5 ksi (789 MPa) | 0.09 deg | 0.1 in (2.5 mm) |
| C1A pivot 0 | 3,040 lb (13.5 kN) | 13.0 ksi (90 MPa) | 25.4 ksi (175 MPa) | 40.8 ksi (281 MPa) | 63.0 ksi (434 MPa) | 0.42 deg | 0.2 in (5.1 mm) |
| C1A pivot 0 | 6,080 lb (27.0 kN) | 26.0 ksi (179 MPa) | 33.4 ksi (230 MPa) | 50.7 ksi (350 MPa) | 81.6 ksi (563 MPa) | 0.29 deg | 0.2 in (5.1 mm) |
| C1A pivot 2.75 | 3,040 lb (13.5 kN) | 12.3 ksi (84 MPa) | 32.3 ksi (223 MPa) | 45.3 ksi (312 MPa) | 65.9 ksi (454 MPa) | 0.30 deg | 0.2 in (5.1 mm) |
| C1A pivot 2.75 | 6,080 lb (27.0 kN) | 18.4 ksi (127 MPa) | 44.1 ksi (304 MPa) | 66.6 ksi (459 MPa) | 92.2 ksi (636 MPa) | 0.17 deg | 0.15 in (3.8 mm) |
| C1A pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 11.3 ksi (78 MPa) | 31.7 ksi (218 MPa) | 45.6 ksi (314 MPa) | 65.5 ksi (451 MPa) | 0.31 deg | 0.2 in (5.1 mm) |
| C1A pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 22.7 ksi (156 MPa) | 41.6 ksi (287 MPa) | 62.9 ksi (434 MPa) | 90.7 ksi (625 MPa) | 0.20 deg | 0.2 in (5.1 mm) |
| C1A pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 8.8 ksi (61 MPa) | 37.3 ksi (257 MPa) | 52.4 ksi (361 MPa) | 75.8 ksi (523 MPa) | 0.23 deg | 0.12 in (3.0 mm) |
| C1A pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 17.6 ksi (121 MPa) | 49.7 ksi (343 MPa) | 73.5 ksi (507 MPa) | 104.6 ksi (721 MPa) | 0.14 deg | 0.12 in (3.0 mm) |
| C1A pivot 2.75 pad | 3,040 lb (13.5 kN) | 12.8 ksi (89 MPa) | 31.0 ksi (214 MPa) | 49.0 ksi (338 MPa) | 74.8 ksi (516 MPa) | 0.32 deg | 0.2 in (5.1 mm) |
| C1A pivot 2.75 pad | 6,080 lb (27.0 kN) | 25.6 ksi (177 MPa) | 43.5 ksi (300 MPa) | 61.9 ksi (427 MPa) | 97.6 ksi (673 MPa) | 0.15 deg | 0.2 in (5.1 mm) |
| C1A pivot 5.5 | 3,040 lb (13.5 kN) | 13.0 ksi (90 MPa) | 33.3 ksi (229 MPa) | 44.7 ksi (308 MPa) | 63.9 ksi (440 MPa) | 0.29 deg | 0.2 in (5.1 mm) |
| C1A pivot 5.5 | 6,080 lb (27.0 kN) | 26.0 ksi (179 MPa) | 44.9 ksi (310 MPa) | 66.0 ksi (455 MPa) | 88.1 ksi (607 MPa) | 0.17 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.16 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 14.4 ksi (99 MPa) | 18.4 ksi (127 MPa) | 21.2 ksi (146 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.16 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 20.3 ksi (140 MPa) | 27.6 ksi (191 MPa) | 37.5 ksi (258 MPa) | 0.88 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 0 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 9.7 ksi (67 MPa) | 13.6 ksi (94 MPa) | 18.0 ksi (124 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 0 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 15.6 ksi (107 MPa) | 18.6 ksi (128 MPa) | 26.1 ksi (180 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 2.75 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 17.7 ksi (122 MPa) | 20.8 ksi (143 MPa) | 22.0 ksi (152 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 2.75 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 25.1 ksi (173 MPa) | 35.2 ksi (243 MPa) | 41.6 ksi (287 MPa) | 0.53 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 5.5 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 20.4 ksi (140 MPa) | 21.8 ksi (151 MPa) | 22.6 ksi (156 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.16 pivot 5.5 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 33.2 ksi (229 MPa) | 40.8 ksi (281 MPa) | 43.6 ksi (301 MPa) | 0.31 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.74 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 14.6 ksi (101 MPa) | 18.0 ksi (124 MPa) | 19.4 ksi (134 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 20.4 ksi (141 MPa) | 27.8 ksi (191 MPa) | 35.6 ksi (246 MPa) | 1.07 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 0 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 9.8 ksi (68 MPa) | 14.3 ksi (99 MPa) | 17.8 ksi (123 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 0 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 15.6 ksi (107 MPa) | 18.8 ksi (130 MPa) | 27.1 ksi (187 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 2.75 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 17.8 ksi (123 MPa) | 19.8 ksi (137 MPa) | 20.1 ksi (138 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 2.75 | 6,080 lb (27.0 kN) | 13.3 ksi (91 MPa) | 24.6 ksi (170 MPa) | 32.6 ksi (225 MPa) | 35.3 ksi (244 MPa) | not reached | 0.15 in (3.8 mm) |
| C1AR pin 0.74 pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 18.2 ksi (126 MPa) | 19.9 ksi (137 MPa) | 20.1 ksi (138 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 26.8 ksi (185 MPa) | 35.5 ksi (245 MPa) | 38.6 ksi (266 MPa) | 0.53 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 7.4 ksi (51 MPa) | 16.8 ksi (116 MPa) | 18.3 ksi (126 MPa) | 18.3 ksi (126 MPa) | not reached | 0.12 in (3.0 mm) |
| C1AR pin 0.74 pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 14.7 ksi (101 MPa) | 25.0 ksi (172 MPa) | 32.8 ksi (226 MPa) | 35.3 ksi (244 MPa) | not reached | 0.12 in (3.0 mm) |
| C1AR pin 0.74 pivot 2.75 bed4_s2 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 27.4 ksi (189 MPa) | 35.9 ksi (247 MPa) | 38.8 ksi (267 MPa) | 0.51 deg | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 2.75 pad | 6,080 lb (27.0 kN) | 13.1 ksi (91 MPa) | 14.0 ksi (97 MPa) | 14.9 ksi (103 MPa) | 16.4 ksi (113 MPa) | not reached | 0.15 in (3.8 mm) |
| C1AR pin 0.74 pivot 5.5 | 3,040 lb (13.5 kN) | 7.7 ksi (53 MPa) | 20.0 ksi (138 MPa) | 20.4 ksi (141 MPa) | 20.2 ksi (139 MPa) | not reached | 0.2 in (5.1 mm) |
| C1AR pin 0.74 pivot 5.5 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 33.1 ksi (229 MPa) | 38.9 ksi (268 MPa) | 39.6 ksi (273 MPa) | 0.32 deg | 0.2 in (5.1 mm) |
| C1R pin 0.16 | 3,040 lb (13.5 kN) | 7.9 ksi (54 MPa) | 12.0 ksi (83 MPa) | 16.6 ksi (114 MPa) | 20.4 ksi (141 MPa) | not reached | 0.15 in (3.8 mm) |
| C1R pin 0.16 | 6,080 lb (27.0 kN) | 15.7 ksi (108 MPa) | 17.5 ksi (121 MPa) | 23.2 ksi (160 MPa) | 32.8 ksi (226 MPa) | not reached | 0.15 in (3.8 mm) |
| C1R pin 0.16 head 0 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.5 ksi (120 MPa) | 18.2 ksi (125 MPa) | 18.9 ksi (130 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 0 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 8.8 ksi (61 MPa) | 11.2 ksi (77 MPa) | 15.3 ksi (105 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 0 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.4 ksi (120 MPa) | 18.1 ksi (125 MPa) | 21.0 ksi (145 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 2.75 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 15.0 ksi (104 MPa) | 19.0 ksi (131 MPa) | 21.3 ksi (147 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 2.75 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 20.6 ksi (142 MPa) | 29.2 ksi (201 MPa) | 37.9 ksi (262 MPa) | 0.84 deg | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 5.5 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 18.3 ksi (126 MPa) | 21.0 ksi (145 MPa) | 22.1 ksi (153 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot 5.5 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 27.2 ksi (188 MPa) | 36.4 ksi (251 MPa) | 42.1 ksi (290 MPa) | 0.48 deg | 0.2 in (5.1 mm) |
| C1R pin 0.16 pivot bar | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.5 ksi (120 MPa) | 18.1 ksi (125 MPa) | 18.6 ksi (129 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 | 3,040 lb (13.5 kN) | 7.9 ksi (54 MPa) | 12.1 ksi (83 MPa) | 16.4 ksi (113 MPa) | 18.1 ksi (125 MPa) | not reached | 0.15 in (3.8 mm) |
| C1R pin 0.74 | 6,080 lb (27.0 kN) | 15.7 ksi (108 MPa) | 17.5 ksi (121 MPa) | 23.1 ksi (160 MPa) | 30.7 ksi (212 MPa) | not reached | 0.15 in (3.8 mm) |
| C1R pin 0.74 head 0 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.5 ksi (120 MPa) | 18.3 ksi (126 MPa) | 19.7 ksi (136 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 0 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 8.8 ksi (61 MPa) | 11.4 ksi (78 MPa) | 14.8 ksi (102 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 0 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.5 ksi (121 MPa) | 18.3 ksi (126 MPa) | 20.9 ksi (144 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 15.0 ksi (104 MPa) | 18.0 ksi (124 MPa) | 18.5 ksi (127 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 | 6,080 lb (27.0 kN) | 15.7 ksi (108 MPa) | 21.6 ksi (149 MPa) | 30.1 ksi (207 MPa) | 35.3 ksi (243 MPa) | not reached | 0.15 in (3.8 mm) |
| C1R pin 0.74 pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 15.3 ksi (105 MPa) | 18.0 ksi (124 MPa) | 18.5 ksi (127 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 21.0 ksi (145 MPa) | 29.1 ksi (201 MPa) | 34.3 ksi (236 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 8.8 ksi (61 MPa) | 14.9 ksi (103 MPa) | 17.7 ksi (122 MPa) | 17.8 ksi (123 MPa) | not reached | 0.12 in (3.0 mm) |
| C1R pin 0.74 pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 17.4 ksi (120 MPa) | 20.5 ksi (141 MPa) | 28.5 ksi (196 MPa) | 33.2 ksi (229 MPa) | not reached | 0.12 in (3.0 mm) |
| C1R pin 0.74 pivot 2.75 bed4_s2 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 21.2 ksi (146 MPa) | 29.3 ksi (202 MPa) | 34.5 ksi (238 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 fine | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 15.0 ksi (104 MPa) | 18.0 ksi (124 MPa) | 18.6 ksi (128 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 2.75 fine | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 20.6 ksi (142 MPa) | 28.6 ksi (197 MPa) | 34.2 ksi (236 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 5.5 | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 18.0 ksi (124 MPa) | 19.1 ksi (132 MPa) | 18.6 ksi (128 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 5.5 | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 27.1 ksi (187 MPa) | 34.2 ksi (236 MPa) | 36.2 ksi (250 MPa) | 0.73 deg | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 5.5 fine | 3,040 lb (13.5 kN) | 8.9 ksi (61 MPa) | 18.0 ksi (124 MPa) | 19.2 ksi (132 MPa) | 18.8 ksi (129 MPa) | not reached | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot 5.5 fine | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 27.1 ksi (187 MPa) | 34.3 ksi (237 MPa) | 36.5 ksi (251 MPa) | 0.69 deg | 0.2 in (5.1 mm) |
| C1R pin 0.74 pivot bar | 6,080 lb (27.0 kN) | 17.7 ksi (122 MPa) | 17.5 ksi (121 MPa) | 18.3 ksi (126 MPa) | 19.7 ksi (136 MPa) | not reached | 0.2 in (5.1 mm) |
| J1 pivot 0 | 1,300 lb (5.8 kN) | 6.4 ksi (44 MPa) | 20.7 ksi (143 MPa) | 35.7 ksi (246 MPa) | 62.6 ksi (431 MPa) | 0.51 deg | 0.15 in (3.8 mm) |
| J1 pivot 3.625 | 1,300 lb (5.8 kN) | 6.4 ksi (44 MPa) | 30.1 ksi (208 MPa) | 49.9 ksi (344 MPa) | 72.7 ksi (501 MPa) | 0.32 deg | 0.15 in (3.8 mm) |
| J1 pivot 3.625 | 5,080 lb (22.6 kN) | 28.6 ksi (197 MPa) | 53.5 ksi (369 MPa) | 81.3 ksi (561 MPa) | 129.4 ksi (892 MPa) | 0.09 deg | 0.125 in (3.2 mm) |
| J1 pivot 3.625 bed2 | 1,300 lb (5.8 kN) | 7.2 ksi (49 MPa) | 32.1 ksi (221 MPa) | 53.4 ksi (368 MPa) | 74.4 ksi (513 MPa) | 0.29 deg | 0.2 in (5.1 mm) |
| J1 pivot 3.625 bed2 | 5,080 lb (22.6 kN) | 28.0 ksi (193 MPa) | 49.6 ksi (342 MPa) | 77.8 ksi (536 MPa) | 125.6 ksi (866 MPa) | 0.13 deg | 0.2 in (5.1 mm) |
| J1 pivot 3.625 bed4 | 1,300 lb (5.8 kN) | 7.0 ksi (48 MPa) | 33.4 ksi (230 MPa) | 55.4 ksi (382 MPa) | 75.1 ksi (518 MPa) | 0.28 deg | 0.2 in (5.1 mm) |
| J1 pivot 3.625 bed4 | 5,080 lb (22.6 kN) | 27.8 ksi (191 MPa) | 57.7 ksi (398 MPa) | 88.1 ksi (608 MPa) | 138.7 ksi (956 MPa) | 0.08 deg | 0.12 in (3.0 mm) |
| J1 pivot 3.625 loose | 1,300 lb (5.8 kN) | 4.7 ksi (33 MPa) | 19.3 ksi (133 MPa) | 21.5 ksi (148 MPa) | 22.3 ksi (154 MPa) | not reached | 0.2 in (5.1 mm) |
| J1 pivot 3.625 loose | 5,080 lb (22.6 kN) | 18.4 ksi (127 MPa) | 38.3 ksi (264 MPa) | 58.0 ksi (400 MPa) | 75.8 ksi (523 MPa) | 0.22 deg | 0.2 in (5.1 mm) |
| J1 pivot 7.25 | 1,300 lb (5.8 kN) | 6.4 ksi (44 MPa) | 37.6 ksi (259 MPa) | 61.7 ksi (425 MPa) | 76.8 ksi (530 MPa) | 0.24 deg | 0.15 in (3.8 mm) |
| J1-C pivot 3.625 | 1,300 lb (5.8 kN) | 3.5 ksi (24 MPa) | 23.7 ksi (163 MPa) | 35.3 ksi (243 MPa) | 47.2 ksi (325 MPa) | 0.52 deg | 0.15 in (3.8 mm) |
| J1-C pivot 3.625 | 5,080 lb (22.6 kN) | 15.9 ksi (109 MPa) | 40.6 ksi (280 MPa) | 62.7 ksi (432 MPa) | 83.9 ksi (579 MPa) | 0.20 deg | 0.125 in (3.2 mm) |
| J1-C pivot 3.625 bed2 | 1,300 lb (5.8 kN) | 4.0 ksi (27 MPa) | 26.9 ksi (186 MPa) | 37.5 ksi (258 MPa) | 50.6 ksi (349 MPa) | 0.46 deg | 0.2 in (5.1 mm) |
| J1-C pivot 3.625 bed2 | 5,080 lb (22.6 kN) | 15.4 ksi (107 MPa) | 40.3 ksi (278 MPa) | 62.9 ksi (434 MPa) | 80.7 ksi (557 MPa) | 0.21 deg | 0.2 in (5.1 mm) |
| J1-C pivot 3.625 bed4 | 1,300 lb (5.8 kN) | 3.9 ksi (27 MPa) | 29.0 ksi (200 MPa) | 38.8 ksi (267 MPa) | 52.6 ksi (362 MPa) | 0.43 deg | 0.2 in (5.1 mm) |
| J1-C pivot 3.625 bed4 | 5,080 lb (22.6 kN) | 16.2 ksi (112 MPa) | 49.8 ksi (343 MPa) | 74.6 ksi (514 MPa) | 90.8 ksi (626 MPa) | 0.15 deg | 0.12 in (3.0 mm) |
| J1-C pivot 3.625 loose | 1,300 lb (5.8 kN) | 2.8 ksi (19 MPa) | 13.3 ksi (92 MPa) | 14.1 ksi (97 MPa) | 14.4 ksi (99 MPa) | not reached | 0.2 in (5.1 mm) |
| J1-C pivot 3.625 loose | 5,080 lb (22.6 kN) | 10.9 ksi (75 MPa) | 29.5 ksi (203 MPa) | 43.1 ksi (297 MPa) | 51.4 ksi (354 MPa) | 0.35 deg | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 | 1,300 lb (5.8 kN) | 2.7 ksi (18 MPa) | 12.8 ksi (88 MPa) | 13.1 ksi (90 MPa) | 13.2 ksi (91 MPa) | not reached | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 | 5,080 lb (22.6 kN) | 10.4 ksi (72 MPa) | 30.2 ksi (208 MPa) | 43.1 ksi (297 MPa) | 49.4 ksi (340 MPa) | 0.34 deg | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 bed4 | 1,300 lb (5.8 kN) | 2.7 ksi (18 MPa) | 12.8 ksi (88 MPa) | 13.1 ksi (90 MPa) | 13.2 ksi (91 MPa) | not reached | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 bed4 | 5,080 lb (22.6 kN) | 11.0 ksi (76 MPa) | 40.7 ksi (280 MPa) | 51.2 ksi (353 MPa) | 54.8 ksi (378 MPa) | 0.20 deg | 0.12 in (3.0 mm) |
| J1-CL pivot 3.625 mu74 | 1,300 lb (5.8 kN) | 2.7 ksi (18 MPa) | 12.8 ksi (88 MPa) | 13.1 ksi (90 MPa) | 13.2 ksi (91 MPa) | not reached | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 mu74 | 5,080 lb (22.6 kN) | 10.4 ksi (72 MPa) | 30.2 ksi (208 MPa) | 43.2 ksi (298 MPa) | 49.4 ksi (341 MPa) | 0.34 deg | 0.2 in (5.1 mm) |
| J1-CL pivot 3.625 pad | 1,300 lb (5.8 kN) | 2.7 ksi (19 MPa) | 14.7 ksi (101 MPa) | 15.7 ksi (108 MPa) | 15.8 ksi (109 MPa) | not reached | 0.2 in (5.1 mm) |
| J1L pivot 3.625 | 1,300 lb (5.8 kN) | 4.7 ksi (32 MPa) | 21.3 ksi (147 MPa) | 23.7 ksi (163 MPa) | 24.4 ksi (168 MPa) | not reached | 0.2 in (5.1 mm) |
| J1L pivot 3.625 | 5,080 lb (22.6 kN) | 19.1 ksi (132 MPa) | 44.9 ksi (310 MPa) | 68.3 ksi (471 MPa) | 90.0 ksi (620 MPa) | 0.17 deg | 0.15 in (3.8 mm) |
| J1L pivot 3.625 bed4 | 1,300 lb (5.8 kN) | 4.7 ksi (32 MPa) | 22.0 ksi (151 MPa) | 23.7 ksi (164 MPa) | 24.4 ksi (168 MPa) | not reached | 0.2 in (5.1 mm) |
| J1L pivot 3.625 bed4 | 5,080 lb (22.6 kN) | 18.1 ksi (125 MPa) | 46.7 ksi (322 MPa) | 69.7 ksi (481 MPa) | 87.6 ksi (604 MPa) | 0.16 deg | 0.12 in (3.0 mm) |
| J1L pivot 3.625 mu74 | 1,300 lb (5.8 kN) | 4.7 ksi (32 MPa) | 21.4 ksi (147 MPa) | 23.7 ksi (163 MPa) | 24.4 ksi (168 MPa) | not reached | 0.2 in (5.1 mm) |
| J1L pivot 3.625 mu74 | 5,080 lb (22.6 kN) | 18.3 ksi (126 MPa) | 41.0 ksi (282 MPa) | 63.0 ksi (434 MPa) | 84.1 ksi (580 MPa) | 0.20 deg | 0.2 in (5.1 mm) |
| J1L pivot 3.625 pad | 1,300 lb (5.8 kN) | 4.6 ksi (32 MPa) | 19.5 ksi (134 MPa) | 26.4 ksi (182 MPa) | 28.1 ksi (194 MPa) | not reached | 0.2 in (5.1 mm) |
| J1L pivot 3.625 ss | 5,080 lb (22.6 kN) | 18.3 ksi (126 MPa) | 41.0 ksi (282 MPa) | 62.9 ksi (434 MPa) | 84.0 ksi (579 MPa) | 0.20 deg | 0.2 in (5.1 mm) |
| S1 | 3,040 lb (13.5 kN) | 6.2 ksi (43 MPa) | 33.2 ksi (229 MPa) | 49.6 ksi (342 MPa) | 65.9 ksi (455 MPa) | 0.28 deg | 0.1 in (2.5 mm) |
| S1 | 6,080 lb (27.0 kN) | 12.4 ksi (85 MPa) | 42.2 ksi (291 MPa) | 66.3 ksi (457 MPa) | 97.6 ksi (673 MPa) | 0.20 deg | 0.1 in (2.5 mm) |
| S1 pivot 0 | 3,040 lb (13.5 kN) | 7.0 ksi (48 MPa) | 27.7 ksi (191 MPa) | 43.7 ksi (302 MPa) | 58.7 ksi (405 MPa) | 0.37 deg | 0.2 in (5.1 mm) |
| S1 pivot 0 | 6,080 lb (27.0 kN) | 14.0 ksi (97 MPa) | 33.7 ksi (233 MPa) | 55.3 ksi (381 MPa) | 87.0 ksi (600 MPa) | 0.28 deg | 0.2 in (5.1 mm) |
| S1 pivot 2.75 | 3,040 lb (13.5 kN) | 6.7 ksi (46 MPa) | 30.4 ksi (210 MPa) | 45.1 ksi (311 MPa) | 59.9 ksi (413 MPa) | 0.34 deg | 0.2 in (5.1 mm) |
| S1 pivot 2.75 | 6,080 lb (27.0 kN) | 10.7 ksi (74 MPa) | 43.3 ksi (298 MPa) | 62.4 ksi (430 MPa) | 92.6 ksi (639 MPa) | 0.19 deg | 0.15 in (3.8 mm) |
| S1 pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 6.4 ksi (44 MPa) | 31.5 ksi (217 MPa) | 46.1 ksi (318 MPa) | 59.8 ksi (412 MPa) | 0.32 deg | 0.2 in (5.1 mm) |
| S1 pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 12.9 ksi (89 MPa) | 43.0 ksi (297 MPa) | 62.9 ksi (434 MPa) | 91.4 ksi (630 MPa) | 0.19 deg | 0.2 in (5.1 mm) |
| S1 pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 5.3 ksi (36 MPa) | 36.2 ksi (250 MPa) | 53.1 ksi (366 MPa) | 68.0 ksi (469 MPa) | 0.25 deg | 0.12 in (3.0 mm) |
| S1 pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 10.5 ksi (72 MPa) | 51.0 ksi (351 MPa) | 72.3 ksi (498 MPa) | 105.5 ksi (728 MPa) | 0.14 deg | 0.12 in (3.0 mm) |
| S1 pivot 2.75 pad | 3,040 lb (13.5 kN) | 7.2 ksi (50 MPa) | 31.8 ksi (219 MPa) | 48.9 ksi (337 MPa) | 59.2 ksi (408 MPa) | 0.30 deg | 0.2 in (5.1 mm) |
| S1 pivot 5.5 | 3,040 lb (13.5 kN) | 7.0 ksi (48 MPa) | 30.6 ksi (211 MPa) | 44.3 ksi (306 MPa) | 58.9 ksi (406 MPa) | 0.34 deg | 0.2 in (5.1 mm) |
| S1 pivot 5.5 | 6,080 lb (27.0 kN) | 14.0 ksi (97 MPa) | 43.8 ksi (302 MPa) | 60.9 ksi (420 MPa) | 86.6 ksi (597 MPa) | 0.18 deg | 0.2 in (5.1 mm) |
| S1R pin 0.16 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 10.8 ksi (74 MPa) | 13.3 ksi (92 MPa) | 14.7 ksi (101 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 16.3 ksi (112 MPa) | 21.9 ksi (151 MPa) | 27.1 ksi (187 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 0 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 8.4 ksi (58 MPa) | 11.3 ksi (78 MPa) | 13.5 ksi (93 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 0 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 11.7 ksi (80 MPa) | 16.1 ksi (111 MPa) | 22.2 ksi (153 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 2.75 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 13.0 ksi (90 MPa) | 14.4 ksi (99 MPa) | 15.1 ksi (104 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 2.75 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 20.2 ksi (140 MPa) | 26.0 ksi (179 MPa) | 28.8 ksi (199 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 5.5 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 14.2 ksi (98 MPa) | 15.0 ksi (103 MPa) | 15.4 ksi (106 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.16 pivot 5.5 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 24.8 ksi (171 MPa) | 28.3 ksi (195 MPa) | 29.9 ksi (206 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 10.9 ksi (75 MPa) | 13.0 ksi (90 MPa) | 13.5 ksi (93 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 16.4 ksi (113 MPa) | 21.8 ksi (150 MPa) | 25.6 ksi (176 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 0 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 8.5 ksi (59 MPa) | 11.6 ksi (80 MPa) | 13.0 ksi (89 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 0 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 11.7 ksi (81 MPa) | 16.5 ksi (114 MPa) | 22.3 ksi (154 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 2.75 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 13.0 ksi (90 MPa) | 13.8 ksi (95 MPa) | 13.9 ksi (96 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 2.75 | 6,080 lb (27.0 kN) | 8.1 ksi (56 MPa) | 22.0 ksi (152 MPa) | 26.7 ksi (184 MPa) | 28.0 ksi (193 MPa) | not reached | 0.15 in (3.8 mm) |
| S1R pin 0.74 pivot 2.75 bed2 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 13.1 ksi (91 MPa) | 13.8 ksi (95 MPa) | 13.9 ksi (96 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 2.75 bed2 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 21.1 ksi (146 MPa) | 25.7 ksi (177 MPa) | 26.9 ksi (186 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 2.75 bed4 | 3,040 lb (13.5 kN) | 4.4 ksi (30 MPa) | 12.3 ksi (85 MPa) | 13.0 ksi (90 MPa) | 13.0 ksi (89 MPa) | not reached | 0.12 in (3.0 mm) |
| S1R pin 0.74 pivot 2.75 bed4 | 6,080 lb (27.0 kN) | 8.8 ksi (60 MPa) | 20.0 ksi (138 MPa) | 24.1 ksi (166 MPa) | 25.2 ksi (174 MPa) | not reached | 0.12 in (3.0 mm) |
| S1R pin 0.74 pivot 2.75 bed4_s2 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 21.5 ksi (148 MPa) | 25.8 ksi (178 MPa) | 27.0 ksi (186 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 5.5 | 3,040 lb (13.5 kN) | 4.5 ksi (31 MPa) | 13.9 ksi (96 MPa) | 14.1 ksi (97 MPa) | 13.9 ksi (96 MPa) | not reached | 0.2 in (5.1 mm) |
| S1R pin 0.74 pivot 5.5 | 6,080 lb (27.0 kN) | 8.9 ksi (61 MPa) | 24.7 ksi (170 MPa) | 27.1 ksi (187 MPa) | 27.4 ksi (189 MPa) | not reached | 0.2 in (5.1 mm) |
| X1 pivot 0 | 3,040 lb (13.5 kN) | 6.5 ksi (45 MPa) | 25.9 ksi (178 MPa) | 31.6 ksi (218 MPa) | 34.0 ksi (235 MPa) | not reached | 0.15 in (3.8 mm) |
| X1 pivot 0 pad | 6,080 lb (27.0 kN) | 15.0 ksi (103 MPa) | 31.5 ksi (218 MPa) | 47.4 ksi (327 MPa) | 58.7 ksi (405 MPa) | 0.31 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 | 3,040 lb (13.5 kN) | 6.5 ksi (45 MPa) | 26.8 ksi (185 MPa) | 28.2 ksi (195 MPa) | 36.5 ksi (251 MPa) | 0.98 deg | 0.15 in (3.8 mm) |
| X1 pivot 2.75 | 6,080 lb (27.0 kN) | 12.8 ksi (88 MPa) | 42.0 ksi (290 MPa) | 52.0 ksi (359 MPa) | 53.6 ksi (369 MPa) | 0.19 deg | 0.125 in (3.2 mm) |
| X1 pivot 2.75 btn75 | 6,080 lb (27.0 kN) | 12.4 ksi (85 MPa) | 28.6 ksi (197 MPa) | 41.5 ksi (286 MPa) | 63.2 ksi (436 MPa) | 0.39 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 btn75_g16 | 6,080 lb (27.0 kN) | 12.4 ksi (85 MPa) | 28.5 ksi (196 MPa) | 40.5 ksi (279 MPa) | 59.2 ksi (408 MPa) | 0.40 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 head 0.1 pad_btn75_w10 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 25.0 ksi (172 MPa) | 33.8 ksi (233 MPa) | 48.6 ksi (335 MPa) | 0.56 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad | 3,040 lb (13.5 kN) | 7.5 ksi (52 MPa) | 25.5 ksi (176 MPa) | 27.4 ksi (189 MPa) | 31.8 ksi (219 MPa) | 1.22 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad | 6,080 lb (27.0 kN) | 14.1 ksi (97 MPa) | 42.4 ksi (292 MPa) | 55.6 ksi (383 MPa) | 59.1 ksi (407 MPa) | 0.19 deg | 0.15 in (3.8 mm) |
| X1 pivot 2.75 pad2 | 6,080 lb (27.0 kN) | 15.0 ksi (103 MPa) | 39.8 ksi (274 MPa) | 52.9 ksi (365 MPa) | 56.3 ksi (388 MPa) | 0.21 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_bed4 | 6,080 lb (27.0 kN) | 12.5 ksi (86 MPa) | 44.5 ksi (307 MPa) | 54.7 ksi (377 MPa) | 56.4 ksi (389 MPa) | 0.17 deg | 0.12 in (3.0 mm) |
| X1 pivot 2.75 pad_btn50 | 6,080 lb (27.0 kN) | 15.6 ksi (107 MPa) | 21.1 ksi (146 MPa) | 30.2 ksi (208 MPa) | 47.4 ksi (327 MPa) | 0.66 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_btn75 | 3,040 lb (13.5 kN) | 7.6 ksi (53 MPa) | 16.8 ksi (116 MPa) | 24.6 ksi (170 MPa) | 38.3 ksi (264 MPa) | 0.91 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_btn75 | 6,080 lb (27.0 kN) | 15.4 ksi (106 MPa) | 23.1 ksi (159 MPa) | 32.0 ksi (221 MPa) | 48.7 ksi (336 MPa) | 0.62 deg | 0.15 in (3.8 mm) |
| X1 pivot 2.75 pad_btn75_g | 3,040 lb (13.5 kN) | 7.6 ksi (53 MPa) | 11.8 ksi (82 MPa) | 12.1 ksi (83 MPa) | 12.3 ksi (85 MPa) | not reached | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_btn75_g | 6,080 lb (27.0 kN) | 15.4 ksi (106 MPa) | 22.4 ksi (155 MPa) | 24.2 ksi (167 MPa) | 25.9 ksi (179 MPa) | not reached | 0.15 in (3.8 mm) |
| X1 pivot 2.75 pad_btn75_g16 | 3,040 lb (13.5 kN) | 7.6 ksi (53 MPa) | 16.5 ksi (114 MPa) | 23.7 ksi (163 MPa) | 34.2 ksi (236 MPa) | 1.12 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_btn75_g16 | 6,080 lb (27.0 kN) | 15.3 ksi (105 MPa) | 25.1 ksi (173 MPa) | 33.8 ksi (233 MPa) | 49.6 ksi (342 MPa) | 0.57 deg | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_g | 3,040 lb (13.5 kN) | 7.5 ksi (52 MPa) | 19.8 ksi (137 MPa) | 28.1 ksi (194 MPa) | 32.5 ksi (224 MPa) | not reached | 0.2 in (5.1 mm) |
| X1 pivot 2.75 pad_g | 6,080 lb (27.0 kN) | 15.0 ksi (103 MPa) | 30.0 ksi (207 MPa) | 39.7 ksi (274 MPa) | 54.6 ksi (376 MPa) | 0.41 deg | 0.2 in (5.1 mm) |
| X1 pivot 5.5 | 3,040 lb (13.5 kN) | 6.5 ksi (45 MPa) | 28.2 ksi (194 MPa) | 38.1 ksi (262 MPa) | 41.7 ksi (287 MPa) | 0.44 deg | 0.15 in (3.8 mm) |
| X1 pivot 5.5 pad | 6,080 lb (27.0 kN) | 15.0 ksi (103 MPa) | 43.6 ksi (301 MPa) | 50.6 ksi (349 MPa) | 68.5 ksi (472 MPa) | 0.17 deg | 0.2 in (5.1 mm) |
| X2 pivot 2.75 | 3,040 lb (13.5 kN) | 3.5 ksi (24 MPa) | 15.9 ksi (109 MPa) | 15.5 ksi (107 MPa) | 15.2 ksi (105 MPa) | not reached | 0.15 in (3.8 mm) |
| X2 pivot 2.75 | 6,080 lb (27.0 kN) | 7.0 ksi (48 MPa) | 29.1 ksi (201 MPa) | 31.4 ksi (217 MPa) | 30.1 ksi (208 MPa) | not reached | 0.15 in (3.8 mm) |
| X2 pivot 2.75 pad | 3,040 lb (13.5 kN) | 4.8 ksi (33 MPa) | 16.3 ksi (112 MPa) | 15.8 ksi (109 MPa) | 15.4 ksi (106 MPa) | not reached | 0.2 in (5.1 mm) |
| X2 pivot 2.75 pad | 6,080 lb (27.0 kN) | 9.7 ksi (67 MPa) | 29.6 ksi (204 MPa) | 32.3 ksi (223 MPa) | 30.9 ksi (213 MPa) | not reached | 0.2 in (5.1 mm) |
| X2 pivot 2.75 pad_bed4 | 6,080 lb (27.0 kN) | 9.2 ksi (63 MPa) | 30.3 ksi (209 MPa) | 31.6 ksi (218 MPa) | 30.2 ksi (208 MPa) | not reached | 0.12 in (3.0 mm) |

A slope of 1/8 in per foot is 0.6 deg. The stack is held upright and the steel is kept elastic, so stresses over 36 ksi (248 MPa) only show how fast the stress climbs.

## Wood crushing across the grain (case f15)

| case | lumber | hand allowable (area x Fc_perp) | load where the squeeze curve bends | bend / hand allowable | 3-times load (margin only) | steel plate first yields | largest load run | mesh |
|---|---|---|---|---|---|---|---|---|
| two 4x4s crossed | dry | 6,921 lb (30.8 kN) | 12,130 lb (54.0 kN) | 1.75 | 12,410 lb (55.2 kN) |  | 13,840 lb (61.6 kN) | 0.125 in (3.2 mm) |
| two 4x4s crossed | wet | 4,637 lb (20.6 kN) | 8,120 lb (36.1 kN) | 1.75 | 8,260 lb (36.7 kN) |  | 9,270 lb (41.2 kN) | 0.125 in (3.2 mm) |
| 4x4 post on a 4x6 header | wet | 5,134 lb (22.8 kN) | 10,370 lb (46.1 kN) | 2.02 | 11,560 lb (51.4 kN) |  | 12,840 lb (57.1 kN) | 0.125 in (3.2 mm) |
| 4x4 post on a 4x6 header, 3-1/2 x 7-1/2 x 3/8 in (89 x 191 x 9.5 mm) plate | wet | 9,937 lb (44.2 kN) | 18,490 lb (82.2 kN) | 1.86 | 20,240 lb (90.0 kN) | 18,460 lb (82.1 kN) | 24,840 lb (110.5 kN) | 0.125 in (3.2 mm) |
| C1 base on a layer of 4x4s | wet | 6,057 lb (26.9 kN) | 15,180 lb (67.5 kN) | 2.51 | 17,990 lb (80.0 kN) |  | 24,230 lb (107.8 kN) | 0.15 in (3.8 mm) |
| C1 base on a layer of 4x4s, 6 x 6 x 3/8 in (152 x 152 x 9.5 mm) plate | wet | 13,628 lb (60.6 kN) | 30,340 lb (135.0 kN) | 2.23 | 33,170 lb (147.5 kN) | 36,260 lb (161.3 kN) | 40,880 lb (181.8 kN) | 0.15 in (3.8 mm) |

The hand allowable is the design value; the wood's mean crushing stress is 1.67 times it, so a bend near that multiple is what the hand check expects. The wood is taken isotropic at its across-grain values (`docs/methods.md`, section 5); the layer under the jack is a closed layer of loose pieces with a joint under the jack's center (cribs: [`docs/site_kit.md`](site_kit.md)). In the jack-on-a-crib rows the load is on part of the wood's face; an isotropic plastic material carries such a load at about three times its crushing stress, which wood across the grain is not known to do, so those rows do not raise the hand allowable.

## A crib of 4x4s out of level with a side load (case f17)

| crib | height | hardest crossing, share of the load: solid model | hand check | crossings that lift | allowable by the wet bearing of the hardest crossing: solid / hand | mesh |
|---|---|---|---|---|---|---|
| long crib, 8 layers | 28 in (711 mm) | 0.308 | 0.319 | 0 of 28 | 15,051 lb (67.0 kN) / 14,528 lb (64.6 kN) | 1 in (25.4 mm) |
| long crib, 12 layers | 42 in (1067 mm) | 0.338 | 0.350 | 0 of 44 | 13,716 lb (61.0 kN) / 13,251 lb (58.9 kN) | 1 in (25.4 mm) |
| short crib, 4 layers | 14 in (356 mm) | 0.285 | 0.309 | 0 of 12 | 16,294 lb (72.5 kN) / 15,000 lb (66.7 kN) | 0.5 in (12.7 mm) |
| short crib, 8 layers | 28 in (711 mm) | 0.340 | 0.368 | 0 of 28 | 13,655 lb (60.7 kN) / 12,591 lb (56.0 kN) | 1 in (25.4 mm) |
| short crib, 12 layers | 42 in (1067 mm) | 0.398 | 0.427 | 0 of 44 | 11,654 lb (51.8 kN) / 10,849 lb (48.3 kN) | 0.7 in (17.8 mm) |

The crib stands 2 deg out of level with a side load of 2 % of the load, on a 6 x 6 x 3/8 in (152 x 152 x 9.5 mm) seat; the layers rest on each other through contact at the crossings and can lift. The hand check (cribs: [`docs/site_kit.md`](site_kit.md)) gives the hardest crossing P/4 x (1 + offset / half the crossing spacing).

Pushed sideways at the seat with the load held (case f17, push mode), the side force as a share of the load:

| crib | load | side force / load at the knee: solid model | to slide a layer (friction 0.4*) | to tip about the base's edge | the same with the knee's travel taken off | seat travel at the knee | pushed to | side force / load at the end | run |
|---|---|---|---|---|---|---|---|---|---|
| long crib, 8 layers, along the base pieces | 6,080 lb (27.0 kN) | 0.249 | 0.40 | 0.254 | 0.244 | 0.31 in (7.9 mm) | 1.00 of 1 in (25 mm) | 0.255 | base |
| long crib, 10 layers, along the base pieces | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.22 of 1 in (5 mm) | 0.173 | none |
| long crib, 12 layers, along the base pieces | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.25 of 1 in (6 mm) | 0.146 | none |
| short crib, 4 layers, along the base pieces | 6,080 lb (27.0 kN) | 0.389 | 0.40 | 0.357 | 0.345 | 0.17 in (4.2 mm) | 1.00 of 1 in (25 mm) | 0.366 | base |
| short crib, 8 layers, along the base pieces | 6,080 lb (27.0 kN) | 0.151 | 0.40 | 0.179 | 0.173 | 0.18 in (4.6 mm) | 3.00 of 3 in (76 mm) | 0.283 | base |
| short crib, 12 layers, along the base pieces | 6,080 lb (27.0 kN) | 0.091 | 0.40 | 0.119 | 0.111 | 0.34 in (8.7 mm) | 3.00 of 3 in (76 mm) | 0.163 | base |
| long crib, 8 layers, along the base pieces, springs 0.5 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.254 | - | - | 0.16 of 1 in (4 mm) | 0.194 | none |
| long crib, 8 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.252 | 0.40 | 0.254 | 0.244 | 0.31 in (7.9 mm) | 0.47 of 1 in (12 mm) | 0.254 | none |
| long crib, 8 layers, along the base pieces, load 14,528 lb | 14,528 lb (64.6 kN) | no knee reached | 0.40 | 0.254 | - | - | 0.34 of 1 in (9 mm) | 0.178 | none |
| long crib, 8 layers, across the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.254 | - | - | 0.14 of 1 in (4 mm) | 0.190 | none |
| long crib, 8 layers, along the base pieces, springs 15 lb/in | 6,080 lb (27.0 kN) | 0.251 | 0.40 | 0.254 | 0.244 | 0.31 in (7.9 mm) | 1.00 of 1 in (25 mm) | 0.263 | base |
| long crib, 8 layers, along the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.254 | - | - | 0.20 of 1 in (5 mm) | 0.224 | none |
| long crib, 8 layers, along the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | 0.282 | 0.40 | 0.254 | 0.244 | 0.31 in (7.9 mm) | 1.00 of 1 in (25 mm) | 0.371 | base |
| long crib, 10 layers, along the base pieces, springs 0.5 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.22 of 1 in (5 mm) | 0.173 | none |
| long crib, 10 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.22 of 1 in (5 mm) | 0.175 | none |
| long crib, 10 layers, across the base pieces | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.27 of 1 in (7 mm) | 0.186 | none |
| long crib, 10 layers, along the base pieces, springs 15 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.20 of 1 in (5 mm) | 0.167 | none |
| long crib, 10 layers, along the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.20 of 1 in (5 mm) | 0.174 | time limit |
| long crib, 10 layers, across the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 0.24 of 1 in (6 mm) | 0.192 | none |
| long crib, 10 layers, along the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.208 | - | - | 1.00 of 1 in (25 mm) | 0.342 | base |
| long crib, 12 layers, along the base pieces, with the pieces' own weight, finer crossings | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.26 of 0.8 in (7 mm) | 0.149 | none |
| long crib, 12 layers, along the base pieces, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.140 | 0.40 | 0.176 | 0.171 | 0.24 in (6.0 mm) | 1.00 of 1 in (25 mm) | 0.160 | small_step |
| long crib, 12 layers, along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.24 of 1 in (6 mm) | 0.143 | time limit |
| long crib, 12 layers, along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.36 of 1 in (9 mm) | 0.130 | none |
| long crib, 12 layers, along the base pieces, springs 1.5 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.26 of 1 in (6 mm) | 0.146 | none |
| long crib, 12 layers, along the base pieces, load 3,040 lb | 3,040 lb (13.5 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.13 of 1 in (3 mm) | 0.149 | none |
| long crib, 12 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.26 of 1 in (6 mm) | 0.149 | none |
| long crib, 12 layers, along the base pieces, load 13,251 lb | 13,251 lb (58.9 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.54 of 1 in (14 mm) | 0.138 | none |
| long crib, 12 layers, across the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.28 of 1 in (7 mm) | 0.155 | none |
| long crib, 12 layers, across the base pieces | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.28 of 1 in (7 mm) | 0.152 | none |
| long crib, 12 layers, along the base pieces, springs 15 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.24 of 1 in (6 mm) | 0.145 | time limit |
| long crib, 12 layers, along the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | 0.177 | 0.40 | 0.176 | 0.168 | 0.34 in (8.8 mm) | 1.00 of 1 in (25 mm) | 0.218 | base |
| long crib, 12 layers, across the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 0.28 of 1 in (7 mm) | 0.166 | none |
| long crib, 12 layers, along the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 1.00 of 1 in (25 mm) | 0.328 | base |
| long crib, 12 layers, across the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.176 | - | - | 1.00 of 1 in (25 mm) | 0.327 | base |
| short crib, 4 layers, along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.387 | 0.40 | 0.357 | 0.347 | 0.14 in (3.7 mm) | 0.18 of 1 in (4 mm) | 0.390 | none |
| short crib, 4 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.388 | 0.40 | 0.357 | 0.347 | 0.14 in (3.7 mm) | 0.18 of 1 in (4 mm) | 0.390 | none |
| short crib, 4 layers, along the base pieces, wood crushing at 632 psi, load 15,000 lb | 15,000 lb (66.7 kN) | 0.286 | 0.40 | 0.357 | 0.337 | 0.28 in (7.0 mm) | 0.80 of 1 in (20 mm) | 0.289 | none |
| short crib, 4 layers, along the base pieces, load 15,000 lb | 15,000 lb (66.7 kN) | 0.367 | 0.40 | 0.357 | 0.334 | 0.32 in (8.1 mm) | 1.00 of 1 in (25 mm) | 0.348 | small_step |
| short crib, 4 layers, across the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.350 | 0.40 | 0.357 | 0.347 | 0.14 in (3.6 mm) | 1.00 of 1 in (25 mm) | 0.363 | base |
| short crib, 8 layers, along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.152 | 0.40 | 0.179 | 0.172 | 0.19 in (4.8 mm) | 1.00 of 1 in (25 mm) | 0.183 | small_step |
| short crib, 8 layers, along the base pieces, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.151 | 0.40 | 0.179 | 0.172 | 0.18 in (4.7 mm) | 0.24 of 1 in (6 mm) | 0.155 | none |
| short crib, 8 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.152 | 0.40 | 0.179 | 0.173 | 0.18 in (4.6 mm) | 1.00 of 1 in (25 mm) | 0.187 | base |
| short crib, 8 layers, along the base pieces, wood crushing at 632 psi, load 12,591 lb | 12,591 lb (56.0 kN) | no knee reached | 0.40 | 0.179 | - | - | 0.28 of 1 in (7 mm) | 0.125 | none |
| short crib, 8 layers, along the base pieces, load 12,591 lb | 12,591 lb (56.0 kN) | 0.146 | 0.40 | 0.179 | 0.164 | 0.42 in (10.7 mm) | 1.00 of 1 in (25 mm) | 0.159 | base |
| short crib, 8 layers, across the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.139 | 0.40 | 0.179 | 0.173 | 0.16 in (4.1 mm) | 1.00 of 1 in (25 mm) | 0.182 | base |
| short crib, 8 layers, across the base pieces | 6,080 lb (27.0 kN) | 0.137 | 0.40 | 0.179 | 0.173 | 0.16 in (4.1 mm) | 1.00 of 1 in (25 mm) | 0.180 | base |
| short crib, 8 layers, along the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | 0.163 | 0.40 | 0.179 | 0.171 | 0.24 in (6.0 mm) | 0.44 of 1 in (11 mm) | 0.179 | none |
| short crib, 8 layers, along the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | 0.179 | 0.40 | 0.179 | 0.171 | 0.24 in (6.0 mm) | 0.34 of 1 in (9 mm) | 0.195 | none |
| short crib, 12 layers, along the base pieces, with the pieces' own weight, dynamic solve | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.119 | - | - | 0.00 of 0.8 in (0 mm) | 0.518 | time limit |
| short crib, 12 layers, along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.092 | 0.40 | 0.119 | 0.111 | 0.36 in (9.1 mm) | 1.00 of 1 in (25 mm) | 0.101 | small_step |
| short crib, 12 layers, along the base pieces, springs 0.5 lb/in | 6,080 lb (27.0 kN) | 0.090 | 0.40 | 0.119 | 0.111 | 0.34 in (8.7 mm) | 1.00 of 1 in (25 mm) | 0.100 | base |
| short crib, 12 layers, along the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.093 | 0.40 | 0.119 | 0.111 | 0.36 in (9.1 mm) | 1.00 of 1 in (25 mm) | 0.106 | small_step |
| short crib, 12 layers, across the base pieces, with the pieces' own weight | 6,080 lb (27.0 kN) | 0.095 | 0.40 | 0.119 | 0.108 | 0.48 in (12.1 mm) | 0.56 of 1 in (14 mm) | 0.097 | none |
| short crib, 12 layers, across the base pieces | 6,080 lb (27.0 kN) | 0.093 | 0.40 | 0.119 | 0.108 | 0.48 in (12.1 mm) | 1.00 of 1 in (25 mm) | 0.102 | small_step |
| short crib, 12 layers, along the base pieces, springs 15 lb/in | 6,080 lb (27.0 kN) | 0.102 | 0.40 | 0.119 | 0.107 | 0.50 in (12.7 mm) | 1.00 of 1 in (25 mm) | 0.116 | base |
| short crib, 12 layers, along the base pieces, springs 50 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.119 | - | - | 1.00 of 1 in (25 mm) | 0.155 | base |
| short crib, 12 layers, along the base pieces, springs 150 lb/in | 6,080 lb (27.0 kN) | no knee reached | 0.40 | 0.119 | - | - | 1.00 of 1 in (25 mm) | 0.258 | small_step |

The knee is the first point of the push curve whose slope is under 10% of its starting slope: the crib has started to rock or slide. The low crib holds past its hand tipping figure and gives way near the friction value. The taller cribs rock below the hand tipping figure: the far crossings unload one by one before the crib tips as a block, and by the knee the load has moved sideways with the seat. Past the knee the force in the model creeps up as the push goes on; that is not counted as resistance (elastic wood, so piece edges cannot crush; a 5 lb/in spring holds each loose piece). Rows with softer springs or pushed the other way check that the knee belongs to the crib and not to those helpers; the build table takes the lowest. Friction 0.4* is an assumed value for wood on wood.

## The wood over a tall build's head (case f19)

The slope check of the tall builds needs to know how stiffly the beam resists the head turning into it. By hand that is a bed of springs, each as long as the beam is deep, under the head's face only. Here a solid beam (3-1/2 in wide, 5-1/2 in deep, grain along it, its top face held) has a rigid face pressed and turned into its underside. Linear, face bonded: it gives the stiffness at small slopes, not the limit when the load reaches the face's edge.

| lumber | face along the beam | mesh | nodes | pressing in: solid / springs | turning: solid / springs |
|---|---|---|---|---|---|
| dry | 3.5 in (89 mm) | 0.25 in (6.3 mm) | 210,616 | 2.32 | 6.81 |
| dry | 3.5 in (89 mm) | 0.35 in (8.9 mm) | 82,567 | 2.33 | 6.91 |
| dry | 3.5 in (89 mm) | 0.5 in (12.7 mm) | 29,639 | 2.34 | 7.04 |
| dry | 4 in (102 mm) | 0.25 in (6.3 mm) | 214,152 | 2.18 | 5.98 |
| dry | 4 in (102 mm) | 0.35 in (8.9 mm) | 85,129 | 2.19 | 6.05 |
| dry | 4 in (102 mm) | 0.5 in (12.7 mm) | 30,164 | 2.20 | 6.15 |
| dry | 6 in (152 mm) | 0.25 in (6.3 mm) | 230,263 | 1.84 | 4.11 |
| wet | 3.5 in (89 mm) | 0.25 in (6.3 mm) | 210,616 | 2.32 | 6.81 |
| wet | 3.5 in (89 mm) | 0.35 in (8.9 mm) | 82,567 | 2.33 | 6.91 |
| wet | 3.5 in (89 mm) | 0.5 in (12.7 mm) | 29,639 | 2.34 | 7.04 |
| wet | 4 in (102 mm) | 0.25 in (6.3 mm) | 214,152 | 2.18 | 5.98 |
| wet | 4 in (102 mm) | 0.35 in (8.9 mm) | 85,129 | 2.19 | 6.05 |
| wet | 4 in (102 mm) | 0.5 in (12.7 mm) | 30,164 | 2.20 | 6.15 |
| wet | 6 in (152 mm) | 0.25 in (6.3 mm) | 230,263 | 1.84 | 4.11 |

The solid beam is 4.1 to 7.0 times as stiff in turning as the springs: the load spreads along the grain, which separate springs cannot do. [`tall_lifts.md`](tall_lifts.md) section 3a multiplies its bed by the ratio at the finest mesh. The wood over the short jacks' heads in case f11 is a bed of separate columns too.

## Two 4x4s lapped and clamped (case f18)

| shore | load (frame model's allowable) | largest combined ratio in a post: solid model | frame model | where | at the clamps (local) | mesh |
|---|---|---|---|---|---|---|
| 4 ft (1.22 m), lap 18 in (457 mm) | 4,860 lb (21.6 kN) | 0.804 | 1.000 | lower post, 14 in (356 mm) up | 3.84 | 0.5 in (12.7 mm) |
| 4 ft (1.22 m), lap 24 in (610 mm) | 5,433 lb (24.2 kN) | 0.859 | 1.000 | upper post, 36 in (914 mm) up | 2.77 | 0.35 in (8.9 mm) |
| 6 ft (1.83 m), lap 18 in (457 mm) | 4,000 lb (17.8 kN) | 0.910 | 1.000 | upper post, 47 in (1194 mm) up | 2.43 | 0.35 in (8.9 mm) |
| 6 ft (1.83 m), lap 24 in (610 mm) | 4,068 lb (18.1 kN) | 0.899 | 1.000 | upper post, 48 in (1219 mm) up | 3.91 | 0.5 in (12.7 mm) |
| 6 ft (1.83 m), lap 36 in (914 mm) | 4,832 lb (21.5 kN) | 0.923 | 1.000 | upper post, 54 in (1372 mm) up | 4.68 | 0.5 in (12.7 mm) |
| 8 ft (2.44 m), lap 18 in (457 mm) | 3,169 lb (14.1 kN) | 0.955 | 1.000 | upper post, 59 in (1499 mm) up | 3.29 | 0.35 in (8.9 mm) |
| 8 ft (2.44 m), lap 24 in (610 mm) | 3,236 lb (14.4 kN) | 0.966 | 1.000 | upper post, 60 in (1524 mm) up | 4.92 | 0.5 in (12.7 mm) |
| 8 ft (2.44 m), lap 36 in (914 mm) | 3,459 lb (15.4 kN) | 0.952 | 1.000 | upper post, 66 in (1676 mm) up | 4.69 | 0.5 in (12.7 mm) |
| 10 ft (3.05 m), lap 18 in (457 mm) | 2,505 lb (11.1 kN) | 0.994 | 1.000 | upper post, 71 in (1803 mm) up | 3.02 | 0.35 in (8.9 mm) |
| 10 ft (3.05 m), lap 24 in (610 mm) | 2,542 lb (11.3 kN) | 1.006 | 1.000 | upper post, 72 in (1829 mm) up | 7.09 | 0.5 in (12.7 mm) |
| 10 ft (3.05 m), lap 36 in (914 mm) | 2,612 lb (11.6 kN) | 0.984 | 1.000 | upper post, 78 in (1981 mm) up | 3.52 | 0.35 in (8.9 mm) |

Combined ratio (fc/Fc*)^2 + fb/Fb, axial stress and bending fitted across each post every 2 in (51 mm); the frame model is `osj/tools/shores.py` ([`docs/tools/shores.md`](tools/shores.md)). Within half a post's depth of a clamp the clamp passes the load between the posts and the slices are not beam-like; that local peak is listed apart.

## Benchmarks for the plastic set-up (cases f8, f9)

- Plastic hinge of the 36 in pipe: 3,629.7 N in the solid model against 3,628.8 N from beam theory.
- Clamped disc under pressure: `results/tables/fea_plate_benchmark.csv`.

A second analysis of the cases marked in `handoff/solidworks/TEST_MATRIX.md` is in `solidworks/comparison/`.
