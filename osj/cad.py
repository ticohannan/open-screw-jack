# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Parametric CAD (CadQuery) for every variant: parts list, STEP assembly, renders.

Threads are modelled as plain cylinders at the major diameter (cosmetic); the thread
call-out travels in the part name and the BOM.  Z is up, the origin is on the ground
under the centre of the jack.  Units: inches (STEP is written in inches).
"""
import math
import cadquery as cq
from .data import nut_height, LUMBER
from .designs import Jack, Site

STEEL_DENSITY = 0.2836  # lb/in^3
WOOD_DENSITY = 0.0203   # lb/in^3 (about 35 pcf Southern Pine at 12 % MC)
COL = dict(plate=(0.62, 0.64, 0.67), pipe=(0.35, 0.37, 0.40), screw=(0.16, 0.47, 0.84), nut=(0.92, 0.41, 0.20),
           wood=(0.87, 0.72, 0.48), pin=(0.89, 0.29, 0.28), ctx=(0.80, 0.70, 0.55))


def plate(b, t, hole=0.0, b2=None):
    w = cq.Workplane("XY").box(b, b2 or b, t, centered=(True, True, False))
    return w.faces(">Z").workplane().hole(hole).val() if hole else w.val()


def tube(od, id_, L):
    return cq.Workplane("XY").circle(od / 2).circle(id_ / 2).extrude(L).val()


def rod(d, L):
    return cq.Workplane("XY").circle(d / 2).extrude(L).val()


def hexnut(D, af, h):
    return cq.Workplane("XY").polygon(6, af / math.cos(math.radians(30))).circle(D / 2).extrude(h).val()


def hexbolt(D, L, af):
    head = cq.Workplane("XY").polygon(6, af / math.cos(math.radians(30))).extrude(0.61 * D)
    return head.faces(">Z").workplane().circle(D / 2).extrude(L).val()


def block(w, d, t):
    return cq.Workplane("XY").box(w, d, t, centered=(True, True, False)).val()


def parts(j: Jack, site: Site = None, context=True):
    """List of dicts: name, shape (already placed), kind, material, desc."""
    P, z = [], 0.0
    def add(name, shape, kind, material, desc, zloc=None, qty=1):
        P.append(dict(name=name, shape=shape.moved(cq.Location(cq.Vector(0, 0, z if zloc is None else zloc))),
                      kind=kind, material=material, desc=desc, qty=qty))
    site = site or Site()
    if context:
        if not site.below:
            add("context_wood_pad", block(12, 12, 1.5), "ctx", "Southern Pine", "2x12 pad (context only)"); z += 1.5
        for i, b in enumerate(site.below):
            add(f"context_block_{i}", block(b["w"], b["d"], b["t"]), "ctx", "Southern Pine", "cribbing block (context only)"); z += b["t"]
    th, D = j.screw, j.screw.D
    if j.key == "D4":
        add("post_4x4", block(3.5, 3.5, 24), "wood", "Southern Pine", "4x4 post, 24 in shown"); z += 24
        add("hanger_bolt", rod(D, 5.0), "screw", "steel", f"{th.label} hanger bolt, 3 in into end grain", zloc=z - 3.0)
        add("jacking_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} hex nut", zloc=z + 1.0)
        add("washer", tube(1.0, D + 0.03, 0.08), "plate", "steel", "3/8 flat washer", zloc=z + 1.0 + j.nut_h)
        add("fender_washer", tube(1.5, D + 0.03, 0.075), "plate", "steel", "3/8 x 1-1/2 fender washer", zloc=z + 1.08 + j.nut_h)
        add("lifted_block_2x4", cq.Workplane("XY").box(3.5, 8, 1.5, centered=(True, True, False)).faces(">Z").workplane().hole(0.5).val(),
            "wood", "Southern Pine", "2x4 block drilled 1/2 in", zloc=z + 1.155 + j.nut_h)
        return P
    bb, bt = j.base
    add("base_plate", plate(bb, bt), "plate", "A36", f"{bb:g} x {bb:g} x {bt:g} plate"); z += bt
    if j.body:
        body = j.body
        add("body_pipe", tube(body.OD, body.ID, j.body_len), "pipe", "A53-B", f"{body.label} x {j.body_len:g} long")
        z += j.body_len
        cap_on = body
        if j.tele:
            inner, lap, ext = j.tele["inner"], j.tele["lap"], j.tele["ext"]
            ip = cq.Workplane("XY").circle(inner.OD / 2).circle(inner.ID / 2).extrude(lap + ext)
            for k in range(int((lap + ext - 2) // 6) + 1):           # pin holes every 6 in
                ip = ip.cut(cq.Workplane("XZ").workplane(offset=-inner.OD).center(0, 1.0 + 6 * k).circle(0.28).extrude(2 * inner.OD))
            add("inner_pipe", ip.val(), "pipe", "A53-B", f"{inner.label} x {lap + ext:g} long, 9/16 holes at 6 in", zloc=z - lap)
            zpin = z + (0.25 if not j.tele["through_outer"] else -2.0)
            pin = cq.Workplane("XZ").workplane(offset=-(body.OD / 2 + 1.0)).circle(j.tele["pin_d"] / 2).extrude(body.OD + 2.0).val()
            add("pin", pin, "pin", j.tele["pin_grade"], f'{j.tele["pin_d"]:g} in bolt x 6 long' +
                (" resting on outer pipe rim" if not j.tele["through_outer"] else " through both pipes"), zloc=zpin)
            z += ext
            cap_on = inner
        cb, ct = j.cap
        hole = D + j.hole_clear
        add("cap_plate", plate(cb, ct, hole), "plate", "A36", f"{cb:g} x {cb:g} x {ct:g} plate, {hole:.3f} hole")
        if j.guide_len:
            add("guide_sleeve", tube(1.660, 1.278, j.guide_len), "pipe", "A53-B", f'1-1/4" Sch 80 x {j.guide_len:g} guide sleeve (ID 1.278)',
                zloc=z - j.guide_len)
        z += ct
        zseat = z
        add("jacking_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} {'heavy ' if j.nut_heavy else ''}hex nut, {j.nut_h:.2f} tall")
        ztop = zseat + j.nut_h + j.ext
        if th.form == "UN" and j.screw_mat == "A307" and not j.guide_len:
            Lb = 6.0
            add("jack_bolt", hexbolt(D, Lb, j.af), "screw", j.screw_mat, f"{th.label} x 6 hex bolt, head down inside the pipe",
                zloc=ztop - Lb - 0.61 * D)
        else:
            inside = max(j.guide_len + 1.0, 4.0)
            Lr = j.ext + j.nut_h + ct + inside
            add("jack_screw", rod(D, Lr), "screw", j.screw_mat, f"{th.label} rod x {Lr:.1f} long", zloc=ztop - Lr)
            add("stop_nut", hexnut(D, j.af, 0.5 * D), "nut", "steel", "stop nut welded to the bottom of the screw (over-travel stop)",
                zloc=ztop - Lr)
        z = ztop
    else:   # post jack: screw stands on the base plate, nut carries the post socket
        Lr = j.ext + j.nut_h + 6.0
        add("jack_screw", rod(D, Lr), "screw", j.screw_mat, f"{th.label} rod x {Lr:.1f}, welded to base plate")
        z += j.ext
        add("jacking_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} nut with turning handle")
        z += j.nut_h
        add("socket_plate", plate(j.post["b"] + 1.0, 0.375, D + 0.125, b2=j.post["d"] + 1.0), "plate", "A36", "3/8 plate under the socket, clearance hole")
        z += 0.375
        p_ = j.post
        sock = cq.Workplane("XY").rect(p_["b"] + 0.5, p_["d"] + 0.5).rect(p_["b"] + 0.03, p_["d"] + 0.03).extrude(6.0).val()
        add("post_socket", sock, "plate", "A500", f'HSS {p_["b"] + 0.5:g} x {p_["d"] + 0.5:g} x 1/4 x 6 long socket for the dressed post')
        post = cq.Workplane("XY").box(p_["b"], p_["d"], p_["length"], centered=(True, True, False)).faces("<Z").workplane().hole(D + 0.125, 6.5).val()
        add("post", post, "wood", p_["grade"], f'{p_["b"]:g} x {p_["d"]:g} post x {p_["length"]:g} long, {D + 0.125:.3f} hole x 6.5 deep in the lower end')
        z += p_["length"]
    kind, tb, tt = j.top
    if not j.post:
        if kind == "nut":
            add("head_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} nut welded flush with the screw end", zloc=z - j.nut_h)
        else:
            if kind == "swivel":
                add("head_cup", tube(1.900, 1.610, 1.0), "pipe", "A53-B", '1-1/2" Sch 40 x 1 long cup welded under the head plate', zloc=z - 1.0)
            b2 = 4.0 if j.key == "M1-H" else None
            hp = plate(tb, tt, b2=b2)
            if j.key == "M1-H":            # long side along the beam (the beam runs in Y)
                hp = hp.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 90)
            add("head_plate", hp, "plate", "A36", f"{tb:g} x {(b2 or tb):g} x {tt:g} head plate" +
                (" (loose on the screw, held by the cup)" if kind == "swivel" else " welded to the screw"))
            z += tt
    if context:
        bm = site.beam
        add("context_beam", cq.Workplane("XY").box(bm["w"], 24, bm["t"], centered=(True, True, False)).val(), "ctx", "Southern Pine",
            "4x6 beam on edge (context only)")
    return P


def assembly(j, site=None, context=True):
    a = cq.Assembly(name=j.key.replace("-", "_"))
    for p in parts(j, site, context):
        r, g, b = COL[p["kind"]]
        a.add(p["shape"], name=p["name"], color=cq.Color(r, g, b, 0.45 if p["kind"] == "ctx" else 1.0))
    return a


def bom(j, site=None):
    rows = []
    for p in parts(j, site, context=False):
        vol = p["shape"].Volume()
        dens = WOOD_DENSITY if p["kind"] == "wood" else STEEL_DENSITY
        rows.append(dict(variant=j.key, part=p["name"], qty=p["qty"], material=p["material"], description=p["desc"],
                         weight_lb=round(vol * dens, 2)))
    return rows


def render(j, path, site=None):
    """Shaded PNG: outside view and half section side by side."""
    import numpy as np, pyvista as pv
    pv.OFF_SCREEN = True
    ps = parts(j, site, context=True)
    zmax = max(p["shape"].BoundingBox().zmax for p in ps)
    cutter = cq.Workplane("XY").box(40, 40, zmax + 10, centered=(True, False, False)).translate((0, -40, -2)).val()
    pl = pv.Plotter(shape=(1, 2), off_screen=True, window_size=(1500, 1100), border=False)
    for col, cut in enumerate((False, True)):
        pl.subplot(0, col)
        for p in ps:
            sh = p["shape"].cut(cutter) if cut else p["shape"]
            v, f = sh.tessellate(0.01, 0.2)
            if not f:
                continue
            pts = np.array([[a.x, a.y, a.z] for a in v]); faces = np.hstack([[3, *t] for t in f])
            pl.add_mesh(pv.PolyData(pts, faces), color=COL[p["kind"]], opacity=(0.35 if (p["kind"] == "ctx" and not cut) else 1.0),
                        smooth_shading=False, show_edges=False, specular=0.2)
        pl.add_text("half section" if cut else j.key, font_size=12, color="#0b0b0b", position="upper_left")
        pl.enable_parallel_projection(); pl.view_vector((1.0, -1.6, 0.55), viewup=(0, 0, 1)); pl.set_background("#fcfcfb")
        pl.camera.zoom(1.25)
    pl.screenshot(str(path)); pl.close()
