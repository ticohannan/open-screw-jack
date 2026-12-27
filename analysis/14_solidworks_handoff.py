# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 14 - SolidWorks hand-off: part and assembly specs, analysis studies and reference values
# Run from the repo root:  `python analysis/14_solidworks_handoff.py`
# Writes `handoff/solidworks/sw-parts/` in the layout of the sw-parts workspace of sw-claude-kit
# (specs in mm, partspec format; assemblies; simulation study specs), and `handoff/solidworks/designs.json`
# (every design's parameters, cut list, welds and reference results in inches and pounds).
# Check the specs offline with the kit:  `python -m partspec preview <spec>`  /  `python -m partspec asm <spec>`.

# %%
import sys, pathlib, json, math, dataclasses
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd, numpy as np
from osj import designs as dz, cutlist as cl, tall
from osj.data import Pipe, E_STEEL
OUT = ROOT / "handoff/solidworks"; WS = OUT / "sw-parts"
for d in ("requests", "specs", "drafts", "sim"):
    (WS / d).mkdir(parents=True, exist_ok=True)
TAB = ROOT / "results/tables"
IN = 25.4
LBF = 4.4482216
PSI = 0.00689476
PAD_H = 0.5          # mm: a raised ring under the nut so the seat is a face a load can be put on
KEYS = ["C1", "C1A", "S1", "M1-F", "TC", "TS", "X1", "X2", "J1", "J1-C"]


UNC_CALLOUT = {1.0: "1-8 UNC", 0.75: "3/4-10 UNC"}
ACME_CALLOUT = {1.25: "1-1/4-5 ACME", 1.5: "1-1/2-4 ACME"}        # in the kit's table from kit/acme-sizes


def callout(th):
    return UNC_CALLOUT.get(th.D) if th.form == "UN" else ACME_CALLOUT.get(th.D) if th.form == "ACME" else None


def mm(x):
    return round(x * IN, 3)


def nm(k):
    return "osj_" + k.lower().replace("-", "")


RELEASE = {"units": {"part": "IPS", "drawing": [{"system": "IPS", "decimals": 3}], "primary": "IPS"},
           "after_build": {"leave_open": "none"}}


def spec(name, params, features, material):
    return {"name": name, "units": "mm", "document_units": "IPS", "base_plane": "top", "params": params, "features": features,
            "release": dict(RELEASE, material=material)}


def holes4(idn, z_expr, e):
    return {"id": idn, "op": "cut", "plane": {"z": z_expr}, "extent": "through_all",
            "profile": [{"circle": {"d": "lag_d", "cx": f"-{e}", "cy": f"-{e}"}, "pattern": {"grid": {"nx": 2, "ny": 2, "dx": f"2*{e}", "dy": f"2*{e}"}}}]}


def body_spec(j, name, pipe=None, length=None, with_base=True, with_cap=True, cross=None):
    """Welded body as one solid: base plate, pipe, cap plate, guide sleeve, nut pad."""
    pipe = pipe or j.body; length = j.body_len if length is None else length
    p = {"pipe_od": mm(pipe.OD), "pipe_id": mm(pipe.ID), "pipe_len": mm(length)}
    f, z0 = [], "0"
    if with_base:
        p.update(base_w=mm(j.base[0]), base_t=mm(j.base[1]))
        f.append({"id": "base", "op": "extrude", "profile": {"rect": {"w": "base_w", "h": "base_w"}}, "depth": "base_t"})
        z0 = "base_t"
        if (j.lag or {}).get("base_n"):
            p.update(lag_d=mm(0.4375), lag_x=mm(j.base[0] / 2 - j.lag["base_edge"]))
            f.append(holes4("lag_holes", "base_t", "lag_x"))
        f.append({"id": "pipe", "op": "extrude", "plane": {"z": z0}, "profile": [{"circle": {"d": "pipe_od"}}, {"circle": {"d": "pipe_id"}}], "depth": "pipe_len"})
    else:
        f.append({"id": "pipe", "op": "extrude", "profile": [{"circle": {"d": "pipe_od"}}, {"circle": {"d": "pipe_id"}}], "depth": "pipe_len"})
    ztop = f"{z0} + pipe_len" if with_base else "pipe_len"
    if with_cap:
        hole = j.screw.D + j.hole_clear
        p.update(cap_w=mm(j.cap[0]), cap_t=mm(j.cap[1]), cap_hole=mm(hole), pad_d=mm(j.af), pad_h=PAD_H)
        f.append({"id": "cap", "op": "extrude", "plane": {"z": ztop}, "profile": [{"rect": {"w": "cap_w", "h": "cap_w"}}, {"circle": {"d": "cap_hole"}}], "depth": "cap_t"})
        if j.guide_len and not j.guide_plate:
            gp = j.guide_pipe or Pipe("1-1/4", 80)
            p.update(guide_od=mm(gp.OD), guide_id=mm(gp.ID), guide_len=mm(j.guide_len))
            f.append({"id": "guide", "op": "extrude", "plane": {"z": ztop}, "dir": "-z", "profile": [{"circle": {"d": "guide_od"}}, {"circle": {"d": "guide_id"}}], "depth": "guide_len"})
        f.append({"id": "nut_pad", "op": "extrude", "plane": {"z": f"{ztop} + cap_t"}, "profile": [{"circle": {"d": "pad_d"}}, {"circle": {"d": "cap_hole"}}], "depth": "pad_h"})
    if cross:
        d, zs, n, pitch = cross
        p.update(pin_hole=mm(d), pin_z=mm(zs), pin_pitch=mm(pitch))
        prof = {"circle": {"d": "pin_hole", "cx": 0, "cy": "pin_z"}}
        if n > 1:
            prof["pattern"] = {"linear": {"count": n, "dx": 0, "dy": "pin_pitch"}}
        f.append({"id": "pin_holes", "op": "cut", "plane": {"normal": "y", "offset": 0}, "extent": "through_all", "profile": [prof]})
    return spec(name, p, f, "ASTM A36 Steel")


def nut_spec(j, name):
    p = {"af": mm(j.af), "bore": mm(j.screw.D) + 0.2, "nut_h": mm(j.nut_h)}
    return spec(name, p, [{"id": "hex", "op": "extrude", "profile": [{"hex": {"af": "af"}}, {"circle": {"d": "bore"}}], "depth": "nut_h"}], "Plain Carbon Steel")


def screw_spec(j, name, rod_len, head=True, foot=False):
    """Screw with what is welded to it: stop collar and head plate (short jacks), or the base plate (post foot)."""
    th = j.screw
    p = {"rod_d": mm(th.D), "rod_len": mm(rod_len)}
    f = []
    if foot:
        p.update(base_w=mm(j.base[0]), base_t=mm(j.base[1]))
        f.append({"id": "base", "op": "extrude", "profile": {"rect": {"w": "base_w", "h": "base_w"}}, "depth": "base_t"})
        if (j.lag or {}).get("base_n"):
            p.update(lag_d=mm(0.4375), lag_x=mm(j.base[0] / 2 - j.lag["base_edge"]))
            f.append(holes4("lag_holes", "base_t", "lag_x"))
        f.append({"id": "rod", "op": "extrude", "plane": {"z": "base_t"}, "profile": {"circle": {"d": "rod_d"}}, "depth": "rod_len"})
        zt = "base_t + rod_len"
    else:
        if th.form == "UN":        # as the cut list: a hex stop nut on all-thread, a round collar on Acme
            p.update(stop_af=mm(j.af), collar_t=mm(0.5 * th.D))
            f.append({"id": "stop_nut", "op": "extrude", "profile": {"hex": {"af": "stop_af"}}, "depth": "collar_t"})
        else:
            cod = min(th.D + 0.5, (j.body.ID if not j.tele else j.tele["inner"].ID) - 0.15)
            p.update(collar_d=mm(cod), collar_t=mm(0.25))
            f.append({"id": "collar", "op": "extrude", "profile": {"circle": {"d": "collar_d"}}, "depth": "collar_t"})
        f.append({"id": "rod", "op": "extrude", "plane": {"z": "collar_t"}, "profile": {"circle": {"d": "rod_d"}}, "depth": "rod_len - collar_t"})
        zt = "rod_len"
    if callout(th):
        zb = "base_t" if foot else "collar_t"
        f.append({"id": "thr", "op": "thread", "thread": callout(th), "external": True,
                  "edge": {"type": "circle", "z": zb, "near": ["rod_d / 2", 0, zb]}, "length": "rod_len" if foot else "rod_len - collar_t"})
    if head:
        kind, tb, tt = j.top
        w, L = (4.0, tb) if j.key == "M1-H" else (tb, j.head_len or tb)
        p.update(head_w=mm(w), head_l=mm(L), head_t=mm(tt))
        f.append({"id": "head", "op": "extrude", "plane": {"z": zt}, "profile": {"rect": {"w": "head_w", "h": "head_l"}}, "depth": "head_t"})
        if (j.lag or {}).get("head_n") and j.head_len:
            p.update(lag_d=mm(0.4375), head_lag_y=mm(L / 2 - 0.75))
            f.append({"id": "head_lag_holes", "op": "cut", "plane": {"z": f"{zt} + head_t"}, "extent": "through_all",
                      "profile": [{"circle": {"d": "lag_d", "cx": 0, "cy": "-head_lag_y"}, "pattern": {"linear": {"count": 2, "dx": 0, "dy": "2*head_lag_y"}}}]})
        if j.lugs:
            lh, lt, gap = j.lugs
            p.update(lug_h=mm(lh), lug_t=mm(lt), lug_gap=mm(gap), lug_hole=mm(0.3125))
            f.append({"id": "lugs", "op": "extrude", "plane": {"z": f"{zt} + head_t"}, "depth": "lug_h",
                      "profile": [{"rect": {"w": "lug_t", "h": "head_l", "cx": "-(lug_gap + lug_t) / 2", "cy": 0}},
                                  {"rect": {"w": "lug_t", "h": "head_l", "cx": "(lug_gap + lug_t) / 2", "cy": 0}}]})
            f.append({"id": "lug_holes", "op": "cut", "plane": {"normal": "x", "offset": 0}, "extent": "through_all",
                      "profile": [{"circle": {"d": "lug_hole", "cx": 0, "cy": f"{zt} + head_t + lug_h / 2"}}]})
    return spec(name, p, f, "AISI 1020")


def recess_base_spec(j, name):
    """Base plate with the jacking nut welded through it, as one solid.  Origin at the bottom of the nut."""
    from osj.designs import RECESS_PROUD
    p = {"af": mm(j.af), "bore": mm(j.screw.D) + 0.2, "nut_h": mm(j.nut_h), "base_w": mm(j.base[0]), "base_t": mm(j.base[1]), "proud": mm(RECESS_PROUD)}
    f = [{"id": "nut", "op": "extrude", "profile": [{"hex": {"af": "af"}}, {"circle": {"d": "bore"}}], "depth": "nut_h"},
         {"id": "plate", "op": "extrude", "plane": {"z": "nut_h - proud - base_t"}, "profile": [{"rect": {"w": "base_w", "h": "base_w"}}, {"circle": {"d": "bore"}}], "depth": "base_t"}]
    return spec(name, p, f, "ASTM A36 Steel")


def recess_screw_spec(j, name, rod_len):
    """Screw with the wrench nut welded on, flush with its top end."""
    th = j.screw
    p = {"rod_d": mm(th.D), "rod_len": mm(rod_len), "wr_af": mm(j.head_af or j.af), "wr_h": mm(j.wrench_h)}
    f = [{"id": "rod", "op": "extrude", "profile": {"circle": {"d": "rod_d"}}, "depth": "rod_len"},
         {"id": "wrench_nut", "op": "extrude", "plane": {"z": "rod_len - wr_h"}, "profile": {"hex": {"af": "wr_af"}}, "depth": "wr_h"}]
    if callout(th):     # thread from the bottom end up to the wrench nut
        f.append({"id": "thr", "op": "thread", "thread": callout(th), "external": True,
                  "edge": {"type": "circle", "z": 0, "near": ["rod_d / 2", 0, 0]}, "length": "rod_len - wr_h"})
    return spec(name, p, f, "AISI 1020")


def loose_head_spec(j, name):
    kind, tb, tt = j.top
    cp = dz.head_collar(j)          # solid plate; the collar's tacks make it one part with the plate
    p = {"head_w": mm(tb), "head_l": mm(j.head_len or tb), "head_t": mm(tt), "col_od": mm(cp.OD), "col_id": mm(cp.ID), "col_h": mm(dz.COLLAR_H)}
    return spec(name, p, [{"id": "head", "op": "extrude", "profile": {"rect": {"w": "head_w", "h": "head_l"}}, "depth": "head_t"},
                          {"id": "collar", "op": "extrude", "plane": {"z": 0}, "dir": "-z", "extent": "blind", "depth": "col_h",
                           "profile": [{"circle": {"d": "col_od"}}, {"circle": {"d": "col_id"}}]}], "ASTM A36 Steel")


def box_spec(name, inner_b, inner_d, wall, height, plate=None, plate_first=True, hole=None, lag=None):
    """A flat-bar box (socket or cap straps) welded to a plate, as one solid."""
    p = {"box_in_x": mm(inner_b), "box_in_y": mm(inner_d), "wall": mm(wall), "box_h": mm(height)}
    box = lambda z, d="+z": {"id": "box", "op": "extrude", "plane": {"z": z}, "profile": [{"rect": {"w": "box_in_x + 2*wall", "h": "box_in_y + 2*wall"}}, {"rect": {"w": "box_in_x", "h": "box_in_y"}}], "depth": "box_h"}
    f = []
    pw, pl, pt = plate
    p.update(plate_w=mm(pw), plate_l=mm(pl), plate_t=mm(pt))
    prof = [{"rect": {"w": "plate_w", "h": "plate_l"}}]
    if hole:
        p["hole_d"] = mm(hole); prof.append({"circle": {"d": "hole_d"}})
    if plate_first:
        f.append({"id": "plate", "op": "extrude", "profile": prof, "depth": "plate_t"}); f.append(box("plate_t"))
    else:
        f.append(dict(box("0"), plane={"z": 0})); f.append({"id": "plate", "op": "extrude", "plane": {"z": "box_h"}, "profile": prof, "depth": "plate_t"})
        if lag:
            p.update(lag_d=mm(0.4375), lag_y=mm(pl / 2 - 0.75))
            f.append({"id": "lag_holes", "op": "cut", "plane": {"z": "box_h + plate_t"}, "extent": "blind", "depth": "plate_t", "dir": "-z",
                      "profile": [{"circle": {"d": "lag_d", "cx": 0, "cy": "-lag_y"}, "pattern": {"linear": {"count": 2, "dx": 0, "dy": "2*lag_y"}}}]})
    return spec(name, p, f, "ASTM A36 Steel")


def post_spec(j, name):
    p_ = j.post
    p = {"post_b": mm(p_["b"]), "post_d": mm(p_["d"]), "post_len": mm(p_["length"]), "bore_d": mm(j.screw.D + 0.125), "bore_depth": mm(cl.post_bore(j))}
    return spec(name, p, [{"id": "post", "op": "extrude", "profile": {"rect": {"w": "post_b", "h": "post_d"}}, "depth": "post_len"},
                          {"id": "bore", "op": "cut", "plane": {"z": 0}, "extent": "blind", "depth": "bore_depth", "dir": "+z", "profile": [{"circle": {"d": "bore_d"}}]}], "Pine")


def fused_spec(j, name):
    """The whole short jack as one solid, exactly as the CalculiX buckling model (case F5): everything bonded,
    screw at its root diameter, nut as a cylinder across flats, square head plate."""
    p = {"base_w": mm(j.base[0]), "base_t": mm(j.base[1]), "pipe_od": mm(j.body.OD), "pipe_id": mm(j.body.ID), "pipe_len": mm(j.body_len),
         "cap_w": mm(j.cap[0]), "cap_t": mm(j.cap[1]), "nut_d": mm(j.af), "nut_h": mm(j.nut_h), "root_d": mm(j.screw.d_minor),
         "screw_h": mm(j.h_screw), "head_w": mm(j.top[1]), "head_t": mm(j.top[2]), "dip": mm(1.0)}
    f = [{"id": "base", "op": "extrude", "profile": {"rect": {"w": "base_w", "h": "base_w"}}, "depth": "base_t"},
         {"id": "pipe", "op": "extrude", "plane": {"z": "base_t"}, "profile": [{"circle": {"d": "pipe_od"}}, {"circle": {"d": "pipe_id"}}], "depth": "pipe_len"},
         {"id": "cap", "op": "extrude", "plane": {"z": "base_t + pipe_len"}, "profile": {"rect": {"w": "cap_w", "h": "cap_w"}}, "depth": "cap_t"},
         {"id": "nut", "op": "extrude", "plane": {"z": "base_t + pipe_len + cap_t"}, "profile": {"circle": {"d": "nut_d"}}, "depth": "nut_h"},
         {"id": "screw", "op": "extrude", "plane": {"z": "base_t + pipe_len + cap_t + nut_h"}, "profile": {"circle": {"d": "root_d"}}, "depth": "screw_h - nut_h"},
         {"id": "stub", "op": "extrude", "plane": {"z": "base_t + pipe_len"}, "dir": "-z", "profile": {"circle": {"d": "root_d"}}, "depth": "dip"},
         {"id": "head", "op": "extrude", "plane": {"z": "base_t + pipe_len + cap_t + screw_h"}, "profile": {"rect": {"w": "head_w", "h": "head_w"}}, "depth": "head_t"}]
    return spec(name, p, f, "ASTM A36 Steel")


STEEL = {"custom": {"e_mpa": round(E_STEEL * PSI), "nu": 0.30, "rho_kg_m3": 7850, "yield_mpa": round(36e3 * PSI, 1),
                    "plastic_point": [0.2, round(58e3 * PSI, 1)],
                    "source": "open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); "
                              "plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL"},
         "allowables": {"yield_mpa": round(36e3 * PSI, 1), "source": "ASTM A36 minimum yield, as used in open-screw-jack"}}


def study(name, part, question, load_cases, studies, regions, probes, expected, mesh_mm):
    return {"name": name, "brief": {"purpose": "explore", "question": question, "requested_by": "ticohannan", "request": f"requests/{name}.md"},
            "part": {"spec": f"../../specs/{part}.json"}, "material": STEEL, "regions": regions, "load_cases": load_cases,
            "mesh": {"start_mm": mesh_mm, "refine_ratio": 1.5, "levels": 3}, "probes": probes, "studies": studies, "criteria": [],
            "_benchmark": {"phase": "P1/P2", "source": "ticohannan/open-screw-jack", "expected": expected}}


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1) + "\n")


# %% parts and assemblies
manifest = []
for k in KEYS:
    j = dz.BY_KEY[k]; n = nm(k)
    parts, comps, params, configs, counts = {}, [], {}, {}, []
    if j.recess:
        Lr = cl.rod_length(j)
        parts[f"{n}_base"] = recess_base_spec(j, f"{n}_base")
        parts[f"{n}_screw"] = recess_screw_spec(j, f"{n}_screw", Lr)
        parts[f"{n}_head"] = loose_head_spec(j, f"{n}_head")
        params = {"NUT_H": mm(j.nut_h), "ROD": mm(Lr), "WR_H": mm(j.wrench_h), "LIFT": mm(j.travel)}
        comps = [{"id": "base", "part": f"{n}_base", "fixed": True, "color": "#8A8F96"},
                 {"id": "screw", "part": f"{n}_screw", "ref": "base", "at": [0, 0, "NUT_H - ROD + WR_H + LIFT"], "color": "#2A78D6"},
                 {"id": "head", "part": f"{n}_head", "ref": "base", "at": [0, 0, "NUT_H + WR_H + LIFT"], "color": "#8A8F96"}]
        configs = {"Raised": {"LIFT": mm(j.travel)}, "Collapsed": {"LIFT": 0}}
        explode = [{"components": ["head"], "move": [0, 0, 80]}, {"components": ["screw"], "move": [0, 0, 40]}]
    elif k in ("C1", "C1A", "S1", "M1-F", "J1", "J1-C"):
        Lr = cl.rod_length(j)
        zseat = j.base[1] + j.body_len + j.cap[1]
        parts[f"{n}_body"] = body_spec(j, f"{n}_body")
        parts[f"{n}_nut"] = nut_spec(j, f"{n}_nut")
        parts[f"{n}_screw"] = screw_spec(j, f"{n}_screw", Lr)
        params = {"SEAT": mm(zseat) + PAD_H, "NUT_H": mm(j.nut_h), "ROD": mm(Lr), "EXT": mm(j.ext)}
        comps = [{"id": "body", "part": f"{n}_body", "fixed": True, "color": "#8A8F96"},
                 {"id": "nut", "part": f"{n}_nut", "ref": "body", "at": [0, 0, "SEAT"], "color": "#D9783C"},
                 {"id": "screw", "part": f"{n}_screw", "ref": "body", "at": [0, 0, "SEAT + NUT_H + EXT - ROD"], "color": "#2A78D6"}]
        configs = {"Extended": {"EXT": mm(j.ext)}, "Retracted": {"EXT": mm(0.5)}}
        explode = [{"components": ["screw"], "move": [0, 0, 200]}, {"components": ["nut"], "move": [0, 0, 60]}]
    elif k == "TC":
        Lr = cl.rod_length(j); p_ = j.post
        parts[f"{n}_foot"] = screw_spec(j, f"{n}_foot", Lr, head=False, foot=True)
        parts[f"{n}_nut"] = nut_spec(j, f"{n}_nut")
        parts[f"{n}_socket"] = box_spec(f"{n}_socket", p_["b"] + 0.03, p_["d"] + 0.03, 0.25, 6.0, plate=(p_["b"] + 1, p_["d"] + 1, 0.375), hole=j.screw.D + 0.125)
        parts[f"{n}_post"] = post_spec(j, f"{n}_post")
        parts[f"{n}_cap"] = box_spec(f"{n}_cap", p_["b"] + 0.03, p_["d"] + 0.03, 0.25, 4.0, plate=(4.0, 8.0, 0.375), plate_first=False, lag=True)
        params = {"BASE_T": mm(j.base[1]), "EXT": mm(j.ext), "NUT_H": mm(j.nut_h), "SOCK_T": mm(0.375), "POST": mm(p_["length"]), "CAP_BOX": mm(4.0)}
        comps = [{"id": "foot", "part": f"{n}_foot", "fixed": True, "color": "#8A8F96"},
                 {"id": "nut", "part": f"{n}_nut", "ref": "foot", "at": [0, 0, "BASE_T + EXT"], "color": "#D9783C"},
                 {"id": "socket", "part": f"{n}_socket", "ref": "foot", "at": [0, 0, "BASE_T + EXT + NUT_H"], "color": "#8A8F96"},
                 {"id": "post", "part": f"{n}_post", "ref": "foot", "at": [0, 0, "BASE_T + EXT + NUT_H + SOCK_T"], "color": "#D8BE8A"},
                 {"id": "cap", "part": f"{n}_cap", "ref": "foot", "at": [0, 0, "BASE_T + EXT + NUT_H + SOCK_T + POST - CAP_BOX"], "color": "#8A8F96"}]
        configs = {"Extended": {"EXT": mm(j.ext)}, "Retracted": {"EXT": mm(0.5)}}
        explode = [{"components": ["cap"], "move": [0, 0, 300]}, {"components": ["post"], "move": [0, 0, 150]}]
    else:   # TS
        Lr = cl.rod_length(j); t_ = j.tele
        hd = t_["pin_d"] + 0.0625
        parts[f"{n}_outer"] = body_spec(j, f"{n}_outer", with_cap=False, cross=(hd, j.base[1] + j.body_len - 2.0, 1, 1.0))
        inner_len = t_["inner_len"]
        ncross = int((inner_len - 2) // t_["pitch"]) + 1
        parts[f"{n}_inner"] = body_spec(j, f"{n}_inner", pipe=t_["inner"], length=inner_len, with_base=False, cross=(hd, 1.0, ncross, t_["pitch"]))
        parts[f"{n}_nut"] = nut_spec(j, f"{n}_nut")
        parts[f"{n}_screw"] = screw_spec(j, f"{n}_screw", Lr)
        zpin = j.base[1] + j.body_len - 2.0
        params = {"PIN_Z": mm(zpin), "HOLE0": mm(1.0), "PITCH": mm(t_["pitch"]), "N": 8, "INNER": mm(inner_len), "CAP_T": mm(j.cap[1]), "PAD": PAD_H,
                  "NUT_H": mm(j.nut_h), "ROD": mm(Lr), "EXT": mm(j.ext)}
        counts = ["N"]   # N is a number of holes, not a length: written without units in SolidWorks
        # the inner pipe's Nth cross hole (counting from 0 at its lower end) sits on the pin
        comps = [{"id": "outer", "part": f"{n}_outer", "fixed": True, "color": "#6E737A"},
                 {"id": "inner", "part": f"{n}_inner", "ref": "outer", "at": [0, 0, "PIN_Z - HOLE0 - N*PITCH"], "color": "#9AA0A6"},
                 {"id": "nut", "part": f"{n}_nut", "ref": "inner", "at": [0, 0, "INNER + CAP_T + PAD"], "color": "#D9783C"},
                 {"id": "screw", "part": f"{n}_screw", "ref": "inner", "at": [0, 0, "INNER + CAP_T + PAD + NUT_H + EXT - ROD"], "color": "#2A78D6"}]
        configs = {"Low": {"N": 12, "EXT": mm(0.5)}, "Mid": {"N": 8, "EXT": mm(2.0)}, "High": {"N": 4, "EXT": mm(j.ext)}}
        explode = [{"components": ["screw"], "move": [0, 0, 300]}, {"components": ["nut"], "move": [0, 0, 120]}]
    for pn, sp in parts.items():
        dump(WS / "specs" / f"{pn}.json", sp)
    asm = {"name": f"{n}_asm", "kind": "assembly", "units": "mm", "base_plane": "top", "document_units": "IPS",
           "_note": f"open-screw-jack design {k}: {j.title}. Generated by analysis/14_solidworks_handoff.py; dimensions from osj/designs.py.",
           "params": params, **({"counts": counts} if counts else {}),
           "components": comps, "configurations": configs, "explode": explode}
    dump(WS / "specs" / f"{n}_asm.asm.json", asm)
    manifest.append(dict(design=k, assembly=f"{n}_asm", parts=list(parts)))
    print(k, list(parts))

# %% analysis-only geometry and study specs
val = pd.read_csv(TAB / "validation_solid_fe.csv")
buck = pd.read_csv(TAB / "fea_whole_jack_buckling.csv").set_index("variant")
print(val.to_string())
studies = []
# V1: pipe cantilever (closed forms)
P2 = Pipe("2")
v1 = spec("osj_v1_pipe", {"pipe_od": mm(P2.OD), "pipe_id": mm(P2.ID), "pipe_len": mm(36.0)},
          [{"id": "pipe", "op": "extrude", "profile": [{"circle": {"d": "pipe_od"}}, {"circle": {"d": "pipe_id"}}], "depth": "pipe_len"}], "ASTM A36 Steel")
dump(WS / "specs" / "osj_v1_pipe.json", v1)
I = math.pi / 64 * (P2.OD**4 - P2.ID**4)
tip = 100 * 36**3 / (3 * E_STEEL * I); pcr = math.pi**2 * E_STEEL * I / (2 * 36)**2
reg = {"bottom": {"normal": "-z", "at": "zmin"}, "top": {"normal": "+z", "at": "zmax"}}
st = study("osj_v1_pipe_cantilever", "osj_v1_pipe",
           "Benchmark from open-screw-jack: does a 36 in length of 2 in Schedule 40 pipe, fixed at the base, deflect and buckle as the closed forms say?",
           {"side": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "base fixed"}],
                     "loads": [{"type": "force", "on": "top", "n": round(100 * LBF, 2), "dir": [1, 0, 0], "note": "100 lbf sideways on the top face"}]},
            "axial": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "base fixed"}],
                      "loads": [{"type": "force", "on": "top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf down on the top face"}]}},
           [{"id": "static", "type": "static", "load_case": "side"}, {"id": "buck", "type": "buckling", "load_case": "axial", "modes": 2},
            {"id": "hinge", "type": "nonlinear", "load_case": "side", "load_steps": 100, "max_factor": 9, "limit_ratio": 3, "probe": "tip", "plasticity_tol": 0.05}],
           reg, {"tip": {"region": "top", "stat": "max"}},
           [{"study": "static", "quantity": "disp_mm", "at": "tip", "value": round(tip * IN, 4), "tol_pct": 3,
             "closed_form": f"P L^3 / (3 E I) = {tip:.4f} in with nominal wall (beam; shear adds about 1 %). CalculiX here: validation_solid_fe.csv"},
            {"study": "buck", "quantity": "blf", "mode": 1, "value": round(pcr / 1000, 2), "tol_pct": 3,
             "closed_form": f"Euler fixed-free pi^2 E I / (2L)^2 = {pcr / 1000:.1f} kip for a 1 kip load. CalculiX here: validation_solid_fe.csv"},
            {"study": "hinge", "quantity": "limit_load_n", "at": "tip", "value": 3628.8, "tol_pct": 6,
             "closed_form": "beam theory: section moment-curvature of the pipe integrated along its length (the kit's fea.cantilever_limit_load, E 199,948 MPa, "
                            "yield 248.2 MPa, bilinear to the plastic point above), load where the tip deflection is 3 times the elastic line; "
                            "first yield 2,494 N, fully plastic section 3,385 N"}], 6)
dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
# V2: clamped circular plate, plate plasticity benchmark (case f9)
pb = pd.read_csv(TAB / "fea_plate_benchmark.csv").sort_values("mesh_h_in")
pb = pb[pb.finished != False].iloc[0]
a_in, t_in = 3.75, 0.375
A_in2 = math.pi * a_in**2
v2 = spec("osj_v2_disk", {"disk_d": mm(2 * a_in), "t": mm(t_in)},
          [{"id": "disk", "op": "extrude", "profile": {"circle": {"d": "disk_d"}}, "depth": "t"}], "ASTM A36 Steel")
dump(WS / "specs" / "osj_v2_disk.json", v2)
F100 = 100 * A_in2                     # 100 psi on the top face, as a force
st = study("osj_v2_clamped_plate", "osj_v2_disk",
           "Benchmark from open-screw-jack: a solid steel disc 7.5 in across and 3/8 in thick, rim clamped, uniform pressure on top. "
           "Centre deflection while elastic, and the pressure at which the centre deflects 3 times the elastic line (A36, bilinear).",
           {"press": {"fixtures": [{"type": "fixed", "on": "rim", "note": "rim fixed through the thickness (clamped)"}],
                      "loads": [{"type": "force", "on": "top", "n": round(F100 * LBF, 1), "dir": [0, 0, -1], "note": "100 psi on the top face, as a force spread by area"}]}},
           [{"id": "static", "type": "static", "load_case": "press"},
            {"id": "collapse", "type": "nonlinear", "load_case": "press", "load_steps": 100, "max_factor": 24, "limit_ratio": 3, "probe": "centre", "plasticity_tol": 0.05}],
           {"rim": {"type": "cylinder", "d": "disk_d"}, "top": {"normal": "+z", "at": "zmax"}},
           {"centre": {"region": "top", "stat": "max"}},
           [{"study": "static", "quantity": "disp_mm", "at": "centre", "value": round(float(pb.center_defl_per_100psi_in) * IN, 4), "tol_pct": 5,
             "closed_form": f"CalculiX C3D10 (results/tables/fea_plate_benchmark.csv, case f9, mesh {pb.mesh_h_in} in); thin-plate theory p a^4 / (64 D) = "
                            f"{pb.thin_plate_theory_in * IN:.4f} mm (shear adds a few percent at radius / thickness 10)"},
            {"study": "collapse", "quantity": "limit_load_n", "at": "centre", "value": round(float(pb.limit_pressure_psi) * A_in2 * LBF, 0), "tol_pct": 10,
             "closed_form": f"CalculiX, same model, A36 bilinear, centre deflection 3 times the elastic line: {pb.limit_pressure_psi:.0f} psi "
                            f"(mesh {pb.mesh_h_in} in). Perfectly plastic Tresca plate, clamped: 11.26 M0 / a^2 = {pb.tresca_limit_psi:.0f} psi "
                            "(Hopkins and Prager 1953), a lower figure because it has no hardening and no 3-times rule"}], 8)
dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
# F5: whole jack, bonded, buckling
for k in buck.index:
    j = dz.BY_KEY[k]; n = nm(k)
    dump(WS / "specs" / f"{n}_fused.json", fused_spec(j, f"{n}_fused"))
    st = study(f"{n}_fused_buckling", f"{n}_fused",
               f"Reproduction of open-screw-jack case F5 for design {k}: elastic buckling load of the whole jack with every joint bonded, base fixed, head free.",
               {"axial": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "underside of the base plate fixed"}],
                          "loads": [{"type": "force", "on": "top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf spread over the head plate"}]}},
               [{"id": "buck", "type": "buckling", "load_case": "axial", "modes": 2}], reg, {},
               [{"study": "buck", "quantity": "blf", "mode": 1, "value": float(buck.loc[k, "solid_fe_pcr_kip"]), "tol_pct": 10,
                 "closed_form": f"CalculiX C3D10 solid model {buck.loc[k, 'solid_fe_pcr_kip']} kip; stepped beam model {buck.loc[k, 'beam_fe_pcr_kip']} kip (results/tables/fea_whole_jack_buckling.csv)"}], 8)
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
# F5t: TS at full extension, bonded: buckling
def ts_fused_spec(j, name):
    o, i = j.body, j.tele["inner"]; lap, ext = j.tele["lap"], j.tele["ext"]
    p = {"base_w": mm(j.base[0]), "base_t": mm(j.base[1]), "outer_od": mm(o.OD), "outer_id": mm(o.ID), "outer_len": mm(j.body_len), "lap": mm(lap),
         "inner_od": mm(i.OD), "inner_id": mm(i.ID), "ext": mm(ext), "cap_w": mm(j.cap[0]), "cap_t": mm(j.cap[1]), "nut_d": mm(j.af), "nut_h": mm(j.nut_h),
         "root_d": mm(j.screw.d_minor), "screw_h": mm(j.h_screw), "head_w": mm(j.top[1]), "head_t": mm(j.top[2])}
    f = [{"id": "base", "op": "extrude", "profile": {"rect": {"w": "base_w", "h": "base_w"}}, "depth": "base_t"},
         {"id": "outer", "op": "extrude", "plane": {"z": "base_t"}, "profile": [{"circle": {"d": "outer_od"}}, {"circle": {"d": "outer_id"}}], "depth": "outer_len - lap"},
         {"id": "lap_fused", "op": "extrude", "plane": {"z": "base_t + outer_len - lap"}, "profile": [{"circle": {"d": "outer_od"}}, {"circle": {"d": "inner_id"}}], "depth": "lap"},
         {"id": "inner", "op": "extrude", "plane": {"z": "base_t + outer_len"}, "profile": [{"circle": {"d": "inner_od"}}, {"circle": {"d": "inner_id"}}], "depth": "ext"},
         {"id": "cap", "op": "extrude", "plane": {"z": "base_t + outer_len + ext"}, "profile": {"rect": {"w": "cap_w", "h": "cap_w"}}, "depth": "cap_t"},
         {"id": "nut", "op": "extrude", "plane": {"z": "base_t + outer_len + ext + cap_t"}, "profile": {"circle": {"d": "nut_d"}}, "depth": "nut_h"},
         {"id": "screw", "op": "extrude", "plane": {"z": "base_t + outer_len + ext + cap_t + nut_h"}, "profile": {"circle": {"d": "root_d"}}, "depth": "screw_h - nut_h"},
         {"id": "head", "op": "extrude", "plane": {"z": "base_t + outer_len + ext + cap_t + screw_h"}, "profile": {"rect": {"w": "head_w", "h": "head_w"}}, "depth": "head_t"}]
    return spec(name, p, f, "ASTM A36 Steel")


if "TS" in dz.BY_KEY:
    from osj import checks as _ck
    jts = dz.BY_KEY["TS"]; o_, i_ = jts.body, jts.tele["inner"]
    I_ = lambda od, idd: math.pi / 64 * (od**4 - idd**4)
    segs = [(jts.base[1] + jts.body_len - jts.tele["lap"], E_STEEL * I_(o_.OD, o_.ID)), (jts.tele["lap"], E_STEEL * I_(o_.OD, i_.ID)),
            (jts.tele["ext"] + jts.cap[1], E_STEEL * I_(i_.OD, i_.ID)), (jts.nut_h, E_STEEL * math.pi / 64 * jts.af**4),
            (jts.h_screw - jts.nut_h, E_STEEL * jts.screw.I_root), (jts.top[2], 50 * E_STEEL * I_(o_.OD, o_.ID))]
    beam_ts = _ck.stepped_cantilever_pcr(segs, n=120)
    tsf = pd.read_csv(TAB / "fea_ts_buckling.csv").iloc[0] if (TAB / "fea_ts_buckling.csv").exists() else None
    ref = float(tsf.solid_fe_pcr_lb) if tsf is not None and tsf.finished else beam_ts
    dump(WS / "specs" / "osj_ts_fused.json", ts_fused_spec(jts, "osj_ts_fused"))
    st = study("osj_ts_fused_buckling", "osj_ts_fused",
               "Design TS (telescoping tall build) at full extension with every joint bonded and the telescope's lap filled: elastic buckling load, base fixed, head free. "
               "An upper bound for the real jack, whose telescope has clearance and a pin.",
               {"axial": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "underside of the base plate fixed"}],
                          "loads": [{"type": "force", "on": "top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf spread over the head plate"}]}},
               [{"id": "buck", "type": "buckling", "load_case": "axial", "modes": 2}], reg, {},
               [{"study": "buck", "quantity": "blf", "mode": 1, "value": round(ref / 1000, 2), "tol_pct": 10,
                 "closed_form": (f"CalculiX C3D10 solid model {tsf.solid_fe_pcr_lb:,.0f} lbf (results/tables/fea_ts_buckling.csv, case f5t); " if tsf is not None and tsf.finished else "")
                                + f"stepped-beam eigenvalue of the same bonded sections: {beam_ts:,.0f} lbf. The design check itself (inner pipe column, K = 2.1, with "
                                  "safety factor) allows 2,322 lbf at this extension"}], 10)
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
# F2: cap plate under the nut, on the welded body
cap = pd.read_csv(TAB / "fea_cap_plate.csv").set_index("variant")
seat = pd.read_csv(TAB / "fea_cap_plate_seat.csv")      # case f2d, C1 only
for k in [x for x in ("C1",) if x in cap.index]:
    j = dz.BY_KEY[k]; n = nm(k)
    st = study(f"{n}_cap_plate", f"{n}_body",
               f"Reproduction of open-screw-jack case F2 for design {k}: stress in the cap plate when the nut bears on it.",
               {"seat": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "underside of the base plate fixed"}],
                         "loads": [{"type": "force", "on": "seat", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf on the raised nut seat"}]}},
               [{"id": "static", "type": "static", "load_case": "seat"}],
               {"bottom": {"normal": "-z", "at": "zmin"}, "seat": {"feature": "nut_pad", "normal": "+z", "at": "zmax"}, "cap_under": {"feature": "cap", "normal": "-z"}},
               {"plate": {"region": "cap_under", "stat": "max", "keep_out_mm": 3}},
               [{"study": "static", "quantity": "von_mises_mpa", "at": "plate", "value": float(seat.iloc[-1]["under_max_keepout_mpa"]), "tol_pct": 15,
                 "closed_form": "CalculiX largest von Mises on the plate's underside per kip, nodes within 3 mm of the face's edges (pipe junction, screw hole) left out, "
                                "load on a 0.5 mm seat the nut's size (results/tables/fea_cap_plate_seat.csv, case f2d; 19.32 and 19.44 MPa on two meshes, so converged). "
                                "Without the keep-out the maximum and the 99.5th percentile keep rising with the mesh (singular corners) and are not a fair comparison. "
                                "Case f2's figures fuse the nut to the plate, which stiffens it, so they are not comparable either. "
                                "The reference model has a 3 in pipe stub, so expect the same stress within the tolerance, not the same deflection"}], 4)
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
    # F2e: plastic collapse of the cap plate, nut loose (seat load), on a 3 in pipe stub as in the CalculiX model
    col = pd.read_csv(TAB / "fea_cap_collapse_seat.csv")
    col = col[col.get("finished", True) != False]
    if col["load"].str.contains("seat yields").any():          # the seat yields with the plate, as the one-body part does (methods.md, 2026-11-28)
        col = col[col["load"].str.contains("seat yields")]
    col = col[col.fe_collapse_lb.notna()].sort_values("plate_h_in").groupby("variant").head(1).set_index("variant")   # finest finished mesh
for k in [x for x in ("C1", "C1A", "S1") if x in col.index]:
    j = dz.BY_KEY[k]; n = nm(k)
    body = json.loads((WS / "specs" / f"{n}_body.json").read_text())
    stub_p = {kk: body["params"][kk] for kk in ("pipe_od", "pipe_id", "cap_w", "cap_t", "cap_hole", "pad_d", "pad_h")}
    stub_p["pipe_len"] = mm(3.0)
    stub = spec(f"{n}_cap_stub", stub_p,
                [{"id": "pipe", "op": "extrude", "profile": [{"circle": {"d": "pipe_od"}}, {"circle": {"d": "pipe_id"}}], "depth": "pipe_len"},
                 {"id": "cap", "op": "extrude", "plane": {"z": "pipe_len"}, "profile": [{"rect": {"w": "cap_w", "h": "cap_w"}}, {"circle": {"d": "cap_hole"}}], "depth": "cap_t"},
                 {"id": "nut_pad", "op": "extrude", "plane": {"z": "pipe_len + cap_t"}, "profile": [{"circle": {"d": "pad_d"}}, {"circle": {"d": "cap_hole"}}], "depth": "pad_h"}],
                "ASTM A36 Steel")
    dump(WS / "specs" / f"{n}_cap_stub.json", stub)
    st = study(f"{n}_cap_collapse", f"{n}_cap_stub",
               f"Reproduction of open-screw-jack case F2e for design {k}: plastic collapse of the cap plate with the nut loose, on a 3 in pipe stub.",
               {"seat": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "lower end of the pipe stub fixed"}],
                         "loads": [{"type": "force", "on": "seat", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf on the 0.5 mm nut seat, scaled by the load factor"}]}},
               [{"id": "collapse", "type": "nonlinear", "load_case": "seat", "load_steps": 100, "max_factor": max(40, round(1.6 * float(col.loc[k, "fe_collapse_lb"]) / 1000)), "limit_ratio": 3, "probe": "seat", "plasticity_tol": 0.05}],
               {"bottom": {"normal": "-z", "at": "zmin"}, "seat": {"feature": "nut_pad", "normal": "+z", "at": "zmax"}},
               {"seat": {"region": "seat", "stat": "max"}},
               [{"study": "collapse", "quantity": "limit_load_n", "at": "seat", "value": round(float(col.loc[k, "fe_collapse_lb"]) * LBF, 0), "tol_pct": 10,
                 "closed_form": f"CalculiX C3D10, elastic-plastic A36 plate, pipe stub and seat (the seat yields with the plate), load on the seat, collapse where the seat's deflection is 3 times "
                                f"the elastic line: {col.loc[k, 'fe_collapse_lb']:,.0f} lbf (results/tables/fea_cap_collapse_seat.csv, case f2e). "
                                "The CalculiX run follows one node near the seat's outer edge; this study takes the seat's largest deflection. "
                                + ("Hand yield-line limits: 20,880 lbf (edge free to rotate), 41,750 lbf (edge clamped)" if k == "C1" else
                                   f"Squash load of the pipe under the plate, for scale: {j.body.Fy * j.body.A:,.0f} lbf")}], 4)
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])

# F12: head plate on the end of the screw
hp = pd.read_csv(TAB / "fea_head_plate.csv") if (TAB / "fea_head_plate.csv").exists() else pd.DataFrame()
if len(hp):     # the design's own support and thickness, finest mesh
    own = [(dz.BY_KEY[v].top[0] == "plate" and sp in ("screw end, welded", "screw end, welded, lugs on the plate") or dz.BY_KEY[v].top[0] == "swivel" and sp.startswith("top of the") and "screw hole" not in sp)
           and hd.endswith(f" x {dz.BY_KEY[v].top[2]:g}") for v, sp, hd in zip(hp.variant, hp.support, hp["head"])]
    hp = hp[own].sort_values("plate_h_in").groupby("variant").head(1).set_index("variant")
site_ = dz.Site()
for k in hp.index:
    j = dz.BY_KEY[k]; n = nm(k); kind, hw, ht = j.top; hl = j.head_len or hw
    hb = [it for it in dz.layout(j, site_, "mean") if it["name"] == "head/beam"][0]
    pw, pdd = min(hb["w"], hw - 0.04), min(hb["d"], hl - 0.04)
    leg = j.weld[0] if kind == "plate" else 0.0
    prm = {"rod_d": mm(j.screw.d_minor), "stub_len": mm(2 * j.screw.D), "head_w": mm(hw), "head_l": mm(hl), "head_t": mm(ht),
           "pad_w": mm(pw), "pad_l": mm(pdd), "pad_h": PAD_H}
    feats = [{"id": "stub", "op": "extrude", "profile": {"circle": {"d": "rod_d"}}, "depth": "stub_len"}]
    if kind == "swivel":                             # the loose plate rests on the top of its wrench nut
        del prm["rod_d"]; prm.update({"nut_af": mm(j.head_af or j.af), "bore_d": mm(j.screw.D)})
        feats = [{"id": "stub", "op": "extrude", "profile": [{"hex": {"af": "nut_af"}}, {"circle": {"d": "bore_d"}}], "depth": "stub_len"}]
    if leg:
        prm["weld_leg"] = mm(leg)
        feats.append({"id": "weld", "op": "revolve", "axis": "z", "profile": {"turned": [
            {"z": "stub_len - weld_leg", "d": 0}, {"z": "stub_len - weld_leg", "d": "rod_d"},
            {"z": "stub_len", "d": "rod_d + 2*weld_leg"}, {"z": "stub_len", "d": 0}]}})
    hole = []                                        # loose heads are solid (centred by a collar, not modelled here)
    if j.lugs:                                       # channel head: two lugs on edge along the plate, the 2x bears between them
        lh, lt, gap = j.lugs
        prm.update({"lug_h": mm(lh), "lug_t": mm(lt), "lug_gap": mm(gap), "pad_w": mm(1.5)})
    feats += [{"id": "head", "op": "extrude", "plane": {"z": "stub_len"}, "profile": [{"rect": {"w": "head_w", "h": "head_l"}}] + hole, "depth": "head_t"},
              {"id": "pad", "op": "extrude", "plane": {"z": "stub_len + head_t"}, "profile": [{"rect": {"w": "pad_w", "h": "pad_l"}}] + hole, "depth": "pad_h"}]
    if j.lugs:
        feats.append({"id": "lugs", "op": "extrude", "plane": {"z": "stub_len + head_t"}, "depth": "lug_h",
                      "profile": [{"rect": {"w": "lug_t", "h": "head_l", "cx": f"{sg}(lug_gap/2 + lug_t/2)", "cy": 0}} for sg in ("", "-")]})
    dump(WS / "specs" / f"{n}_head_stub.json", spec(f"{n}_head_stub", prm, feats, "ASTM A36 Steel"))
    st = study(f"{n}_head_plate", f"{n}_head_stub",
               f"Reproduction of open-screw-jack case F12 for design {k}: bending stress in the head plate where it sits on " + ("the end of the screw." if kind == "plate" else "the top of its wrench nut."),
               {"bearing": {"fixtures": [{"type": "fixed", "on": "bottom", "note": "lower end of the stub (screw, or the nut for a loose head) fixed"}],
                            "loads": [{"type": "force", "on": "pad_top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf spread over the 0.5 mm bearing pad"}]}},
               [{"id": "static", "type": "static", "load_case": "bearing"}],
               {"bottom": {"normal": "-z", "at": "zmin"}, "pad_top": {"feature": "pad", "normal": "+z"} if j.lugs else {"feature": "pad", "normal": "+z", "at": "zmax"}, "head_under": {"feature": "head", "normal": "-z"}},
               {"under": {"region": "head_under", "stat": "max", "keep_out_mm": 3}, "top": {"region": "pad_top", "stat": "max", "keep_out_mm": 3}},
               [{"study": "static", "quantity": "von_mises_mpa", "at": w, "value": round(float(hp.loc[k, c]) * PSI, 2), "tol_pct": 15,
                 "closed_form": f"CalculiX C3D10, elastic, 1,000 lbf: largest von Mises on the {d}, nodes within 3 mm of the face's edges left out "
                                f"(results/tables/fea_head_plate.csv, case f12, plate mesh {hp.loc[k, 'plate_h_in']:g} in). "
                                f"Hand strip value for scale: {float(hp.loc[k, 'strip_psi_per_kip']) * PSI:.1f} MPa (an average across the plate's width)"}
                for w, c, d in (("under", "under_keepout_psi_per_kip", "plate's underside"), ("top", "top_keepout_psi_per_kip", "pad's top"))],
               min(5.0, round(ht * 25.4 / 2.4, 1)))
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])

# F6: base plate round a recessed nut
rec = pd.read_csv(TAB / "fea_recess_base.csv").set_index("variant") if (TAB / "fea_recess_base.csv").exists() else pd.DataFrame()
rko_all = pd.read_csv(TAB / "fea_recess_base_keepout.csv").set_index("variant")           # case f6c, two meshes per design
rko = rko_all.groupby(level=0).last()
for k in rec.index:
    j = dz.BY_KEY[k]; n = nm(k)
    st = study(f"{n}_base_plate", f"{n}_base",
               f"Reproduction of open-screw-jack case F6 for design {k}: stress in the base plate round the recessed jacking nut when the pad pushes up on the plate.",
               {"pad": {"fixtures": [{"type": "fixed", "on": "bore", "note": "nut held along its bore (the screw)"}],
                        "loads": [{"type": "force", "on": "under", "n": round(1000 * LBF, 1), "dir": [0, 0, 1], "note": "1,000 lbf spread over the underside of the plate"}]}},
               [{"id": "static", "type": "static", "load_case": "pad"}],
               {"bore": {"type": "cylinder", "d": "bore"}, "under": {"feature": "plate", "normal": "-z"}, "top": {"feature": "plate", "normal": "+z"}},
               {"plate": {"region": "top", "stat": "max", "keep_out_mm": 3}},
               [{"study": "static", "quantity": "von_mises_mpa", "at": "plate", "value": float(rko.loc[k, "top_max_keepout_mpa"]), "tol_pct": 15,
                 "closed_form": f"CalculiX largest von Mises on the plate's top face per kip, hex nut as in the part, nodes within 3 mm of the face's edges (plate edges, nut weld line) left out, finest mesh "
                                f"(results/tables/fea_recess_base_keepout.csv, case f6c; two meshes: {rko_all.loc[k, 'top_max_keepout_mpa'].tolist()} MPa). "
                                f"For scale: 99.5th percentile over all plate nodes {rec.loc[k, 'plate_vm_psi_per_kip'] * PSI:.1f} MPa (f6), strip-cantilever hand value "
                                f"{rec.loc[k, 'strip_cantilever_psi_per_kip']} psi per kip."}], 3)
    dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
    # F6e: plastic collapse of the base plate (same part, its own study so the elastic results stay)
    rc_all = pd.read_csv(TAB / "fea_recess_base_collapse.csv") if (TAB / "fea_recess_base_collapse.csv").exists() else pd.DataFrame()
    rcx = rc_all[(rc_all.variant == k) & rc_all.collapse_lb.notna()].sort_values("mesh_factor") if len(rc_all) else rc_all
    if len(rcx):
        r = rcx.iloc[-1]
        sim = json.loads((WS / "specs" / f"{n}_base.json").read_text()); sim["name"] = f"{n}_base_sim"      # a copy to load, so the published base stays as built
        dump(WS / "specs" / f"{n}_base_sim.json", sim)
        st = study(f"{n}_base_collapse", f"{n}_base_sim",
                   f"Reproduction of open-screw-jack case F6e for design {k}: plastic collapse of the base plate round the recessed nut when the pad pushes up on the plate.",
                   {"pad": {"fixtures": [{"type": "fixed", "on": "bore", "note": "nut held along its bore (the screw)"}],
                            "loads": [{"type": "force", "on": "under", "n": round(1000 * LBF, 1), "dir": [0, 0, 1], "note": "1,000 lbf on the plate's underside, scaled by the load factor"}]}},
                   [{"id": "collapse", "type": "nonlinear", "load_case": "pad", "load_steps": 100, "max_factor": round(1.8 * r.collapse_lb / 1000), "limit_ratio": 3,
                     "probe": "corner", "plasticity_tol": 0.05}],
                   {"bore": {"type": "cylinder", "d": "bore"}, "under": {"feature": "plate", "normal": "-z"}, "top": {"feature": "plate", "normal": "+z"}},
                   {"corner": {"region": "top", "stat": "max"}},
                   [{"study": "collapse", "quantity": "limit_load_n", "at": "corner", "value": round(float(r.collapse_lb) * LBF, 0), "tol_pct": 10,
                     "closed_form": f"CalculiX C3D10, plate and nut elastic-plastic A36 (one body), a top corner's deflection 3 times the elastic line: "
                                    f"{r.collapse_lb:,.0f} lbf at mesh factor {r.mesh_factor:g} (results/tables/fea_recess_base_collapse.csv, case f6e; all meshes: "
                                    f"{rcx.collapse_lb.astype(int).tolist()} lbf). First local yield by the elastic run: 36 ksi over the keep-out stress, "
                                    f"about {36e3 / (float(rko.loc[k, 'top_max_keepout_mpa']) / PSI) * 1000:,.0f} lbf"}], 3)
        dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])

# %% tools: one swing guide of the toe-jack carriage pushed sideways (case f23)
gf = pd.read_csv(TAB / "fea_toe_guides_faces.csv") if (TAB / "fea_toe_guides_faces.csv").exists() else pd.DataFrame()
if len(gf):
    from osj.tools import toe
    gf = gf[(gf.push_at == "center") & (gf.fillet_in == 0.25)].sort_values("mesh_h_in"); coarser = gf.groupby(["build", "angle"]).back_face_keepout_psi_per_kip.apply(lambda v: float(v.iloc[1]) if len(v) > 1 else float("nan"))
    gf = gf.groupby(["build", "angle"]).head(1)
    for _, g in gf.iterrows():
        c = toe.BUILDS[g.build]; leg, _, tg = (float(v) for v in g.angle.split(" x ")); tb, tf = c.base[0], c.front[0]; hg = float(g.guide_height_in)
        old2 = leg == 2.0                                                # the 2 in angles of the first guide design keep their names and the 5 x 2-1/2 in wing they were run on
        n = f"osj_{g.build.lower()}_guide_{round(tg * 1000):d}" if old2 else f"osj_{g.build.lower()}_guide_l{leg:g}_{round(tg * 1000):d}"
        wl_, ww_ = (5.0, 2.5) if old2 else toe.WING; wd = max(ww_, leg + 0.5)
        prm = {"leg": mm(leg), "tg": mm(tg), "hg": mm(hg), "tb": mm(tb), "wing_l": mm(wl_), "wing_w": mm(wd), "clear": mm(toe.GUIDE_CLEAR),
               "rf": mm(0.25), "apron_t": mm(tf), "lap": mm(toe.GUIDE_LAP), "pad_h": mm(0.03)}
        feats = [{"id": "wing", "op": "extrude", "profile": {"rect": {"w": "wing_l", "h": "wing_w", "cx": 0, "cy": "wing_w/2 - clear"}}, "depth": "tb"},
                 {"id": "angle", "op": "extrude", "plane": {"z": "tb"}, "depth": "hg",
                  "profile": {"polygon": [["-leg/2", 0], ["leg/2", 0], ["leg/2", "tg"], ["-leg/2 + tg", "tg"], ["-leg/2 + tg", "leg"], ["-leg/2", "leg"]]}},
                 {"id": "heel", "op": "fillet", "radius": "rf", "edges": {"type": "line", "parallel": "Z", "near": [mm(-leg / 2 + tg), mm(tg), mm(tb + hg / 2)], "count": 1}},
                 {"id": "pad", "op": "extrude", "plane": {"normal": "y", "offset": 0}, "dir": "+n", "depth": "pad_h",
                  "profile": {"rect": {"w": "apron_t", "h": "lap", "cx": 0, "cy": "tb + hg - lap/2"}}}]
        dump(WS / "specs" / f"{n}.json", spec(n, prm, feats, "ASTM A36 Steel"))
        st = study(f"{n}_push", n,
                   f"Reproduction of open-screw-jack case F23 for toe-jack carriage {g.build}: one swing guide ({g.angle} angle standing on its wing) pushed sideways by the apron's edge at full lift.",
                   {"push": {"fixtures": [{"type": "fixed", "on": "root", "note": "the wing's edge that is welded to the base plate, fixed"}],
                             "loads": [{"type": "force", "on": "pad_face", "n": round(1000 * LBF, 1), "dir": [0, 1, 0], "note": "1,000 lbf from the apron's edge, on the top 1 in of the leg, the apron's thickness wide"}]}},
                   [{"id": "static", "type": "static", "load_case": "push"}],
                   {"root": {"feature": "wing", "normal": "-y"}, "pad_face": {"feature": "pad", "normal": "-y"}, "top": {"normal": "+z", "at": "zmax"},
                    "leg_back": {"feature": "angle", "normal": "+y", "contains": [mm(leg / 4), mm(tg), mm(tb + hg / 2)]}},
                   {"top": {"region": "top", "stat": "max"}, "back": {"region": "leg_back", "stat": "max", "keep_out_mm": 3}},
                   [{"study": "static", "quantity": "disp_mm", "at": "top", "value": round(float(g.top_move_in_per_kip) * IN, 4), "tol_pct": 10,
                     "closed_form": f"CalculiX C3D10, elastic, 1,000 lbf: largest movement of the guide's top face (results/tables/fea_toe_guides_faces.csv, case f23, mesh {g.mesh_h_in:g} in, {int(g.nodes):,} nodes)"},
                    {"study": "static", "quantity": "von_mises_mpa", "at": "back", "value": round(float(g.back_face_keepout_psi_per_kip) * PSI, 1), "tol_pct": 15,
                     "closed_form": f"CalculiX, same run: largest von Mises on the outer face of the pushed leg, nodes within 3 mm of the face's edges left out"
                                    + (f" ({coarser[(g.build, g.angle)] * PSI:.1f} MPa at the next coarser mesh). " if coarser[(g.build, g.angle)] == coarser[(g.build, g.angle)] else ". ") +
                                    f"Hand value for scale: 1,000 lbf x {hg - toe.GUIDE_LAP / 2:g} in over the angle's section modulus = {1000 * (hg - toe.GUIDE_LAP / 2) / toe.angle_S(leg, tg) * PSI:.0f} MPa at the foot"}],
                   round(tg * 25.4 / 2.5, 1))
        dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])

# %% tools: the toe-jack carriage, fused, with its base and mast (case f20, carriage model with OSJ_F20_RELIEF)
cf = pd.read_csv(TAB / "fea_toe_carriage_faces.csv") if (TAB / "fea_toe_carriage_faces.csv").exists() else pd.DataFrame()
tools_manifest = []
if len(cf):
    from osj.tools import toe
    ring = lambda d_out, d_in, cx: [{"circle": {"d": d_out, "cx": cx, "cy": 0}}, {"circle": {"d": d_in, "cx": cx, "cy": 0}}]
    for bk in ("TJ4", "TJ12"):
        rows_ = cf[cf.build.str.startswith(bk + " ") & cf.build.str.endswith(" fixed")].sort_values("mesh_h_in")
        if not len(rows_):
            continue
        g = rows_.iloc[0]; g2 = rows_.iloc[1] if len(rows_) > 1 else None
        rel = float(str(g.build).split("bore relief ")[1].split()[0])
        c = toe.BUILDS[bk]; sl, mp = c.sleeve_pipe, c.mast_pipe; ta, ha = c.arm; tf, wf = c.front; tb, wb = c.base
        zs = c.z_seat + toe.SEAT_T + ha - c.sleeve_len; zt = c.toe_low - tb; za = c.z_seat + toe.SEAT_T; SE = toe.SLEEVE_END
        cl_, ct_ = c.collar
        n = f"osj_{bk.lower()}_carriage"; nb = f"osj_{bk.lower()}_base"
        prm = {"x_mast": mm(c.x_mast), "sl_od": mm(sl.OD), "sl_id": mm(sl.ID), "relief": mm(rel), "z_sleeve": mm(zs), "sleeve_l": mm(c.sleeve_len), "band": mm(SE),
               "collar_l": mm(cl_), "collar_t": mm(ct_), "arm_t": mm(ta), "arm_h": mm(ha), "arm_l": mm(c.arm_len), "let_in": mm(0.08), "z_seat": mm(c.z_seat), "seat_t": mm(toe.SEAT_T),
               "seat_l": mm(3.2), "x_apron": mm(c.x_apron), "front_t": mm(tf), "front_w": mm(wf), "apron_l": mm(c.apron_len), "z_toe": mm(zt), "toe_l": mm(c.toe_len),
               "lip": mm(c.lip), "pad_t": mm(0.03), "edge": mm(0.05)}
        feats = [
            {"id": "band_low", "op": "extrude", "plane": {"z": "z_sleeve"}, "depth": "band", "profile": ring("sl_od", "sl_id", "x_mast")},
            {"id": "sleeve_mid", "op": "extrude", "plane": {"z": "z_sleeve + band"}, "depth": "sleeve_l - 2*band", "profile": ring("sl_od", "sl_id + 2*relief", "x_mast")},
            {"id": "band_high", "op": "extrude", "plane": {"z": "z_sleeve + sleeve_l - band"}, "depth": "band", "profile": ring("sl_od", "sl_id", "x_mast")},
            {"id": "collar_low", "op": "extrude", "plane": {"z": "z_sleeve"}, "depth": "collar_l", "profile": ring("sl_od + 2*collar_t", "sl_od", "x_mast")},
            {"id": "collar_high", "op": "extrude", "plane": {"z": "z_sleeve + sleeve_l - collar_l"}, "depth": "collar_l", "profile": ring("sl_od + 2*collar_t", "sl_od", "x_mast")},
            {"id": "arms", "op": "extrude", "plane": {"z": "z_seat + seat_t"}, "depth": "arm_h",
             "profile": [{"rect": {"w": "arm_l", "h": "arm_t", "cx": "x_mast - sl_od/2 + arm_l/2", "cy": "sl_od/2 - let_in + arm_t/2"}},
                         {"rect": {"w": "arm_l", "h": "arm_t", "cx": "x_mast - sl_od/2 + arm_l/2", "cy": "-(sl_od/2 - let_in + arm_t/2)"}}]},
            {"id": "seat", "op": "extrude", "plane": {"z": "z_seat"}, "depth": "seat_t", "profile": {"rect": {"w": "seat_l", "h": "2*(sl_od/2 - let_in + arm_t)", "cx": 0, "cy": 0}}},
            {"id": "apron", "op": "extrude", "plane": {"z": "z_toe + front_t"}, "depth": "apron_l", "profile": {"rect": {"w": "front_t", "h": "front_w", "cx": "x_apron + front_t/2", "cy": 0}}},
            {"id": "toe", "op": "extrude", "plane": {"z": "z_toe"}, "depth": "front_t", "profile": {"rect": {"w": "toe_l", "h": "front_w", "cx": "x_apron + toe_l/2", "cy": 0}}},
            {"id": "footprint", "op": "extrude", "plane": {"z": "z_toe + front_t"}, "depth": "pad_t",
             "profile": {"rect": {"w": "lip - 2*edge", "h": "front_w - 2*edge", "cx": "x_apron + front_t + lip/2", "cy": 0}}}]
        dump(WS / "specs" / f"{n}.json", spec(n, prm, feats, "ASTM A36 Steel"))
        z0 = c.doubler
        prb = {"x_base0": mm(c.x_base0), "base_l": mm(c.base_len), "base_t": mm(tb), "base_w": mm(wb), "dbl_t": mm(z0), "dbl_l": mm(c.doubler_len), "x_mast": mm(c.x_mast),
               "mast_od": mm(mp.OD), "mast_id": mm(mp.ID), "mast_l": mm(c.mast_len)}
        bfeats = [{"id": "base", "op": "extrude", "plane": {"z": "-base_t"}, "depth": "base_t", "profile": {"rect": {"w": "base_l", "h": "base_w", "cx": "x_base0 + base_l/2", "cy": 0}}},
                  {"id": "doubler", "op": "extrude", "plane": {"z": 0}, "depth": "dbl_t", "profile": {"rect": {"w": "dbl_l", "h": "base_w", "cx": "x_base0 + dbl_l/2", "cy": 0}}},
                  {"id": "mast", "op": "extrude", "plane": {"z": "dbl_t"}, "depth": "mast_l", "profile": ring("mast_od", "mast_id", "x_mast")}]
        dump(WS / "specs" / f"{nb}.json", spec(nb, prb, bfeats, "ASTM A36 Steel"))
        asm = {"name": f"{n}_asm", "kind": "assembly", "units": "mm", "base_plane": "top", "document_units": "IPS",
               "_note": f"open-screw-jack tool {bk}: toe-jack carriage on its base and mast. Generated by analysis/14_solidworks_handoff.py; dimensions from osj/tools/toe.py. The bottle jack and the swing guides are not in it.",
               "params": {"LIFT": 0}, "components": [{"id": "base", "part": nb, "fixed": True, "color": "#8A8F96"},
                                                     {"id": "carriage", "part": n, "ref": "base", "at": [0, 0, "LIFT"], "color": "#D9783C"}],
               "configurations": {"Down": {"LIFT": 0}, "Up": {"LIFT": mm(c.stroke)}}, "explode": [{"components": ["carriage"], "move": [0, 0, 150]}]}
        dump(WS / "specs" / f"{n}_asm.asm.json", asm)
        tools_manifest.append(dict(tool=bk, assembly=f"{n}_asm", parts=[nb, n]))
        regions = {"bands": {"type": "cylinder", "d": mm(sl.ID)}, "seat_under": {"normal": "-z", "plane": {"z": "z_seat"}},
                   "footprint_top": {"normal": "+z", "plane": {"z": "z_toe + front_t + pad_t"}},
                   "apron_front": {"normal": "+x", "plane": {"x": "x_apron + front_t"}}, "toe_under": {"normal": "-z", "plane": {"z": "z_toe"}},
                   "toe_end": {"normal": "+x", "plane": {"x": "x_apron + toe_l"}}}
        probes = {"toe_end": {"region": "toe_end", "stat": "max"}, "toe_under": {"region": "toe_under", "stat": "max", "keep_out_mm": 3},
                  "apron_front": {"region": "apron_front", "stat": "max", "keep_out_mm": 10}}
        src = f"CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF={rel:g} and OSJ_F20_FIXALL=1, mesh {g.mesh_h_in:g} in, {int(g.nodes):,} nodes"
        prev = lambda col: (f"; {float(g2[col]) * PSI:.2f} MPa at {g2.mesh_h_in:g} in" if g2 is not None else "")
        exp = [{"study": "static", "quantity": "disp_mm", "at": "toe_end", "value": round(float(g["toe end face move in per kip"]) * IN, 4), "tol_pct": 10,
                "closed_form": src + "): largest movement of the toe plate's end face"}]
        for pr_, col, what in (("toe_under", "toe underside max psi per kip, 3 mm keep-out", "largest von Mises on the toe plate's underside, nodes within 3 mm of its edges left out"),
                               ("apron_front", "apron front face max psi per kip, 10 mm keep-out", "largest von Mises on the apron's front face, nodes within 10 mm of its edges left out (the corner with the toe plate is a re-entrant corner)")):
            exp.append({"study": "static", "quantity": "von_mises_mpa", "at": pr_, "value": round(float(g[col]) * PSI, 2), "tol_pct": 15,
                        "closed_form": src + f"): {what}" + prev(col) + ")"})
        st = study(f"{n}_static_fixed", n,
                   f"Reproduction of open-screw-jack case F20 (carriage model, fixed-support variant) for toe-jack carriage {bk}: the welded carriage as one solid, 1,000 lbf down on the toe's lip, "
                   f"the sleeve's bore fixed over {SE:g} in at each end and the seat plate's underside fixed. Do the toe's movement and the toe and apron stresses match?",
                   {"toe_load": {"fixtures": [{"type": "fixed", "on": "bands", "note": "the sleeve's two end bands, where it bears on the mast, fixed (the published model holds them sideways only; the runner applies fixed supports only)"},
                                              {"type": "fixed", "on": "seat_under", "note": "the seat plate's underside, where the ram bears, fixed (published model: held vertically only)"}],
                                 "loads": [{"type": "force", "on": "footprint_top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf from the beam on the toe's lip, on the footprint pad"}]}},
                   [{"id": "static", "type": "static", "load_case": "toe_load"}], regions, probes, exp, 7.6)
        dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])
        # the same study held as the carriage is rated (bands sideways only, seat vertically only): written once its reference rows exist
        # (case f20 with OSJ_F20_RELIEF and no OSJ_F20_FIXALL). It needs a runner that applies `displacement` supports (KIT_GAPS.md, G15).
        rr_ = cf[cf.build.astype(str).str.startswith(bk + " ") & cf.build.astype(str).str.contains("bore relief") & ~cf.build.astype(str).str.contains("fixed")].sort_values("mesh_h_in")
        if len(rr_):
            g, g2 = rr_.iloc[0], (rr_.iloc[1] if len(rr_) > 1 else None)
            src = f"CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF={rel:g}, mesh {g.mesh_h_in:g} in, {int(g.nodes):,} nodes"
            exp = [{"study": "static", "quantity": "disp_mm", "at": "toe_end", "value": round(float(g["toe end face move in per kip"]) * IN, 4), "tol_pct": 10,
                    "closed_form": src + "): largest movement of the toe plate's end face"}]
            for pr_, col, what in (("toe_under", "toe underside max psi per kip, 3 mm keep-out", "largest von Mises on the toe plate's underside, nodes within 3 mm of its edges left out"),
                                   ("apron_front", "apron front face max psi per kip, 10 mm keep-out", "largest von Mises on the apron's front face, nodes within 10 mm of its edges left out")):
                exp.append({"study": "static", "quantity": "von_mises_mpa", "at": pr_, "value": round(float(g[col]) * PSI, 2), "tol_pct": 15,
                            "closed_form": src + f"): {what}" + prev(col) + ")"})
            st = study(f"{n}_static", n,
                       f"Reproduction of open-screw-jack case F20 (carriage model, supports as rated) for toe-jack carriage {bk}: the welded carriage as one solid, 1,000 lbf down on the toe's lip, "
                       f"the sleeve's bore held sideways over {SE:g} in at each end and the seat plate's underside held vertically. Do the toe's movement and the toe and apron stresses match?",
                       {"toe_load": {"fixtures": [{"type": "displacement", "on": "bands", "dof": {"ux": 0, "uy": 0}, "note": "the sleeve's two end bands, where it bears on the mast: held sideways, free along the mast"},
                                                  {"type": "displacement", "on": "seat_under", "dof": {"uz": 0}, "note": "the seat plate's underside, where the ram bears: held vertically only"}],
                                     "loads": [{"type": "force", "on": "footprint_top", "n": round(1000 * LBF, 1), "dir": [0, 0, -1], "note": "1,000 lbf from the beam on the toe's lip, on the footprint pad"}]}},
                       [{"id": "static", "type": "static", "load_case": "toe_load"}], regions, probes, exp, 7.6)
            dump(WS / "sim" / st["name"] / "study.json", st); studies.append(st["name"])

# %% everything about every design, in inches and pounds
def clean(o):
    if dataclasses.is_dataclass(o):
        return {f.name: clean(getattr(o, f.name)) for f in dataclasses.fields(o)}
    if isinstance(o, dict):
        return {str(a): clean(b) for a, b in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(x) for x in o]
    if isinstance(o, (np.floating, np.integer)):
        return float(o)
    return o


lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
out = {"units": {"length": "in", "force": "lbf", "stress": "psi"}, "generated_by": "analysis/14_solidworks_handoff.py", "designs": {}}
for j in dz.VARIANTS + dz.TALL_VARIANTS:
    k = j.key
    ev = dz.evaluate(j, dz.design_site(j, base_on_wood=(k != "D4"), wet=(k == "TC")))
    d = dict(parameters=clean(j), height_in=round(j.height, 3), weight_lb=round(cl.weight(j), 2), cut_list=clean(cl.cutlist(j)),
             welds=[dict(joint=a, fillet_leg_in=round(b, 4), length_in=round(c, 2)) for a, b, c in cl.welds(j)],
             limit_states=[dict(mode=r["mode"], expected_onset_lb=round(r["nominal"]), safety_factor=r["omega"], allowable_lb=round(r["allowable"]), kind=r["kind"]) for r in ev])
    if k in lean.index:
        d["free_standing_allowable_lb"] = {c: float(lean.loc[k, c]) for c in lean.columns if "deg" in c}
    if k in dz.TALL_KEYS:
        d["braced_allowable_lb_by_height_ft"] = {str(h): round(tall.braced(dz.tall_jack(k, h), wet=(k == "TC"))[0]) for h in (7, 8, 9)}
    out["designs"][k] = d
dump(OUT / "designs.json", out)
dump(OUT / "manifest.json", dict(assemblies=manifest, studies=studies, tools=tools_manifest))
print("studies:", studies)
