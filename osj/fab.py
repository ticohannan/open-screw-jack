# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Fabrication sheets: one PDF per build in US Letter and in A4, made from the build's definition.

Pages: general arrangement (section with item and weld balloons, parts list, weld schedule), plates (cut and drill,
hole positions from two edges), assembly order, the screw's thread profile, and one full-size drill template per plate.
Text sits in tables and numbered balloons, never loose on the drawing, so nothing can overlap.
"""
import math, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon
from . import designs as dz, cutlist as cl, cad, drawings as dr
from .drawings import frac
from .buildsteps import build_steps

SIZES = {"letter": (8.5, 11.0), "a4": (8.2677, 11.6929)}
MARGIN = 0.5                    # in, on every side: inside the unprintable edge of common printers
INK, MUTED, WELD = "#111111", "#666666", "#b00020"
TB_H = 0.62                     # title block height, in
mm = lambda x: f"{x * 25.4:.1f}"
DRILL_NOTE = {True: "drill", False: "hole saw"}
DRILL_HELP = "Drill: center-punch, 1/8 in pilot, then step up to size. Hole saw: or an annular cutter; never a torch for a hole a screw or nut passes through."


def f32(x):
    """A length as a fraction to the nearest 1/32 in, e.g. 5/32, 1-3/8."""
    n = round(x * 32); w, r = divmod(n, 32)
    if r == 0:
        return f"{w}"
    g = math.gcd(r, 32); fr = f"{r // g}/{32 // g}"
    return f"{w}-{fr}" if w else fr


def _clean(s):
    return s.replace("**", "").replace("`", "")


class Sheet:
    """One PDF page with a border and a title block; positions are in inches from the bottom-left corner."""

    def __init__(self, pdf, size, key, title, name, n, total):
        self.W, self.H = SIZES[size]; self.pdf = pdf
        self.fig = plt.figure(figsize=(self.W, self.H))
        bg = self.fig.add_axes([0, 0, 1, 1]); bg.set_xlim(0, self.W); bg.set_ylim(0, self.H); bg.axis("off"); self.bg = bg
        m = MARGIN
        bg.add_patch(Rectangle((m, m), self.W - 2 * m, self.H - 2 * m, fill=False, ec=INK, lw=1.0))
        bg.plot([m, self.W - m], [m + TB_H] * 2, color=INK, lw=1.0)
        bg.text(m + 0.08, m + TB_H - 0.17, f"{key}   {name}", fontsize=11, weight="bold", va="center")
        bg.text(m + 0.08, m + 0.27, "\n".join(textwrap.wrap(title, 96)[:2]), fontsize=6.6, va="center", color=INK)
        bg.text(self.W - m - 0.08, m + TB_H - 0.17, f"sheet {n} of {total}   {'US Letter' if size == 'letter' else 'A4'}", fontsize=8, ha="right", va="center")
        bg.text(self.W - m - 0.08, m + 0.27, "inches unless marked; calculated, not load-tested\nopen-screw-jack, copyright Tico Hannan, BSD-3-Clause", fontsize=6.2, ha="right", va="center", color=MUTED)
        self.top = self.H - m - 0.12; self.bot = m + TB_H + 0.12; self.left = m + 0.12; self.right = self.W - m - 0.12

    def axes(self, x, y, w, h, equal=True):
        ax = self.fig.add_axes([x / self.W, y / self.H, w / self.W, h / self.H])
        if equal:
            ax.set_aspect("equal", adjustable="box")
        ax.axis("off"); return ax

    def text(self, x, y, s, **kw):
        kw.setdefault("fontsize", 8); kw.setdefault("va", "top"); self.bg.text(x, y, s, **kw)

    def para(self, x, y, s, fs=7.2, width=None, **kw):
        """Wrapped text from (x, y) down; returns the y under it."""
        width = width or (self.right - x); lines = textwrap.wrap(s, max(10, int(width * 72 / (fs * 0.5))))
        self.bg.text(x, y, "\n".join(lines), fontsize=fs, va="top", linespacing=1.2, **kw)
        return y - len(lines) * fs * 1.25 / 72 - 0.04

    def table(self, x, y, widths, rows, head=None, fs=6.8, lh=0.135, wrap=True):
        """Draw a ruled table with wrapped cells, top-left at (x, y); returns the y of its bottom edge."""
        bg = self.bg; rows = ([head] if head else []) + list(rows); W = sum(widths); y0 = y
        cpl = [max(4, int(w * 72 / (fs * 0.50)) - 1) for w in widths]         # characters per line that fit a column
        for i, r in enumerate(rows):
            cells = [textwrap.wrap(str(c), n) or [""] if wrap else [str(c)] for c, n in zip(r, cpl)]
            h = max(len(c) for c in cells) * lh + 0.06
            if head and i == 0:
                bg.add_patch(Rectangle((x, y - h), W, h, fc="#e9ecef", ec="none"))
            xx = x
            for c, w in zip(cells, widths):
                bg.text(xx + 0.04, y - 0.04, "\n".join(c), fontsize=fs, va="top", ha="left", linespacing=1.12, weight="bold" if head and i == 0 else "normal")
                xx += w
            y -= h; bg.plot([x, x + W], [y, y], color=INK, lw=0.4)
        xx = x
        for w in list(widths) + [0]:
            bg.plot([xx, xx], [y, y0], color=INK, lw=0.4); xx += w
        bg.plot([x, x + W], [y0, y0], color=INK, lw=0.7)
        return y

    def save(self):
        self.pdf.savefig(self.fig); plt.close(self.fig)


def weld_spot(desc, bb):
    """Where a weld of the schedule is on the section: (x, z) in inches, or None if the drawing has no such joint."""
    g = bb.get; d = desc.lower()
    scr, base, body, cap, head = g("jack_screw"), g("base_plate"), g("body_pipe"), g("cap_plate"), g("head_plate")
    try:
        if d.startswith("body pipe to base"): return body.xmax, base.zmax
        if d.startswith("cap plate to pipe"): return body.xmax, cap.zmin
        if d.startswith("guide sleeve"): return g("guide_sleeve").xmax, cap.zmin
        if d.startswith("head collar"): return g("head_collar").xmax, head.zmin
        if d.startswith("head nut"): return g("head_nut_loose").xmax, g("head_nut_loose").zmin
        if d.startswith("head plate to the screw"): return scr.xmax, head.zmin
        if d.startswith("jacking nut to base") and "top face" in d: return g("jacking_nut").xmax, base.zmax
        if d.startswith("jacking nut to base"): return g("jacking_nut").xmax, base.zmin
        if d.startswith("lower jacking nut") or d.startswith("two jacking nuts"): return g("jacking_nut").xmax, min(g("jacking_nut").zmax, g("jacking_nut_2").zmax)
        if d.startswith("saddle lugs"): return g("saddle_lug_a").xmax, head.zmax
        if d.startswith("screw to base"): return scr.xmax, base.zmax
        if d.startswith("socket box"): return g("post_socket").xmax, g("socket_plate").zmax
        if d.startswith("stop nut"): return g("stop_nut").xmax, g("stop_nut").zmax
        if d.startswith("stop:"): return scr.xmax, scr.zmin
        if d.startswith("top cap straps"): return g("top_cap_straps").xmax, g("top_cap_plate").zmin
        if d.startswith("wrench nut"): return g("wrench_nut").xmax, g("wrench_nut").zmin
    except AttributeError:
        return None
    return None


def _spread(zs, lo, hi, gap):
    """Positions as close as possible to `zs` (sorted order kept) but at least `gap` apart, inside [lo, hi]."""
    n = len(zs)
    if not n:
        return []
    order = sorted(range(n), key=lambda i: zs[i]); out = [0.0] * n
    gap = min(gap, (hi - lo) / max(n - 1, 1)) if n > 1 else gap
    prev = None
    for i in order:
        z = max(zs[i], lo) if prev is None else max(zs[i], prev + gap); out[i] = z; prev = z
    over = prev - hi
    if over > 0:
        prev = None
        for i in reversed(order):
            z = min(out[i], hi) if prev is None else min(out[i], prev - gap); out[i] = z; prev = z
    return out


def _balloon(ax, x, z, txt, r, color=INK, tri=False):
    if tri:
        ax.add_patch(Polygon([(x - r * 1.15, z - r * 0.8), (x + r * 1.15, z - r * 0.8), (x, z + r * 1.1)], closed=True, fc="white", ec=color, lw=0.8, zorder=6))
    else:
        ax.add_patch(Circle((x, z), r, fc="white", ec=color, lw=0.8, zorder=6))
    ax.text(x, z - (r * 0.12 if tri else 0), txt, ha="center", va="center", fontsize=6.2, color=color, zorder=7)


def page_arrangement(sh, j):
    ps = cad.parts(j, context=False)
    order = dict(pipe=0, plate=1, wood=1, nut=2, screw=3, pin=4)
    ps = sorted(ps, key=lambda p: order.get(p["kind"], 1))
    bbs = {p["name"]: p["shape"].BoundingBox() for p in ps}
    H = max(b.zmax for b in bbs.values()); Z0 = min(0.0, min(b.zmin for b in bbs.values())); Wd = max(b.xmax for b in bbs.values())
    tall = H > 45
    spans = [(H - 20.0, H), (Z0, 20.0)] if tall else [(Z0, H)]
    rows = cl.cutlist(j); wl = cl.welds(j)
    item = {}                                                   # part name on the drawing -> item number of the cut list
    for i, r in enumerate(rows, 1):
        key = r["part"].split(" (")[0].replace(" ", "_")
        for nm in bbs:
            if nm == key or nm.startswith(key) or (key == "saddle_lug" and nm.startswith("saddle_lug")) or (key == "head_nut" and nm == "head_nut_loose") \
                    or (key == "jacking_nuts" and nm.startswith("jacking_nut")) or (key == "jacking_nut" and nm == "jacking_nut"):
                item.setdefault(nm, i)
    dw = 3.7; x0 = sh.left; yb = sh.bot
    ytop = sh.para(sh.left, sh.top, "General arrangement: section through the center line. Circles: item numbers of the parts list. Triangles: welds of the weld schedule.") - 0.1
    hh = (ytop - yb - (0.25 if tall else 0)) / len(spans)
    for k, (zlo, zhi) in enumerate(spans):
        ax = sh.axes(x0, ytop - (k + 1) * hh - (0.25 * k if tall else 0), dw, hh)
        dr._draw_parts(ax, j, ps, zlo, zhi)
        span = zhi - zlo; half = max(Wd + 0.5, span * dw / hh / 2 * 0.42)
        ax.set_xlim(-half * 1.9, half * 1.9); ax.set_ylim(zlo - span * 0.03, zhi + span * 0.03)
        r = 0.095 * max(span * 1.06 / hh, half * 3.8 / dw)          # balloons 0.19 in across on paper, whatever the drawing's scale
        ax.plot([0, 0], [zlo, zhi], color=MUTED, lw=0.5, ls=(0, (8, 2, 1, 2)))
        its = [(nm, b) for nm, b in bbs.items() if nm in item and b.zmax > zlo and b.zmin < zhi and not nm.endswith("_b")]
        zc = [min(max((b.zmin + b.zmax) / 2, zlo), zhi) for _, b in its]
        zz = _spread(zc, zlo + r, zhi - r, 2.5 * r); xb = half * 1.55
        for (nm, b), z, zt in zip(its, zz, zc):
            ax.plot([b.xmax, xb - r], [zt, z], color=INK, lw=0.45, zorder=5); ax.plot([b.xmax], [zt], "o", ms=1.8, color=INK, zorder=5)
            _balloon(ax, xb, z, str(item[nm]), r)
        ws = [(i, weld_spot(w[0], bbs)) for i, w in enumerate(wl, 1)]
        ws = [(i, p) for i, p in ws if p is not None and zlo - 1e-6 <= p[1] <= zhi + 1e-6]
        zz = _spread([p[1] for _, p in ws], zlo + r, zhi - r, 2.7 * r); xb = -half * 1.55
        for (i, (x, z0)), z in zip(ws, zz):
            ax.plot([-x, xb + r], [z0, z], color=WELD, lw=0.45, zorder=5); ax.plot([-x], [z0], "o", ms=1.8, color=WELD, zorder=5)
            _balloon(ax, xb, z, f"W{i}", r * 1.1, color=WELD, tri=True)
        if tall:
            sh.text(x0, ytop - k * (hh + 0.25) + 0.02, ("head end" if k == 0 else "foot end") + f" (the {frac(H)} in build is drawn in two parts)", fontsize=6.8, color=MUTED, va="bottom")
    xr = x0 + dw + 0.1; wr = sh.right - xr
    sh.text(xr, ytop, "Parts list", fontsize=8.5, weight="bold")
    cw = [0.24, 0.92, wr - 0.24 - 0.92 - 0.5 - 0.28, 0.5, 0.28]
    prow = [(i, r["part"], _clean(r["desc"]) + (f"; {r['holes']}" if r["holes"] else ""), (frac(float(r["length"])) if float(r["length"]) else "-"), r["qty"]) for i, r in enumerate(rows, 1)]
    y = sh.table(xr, ytop - 0.18, cw, prow, head=("#", "part", "what it is; holes", "cut, in", "qty"))
    sh.text(xr, y - 0.14, "Weld schedule (fillet leg, total length)", fontsize=8.5, weight="bold")
    cw2 = [0.3, wr - 0.3 - 0.5 - 0.5, 0.5, 0.5]
    wrow = [(f"W{i}", w[0], f32(w[1]), f"{w[2]:.1f}") for i, w in enumerate(wl, 1)]
    y = sh.table(xr, y - 0.32, cw2, wrow, head=("#", "joint", "leg, in", "in"))
    if tall:
        note = "Rating: depends on the height it is set to; see the tall-lifts page."
    else:
        ev = dz.evaluate(j, dz.design_site(j)); op = min(ev, key=lambda q: q["allowable"])
        note = f"Rating: {op['allowable']:,.0f} lb ({op['allowable'] * 4.448 / 1000:.1f} kN), first yield, governed by {op['mode']}."
    note += f" Overall height, screw down: {frac(round(j.height * 16) / 16)} in ({mm(j.height)} mm). Electrodes: E7018 stick or E71T-11 flux core. Threads: {dr.thread_callout(j.screw)}."
    sh.text(xr, y - 0.14, "\n".join(textwrap.wrap(note, int(wr * 72 / 3.6))), fontsize=6.8)


def _plate_view(ax, p, labels=True, scribe=None):
    w, l = p["w"], p["l"]
    ax.add_patch(Rectangle((-w / 2, -l / 2), w, l, fc="white", ec=INK, lw=1.0))
    ax.plot([-w / 2 - 0.15, w / 2 + 0.15], [0, 0], color=MUTED, lw=0.4, ls=(0, (8, 2, 1, 2))); ax.plot([0, 0], [-l / 2 - 0.15, l / 2 + 0.15], color=MUTED, lw=0.4, ls=(0, (8, 2, 1, 2)))
    if scribe:
        ax.add_patch(Circle((0, 0), scribe / 2, fill=False, ec=MUTED, lw=0.6, ls="--"))
    for i, (x, y, d) in enumerate(p["holes"]):
        ax.add_patch(Circle((x, y), d / 2, fc="white", ec=INK, lw=0.9))
        c = min(d * 0.75, 0.3)
        ax.plot([x - c, x + c], [y, y], color=INK, lw=0.5); ax.plot([x, x], [y - c, y + c], color=INK, lw=0.5)
        if labels:
            ax.text(x + d / 2 + 0.06, y + d / 2 + 0.04, chr(65 + i), fontsize=7.5, weight="bold", va="bottom", ha="left")


def _scribe(j, p):
    """Diameter of the circle to scribe on a plate before welding: the pipe's outside on base and cap plates, the collar's on a loose head."""
    n = p["name"]
    if n.startswith("base plate") and j.body: return j.body.OD, f"dashed circle: outside of the {j.body.label} pipe, {f32(j.body.OD)} in dia; scribe it before tacking"
    if n.startswith("cap plate") and j.body: return j.body.OD, f"dashed circle: outside of the {j.body.label} pipe on the underside"
    if n.startswith("head plate") and j.loose_head:
        cp = dz.head_collar(j); return cp.OD, f"dashed circle: outside of the {cp.label} collar on the underside, {f32(cp.OD)} in dia"
    return None, ""


def page_plates(sh, j):
    specs = dr.plate_specs(j)
    top = sh.para(sh.left, sh.top, "Plates: cut and drill. Hole positions are measured from the left edge and the bottom edge as drawn. Full-size templates follow. " + DRILL_HELP, fs=6.8) - 0.08
    n = len(specs); band = min((top - sh.bot) / n, 3.4); vw = 2.7
    for k, p in enumerate(specs):
        yt = top - k * band; sc, note = _scribe(j, p)
        sh.bg.plot([sh.left, sh.right], [yt + 0.02] * 2, color=MUTED, lw=0.3)
        vh = band - 0.25
        ax = sh.axes(sh.left, yt - band + 0.1, vw, vh)
        _plate_view(ax, p, scribe=sc); m = max(p["w"] / vw, p["l"] / vh) * 0.62
        ax.set_xlim(-m * vw, m * vw); ax.set_ylim(-m * vh, m * vh)
        xr = sh.left + vw + 0.15; tw = sh.right - xr
        sh.text(xr, yt - 0.06, f"{p['name']}: {frac(p['w'])} x {frac(p['l'])} x {frac(p['t'])} in ({mm(p['w'])} x {mm(p['l'])} x {mm(p['t'])} mm), A36 flat bar", fontsize=7.8, weight="bold")
        rows = [(chr(65 + i), f"{f32(x + p['w'] / 2)} ({mm(x + p['w'] / 2)})", f"{f32(y + p['l'] / 2)} ({mm(y + p['l'] / 2)})", f"{f32(d)} ({mm(d)})", DRILL_NOTE[d <= 0.5]) for i, (x, y, d) in enumerate(p["holes"])]
        cw = [0.4, 1.15, 1.25, 1.05, tw - 0.4 - 1.15 - 1.25 - 1.05]
        y = yt - 0.28
        y = sh.table(xr, y, cw, rows, head=("hole", "from left edge, in (mm)", "from bottom edge, in (mm)", "diameter, in (mm)", "how")) if rows else y
        extra = _clean(p["note"]).replace("\n", " ") + (". " + note if note else "") + ("" if rows else ". No holes.")
        sh.text(xr, y - 0.08, "\n".join(textwrap.wrap(extra, int(tw * 72 / 3.5))), fontsize=6.8)


def page_steps(sh, j):
    sh.text(sh.left, sh.top, "Assembly order", fontsize=9.5, weight="bold")
    y = sh.top - 0.3; wch = int((sh.right - sh.left - 0.3) * 72 / 3.95)
    for i, s in enumerate(build_steps(j), 1):
        lines = textwrap.wrap(_clean(s), wch)
        if y - len(lines) * 0.15 < sh.bot + 0.1:
            sh.text(sh.left, y, "(continued on the build's page)", fontsize=7.4, color=MUTED); break
        sh.text(sh.left, y, f"{i}.", fontsize=7.8, weight="bold"); sh.text(sh.left + 0.3, y, "\n".join(lines), fontsize=7.8, linespacing=1.2)
        y -= len(lines) * 0.15 + 0.1
    wr = []
    if not j.recess:
        wr.append(f"{frac(j.af)} in on the jacking nut")
    if j.head_af:
        wr.append(f"{frac(j.head_af)} in on the nut welded to the screw")
    if y > sh.bot + 0.5:
        sh.text(sh.left, y - 0.05, "Wrenches: " + "; ".join(wr) + ". Grease the thread and the nut's seat with a moly EP grease.", fontsize=7.8)


def thread_profile(th, n=4):
    """Axial profile of the external thread over n pitches: list of (axial, radius) points, inches. Basic profile:
    UN (ASME B1.1) 60 deg, crest flat P/8; General Purpose Acme (ASME B1.5) 29 deg, crest flat 0.3707 P."""
    P = th.p; h = (th.D - th.d_minor) / 2; a = math.radians(30.0 if th.form == "UN" else 14.5)
    crest = P / 8 if th.form == "UN" else 0.3707 * P; run = h * math.tan(a); root = P - crest - 2 * run
    pts = []; x = 0.0; rr, rc = th.d_minor / 2, th.D / 2
    for _ in range(n):
        pts += [(x, rr), (x + root / 2, rr), (x + root / 2 + run, rc), (x + root / 2 + run + crest, rc), (x + root / 2 + 2 * run + crest, rr)]; x += P
    pts.append((x, rr))
    return pts, dict(P=P, h=h, crest=crest, root=root, flank_deg=math.degrees(a))


def page_thread(sh, j):
    th = j.screw; pts, g = thread_profile(th)
    sh.text(sh.left, sh.top, f"Screw thread: {th.label}", fontsize=9.5, weight="bold")
    sh.para(sh.left, sh.top - 0.22, "Basic profile of the external thread, drawn enlarged. The nut's thread is the same shape with clearance; buy screw and nut to the same standard.")
    aw = sh.right - sh.left - 0.4; ah = 3.3
    ax = sh.axes(sh.left + 0.2, sh.top - 0.5 - ah, aw, ah)
    xs = [p[0] for p in pts]; rs = [p[1] for p in pts]; L = xs[-1]
    ax.add_patch(Polygon(list(zip(xs, rs)) + [(L, 0), (0, 0)], closed=True, fc="#c9d3df", ec=INK, lw=1.0))
    for r, nm in ((th.D / 2, "major"), (th.d_pitch / 2, "pitch"), (th.d_minor / 2, "minor (root)")):
        ax.plot([-0.12 * L, L * 1.02], [r, r], color=MUTED, lw=0.5, ls=(0, (6, 3))); ax.text(L * 1.03, r, nm, fontsize=6.8, va="center", color=MUTED)
    ax.plot([-0.12 * L, L * 1.2], [0, 0], color=MUTED, lw=0.5, ls=(0, (8, 2, 1, 2))); ax.text(L * 1.03, 0, "screw axis", fontsize=6.8, va="bottom", color=MUTED)
    yb = th.D / 2 * 1.13
    ax.annotate("", (g["root"] / 2 + g["P"] * 1, yb), (g["root"] / 2 + g["P"] * 2, yb), arrowprops=dict(arrowstyle="<->", lw=0.7))
    ax.text(g["root"] / 2 + g["P"] * 1.5, yb * 1.02, f"pitch {g['P']:.4f}", fontsize=7, ha="center", va="bottom")
    ax.set_xlim(-0.14 * L, L * 1.32); ax.set_ylim(-th.D * 0.06, th.D / 2 * 1.3)
    sc = (aw / (L * 1.46))
    rows = [("threads per inch", f"{th.tpi:g}", f"pitch {g['P'] * 25.4:.3f} mm"), ("major diameter", f"{th.D:.4f} in", f"{th.D * 25.4:.2f} mm"),
            ("pitch diameter", f"{th.d_pitch:.4f} in", f"{th.d_pitch * 25.4:.2f} mm"), ("minor (root) diameter", f"{th.d_minor:.4f} in", f"{th.d_minor * 25.4:.2f} mm"),
            ("thread depth", f"{g['h']:.4f} in", f"{g['h'] * 25.4:.3f} mm"), ("flank angle each side", f"{g['flank_deg']:g} deg", f"included {2 * g['flank_deg']:g} deg"),
            ("flat at the crest", f"{g['crest']:.4f} in", f"{g['crest'] * 25.4:.3f} mm"), ("flat at the root", f"{g['root']:.4f} in", f"{g['root'] * 25.4:.3f} mm"),
            ("root area", f"{th.A_root:.4f} in2", f"{th.A_root * 645.16:.1f} mm2"), ("drawn at", f"{sc:.1f} : 1", "")]
    y = sh.table(sh.left + 0.2, sh.top - 0.5 - ah - 0.15, [2.2, 1.6, 1.8], rows, head=("", "inch", "metric"), fs=7.4, lh=0.15)
    std = "ASME B1.1 Unified, class 2A screw in a 2B nut" if th.form == "UN" else "ASME B1.5 General Purpose Acme, class 2G"
    how = (f"Standard: {std}. How the models treat it: the hand checks use the root area and the thread's shear and bearing areas from this profile; the solid models (CalculiX) carry the screw as a plain cylinder "
           f"of the root diameter, {th.d_minor:.4f} in, bonded to the nut over the nut's length, with no helix, so stress at the thread roots is not in those results; the SolidWorks models use a cosmetic thread "
           "with this callout where the size is in the kit's table and a plain cylinder otherwise. Standard dimensions are the basic profile; a bought rod is slightly under them.")
    sh.text(sh.left + 0.2, y - 0.15, "\n".join(textwrap.wrap(how, int((sh.right - sh.left - 0.4) * 72 / 3.9))), fontsize=7.6, linespacing=1.25)


def page_template(sh, j, p, xr=None, part=""):
    """Full-size drill template of one plate (or of the x-range `xr` of a plate too wide for the paper)."""
    w, l = p["w"], p["l"]; x0, x1 = xr or (-w / 2, w / 2)
    sc, note = _scribe(j, p)
    sh.text(sh.left, sh.top, f"Drill template, full size: {p['name']}{part}", fontsize=9.5, weight="bold")
    sh.para(sh.left, sh.top - 0.2, "Print at 100 % (no \"fit to page\"). Check both scale bars with a ruler before use. Cut on the outline, tape to the plate with the edges lined up, center-punch every cross, then remove the paper and drill." + (" The " + note + "." if note else ""), fs=6.9)
    aw = x1 - x0 + 0.5; ah = l + 0.5
    ox = (sh.left + sh.right) / 2 - aw / 2; oy = sh.bot + 0.55 + ((sh.top - 0.6) - (sh.bot + 0.55) - ah) / 2
    ax = sh.axes(ox, oy, aw, ah, equal=False)
    _plate_view(ax, p, labels=False, scribe=sc)
    for i, (x, y, d) in enumerate(p["holes"]):
        ax.plot([x], [y], "o", ms=1.6, color=INK)
        ax.text(x + d / 2 + 0.34, y + 0.16, f"{chr(65 + i)}: {f32(d)} dia", fontsize=7, ha="left", va="bottom", bbox=dict(fc="white", ec="none", pad=1.0))
    if xr:
        xm = x1 if x1 < w / 2 else x0
        ax.plot([xm, xm], [-l / 2 - 0.2, l / 2 + 0.2], color=WELD, lw=0.8, ls="--"); ax.text(xm, l / 2 + 0.22, "match line: join the two halves here", color=WELD, fontsize=6.5, ha="center", rotation=0)
    ax.set_xlim(x0 - 0.25, x1 + 0.25); ax.set_ylim(-l / 2 - 0.25, l / 2 + 0.25)
    b = sh.bg; yb = sh.bot + 0.22; xb = sh.left + 0.1
    b.plot([xb, xb + 2.0], [yb, yb], color=INK, lw=1.2)
    for t in range(0, 9):
        b.plot([xb + t * 0.25] * 2, [yb, yb + (0.1 if t % 4 == 0 else 0.05)], color=INK, lw=0.7)
    b.text(xb + 2.08, yb, "2 in", fontsize=7, va="center")
    xb2 = xb + 2.8
    b.plot([xb2, xb2 + 50 / 25.4], [yb, yb], color=INK, lw=1.2)
    for t in range(0, 6):
        b.plot([xb2 + t * 10 / 25.4] * 2, [yb, yb + 0.1], color=INK, lw=0.7)
    b.text(xb2 + 50 / 25.4 + 0.08, yb, "50 mm", fontsize=7, va="center")


def templates(j, size):
    """(plate spec, x-range or None, label) for every template page of a build on a paper size."""
    W, H = SIZES[size]; aw = W - 2 * MARGIN - 0.9; ah = H - 2 * MARGIN - TB_H - 2.1
    out = []
    for p in dr.plate_specs(j):
        if not p["holes"] and not _scribe(j, p)[0]:
            continue
        q = dict(p)
        if q["w"] > aw and q["l"] <= aw and q["w"] <= ah:      # turn it to fit
            q = dict(q, w=p["l"], l=p["w"], holes=[(y, -x, d) for x, y, d in p["holes"]])
        if q["w"] <= aw and q["l"] <= ah:
            out.append((q, None, ""))
        else:                                                  # too wide for the paper: two halves with a match line
            out.append((q, (-q["w"] / 2, 0.0), " (left half)")); out.append((q, (0.0, q["w"] / 2), " (right half)"))
    return out


def make(j, path, size="letter"):
    """Write the fabrication PDF of build `j` to `path` on paper `size`; returns the number of pages."""
    tp = templates(j, size); total = 4 + len(tp)
    with PdfPages(path, metadata={"Title": f"{j.key} fabrication sheets", "Author": "Tico Hannan", "Creator": "open-screw-jack", "Producer": "", "CreationDate": None}) as pdf:
        for n, (name, fn) in enumerate((("general arrangement", page_arrangement), ("plates: cut and drill", page_plates), ("assembly order", page_steps), ("screw thread", page_thread)), 1):
            sh = Sheet(pdf, size, j.key, j.title, name, n, total); fn(sh, j); sh.save()
        for k, (p, xr, lab) in enumerate(tp, 5):
            sh = Sheet(pdf, size, j.key, j.title, "drill template", k, total); page_template(sh, j, p, xr, lab); sh.save()
    return total
