# Ranking: safety, usability and cost

Made by `analysis/11_cost_ranking.py`. The ranking covers the short pier jacks. The low-clearance jacks (X1, X2) and the joist jacks (J1, J1-C) do other jobs and are in `docs/low_clearance.md`.
It is for the McIlhenny house demands (`docs/mcilhenny.md`):
a pier carries about 3,040 lb (13.5 kN) while lifting. A jack must be allowed 6,080 lb (27.0 kN) when the house is braced,
3,040 lb (13.5 kN) free-standing at 2 degrees of lean, and its screw must turn under 4,560 lb (20.3 kN).
All capacities are calculated, not tested.

## Summary

- **C1A, C1, S1 meet all three demands.** D1-B, M2, D3-B, M1-F, M1-H, M1 meet the two holding demands but their screws should not be turned under a leading pier: lift with a bottle jack and use them to hold.
- **Best overall that meets all three: C1A** (safety 9.6, usability 7.4), about $56 per jack in a batch of 10, rated for a 4,370 lb (19.4 kN) pier.
- **C1A is C1 with a 1-1/4 in (31.8 mm) Acme screw in two heavy hex nuts.** It is rated 4,370 lb (19.4 kN) against C1's 3,600 lb (16.0 kN) at about $56 against $58. Its price rests on Zoro's 12-pack of nuts at $3.19 each; other listings are $8.66 (eBay, 3 for $25.99) and $11.99 (GoVets, minimum 3), and the maker's nut is $20.30. With the maker's nuts C1 is the cheaper build.
- **M1-F and M1-H fail only on turning.** A second nut tack-welded to the first would bring their turning limit to about 6,500 lb (28.9 kN).
- **Most margin: S1**, rated for a 6,270 lb (27.9 kN) pier at about $114 per jack. Its Acme screw and nuts are mail-order.
- The order of the top designs does not change between 4, 10 and 16 jacks; only the price per jack does.

![scores](../results/figs/R_scores.png)

| rank | design | standing | meets all three demands | meets the two holding demands | safety | usability | cost score | overall | rated pier load, lb | rated if only holding, lb | 10 jacks: each, $ | $ per kip of rated pier load (10) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C1A | recommended | yes | yes | 9.6 | 7.4 | 5.7 | 8 | 4,370 | 4,600 | 55.9 | 12.8 |
| 2 | C1 | recommended | yes | yes | 9.3 | 7.5 | 5.5 | 7.8 | 3,600 | 3,600 | 57.7 | 16 |
| 3 | S1 | recommended | yes | yes | 9.7 | 6.8 | 0 | 6.4 | 6,270 | 7,660 | 114 | 18.2 |
| 4 | D1-B | published plan, not recommended | no | yes | 9.4 | 6.6 | 7.1 | 8 | 1,320 | 3,670 | 41 | 31.1 |
| 5 | M2 | earlier proposal, superseded | no | yes | 9.4 | 6.3 | 6.6 | 7.8 | 1,320 | 3,800 | 46.4 | 35.2 |
| 6 | D3-B | published plan, not recommended | no | yes | 9.4 | 7 | 4.1 | 7.4 | 2,380 | 4,320 | 71.9 | 30.2 |
| 7 | M1-F | earlier proposal, superseded | no | yes | 9.9 | 6.2 | 2 | 6.8 | 2,180 | 5,090 | 93.7 | 43 |
| 8 | M1-H | earlier proposal, superseded | no | yes | 10 | 6.1 | 1.9 | 6.8 | 2,180 | 5,190 | 94.9 | 43.5 |
| 9 | M1 | earlier proposal, superseded | no | yes | 9.3 | 6.1 | 1.4 | 6.4 | 2,180 | 3,060 | 99.9 | 45.8 |
| 10 | D1-A | published plan, not recommended | no | no | 8.2 | 6.6 | 8.6 | 7.8 | 1,320 | 2,560 | 25.8 | 19.5 |
| 11 | D1-D | published plan, not recommended | no | no | 7.7 | 6.4 | 4.7 | 6.6 | 1,320 | 1,830 | 65.6 | 49.7 |
| 12 | D5 | commercial reference | no | no | 6.8 | 5.6 | 5.2 | 6 | 1,020 | 1,020 | 60.9 | 59.7 |
| 13 | D3-A | published plan, not recommended | no | no | 5.1 | 7.3 | 5.2 | 5.8 | 1,160 | 1,160 | 60.7 | 52.3 |
| 14 | D2-A | published plan, not recommended | no | no | 6.9 | 5.7 | 3.7 | 5.7 | 1,320 | 1,620 | 76.5 | 58 |
| 15 | D1-C | published plan, not recommended | no | no | 3.3 | 6.7 | 7.9 | 5.5 | 690 | 690 | 32.4 | 47 |
| 16 | D2-B | published plan, not recommended | no | no | 6.8 | 5.2 | 2.2 | 5.2 | 1,320 | 1,450 | 91.4 | 69.2 |
| 17 | D3-M | published plan, not recommended | no | no | 2.1 | 5.7 | 9 | 4.9 | 420 | 420 | 21.1 | 50.1 |
| 18 | D4 | published plan, not recommended | no | no | 0.8 | 5.8 | 10 | 4.6 | 0 | 0 | 11.3 | - |

![cost against capacity](../results/figs/R_cost_vs_capacity.png)

## How the scores are made

**Rated pier load** is the largest lifting-load pier the jack suits: the least of braced allowable / 2 (both neighbours may unload), free-standing allowable at 2 degrees, and turning limit / 1.5 (the leading jack).

**Safety, 0 to 10:** 40 % braced allowable against 6,080 lb (27.0 kN); 30 % free-standing allowable at 2 degrees against 3,040 lb (13.5 kN); 15 % lean at which it tips under 3,040 lb (13.5 kN), against 10 degrees; 15 % allowable on a single 2x on edge against 3,040 lb (13.5 kN). Each ratio is capped at 1.

**Usability, 0 to 10:** 35 % turning limit against 4,560 lb (20.3 kN); 15 % weight (full marks at 15 lb (67 N), none at 45 lb (200 N)); 15 % screw travel against 5 in (127 mm); 20 % build effort (weld inches + 3 per cut + 4 per drilled part, least is best); 15 % sourcing (1 if everything is on a local shelf, 0.6 if the screw is mail-order).

**Cost, 0 to 10:** cheapest per jack in a batch of 10 scores 10, dearest 0.

**Overall:** 45 % safety, 30 % usability, 25 % cost. Designs that meet all three demands are listed first. The weights are a judgement; change them in the script and rerun.

## Inputs to the scores

| design | braced allowable, lb (kN) | free-standing at 2 deg, lb (kN) | turning limit, lb (kN) | on a single 2x, lb (kN) | tips at, deg, under 3,040 lb (13.5 kN) | weight, lb (kg) | screw travel, in (mm) | weld, in (mm) | cuts | drilled parts | mail-order screw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1A | 9,200 (40.9) | 4,830 (21.5) | 6,550 (29.1) | 3,940 (17.5) | 7.3 | 14.6 (6.62) | 3 (76.2) | 24 (610) | 5 | 2 | yes |
| C1 | 8,800 (39.1) | 3,600 (16.0) | 6,230 (27.7) | 3,770 (16.8) | 5.6 | 12.9 (5.85) | 3 (76.2) | 21 (533) | 5 | 2 | yes |
| S1 | 15,330 (68.2) | 8,250 (36.7) | 9,400 (41.8) | 6,570 (29.2) | 8 | 24.1 (10.9) | 3 (76.2) | 26 (660) | 5 | 3 | yes |
| D1-B | 8,650 (38.5) | 3,670 (16.3) | 1,980 (8.81) | 3,710 (16.5) | 6 | 12.2 (5.53) | 4 (102) | 21 (533) | 4 | 1 | no |
| M2 | 8,650 (38.5) | 3,800 (16.9) | 1,980 (8.81) | 3,710 (16.5) | 6.3 | 15 (6.80) | 3 (76.2) | 21 (533) | 4 | 1 | no |
| D3-B | 8,650 (38.5) | 4,630 (20.6) | 3,570 (15.9) | 3,710 (16.5) | 6 | 20 (9.07) | 8 (203) | 30 (762) | 5 | 1 | yes |
| M1-F | 10,630 (47.3) | 5,090 (22.6) | 3,270 (14.5) | 4,560 (20.3) | 9.6 | 25.2 (11.4) | 5 (127) | 35 (889) | 6 | 1 | yes |
| M1-H | 14,810 (65.9) | 5,190 (23.1) | 3,270 (14.5) | 6,400 (28.5) | 9.8 | 28.5 (12.9) | 5 (127) | 35 (889) | 6 | 1 | yes |
| M1 | 10,230 (45.5) | 3,060 (13.6) | 3,270 (14.5) | 4,560 (20.3) | 5.5 | 25.5 (11.6) | 5 (127) | 37 (940) | 7 | 1 | yes |
| D1-A | 5,110 (22.7) | 2,680 (11.9) | 1,980 (8.81) | 2,850 (12.7) | 5.5 | 7.3 (3.31) | 4 (102) | 21 (533) | 4 | 1 | no |
| D1-D | 8,650 (38.5) | 1,830 (8.14) | 1,980 (8.81) | 3,710 (16.5) | 2.6 | 19.5 (8.85) | 4 (102) | 21 (533) | 4 | 1 | no |
| D5 | 6,400 (28.5) | 1,020 (4.54) | 3,270 (14.5) | 3,280 (14.6) | 1.9 | 30.9 (14.0) | 6 (152) | 44 (1,118) | 7 | 1 | yes |
| D3-A | 2,320 (10.3) | 2,320 (10.3) | 3,570 (15.9) | 1,790 (7.96) | 2.8 | 15.7 (7.12) | 8 (203) | 30 (762) | 4 | 1 | yes |
| D2-A | 5,300 (23.6) | 1,620 (7.21) | 1,980 (8.81) | 3,710 (16.5) | 2.4 | 28.2 (12.8) | 4 (102) | 23 (584) | 5 | 2 | no |
| D1-C | 1,380 (6.14) | 1,380 (6.14) | 1,980 (8.81) | 1,380 (6.14) | 2.4 | 10.2 (4.63) | 4 (102) | 21 (533) | 3 | 1 | no |
| D2-B | 5,300 (23.6) | 1,450 (6.45) | 1,980 (8.81) | 3,710 (16.5) | 2.2 | 36.2 (16.4) | 4 (102) | 26 (660) | 5 | 2 | no |
| D3-M | 830 (3.69) | 830 (3.69) | 1,110 (4.94) | 830 (3.69) | 2 | 3.1 (1.41) | 4 (102) | 11 (279) | 4 | 1 | yes |
| D4 | 720 (3.20) | 0 (0) | 270 (1.20) | 720 (3.20) | 0 | 7 (3.18) | 2 (50.8) | 0 (0) | 0 | 0 | no |

## Cost-effectiveness at 4, 10 and 16 jacks

| design | 4 jacks: each, $ | 10 jacks: each, $ | 16 jacks: each, $ | $ per kip of rated pier load (4) | $ per kip of rated pier load (10) | $ per kip of rated pier load (16) |
|---|---|---|---|---|---|---|
| C1A | 79.2 | 55.9 | 50.5 | 18.1 | 12.8 | 11.6 |
| C1 | 85.3 | 57.7 | 51.2 | 23.7 | 16 | 14.2 |
| S1 | 158.00 | 114.07 | 114.67 | 25.2 | 18.2 | 18.3 |
| D1-B | 63.3 | 41 | 34.6 | 48 | 31.1 | 26.2 |
| M2 | 100.80 | 46.4 | 43.9 | 76.4 | 35.2 | 33.3 |
| D3-B | 119.97 | 71.9 | 70.5 | 50.4 | 30.2 | 29.6 |
| M1-F | 197.67 | 93.7 | 83.1 | 90.7 | 43 | 38.1 |
| M1-H | 183.42 | 94.9 | 92.5 | 84.1 | 43.5 | 42.4 |
| M1 | 212.63 | 99.9 | 87.1 | 97.5 | 45.8 | 39.9 |
| D1-A | 44.2 | 25.8 | 26.8 | 33.5 | 19.5 | 20.3 |
| D1-D | 83.8 | 65.6 | 55 | 63.5 | 49.7 | 41.7 |
| D5 | 79.1 | 60.9 | 58.8 | 77.5 | 59.7 | 57.6 |
| D3-A | 90.5 | 60.7 | 63.3 | 78 | 52.3 | 54.6 |
| D2-A | 96.7 | 76.5 | 78.2 | 73.3 | 58 | 59.2 |
| D1-C | 64.3 | 32.4 | 35.5 | 93.2 | 47 | 51.5 |
| D2-B | 115.28 | 91.4 | 96.8 | 87.3 | 69.2 | 73.3 |
| D3-M | 36.6 | 21.1 | 19.6 | 87.1 | 50.1 | 46.6 |
| D4 | 17 | 11.3 | 9.78 | - | - | - |

## Tall builds

| design | height, ft | allowable held at both ends, lb | weight, lb | 10: each, $ | $ per kip (10) |
|---|---|---|---|---|---|
| TC | 7 | 3,210.00 | 43.9 | 96.4 | 30 |
| TC | 8 | 2,750.00 | 46.9 | 96.4 | 35 |
| TC | 9 | 2,360.00 | 49.9 | 102.39 | 43.3 |
| TS | 7 | 8,280.00 | 70.7 | 200.64 | 24.2 |
| TS | 8 | 7,100.00 | 70.7 | 200.64 | 28.3 |
| TS | 9 | 5,830.00 | 70.7 | 200.64 | 34.4 |

- **TC** is the cheaper tall build and light enough to stand up alone, but at 9 ft (2.74 m) it suits one post every 4 to 6 ft (1.83 m) under the eave plate.
- **TS** carries more than twice as much, adjusts from about 6 to 9 ft (2.74 m) with one unit, and weighs about 70 lb (311 N): a two-person lift.
- Both must be lagged at both ends and braced. Neither is rated to stand free.
