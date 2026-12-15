# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Material cost of each jack for a batch of N, from the cut list and a dated price table.

Prices were read on 2026-11-24 (web listings; walk-in prices will differ).  Each entry has a
status: "listed" (read from the seller's page that day), "excerpt" (from a search-result excerpt,
page not opened) or "estimate" (no listing found; the basis is stated).  Tags point at
docs/bibliography.md section 7.  Labor, tools, tax and delivery are not included.
"""
import math
from .cutlist import cutlist, welds, STEEL_LB_IN3
from .data import Pipe

RETAIL_LB = 1.47      # $/lb, Steel Supply L.P. 1/2 x 6 flat, 10 ft at $149.84 / 102 lb  [SSLP]
PIPE_LB = 2.05        # $/lb, mean of the 2, 2-1/2 and 3 in Sch 40 10.5 ft sticks [SSLP]
LTP_LB = 0.75         # $/lb, surplus / less-than-prime: Texas Iron & Metal plate specials were $59.50-73.50 per 100 lb
                      # (July 2026 list); 0.75 allows for small pieces and cutting.  estimate on a listed basis [TIM]
KERF = 0.125

# stock -> list of (stick length in, price $, status, source tag)
FLAT = {
    (0.25, 3.0): [(48, 19.42, "listed", "SSLP"), (92, 33.77, "listed", "SSLP")],
    (0.25, 4.0): [(48, 19.00, "listed", "SSLP"), (92, 35.14, "listed", "SSLP")],
    (0.25, 6.0): [(92, 47.76, "listed", "SSLP")],
    (0.375, 3.0): [(48, 33.45, "listed", "SSLP"), (92, 51.44, "listed", "SSLP")],
    (0.375, 4.0): [(48, 41.75, "listed", "SSLP"), (120, 76.15, "listed", "SSLP")],
    (0.375, 6.0): [(120, 111.22, "listed", "SSLP")],
    (0.375, 8.0): [(120, 152.43, "listed", "SSLP")],
    (0.5, 4.0): [(120, 95.77, "listed", "SSLP")],
    (0.5, 5.0): [(120, 126.02, "listed", "SSLP")],
    (0.5, 6.0): [(120, 149.84, "listed", "SSLP")],
    (0.5, 8.0): [(120, 198.10, "listed", "SSLP")],
}
PIPE_STICK = {   # a nipple's length is its plain middle plus the threads; a collar slice can come from either
    ("2", 40): [(126, 81.89, "listed", "SSLP"), (10, 10.62, "excerpt", "HD-NIP")],      # 2 x 10 in black nipple, Home Depot 202337722
    ("2-1/2", 40): [(126, 121.78, "listed", "SSLP")],
    ("3", 40): [(126, 155.59, "listed", "SSLP"), (2.625, 9.49, "excerpt", "ZORO-NIP")],  # 3 in x close black nipple, Zoro G1797689
    ("4", 40): [(126, round(10.79 / 12 * 126 * PIPE_LB, 2), "estimate", "by weight at the 2 to 3 in pipe price"), (6, round(20.59 * 10.79 / 7.58, 2), "estimate", "4 x 6 in black nipple, by weight from the 3 x 6 in nipple's $20.59 (Zoro G2606371)")],
    ("3-1/2", 40): [(126, round(9.11 / 12 * 126 * PIPE_LB, 2), "estimate", "by weight at the 2 to 3 in pipe price"), (6, 25.00, "estimate", "FERG-NIP")],   # 3-1/2 x 6 in black nipple, Ferguson 405989: price not shown; the 3 x 6 in black nipple's $20.59 (Zoro G2606371) times the weight ratio, 9.11/7.58 lb/ft
    ("1-1/4", 80): [(252, 136.50, "listed", "SSLP")],
}
ROD = {   # (label, material) -> (stick in, price, status, tag)
    ('1"-8 UNC', "LCROD"): [(36, 37.91, "excerpt", "BOLTDEPOT", (3, 89.13))],   # plain finish, product 23615; bag of 3 $89.13
                                                                              # (the zinc-plated rod priced before, $18.94 [MUTUAL], must not be welded)
    ('1-1/4"-7 UNC', "LCROD"): [(36, 46.39, "excerpt", "ZORO")],
    ('1-1/4"-5 Acme', "ACME-LC"): [(12, 18.83, "listed", "ROTON"),           # part 59474, sold by the foot, cut free; shipping not checked
                                   (72, 83.45, "excerpt", "ZORO-BB", (5, 417.25))],  # Big Bolt RODG211456, plain low carbon, 6 ft, sold in 5s, free shipping
    ('1-1/2"-4 Acme', "ACME-LC"): [(12, 22.31, "listed", "ROTON")],          # part 59287, per foot [ROTON-150]
    ('3/4"-10 UNC', "LCROD"): [(36, 19.99, "excerpt", "USCC")],              # plain A307, SKU TRA-3436
}
HARDWARE = {   # each
    'hex nut 1"-8 UNC': (1.39, "excerpt", "USCC"),                             # plain Grade 2, SKU HNG2-100, wrench 1-1/2
    'coupling nut 1"-8 UNC': (11.39, "excerpt", "ZORO-CN"),                  # plain Grade A, 2-3/4 x 1-3/8 AF, Zoro G013330634 (sold in 2s); $9.49 at [USCC]
    'coupling nut 3/4"-10 UNC': (4.58, "excerpt", "ZORO-CN"),                # zinc, 2-1/4 long, Zoro G2643155 (2 for $9.15); it is not welded
    "lag 1/4 x 1-1/2": (0.09, "excerpt", "ZORO-CN"),                         # 100 for $8.89, Zoro G0584385
    "shim set": (0.50, "estimate", "cutoffs of sheet metal, hardboard and plywood"),
    "nipple 1 x 6": (3.99, "excerpt", "HD-NIP1"),                            # 1 in x 6 in black steel nipple: one makes two half-pipe seats
    "round bar 1 x 3": (round(STEEL_LB_IN3 * 3.14159265 / 4 * 3.0 * RETAIL_LB * 1.15, 2), "estimate", "by weight at the flat-bar price, +15 %"),
    'hex bolt 1"-8 UNC x 6': (6.00, "estimate", "typical A307 bolt; no listing read"),
    'heavy hex nut 1-1/4"-7 UNC': (4.45, "excerpt", "ZORO"),
    'heavy hex nut 1-1/4"-5 Acme': (3.19, "excerpt", "ZORO"),               # sold in 12s ($38.28); Roton single $20.30
    'heavy hex nut 1-1/2"-4 Acme': (21.86, "listed", "ROTON"),               # part 89426, 2-3/8 across flats, 1-1/2 long [ROTON-150]
    'hex nut 1-1/4"-7 UNC': (3.00, "estimate", "typical; no listing read"),
    'hex nut 3/4"-10 UNC': (0.50, "excerpt", "USCC"),                        # plain Grade 2, SKU HNG2-34, wrench 1-1/8, sold singly (read 2026-12-08); $0.70 each in 50s at [ZORO-CN]
    "stop collar": (0.50, "estimate", "a cut ring of scrap pipe or a flat washer"),
    "bolt 1/2 x 6 A307": (2.50, "estimate", "typical; no listing read"),
    'coupling nut 1"-8 UNC ': (7.00, "estimate", ""),
    "bolt 5/8 x 5 Gr 5": (3.50, "estimate", "typical; no listing read"),
    "lag 3/8 x 4": (1.09, "excerpt", "HILLMAN"),                             # 50-pack $54.74
    "hanger bolt 3/8 x 5": (1.50, "estimate", "typical; no listing read"),
    "nut 3/8-16": (0.15, "estimate", "typical"),
    "fender washer 3/8": (0.40, "estimate", "typical"),
}
LUMBER = {   # nominal -> (length in, price, status, tag); pressure-treated Southern Pine No.2
    "2x4": [(96, 3.98, "excerpt", "HD")],
    "2x6": [(96, 7.28, "excerpt", "HD")],
    "4x4": [(96, 10.78, "excerpt", "HD"), (120, 16.78, "excerpt", "HD")],
    "4x6": [(96, 19.68, "excerpt", "LOWES")],
    "6x6": [(96, 36.48, "excerpt", "HD")],
}
CONSUMABLES = dict(rod_per_lb=2.70,          # E7018 1/8 in, 10 lb box $26.95 [ZORO-ROD] (excerpt)
                   rod_efficiency=0.60,       # deposited / bought, stick (estimate)
                   wheels_per_cut=0.35,       # share of a $3.50 cut-off wheel per cut (estimate)
                   paint=1.00)                # per jack (estimate)
TOOLING = 35.0        # one large drill bit or annular cutter for the screw hole (estimate), spread over the batch

COMMERCIAL = [  # name, price, rating as printed by the seller, tag, status
    ("Tiger Brand JS-15 telescoping floor jack, 12-15 in", 25.82, "not read", "WALMART", "excerpt"),
    ("Tiger Brand Super S jack post, 36 in", 46.97, "16,000 lb (seller's figure)", "WALMART", "excerpt"),
    ("Import 4x4 shore screw jack, 13.2-18.7 in", 39.44, "24,700 lb (seller's figure, not verified)", "WALMART", "excerpt"),
    ("Akron adjustable shore jack for a 4x4", 94.30, "not read", "WALMART", "excerpt"),
    ("Ellis SJ-4 screw jack for a 4x4 post", 170.44, "15,000 lb at 4 ft, 12,000 lb at 6 ft, 2.5:1", "LNCURTIS", "excerpt"),
    ("Tel-O-Post 79G floor jack, to 93 in", 60.38, "not read", "WALMART", "excerpt"),
    ("Akron C-79 floor jack, 4 ft 5 in to 7 ft 9 in", 258.59, "not read", "WALMART", "excerpt"),
]


def _lb_per_in(stock):
    kind = stock[0]
    if kind == "flat":
        return STEEL_LB_IN3 * stock[1] * stock[2]
    if kind == "pipe":
        p = Pipe(stock[1], stock[2])
        return STEEL_LB_IN3 * math.pi / 4 * (p.OD**2 - p.ID**2)
    if kind == "angle":                                    # ("angle", leg, thickness), equal legs, square corners
        return STEEL_LB_IN3 * (2 * stock[1] - stock[2]) * stock[2]
    return 0.0


def sticks(stock):
    """Purchasable lengths of a stock item: list of (length, price, status, tag)."""
    kind = stock[0]
    if kind == "flat":
        if (stock[1], stock[2]) in FLAT:
            return FLAT[(stock[1], stock[2])]
        return [(48, round(_lb_per_in(stock) * 48 * RETAIL_LB * 1.15, 2), "estimate", "by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut"),
                (120, round(_lb_per_in(stock) * 120 * RETAIL_LB, 2), "estimate", "by weight at the 1/2 x 6 flat price")]
    if kind == "pipe":
        if (stock[1], stock[2]) in PIPE_STICK:
            return PIPE_STICK[(stock[1], stock[2])]
        return [(126, round(_lb_per_in(stock) * 126 * PIPE_LB, 2), "estimate", "by weight at the 2 to 3 in pipe price")]
    if kind == "rod":
        return ROD[(stock[1], stock[2])]
    if kind == "angle":
        return [(48, round(_lb_per_in(stock) * 48 * RETAIL_LB * 1.15, 2), "estimate", "by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut")]
    if kind == "lumber":
        return LUMBER[stock[1]]
    raise KeyError(stock)


def buy(stock, pieces):
    """Cheapest set of whole sticks that the pieces (list of lengths) can be cut from.
    First-fit-decreasing packing per stick length; returns (cost, description, status)."""
    opts = sticks(stock)
    if opts[0][3] == "ROTON":                      # sold by the foot and cut to length free: pay for what is used
        L, price, status, tag = opts[0][:4]
        tot = sum(pieces)
        return (price / L * tot, f"{tot / 12:.1f} ft cut to length", status, tag, 0.0)
    best = None
    for opt in opts:
        combo_len, price, status, tag = opt[:4]
        if max(pieces) > combo_len:
            continue
        bins = []
        for L in sorted(pieces, reverse=True):
            for b in bins:
                if b >= L + KERF:
                    bins[bins.index(b)] = b - L - KERF
                    break
            else:
                bins.append(combo_len - L - KERF)
        cost = len(bins) * price
        if len(opt) > 4:                                   # a pack price: (pieces per pack, pack price)
            k, pk = opt[4]
            cost = min(cost, math.ceil(len(bins) / k) * pk, (len(bins) // k) * pk + (len(bins) % k) * price)
        if best is None or cost < best[0]:
            best = (cost, f"{len(bins)} x {combo_len / 12:g} ft", status, tag, len(bins) * combo_len - sum(pieces))
    if best is None:
        raise ValueError(f"no stick long enough for {stock}")
    return best


def batch_cost(j, n, extra=None):
    """Material cost of n jacks: buying whole sticks ("retail") and at a surplus price per pound ("ltp").
    extra: additional cut-list rows per jack (tall posts, heads).  Returns dict with line items."""
    rows = cutlist(j) + (extra or [])
    need, hw = {}, {}
    for r in rows:
        if r["stock"][0] == "hardware":
            hw[r["stock"][1]] = hw.get(r["stock"][1], 0) + r["qty"] * n
        else:
            need.setdefault(r["stock"], []).extend([r["length"]] * r["qty"] * n)
    lines, retail, ltp, est = [], 0.0, 0.0, 0.0
    for stock, pieces in need.items():
        c, what, status, tag, left = buy(stock, pieces)
        retail += c
        used = sum(pieces)
        if stock[0] in ("flat", "pipe"):
            c2 = _lb_per_in(stock) * used * 1.05 * LTP_LB
        else:
            c2 = c
        ltp += c2
        if status == "estimate":
            est += c
        lines.append(dict(item=stock_label(stock), need_in=round(used, 1), buy=what, cost=round(c, 2), surplus_cost=round(c2, 2),
                          left_in=round(left, 1), status=status, source=tag))
    for name, q in hw.items():
        price, status, tag = HARDWARE[name]
        if name.startswith("heavy hex nut 1-1/4\"-5 Acme"):
            q_buy = 12 * math.ceil(q / 12)                 # sold in dozens
        else:
            q_buy = q
        c = q_buy * price
        retail += c; ltp += c
        if status == "estimate":
            est += c
        lines.append(dict(item=name, need_in=0, buy=f"{q_buy} each", cost=round(c, 2), surplus_cost=round(c, 2), left_in=0,
                          status=status, source=tag))
    wl = sum(leg**2 / 2 * L for _, leg, L in welds(j)) * STEEL_LB_IN3            # lb of weld metal per jack
    cuts = sum(r["qty"] for r in rows if r["stock"][0] in ("flat", "pipe", "rod"))
    cons = n * (wl / CONSUMABLES["rod_efficiency"] * CONSUMABLES["rod_per_lb"] + cuts * CONSUMABLES["wheels_per_cut"]
                + CONSUMABLES["paint"]) + TOOLING
    lines.append(dict(item="electrodes, cut-off wheels, paint, one large drill bit", need_in=0, buy="", cost=round(cons, 2),
                      surplus_cost=round(cons, 2), left_in=0, status="estimate", source="see osj/cost.py"))
    retail += cons; ltp += cons; est += cons
    return dict(n=n, retail_total=round(retail, 2), retail_each=round(retail / n, 2), surplus_total=round(ltp, 2),
                surplus_each=round(ltp / n, 2), estimated_share=round(est / retail, 2), lines=lines)


def stock_label(stock):
    k = stock[0]
    if k == "flat":
        from fractions import Fraction
        return f"flat bar {Fraction(stock[1]).limit_denominator(16)} x {stock[2]:g}"
    if k == "angle":
        from fractions import Fraction
        return f"angle {stock[1]:g} x {stock[1]:g} x {Fraction(stock[2]).limit_denominator(16)}"
    if k == "pipe":
        return f'{stock[1]}" Sch {stock[2]} pipe'
    if k == "rod":
        return f"{stock[1]} rod"
    if k == "lumber":
        return f"{stock[1]} treated Southern Pine"
    return str(stock)


def prorata_each(j, extra=None):
    """Cost of one jack with every stock item priced per inch used (no leftovers, no tooling):
    a lower bound that a large batch approaches.  Used for the design search."""
    c = 0.0
    for r in cutlist(j) + (extra or []):
        s = r["stock"]
        if s[0] == "hardware":
            c += HARDWARE[s[1]][0] * r["qty"]
        else:
            L, price = sticks(s)[-1][:2]
            c += price / L * (r["length"] + KERF) * r["qty"]
    wl = sum(leg**2 / 2 * L for _, leg, L in welds(j)) * STEEL_LB_IN3
    return c + wl / CONSUMABLES["rod_efficiency"] * CONSUMABLES["rod_per_lb"] + CONSUMABLES["paint"] + 2.0
