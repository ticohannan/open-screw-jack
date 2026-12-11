# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Shop drawings made straight from the model: a dimensioned half-section with weld call-outs,
plate details with hole positions, and a four-view render.  Dimensions in inches."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from fractions import Fraction
from . import cad
from .cutlist import welds, nut_kind
from .data import Pipe

INK, MUTED, PAPER = "#0b0b0b", "#6b6a65", "#ffffff"
FILL = dict(plate="#c9ccd1", pipe="#9aa0a8", screw="#7fb0e6", nut="#f0a47f", wood="#e6cfa0", pin="#e58a8a", ctx="#f1e6cf", weld="#c0504d")


def frac(x):
    """1.375 -> 1-3/8 ; values off the 1/16 grid are shown with 3 decimals."""
    f = Fraction(x).limit_denominator(16)
    if abs(float(f) - x) > 0.004:
        return f"{x:.3f}"
    w, r = divmod(f, 1)
    if r == 0:
        return f"{int(w)}"
    return f"{int(w)}-{r}" if w else f"{r}"


def _wall(j, name):
    """Wall thickness of hollow parts (None = solid in section)."""
    if name == "body_pipe":
        return j.body.t_nom
    if name == "inner_pipe":
        return j.tele["inner"].t_nom
    if name == "guide_sleeve":
        gp = j.guide_pipe or Pipe("1-1/4", 80)
        return gp.t_nom
    if name == "head_cup":
        return 0.145
    if name in ("post_socket", "top_cap_straps"):
        return 0.25
    return None


def _vdim(ax, x, z0, z1, text, side=1):
    ax.annotate("", xy=(x, z0), xytext=(x, z1), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=0.7, shrinkA=0, shrinkB=0))
    ax.text(x + side * 0.15, (z0 + z1) / 2, text, rotation=90, va="center", ha="left" if side > 0 else "right", fontsize=7.5, color=INK)


def _hdim(ax, x0, x1, z, text, above=True):
    ax.annotate("", xy=(x0, z), xytext=(x1, z), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=0.7, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, z + (0.12 if above else -0.12), text, va="bottom" if above else "top", ha="center", fontsize=7.5, color=INK)


def _draw_parts(ax, j, ps, zlo, zhi, half_section=True):
    for p in ps:
        bb = p["shape"].BoundingBox()
        if bb.zmax < zlo - 1e-6 or bb.zmin > zhi + 1e-6:
            continue
        z0, z1 = max(bb.zmin, zlo), min(bb.zmax, zhi)
        col = FILL[p["kind"]]
        t = _wall(j, p["name"])
        hatch = "////" if p["kind"] in ("plate", "pipe") else (".." if p["kind"] == "wood" else None)
        if t and half_section:
            for x0 in (bb.xmin, bb.xmax - t):
                ax.add_patch(Rectangle((x0, z0), t, z1 - z0, fc=col, ec=INK, lw=0.7, hatch=hatch))
        else:
            ax.add_patch(Rectangle((bb.xmin, z0), bb.xmax - bb.xmin, z1 - z0, fc=col, ec=INK, lw=0.7,
                                   hatch=hatch if p["kind"] != "pipe" else None, alpha=1.0))
            if p["name"] in ("cap_plate", "guide_plate") or (j.recess and p["name"] == "head_plate"):        # show the hole
                h = (j.screw.D + j.hole_clear) / 2
                ax.add_patch(Rectangle((-h, z0), 2 * h, z1 - z0, fc=PAPER, ec=INK, lw=0.5))


def thread_callout(th, internal=False):
    """Thread call-out as on a drawing: '1-8 UNC-2A', '1-1/4-5 ACME-2G'."""
    size = frac(th.D).replace(" ", "-")
    if th.form == "UN":
        return f"{size}-{th.tpi:g} UNC-{'2B' if internal else '2A'}"
    if th.form == "ACME":
        return f"{size}-{th.tpi:g} ACME-2G"
    return f"{size}-{th.tpi:g} {th.form}"


def section(j, path, title=None):
    """Dimensioned section elevation with weld call-outs.  Tall jacks are drawn as a foot and a head detail."""
    ps = cad.parts(j, context=False)
    # redraw order: hollow parts first, then solids on top so the screw shows inside the pipe
    order = dict(pipe=0, plate=1, wood=1, nut=2, screw=3, pin=4)
    ps = sorted(ps, key=lambda p: order.get(p["kind"], 1))
    H = max(p["shape"].BoundingBox().zmax for p in ps)
    W = max(p["shape"].BoundingBox().xmax for p in ps)
    Z0 = min(0.0, min(p["shape"].BoundingBox().zmin for p in ps))
    tall = H > 45
    spans = [(0.0, 22.0), (H - 22.0, H)] if tall else [(Z0, H)]
    fig, axs = plt.subplots(1, len(spans), figsize=(5.2 * len(spans) + 2.2, 8.4), squeeze=False)
    for ax, (zlo, zhi), lab in zip(axs[0], spans, ("foot", "head") if tall else ("",)):
        _draw_parts(ax, j, ps, zlo, zhi)
        ax.plot([0, 0], [zlo - 0.6, zhi + 0.6], color=MUTED, lw=0.6, ls=(0, (8, 2, 1, 2)))
        # vertical dimensions on the left: each steel part's height
        xl = -W - 1.0
        seen = set()
        for p in ps:
            bb = p["shape"].BoundingBox()
            if (p["kind"] in ("nut", "pin") and not j.recess) or p["name"] in ("jacking_nut_2", "guide_sleeve", "guide_plate", "stop_nut", "head_cup", "saddle_lug_b"):
                continue
            if bb.zmax < zlo or bb.zmin > zhi:
                continue
            key = (round(bb.zmin, 2), round(bb.zmax, 2))
            if key in seen or bb.zmax - bb.zmin < 0.2:
                continue
            seen.add(key)
            if p["kind"] == "screw":
                continue
            z0, z1 = max(bb.zmin, zlo), min(bb.zmax, zhi)
            full = bb.zmax - bb.zmin
            _vdim(ax, xl if p["kind"] != "plate" else xl + 0.9, z0, z1, frac(full) + ("" if (z1 - z0) > full - 0.01 else " (cut off here)"), side=-1)
        # screw exposure and overall height on the right
        nut = next((p for p in ps if p["name"] == "jacking_nut"), None)
        xr = W + 1.0
        if nut is not None and not tall and j.body:
            ztop_nut = max(p["shape"].BoundingBox().zmax for p in ps if p["name"].startswith("jacking_nut"))
            zhead = min(p["shape"].BoundingBox().zmin for p in ps if p["name"] in ("head_plate", "head_nut", "head_nut_loose", "head_cup")) if j.top[0] != "nut" else H - j.nut_h
            if zhead - ztop_nut > 0.3:
                _vdim(ax, xr, ztop_nut, zhead, f"{frac(zhead - ztop_nut)} screw exposed, max", side=1)
        if j.recess:
            _vdim(ax, xr + 2.6, 0, j.collapsed, f"{frac(j.collapsed)} screw down", side=1)
            _vdim(ax, xr + 3.6, 0, H, f"{frac(H)} at full travel ({frac(j.travel)} lift)", side=1)
            _vdim(ax, xr + 2.6, Z0, 0, f"{frac(-Z0)} below", side=1)
        elif not tall:
            _vdim(ax, xr + 1.2, 0, H, f"{H:.1f} overall at full extension", side=1)
        # widths
        for nm, above in (("base_plate", False), ("head_plate", True), ("top_cap_plate", True), ("cap_plate", None)):
            p = next((q for q in ps if q["name"] == nm), None)
            if p is None:
                continue
            bb = p["shape"].BoundingBox()
            if bb.zmax < zlo or bb.zmin > zhi:
                continue
            if above is None:
                ax.text(bb.xmax + 0.15, (bb.zmin + bb.zmax) / 2, f"cap {frac(bb.xmax - bb.xmin)} sq", fontsize=7, va="center", color=INK)
            else:
                _hdim(ax, bb.xmin, bb.xmax, bb.zmin - 0.45 if not above else bb.zmax + 0.45, frac(bb.xmax - bb.xmin), above=above)
        # weld call-outs
        spots = []
        if j.body:
            spots.append(("body pipe to base plate", j.body.OD / 2, j.base[1]))
            capon = j.tele["inner"] if j.tele else j.body
            zc = next(p["shape"].BoundingBox().zmin for p in ps if p["name"] == "cap_plate")
            spots.append(("cap plate to pipe", capon.OD / 2, zc))
            if j.guide_len and not j.guide_plate:
                gp = j.guide_pipe or Pipe("1-1/4", 80)
                spots.append(("guide sleeve", gp.OD / 2, zc))
            if j.guide_plate:
                spots.append(("guide plate", j.guide_plate[0] / 2, zc - j.guide_len + j.guide_plate[1]))
        elif j.recess:
            spots.append(("jacking nut to base plate", j.af / 2, j.base[1]))
            spots.append(("jacking nut to base plate", j.af / 2, 0.0))
        else:
            spots.append(("screw to base plate", j.screw.D / 2, j.base[1]))
        zh = next((p["shape"].BoundingBox().zmin for p in ps if p["name"] == "head_plate"), None)
        if j.key == "D4":
            spots = []
        if j.loose_head and zh is not None:
            spots.append(("wrench nut to the screw" if j.recess else "head nut to the screw", j.screw.D / 2, zh - (j.wrench_h if j.recess else j.head_nut)))
            spots.append(("head collar", (j.head_af or j.af) / 1.6, zh))
        elif not j.post and j.top[0] != "nut" and zh is not None:
            spots.append(("head plate to the screw" if j.top[0] != "swivel" else "cup", j.screw.D / 2 if j.top[0] != "swivel" else 0.95, zh))
        wl = welds(j)
        k = 0
        for nm, x, z in spots:
            if z < zlo or z > zhi:
                continue
            w = next((a for a in wl if nm.split(" to ")[0].split()[0] in a[0]), None)
            leg = (str(Fraction(round(w[1] * 32), 32)) if w else "3/16")
            ax.annotate(f"{leg} fillet\nall round", xy=(x, z), xytext=(W + 0.7, z + (0.9 if k % 2 == 0 else -1.3)), fontsize=6.8, color="#a11",
                        arrowprops=dict(arrowstyle="-|>", color="#a11", lw=0.6), va="center")
            k += 1
        ax.set_xlim(-W - 2.4, W + (5.6 if j.recess else 4.2)); ax.set_ylim(zlo - 1.4, zhi + 1.4)
        ax.set_aspect("equal"); ax.axis("off")
        if lab:
            ax.set_title(f"{lab} detail" + (f" (post or pipe continues; overall {H / 12:.0f} ft)" if lab == "foot" else ""), fontsize=9, loc="left")
    thr = f"Threads: screw {thread_callout(j.screw)}, nut {thread_callout(j.screw, internal=True)}." if j.screw else ""
    fig.suptitle(title or f"{j.key}: section, inches. Welds E7018 stick or E71T-11 flux core. {thr}", fontsize=10, x=0.02, ha="left")
    fig.savefig(path, dpi=140, bbox_inches="tight", facecolor=PAPER)
    plt.close(fig)


def plate_specs(j):
    """Flat parts with their holes: list of dict(name, w, l, t, holes=[(x, y, d)], note).  x across, y along; origin at the center."""
    out = []
    lag = j.lag or {}
    hole = j.screw.D + j.hole_clear
    if j.key == "D4":
        return out
    bb, bt = j.base
    e = bb / 2 - lag.get("base_edge", 0.75)
    if j.recess:
        from .designs import plate_hole_d
        out.append(dict(name="base plate", w=bb, l=bb, t=bt, holes=[(0, 0, plate_hole_d(j))],
                        note="hole saw, annular cutter, or torch and grind;\nthe nut is welded in it, standing 1/4 above the top face"))
    else:
        out.append(dict(name="base plate", w=bb, l=bb, t=bt, holes=[(sx * e, sy * e, 0.4375) for sx in (1, -1) for sy in (1, -1)] if lag.get("base_n") else [],
                        note="pipe or screw welded on the center"))
    if j.body:
        cb, ct = j.cap
        out.append(dict(name="cap plate", w=cb, l=cb, t=ct, holes=[(0, 0, hole)], note="drill, do not torch, the center hole"))
        if j.guide_plate:
            gs, gt = j.guide_plate
            out.append(dict(name="guide plate", w=gs, l=gs, t=gt, holes=[(0, 0, hole)], note="clip the corners until it slides into the pipe"))
    if j.post:
        p_ = j.post
        out.append(dict(name="socket plate", w=p_["b"] + 1, l=p_["d"] + 1, t=0.375, holes=[(0, 0, j.screw.D + 0.125)], note="sits on the jacking nut; socket box welded on top"))
        out.append(dict(name="socket strap (4 off)", w=4.0, l=6.0, t=0.25, holes=[], note="weld four into a box 3-5/8 in square inside"))
        if j.lag:
            out.append(dict(name="top cap plate", w=4.0, l=8.0, t=0.375, holes=[(0, 3.25, 0.4375), (0, -3.25, 0.4375)], note="long side along the beam"))
            out.append(dict(name="top cap strap (4 off)", w=4.0, l=4.0, t=0.25, holes=[(0, 0, 0.3125)], note="weld four into a box under the cap plate"))
    elif j.top[0] != "nut":
        kind, tb, tt = j.top
        w, L = (4.0, tb) if j.key == "M1-H" else (tb, j.head_len or tb)
        holes = [(0, L / 2 - 0.75, 0.4375), (0, -(L / 2 - 0.75), 0.4375)] if (lag.get("head_n") and j.head_len) else []
        if j.recess:
            holes = []
        if j.rocker:
            from .designs import BY_KEY
            r_ = j.rocker; sw = BY_KEY[j.key[:-1]].top[1]
            out.append(dict(name="head plate", w=sw, l=r_["seat_len"], t=r_["seat_t"], holes=[], note="screw end welded on the center of the underside;\nhalf pipe welded on top along the short center line"))
            out.append(dict(name="top plate", w=w, l=L, t=tt, holes=[(0, L / 2 - 0.75, 0.4375), (0, -(L / 2 - 0.75), 0.4375)],
                            note="loose; bar welded under it along the short center line;\nlagged to the beam through the two holes"))
            return out
        out.append(dict(name="head plate", w=w, l=L, t=tt, holes=holes,
                        note="loose and solid: it sits on the wrench nut;\na pipe-slice collar tacked under it keeps it centered" if j.recess else
                        "loose and solid: it sits on the head nut;\na pipe-slice collar tacked under it keeps it centered" if j.head_nut else
                        ("screw end welded on the center" if kind != "swivel" else "cup welded on the center of the underside")))
        if j.lugs:
            lh, lt, gap = j.lugs
            out.append(dict(name="saddle lug (2 off)", w=lh, l=L, t=lt, holes=[(0, 1.0, 0.3125)], note=f"welded on edge, {frac(gap)} clear between the pair; turn one end for end, so the two lag holes are 2 in apart along the joist"))
    return out


def plates(j, path):
    specs = plate_specs(j)
    if not specs:
        return False
    n = len(specs)
    fig, axs = plt.subplots(1, n, figsize=(3.4 * n + 0.6, 4.6), squeeze=False)
    for ax, s in zip(axs[0], specs):
        w, L = s["w"], s["l"]
        ax.add_patch(Rectangle((-w / 2, -L / 2), w, L, fc="#eef0f3", ec=INK, lw=1.0))
        for x, y, d in s["holes"]:
            ax.add_patch(Circle((x, y), d / 2, fc=PAPER, ec=INK, lw=0.9))
            ax.plot([x - d * 0.8, x + d * 0.8], [y, y], color=MUTED, lw=0.5); ax.plot([x, x], [y - d * 0.8, y + d * 0.8], color=MUTED, lw=0.5)
        _hdim(ax, -w / 2, w / 2, -L / 2 - 0.45, frac(w), above=False)
        _vdim(ax, -w / 2 - 0.5, -L / 2, L / 2, frac(L), side=-1)
        hs = s["holes"]
        if hs:
            ds = sorted({d for _, _, d in hs})
            txt = "; ".join(f"{sum(1 for h in hs if h[2] == d)} x dia {frac(d)}" for d in ds)
            xs = sorted({round(abs(h[0]), 3) for h in hs if abs(h[0]) > 0.01}); ys = sorted({round(abs(h[1]), 3) for h in hs if abs(h[1]) > 0.01})
            if xs or ys:
                ed = [frac(w / 2 - xs[0])] if xs else []
                ed += [frac(L / 2 - ys[0])] if ys else []
                txt += f"\nhole centers {' and '.join(sorted(set(ed)))} from the edge"
            else:
                txt += "\non the center"
        else:
            txt = "no holes"
        ax.set_title(f"{s['name']}\n{frac(s['t'])} thick", fontsize=8.5)
        ax.text(0, -L / 2 - 1.25, txt + "\n" + s["note"], ha="center", va="top", fontsize=7, color=INK)
        m = max(w, L) / 2 + 1.3
        ax.set_xlim(-m, m); ax.set_ylim(-m - 1.6, m); ax.set_aspect("equal"); ax.axis("off")
    fig.suptitle(f"{j.key}: flat parts, inches. Break all edges. Tolerance 1/16 on lengths, 1/32 on hole positions.", fontsize=9.5, x=0.02, ha="left")
    fig.savefig(path, dpi=140, bbox_inches="tight", facecolor=PAPER)
    plt.close(fig)
    return True


def views(j, path, site=None):
    """Four shaded views: isometric, front, side, top (jack only)."""
    import numpy as np, pyvista as pv
    pv.OFF_SCREEN = True
    ps = cad.parts(j, site, context=False)
    meshes = []
    for p in ps:
        v, f = p["shape"].tessellate(0.01, 0.2)
        if f:
            meshes.append((pv.PolyData(np.array([[a.x, a.y, a.z] for a in v]), np.hstack([[3, *t] for t in f])), cad.COL[p["kind"]]))
    pl = pv.Plotter(shape=(1, 4), off_screen=True, window_size=(2000, 900), border=False)
    for i, (nm, vec, up) in enumerate((("isometric", (1.0, -1.6, 0.7), (0, 0, 1)), ("front (looking along the beam)", (0, -1, 0), (0, 0, 1)),
                                       ("side (looking across the beam)", (1, 0, 0), (0, 0, 1)), ("top", (0, 0, 1), (0, 1, 0)))):
        pl.subplot(0, i)
        for m, c in meshes:
            pl.add_mesh(m, color=c, smooth_shading=False, specular=0.2)
        pl.add_text(nm, font_size=10, color="#0b0b0b", position="upper_left")
        pl.enable_parallel_projection(); pl.view_vector(vec, viewup=up); pl.set_background("#fcfcfb"); pl.camera.zoom(1.15)
    pl.screenshot(str(path)); pl.close()
