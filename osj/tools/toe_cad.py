# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Solid model of a toe-jack carriage (`osj.tools.toe.Carriage`) for STEP export and for the fabrication sheet's views.

Axes as on the page's side view: x forward (the ram's axis at x = 0, the mast behind it, the toe in front), y across,
z up from the top of the base plate. Jack down. in."""
import math
import cadquery as cq

from osj.tools import toe
from osj.tools.toe import Pipe

COL = dict(base=(0.62, 0.64, 0.67), doubler=(0.50, 0.53, 0.58), pipe=(0.35, 0.37, 0.40), sleeve=(0.36, 0.60, 0.80), collar=(0.16, 0.42, 0.70),
           arm=(0.45, 0.72, 0.45), seat=(0.30, 0.62, 0.35), front=(0.95, 0.60, 0.30), wing=(0.25, 0.50, 0.48), guide=(0.55, 0.20, 0.20), jack=(0.90, 0.60, 0.52))


def _box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0)).val()


def _tube(od, id_, x, z0, L):
    return cq.Workplane("XY").circle(od / 2).circle(id_ / 2).extrude(L).translate((x, 0, z0)).val()


def guide_height(c):
    return math.ceil((c.toe_low + c.stroke + toe.GUIDE_LAP - c.base[0]) * 2) / 2


def parts(c, jack=True):
    """List of dict(name, kind, shape, box): every piece of carriage `c` in place, jack down. `box` is (x0, x1, y0, y1, z0, z1)."""
    tb, wb = c.base; tf, wf = c.front; ta, ha = c.arm; m, s = c.mast_pipe, c.sleeve_pipe; d0 = c.doubler; J = c.J
    zs = c.z_seat + toe.SEAT_T + ha - c.sleeve_len; zt = c.toe_low - tb
    P = []

    def add(name, kind, shape, box):
        P.append(dict(name=name, kind=kind, shape=shape, box=box))

    def box(name, kind, *b):
        add(name, kind, _box(*b), b)

    box("base plate", "base", c.x_base0, c.x_base0 + c.base_len, -wb / 2, wb / 2, -tb, 0.0)
    if d0:
        box("doubler", "doubler", c.x_base0, c.x_base0 + c.doubler_len, -wb / 2, wb / 2, 0.0, d0)
    add("mast", "pipe", _tube(m.OD, m.ID, c.x_mast, d0, c.mast_len), (c.x_mast - m.OD / 2, c.x_mast + m.OD / 2, -m.OD / 2, m.OD / 2, d0, d0 + c.mast_len))
    add("sleeve", "sleeve", _tube(s.OD, s.ID, c.x_mast, zs, c.sleeve_len), (c.x_mast - s.OD / 2, c.x_mast + s.OD / 2, -s.OD / 2, s.OD / 2, zs, zs + c.sleeve_len))
    if c.collar:
        cp = Pipe(toe.SLEEVE_OF[toe.SLEEVE_OF[c.mast]])
        for i, z_ in enumerate((zs, zs + c.sleeve_len - c.collar[0]), 1):
            add(f"sleeve collar {i}", "collar", _tube(cp.OD, cp.ID, c.x_mast, z_, c.collar[0]), (c.x_mast - cp.OD / 2, c.x_mast + cp.OD / 2, -cp.OD / 2, cp.OD / 2, z_, z_ + c.collar[0]))
    xa0 = c.x_mast - s.OD / 2
    for i, sg in enumerate((-1, 1), 1):
        y0 = sg * s.OD / 2; y1 = sg * (s.OD / 2 + ta)
        box(f"arm {i}", "arm", xa0, c.x_apron, min(y0, y1), max(y0, y1), c.z_seat + toe.SEAT_T, c.z_seat + toe.SEAT_T + ha)
    box("seat plate", "seat", -2.0, 2.0, -(s.OD / 2 + ta), s.OD / 2 + ta, c.z_seat, c.z_seat + toe.SEAT_T)
    box("apron", "front", c.x_apron, c.x_apron + tf, -wf / 2, wf / 2, zt + tf, zt + tf + c.apron_len)
    box("toe plate", "front", c.x_apron, c.x_apron + c.toe_len, -wf / 2, wf / 2, zt, zt + tf)
    if c.guides:
        hg = guide_height(c); leg, tg = toe.GUIDE_ANGLE["leg"], toe.GUIDE_ANGLE["t"]; gx0, gx1 = toe.guide_x(c); xc = (gx0 + gx1) / 2
        for i, sg in enumerate((-1, 1), 1):
            if c.guides == "wings":
                y0, y1 = sg * wb / 2, sg * (wb / 2 + toe.WING[1])
                box(f"wing {i}", "wing", xc - toe.WING[0] / 2, xc + toe.WING[0] / 2, min(y0, y1), max(y0, y1), -tb, 0.0)
            ya = sg * (wf / 2 + toe.GUIDE_CLEAR)                                   # the leg that faces the apron's side
            a = _box(gx0, gx1, min(ya, ya + sg * tg), max(ya, ya + sg * tg), 0.0, hg)
            b = _box(gx1 - tg, gx1, min(ya, ya + sg * leg), max(ya, ya + sg * leg), 0.0, hg)   # the leg that stands out, flush with the apron's front face
            add(f"guide {i}", "guide", a.fuse(b), (gx0, gx1, min(ya, ya + sg * leg), max(ya, ya + sg * leg), 0.0, hg))
    if jack:
        body = _box(-J["base_x"] / 2, J["base_x"] / 2, -J["base_y"] / 2, J["base_y"] / 2, d0, d0 + 1.0).fuse(
            cq.Workplane("XY").circle(min(J["base_x"], J["base_y"]) / 2 - 0.4).extrude(J["hmin"] - 1.0).translate((0, 0, d0 + 1.0)).val())
        add("bottle jack (bought)", "jack", body, (-J["base_x"] / 2, J["base_x"] / 2, -J["base_y"] / 2, J["base_y"] / 2, d0, d0 + J["hmin"]))
    return P


def assembly(c, jack=True):
    a = cq.Assembly(name=c.key)
    for p in parts(c, jack):
        r, g, b = COL[p["kind"]]
        a.add(p["shape"], name=p["name"].replace(" ", "_").replace("(", "").replace(")", ""), color=cq.Color(r, g, b, 0.5 if p["kind"] == "jack" else 1.0))
    return a


def steel_volume(c):
    """in3 of steel in the welded pieces (no jack): the check against the cut list's weight."""
    return sum(p["shape"].Volume() for p in parts(c, jack=False))
