# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Cut list of a jack straight from its parameters (no CAD kernel needed): stock, length, holes, welds.
Used by the cost model, the build sheets, the drawings and the SolidWorks hand-off.  Mirrors osj/cad.py."""
import math
from .data import Pipe, nut_height
from .designs import Jack

STEEL_LB_IN3 = 0.2836


def _flat(t, w):
    return ("flat", float(t), float(w))


def _pipe(p: Pipe):
    return ("pipe", p.nps, p.sch)


def _wt_flat(t, w, L):
    return STEEL_LB_IN3 * t * w * L


def _wt_pipe(p, L):
    return STEEL_LB_IN3 * math.pi / 4 * (p.OD**2 - p.ID**2) * L


def _wt_rod(D, L):
    return STEEL_LB_IN3 * math.pi / 4 * (0.94 * D)**2 * L


def nut_kind(j: Jack):
    if j.nut_len and j.nut_len > 1.6 * nut_height(j.screw.D, j.nut_heavy):
        return "coupling" if j.screw.form == "UN" else "double"
    return "hex"


def rod_length(j: Jack):
    if j.recess:                       # nut + exposed screw; the screw end is ground flush with the wrench nut
        return j.nut_h + j.ext
    if j.body:
        inside = max(j.guide_len + 1.0, 4.0)
        return j.ext + j.nut_h + j.cap[1] + inside
    return j.ext + j.nut_h + 6.0


def post_bore(j: Jack):
    """Depth of the hole in the foot of a post so the screw can be run down to 1/2 in of travel
    without bottoming in the post (found by the sw-claude-kit interference check)."""
    return float(math.ceil(rod_length(j) - j.nut_h - 0.375))


def cutlist(j: Jack):
    """List of dict(part, stock, length, qty, holes, weight_lb, desc).  stock is a key into cost.STOCK."""
    R, th, D = [], j.screw, j.screw.D
    lab = th.label
    def add(part, stock, length, desc, qty=1, holes="", weight=0.0):
        R.append(dict(part=part, stock=stock, length=round(length, 3), qty=qty, holes=holes,
                      weight_lb=round(weight * qty, 2), desc=desc))
    lag = j.lag or {}
    lagh = f'{lag.get("base_n", 0)} x 7/16 holes, {lag.get("base_edge", 0.75):g} in from each edge' if lag.get("base_n") else ""
    if j.key == "D4":
        add("post", ("lumber", "4x4"), 24, "4x4 post, length to suit (24 in shown)", weight=6.0)
        add("hanger bolt", ("hardware", "hanger bolt 3/8 x 5"), 5, "3/8-16 hanger bolt, 3 in into the end grain", weight=0.15)
        add("jacking nut", ("hardware", "nut 3/8-16"), 0, "3/8-16 hex nut", weight=0.02)
        add("washers", ("hardware", "fender washer 3/8"), 0, "3/8 flat washer and 3/8 x 1-1/2 fender washer", weight=0.03)
        add("lifted block", ("lumber", "2x4"), 8, "2x4 block, 1/2 hole", weight=0.85)
        return R
    bb, bt = j.base
    if j.recess:
        from .designs import plate_hole_d
        lagh = f"1 x {plate_hole_d(j):g} hole, centered (the jacking nut passes through it)"
    add("base plate", _flat(bt, bb), bb, f"{bb:g} x {bb:g} x {bt:g} plate", holes=lagh, weight=_wt_flat(bt, bb, bb))
    if j.recess:
        Lr = rod_length(j)
        if nut_kind(j) == "coupling":
            add("jacking nut", ("hardware", f"coupling nut {lab}"), 0, f"{lab} coupling nut, {j.nut_h:g} long, PLAIN finish (it is welded)", weight=0.9)
        else:
            add("jacking nut", ("hardware", f"heavy hex nut {lab}"), 0, f"two {lab} hex nuts, {j.nut_h / 2:g} long each, welded to each other and through the base plate",
                qty=2, weight=STEEL_LB_IN3 * 0.866 * j.af**2 * j.nut_h / 2 * 0.62)
        add("jack screw", ("rod", lab, j.screw_mat), Lr, f"{lab} rod, plain finish", weight=_wt_rod(D, Lr))
        add("wrench nut", ("hardware", f"hex nut {lab}" if th.form == "UN" else f"heavy hex nut {lab}"), 0,
            f"{lab} hex nut welded on the screw, top face 1/4 in below the screw end", weight=STEEL_LB_IN3 * 0.866 * (j.head_af or j.af)**2 * j.wrench_h * 0.62)
    elif j.body:
        add("body pipe", _pipe(j.body), j.body_len, f"{j.body.label} pipe, square ends", weight=_wt_pipe(j.body, j.body_len))
        if j.tele:
            inner, lap, ext = j.tele["inner"], j.tele["lap"], j.tele["ext"]
            pitch, pd_ = j.tele.get("pitch", 6.0), j.tele["pin_d"]
            add("inner pipe", _pipe(inner), lap + ext, f"{inner.label} pipe, {pd_ + .0625:.3f} cross holes at {pitch:g} in",
                holes=f"{int((lap + ext - 2) // pitch) + 1} x {pd_ + .0625:.3f} cross holes at {pitch:g} in", weight=_wt_pipe(inner, lap + ext))
            add("pin", ("hardware", "bolt 1/2 x 6 A307" if pd_ <= 0.5 else "bolt 5/8 x 5 Gr 5"), 6, f'{pd_:g} in bolt used as the pin', weight=0.4)
        cb, ct = j.cap
        hole = D + j.hole_clear
        add("cap plate", _flat(ct, cb), cb, f"{cb:g} x {cb:g} x {ct:g} plate", holes=f"1 x {hole:.3f} hole, centered",
            weight=_wt_flat(ct, cb, cb))
        if j.guide_plate:
            gs, gt = j.guide_plate
            add("guide plate", _flat(gt, 3.0), gs, f"{gs:g} x {gs:g} x {gt:g} plate (corners clipped to fit the bore)",
                holes=f"1 x {hole:.3f} hole, centered", weight=_wt_flat(gt, gs, gs))
        elif j.guide_len:
            gp = j.guide_pipe or Pipe("1-1/4", 80)
            add("guide sleeve", _pipe(gp), j.guide_len, f"{gp.label} pipe (ID {gp.ID:.3f})", weight=_wt_pipe(gp, j.guide_len))
        nk = nut_kind(j)
        if nk == "coupling":
            add("jacking nut", ("hardware", f"coupling nut {lab}"), 0, f"{lab} coupling nut, {j.nut_h:g} long", weight=0.9)
        elif nk == "double":
            add("jacking nut", ("hardware", f"heavy hex nut {lab}"), 0, f"two {lab} heavy hex nuts, tack-welded together on the screw", qty=2,
                weight=STEEL_LB_IN3 * 0.866 * j.af**2 * j.nut_h / 2 * 0.62)
        else:
            add("jacking nut", ("hardware", f"{'heavy ' if j.nut_heavy else ''}hex nut {lab}"), 0,
                f"{lab} {'heavy ' if j.nut_heavy else ''}hex nut", weight=STEEL_LB_IN3 * 0.866 * j.af**2 * j.nut_h * 0.62)
        if th.form == "UN" and j.screw_mat == "A307" and not j.guide_len:
            add("jack bolt", ("hardware", f"hex bolt {lab} x 6"), 6, f"{lab} x 6 hex bolt, head down inside the pipe", weight=_wt_rod(D, 6) + 0.25)
        else:
            Lr = rod_length(j)
            add("jack screw", ("rod", lab, j.screw_mat), Lr, f"{lab} rod", weight=_wt_rod(D, Lr))
            add("stop nut", ("hardware", f"hex nut {lab}" if th.form == "UN" else "stop collar"), 0,
                "nut or collar welded on the bottom of the screw (over-travel stop)", weight=0.2)
    elif j.post:
        Lr = rod_length(j)
        add("jack screw", ("rod", lab, j.screw_mat), Lr, f"{lab} rod, welded to the base plate", weight=_wt_rod(D, Lr))
        if nut_kind(j) == "coupling":
            add("jacking nut", ("hardware", f"coupling nut {lab}"), 0, f"{lab} coupling nut, {j.nut_h:g} long, carries the socket", weight=0.9)
        else:
            add("jacking nut", ("hardware", f"heavy hex nut {lab}"), 0, f"{lab} nut with a turning handle", weight=0.8)
        p_ = j.post
        add("socket plate", _flat(0.375, 4.0), p_["d"] + 1.0, "3/8 plate under the socket, clearance hole",
            holes=f"1 x {D + .125:.3f} hole", weight=_wt_flat(.375, p_["b"] + 1, p_["d"] + 1))
        add("post socket", _flat(0.25, 4.0), 6.0, "socket box: four 1/4 x 4 flats, 6 long, welded square around the post", qty=4,
            weight=_wt_flat(.25, 4, 6))
        if j.lag:
            add("top cap plate", _flat(0.375, 4.0), 8.0, "4 x 8 x 3/8 plate on top of the post, long side along the beam",
                holes="2 x 7/16 holes on the long center line, 3/4 in from each end", weight=_wt_flat(.375, 4, 8))
            add("top cap straps", _flat(0.25, 4.0), 4.0, "four 1/4 x 4 flats, 4 long, welded square under the cap plate around the post", qty=4,
                holes="1 x 5/16 hole each (screw into the post)", weight=_wt_flat(.25, 4, 4))
        add("post", ("lumber", "4x4" if p_["d"] < 5 else ("4x6" if p_["b"] < 5 else "6x6")), p_["length"],
            f'{p_["b"]:g} x {p_["d"]:g} post, {D + .125:.3f} hole {post_bore(j):g} deep in the lower end', weight=0.0203 * p_["b"] * p_["d"] * p_["length"])
    kind, tb, tt = j.top
    if not j.post:
        if kind == "nut":
            add("head nut", ("hardware", f"{'heavy ' if j.nut_heavy else ''}hex nut {lab}"), 0, f"{lab} nut welded flush with the screw end",
                weight=STEEL_LB_IN3 * 0.866 * j.af**2 * j.nut_h * 0.62)
        else:
            if j.head_nut:
                add("head nut", ("hardware", f"hex nut {lab}"), 0, f"{lab} hex nut, plain finish, welded around the screw's top flush with its end; the loose head sits on it",
                    weight=STEEL_LB_IN3 * (0.866 * j.head_af**2 - math.pi / 4 * D**2) * j.head_nut)
            if j.rocker:
                from .designs import BY_KEY
                r_ = j.rocker; pp = r_["pipe"]; sw = BY_KEY[j.key[:-1]].top[1]; st, sl = r_["seat_t"], r_["seat_len"]; tt_, tw_, th_ = r_["end_stop"]
                add("head plate", _flat(st, sw), sl, f"{sw:g} x {sl:g} x {st:g} head plate, welded to the screw end", holes="none", weight=_wt_flat(st, sw, sl))
                add("half pipe", ("hardware", "nipple 1 x 6"), r_["len"], f'{pp.label} black nipple, 6 in: the plain middle {r_["len"]:g} in, split lengthwise (one half is the seat)', weight=_wt_pipe(pp, r_["len"]) / 2)
                add("rocker bar", ("hardware", "round bar 1 x 3"), r_["len"], f'{r_["bar_d"]:g} in A36 round bar, {r_["len"]:g} in long, ends square', weight=STEEL_LB_IN3 * math.pi / 4 * r_["bar_d"]**2 * r_["len"])
                add("top plate", _flat(tt, tb), j.head_len, f"{tb:g} x {j.head_len:g} x {tt:g} top plate, loose: lagged to the beam, its bar lies in the half pipe",
                    holes="2 x 7/16 holes on the long center line, 3/4 in from each end", weight=_wt_flat(tt, tb, j.head_len))
                add("end stop", _flat(tt_, 4.0), tw_, f"{tt_:g} x {tw_:g} x {th_:g} tab cut from a 3/8 x 4 cutoff, welded under the top plate at each end of the bar", qty=2, weight=_wt_flat(tt_, tw_, th_))
                n = lag.get("base_n", 0) + 2
                add("lag screws", ("hardware", "lag 3/8 x 4"), 0, "3/8 x 4 hex lag screws with washers: two through the top plate into the beam" + (", the rest through the base plate when the jack is fastened down" if lag.get("base_n") else ""), qty=n, weight=0.12)
                return R
            if kind == "swivel" and not j.loose_head:
                add("head cup", _pipe(Pipe("1-1/2")), 1.0, '1-1/2" Sch 40 pipe cup under the head plate', weight=_wt_pipe(Pipe("1-1/2"), 1))
            w, L = (4.0, tb) if j.key == "M1-H" else (tb, j.head_len or tb)
            hh = f'{lag["head_n"]} x 7/16 holes on the long center line, 3/4 in from each end' if lag.get("head_n") else ""
            if j.loose_head:
                hh = "none (solid plate)"
            add("head plate", _flat(tt, w), L, f"{w:g} x {L:g} x {tt:g} head plate", holes=hh, weight=_wt_flat(tt, w, L))
            if j.loose_head:
                from .designs import head_collar, COLLAR_H
                cp = head_collar(j)
                add("head collar", _pipe(cp), COLLAR_H, f'{cp.label} pipe, {COLLAR_H:g} in slice, tack-welded centered under the head plate', weight=_wt_pipe(cp, COLLAR_H))
            if j.lugs:
                lh, lt, gap = j.lugs
                add("saddle lug", _flat(lt, lh), L, f"{lt:g} x {lh:g} flat on edge, {gap:g} in clear between the pair", qty=2,
                    holes="1 x 5/16 hole each, 1 in from the middle of its length; turn one lug end for end so the two lags miss each other", weight=_wt_flat(lt, lh, L))
                add("joist lags", ("hardware", "lag 1/4 x 1-1/2"), 0, "1/4 x 1-1/2 hex lag screws, one through each lug into the joist", qty=2, weight=0.02)
                add("side shims", ("hardware", "shim set"), 0, "strips 2 x 6: two each of 1/16, 1/8 and 1/4 (sheet metal, hardboard, plywood)", weight=0.2)
    if lag:
        n = lag.get("base_n", 0) + lag.get("head_n", 0)
        add("lag screws", ("hardware", "lag 3/8 x 4"), 0, "3/8 x 4 hex lag screws with washers (used when the jack is fastened down)", qty=n, weight=0.12)
    return R


def welds(j: Jack):
    """List of (joint, fillet leg in, length in)."""
    w = min(j.weld[0], j.body.t_nom) if j.body else 0.1875
    W = []
    if j.key == "D4":
        return W
    if j.recess:
        per = 6 * j.af / math.sqrt(3)
        W.append(("jacking nut to base plate, all around, top face", j.weld[0], per))
        W.append(("jacking nut to base plate, all around, underside", j.weld[0], per))
        if nut_kind(j) == "double":
            W.append(("lower jacking nut to upper, all around", 0.1875, per))
        W.append(("wrench nut to the screw, all around, top and bottom", 0.1875, 2 * math.pi * j.screw.D))
        W.append(("stop: a weld bead across the bottom end of the screw, after assembly", 0.125, 1.0))
    elif j.body:
        W.append(("body pipe to base plate, all around", w, math.pi * j.body.OD))
        capon = j.tele["inner"] if j.tele else j.body
        W.append(("cap plate to pipe, all around", min(w, capon.t_nom), math.pi * capon.OD))
        if j.guide_plate:
            W.append(("guide plate to the pipe bore, 4 tacks of 1 in", 0.1875, 4.0))
        elif j.guide_len:
            gp = j.guide_pipe or Pipe("1-1/4", 80)
            W.append(("guide sleeve to the underside of the cap plate, all around", 0.1875, math.pi * gp.OD))
        W.append(("stop nut or collar to the screw end", 0.125, math.pi * j.screw.D))
        if nut_kind(j) == "double":
            W.append(("two jacking nuts to each other, 3 tacks", 0.125, 1.5))
    elif j.post:
        W.append(("screw to base plate, all around", 0.25, math.pi * j.screw.D))
        W.append(("socket box corners and box to socket plate", 0.1875, 4 * 6.0 + 16.0))
        if j.lag:
            W.append(("top cap straps: corners and straps to cap plate", 0.1875, 4 * 4.0 + 16.0))
    kind = j.top[0]
    if not j.post:
        if kind == "nut":
            W.append(("head nut to the screw end, all around", 0.1875, math.pi * j.screw.D))
        elif j.loose_head:
            from .designs import COLLAR_TACK
            leg, Lt, n = COLLAR_TACK
            W.append((f"head collar to the underside of the head plate, {n} tacks equally spaced", leg, n * Lt))
            if j.head_nut:
                W.append(("head nut to the screw, all around on its underside", 0.1875, math.pi * j.screw.D))
        elif j.rocker:
            r_ = j.rocker
            W.append(("head plate to the screw end, all around", 0.25, math.pi * j.screw.D))
            W.append(("half pipe to the head plate, flare-bevel along both sides", 0.1875, 2 * r_["len"]))
            W.append(("bar to the underside of the top plate, flare-bevel along both sides", 0.1875, 2 * r_["len"]))
            W.append(("end stops to the underside of the top plate, fillet each side", 0.125, 4 * r_["end_stop"][1]))
        elif kind == "swivel":
            W.append(("cup to the underside of the head plate, all around", 0.1875, math.pi * 1.9))
        else:
            W.append(("head plate to the screw end, all around", 0.25, math.pi * j.screw.D))
        if j.lugs:
            W.append(("saddle lugs to the head plate, both sides", 0.1875, 4 * (j.head_len or j.top[1])))
    return W


def weight(j: Jack, steel_only=False):
    return sum(r["weight_lb"] for r in cutlist(j) if not (steel_only and r["stock"][0] == "lumber"))
