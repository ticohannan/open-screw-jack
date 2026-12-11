# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Parametric CAD (CadQuery) for every variant: parts list, STEP assembly, renders.

Threads are modeled as plain cylinders at the major diameter (cosmetic); the thread
call-out travels in the part name and the BOM.  Z is up, the origin is on the ground
under the center of the jack.  Units: inches (STEP is written in inches).
"""
import math
import cadquery as cq
from .data import nut_height, LUMBER, Pipe
from .designs import BY_KEY, Jack, Site

STEEL_DENSITY = 0.2836  # lb/in^3
WOOD_DENSITY = 0.0203   # lb/in^3 (about 35 pcf Southern Pine at 12 % MC)
COL = dict(plate=(0.62, 0.64, 0.67), pipe=(0.35, 0.37, 0.40), screw=(0.16, 0.47, 0.84), nut=(0.92, 0.41, 0.20),
           wood=(0.87, 0.72, 0.48), pin=(0.89, 0.29, 0.28), ctx=(0.80, 0.70, 0.55), weld=(0.70, 0.20, 0.20))


def plate(b, t, hole=0.0, b2=None):
    w = cq.Workplane("XY").box(b, b2 or b, t, centered=(True, True, False))
    return w.faces(">Z").workplane().hole(hole).val() if hole else w.val()


def drilled(shape, pts, d):
    """Through holes of diameter d at (x, y) points in a plate lying in XY."""
    w = cq.Workplane("XY").add(shape)
    cutter = cq.Workplane("XY").pushPoints(pts).circle(d / 2).extrude(50).translate((0, 0, -25))
    return w.cut(cutter).val()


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
            pad = block(12, 12, 1.5)
            if j.recess:
                from .designs import pad_hole_d
                pad = drilled(pad, [(0, 0)], pad_hole_d(j))
            add("context_wood_pad", pad, "ctx", "Southern Pine", "2x12 pad (context only)"); z += 1.5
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
    bp = plate(bb, bt)
    lag = j.lag or {}
    if lag.get("base_n"):
        e = bb / 2 - lag["base_edge"]
        bp = drilled(bp, [(e, e), (-e, e), (e, -e), (-e, -e)], 0.4375)
    if j.recess:
        from .designs import plate_hole_d, RECESS_PROUD
        from .cutlist import nut_kind, rod_length
        bp = drilled(bp, [(0, 0)], plate_hole_d(j))
        add("base_plate", bp, "plate", "A36", f"{bb:g} x {bb:g} x {bt:g} plate, {plate_hole_d(j):g} hole in the center")
        fill = cq.Workplane("XY").circle(plate_hole_d(j) / 2).extrude(bt).cut(cq.Workplane("XY").polygon(6, j.af / math.cos(math.radians(30))).extrude(bt)).val()
        add("weld_fill", fill, "weld", "E7018", "weld metal filling the gap between the hole and the nut, the full plate thickness", zloc=None)
        z += bt
        ztop_nut = z + RECESS_PROUD
        if nut_kind(j) == "double":
            add("jacking_nut", hexnut(D, j.af, j.nut_h / 2), "nut", "steel", f"{th.label} hex nut, upper of two, welded through the base plate", zloc=ztop_nut - j.nut_h / 2)
            add("jacking_nut_2", hexnut(D, j.af, j.nut_h / 2), "nut", "steel", f"{th.label} hex nut, lower of two, welded to the upper", zloc=ztop_nut - j.nut_h)
        else:
            add("jacking_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} coupling nut, {j.nut_h:g} long, welded through the base plate", zloc=ztop_nut - j.nut_h)
        Lr = rod_length(j)
        zs0 = ztop_nut - j.nut_h                      # drawn at full travel: screw tail flush with the bottom of the nut
        add("jack_screw", rod(D, Lr), "screw", j.screw_mat, f"{th.label} rod x {Lr:.2f} long", zloc=zs0)
        zw = zs0 + Lr - j.wrench_h                    # screw end flush with the top of the wrench nut
        add("wrench_nut", hexnut(D, j.head_af or j.af, j.wrench_h), "nut", "steel", f"{th.label} hex nut welded on the screw (wrench {j.head_af or j.af:g} in)", zloc=zw)
        z = zw + j.wrench_h
    else:
        add("base_plate", bp, "plate", "A36", f"{bb:g} x {bb:g} x {bt:g} plate" + (", four 7/16 holes" if lag.get("base_n") else "")); z += bt
    if j.recess:
        pass
    elif j.body:
        body = j.body
        add("body_pipe", tube(body.OD, body.ID, j.body_len), "pipe", "A53-B", f"{body.label} x {j.body_len:g} long")
        z += j.body_len
        cap_on = body
        if j.tele:
            inner, lap, ext = j.tele["inner"], j.tele["lap"], j.tele["ext"]
            ip = cq.Workplane("XY").circle(inner.OD / 2).circle(inner.ID / 2).extrude(lap + ext)
            pitch, hd = j.tele.get("pitch", 6.0), j.tele["pin_d"] + 0.0625
            for k in range(int((lap + ext - 2) // pitch) + 1):
                ip = ip.cut(cq.Workplane("XZ").workplane(offset=-inner.OD).center(0, 1.0 + pitch * k).circle(hd / 2).extrude(2 * inner.OD))
            add("inner_pipe", ip.val(), "pipe", "A53-B", f"{inner.label} x {lap + ext:g} long, {hd:.3f} holes at {pitch:g} in", zloc=z - lap)
            zpin = z + (0.25 if not j.tele["through_outer"] else -2.0)
            pin = cq.Workplane("XZ").workplane(offset=-(body.OD / 2 + 1.0)).circle(j.tele["pin_d"] / 2).extrude(body.OD + 2.0).val()
            add("pin", pin, "pin", j.tele["pin_grade"], f'{j.tele["pin_d"]:g} in bolt x 6 long' +
                (" resting on outer pipe rim" if not j.tele["through_outer"] else " through both pipes"), zloc=zpin)
            z += ext
            cap_on = inner
        cb, ct = j.cap
        hole = D + j.hole_clear
        add("cap_plate", plate(cb, ct, hole), "plate", "A36", f"{cb:g} x {cb:g} x {ct:g} plate, {hole:.3f} hole")
        if j.guide_plate:
            gs, gt = j.guide_plate
            add("guide_plate", plate(gs, gt, hole), "plate", "A36", f"{gs:g} x {gs:g} x {gt:g} guide plate, {hole:.3f} hole", zloc=z - j.guide_len)
        elif j.guide_len:
            gp = j.guide_pipe or Pipe("1-1/4", 80)
            add("guide_sleeve", tube(gp.OD, gp.ID, j.guide_len), "pipe", "A53-B", f"{gp.label} x {j.guide_len:g} guide sleeve (ID {gp.ID:.3f})",
                zloc=z - j.guide_len)
        z += ct
        zseat = z
        from .cutlist import nut_kind
        if nut_kind(j) == "double":
            add("jacking_nut", hexnut(D, j.af, j.nut_h / 2), "nut", "steel", f"{th.label} heavy hex nut, lower of two")
            add("jacking_nut_2", hexnut(D, j.af, j.nut_h / 2), "nut", "steel", f"{th.label} heavy hex nut, upper of two, tack-welded to the lower", zloc=z + j.nut_h / 2)
        else:
            add("jacking_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} {'coupling nut' if nut_kind(j) == 'coupling' else ('heavy ' if j.nut_heavy else '') + 'hex nut'}, {j.nut_h:.2f} tall")
        ztop = zseat + j.nut_h + j.ext
        if th.form == "UN" and j.screw_mat == "A307" and not j.guide_len:
            Lb = 6.0
            add("jack_bolt", hexbolt(D, Lb, j.af), "screw", j.screw_mat, f"{th.label} x 6 hex bolt, head down inside the pipe",
                zloc=ztop - Lb - 0.61 * D)
        else:
            inside = max(j.guide_len + 1.0, 4.0)
            Lr = j.ext + j.nut_h + ct + inside
            add("jack_screw", rod(D, Lr), "screw", j.screw_mat, f"{th.label} rod x {Lr:.1f} long", zloc=ztop - Lr)
            if th.form == "UN":      # as the cut list: a hex nut on all-thread, a round collar on Acme
                add("stop_nut", hexnut(D, j.af, 0.5 * D), "nut", "steel", "stop nut welded to the bottom of the screw (over-travel stop)",
                    zloc=ztop - Lr)
            else:
                cod = min(D + 0.5, (j.body.ID if not j.tele else j.tele["inner"].ID) - 0.15)
                add("stop_nut", tube(cod, D, 0.25), "nut", "steel", f"{cod:.2f} od x 1/4 round collar welded to the bottom of the screw (over-travel stop)",
                    zloc=ztop - Lr)
        z = ztop
    elif j.post:   # post jack: screw stands on the base plate, nut carries the post socket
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
        from .cutlist import post_bore
        pb = post_bore(j)
        post = cq.Workplane("XY").box(p_["b"], p_["d"], p_["length"], centered=(True, True, False)).faces("<Z").workplane().hole(D + 0.125, pb).val()
        add("post", post, "wood", p_["grade"], f'{p_["b"]:g} x {p_["d"]:g} post x {p_["length"]:g} long, {D + 0.125:.3f} hole x {pb:g} deep in the lower end')
        z += p_["length"]
        if j.lag:
            straps = cq.Workplane("XY").rect(p_["b"] + 0.5, p_["d"] + 0.5).rect(p_["b"] + 0.03, p_["d"] + 0.03).extrude(4.0).val()
            add("top_cap_straps", straps, "plate", "A36", "four 1/4 x 4 x 4 flats welded square under the cap plate", zloc=z - 4.0)
            cp = drilled(plate(4.0, 0.375, b2=8.0), [(0, 3.25), (0, -3.25)], 0.4375)
            add("top_cap_plate", cp, "plate", "A36", "4 x 8 x 3/8 cap plate, two 7/16 holes")
            z += 0.375
    kind, tb, tt = j.top
    if not j.post:
        if kind == "nut":
            add("head_nut", hexnut(D, j.af, j.nut_h), "nut", "steel", f"{th.label} nut welded flush with the screw end", zloc=z - j.nut_h)
        else:
            if j.head_nut:
                add("head_nut_loose", hexnut(D, j.head_af, j.head_nut), "nut", "steel", f"{th.label} hex nut welded around the screw's top, flush with its end; the loose head sits on it", zloc=z - j.head_nut)
            if j.rocker:      # welded head plate, half pipe across it, bar under a loose top plate (the rocking line runs along X, across the beam)
                r_ = j.rocker; pp = r_["pipe"]; Lr = r_["len"]; Rb = r_["bar_d"] / 2
                sw = BY_KEY[j.key[:-1]].top[1]
                add("head_plate", plate(sw, r_["seat_t"], b2=r_["seat_len"]), "plate", "A36", f"{sw:g} x {r_['seat_len']:g} x {r_['seat_t']:g} head plate welded to the screw")
                z += r_["seat_t"]
                zp = z + pp.OD / 2                                     # the pipe's axis: the half pipe lies on the head plate, open side up
                half = cq.Workplane("YZ").circle(pp.OD / 2).circle(pp.ID / 2).extrude(Lr / 2, both=True).cut(
                    cq.Workplane("XY").box(2 * Lr, 2 * pp.OD, pp.OD, centered=(True, True, False))).val()
                add("half_pipe", half, "pipe", "A53-B", f"{pp.label} pipe x {Lr:g}, split lengthwise, one half welded across the head plate, open side up", zloc=zp)
                zb = zp - (pp.ID / 2 - Rb)                             # the bar rests in the bottom of the half pipe
                add("rocker_bar", cq.Workplane("YZ").circle(Rb).extrude(Lr / 2, both=True).val(), "screw", "A36", f"{r_['bar_d']:g} round bar x {Lr:g}, welded under the top plate along both sides", zloc=zb)
                z = zb + Rb
                from .designs import ROCKER_STOP_GAP
                tt_, tw_, th_ = r_["end_stop"]
                for sg, nm in ((1, "end_stop_a"), (-1, "end_stop_b")):
                    add(nm, block(tt_, tw_, th_).translate((sg * (Lr / 2 + ROCKER_STOP_GAP + tt_ / 2), 0, 0)), "plate", "A36",
                        f"{tt_:g} x {tw_:g} x {th_:g} tab welded under the top plate at the end of the bar (keeps the top plate from sliding off across the beam)", zloc=z - th_)
                add("top_plate", drilled(plate(tb, tt, b2=j.head_len), [(0, j.head_len / 2 - 0.75), (0, -(j.head_len / 2 - 0.75))], 0.4375), "plate", "A36", f"{tb:g} x {j.head_len:g} x {tt:g} top plate, loose: its bar lies in the half pipe")
                z += tt
                kind = "rocker"
        if not j.post and kind not in ("nut", "rocker"):
            if kind == "swivel" and not j.loose_head:
                add("head_cup", tube(1.900, 1.610, 1.0), "pipe", "A53-B", '1-1/2" Sch 40 x 1 long cup welded under the head plate', zloc=z - 1.0)
            b2 = 4.0 if j.key == "M1-H" else j.head_len
            hp = plate(tb, tt, b2=b2)
            if j.key == "M1-H":            # long side along the beam (the beam runs in Y)
                hp = hp.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 90)
            if lag.get("head_n") and j.head_len:
                hp = drilled(hp, [(0, j.head_len / 2 - 0.75), (0, -(j.head_len / 2 - 0.75))], 0.4375)
            if j.loose_head:
                from .designs import head_collar, COLLAR_H
                cp = head_collar(j)
                add("head_collar", tube(cp.OD, cp.ID, COLLAR_H), "pipe", "A53-B", f"{cp.label} x {COLLAR_H:g} slice, tack-welded under the head plate around the {'wrench' if j.recess else 'head'} nut", zloc=z - COLLAR_H)
            add("head_plate", hp, "plate", "A36", f"{tb:g} x {(b2 or tb):g} x {tt:g} head plate" +
                (" (loose and solid: sits on the wrench nut, centered by its collar)" if j.recess else
                 " (loose and solid: sits on the head nut, centered by its collar)" if j.head_nut else
                 (" (loose on the screw, held by the cup)" if kind == "swivel" else " welded to the screw")))
            z += tt
            if j.lugs:
                lh, lt, gap = j.lugs
                for sgn, nm in ((1, "saddle_lug_a"), (-1, "saddle_lug_b")):
                    lug = cq.Workplane("XY").box(lt, j.head_len or tb, lh, centered=(True, True, False)).translate((sgn * (gap + lt) / 2, 0, 0))
                    from .designs import LUG_LAG_OFFSET
                    lug = lug.cut(cq.Workplane("YZ").workplane(offset=-10).center(sgn * LUG_LAG_OFFSET, lh / 2).circle(0.15625).extrude(20)).val()
                    add(nm, lug, "plate", "A36", f"{lt:g} x {lh:g} flat on edge, {(j.head_len or tb):g} long")
    if context:
        bm = site.beam
        if j.lugs and bm["w"] > j.lugs[2]:
            bm = dict(bm, w=1.5, t=7.25)           # a channel head holds one 2x joist on edge
        add("context_beam", cq.Workplane("XY").box(bm["w"], 24, bm["t"], centered=(True, True, False)).val(), "ctx", "Southern Pine",
            "member being lifted (context only)")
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
