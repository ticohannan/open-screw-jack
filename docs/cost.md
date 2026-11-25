# Material cost: 4, 10 and 16 jacks

Made by `analysis/11_cost_ranking.py` from the cut lists (`osj/cutlist.py`) and the price table in `osj/cost.py`.
Prices were read on 2026-11-24 from the sellers' web listings. Walk-in prices, tax and delivery will differ, and
labour and tools are not counted.

## Summary

- **The cost build (C1) is about $48 per jack in a batch of 10 and $72 in a batch of 4; with surplus steel about $32.** The strength build (S1) is about $90 and $134; with surplus steel about $66.
- **Batch size matters because steel is sold in sticks.** At 4 jacks most of what you pay for is left over. At 10 to 16 the cost per jack settles.
- **Surplus (less-than-prime) steel roughly halves the steel cost.** Texas Iron & Metal listed plate at $59.50 to $73.50 per 100 lb in its July 2026 specials; $0.75 per lb is used here to allow for small pieces. Retail cut lengths at Steel Supply L.P. work out near $1.47 per lb for flat bar and $2.05 per lb for pipe.
- **Screws and nuts are where the estimates are.** The 1-1/2 in Acme rod and nuts in S1 are priced by estimate; the 1-1/4 in Acme rod is a listed price ($18.83 per ft, cut to length) and its nut is $3.19 in a pack of 12 or $20.30 singly.
- **For a tall 4x4 post, buying the screw hardware is cheaper than building it.** Import 4x4 shore jacks were listed near $39 and the Akron near $94, against $85 per TC including its post, lagged base and cap. Seller ratings were not verified.

## Cost per jack

![cost by quantity](../results/figs/R_cost_by_qty.png)

| design | 4 jacks: each, $ | 4: surplus steel, each, $ | 10 jacks: each, $ | 10: surplus steel, each, $ | share of the 10-jack cost that is estimated | 16 jacks: each, $ | 16: surplus steel, each, $ | one jack, stock used only, $ | weight, lb |
|---|---|---|---|---|---|---|---|---|---|
| D1-A | 44.4 | 23.4 | 25.9 | 18.2 | 0.53 | 26.9 | 16.9 | 22.2 | 7.3 |
| D1-B | 63.5 | 27.3 | 41.1 | 22 | 0.34 | 34.7 | 20.7 | 28.6 | 12.2 |
| D1-C | 64.5 | 26.6 | 32.6 | 21.3 | 0.46 | 35.8 | 20 | 26.8 | 10.2 |
| D1-D | 83.9 | 33 | 65.7 | 27.8 | 0.21 | 55.1 | 26.5 | 44.2 | 19.5 |
| D2-A | 96.8 | 42.5 | 76.6 | 37.2 | 0.22 | 78.3 | 35.9 | 63 | 28.2 |
| D2-B | 115.39 | 48.9 | 91.5 | 43.7 | 0.18 | 96.9 | 42.4 | 77.6 | 36.2 |
| D3-A | 90.5 | 54.6 | 60.7 | 49.4 | 0.16 | 63.3 | 48.1 | 51.2 | 15.7 |
| D3-B | 119.97 | 54.5 | 71.9 | 49.2 | 0.14 | 70.5 | 47.9 | 54.7 | 20 |
| D3-M | 32.8 | 20.3 | 18.2 | 14 | 0.89 | 17 | 12.4 | 11.4 | 3.1 |
| D4 | 17 | 17 | 11.3 | 11.3 | 0.58 | 9.78 | 9.78 | 8.76 | 7 |
| D5 | 79.1 | 62.2 | 60.9 | 51.2 | 0.13 | 58.8 | 50.8 | 51.1 | 30.9 |
| M1 | 212.63 | 59.3 | 99.9 | 48.3 | 0.19 | 87.1 | 47.9 | 63.3 | 25.5 |
| M1-F | 197.67 | 58.8 | 93.7 | 47.8 | 0.14 | 83.1 | 47.4 | 62.8 | 25.2 |
| M1-H | 183.42 | 61.3 | 94.9 | 50.3 | 0.28 | 92.5 | 50 | 67.6 | 28.5 |
| M2 | 100.91 | 29.5 | 46.5 | 24.3 | 0.3 | 44 | 22.9 | 33 | 15 |
| C1 | 71.5 | 39.6 | 48.3 | 32.5 | 0.31 | 42.9 | 30.7 | 36.5 | 12.9 |
| S1 | 134.42 | 71 | 90.5 | 65.8 | 0.67 | 91.1 | 64.5 | 76.6 | 24.1 |
| TC | 113.89 | 65.6 | 85 | 60.4 | 0.21 | 77 | 59 | 66.6 | 46.9 |
| TS | 262.78 | 103.60 | 200.64 | 96.4 | 0.06 | 191.50 | 94.6 | 163.01 | 70.7 |

"Each" buys whole sticks at the listed cut lengths and divides by the batch. "Surplus steel" prices plate and pipe by weight at $0.75 per lb and everything else as listed.
"Stock used only" charges just the inches used, which a large batch approaches. Each batch also carries $35 for one large drill bit or cutter, plus electrodes, cut-off wheels and paint.

### Tall builds at 7, 8 and 9 ft

| design | height, ft | allowable held at both ends, lb | weight, lb | 4: each, $ | 4: surplus, each, $ | 10: each, $ | 10: surplus, each, $ | 16: each, $ | 16: surplus, each, $ | $ per kip (10) |
|---|---|---|---|---|---|---|---|---|---|---|
| TC | 7 | 3,210.00 | 43.9 | 113.89 | 65.6 | 85 | 60.4 | 77 | 59 | 26.5 |
| TC | 8 | 2,750.00 | 46.9 | 113.89 | 65.6 | 85 | 60.4 | 77 | 59 | 30.9 |
| TC | 9 | 2,360.00 | 49.9 | 119.89 | 71.6 | 91 | 66.4 | 83 | 65 | 38.5 |
| TS | 7 | 8,280.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 24.2 |
| TS | 8 | 7,160.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 28 |
| TS | 9 | 5,860.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 34.2 |

### Store-bought, for comparison

| store-bought item | price, $ | rating as printed by the seller | source | status |
|---|---|---|---|---|
| Tiger Brand JS-15 telescoping floor jack, 12-15 in | 25.8 | not read | WALMART | excerpt |
| Tiger Brand Super S jack post, 36 in | 47 | 16,000 lb (seller's figure) | WALMART | excerpt |
| Import 4x4 shore screw jack, 13.2-18.7 in | 39.4 | 24,700 lb (seller's figure, not verified) | WALMART | excerpt |
| Akron adjustable shore jack for a 4x4 | 94.3 | not read | WALMART | excerpt |
| Ellis SJ-4 screw jack for a 4x4 post | 170.44 | 15,000 lb at 4 ft, 12,000 lb at 6 ft, 2.5:1 | LNCURTIS | excerpt |
| Tel-O-Post 79G floor jack, to 93 in | 60.4 | not read | WALMART | excerpt |
| Akron C-79 floor jack, 4 ft 5 in to 7 ft 9 in | 258.59 | not read | WALMART | excerpt |

Light telescoping jack posts are cheap, but their ratings are for a plumb, concentric load and most of the listings read here did not show one. They were not analysed.

## What to buy for 10 jacks

### C1

| item | inches needed | buy | cost, $ | inches left over | status | source |
|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 140.00 | 2 x 10 ft | 152.30 | 100.00 | listed | SSLP |
| 2" Sch 40 pipe | 120.00 | 1 x 10.5 ft | 81.9 | 6 | listed | SSLP |
| 1"-8 UNC rod | 101.20 | 4 x 3 ft | 75.8 | 42.8 | excerpt | MUTUAL |
| coupling nut 1"-8 UNC | 0 | 10 each | 70 | 0 | estimate | typical; no listing read |
| hex nut 1"-8 UNC | 0 | 10 each | 15 | 0 | estimate | typical hardware-store price; no listing read |
| lag 3/8 x 4 | 0 | 20 each | 21.8 | 0 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit | 0 |  | 66.3 | 0 | estimate | see osj/cost.py |

### S1

| item | inches needed | buy | cost, $ | inches left over | status | source |
|---|---|---|---|---|---|---|
| flat bar 3/8 x 6 | 60 | 1 x 10 ft | 111.22 | 60 | listed | SSLP |
| 2" Sch 40 pipe | 120.00 | 1 x 10.5 ft | 81.9 | 6 | listed | SSLP |
| flat bar 3/8 x 4 | 40 | 1 x 4 ft | 41.8 | 8 | listed | SSLP |
| 1-1/2"-4 Acme rod | 103.80 | 8.6 ft cut to length | 274.25 | 0 | estimate | ROTON |
| flat bar 3/4 x 4 | 80 | 2 x 4 ft | 138.08 | 16 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| heavy hex nut 1-1/2"-4 Acme | 0 | 20 each | 120.00 | 0 | estimate | 1-1/4 Acme nut price scaled by weight |
| stop collar | 0 | 10 each | 5 | 0 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 0 | 60 each | 65.4 | 0 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit | 0 |  | 67.3 | 0 | estimate | see osj/cost.py |

Line items for every design: `results/tables/cost_lines_10.csv`.

## Price table

Status: **listed** = read from the seller's page on 2026-11-24; **excerpt** = from a search-result excerpt of the seller's page, page not opened; **estimate** = no listing found, basis given.
Source tags are in `docs/bibliography.md`, section 7.

| item | sold as | price, $ | $ per ft | status | source |
|---|---|---|---|---|---|
| flat bar 1/4 x 3 | 4 ft | 19.4 | 4.86 | listed | SSLP |
| flat bar 1/4 x 3 | 7.66667 ft | 33.8 | 4.4 | listed | SSLP |
| flat bar 1/4 x 4 | 4 ft | 19 | 4.75 | listed | SSLP |
| flat bar 1/4 x 4 | 7.66667 ft | 35.1 | 4.58 | listed | SSLP |
| flat bar 1/4 x 6 | 7.66667 ft | 47.8 | 6.23 | listed | SSLP |
| flat bar 3/8 x 3 | 4 ft | 33.5 | 8.36 | listed | SSLP |
| flat bar 3/8 x 3 | 7.66667 ft | 51.4 | 6.71 | listed | SSLP |
| flat bar 3/8 x 4 | 4 ft | 41.8 | 10.4 | listed | SSLP |
| flat bar 3/8 x 4 | 10 ft | 76.2 | 7.62 | listed | SSLP |
| flat bar 3/8 x 6 | 10 ft | 111.22 | 11.1 | listed | SSLP |
| flat bar 3/8 x 8 | 10 ft | 152.43 | 15.2 | listed | SSLP |
| flat bar 1/2 x 4 | 10 ft | 95.8 | 9.58 | listed | SSLP |
| flat bar 1/2 x 5 | 10 ft | 126.02 | 12.6 | listed | SSLP |
| flat bar 1/2 x 6 | 10 ft | 149.84 | 15 | listed | SSLP |
| flat bar 1/2 x 8 | 10 ft | 198.10 | 19.8 | listed | SSLP |
| 2" Sch 40 black pipe, plain end | 10.5 ft | 81.9 | 7.8 | listed | SSLP |
| 2-1/2" Sch 40 black pipe, plain end | 10.5 ft | 121.78 | 11.6 | listed | SSLP |
| 3" Sch 40 black pipe, plain end | 10.5 ft | 155.59 | 14.8 | listed | SSLP |
| 1-1/4" Sch 80 black pipe, plain end | 21 ft | 136.50 | 6.5 | listed | SSLP |
| 1"-8 UNC rod | 3 ft | 18.9 | 6.31 | excerpt | MUTUAL |
| 1-1/4"-7 UNC rod | 3 ft | 46.4 | 15.5 | excerpt | ZORO |
| 1-1/4"-5 Acme rod | 1 ft | 18.8 | 18.8 | listed | ROTON |
| 1-1/2"-4 Acme rod | 1 ft | 31.7 | 31.7 | estimate | ROTON |
| 3/4"-10 UNC rod | 3 ft | 10.7 | 3.55 | estimate | MUTUAL |
| 2x4 treated Southern Pine No.2 | 8 ft | 3.98 | 0.497 | excerpt | HD |
| 2x6 treated Southern Pine No.2 | 8 ft | 7.28 | 0.91 | excerpt | HD |
| 4x4 treated Southern Pine No.2 | 8 ft | 10.8 | 1.35 | excerpt | HD |
| 4x4 treated Southern Pine No.2 | 10 ft | 16.8 | 1.68 | excerpt | HD |
| 4x6 treated Southern Pine No.2 | 8 ft | 19.7 | 2.46 | excerpt | LOWES |
| 6x6 treated Southern Pine No.2 | 8 ft | 36.5 | 4.56 | excerpt | HD |

Any flat bar or pipe size not in the table is priced by weight at the retail rates above and marked as an estimate.

| item | price each, $ | status | source or basis |
|---|---|---|---|
| hex nut 1"-8 UNC | 1.5 | estimate | typical hardware-store price; no listing read |
| coupling nut 1"-8 UNC | 7 | estimate | typical; no listing read |
| hex bolt 1"-8 UNC x 6 | 6 | estimate | typical A307 bolt; no listing read |
| heavy hex nut 1-1/4"-7 UNC | 4.45 | excerpt | ZORO |
| heavy hex nut 1-1/4"-5 Acme | 3.19 | excerpt | ZORO |
| heavy hex nut 1-1/2"-4 Acme | 6 | estimate | 1-1/4 Acme nut price scaled by weight |
| hex nut 1-1/4"-7 UNC | 3 | estimate | typical; no listing read |
| hex nut 3/4"-10 UNC | 0.8 | estimate | typical; no listing read |
| stop collar | 0.5 | estimate | a cut ring of scrap pipe or a flat washer |
| bolt 1/2 x 6 A307 | 2.5 | estimate | typical; no listing read |
| bolt 5/8 x 5 Gr 5 | 3.5 | estimate | typical; no listing read |
| lag 3/8 x 4 | 1.09 | excerpt | HILLMAN |
| hanger bolt 3/8 x 5 | 1.5 | estimate | typical; no listing read |
| nut 3/8-16 | 0.15 | estimate | typical |
| fender washer 3/8 | 0.4 | estimate | typical |

## How the estimates were made

- **No listing for a size:** price by weight at the listed rate for the nearest listed size from the same seller.
- **1-1/2 in-4 Acme rod:** Roton's listed price for its 1-1/2 in stub Acme screw ($31.72 per ft) as a stand-in. Nuts: the 1-1/4 in Acme heavy hex nut price scaled by weight.
- **Common hardware with no listing read** (1 in nuts, coupling nut, bolts): typical hardware-store prices from memory. Replace them with the shelf price.
- **Surplus steel:** $0.75 per lb against listed specials of $0.60 to $0.74 per lb for full plates. Yard prices for small pieces vary; older forum reports for Houston range from $0.50 to $1.50 per lb.
- **Consumables:** weld metal from the weld schedule at 60 % electrode efficiency and $2.70 per lb (E7018, 10 lb box at $26.95); $0.35 of cut-off wheel per cut; $1 of paint per jack.
