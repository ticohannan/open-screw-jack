# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Repairs to floor joists and beams made while the jacks hold the floor: a full-length sister, a nailed scab over a
crack, a butt joint over a pier, a notched end (docs/tools/repairs.md). Allowable stress design, Southern Pine No.2.
in, lb, psi unless named."""
import math
import numpy as np

from osj import house as hs
from osj.data import WOOD
from osj.tools import fasteners as fa

JOISTS = ("2x6", "2x8", "2x10", "2x12")
E_JOIST = WOOD["SP No.2 2x6/4x6"]["E"]
FCP = WOOD["SP No.2 2x6/4x6"]["Fc_perp"]
CR = 1.15                 # repetitive-member factor on bending for joists at 24 in or less [NDS-ADJ]*
DEFL_LIVE = 360.0         # span / live-load deflection [IRC-DEFL]*
NAIL = "16d common"
SIDE_T = 1.5              # in, a 2x sister or scab
NAIL_EDGE = 1.25          # in, nail rows from the joist's edges
NAIL_END = 2.0            # in, first nail from the crack and from the scab's end
NAIL_PITCH = 3.0          # in, along each row
SISTER_NAILS = (3, 16.0)  # nails in a vertical line, and the spacing of the lines, for a full-length sister (common practice, not a calculated value)
END_BEARING = 1.5         # in, least bearing of a joist on wood [IRC-R502.6]*
NOTCH_END = 0.25          # of the depth, the deepest notch allowed at a joist's end [IRC-R502.8]*


def section(size):
    b, d = hs.DRESSED[size]
    return b, d, b * d**2 / 6.0, b * d**3 / 12.0


def joist(size, span_ft, sp_in, dead_psf, live_psf):
    """One joist on two supports under the floor's dead and live load: stresses, live deflection and their limits."""
    b, d, S, I = section(size); L = span_ft * 12.0
    w = (dead_psf + live_psf) * sp_in / 12.0 / 12.0; wl = live_psf * sp_in / 12.0 / 12.0
    M, V = w * L**2 / 8.0, w * L / 2.0
    return dict(w=w, M=M, V=V, fb=M / S, Fb=hs.FB[size] * CR, fv=1.5 * V / (b * d), Fv=hs.FV, defl=5 * wl * L**4 / (384 * E_JOIST * I), defl_limit=L / DEFL_LIVE)


def max_span(size, sp_in, dead_psf, live_psf):
    """Longest span (ft) a joist of this size carries alone, and what sets it."""
    b, d, S, I = section(size); w = (dead_psf + live_psf) * sp_in / 144.0; wl = live_psf * sp_in / 144.0
    lim = {"bending": math.sqrt(8 * hs.FB[size] * CR * S / w), "shear": 2 * hs.FV * b * d / 1.5 / w,
           "live-load sag": (384 * E_JOIST * I / (5 * wl * DEFL_LIVE)) ** (1 / 3.0)}
    k = min(lim, key=lim.get)
    return lim[k] / 12.0, k


def nail_value(wet=True):
    """Allowable side load of one 16d common nail through a 2x into a 2x, lb (any direction to the grain: nails under 1/4 in)."""
    D, _ = fa.NAILS[NAIL]
    return fa.dowel_Z(D, SIDE_T, SIDE_T)[0] * (fa.CM_DOWEL if wet else 1.0)


def scab_group(size, scab_len):
    """Nail positions (x along the joist from the crack, y from mid depth) on one side of the crack, one face."""
    _, d, _, _ = section(size); ys = (-(d / 2 - NAIL_EDGE), d / 2 - NAIL_EDGE)
    xs = np.arange(NAIL_END, scab_len / 2.0 - NAIL_END + 1e-9, NAIL_PITCH)
    return np.array([(x, y) for x in xs for y in ys])


def scab(size, span_ft, sp_in, dead_psf, live_psf, faces=2, wet=True):
    """A nailed scab of the joist's own size over a crack at mid span, on one face or both. The joist carries no bending at
    the crack, so the scabs carry all of it there, and the nails on each side of the crack pass it back into the joist as
    a twist on the group. Returns the shortest scab (in steps of 1 ft) whose most loaded nail stays within its value."""
    j = joist(size, span_ft, sp_in, dead_psf, live_psf); b, d, S, I = section(size); Z = nail_value(wet)
    M = j["M"] / faces
    out = None
    for Ls in np.arange(24.0, span_ft * 12.0 + 1, 12.0):
        xy = scab_group(size, Ls)
        if len(xy) < 4:
            continue
        r = xy - xy.mean(axis=0); F = M * np.sqrt((r**2).sum(axis=1)).max() / float((r**2).sum())
        if F <= Z:
            out = dict(scab_len=float(Ls), nails_per_group=len(xy), nails_total=len(xy) * 2 * faces, nail_force=F, nail_Z=Z)
            break
    fb_scab = j["M"] / (faces * S)
    return dict(M=j["M"], fb_scab=fb_scab, Fb=hs.FB[size], scab_ok=fb_scab <= hs.FB[size], fits=out is not None, **(out or {}))


def bearing_length(size, reaction):
    """Length of bearing (in) a beam or joist end needs across the grain for a reaction."""
    b = section(size)[0]
    return reaction / (b * FCP)


def notched_shear(size, notch_share=NOTCH_END):
    """Allowable end reaction (lb) of a joist notched on its bottom at the support: (2/3) Fv b dn (dn/d)^2 [NDS-NOTCH]*."""
    b, d, _, _ = section(size); dn = d * (1 - notch_share)
    return (2.0 / 3.0) * hs.FV * b * dn * (dn / d) ** 2, (2.0 / 3.0) * hs.FV * b * d
