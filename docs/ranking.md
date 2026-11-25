# Ranking: safety, usability and cost

Made by `analysis/11_cost_ranking.py`. The ranking is for the McIlhenny house demands (`docs/mcilhenny.md`):
a pier carries about 3,040 lb while lifting. A jack must be allowed 6,080 lb when the house is braced,
3,040 lb free-standing at 2 degrees of lean, and its screw must turn under 4,560 lb.
All capacities are calculated, not tested.

## Summary

- **C1, S1 meet all three demands.** D1-B, M2, D3-B, M1-F, M1-H, M1 meet the two holding demands but their screws should not be turned under a leading pier: lift with a bottle jack and use them to hold.
- **Best overall and lowest cost that meets all three: C1** (safety 9.4, usability 8.1), about $48 per jack in a batch of 10, rated for a 3,600 lb pier.
- **M1-F and M1-H fail only on turning.** A second nut tack-welded to the first would bring their turning limit to about 6,500 lb.
- **Most margin: S1**, rated for a 6,270 lb pier at about $90 per jack. Its Acme screw is mail-order and partly priced by estimate.
- The order of the top designs does not change between 4, 10 and 16 jacks; only the price per jack does.

![scores](../results/figs/R_scores.png)

| rank | design | meets all three demands | meets the two holding demands | safety | usability | cost score | overall | rated pier load, lb | rated if only holding, lb | 10 jacks: each, $ | $ per kip of rated pier load (10) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C1 | yes | yes | 9.4 | 8.1 | 5.8 | 8.1 | 3,600 | 3,600 | 48.3 | 13.4 |
| 2 | S1 | yes | yes | 9.7 | 6.8 | 1.1 | 6.7 | 6,270 | 7,660 | 90.5 | 14.4 |
| 3 | D1-B | no | yes | 9.4 | 6.6 | 6.6 | 7.9 | 1,320 | 3,670 | 41.1 | 31.2 |
| 4 | M2 | no | yes | 9.4 | 6.3 | 6 | 7.6 | 1,320 | 3,800 | 46.5 | 35.2 |
| 5 | D3-B | no | yes | 9.4 | 7.6 | 3.2 | 7.3 | 2,380 | 4,320 | 71.9 | 30.2 |
| 6 | M1-F | no | yes | 10 | 6.2 | 0.7 | 6.5 | 2,180 | 5,320 | 93.7 | 43 |
| 7 | M1-H | no | yes | 10 | 6.1 | 0.6 | 6.5 | 2,180 | 5,890 | 94.9 | 43.5 |
| 8 | M1 | no | yes | 9.5 | 6.1 | 0 | 6.1 | 2,180 | 3,560 | 99.9 | 45.8 |
| 9 | D1-A | no | no | 8.6 | 6.6 | 8.4 | 8 | 1,320 | 2,680 | 25.9 | 19.6 |
| 10 | D1-D | no | no | 7.7 | 6.4 | 3.9 | 6.4 | 1,320 | 1,830 | 65.7 | 49.8 |
| 11 | D3-A | no | no | 5.1 | 7.9 | 4.4 | 5.8 | 1,160 | 1,160 | 60.7 | 52.3 |
| 12 | D5 | no | no | 6.8 | 5.6 | 4.4 | 5.8 | 1,020 | 1,020 | 60.9 | 59.7 |
| 13 | D2-A | no | no | 6.9 | 5.7 | 2.6 | 5.5 | 1,320 | 1,620 | 76.6 | 58 |
| 14 | D1-C | no | no | 3.3 | 6.7 | 7.6 | 5.4 | 690 | 690 | 32.6 | 47.3 |
| 15 | D3-M | no | no | 2.1 | 6.3 | 9.2 | 5.1 | 420 | 420 | 18.2 | 43.4 |
| 16 | D2-B | no | no | 6.8 | 5.2 | 0.9 | 4.8 | 1,320 | 1,450 | 91.5 | 69.3 |
| 17 | D4 | no | no | 0.8 | 5.8 | 10 | 4.6 | 0 | 0 | 11.3 | - |

![cost against capacity](../results/figs/R_cost_vs_capacity.png)

## How the scores are made

**Rated pier load** is the largest lifting-load pier the jack suits: the least of braced allowable / 2 (both neighbours may unload), free-standing allowable at 2 degrees, and turning limit / 1.5 (the leading jack).

**Safety, 0 to 10:** 40 % braced allowable against 6,080 lb; 30 % free-standing allowable at 2 degrees against 3,040 lb; 15 % lean at which it tips under 3,040 lb, against 10 degrees; 15 % allowable on a single 2x on edge against 3,040 lb. Each ratio is capped at 1.

**Usability, 0 to 10:** 35 % turning limit against 4,560 lb; 15 % weight (full marks at 15 lb, none at 45 lb); 15 % screw travel against 5 in; 20 % build effort (weld inches + 3 per cut + 4 per drilled part, least is best); 15 % sourcing (1 if everything is on a local shelf, 0.6 if the screw is mail-order).

**Cost, 0 to 10:** cheapest per jack in a batch of 10 scores 10, dearest 0.

**Overall:** 45 % safety, 30 % usability, 25 % cost. Designs that meet all three demands are listed first. The weights are a judgement; change them in the script and rerun.

## Inputs to the scores

| design | braced allowable, lb | free-standing at 2 deg, lb | turning limit, lb | on a single 2x, lb | tips at, deg, under 3,040 lb | weight, lb | screw travel, in | weld, in | cuts | drilled parts | mail-order screw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 8,800 | 3,600 | 6,230 | 3,770 | 5.8 | 12.9 | 3 | 21 | 5 | 2 | no |
| S1 | 15,330 | 8,430 | 9,400 | 6,570 | 8 | 24.1 | 3 | 26 | 5 | 3 | yes |
| D1-B | 8,650 | 3,670 | 1,980 | 3,710 | 6 | 12.2 | 4 | 21 | 4 | 1 | no |
| M2 | 8,650 | 3,800 | 1,980 | 3,710 | 6.3 | 15 | 3 | 21 | 4 | 1 | no |
| D3-B | 8,650 | 4,630 | 3,570 | 3,710 | 6 | 20 | 8 | 30 | 5 | 1 | no |
| M1-F | 10,630 | 5,450 | 3,270 | 4,560 | 10.5 | 25.2 | 5 | 35 | 6 | 1 | yes |
| M1-H | 14,930 | 5,890 | 3,270 | 6,400 | 10.6 | 28.5 | 5 | 35 | 6 | 1 | yes |
| M1 | 10,630 | 3,560 | 3,270 | 4,560 | 6.4 | 25.5 | 5 | 37 | 7 | 1 | yes |
| D1-A | 5,660 | 2,680 | 1,980 | 2,850 | 5.5 | 7.3 | 4 | 21 | 4 | 1 | no |
| D1-D | 8,650 | 1,830 | 1,980 | 3,710 | 2.6 | 19.5 | 4 | 21 | 4 | 1 | no |
| D3-A | 2,320 | 2,320 | 3,570 | 1,790 | 2.8 | 15.7 | 8 | 30 | 4 | 1 | no |
| D5 | 6,400 | 1,020 | 3,270 | 3,280 | 1.9 | 30.9 | 6 | 44 | 7 | 1 | yes |
| D2-A | 5,300 | 1,620 | 1,980 | 3,710 | 2.4 | 28.2 | 4 | 23 | 5 | 2 | no |
| D1-C | 1,380 | 1,380 | 1,980 | 1,380 | 2.4 | 10.2 | 4 | 21 | 3 | 1 | no |
| D3-M | 830 | 830 | 1,110 | 830 | 2 | 3.1 | 4 | 11 | 4 | 1 | no |
| D2-B | 5,300 | 1,450 | 1,980 | 3,710 | 2.2 | 36.2 | 4 | 26 | 5 | 2 | no |
| D4 | 720 | 0 | 270 | 720 | 0 | 7 | 2 | 0 | 0 | 0 | no |

## Cost-effectiveness at 4, 10 and 16 jacks

| design | 4 jacks: each, $ | 10 jacks: each, $ | 16 jacks: each, $ | $ per kip of rated pier load (4) | $ per kip of rated pier load (10) | $ per kip of rated pier load (16) |
|---|---|---|---|---|---|---|
| C1 | 71.5 | 48.3 | 42.9 | 19.9 | 13.4 | 11.9 |
| S1 | 134.42 | 90.5 | 91.1 | 21.4 | 14.4 | 14.5 |
| D1-B | 63.5 | 41.1 | 34.7 | 48.1 | 31.2 | 26.3 |
| M2 | 100.91 | 46.5 | 44 | 76.4 | 35.2 | 33.4 |
| D3-B | 119.97 | 71.9 | 70.5 | 50.4 | 30.2 | 29.6 |
| M1-F | 197.67 | 93.7 | 83.1 | 90.7 | 43 | 38.1 |
| M1-H | 183.42 | 94.9 | 92.5 | 84.1 | 43.5 | 42.4 |
| M1 | 212.63 | 99.9 | 87.1 | 97.5 | 45.8 | 39.9 |
| D1-A | 44.4 | 25.9 | 26.9 | 33.6 | 19.6 | 20.4 |
| D1-D | 83.9 | 65.7 | 55.1 | 63.6 | 49.8 | 41.8 |
| D3-A | 90.5 | 60.7 | 63.3 | 78 | 52.3 | 54.6 |
| D5 | 79.1 | 60.9 | 58.8 | 77.5 | 59.7 | 57.6 |
| D2-A | 96.8 | 76.6 | 78.3 | 73.4 | 58 | 59.3 |
| D1-C | 64.5 | 32.6 | 35.8 | 93.5 | 47.3 | 51.8 |
| D3-M | 32.8 | 18.2 | 17 | 78.2 | 43.4 | 40.5 |
| D2-B | 115.39 | 91.5 | 96.9 | 87.4 | 69.3 | 73.4 |
| D4 | 17 | 11.3 | 9.78 | - | - | - |

## Tall builds

| design | height, ft | allowable held at both ends, lb | weight, lb | 10: each, $ | $ per kip (10) |
|---|---|---|---|---|---|
| TC | 7 | 3,210.00 | 43.9 | 85 | 26.5 |
| TC | 8 | 2,750.00 | 46.9 | 85 | 30.9 |
| TC | 9 | 2,360.00 | 49.9 | 91 | 38.5 |
| TS | 7 | 8,280.00 | 70.7 | 200.64 | 24.2 |
| TS | 8 | 7,160.00 | 70.7 | 200.64 | 28 |
| TS | 9 | 5,860.00 | 70.7 | 200.64 | 34.2 |

- **TC** is the cheaper tall build and light enough to stand up alone, but at 9 ft it suits one post every 4 to 6 ft under the eave plate.
- **TS** carries more than twice as much, adjusts from about 6 to 9 ft with one unit, and weighs about 70 lb: a two-person lift.
- Both must be lagged at both ends and braced. Neither is rated to stand free.
