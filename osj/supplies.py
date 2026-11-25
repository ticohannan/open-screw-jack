# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Where to buy each line of a cut list: seller, item number, link, finish and whether the part is welded.
Read on 2026-11-24 and 2026-11-25; tags point at docs/bibliography.md sections 7 and 9.  A proposal, not an endorsement:
prices and stock change, and a local fastener counter may beat all of them."""
import re

SSLP_FLAT = "https://www.steelsupplylp.com/structural-steel/steel-supply-store/flat/flat-carbon-steel"
TIM = "https://www.texasironandmetal.com/buy-surplus/steel/plate/"
# item-name pattern -> list of dict(seller, item, url, note)
SRC = [
    (r"^flat bar", [dict(seller="Steel Supply, L.P. (Houston, walk-in or web)", item="A36 flat bar, pick the size and cut length", url=SSLP_FLAT, note="hot-rolled, bare: weldable as is"),
                    dict(seller="Texas Iron & Metal (Houston, surplus yard)", item="less-than-prime plate and bar by the pound", url=TIM, note="ask for drops; cut to size yourself")]),
    (r'^2" Sch 40 pipe', [dict(seller="Steel Supply, L.P.", item="SKU 183107, BP2.00 S/40 x 10.5 ft", url="https://www.steelsupplylp.com/sku/183107", note="black A53 ERW, plain ends: weldable (wire-brush the mill varnish)")]),
    (r'^2-1/2" Sch 40 pipe', [dict(seller="Steel Supply, L.P.", item="SKU 183099", url="https://www.steelsupplylp.com/sku/183099", note="black A53")]),
    (r'^3" Sch 40 pipe', [dict(seller="Steel Supply, L.P.", item="SKU 183095", url="https://www.steelsupplylp.com/sku/183095", note="black A53")]),
    (r'^1-1/4" Sch 40 pipe', [dict(seller="Steel Supply, L.P.", item="SKU 183120, 1-1/4 S/40 x 10.5 ft", url="https://steelsupplylp.com/sku/183120", note="black A53; price not read, estimated by weight"),
                             dict(seller="The Home Depot", item="Model 1148PBL, 1-1/4 in x 48 in black pipe", url="https://www.homedepot.com/p/PLUMBFLEX-1-1-4-in-x-48-in-Black-Steel-Pipe-1148PBL/307789987", note="$30.10; threaded ends, cut them off")]),
    (r'^1-1/4" Sch 80 pipe', [dict(seller="Steel Supply, L.P.", item="SKU 100241, 21 ft", url="https://steelsupplylp.com/sku/100241", note="black")]),
    (r'^1-1/2" Sch 40 pipe', [dict(seller="Steel Supply, L.P.", item="black ERW pipe page", url="https://steelsupplylp.com/structural-steel/steel-supply-store/ss-pipe/black-erw", note="a 1 in offcut is enough")]),
    (r'^1"-8 UNC rod', [dict(seller="Bolt Depot", item="product 23615, 1\"-8 x 3 ft, steel PLAIN finish", url="https://boltdepot.com/Product-Details?product=23615", note="plain low-carbon: weldable. Do not buy 23670 (zinc)")]),
    (r'^3/4"-10 UNC rod', [dict(seller="US Cargo Control", item="SKU TRA-3436, 3/4-10 x 3 ft A307, plain", url="https://www.uscargocontrol.com/products/3-4-10-x-36-a307-threaded-rod-plain-finish", note="plain: weldable"),
                          dict(seller="Zoro", item="G400417931 (Huyett TC-0750-36), plain", url="https://www.zoro.com/huyett-threaded-rod-34-10-plain-finish-tc-0750-36/i/G400417931", note="$28.95")]),
    (r'^1-1/4"-7 UNC rod', [dict(seller="Zoro", item="G3145344", url="https://www.zoro.com/i/G3145344/", note="finish not read: check before welding")]),
    (r'^1-1/2"-4 Acme rod', [dict(seller="Roton Products (mail order)", item="part 59287, 1-1/2 - 4 Acme steel lead screw, per foot", url="https://www.roton.com/family/acme-right-screws-and-nuts-7059287/", note="finish and grade not stated on the page: ask before welding")]),
    (r'^1-1/4"-5 Acme rod', [dict(seller="Roton Products (mail order)", item="part 59474, $18.83 per foot, cut to length", url="https://roton.com/family/acme-right-screws-and-nuts-7059474", note="finish and grade not stated: ask; shipping not checked"),
                            dict(seller="Zoro (Big Bolt)", item="RODG211456, plain low-carbon, 6 ft, $83.45, sold in 5s", url="https://zoro.com/big-bolt-acme-thread-low-carbon-steel-rod-right-hand-thread-1-14in-dia-5-tpi-6-l-rodg211456/i/G710867556", note="free shipping; worth it from about 16 jacks"),
                            dict(seller="Houston fastener houses (Bayou City Bolt, Fastenal 3600 Harrisburg)", item="call for 1-1/4-5 plain Acme rod", url="", note="no price or stock read; do not accept B7 (alloy) for a welded screw")]),
    (r'^coupling nut 1"-8', [dict(seller="Zoro", item="G013330634 (Huyett NUTP00-1000-2750A56P), Grade A, PLAIN, 2-3/4 long, 1-3/8 across flats", url="https://www.zoro.com/huyett-coupling-nut-1-8-steel-grade-a-plain-2-34-in-lg-1375-in-hex-wd-nutp00-1000-2750a56p/i/G013330634/", note="sold in 2s. Plain is needed only where the nut is welded (X1)"),
                             dict(seller="US Cargo Control", item="SKU ACN1-234, A563, plain", url="https://www.uscargocontrol.com/products/1-x-2-3-4-conquest-a563-coupler-nut", note="$9.49")]),
    (r'^coupling nut 3/4"-10', [dict(seller="Zoro", item="G2643155 (250468BG), Grade 2, zinc, 2-1/4 long, 1-1/8 across flats, 2-pack", url="https://zoro.com/zoro-select-coupling-nut-34-10-steel-grade-2-zinc-plated-2-14-in-lg-1-18-in-hex-wd-2-pk-250468bg/i/G2643155", note="not welded on J1, so zinc is acceptable")]),
    (r'^hex nut 1"-8', [dict(seller="US Cargo Control", item="SKU HNG2-100, Grade 2, PLAIN, 1-1/2 wrench", url="https://www.uscargocontrol.com/products/1-8-conquest-grade-2-hex-nut-plain-finish", note="welded to the screw: buy plain")]),
    (r'^hex nut 3/4"-10', [dict(seller="US Cargo Control", item="SKU HNG2-34, Grade 2, PLAIN, 1-1/8 wrench", url="https://www.uscargocontrol.com/products/3-4-10-conquest-grade-2-hex-nut-plain-finish", note="welded to the screw: buy plain; price not read")]),
    (r'^heavy hex nut 1-1/2"-4 Acme', [dict(seller="Roton Products", item="part 89426, steel hex nut, 2-3/8 across flats, 1-1/2 long", url="https://www.roton.com/family/acme-right-screws-and-nuts-7059287/", note="grade not stated: ask before welding; static rating 54,000 lb")]),
    (r'^heavy hex nut 1-1/4"-5 Acme', [dict(seller="Zoro", item="G222604021 (ZMG58141), medium carbon, plain, sold in 12s", url="https://www.zoro.com/zmg-fasteners-plus-1-14-5-acme-heavy-hex-nut-right-hd-med-carb-steel-plain-zmg58141/i/G222604021/", note="$3.19 each; on C1A the nuts are loose (not welded)"),
                                    dict(seller="eBay", item="3-pack, 2 in across flats, 1.25 thick", url="https://ebay.com/itm/356730223852", note="$25.99 for 3"),
                                    dict(seller="GoVets (Keystone)", item="Grade 5, 2 in across flats, minimum 3", url="https://govets.com/keystone-310-06055743.html", note="$11.99 each, free shipping")]),
    (r'^heavy hex nut 1-1/4"-7', [dict(seller="Zoro", item="G3318765, Grade A, zinc", url="https://www.zoro.com/zoro-select-heavy-hex-nut-1-14-7-steel-grade-a-zinc-plated-2332-in-ht-u113911250001/i/G3318765/", note="zinc: grind before welding, or find plain")]),
    (r"^lag 3/8 x 4", [dict(seller="Walmart (Hillman)", item="3/8 x 4 hex lag, zinc, 50-pack", url="https://www.walmart.com/ip/The-Hillman-Group-3-8-Zinc-Plated-Steel-Hex-Lag-Screw/125350505", note="not welded")]),
    (r"^lag 1/4 x 1-1/2", [dict(seller="Zoro", item="G0584385, zinc, 100-pack", url="https://www.zoro.com/zoro-select-lag-screw-14-in-1-12-in-steel-zinc-plated-hex-external-hex-drive-100-pk-u082800250150/i/G0584385", note="not welded")]),
    (r"treated Southern Pine$", [dict(seller="The Home Depot", item="pressure-treated No.2, 8 ft", url="https://homedepot.com/p/Unbranded-4-in-x-4-in-x-8-ft-2-Pine-Pressure-Treated-Lumber-256276/100066791", note="pick the straightest; let it dry before trusting dry values")]),
    (r"^bolt 5/8", [dict(seller="any fastener counter", item="5/8-11 x 5 hex bolt, Grade 5", url="", note="no listing read")]),
    (r"^bolt 1/2", [dict(seller="any fastener counter", item="1/2-13 x 6 hex bolt, A307", url="", note="no listing read")]),
    (r"^stop collar", [dict(seller="shop scrap", item="a 1/4 in ring cut from pipe, or a flat washer", url="", note="welded: bare steel")]),
    (r"^shim set", [dict(seller="shop scrap", item="sheet metal, hardboard, plywood strips", url="", note="")]),
    (r"^electrodes", [dict(seller="Zoro", item="G216305316, E7018 1/8 in, 10 lb", url="https://www.zoro.com/hyw-products-e7018-18in-premium-arc-stick-electrodes-14in-welding-rod-10-pound-box-47018180/i/G216305316/", note="keep dry; E71T-11 flux core is the wire-feed equivalent")]),
]

LUBRICANTS = [   # name, price, size, seller/url, tag
    ("Moly-lithium EP grease, NLGI 2 (Super Tech)", 5.32, "14 oz cartridge", "https://www.walmart.com/ip/235342424", "WM-LUBE"),
    ("Moly-fortified lithium-complex EP grease (Valvoline)", 9.10, "14.1 oz cartridge", "https://www.walmart.com/ip/1190977679", "WM-LUBE"),
    ("SAE 30 engine oil (Super Tech)", 4.48, "1 quart", "https://www.walmart.com/ip/16565394", "WM-LUBE"),
    ("Anti-seize paste (Permatex, aluminium-copper-graphite)", 11.57, "8 oz brush-top", "https://www.walmart.com/ip/Permatex-Anti-Seize-Lubricant-8-00-oz-Brush-Top-Bottle-Each/20056284", "WM-LUBE"),
]

BOTTLE_JACKS = [  # name, closed, raised, price, url, tag
    ("Pro-Lift B-S12D, 12 ton shorty", 6.0, 10.5, None, "https://www.zoro.com/pro-lift-bottle-jack-shorty-hydraulic-12-tons-b-s12d/i/G7442517/", "ZORO-BJ"),
    ("JET JHJ-12-1/2L, 12-1/2 ton low profile", 6.75, 13.375, None, "https://jettools.com/jhj-12-1-2l-12-1-2-ton-low-profile-hydraulic-bottle-jack", "JET-BJ"),
    ("Sunex 4412S, 12 ton short", 7.5, 14.375, 182.99, "https://www.zoro.com/sunex-fully-welded-short-bottle-jack-12-tons-4412s/i/G1703989", "ZORO-BJ"),
    ("4 ton bottle jack (Walmart listing)", 6.75, 12.25, 34.99, "https://www.walmart.com/ip/4-Ton-Bottle-Jack/45083198", "WM-BJ"),
]


def sources(item):
    for pat, lst in SRC:
        if re.search(pat, item):
            return lst
    return []
