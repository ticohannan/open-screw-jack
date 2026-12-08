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

# bending design values Fb, psi: 4x4 [SP-DV]; 4x6 (1,000) and 6x6 timbers (850) confirmed against the grading bureau's tables [SPIB-DV]
CREEP = dict(dry=1.5, wet=2.0)   # long-term deflection / initial deflection: seasoned lumber, unseasoned or wet lumber [NDS-CREEP]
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
    if col["kind"] == "tele":                       # checked on the inner (smaller) pipe
        p = col["inner"]
        return p.A, p.I, p.OD, E_STEEL
    if col["kind"] == "pipe":
        p = col["pipe"]
        return p.A, p.I, p.OD, E_STEEL
    b, d = col["b"], col["d"]
    return b * d, d * b**3 / 12.0, b, WOOD[col["grade"]]["E"]


def eff_length(col, L, with_screw=True, screw=None):
    """Pin-ended effective length, lengthened for the soft screw at one end
    (ratio of stepped to uniform elastic buckling load from the beam eigen-solver).
    screw = (EI, length) of the screw; default the 1-1/4 in Acme.  A telescoping column
    (kind 'tele') is stepped as well: outer pipe, inner pipe, screw; its length is referred to the inner pipe."""
    sEI, sL = screw or (SCREW_EI, SCREW_LEN)
    _, I, _, E = props(col)
    if col["kind"] == "tele":
        Lo = col["Lo"]
        segs = [(Lo, E_STEEL * col["outer"].I), (L - Lo - (sL if with_screw else 0.0), E * I)]
    else:
        if not with_screw:
            return L
        segs = [(L - sL, E * I)]
    if with_screw:
        segs.append((sL, sEI))
    stepped = ck.stepped_column_pcr(segs, bc="pinned-pinned")
    return L / math.sqrt(stepped / (math.pi**2 * E * I / L**2))


def euler(col, L, with_screw=True, creep=1.0, screw=None):
    _, I, _, E = props(col)
    return math.pi**2 * E / creep * I / eff_length(col, L, with_screw, screw)**2


def kink_offset(col, L):
    """Sideways offset at a telescoping joint from the slop between the pipes (in)."""
    if col["kind"] != "tele":
        return 0.0
    th = (col["outer"].ID - col["inner"].OD) / col["lap"]
    return th * col["Lo"] * (L - col["Lo"]) / L


def allowable(col, L, ecc=0.0, bow=None, with_screw=True, wet=False, screw=None):
    """Allowable axial load of a column held sideways at both ends.
    ecc: end eccentricity, in; bow: initial bow, in (default from BOW).
    Steel: AISC 360 H1-1 with B1 = 1 / (1 - 1.6 P / Pe).  Wood: NDS 15.4-1*."""
    A, I, dep, E = props(col)
    kind = "pipe" if col["kind"] == "tele" else col["kind"]
    bow = BOW[kind] * L + kink_offset(col, L) if bow is None else bow
    Le = eff_length(col, L, with_screw, screw)
    e = ecc + bow
    if kind == "pipe":
        p = col["inner"] if col["kind"] == "tele" else col["pipe"]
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


def sideways(col, L, P, ecc=0.0, bow=None, with_screw=True, creep=1.0, screw=None):
    """Mid-height sideways deflection (in, measured from the straight line between the ends)
    of a pin-ended column with an initial sine bow and equal end eccentricity:
    bow / (1 - P/Pe) + ecc (sec(pi/2 sqrt(P/Pe)) - 1).  Returns inf at or above Pe."""
    bow = BOW["pipe" if col["kind"] == "tele" else col["kind"]] * L + kink_offset(col, L) if bow is None else bow
    Pe = euler(col, L, with_screw, creep, screw)
    if P >= Pe:
        return float("inf")
    return bow / (1 - P / Pe) + ecc * (1 / math.cos(math.pi / 2 * math.sqrt(P / Pe)) - 1)


def shortening(col, L, P):
    A, _, _, E = props(col)
    return P * (L - SCREW_LEN) / (A * E) + P * SCREW_LEN / (E_STEEL * math.pi / 4 * 1.05**2)


# ---------------------------------------------------------------------------
# tall designs described as osj.designs.Jack objects (post jacks and telescoping pipe jacks)

def column_of(j):
    """Column description and screw (EI, length) of a tall Jack."""
    scr = (E_STEEL * j.screw.I_root, j.h_screw)
    if j.post:
        p_ = j.post
        nm = "4x4" if p_["d"] < 5 else ("4x6" if p_["b"] < 5 else "6x6")
        fb = {"4x4": 1100.0, "4x6": 1000.0, "6x6": 850.0}[nm]
        return dict(kind="wood", b=p_["b"], d=p_["d"], grade=p_["grade"], Fb=fb), scr
    if j.tele:
        return dict(kind="tele", outer=j.body, inner=j.tele["inner"], Lo=j.base[1] + j.body_len, lap=j.tele["lap"]), scr
    return dict(kind="pipe", pipe=j.body), scr


def braced(j, site=None, wet=False):
    """Allowable load of a tall jack held sideways at both ends: the beam-column value with bow,
    end eccentricity of one-sixth of the depth and the soft screw, capped by every other limit state.
    Returns (allowable lb, what governs, beam-column value)."""
    from . import designs as dz
    col, scr = column_of(j)
    dep = props(col)[2]
    L = j.height
    a = allowable(col, L, ecc=dep / 6, wet=wet, screw=scr)
    site = site or dz.Site(wet=wet)
    rows = [r for r in dz.evaluate(j, site) if r["kind"] in ("strength", "wood")
            and not any(t in r["mode"] for t in ("timber post", "body pipe", "inner pipe column"))]
    g = min(rows, key=lambda r: r["allowable"])
    if a <= g["allowable"]:
        return a, "column: buckling with bow, eccentricity and the soft screw", a
    return g["allowable"], g["mode"], a


def sideways_of(j, P, creep=1.0):
    col, scr = column_of(j)
    return sideways(col, j.height, P, ecc=props(col)[2] / 6, creep=creep, screw=scr)


# ---- a tall jack's head under a beam whose underside slopes (docs/tall_lifts.md, section on slope)
BEAM_DEPTH = 5.5        # in, the 4x6 or 6x6 beam the head bears on
SLOPES_DEG = (0.25, 0.5, 1.0, 2.0)


def bed_ratio(face, wet=True):
    """Solid model / spring bed: how much stiffer a solid beam resists a square face turning into it than a bed of
    springs as long as the beam is deep (case f19, results/tables/fea_tall_head_bed.csv; finest mesh, the face nearest
    in size). 1.0 if the table is not there."""
    import pathlib
    f = pathlib.Path(__file__).resolve().parents[1] / "results/tables/fea_tall_head_bed.csv"
    if not f.exists():
        return 1.0
    import pandas as pd
    d = pd.read_csv(f); d = d[(d.lumber == ("wet" if wet else "dry")) & d.finished.astype(str).str.lower().isin(["true", "1"])]
    if not len(d):
        return 1.0
    d = d[d.face_in == min(d.face_in.unique(), key=lambda v: abs(v - face))]
    return float(d.sort_values("mesh_h_in").K_fe_over_hand.iloc[0])


def head_ecc(col, L, P, slope_deg, face, beam_grade="SP No.2 2x6/4x6", wet=True, screw=None, bed=None):
    """Eccentricity (in) of the load at the head of a column held sideways at both ends, under a beam whose underside
    slopes by `slope_deg` across a square bearing face of side `face`.
    The beam is a bed of springs under the face (no tension, no crushing cap). Its stiffness is the across-grain modulus
    over the beam depth times `bed`, the ratio by which a solid beam is stiffer in turning than such springs
    (`bed_ratio`, case f19; pass 1.0 for the plain spring bed); the column, pinned at its foot, turns its head by M L / (3 EI) x 1 / (1 - P / Pe)
    toward the slope. The moment is where the two agree. It cannot pass P x face / 2 (load on the edge)."""
    from .data import E_perp
    th = math.radians(slope_deg)
    if th <= 0 or P <= 0:
        return 0.0
    g = WOOD[beam_grade]
    k = E_perp(g["E"]) * (CM_WET["E"] if wet else 1.0) / BEAM_DEPTH * (bed_ratio(face, wet) if bed is None else bed)   # psi per in
    _, I, _, E = props(col)
    Le = eff_length(col, L, True, screw)
    Pe = math.pi**2 * E * I / Le**2
    if P >= Pe:
        return face / 2
    flex = L / (3 * E * I) / (1 - P / Pe)                                    # rad per in-lb at the head

    def bed_moment(phi):
        if phi <= 0:
            return 0.0
        if phi <= 2 * P / (k * face**3):                                     # whole face in contact
            return k * face**4 / 12 * phi
        c = math.sqrt(2 * P / (k * phi * face))                              # contact length, triangular pressure
        return P * (face / 2 - c / 3)

    lo, hi = 0.0, P * face / 2
    for _ in range(60):
        M = 0.5 * (lo + hi)
        lo, hi = (M, hi) if bed_moment(th - M * flex) > M else (lo, M)
    return lo / P


def allowable_on_slope(j, slope_deg, wet=True):
    """Beam-column allowable (lb) of a tall build held at both ends under a sloped beam: the largest load that passes
    with the head eccentricity that load and slope give, plus the bow; and that eccentricity (in)."""
    col, scr = column_of(j)
    L = j.height; face = j.top[1]
    best = (0.0, 0.0)
    for i in range(1, 401):
        P = 50.0 * i
        e = head_ecc(col, L, P, slope_deg, face, wet=wet, screw=scr)
        if allowable(col, L, ecc=e, wet=wet, screw=scr) >= P:
            best = (P, e)
    return best


def slope_at_ecc(j, P, ecc, wet=True):
    """Slope (deg) at which the head eccentricity reaches `ecc` under load P (bisection to 5 deg)."""
    col, scr = column_of(j)
    lo, hi = 0.0, 5.0
    if head_ecc(col, j.height, P, hi, j.top[1], wet=wet, screw=scr) < ecc:
        return None
    for _ in range(40):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if head_ecc(col, j.height, P, m, j.top[1], wet=wet, screw=scr) < ecc else (lo, m)
    return hi
