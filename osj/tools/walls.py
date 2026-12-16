# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Two ways to hold a wall's load while its sill, its foot or the wall itself is repaired: a ledger nailed to the studs
and pushed up by leaning posts (docs/tools/ledger_posts.md), and a temporary stud wall under the ceiling joists
(docs/tools/temp_wall.md). Southern Pine No.2, allowable stress design. in, lb, psi unless named."""
import math

from osj import checks as ck, house as hs
from osj.data import WOOD, CM_WET
from osj.tools import fasteners as fa, repairs as rp

G4 = WOOD["SP No.2 2x4/4x4"]
POST = (3.5, 3.5)             # a 4x4 post
STUD = (1.5, 3.5)             # a 2x4 stud
SLENDER_MAX = 50.0            # le/d limit of a wood column in service [NDS-SLENDER]*
SLENDER_BUILD = 75.0          # the same during construction [NDS-SLENDER]*
CLEAT_NAIL = "16d common"
ANGLES = (90, 85, 80, 75, 70, 60)


def post(lift, angle_deg, ledger_h_in, wet=True):
    """One leaning 4x4 post that lifts `lift` (lb, vertical) at a ledger ledger_h_in above its foot, at angle_deg from the ground."""
    a = math.radians(angle_deg); L = ledger_h_in / math.sin(a)
    along, push = lift / math.sin(a), lift / math.tan(a)
    cmf, cme = (CM_WET["Fc"] if wet else 1.0), (CM_WET["E"] if wet else 1.0)
    Pa, Cp, sl = ck.nds_column(POST[0], POST[1], L, G4["Fc"], G4["Emin"], CM_fc=cmf, CM_E=cme)
    Z = fa.nail_Z(CLEAT_NAIL, 1.5)[0] * (fa.CM_DOWEL if wet else 1.0)
    seat = ck.wood_bearing(1.5, POST[1] / math.sin(a), G4["Fc_perp"], CM=CM_WET["Fc_perp"] if wet else 1.0)      # the post's cut top under the 1-1/2 in edge of the ledger
    return dict(angle=angle_deg, length=L, along=along, push=push, friction_needed=push / lift if angle_deg < 90 else 0.0, column=Pa, slender=sl,
                cleat_nails=math.ceil(push / Z) if push > 1 else 0, nail_Z=Z, seat=seat, ok=along <= Pa and lift <= seat and sl <= SLENDER_MAX)


def stud_push(push, ledger_h_in, wall_h_in, studs_sharing):
    """Bending stress in a 2x4 stud from a post's push at the ledger, the stud held at the floor and the ceiling."""
    a, b = ledger_h_in, wall_h_in - ledger_h_in; S = STUD[0] * STUD[1] ** 2 / 6
    return push / studs_sharing * a * b / wall_h_in / S


def stud(height_in, braces=0, cd=1.0):
    """A 2x4 stud of a temporary wall between a single bottom plate and a double top plate, with `braces` rows of blocking
    or a nailed brace holding its narrow way. Returns its allowable and what sets it."""
    L = height_in - 3 * 1.5
    le_weak, le_strong = L / (braces + 1), L
    Pw, _, sw = ck.nds_column(STUD[1], STUD[0], le_weak, G4["Fc"], G4["Emin"], CD=cd)                              # le / 1.5
    Ps, _, ss = ck.nds_column(STUD[1], STUD[0], le_strong * STUD[0] / STUD[1], G4["Fc"], G4["Emin"], CD=cd)        # the same formula at le / 3.5
    plate = ck.wood_bearing(STUD[1], STUD[0], G4["Fc_perp"])
    lim = {"buckling the narrow way": Pw, "buckling the wide way": Ps, "crushing the plate": plate}
    k = min(lim, key=lim.get)
    return dict(length=L, slender=max(sw, ss), slender_ok=max(sw, ss) <= SLENDER_MAX, allow=lim[k], governs=k, limits=lim)


def top_plate(joist_load, stud_sp):
    """Bending stress of a double 2x4 top plate laid flat (two loose pieces) under a ceiling joist landing midway between studs."""
    S = 2 * STUD[1] * STUD[0] ** 2 / 6
    return joist_load * stud_sp / 4.0 / S


def floor_joist(size, span_ft, sp_in, line_plf, a_in, dead_psf, live_psf):
    """A floor joist carrying the temporary wall's line load at a_in from its support, with the floor's own load: bending / allowable."""
    b, d, S, I = rp.section(size); L = span_ft * 12.0; P = line_plf * sp_in / 12.0
    w = (dead_psf + live_psf) * sp_in / 144.0
    x = a_in; M = P * a_in * (L - a_in) / L + w * x * (L - x) / 2.0          # under the wall, where the point load's moment peaks
    Mmid = P * a_in / 2.0 + w * L**2 / 8.0                                   # at mid span
    V = P * (L - a_in) / L + w * L / 2.0
    return dict(P=P, bend=max(M, Mmid) / S / (hs.FB[size] * rp.CR), shear=1.5 * V / (b * d) / hs.FV)
