# Nails and lags of the shoring tools

Calculated, not tested. Reference design values for normal load duration, Southern Pine (specific gravity 0.55). Written by `analysis/tools/T01_fasteners.py`; formulas in `osj/tools/fasteners.py`; tables in `results/tools/`. Sources are tagged as in [`docs/bibliography.md`](../bibliography.md); a `*` marks a value recalled and not yet confirmed.

![what is checked](../../results/figs/T01_checks.png)

All four are hand calculations (NDS yield-limit equations and the elastic method for groups); none is a solid model and none was tested.

## One nail through a 2x into Southern Pine

| nail | size | lateral value Z | yield mode | wet in service (x 0.7*) | toe-nailed | load/slip modulus* |
|---|---|---|---|---|---|---|
| 16d common | 0.162 in (4.11 mm) x 3-1/2 in (88.9 mm) | 154 lb (683 N) | IV | 108 lb (478 N) | 128 lb (567 N) | 11,737 lb/in (2,055 N/mm) |
| 10d common | 0.148 in (3.76 mm) x 3 in (76.2 mm) | 128 lb (570 N) | IV | 90 lb (399 N) | 106 lb (473 N) | 10,249 lb/in (1,795 N/mm) |
| 8d common | 0.131 in (3.33 mm) x 2-1/2 in (63.5 mm) | 106 lb (471 N) | IV | 74 lb (330 N) | 88 lb (391 N) | 8,535 lb/in (1,495 N/mm) |

Yield-limit equations of the wood design specification [NDS-12]. The emergency shoring guide's 225 lb per 16d nail includes a 60 % short-term increase [DHS-BIPS08]; without it that figure is 141 lb (627 N), 8 % under the value here. Toe-nailed: side thickness one third of the nail, driven at 30 degrees, factor 0.83.

The same function against a published table of toe-nailed values [AWC-DA2]:

| nail | side member | penetration | here | published | ratio |
|---|---|---|---|---|---|
| 0.162 in (4.11 mm) x 5 in (127.0 mm) | 1.67 in (42.4 mm) | 2.66 in (67.6 mm) | 128 lb (567 N) | 128 lb (569 N) | 0.996 |
| 0.148 in (3.76 mm) x 3 in (76.2 mm) | 1.00 in (25.4 mm) | 1.60 in (40.6 mm) | 106 lb (473 N) | 107 lb (476 N) | 0.994 |
| 0.131 in (3.33 mm) x 2-1/2 in (63.5 mm) | 0.83 in (21.1 mm) | 1.33 in (33.8 mm) | 88 lb (391 N) | 88 lb (391 N) | 0.999 |
| 0.113 in (2.87 mm) x 2 in (50.8 mm) | 0.67 in (17.0 mm) | 1.07 in (27.2 mm) | 65 lb (291 N) | 65 lb (289 N) | 1.006 |

## Raker top cleat as a nail group

A 2x4 cleat 30 in (762 mm) long nailed to the wall plate with 16d common nails in two rows 1-1/2 in (38 mm) apart [DHS-BIPS08]; the raker pushes along it.

| nails | raker angle | push off the rows' center line | worst nail / even share | allowable along the plate | same, wet | horizontal load held |
|---|---|---|---|---|---|---|
| 20 | 60 deg | 0.0 in (0.0 mm) | 1.00 | 3,072 lb (13.7 kN) | 2,150 lb (9.6 kN) | 1,774 lb (7.9 kN) |
| 20 | 60 deg | 0.5 in (12.7 mm) | 1.01 | 3,044 lb (13.5 kN) | 2,131 lb (9.5 kN) | 1,758 lb (7.8 kN) |
| 20 | 60 deg | 1.0 in (25.4 mm) | 1.03 | 2,994 lb (13.3 kN) | 2,096 lb (9.3 kN) | 1,729 lb (7.7 kN) |
| 14 | 45 deg | 0.0 in (0.0 mm) | 1.00 | 2,150 lb (9.6 kN) | 1,505 lb (6.7 kN) | 2,150 lb (9.6 kN) |
| 14 | 45 deg | 0.5 in (12.7 mm) | 1.01 | 2,133 lb (9.5 kN) | 1,493 lb (6.6 kN) | 2,133 lb (9.5 kN) |
| 14 | 45 deg | 1.0 in (25.4 mm) | 1.02 | 2,103 lb (9.4 kN) | 1,472 lb (6.5 kN) | 2,103 lb (9.4 kN) |

Slip of a nail at its lateral value: about 0.013 in (0.33 mm) by the load/slip modulus*.

## Ledger nailed to the studs, lifted by posts

Load hung from the ledger 260 lb/ft (387 kg/m), 24 ft (7.3 m) of wall taken as one stiff piece, 16d common nails. The even share is what each stud brings if the wall is limp.

| ledger | studs | posts | even share per stud | worst stud | worst / even | nails needed per stud (dry / wet) | load on a post | ledger bending | allowable* |
|---|---|---|---|---|---|---|---|---|---|
| 2x10 on edge | 16 in (406 mm) | 4 ft (1.22 m) | 347 lb (1,544 N) | 372 lb (1,655 N) | 1.07 | 3 / 4 | 1,066 lb (4.7 kN) | 184 psi (1.27 MPa) | 800 psi (5.52 MPa) |
| 2x10 on edge | 16 in (406 mm) | 6 ft (1.83 m) | 347 lb (1,544 N) | 520 lb (2,313 N) | 1.50 | 4 / 5 | 1,592 lb (7.1 kN) | 416 psi (2.87 MPa) | 800 psi (5.52 MPa) |
| 2x10 on edge | 24 in (610 mm) | 4 ft (1.22 m) | 520 lb (2,313 N) | 528 lb (2,349 N) | 1.01 | 4 / 5 | 1,020 lb (4.5 kN) | 145 psi (1.00 MPa) | 800 psi (5.52 MPa) |
| 2x10 on edge | 24 in (610 mm) | 6 ft (1.83 m) | 520 lb (2,313 N) | 706 lb (3,140 N) | 1.36 | 5 / 7 | 1,500 lb (6.7 kN) | 310 psi (2.14 MPa) | 800 psi (5.52 MPa) |
| 4x6 on edge | 16 in (406 mm) | 4 ft (1.22 m) | 347 lb (1,544 N) | 409 lb (1,819 N) | 1.18 | 3 / 4 | 1,043 lb (4.6 kN) | 202 psi (1.39 MPa) | 1,000 psi (6.89 MPa) |
| 4x6 on edge | 16 in (406 mm) | 6 ft (1.83 m) | 347 lb (1,544 N) | 629 lb (2,798 N) | 1.82 | 5 / 6 | 1,576 lb (7.0 kN) | 439 psi (3.03 MPa) | 1,000 psi (6.89 MPa) |
| 4x6 on edge | 24 in (610 mm) | 4 ft (1.22 m) | 520 lb (2,313 N) | 566 lb (2,518 N) | 1.09 | 4 / 6 | 997 lb (4,435 N) | 154 psi (1.06 MPa) | 1,000 psi (6.89 MPa) |
| 4x6 on edge | 24 in (610 mm) | 6 ft (1.83 m) | 520 lb (2,313 N) | 827 lb (3,679 N) | 1.59 | 6 / 8 | 1,465 lb (6.5 kN) | 291 psi (2.01 MPa) | 1,000 psi (6.89 MPa) |

## Lag group at the end of a steel brace

3/8 x 3 in lags through a 1/4 in (6.4 mm) plate, six per end in two rows of three, 3 in (76 mm) apart along the brace and rows 1-1/2 in (38 mm) apart. One lag: 288 lb (1,282 N) loaded along the grain, 192 lb (855 N) across it (`osj.checks.lag_lateral_steel_plate`).

| pull off the group's center line | brace tension | worst lag | within the value along the grain | within the value across the grain | group allowable along the grain |
|---|---|---|---|---|---|
| 0.0 in (0.0 mm) | 1,464 lb (6.5 kN) | 244 lb (1,085 N) | yes | no | 1,730 lb (7.7 kN) |
| 0.5 in (12.7 mm) | 1,464 lb (6.5 kN) | 264 lb (1,174 N) | yes | no | 1,599 lb (7.1 kN) |
| 1.0 in (25.4 mm) | 1,464 lb (6.5 kN) | 294 lb (1,308 N) | no | no | 1,436 lb (6.4 kN) |

