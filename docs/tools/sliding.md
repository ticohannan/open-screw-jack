# What holds by friction: wedges, post feet, a beam on its pier

Calculated, not tested. Written by `analysis/tools/T02_sliding.py`; formulas in `osj/tools/sliding.py`; tables in `results/tools/`. Every friction value here is an assumption (`*`) with its tag in [`docs/bibliography.md`](../bibliography.md); none has been measured on this lumber.

![what is checked](../../results/figs/T02_checks.png)

All three are statics with an assumed friction value, by hand; none is a solid model and none was tested.

## A pair of folding wedges under load

The pair holds while the friction on its sloping joint is more than the taper. A sideways force of 2 % of the load is added; hammering nearby is taken to leave 50 % of the friction*.

| taper | friction on the joint* | friction needed | with the side load | margin with the side load | holds | margin while hammering | holds while hammering |
|---|---|---|---|---|---|---|---|
| 1:6 | 0.2 | 0.167 | 0.187 | 1.07 | yes | 0.53 | no |
| 1:6 | 0.3 | 0.167 | 0.187 | 1.60 | yes | 0.80 | no |
| 1:6 | 0.4 | 0.167 | 0.187 | 2.14 | yes | 1.07 | yes |
| 1:6 | 0.5 | 0.167 | 0.187 | 2.67 | yes | 1.33 | yes |
| 1:8 | 0.2 | 0.125 | 0.145 | 1.38 | yes | 0.69 | no |
| 1:8 | 0.3 | 0.125 | 0.145 | 2.06 | yes | 1.03 | yes |
| 1:8 | 0.4 | 0.125 | 0.145 | 2.75 | yes | 1.38 | yes |
| 1:8 | 0.5 | 0.125 | 0.145 | 3.44 | yes | 1.72 | yes |

A wedge pair that is nailed or cleated once it is tight does not depend on these margins.

## Foot of a leaning post

A post lifting 1,040 lb (4.6 kN) (a ledger carrying 260 lb/ft (387 kg/m) with posts 4 ft (1.22 m) apart), with nothing but friction under its foot.

| angle from the ground | load along the post | push into the wall and out at the foot | friction needed | holds at 0.3* | holds at 0.4* | holds at 0.5* | holds at 0.6* |
|---|---|---|---|---|---|---|---|
| 60 deg | 1,201 lb (5.3 kN) | 600 lb (2,669 N) | 0.58 | no | no | no | yes |
| 70 deg | 1,107 lb (4.9 kN) | 379 lb (1,686 N) | 0.36 | no | yes | yes | yes |
| 75 deg | 1,077 lb (4.8 kN) | 279 lb (1,241 N) | 0.27 | yes | yes | yes | yes |
| 80 deg | 1,056 lb (4.7 kN) | 183 lb (814 N) | 0.18 | yes | yes | yes | yes |

Where the answer is no, the foot needs a stake, a cleat or a strut back to something fixed, sized for the push in the third column.

## A beam pushed sideways on its pier

Pier load 3,040 lb (13.5 kN) (`osj/kit.py`, `DEMAND_WORK`).

| case | load on the pier | friction* | force to slide the beam |
|---|---|---|---|
| full load on the pier | 3,040 lb (13.5 kN) | 0.4 | 1,216 lb (5.4 kN) |
| full load on the pier | 3,040 lb (13.5 kN) | 0.5 | 1,520 lb (6.8 kN) |
| full load on the pier | 3,040 lb (13.5 kN) | 0.6 | 1,824 lb (8.1 kN) |
| 20 % of the load left on the pier | 608 lb (2,705 N) | 0.4 | 243 lb (1,081 N) |
| 20 % of the load left on the pier | 608 lb (2,705 N) | 0.5 | 304 lb (1,352 N) |
| 20 % of the load left on the pier | 608 lb (2,705 N) | 0.6 | 365 lb (1,624 N) |

The strut that pushes the beam, and whatever the strut bears against, must take the force in the last column.

