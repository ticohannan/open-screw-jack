# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Needle beams: a timber passed under a wall, square to it, and carried by a jack outside and a jack inside, so the
beam or sill under the wall can come out. Hand checks by the NDS allowable-stress method; wood taken wet.
Units: in, lb, psi. The needle is a simple beam on its two jacks with the wall as one load between them."""
import math
from ..data import WOOD, CM_WET
from .. import house, checks as ck, kit, cost

CD = 1.0                         # load duration: a shore stays up for weeks, so no increase is taken
CM_FV = 0.97                     # wet-service factor on shear [SP-DV]*
RIM_W = 3.0                      # in, the doubled 2x rim that sits on the needle (two 1-1/2 in pieces)
A_OUT, A_IN = 24.0, 36.0         # in, wall line to the outside jack and to the inside jack
END = 6.0                        # in, the needle past each jack
HEAD = (4.0, 6.0)                # in, the jack's head plate: across and along the needle (C1, C1A, S1 heads)
DEFL_LIMIT = 0.25                # in, sag of the needle under the wall that still lets a new sill be fitted (a working figure)
ARMS = {"wide": (24.0, 36.0), "close": (12.0, 18.0)}     # in, (outside, inside): room for a trench under the wall, or the jacks as close as a pad allows
WIDTHS = {"2x8": 7.25, "2x10": 9.25, "2x12": 11.25}
PRICE_2X = {k: (96, round(cost.LUMBER["2x6"][0][1] * w / 5.5, 2), "estimate", "HD-2X8") for k, w in WIDTHS.items()}   # by width from the 2x6 price; the listings were read, their prices were not
NAIL = "16d"                     # nails of a built-up needle
NAIL_PITCH = 12.0                # in, two rows, staggered

OPTIONS = {     # key: name, pieces (nominal, how many side by side), on edge
    "4x6": dict(name="one 4x6 on edge", stock="4x6", n=1),
    "6x6": dict(name="one 6x6", stock="6x6", n=1),
    "2x8x2": dict(name="two 2x8 on edge, nailed together", stock="2x8", n=2),
    "2x10x2": dict(name="two 2x10 on edge, nailed together", stock="2x10", n=2),
    "2x12x2": dict(name="two 2x12 on edge, nailed together", stock="2x12", n=2),
    "4x4": dict(name="one 4x4", stock="4x4", n=1),
}


def section(key):
    """(b, d, S, I, A, Fb, Fc_perp, E, grade) of a needle, wet service; b across the needle, d its depth."""
    o = OPTIONS[key]; t, w = house.DRESSED[o["stock"]]
    b, d = t * o["n"], w
    grade = "SP No.2 6x6" if o["stock"] == "6x6" else "SP No.2 2x4/4x4" if o["stock"] == "4x4" else "SP No.2 2x6/4x6"
    g = WOOD[grade]
    return dict(b=b, d=d, S=b * d**2 / 6, I=b * d**3 / 12, A=b * d, Fb=house.FB[o["stock"]] * CD, Fv=house.FV * CM_FV * CD,
                Fcp=g["Fc_perp"] * CM_WET["Fc_perp"], E=g["E"] * CM_WET["E"], grade=grade)


def check(key, P, a_out=A_OUT, a_in=A_IN):
    """Checks of one needle under a wall load P (lb). Returns dict: each check's stress, allowable and ratio, the
    jack reactions, the sag under the wall, and the largest P that passes every check."""
    s = section(key); L = a_out + a_in
    R_out, R_in = P * a_in / L, P * a_out / L
    M = P * a_out * a_in / L
    rows = {}
    rows["bending under the wall"] = (M / s["S"], s["Fb"])
    rows["shear at the outside jack"] = (1.5 * max(R_out, R_in) / s["A"], s["Fv"])
    rows["needle crushed under the wall's rim"] = (P / (RIM_W * s["b"]), s["Fcp"] * ck.bearing_area_factor(RIM_W))
    rim = WOOD["SP No.2 2x4/4x4"]["Fc_perp"] * CM_WET["Fc_perp"]
    rows["rim crushed on the needle"] = (P / (RIM_W * s["b"]), rim * ck.bearing_area_factor(s["b"]))
    hw = min(HEAD[0], s["b"])
    rows["needle crushed on the outside jack's head"] = (R_out / (hw * HEAD[1]), s["Fcp"])
    sag = P * a_out**2 * a_in**2 / (3 * s["E"] * s["I"] * L)
    ratio = {k: v[0] / v[1] for k, v in rows.items()}
    worst = max(ratio, key=ratio.get)
    P_ok = P / ratio[worst]
    P_sag = DEFL_LIMIT / (sag / P)
    return dict(key=key, P=P, R_out=R_out, R_in=R_in, M=M, sag=sag, rows=rows, ratio=ratio, governs=worst, P_allow=P_ok, P_sag=P_sag,
                slender=s["d"] / s["b"], **{k: s[k] for k in ("b", "d", "grade")})


def spacing(key, w_plf, jack_lb=kit.DEMAND_BRACED, a_out=A_OUT, a_in=A_IN):
    """Largest distance between needles (ft) along a wall of line load w_plf: by the needle's own checks, by its sag, and
    by the load the outside jack may take. Returns (spacing, what sets it, dict of the three)."""
    c = check(key, 1000.0, a_out, a_in); L = a_out + a_in
    lim = {"the needle (" + c["governs"] + ")": c["P_allow"], "the needle's sag": c["P_sag"], "the outside jack": jack_lb * L / a_in}
    k = min(lim, key=lim.get)
    return lim[k] / w_plf, k, {n: v / w_plf for n, v in lim.items()}


def nails_built_up(key, P, a_out=A_OUT, a_in=A_IN):
    """A needle of two pieces side by side shares load only where both are loaded alike: the rim and the jack heads
    bear on both, so the nails only keep the pieces together. Returns the count for the needle's length."""
    L = a_out + a_in + 2 * END
    return 2 * (int(L // NAIL_PITCH) + 1)


def pieces(key, a_out=A_OUT, a_in=A_IN):
    """Cut list of one needle position: the needle, the second rim piece and the blocks to the next joist."""
    o = OPTIONS[key]; L = a_out + a_in + 2 * END
    P = [dict(part="needle", stock=o["stock"], cut_in=L, qty=o["n"], what=o["name"] + ", square ends")]
    if o["n"] > 1:
        P.append(dict(part="nails", stock=f"{NAIL} common", cut_in=0, qty=nails_built_up(key, 0, a_out, a_in), what=f"two rows at {NAIL_PITCH:g} in, staggered, clinched or driven from both sides"))
    P.append(dict(part="second rim", stock="2x8", cut_in=32.0, qty=1, what="spiked to the inside of the rim joist over the needle, two joist spaces long (cut to the joists' depth if they are not 2x8)"))
    P.append(dict(part="blocks", stock="2x8", cut_in=14.5, qty=2, what="solid blocks between the doubled rim and the next joist, one each side of the needle"))
    return P


def lumber_price(stock):
    """(length in, price, status, tag) of one 8 ft stick."""
    return PRICE_2X[stock] if stock in PRICE_2X else cost.LUMBER[stock][0]
