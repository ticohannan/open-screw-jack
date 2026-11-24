# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Tall jack extensions (6 to 14 ft): a screw jack on the end of a pipe or a timber post,
as used to lift a roof truss or a second-floor beam off a wall.

The column is treated as a beam-column with three imperfections that a short jack can ignore:
an initial bow, an end eccentricity, and the soft screw at one end.
Units: in, lbf, psi.  Tags ending '*' are recalled, not re-read (see docs/bibliography.md).
"""
import math
from .data import Pipe, WOOD, E_STEEL, CM_WET
from . import checks as ck

# bending design values Fb, psi: 4x4 confirmed [SP-DV]; 4x6 and 6x6 recalled*
COLUMNS = {
    '2 in Sch 40 pipe':     dict(kind="pipe", pipe=Pipe("2")),
    '2-1/2 in Sch 40 pipe': dict(kind="pipe", pipe=Pipe("2-1/2")),
    '3 in Sch 40 pipe':     dict(kind="pipe", pipe=Pipe("3")),
    '3-1/2 in Sch 40 pipe': dict(kind="pipe", pipe=Pipe("3-1/2")),
    '4 in Sch 40 pipe':     dict(kind="pipe", pipe=Pipe("4")),
    '4x4 SP No.2 post':     dict(kind="wood", b=3.5, d=3.5, grade="SP No.2 2x4/4x4", Fb=1100.0),
    '4x6 SP No.2 post':     dict(kind="wood", b=3.5, d=5.5, grade="SP No.2 2x6/4x6", Fb=1000.0),
    '6x6 SP No.2 post':     dict(kind="wood", b=5.5, d=5.5, grade="SP No.2 6x6", Fb=850.0),
}
BOW = dict(pipe=1 / 500.0, wood=1 / 240.0)     # assumed initial bow as a fraction of length (pipe incl. one joint; lumber crook)
SCREW_EI = E_STEEL * math.pi / 64 * 1.05**4    # 1-1/4 in-5 Acme at the root
SCREW_LEN = 6.25                               # 5 in exposed + nut


def props(col):
    """(A, I, depth in the bending direction, E for deflection) for the weak axis."""
    if col["kind"] == "pipe":
        p = col["pipe"]
        return p.A, p.I, p.OD, E_STEEL
    b, d = col["b"], col["d"]
    return b * d, d * b**3 / 12.0, b, WOOD[col["grade"]]["E"]


def eff_length(col, L, with_screw=True):
    """Pin-ended effective length, lengthened for the soft screw at one end
    (ratio of stepped to uniform elastic buckling load from the beam eigen-solver)."""
    if not with_screw:
        return L
    _, I, _, E = props(col)
    stepped = ck.stepped_column_pcr([(L - SCREW_LEN, E * I), (SCREW_LEN, SCREW_EI)], bc="pinned-pinned")
    return L / math.sqrt(stepped / (math.pi**2 * E * I / L**2))


def euler(col, L, with_screw=True, creep=1.0):
    _, I, _, E = props(col)
    return math.pi**2 * E / creep * I / eff_length(col, L, with_screw)**2


def allowable(col, L, ecc=0.0, bow=None, with_screw=True, wet=False):
    """Allowable axial load of a column held sideways at both ends.
    ecc: end eccentricity, in; bow: initial bow, in (default from BOW).
    Steel: AISC 360 H1-1 with B1 = 1 / (1 - 1.6 P / Pe).  Wood: NDS 15.4-1*."""
    A, I, dep, E = props(col)
    bow = BOW[col["kind"]] * L if bow is None else bow
    Le = eff_length(col, L, with_screw)
    e = ecc + bow
    if col["kind"] == "pipe":
        p = col["pipe"]
        Pc = ck.aisc_column(p.A, p.r, Le, p.Fy) / 1.67
        Mc = p.Fy * p.Z / 1.67
        Pe = math.pi**2 * E_STEEL * p.I / Le**2
        def ok(P):
            if 1.6 * P >= Pe:
                return False
            Mr = P * e / (1 - 1.6 * P / Pe)
            r = P / Pc
            return (r + 8 / 9 * Mr / Mc if r >= 0.2 else r / 2 + Mr / Mc) <= 1.0
    else:
        g = WOOD[col["grade"]]
        cmf, cme = (CM_WET["Fc"] if (wet and g["Fc"] > 750) else 1.0), (CM_WET["E"] if wet else 1.0)
        Pa, Cp, sl = ck.nds_column(col["b"], col["d"], Le, g["Fc"], g["Emin"], CM_fc=cmf, CM_E=cme)
        if sl > 50:
            return 0.0                      # NDS limit le/d <= 50
        Fc_ = Pa / A
        FcE = 0.822 * g["Emin"] * cme / sl**2
        Fb = col["Fb"] * (0.85 if (wet and col["Fb"] > 1150) else 1.0)
        def ok(P):
            fc = P / A
            if fc >= FcE:
                return False
            return (fc / Fc_)**2 + fc * (6 * e / dep) * (1 + 0.234 * fc / FcE) / (Fb * (1 - fc / FcE)) <= 1.0
    lo, hi = 0.0, 2.0e5
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def sideways(col, L, P, ecc=0.0, bow=None, with_screw=True, creep=1.0):
    """Mid-height sideways deflection (in, measured from the straight line between the ends)
    of a pin-ended column with an initial sine bow and equal end eccentricity:
    bow / (1 - P/Pe) + ecc (sec(pi/2 sqrt(P/Pe)) - 1).  Returns inf at or above Pe."""
    bow = BOW[col["kind"]] * L if bow is None else bow
    Pe = euler(col, L, with_screw, creep)
    if P >= Pe:
        return float("inf")
    return bow / (1 - P / Pe) + ecc * (1 / math.cos(math.pi / 2 * math.sqrt(P / Pe)) - 1)


def shortening(col, L, P):
    A, _, _, E = props(col)
    return P * (L - SCREW_LEN) / (A * E) + P * SCREW_LEN / (E_STEEL * math.pi / 4 * 1.05**2)
