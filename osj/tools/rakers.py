# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Raker shores: a sloping 4x4 from a sole on the ground to a plate on a wall, holding the wall against a sideways
push. Hand checks with ordinary NDS values (no emergency increase), wood taken wet. Units: in, lb.
Layout after the solid-sole raker of [DHS-BIPS08]."""
import math
from ..data import WOOD, CM_WET
from .. import checks as ck, cost
from . import fasteners as fa, shores as sh

NAIL = "16d common"
CLEAT_T = 1.5                    # in, a 2x4 cleat
TOP = {60: (30.0, 20), 45: (24.0, 14)}       # raker angle -> (top cleat length in, nails) [DHS-BIPS08]
BOTTOM = (24.0, 14)              # in and nails, the cleat on the sole behind the raker's foot [DHS-BIPS08]*
PLATE_NAIL_PITCH = 3.0           # in, wall plate to the stud behind it, one row
PLATE = "2x6"                    # the wall plate: a 2x laid flat on the wall over a stud, so a 16d nail reaches the stud
CLEAT_ABOVE = 6.0                # in, wall plate above the top cleat
LUMBER = dict(cost.LUMBER, **{"2x6": cost.LUMBER["2x6"] + [(120, round(cost.LUMBER["2x6"][0][1] * 120 / 96, 2), "estimate", "HD")]})   # the 10 ft 2x6 by length from the 8 ft price
LENGTH_RULE = {45: 17.0, 60: 14.0}           # raker length (in) per foot of insertion height [DHS-BIPS08]
DHS_RATING = 2500.0              # lb horizontal for a 4x4 solid-sole raker, on a 2:1 basis with emergency nail values [DHS-BIPS08]
MID_BRACE_FT = 11.0              # a 4x4 raker longer than this needs a brace at mid length [DHS-BIPS08]
MU_SOIL = (0.3, 0.6)             # a wood sole on soil, low and high [FRIC-SOIL]*


def geometry(h_ft, deg):
    """Raker for an insertion point h_ft up the wall at deg from the ground: its length, the sole's run, the cut angles."""
    a = math.radians(deg); L = h_ft * 12 / math.sin(a)
    return dict(length_in=L, run_in=h_ft * 12 / math.tan(a), rule_in=h_ft * LENGTH_RULE[deg] if deg in LENGTH_RULE else float("nan"))


def check(h_ft, deg, wet=True):
    """The horizontal push at the insertion point each part of one raker may take. Returns dict of limits and what governs."""
    a = math.radians(deg); g = geometry(h_ft, deg); cm = fa.CM_DOWEL if wet else 1.0
    Z = fa.nail_Z(NAIL, CLEAT_T)[0] * cm
    fc, _, _ = sh._post_limits(g["length_in"], wet); A = sh.POST["b"] * sh.POST["d"]
    n_plate = int(h_ft * 12 // PLATE_NAIL_PITCH)
    fcp = WOOD[sh.POST["grade"]]["Fc_perp"] * (CM_WET["Fc_perp"] if wet else 1.0)
    lim = {"raker as a column": fc * A * math.cos(a),
           "top cleat's nails": TOP.get(deg, TOP[60])[1] * Z / math.tan(a),
           "bottom cleat's nails": BOTTOM[1] * Z,
           "wall plate's nails to the stud": n_plate * Z / math.tan(a),
           "wall plate crushed by the raker's end": fcp * sh.POST["b"] * sh.POST["d"] / math.cos(a)}
    k = min(lim, key=lim.get)
    return dict(h_ft=h_ft, deg=deg, **g, limits=lim, governs=k, H_allow=lim[k], along_raker=lim[k] / math.cos(a), uplift=lim[k] * math.tan(a),
                friction_needed=1 / math.tan(a), nail_Z=Z, plate_nails=n_plate, needs_brace=g["length_in"] / 12 > MID_BRACE_FT)


def pieces(h_ft, deg):
    g = geometry(h_ft, deg); tl, tn = TOP.get(deg, TOP[60])
    return [dict(part="wall plate", stock=PLATE, cut_in=h_ft * 12 + tl + CLEAT_ABOVE, qty=1, what="flat against the wall over a stud, from the sole to above the top cleat"),
            dict(part="raker", stock="4x4", cut_in=math.ceil(g["length_in"]), qty=1, what=f"both ends cut to bear flat: {deg} deg at the foot, {90 - deg} deg at the top"),
            dict(part="sole", stock="4x4", cut_in=math.ceil(g["run_in"] + 36), qty=1, what="on the ground from the wall plate's foot to 3 ft behind the raker's foot"),
            dict(part="top cleat", stock="2x4", cut_in=tl, qty=1, what=f"on the wall plate above the raker's end, {tn} nails in two rows"),
            dict(part="bottom cleat", stock="2x4", cut_in=BOTTOM[0], qty=1, what=f"on the sole behind the raker's foot, {BOTTOM[1]} nails in two rows"),
            dict(part="wedges", stock="2x4", cut_in=12.0, qty=2, what="a pair of 2x4 wedges 12 in long between the raker's foot and the bottom cleat"),
            dict(part="nails", stock=NAIL, cut_in=0, qty=tn + BOTTOM[1] + int(h_ft * 12 // PLATE_NAIL_PITCH), what=f"cleats, and the wall plate to its stud every {PLATE_NAIL_PITCH:g} in")]
