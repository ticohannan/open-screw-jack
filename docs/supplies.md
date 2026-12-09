# Supplies: where to buy, wrenches, lubricant

Made by `analysis/16_supplies.py` from the cut lists, `osj/cost.py` and `osj/supplies.py`. Listings were read on 2026-11-24 and 2026-11-25.
Sellers are proposals from what was found online; a Houston fastener counter may stock the same parts. Tags are in `docs/bibliography.md`, sections 7, 9 and 10.

## Summary

- **Buy threaded rod and every welded nut in plain (black) finish.** The 1 in (25.4 mm) rod priced in the first cost table was zinc-plated; that was wrong for a welded part and is corrected here. Plain 1"-8 x 3 ft (0.914 m) rod is Bolt Depot product 23615, $37.91, or $89.13 for three.
- **Nothing here is hot-dip galvanized.** Zinc-plated parts appear only where they are not welded: lag screws, and the loose coupling nut on J1.
- **Lubricant: a moly EP grease, about $5 a cartridge.** SAE 30 engine oil works and is in the sourced friction range; it takes about 1.4 times the torque of grease by this estimate and has to be re-applied, because it runs off a vertical thread.
- **Wrenches:** 1 in (25.4 mm) for J1, J1L, 1-1/8 in (28.6 mm) for J1L, 1-3/8 in (34.9 mm) for C1, J1-C, TC, J1-CL, 1-1/2 in (38.1 mm) for X1, J1-CL, 2 in (50.8 mm) for C1A, TS, 2-3/8 in (60.3 mm) for S1, X2. Table under [Wrenches](#wrenches).
- **Acme parts are mail-order** and the maker's page does not state the steel grade or finish. Ask before welding them.

## Is the all-thread galvanized?

No, but the answer needed checking. What was priced before was Mutual Screw's zinc-plated 1"-8 rod ($18.94 each in a 3-pack). Zinc-plated is electroplated, not hot-dip galvanized, but it should not be welded either: zinc boils out of the joint, leaves a porous weld, and the fume causes metal fume fever [AWS-ZN]*.

| part | what to buy | why |
|---|---|---|
| 1"-8 and 3/4"-10 threaded rod | plain finish, low carbon (A307 / Grade A) | head plates, stop nuts and wrench nuts are welded to it |
| nuts welded to the rod or to a plate | plain finish, Grade 2 or Grade A | low carbon welds without preheat; Grade 5, Grade 8 and 2H nuts are medium carbon or heat treated |
| coupling nut on C1, J1, J1-C, TC | either finish | it is loose on the cap plate, never welded |
| coupling nut on X1 | plain, Grade A | it is welded through the base plate |
| Acme rod and nuts | as the maker supplies; ask the grade | S1 and TS tack them; X2 welds them structurally |
| lag screws | zinc-plated is fine | not welded |
| pipe | black (not galvanized) | wire-brush the mill varnish at the joint |

If a plated part must be welded, grind the plating off to bright steel 1 in (25.4 mm) back from the joint, weld outdoors or with extraction, and stay out of the plume.
Cost effect of the correction: C1 rises about $6 a jack at ten.

## Shopping lists, 10 jacks

Quantities buy whole sticks; leftovers are in `docs/cost.md`. "excerpt" prices came from a search-result excerpt of the seller's page; "estimate" has no listing behind it.

### C1A: Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts

For 10 jacks: $559 ($56 each); 13 % of that is estimated prices. Welded bought parts: rod (head plate and stop nut), stop nut. The two Acme nuts are loose, so buy plain low-carbon rod, not B7.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.89 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| 1-1/4"-5 Acme rod | 8.2 ft cut to length | 154.96 | listed | [Roton Products (mail order)](https://roton.com/family/acme-right-screws-and-nuts-7059474) | part 59474, $18.83 per foot, cut to length | finish and grade not stated: ask; shipping not checked | [Zoro (Big Bolt)](https://zoro.com/big-bolt-acme-thread-low-carbon-steel-rod-right-hand-thread-1-14in-dia-5-tpi-6-l-rodg211456/i/G710867556): RODG211456, plain low-carbon, 6 ft, $83.45, sold in 5s (free shipping; worth it from about 16 jacks); Houston fastener houses (Bayou City Bolt, Fastenal 3600 Harrisburg): call for 1-1/4-5 plain Acme rod (no price or stock read; do not accept B7 (alloy) for a welded screw) |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.56 | excerpt | [Zoro](https://www.zoro.com/zmg-fasteners-plus-1-14-5-acme-heavy-hex-nut-right-hd-med-carb-steel-plain-zmg58141/i/G222604021/) | G222604021 (ZMG58141), medium carbon, plain, sold in 12s | $3.19 each; on C1A the nuts are loose (not welded) | [eBay](https://ebay.com/itm/356730223852): 3-pack, 2 in across flats, 1.25 thick ($25.99 for 3); [GoVets (Keystone)](https://govets.com/keystone-310-06055743.html): Grade 5, 2 in across flats, minimum 3 ($11.99 each, free shipping) |
| stop collar | 10 each | 5.00 | estimate | shop scrap | a 1/4 in ring cut from pipe, or a flat washer | welded: bare steel | - |
| lag 3/8 x 4 | 20 each | 21.80 | excerpt | [Walmart (Hillman)](https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505) | 3/8 x 4 hex lag, zinc, 50-pack | not welded | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 66.87 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### C1: Cost build: 2" pipe, 1"-8 all-thread, coupling nut, 4 x 3/8 plates, 4 x 6 head

For 10 jacks: $577 ($58 each); 11 % of that is estimated prices. Welded bought parts: rod (head plate and stop nut), stop nut. The coupling nut is loose.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.89 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| 1"-8 UNC rod | 4 x 3 ft | 127.04 | excerpt | [Bolt Depot](https://boltdepot.com/Product-Details?product=23615) | product 23615, 1"-8 x 3 ft, steel PLAIN finish | plain low-carbon: weldable. Do not buy 23670 (zinc) | - |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | [Zoro](https://www.zoro.com/huyett-coupling-nut-1-8-steel-grade-a-plain-2-34-in-lg-1375-in-hex-wd-nutp00-1000-2750a56p/i/G013330634/) | G013330634 (Huyett NUTP00-1000-2750A56P), Grade A, PLAIN, 2-3/4 long, 1-3/8 across flats | sold in 2s. Plain is needed only where the nut is welded (X1) | [US Cargo Control](https://www.uscargocontrol.com/products/1-x-2-3-4-conquest-a563-coupler-nut): SKU ACN1-234, A563, plain ($9.49) |
| hex nut 1"-8 UNC | 10 each | 13.90 | excerpt | [US Cargo Control](https://www.uscargocontrol.com/products/1-8-conquest-grade-2-hex-nut-plain-finish) | SKU HNG2-100, Grade 2, PLAIN, 1-1/2 wrench | welded to the screw: buy plain | - |
| lag 3/8 x 4 | 20 each | 21.80 | excerpt | [Walmart (Hillman)](https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505) | 3/8 x 4 hex lag, zinc, 50-pack | not welded | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 66.32 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### S1: Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head

For 10 jacks: $1,141 ($114 each); 18 % of that is estimated prices. Welded bought parts: rod (head plate and stop collar); the two Acme nuts are tack-welded to each other.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 6 | 1 x 10 ft | 111.22 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.89 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| flat bar 3/8 x 4 | 1 x 4 ft | 41.75 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1-1/2"-4 Acme rod | 8.6 ft cut to length | 192.89 | listed | [Roton Products (mail order)](https://www.roton.com/family/acme-right-screws-and-nuts-7059287/) | part 59287, 1-1/2 - 4 Acme steel lead screw, per foot | finish and grade not stated on the page: ask before welding | - |
| flat bar 3/4 x 4 | 2 x 4 ft | 138.08 | estimate | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| heavy hex nut 1-1/2"-4 Acme | 20 each | 437.20 | listed | [Roton Products](https://www.roton.com/family/acme-right-screws-and-nuts-7059287/) | part 89426, steel hex nut, 2-3/8 across flats, 1-1/2 long | grade not stated: ask before welding; static rating 54,000 lb | - |
| stop collar | 10 each | 5.00 | estimate | shop scrap | a 1/4 in ring cut from pipe, or a flat washer | welded: bare steel | - |
| lag 3/8 x 4 | 60 each | 65.40 | excerpt | [Walmart (Hillman)](https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505) | 3/8 x 4 hex lag, zinc, 50-pack | not welded | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 67.26 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### X1: Low-clearance cost build: 1"-8 all-thread in a coupling nut recessed through a 4 x 3/8 base, loose 4 x 6 head

For 10 jacks: $428 ($43 each); 15 % of that is estimated prices. Welded bought parts: rod, coupling nut (structural weld to the base plate), wrench nut.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 1 x 4 ft | 41.75 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1"-8 UNC rod | 3 x 3 ft | 89.13 | excerpt | [Bolt Depot](https://boltdepot.com/Product-Details?product=23615) | product 23615, 1"-8 x 3 ft, steel PLAIN finish | plain low-carbon: weldable. Do not buy 23670 (zinc) | - |
| flat bar 1/2 x 4 | 1 x 10 ft | 95.77 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2" Sch 40 pipe | 1 x 0.833333 ft | 10.62 | excerpt | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | [Zoro](https://www.zoro.com/huyett-coupling-nut-1-8-steel-grade-a-plain-2-34-in-lg-1375-in-hex-wd-nutp00-1000-2750a56p/i/G013330634/) | G013330634 (Huyett NUTP00-1000-2750A56P), Grade A, PLAIN, 2-3/4 long, 1-3/8 across flats | sold in 2s. Plain is needed only where the nut is welded (X1) | [US Cargo Control](https://www.uscargocontrol.com/products/1-x-2-3-4-conquest-a563-coupler-nut): SKU ACN1-234, A563, plain ($9.49) |
| hex nut 1"-8 UNC | 10 each | 13.90 | excerpt | [US Cargo Control](https://www.uscargocontrol.com/products/1-8-conquest-grade-2-hex-nut-plain-finish) | SKU HNG2-100, Grade 2, PLAIN, 1-1/2 wrench | welded to the screw: buy plain | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 62.80 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### X2: Low-clearance strength build: 1-1/2"-4 Acme in two nuts recessed through a 6 x 1/2 base, loose 4 x 8 x 3/4 head

For 10 jacks: $1,181 ($118 each); 18 % of that is estimated prices. Welded bought parts: rod, both Acme nuts (structural weld), wrench nut.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 1/2 x 6 | 1 x 10 ft | 149.84 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1-1/2"-4 Acme rod | 6.7 ft cut to length | 148.73 | listed | [Roton Products (mail order)](https://www.roton.com/family/acme-right-screws-and-nuts-7059287/) | part 59287, 1-1/2 - 4 Acme steel lead screw, per foot | finish and grade not stated on the page: ask before welding | - |
| flat bar 3/4 x 4 | 2 x 4 ft | 138.08 | estimate | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 3" Sch 40 pipe | 2 x 0.21875 ft | 18.98 | excerpt | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183095) | SKU 183095 | black A53 | - |
| heavy hex nut 1-1/2"-4 Acme | 30 each | 655.80 | listed | [Roton Products](https://www.roton.com/family/acme-right-screws-and-nuts-7059287/) | part 89426, steel hex nut, 2-3/8 across flats, 1-1/2 long | grade not stated: ask before welding; static rating 54,000 lb | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 69.77 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### J1: Joist jack, sized to the joist: 1-1/4" pipe, 3/4"-10 all-thread, coupling nut, channel head for one 2x, lag hole each side

For 10 jacks: $375 ($37 each); 44 % of that is estimated prices. Welded bought parts: rod (head plate and stop nut), stop nut. The coupling nut is loose.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 1/4 x 4 | 3 x 4 ft | 57.00 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1-1/4" Sch 40 pipe | 1 x 10.5 ft | 48.97 | estimate | [Steel Supply, L.P.](https://steelsupplylp.com/sku/183120) | SKU 183120, 1-1/4 S/40 x 10.5 ft | black A53; price not read, estimated by weight | [The Home Depot](https://www.homedepot.com/p/PLUMBFLEX-1-1-4-in-x-48-in-Black-Steel-Pipe-1148PBL/307789987): Model 1148PBL, 1-1/4 in x 48 in black pipe ($30.10; threaded ends, cut them off) |
| flat bar 1/4 x 3 | 1 x 4 ft | 19.42 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 3/4"-10 UNC rod | 4 x 3 ft | 79.96 | excerpt | [US Cargo Control](https://www.uscargocontrol.com/products/3-4-10-x-36-a307-threaded-rod-plain-finish) | SKU TRA-3436, 3/4-10 x 3 ft A307, plain | plain: weldable | [Zoro](https://www.zoro.com/huyett-threaded-rod-34-10-plain-finish-tc-0750-36/i/G400417931): G400417931 (Huyett TC-0750-36), plain ($28.95) |
| flat bar 1/4 x 2 | 3 x 4 ft | 34.53 | estimate | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| coupling nut 3/4"-10 UNC | 10 each | 45.80 | excerpt | [Zoro](https://zoro.com/zoro-select-coupling-nut-34-10-steel-grade-2-zinc-plated-2-14-in-lg-1-18-in-hex-wd-2-pk-250468bg/i/G2643155) | G2643155 (250468BG), Grade 2, zinc, 2-1/4 long, 1-1/8 across flats, 2-pack | not welded on J1, so zinc is acceptable | - |
| hex nut 3/4"-10 UNC | 10 each | 5.00 | excerpt | [US Cargo Control](https://www.uscargocontrol.com/products/3-4-10-conquest-grade-2-hex-nut-plain-finish) | SKU HNG2-34, Grade 2, PLAIN, 1-1/8 wrench | $0.50 each, sold singly (read 2026-12-08); welded to the screw: buy plain | - |
| lag 1/4 x 1-1/2 | 20 each | 1.80 | excerpt | [Zoro](https://www.zoro.com/zoro-select-lag-screw-14-in-1-12-in-steel-zinc-plated-hex-external-hex-drive-100-pk-u082800250150/i/G0584385) | G0584385, zinc, 100-pack | not welded | - |
| shim set | 10 each | 5.00 | estimate | shop scrap | sheet metal, hardboard, plywood strips |  | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 77.10 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### J1-C: Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side

For 10 jacks: $609 ($61 each); 19 % of that is estimated prices. Welded bought parts: rod (head plate and stop nut), stop nut. The coupling nut is loose.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 4 | 2 x 10 ft | 152.30 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2" Sch 40 pipe | 1 x 10.5 ft | 81.89 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| 1"-8 UNC rod | 4 x 3 ft | 127.04 | excerpt | [Bolt Depot](https://boltdepot.com/Product-Details?product=23615) | product 23615, 1"-8 x 3 ft, steel PLAIN finish | plain low-carbon: weldable. Do not buy 23670 (zinc) | - |
| flat bar 1/4 x 2 | 3 x 4 ft | 34.53 | estimate | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | [Zoro](https://www.zoro.com/huyett-coupling-nut-1-8-steel-grade-a-plain-2-34-in-lg-1375-in-hex-wd-nutp00-1000-2750a56p/i/G013330634/) | G013330634 (Huyett NUTP00-1000-2750A56P), Grade A, PLAIN, 2-3/4 long, 1-3/8 across flats | sold in 2s. Plain is needed only where the nut is welded (X1) | [US Cargo Control](https://www.uscargocontrol.com/products/1-x-2-3-4-conquest-a563-coupler-nut): SKU ACN1-234, A563, plain ($9.49) |
| hex nut 1"-8 UNC | 10 each | 13.90 | excerpt | [US Cargo Control](https://www.uscargocontrol.com/products/1-8-conquest-grade-2-hex-nut-plain-finish) | SKU HNG2-100, Grade 2, PLAIN, 1-1/2 wrench | welded to the screw: buy plain | - |
| lag 1/4 x 1-1/2 | 20 each | 1.80 | excerpt | [Zoro](https://www.zoro.com/zoro-select-lag-screw-14-in-1-12-in-steel-zinc-plated-hex-external-hex-drive-100-pk-u082800250150/i/G0584385) | G0584385, zinc, 100-pack | not welded | - |
| shim set | 10 each | 5.00 | estimate | shop scrap | sheet metal, hardboard, plywood strips |  | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 78.71 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

For 10 jacks: $964 ($96 each); 11 % of that is estimated prices. Welded bought parts: rod (to the base plate). The coupling nut is loose.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 3/8 x 6 | 1 x 10 ft | 111.22 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1"-8 UNC rod | 5 x 3 ft | 164.95 | excerpt | [Bolt Depot](https://boltdepot.com/Product-Details?product=23615) | product 23615, 1"-8 x 3 ft, steel PLAIN finish | plain low-carbon: weldable. Do not buy 23670 (zinc) | - |
| flat bar 3/8 x 4 | 3 x 4 ft | 125.25 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| flat bar 1/4 x 4 | 9 x 4 ft | 171.00 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 4x4 treated Southern Pine | 10 x 8 ft | 107.80 | excerpt | [The Home Depot](https://homedepot.com/p/Unbranded-4-in-x-4-in-x-8-ft-2-Pine-Pressure-Treated-Lumber-256276/100066791) | pressure-treated No.2, 8 ft | pick the straightest; let it dry before trusting dry values | - |
| coupling nut 1"-8 UNC | 10 each | 113.90 | excerpt | [Zoro](https://www.zoro.com/huyett-coupling-nut-1-8-steel-grade-a-plain-2-34-in-lg-1375-in-hex-wd-nutp00-1000-2750a56p/i/G013330634/) | G013330634 (Huyett NUTP00-1000-2750A56P), Grade A, PLAIN, 2-3/4 long, 1-3/8 across flats | sold in 2s. Plain is needed only where the nut is welded (X1) | [US Cargo Control](https://www.uscargocontrol.com/products/1-x-2-3-4-conquest-a563-coupler-nut): SKU ACN1-234, A563, plain ($9.49) |
| lag 3/8 x 4 | 60 each | 65.40 | excerpt | [Walmart (Hillman)](https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505) | 3/8 x 4 hex lag, zinc, 50-pack | not welded | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 104.40 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

### TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

For 10 jacks: $2,006 ($201 each); 6 % of that is estimated prices. Welded bought parts: rod (head plate and stop collar); the two Acme nuts are tack-welded to each other.

| item | buy for 10 | cost, $ | price status | proposed source | item number or description | finish and welding | also |
|---|---|---|---|---|---|---|---|
| flat bar 1/2 x 8 | 1 x 10 ft | 198.10 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 2-1/2" Sch 40 pipe | 5 x 10.5 ft | 608.90 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183099) | SKU 183099 | black A53 | - |
| 2" Sch 40 pipe | 5 x 10.5 ft | 409.45 | listed | [Steel Supply, L.P.](https://www.steelsupplylp.com/sku/183107) | SKU 183107, BP2.00 S/40 x 10.5 ft | black A53 ERW, plain ends: weldable (wire-brush the mill varnish) | - |
| flat bar 1/2 x 4 | 2 x 10 ft | 191.54 | listed | [Steel Supply, L.P. (Houston, walk-in or web)](https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel) | A36 flat bar, pick the size and cut length | hot-rolled, bare: weldable as is | [Texas Iron & Metal (Houston, surplus yard)](https://www.texasironandmetal.com/buy-surplus/steel/plate/): less-than-prime plate and bar by the pound (ask for drops; cut to size yourself) |
| 1-1/4" Sch 80 pipe | 1 x 21 ft | 136.50 | listed | [Steel Supply, L.P.](https://steelsupplylp.com/sku/100241) | SKU 100241, 21 ft | black | - |
| 1-1/4"-5 Acme rod | 10.8 ft cut to length | 203.99 | listed | [Roton Products (mail order)](https://roton.com/family/acme-right-screws-and-nuts-7059474) | part 59474, $18.83 per foot, cut to length | finish and grade not stated: ask; shipping not checked | [Zoro (Big Bolt)](https://zoro.com/big-bolt-acme-thread-low-carbon-steel-rod-right-hand-thread-1-14in-dia-5-tpi-6-l-rodg211456/i/G710867556): RODG211456, plain low-carbon, 6 ft, $83.45, sold in 5s (free shipping; worth it from about 16 jacks); Houston fastener houses (Bayou City Bolt, Fastenal 3600 Harrisburg): call for 1-1/4-5 plain Acme rod (no price or stock read; do not accept B7 (alloy) for a welded screw) |
| bolt 5/8 x 5 Gr 5 | 10 each | 35.00 | estimate | any fastener counter | 5/8-11 x 5 hex bolt, Grade 5 | no listing read | - |
| heavy hex nut 1-1/4"-5 Acme | 24 each | 76.56 | excerpt | [Zoro](https://www.zoro.com/zmg-fasteners-plus-1-14-5-acme-heavy-hex-nut-right-hd-med-carb-steel-plain-zmg58141/i/G222604021/) | G222604021 (ZMG58141), medium carbon, plain, sold in 12s | $3.19 each; on C1A the nuts are loose (not welded) | [eBay](https://ebay.com/itm/356730223852): 3-pack, 2 in across flats, 1.25 thick ($25.99 for 3); [GoVets (Keystone)](https://govets.com/keystone-310-06055743.html): Grade 5, 2 in across flats, minimum 3 ($11.99 each, free shipping) |
| stop collar | 10 each | 5.00 | estimate | shop scrap | a 1/4 in ring cut from pipe, or a flat washer | welded: bare steel | - |
| lag 3/8 x 4 | 60 each | 65.40 | excerpt | [Walmart (Hillman)](https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505) | 3/8 x 4 hex lag, zinc, 50-pack | not welded | - |
| electrodes, cut-off wheels, paint, one large drill bit | - | 75.93 | estimate | [Zoro](https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/) | G216305316, E7018 1/8 in, 10 lb | keep dry; E71T-11 flux core is the wire-feed equivalent | - |

Lists for other quantities: `python -c "from osj import designs as dz, cost; print(cost.batch_cost(dz.BY_KEY['C1'], 4))"`.

## Centering collars for the X head plates

The loose head plate of X1 and X2 is solid; a 1/4 in (6.3 mm) slice of pipe tack-welded under it, around the wrench nut, keeps it centered (`docs/portfolio/X1.md`, step "Collar").

| jack | wrench nut across corners | pipe | bore | where to get it | cost per collar |
|---|---|---|---|---|---|
| X1 | 1.73 in | 2" Sch 40 black | 2.067 in | an cutoff of the 2 in pipe bought for C1, C1A or S1; or a 2 x 10 in black steel nipple, Home Depot 202337722, $10.62, which gives about 25 slices [HD-NIP] | about $0.45 from the nipple; nothing from an cutoff |
| X2 | 2.74 in | 3" Sch 40 black | 3.068 in | a 3 in x close black nipple, Legend Valve 355-200E, $9.49 at Zoro [ZORO-NIP], about 8 slices; or an cutoff at Steel Supply, L.P. [SSLP] | about $1.20 |

Cut with a cut-off wheel, hacksaw or band saw; a pipe cutter leaves a rolled burr inside, which must be filed off so the nut turns freely. Black pipe only: a galvanized nipple must not be welded.

## Wrenches

Every hex a wrench goes on, for each recommended build, from the build's definition (`results/tables/wrench_kit.csv`). Inch wrenches: the metric figure is the same width, not a metric wrench size.

| build | screw | turned to lift | second hex | lag screws |
|---|---|---|---|---|
| C1 | 1"-8 UNC | 1-3/8 in (34.9 mm): the jacking nut | - | 9/16 in (14.3 mm)* for the 3/8 in (9.5 mm) lag screws |
| C1A | 1-1/4"-5 Acme | 2 in (50.8 mm): the jacking nut, a pair | - | 9/16 in (14.3 mm)* for the 3/8 in (9.5 mm) lag screws |
| S1 | 1-1/2"-4 Acme | 2-3/8 in (60.3 mm): the jacking nut, a pair | - | 9/16 in (14.3 mm)* for the 3/8 in (9.5 mm) lag screws |
| X1 | 1"-8 UNC | - | 1-1/2 in (38.1 mm): the nut welded to the screw under the loose head (this is the hex that is turned) | as on the build page, if lagged |
| X2 | 1-1/2"-4 Acme | - | 2-3/8 in (60.3 mm): the nut welded to the screw under the loose head (this is the hex that is turned) | as on the build page, if lagged |
| J1 | 3/4"-10 UNC | 1 in (25.4 mm): the jacking nut | - | as on the build page, if lagged |
| J1-C | 1"-8 UNC | 1-3/8 in (34.9 mm): the jacking nut | - | as on the build page, if lagged |
| TC | 1"-8 UNC | 1-3/8 in (34.9 mm): the jacking nut | - | 9/16 in (14.3 mm)* for the 3/8 in (9.5 mm) lag screws |
| TS | 1-1/4"-5 Acme | 2 in (50.8 mm): the jacking nut, a pair | - | 9/16 in (14.3 mm)* for the 3/8 in (9.5 mm) lag screws |
| J1L | 3/4"-10 UNC | 1 in (25.4 mm): the jacking nut | 1-1/8 in (28.6 mm): the nut welded to the screw under the loose head (hold it if the screw turns) | as on the build page, if lagged |
| J1-CL | 1"-8 UNC | 1-3/8 in (34.9 mm): the jacking nut | 1-1/2 in (38.1 mm): the nut welded to the screw under the loose head (hold it if the screw turns) | as on the build page, if lagged |

One set for every build: 1 in (25.4 mm) for J1, J1L, 1-1/8 in (28.6 mm) for J1L, 1-3/8 in (34.9 mm) for C1, J1-C, TC, J1-CL, 1-1/2 in (38.1 mm) for X1, J1-CL, 2 in (50.8 mm) for C1A, TS, 2-3/8 in (60.3 mm) for S1, X2.

Where each size comes from:

| design | what you turn | across flats, in (mm) | to lift | size from |
|---|---|---|---|---|
| C1 | 1"-8 coupling nut | 1-3/8 (34.9) | the nut, on the cap plate | two sellers' listings [ZORO-CN], [USCC] |
| C1A | 1-1/4"-5 Acme heavy hex nuts (pair) | 2 (50.8) | the nut, on the cap plate | seller's listing [ZORO], maker's page [ROTON] |
| S1 | 1-1/2"-4 Acme hex nuts (pair) | 2-3/8 (60.3) | the nut, on the cap plate | maker's page [ROTON-150] |
| X1 | 1"-8 hex nut welded on the screw | 1-1/2 (38.1) | the screw, under the loose head plate | seller's listing [USCC] |
| X2 | 1-1/2"-4 Acme hex nut welded on the screw | 2-3/8 (60.3) | the screw, under the loose head plate | maker's page [ROTON-150] |
| J1 | 3/4"-10 coupling nut | 1 (25.4) | the nut, on the cap plate | listings show 1 in (25.4 mm) (plain Grade A) and 1-1/8 in (28.6 mm) (zinc Grade 2) [ZORO-CN]: measure yours |
| J1-C | 1"-8 coupling nut | 1-3/8 (34.9) | the nut, on the cap plate | [ZORO-CN], [USCC] |
| TC | 1"-8 coupling nut under the post socket | 1-3/8 (34.9) | the nut | [ZORO-CN], [USCC] |
| TS | 1-1/4"-5 Acme hex nut (pair) | 2 (50.8) | the nut, on the cap plate | maker's page [ROTON] |
| M1 family | 1-1/4"-5 Acme hex nut | 2 (50.8) | the nut, on the cap plate | maker's page [ROTON] |
| TS pin | 5/8 in (15.9 mm) bolt used as the pin | 15/16 (23.8) | not turned under load | standard hex head, recalled* |
| 3/8 lag screws | base and head lags | 9/16 (14.3) | - | standard hex head, recalled* |
| 1/4 lag screws | joist lags on J1 | 7/16 (11.1) | - | standard hex head, recalled* |

Values marked * are standard sizes from memory, not read from a listing. Measure the nut you receive: coupling nuts of the same thread are sold in more than one width.
A 15 in (381 mm) adjustable wrench usually opens far enough for 1-1/2 in (38.1 mm) and a 24 in (610 mm) for 2-3/8 in (60.3 mm), but jaw capacity varies by maker; check before relying on one.
Under a low beam an open-end wrench takes a sixth of a turn per bite. A 2-3/8 in (60.3 mm) open-end is a large tool; a pipe wrench on the hex works and marks it.

### Holes

| hole | where | tool |
|---|---|---|
| 1-1/16 in (27 mm) | C1 and J1-C cap plates | 1-1/16 twist drill or annular cutter |
| 13/16 in (20.6 mm) | J1 cap plate | 13/16 twist drill |
| 1-9/16 in (39.7 mm) | S1 cap plate | annular cutter or hole saw |
| 1-5/8 in (41.3 mm) | X1 base plate (the coupling nut passes through) | bi-metal hole saw or annular cutter; or torch and grind |
| 2-13/16 in (71.4 mm) | X2 base plate | hole saw or annular cutter; or torch and grind |
| 7/16 in (11.1 mm) | plates drilled for 3/8 lags | twist drill |
| 5/16 in (7.9 mm) | J1 lugs, for 1/4 lags | twist drill |
| 2 and 3 in (76.2 mm) | 2x12 pads under X1 and X2 | wood hole saw or spade bit |

Drill the screw holes; do not torch them. The two large base-plate holes on X1 and X2 are the exception, because the weld closes the gap.

## Lubricant

### What the sources give

- Steel screw in a steel nut: friction 0.15 to 0.25 dry, 0.11 to 0.17 with machine oil [SHIGLEY-F]. SAE 30 engine oil is taken as machine oil.
- No sourced value was found for moly grease or anti-seize on a power screw. A torque-coefficient table for bolts gives 0.30 for plain black steel, 0.18 lubricated and 0.12 with anti-seize [BOWMAN-K]: anti-seize needs two-thirds the torque of an oiled bolt. That ratio is applied here and marked as an estimate (friction about 0.095).

### Torque at the wrench

| design | screw | load, lb (kN) | torque, ft-lb: dry, rusty or dirty | torque, ft-lb: dry, clean | torque, ft-lb: SAE 30 engine oil | torque, ft-lb: moly EP grease or anti-seize |
|---|---|---|---|---|---|---|
| X1 | 1"-8 UNC | 3,040 (13.5) | 95 | 65 | 47 | 33 |
| X2 | 1-1/2"-4 Acme | 3,040 (13.5) | 140 | 96 | 70 | 51 |
| C1 | 1"-8 UNC | 3,040 (13.5) | 92 | 63 | 46 | 33 |
| S1 | 1-1/2"-4 Acme | 3,040 (13.5) | 140 | 96 | 70 | 51 |
| J1 | 3/4"-10 UNC | 1,500 (6.67) | 34 | 23 | 17 | 12 |
| J1-C | 1"-8 UNC | 1,500 (6.67) | 46 | 31 | 23 | 16 |

| design | pull on an 18 in (457 mm) wrench, lb: dry, rusty or dirty | pull on an 18 in (457 mm) wrench, lb: dry, clean | pull on an 18 in (457 mm) wrench, lb: SAE 30 engine oil | pull on an 18 in (457 mm) wrench, lb: moly EP grease or anti-seize |
|---|---|---|---|---|
| X1 | 63 | 43 | 31 | 22 |
| X2 | 93 | 64 | 47 | 34 |
| C1 | 62 | 42 | 30 | 22 |
| S1 | 93 | 64 | 47 | 34 |
| J1 | 23 | 16 | 11 | 8 |
| J1-C | 30 | 21 | 15 | 11 |

Pier jacks at 3,040 lb (13.5 kN), joist jacks at 1,500 lb (6.67 kN). Greased, X1 takes about 33 ft-lb (44.7 N-m); oiled 47; dry 65.

### What to use

| lubricant | price, $ | size | listing |
|---|---|---|---|
| Moly-lithium EP grease, NLGI 2 (Super Tech) | 5.32 | 14 oz cartridge | [Walmart](https://www.walmart.com/ip/235342424) |
| Moly-fortified lithium-complex EP grease (Valvoline) | 9.10 | 14.1 oz cartridge | [Walmart](https://www.walmart.com/ip/1190977679) |
| SAE 30 engine oil (Super Tech) | 4.48 | 1 quart | [Walmart](https://www.walmart.com/ip/16565394) |
| Anti-seize paste (Permatex, aluminum-copper-graphite) | 11.57 | 8 oz brush-top | [Walmart](https://www.walmart.com/ip/Permatex-Anti-Seize-Lubricant-8-00-oz-Brush-Top-Bottle-Each/20056284) |

1. **Moly EP grease is the recommendation.** It stays on a vertical thread, keeps water out between uses, and its extreme-pressure solids are made for slow sliding under high contact pressure, which is what a jack thread is. One cartridge does every jack here many times over. Brush it into the thread and onto the face the nut turns on.
2. **SAE 30 engine oil is acceptable.** It is inside the sourced range, and the turning limit used in this study (1,450 psi (10.00 MPa) flank pressure) does not depend on which of the two is used. It drains and washes off, so oil the thread before every lift and expect the effort to climb as it thins out.
3. **Anti-seize has the lowest friction and the best protection against galling** of plain steel on plain steel. It costs about twice as much per ounce, stains everything, and holds grit.
4. **Dry is the case to avoid.** Rust or dirt on a dry thread roughly doubles the effort over oil and is where galling starts.

Self-locking: every screw here holds its load with any of these. Margin (friction over what the thread needs, before collar friction):

| design | SAE 30 engine oil | moly EP grease or anti-seize |
|---|---|---|
| X1 | 3.7 | 2.5 |
| X2 | 2.5 | 1.7 |
| C1 | 3.7 | 2.5 |
| S1 | 2.5 | 1.7 |
| J1 | 3.5 | 2.4 |
| J1-C | 3.7 | 2.5 |

The 1-1/2 in (38.1 mm) Acme screws (S1, X2) have the least margin. They still hold, but use grease, not a thin low-friction paste, and never leave a loaded jack as the only support.

## Bottle jacks that fit after the first stroke

| jack | closed, in | raised, in | price, $ | listing |
|---|---|---|---|---|
| Pro-Lift B-S12D, 12 ton shorty | 6.00 | 10.50 | - | [link](https://www.zoro.com/pro-lift-bottle-jack-shorty-hydraulic-12-tons-b-s12d/i/G7442517/) |
| JET JHJ-12-1/2L, 12-1/2 ton low profile | 6.75 | 13.38 | - | [link](https://jettools.com/jhj-12-1-2l-12-1-2-ton-low-profile-hydraulic-bottle-jack) |
| Sunex 4412S, 12 ton short | 7.50 | 14.38 | 182.99 | [link](https://www.zoro.com/sunex-fully-welded-short-bottle-jack-12-tons-4412s/i/G1703989) |
| 4 ton bottle jack (Walmart listing) | 6.75 | 12.25 | 34.99 | [link](https://www.walmart.com/ip/4-Ton-Bottle-Jack/45083198) |

Heights are the sellers' figures. With a 1-1/2 in (38.1 mm) pad they need 7-1/2 to 9 in (229 mm) under the beam (`docs/low_clearance.md`).

## Sellers to price against

Every seller the pages name, and Houston yards and fastener counters found as alternatives. A status of "listing" means a store or directory page shows the seller and what it stocks; no price was read there. Table `results/tables/sellers.csv`; sources in [`bibliography.md`](bibliography.md) under each tag.

| name | reach | kind | where | sells | tag | status |
|---|---|---|---|---|---|---|
| The Home Depot | Houston walk-in | home center | many Houston stores | ground-contact treated Southern Pine 2x4 to 6x6, black pipe nipples and 4 ft (1.22 m) pipe, lags | HD, HD-PT, HD-PIPE, HD-NIP, HD-NIP1 | prices read |
| Lowe's | Houston walk-in | home center | many Houston stores | treated lumber incl. 4x6, jack posts | LOWES, TIGER | prices read |
| 84 Lumber | Houston walk-in | lumber yard | 11203 Galveston Rd, Houston 77034 | treated lumber and timbers; lengths over 16 ft (4.88 m) | HOU-YARDS | listing |
| Stahlman Lumber Company | Houston walk-in | lumber yard | 13913 Greenland Dr, Stafford 77477 | yellow pine, treated and dimensional lumber, hardware | HOU-YARDS | listing |
| Big Z Lumber Co. | Houston walk-in | lumber yard | 7225 Cullen Blvd, Houston 77021 | lumber and hardware | HOU-YARDS | listing |
| Decks & Docks Lumber (Houston) | Houston walk-in | lumber yard | Houston yard (formerly Bayou City Lumber) | pressure-treated lumber and timbers, marine hardware | HOU-YARDS | listing |
| Steel Supply, L.P. | Houston walk-in | steel service center | 14130 West Rd and 10600 Telephone Rd, Houston | A36 flat bar, round bar, black Sch 40 and Sch 80 pipe, cut to length | SSLP, SSLP-RND | prices read |
| Texas Iron & Metal | Houston walk-in | surplus steel yard | 865 Lockwood Dr, Houston | less-than-prime plate, bar and pipe by the pound | TIM | prices read |
| Bayou City Bolt & Supply | Houston walk-in | fastener counter | 6331 Cullen Blvd, Houston 77021 | bolts, nuts, threaded rod, anchors; small quantities | HOU-YARDS | listing |
| Coastal Fastener Co. | Houston walk-in | fastener counter | 2415 W 11th St, Houston 77008 | bolts, nuts, washers; sells to walk-ins | HOU-YARDS | listing |
| Fastenal | Houston walk-in | fastener counter | 3600 Harrisburg Blvd, Houston | Acme and UNC rod, nuts, bolts (call for stock) |  | named; no price or stock read |
| Walmart | Houston walk-in | general store | many Houston stores | lag screws, grease and oil, bottle jacks, jack posts | WALMART, HILLMAN, WM-LUBE, WM-BJ | prices read |
| Zoro | online | industrial supply | ships | coupling nuts, Acme nuts and rod, lags, electrodes, pipe nipples, bottle jacks | ZORO, ZORO-CN, ZORO-ROD, ZORO-NIP, ZORO-BJ | prices read |
| Bolt Depot | online | fastener store | ships | plain-finish 1"-8 threaded rod | BOLTDEPOT | prices read |
| US Cargo Control | online | fastener store | ships | plain A563 coupling nuts, plain Grade 2 hex nuts, A307 rod | USCC | prices read |
| Roton Products | mail order | lead screws | ships | Acme rod by the foot, Acme nuts | ROTON, ROTON-150 | prices read |
| McMaster-Carr | online | industrial supply | ships | bell-base screw jacks (comparison) | MCM | listing |
| L.N. Curtis | online | fire and rescue supply | ships | Ellis screw jacks (comparison) | LNCURTIS | prices read |
| GoVets | online | industrial supply | ships | Grade 5 1-1/4-5 Acme heavy hex nuts | ACME-NUT-ALT | prices read |

## Prices seen on store pages

Dated web prices, for anyone pricing the same items elsewhere; a store's shelf price may differ. Table `results/tables/price_checks.csv`.

| item | seller | price | unit | date_read | tag |
|---|---|---|---|---|---|
| 4x4 x 8 ft #2 ground-contact treated SYP | The Home Depot | 10.68 | each | 2026-12-03 | HD-PT2 |
| 6x6 x 8 ft #2 ground-contact treated SP | The Home Depot | 29.18 | each | 2026-12-03 | HD-PT2 |
| 6x6 x 10 ft #2 ground-contact treated SP | The Home Depot | 40.88 | each | 2026-12-03 | HD-PT2 |
| 2x4 x 8 ft #2 Prime ground-contact treated SYP (WeatherShield) | The Home Depot | 5.58 | each | 2026-12-03 | HD-PT2 |
| 2x6 x 8 ft #2 Prime ground-contact treated SP (WeatherShield) | The Home Depot | 7.28 | each | 2026-12-03 | HD-PT2 |
| 1-1/4 in x 48 in black steel pipe (1148PBL) | The Home Depot | 30.10 | each | 2026-11-25 | HD-PIPE |
| 1 in x 6 in black steel nipple (PDB N1X6) | The Home Depot | 3.99 | each | 2026-12-02 | HD-NIP1 |
| 1/2 x 6 A36 flat bar, 10 ft | Steel Supply, L.P. | 149.84 | each | 2026-11-24 | SSLP |
| 1"-8 x 3 ft threaded rod, plain | Bolt Depot | 37.91 | each | 2026-11-25 | BOLTDEPOT |
| 1"-8 coupling nut, Grade A plain | Zoro | 11.39 | each | 2026-11-25 | ZORO-CN |
| 1"-8 A563 coupling nut, plain | US Cargo Control | 9.49 | each | 2026-11-25 | USCC |
| 1-1/4-5 Acme heavy hex nut, plain | Zoro | 3.19 | each (sold in 12s) | 2026-11-24 | ZORO |
| 1-1/4-5 Acme rod | Roton Products | 18.83 | per foot | 2026-11-24 | ROTON |
| 3/8 x 4 hex lag, zinc (Hillman) | Walmart | 54.74 | 50-pack | 2026-11-24 | HILLMAN |
| Moly-lithium EP grease, 14 oz | Walmart | 5.32 | each | 2026-11-25 | WM-LUBE |

## Not looked up

- Walk-in prices at Houston fastener suppliers, and prices at the lumber yards marked listing.
- 1/4 x 2 and 3/4 x 4 flat bar, and 1-1/4 in Schedule 40 pipe, at Steel Supply: priced by weight.
- The steel grade of Roton's Acme screws and nuts.
