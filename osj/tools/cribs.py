# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Cribs as built, the seat under a jack on a crib, and the bearing plate under a timber post.

The crib pieces and their layout are defined in `osj/kit.py` (`CRIBS`); this module adds the two steel plates, the hand
checks of a crib out of level and pushed sideways, and the cut list. Calculated, not tested."""
import math
from osj import kit, cost

MU_WOOD = 0.4                       # wood on wood, assumed*
TILT_DEG, SIDE_SHARE = 2.0, 0.02    # the crib taken 2 deg out of level with a side load of 2 % of the load
SEAT = dict(name="crib seat", size=(6.0, 6.0, 0.375), stock=("flat", 0.375, 6.0), cut=6.0,
            use="under any jack that stands on a crib, on a solid top layer of 4x4s")
POST_PLATE = dict(name="post bearing plate", size=(3.5, 7.5, 0.375), stock=("flat", 0.375, 4.0), cut=7.5,
                  use="between the end of a 4x4 post and the side grain of a header or sole; long way along the header")
STEEL_LB_IN3 = 0.2836


def plate_weight(p):
    a, b, t = p["size"]
    return a * b * t * STEEL_LB_IN3


def hardest_crossing_share(crib, layers, top_layer=False):
    """Share of the load on the hardest of the four crossings at the base: P/4 x (1 + offset / half the crossing spacing),
    the offset being (tan 2 deg + 0.02) x the height to the load."""
    H = (layers + (1 if top_layer else 0)) * crib.layer_t
    cc = (crib.usable_width - crib.layer_t) / 2
    return 0.25 * (1 + (math.tan(math.radians(TILT_DEG)) + SIDE_SHARE) * H / cc)


def needs_top_layer(crib, seat=SEAT):
    """True where the seat would not reach the two top pieces: the gap between them is wider than the seat less 1 in of bearing."""
    gap = crib.usable_width - 2 * crib.layer_t
    return gap > seat["size"][0] - 1.0


def side_share_to_tip(crib, layers, top_layer=False):
    """Side force / load that tips the crib about the edge of its base crossings."""
    H = (layers + (1 if top_layer else 0)) * crib.layer_t
    return (crib.usable_width / 2) / H


def pieces(crib, layers, top_layer=False):
    """Cut list: (count, nominal, length in, what)."""
    out = [(crib.base.n, crib.base.size, crib.base.length, "base boards"), (crib.per_layer * layers, crib.piece, crib.length, "crib pieces")]
    if top_layer:
        out.append((3, crib.piece, crib.length, "solid top layer"))
    return out


def lumber_cost(cut):
    """Sticks to buy for a cut list and their price: [(nominal, sticks, stick length in, $ each, tag)], total $.
    Pieces are cut from the listed stick that wastes least; a kerf between pieces."""
    out, total = [], 0.0
    for nom in sorted({c[1] for c in cut}):
        lens = sorted([c[2] for c in cut if c[1] == nom for _ in range(c[0])], reverse=True)
        if nom not in cost.LUMBER:
            out.append((nom, None, None, None, None)); continue
        best = None
        for L, price, _status, tag in cost.LUMBER[nom]:
            n, room = 0, []
            for x in lens:                                   # first fit
                for i, r in enumerate(room):
                    if r >= x:
                        room[i] = r - x - cost.KERF; break
                else:
                    n += 1; room.append(L - x - cost.KERF)
            if best is None or n * price < best[1] * best[3]:
                best = (nom, n, L, price, tag)
        out.append(best); total += best[1] * best[3]
    return out, total
