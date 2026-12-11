# Material cost: 4, 10 and 16 jacks

Made by `analysis/11_cost_ranking.py` from the cut lists (`osj/cutlist.py`) and the price table in `osj/cost.py`.
Prices were read on 2026-11-24 and 2026-11-25 from the sellers' web listings. Where to buy each line, with item numbers: [`supplies.md`](supplies.md). Walk-in prices, tax and delivery will differ, and
labor and tools are not counted.

## Summary

- **The cost builds: C1A is about $56 per jack in a batch of 10 and $79 in a batch of 4; C1 is about $58 per jack in a batch of 10 and $85 in a batch of 4; with surplus steel about $42.** The strength build (S1) is about $114 and $158; with surplus steel about $89.
- **Batch size matters because steel is sold in sticks.** At 4 jacks most of what you pay for is left over. At 10 to 16 the cost per jack settles.
- **Surplus (less-than-prime) steel roughly halves the steel cost.** Texas Iron & Metal listed plate at $59.50 to $73.50 per 100 lb (445 N) in its July 2026 specials; $0.75 per lb is used here to allow for small pieces. Retail cut lengths at Steel Supply L.P. work out near $1.47 per lb for flat bar and $2.05 per lb for pipe.
- **Rod and nuts cost more than first priced.** The 1 in (25.4 mm) rod is now the plain-finish one ($37.91, or $89.13 for three) because it is welded; the first table used a zinc-plated rod at $18.94. The 1-1/2 in (38.1 mm) Acme rod ($22.31 per ft) and nut ($21.86) are now the maker's listed prices. C1 rose about $10 a jack at ten and S1 about $24.
- **Low-clearance and joist jacks:** X1 about $43 and X2 about $118 each at ten; J1 about $37 and J1-C about $61 (`low_clearance.md`).
- **For a tall 4x4 post, buying the screw hardware is cheaper than building it.** Import 4x4 shore jacks were listed near $39 and the Akron near $94, against $96 per TC including its post, lagged base and cap. Seller ratings were not verified.

## Cost per jack

![cost by quantity](../results/figs/R_cost_by_qty.png)

| design | 4 jacks: each, $ | 4: surplus steel, each, $ | 10 jacks: each, $ | 10: surplus steel, each, $ | share of the 10-jack cost that is estimated | 16 jacks: each, $ | 16: surplus steel, each, $ | one jack, stock used only, $ | weight, lb |
|---|---|---|---|---|---|---|---|---|---|
| D1-A | 44.2 | 23.3 | 25.8 | 18.1 | 0.48 | 26.8 | 16.8 | 27.1 | 7.3 |
| D1-B | 63.3 | 27.2 | 41 | 21.9 | 0.3 | 34.6 | 20.6 | 33.5 | 12.2 |
| D1-C | 64.3 | 26.4 | 32.4 | 21.1 | 0.37 | 35.5 | 19.8 | 31.6 | 10.2 |
| D1-D | 83.8 | 32.9 | 65.6 | 27.7 | 0.19 | 55 | 26.4 | 59 | 19.5 |
| D2-A | 96.7 | 42.4 | 76.5 | 37.1 | 0.2 | 78.2 | 35.8 | 73.2 | 28.2 |
| D2-B | 115.28 | 48.8 | 91.4 | 43.6 | 0.17 | 96.8 | 42.2 | 134.87 | 36.2 |
| D3-A | 90.5 | 54.6 | 60.7 | 49.4 | 0.16 | 63.3 | 48.1 | 80.1 | 15.7 |
| D3-B | 119.97 | 54.5 | 71.9 | 49.2 | 0.14 | 70.5 | 47.9 | 83.6 | 20 |
| D3-M | 36.6 | 24.1 | 21.1 | 16.9 | 0.46 | 19.6 | 15 | 12.8 | 3.1 |
| D4 | 17 | 17 | 11.3 | 11.3 | 0.58 | 9.78 | 9.78 | 8.76 | 7 |
| D5 | 79.1 | 62.2 | 60.9 | 51.2 | 0.13 | 58.8 | 50.8 | 45.6 | 30.9 |
| M1 | 212.63 | 59.3 | 99.9 | 48.3 | 0.19 | 87.1 | 47.9 | 86.9 | 25.5 |
| M1-F | 197.67 | 58.8 | 93.7 | 47.8 | 0.14 | 83.1 | 47.4 | 86.4 | 25.2 |
| M1-H | 183.42 | 61.3 | 94.9 | 50.3 | 0.28 | 92.5 | 50 | 91.2 | 28.5 |
| M2 | 100.80 | 29.4 | 46.4 | 24.1 | 0.26 | 43.9 | 22.8 | 37.9 | 15 |
| C1 | 85.3 | 53.4 | 57.7 | 41.9 | 0.11 | 51.2 | 39 | 51.1 | 12.9 |
| C1A | 79.2 | 47.2 | 55.9 | 40.1 | 0.13 | 50.5 | 38.3 | 46.1 | 14.6 |
| S1 | 158.00 | 94.6 | 114.07 | 89.4 | 0.18 | 114.67 | 88.1 | 105.09 | 24.1 |
| X1 | 70.8 | 37.9 | 42.8 | 32 | 0.15 | 37.1 | 29.8 | 31.7 | 7.8 |
| X2 | 149.77 | 102.18 | 118.12 | 96.9 | 0.18 | 114.52 | 95.6 | 103.93 | 19.5 |
| J1 | 56.3 | 34.6 | 37.5 | 27.3 | 0.44 | 35.4 | 25.5 | 27.2 | 9.8 |
| J1-C | 90.8 | 54.5 | 60.9 | 42.9 | 0.19 | 54 | 40.1 | 52.7 | 14.6 |
| TC | 127.77 | 79.5 | 96.4 | 71.8 | 0.11 | 87.8 | 69.8 | 77.4 | 46.9 |
| TS | 262.78 | 103.60 | 200.64 | 96.4 | 0.06 | 191.50 | 94.6 | 181.58 | 70.7 |

"Each" buys whole sticks at the listed cut lengths and divides by the batch. "Surplus steel" prices plate and pipe by weight at $0.75 per lb and everything else as listed.
"Stock used only" charges just the inches used, which a large batch approaches. Each batch also carries $35 for one large drill bit or cutter, plus electrodes, cut-off wheels and paint.

### Tall builds at 7, 8 and 9 ft (2.74 m)

| design | height, ft | allowable held at both ends, lb | weight, lb | 4: each, $ | 4: surplus, each, $ | 10: each, $ | 10: surplus, each, $ | 16: each, $ | 16: surplus, each, $ | $ per kip (10) |
|---|---|---|---|---|---|---|---|---|---|---|
| TC | 7 | 3,210.00 | 43.9 | 127.77 | 79.5 | 96.4 | 71.8 | 87.8 | 69.8 | 30 |
| TC | 8 | 2,750.00 | 46.9 | 127.77 | 79.5 | 96.4 | 71.8 | 87.8 | 69.8 | 35 |
| TC | 9 | 2,360.00 | 49.9 | 133.77 | 85.5 | 102.39 | 77.8 | 93.8 | 75.8 | 43.3 |
| TS | 7 | 8,280.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 24.2 |
| TS | 8 | 7,100.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 28.3 |
| TS | 9 | 5,830.00 | 70.7 | 262.78 | 103.60 | 200.64 | 96.4 | 191.50 | 94.6 | 34.4 |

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

Light telescoping jack posts are cheap, but their ratings are for a plumb, concentric load and most of the listings read here did not show one. They were not analyzed.

## What to buy for 10 jacks

### C1

| item | inches needed | buy | cost, $ | inches left over | status | source |
|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 140.00 | 2 x 10 ft | 152.30 | 100.00 | listed | SSLP |
| 2" Sch 40 pipe | 120.00 | 1 x 10.5 ft | 81.9 | 6 | listed | SSLP |
| 1"-8 UNC rod | 101.20 | 4 x 3 ft | 127.04 | 42.8 | excerpt | BOLTDEPOT |
| coupling nut 1"-8 UNC | 0 | 10 each | 113.90 | 0 | excerpt | ZORO-CN |
| hex nut 1"-8 UNC | 0 | 10 each | 13.9 | 0 | excerpt | USCC |
| lag 3/8 x 4 | 0 | 20 each | 21.8 | 0 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit | 0 |  | 66.3 | 0 | estimate | see osj/cost.py |

### S1

| item | inches needed | buy | cost, $ | inches left over | status | source |
|---|---|---|---|---|---|---|
| flat bar 3/8 x 6 | 60 | 1 x 10 ft | 111.22 | 60 | listed | SSLP |
| 2" Sch 40 pipe | 120.00 | 1 x 10.5 ft | 81.9 | 6 | listed | SSLP |
| flat bar 3/8 x 4 | 40 | 1 x 4 ft | 41.8 | 8 | listed | SSLP |
| 1-1/2"-4 Acme rod | 103.80 | 8.6 ft cut to length | 192.89 | 0 | listed | ROTON |
| flat bar 3/4 x 4 | 80 | 2 x 4 ft | 138.08 | 16 | estimate | by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut |
| heavy hex nut 1-1/2"-4 Acme | 0 | 20 each | 437.20 | 0 | listed | ROTON |
| stop collar | 0 | 10 each | 5 | 0 | estimate | a cut ring of scrap pipe or a flat washer |
| lag 3/8 x 4 | 0 | 60 each | 65.4 | 0 | excerpt | HILLMAN |
| electrodes, cut-off wheels, paint, one large drill bit | 0 |  | 67.3 | 0 | estimate | see osj/cost.py |

Line items for every design: `results/tables/cost_lines_10.csv`.

## Price table

Status: **listed** = read from the seller's page on 2026-11-24; **excerpt** = from a search-result excerpt of the seller's page, page not opened; **estimate** = no listing found, basis given.
Source tags are in `docs/bibliography.md`, sections 7 and 9.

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
| 2" Sch 40 black pipe, plain end | 0.833333 ft | 10.6 | 12.7 | excerpt | HD-NIP |
| 2-1/2" Sch 40 black pipe, plain end | 10.5 ft | 121.78 | 11.6 | listed | SSLP |
| 3" Sch 40 black pipe, plain end | 10.5 ft | 155.59 | 14.8 | listed | SSLP |
| 3" Sch 40 black pipe, plain end | 0.21875 ft | 9.49 | 43.4 | excerpt | ZORO-NIP |
| 1-1/4" Sch 80 black pipe, plain end | 21 ft | 136.50 | 6.5 | listed | SSLP |
| 1"-8 UNC rod | 3 ft | 37.9 | 12.6 | excerpt | BOLTDEPOT |
| 1-1/4"-7 UNC rod | 3 ft | 46.4 | 15.5 | excerpt | ZORO |
| 1-1/4"-5 Acme rod | 1 ft | 18.8 | 18.8 | listed | ROTON |
| 1-1/4"-5 Acme rod | 6 ft | 83.5 | 13.9 | excerpt | ZORO-BB |
| 1-1/2"-4 Acme rod | 1 ft | 22.3 | 22.3 | listed | ROTON |
| 3/4"-10 UNC rod | 3 ft | 20 | 6.66 | excerpt | USCC |
| 2x4 treated Southern Pine No.2 | 8 ft | 3.98 | 0.497 | excerpt | HD |
| 2x6 treated Southern Pine No.2 | 8 ft | 7.28 | 0.91 | excerpt | HD |
| 4x4 treated Southern Pine No.2 | 8 ft | 10.8 | 1.35 | excerpt | HD |
| 4x4 treated Southern Pine No.2 | 10 ft | 16.8 | 1.68 | excerpt | HD |
| 4x6 treated Southern Pine No.2 | 8 ft | 19.7 | 2.46 | excerpt | LOWES |
| 6x6 treated Southern Pine No.2 | 8 ft | 36.5 | 4.56 | excerpt | HD |

Any flat bar or pipe size not in the table is priced by weight at the retail rates above and marked as an estimate.

| item | price each, $ | status | source or basis |
|---|---|---|---|
| hex nut 1"-8 UNC | 1.39 | excerpt | USCC |
| coupling nut 1"-8 UNC | 11.4 | excerpt | ZORO-CN |
| coupling nut 3/4"-10 UNC | 4.58 | excerpt | ZORO-CN |
| lag 1/4 x 1-1/2 | 0.09 | excerpt | ZORO-CN |
| shim set | 0.5 | estimate | cutoffs of sheet metal, hardboard and plywood |
| nipple 1 x 6 | 3.99 | excerpt | HD-NIP1 |
| round bar 1 x 3 | 1.13 | estimate | by weight at the flat-bar price, +15 % |
| hex bolt 1"-8 UNC x 6 | 6 | estimate | typical A307 bolt; no listing read |
| heavy hex nut 1-1/4"-7 UNC | 4.45 | excerpt | ZORO |
| heavy hex nut 1-1/4"-5 Acme | 3.19 | excerpt | ZORO |
| heavy hex nut 1-1/2"-4 Acme | 21.9 | listed | ROTON |
| hex nut 1-1/4"-7 UNC | 3 | estimate | typical; no listing read |
| hex nut 3/4"-10 UNC | 0.5 | excerpt | USCC |
| stop collar | 0.5 | estimate | a cut ring of scrap pipe or a flat washer |
| bolt 1/2 x 6 A307 | 2.5 | estimate | typical; no listing read |
| bolt 5/8 x 5 Gr 5 | 3.5 | estimate | typical; no listing read |
| lag 3/8 x 4 | 1.09 | excerpt | HILLMAN |
| hanger bolt 3/8 x 5 | 1.5 | estimate | typical; no listing read |
| nut 3/8-16 | 0.15 | estimate | typical |
| fender washer 3/8 | 0.4 | estimate | typical |

## How the estimates were made

- **No listing for a size:** price by weight at the listed rate for the nearest listed size from the same seller.
- **Common hardware with no listing read** (bolts, 1-1/4 in (31.8 mm) nuts): typical hardware-store prices from memory. Replace them with the shelf price.
- **Surplus steel:** $0.75 per lb against listed specials of $0.60 to $0.74 per lb for full plates. Yard prices for small pieces vary; older forum reports for Houston range from $0.50 to $1.50 per lb.
- **Consumables:** weld metal from the weld schedule at 60 % electrode efficiency and $2.70 per lb (E7018, 10 lb (44 N) box at $26.95); $0.35 of cut-off wheel per cut; $1 of paint per jack.
