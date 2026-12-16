# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Fabrication sheets of a toe-jack carriage: general arrangement (side and plan view to scale, from the solid model's
pieces), cut list, build steps. US Letter and A4, on the sheet frame of `osj.fab`."""
import textwrap
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle

from osj import fab
from osj.drawings import frac
from osj.tools import toe, toe_cad

FILL = dict(base="#c9ced6", doubler="#aeb5c0", pipe="#d9dde3", sleeve="#9ecae1", collar="#4292c6", arm="#a1d99b", seat="#74c476", front="#fdae6b", wing="#9fd0c9", guide="#e0a0a0", jack="#f6d5ca")
ROUND = ("pipe", "sleeve", "collar")


def _title(c):
    return f"Toe-jack carriage {c.key} for the {c.J['name']}"


def _numbers(c):
    return {p["part"]: i for i, p in enumerate(c.pieces(), 1)}


def _views(sh, c):
    P = toe_cad.parts(c); no = _numbers(c)
    x0 = min(p["box"][0] for p in P) - 1.0; x1 = max(p["box"][1] for p in P) + 1.0
    z0 = min(p["box"][4] for p in P) - 0.8; z1 = max(p["box"][5] for p in P) + 0.8
    y0 = min(p["box"][2] for p in P) - 0.8; y1 = max(p["box"][3] for p in P) + 0.8
    availw = sh.right - sh.left - 1.9; availh = sh.top - sh.bot - 0.9
    sc = min(availw / (x1 - x0), availh / ((z1 - z0) + (y1 - y0)))                      # paper inches per inch, both views the same
    hs, hp = (z1 - z0) * sc, (y1 - y0) * sc; w = (x1 - x0) * sc
    sh.text(sh.left, sh.top, f"Side view and plan view, jack down, scale 1 : {1 / sc:.2f}. Numbers are the items of the cut list (sheet 2).", fontsize=8.2, weight="bold")
    axs = sh.axes(sh.left + 0.2, sh.top - 0.35 - hs, w, hs); axp = sh.axes(sh.left + 0.2, sh.top - 0.55 - hs - hp, w, hp)
    order = ["base", "wing", "doubler", "jack", "pipe", "sleeve", "collar", "seat", "arm", "front", "guide"]
    for p in sorted(P, key=lambda p: order.index(p["kind"])):
        bx0, bx1, by0, by1, bz0, bz1 = p["box"]; fc = FILL[p["kind"]]; dash = dict(ls="--") if p["kind"] in ("guide", "wing", "jack") else {}
        axs.add_patch(Rectangle((bx0, bz0), bx1 - bx0, bz1 - bz0, fc=fc, ec="k", lw=0.6, alpha=0.9, **dash))
        if p["kind"] in ROUND:
            axp.add_patch(Circle(((bx0 + bx1) / 2, 0), (bx1 - bx0) / 2, fc=fc, ec="k", lw=0.6, alpha=0.9))
        else:
            axp.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fc=fc, ec="k", lw=0.6, alpha=0.75 if p["kind"] != "jack" else 0.4, **dash))
    for ax, lo, hi in ((axs, z0, z1), (axp, y0, y1)):
        ax.set_xlim(x0, x1); ax.set_ylim(lo, hi)
    # balloons down the right margin, leaders to each piece
    by = {}
    for p in P:
        by.setdefault(p["name"].rstrip(" 12") if p["name"][-1] in "12" else p["name"], p)
    key_of = {"base plate": "base plate", "doubler": "doubler", "mast": "mast", "sleeve": "sleeve", "sleeve collar": "sleeve collar", "arm": "arm", "seat plate": "seat plate",
              "apron": "apron", "toe plate": "toe plate", "wing": "wing", "guide": "guide"}
    def target(k, p):
        bx0, bx1, _, _, bz0, bz1 = p["box"]
        if k == "mast": return (bx0 + bx1) / 2, bz1 - 0.6
        if k == "sleeve": return bx1 - 0.25, bz0 + 0.3 * (bz1 - bz0)
        if k == "sleeve collar": return bx1 - 0.1, (bz0 + bz1) / 2
        if k == "arm": return bx1 - 1.2, bz1 - 0.6
        if k == "seat plate": return bx1 - 0.3, (bz0 + bz1) / 2
        if k in ("base plate", "doubler"): return bx0 + 0.8, (bz0 + bz1) / 2
        return bx1 - 0.15, (bz0 + bz1) / 2
    items = [(no[key_of[k]], k, target(k, p)) for k, p in by.items() if k in key_of]
    items.sort(key=lambda t: -t[2][1])
    xb = x1 + 0.2 / sc; span = z1 - z0; n = len(items)
    for i, (num, name, xy) in enumerate(items):
        zb = z1 - (i + 0.7) * span / (n + 0.4)
        axs.annotate(f"{num}  {name}", xy, (xb, zb), fontsize=6.8, va="center", annotation_clip=False, arrowprops=dict(arrowstyle="-", lw=0.4, color="0.3"))
    L = c.base_len; tb = c.base[0]
    axs.annotate("", (c.x_base0, z0 + 0.25), (c.x_base0 + L, z0 + 0.25), arrowprops=dict(arrowstyle="<->", lw=0.5)); axs.text(c.x_base0 + L / 2, z0 + 0.3, f"{frac(round(L * 8) / 8)}", ha="center", va="bottom", fontsize=6.8)
    axp.annotate("", (x0 + 0.3, -c.base[1] / 2), (x0 + 0.3, c.base[1] / 2), arrowprops=dict(arrowstyle="<->", lw=0.5)); axp.text(x0 + 0.38, 0, f"{frac(c.base[1])}", va="center", fontsize=6.8, rotation=90)
    sh.para(sh.left, sh.bot + 0.42, f"Smallest gap the toe goes under {frac(round(c.pickup * 16) / 16)} in; toe's lift {c.stroke:.2f} in; height {c.height:.1f} in; steel {c.weight():.0f} lb without the jack. "
            "Dashed: the bought jack, the wings and the guides (the guides stand beside the apron's foot, one each side).", fs=7.0)

def _cuts(sh, c):
    sh.text(sh.left, sh.top, "Cut list", fontsize=9.5, weight="bold")
    rows = [(i, p["part"], f"{frac(p['length'])}", p["qty"], p["desc"], f"{p['weight_lb']:.1f}") for i, p in enumerate(c.pieces(), 1)]
    W = sh.right - sh.left; widths = [0.3, 0.95, 0.7, 0.35, W - 0.3 - 0.95 - 0.7 - 0.35 - 0.55, 0.55]
    y = sh.table(sh.left, sh.top - 0.25, widths, rows, head=("#", "piece", "length, in", "qty", "stock and what it is", "lb"))
    y = sh.para(sh.left, y - 0.15, f"Steel: A36 flat bar and angle, black Schedule 40 pipe (not galvanized). Total {c.weight():.0f} lb without the jack. Jack: {c.J['name']}.", fs=7.6)
    y = sh.para(sh.left, y - 0.05, toe.weld_note(), fs=7.6)
    sh.para(sh.left, y - 0.05, "Ratings, checks and use steps: docs/tools/toe_carriage.md. Calculated, not load-tested.", fs=7.6)


def _clean(s):
    return s.replace("**", "").replace("`", "")


def _steps(sh, steps, first):
    """Print steps from index `first` until the page is full; returns the index of the next step."""
    sh.text(sh.left, sh.top, "Build steps" + (" (continued)" if first else ""), fontsize=9.5, weight="bold")
    y = sh.top - 0.3; wch = int((sh.right - sh.left - 0.1) * 72 / 3.95)
    i = first
    while i < len(steps):
        lines = textwrap.wrap(_clean(steps[i]), wch)
        if y - len(lines) * 0.15 < sh.bot + 0.05:
            break
        sh.text(sh.left, y, "\n".join(lines), fontsize=7.8, linespacing=1.2); y -= len(lines) * 0.15 + 0.1; i += 1
    return i


def make(c, path, size="letter"):
    """Write the fabrication PDF of carriage `c` on paper `size`; returns the number of pages."""
    steps = toe.build_steps(); title = _title(c)
    # count the step pages first (the title block prints "sheet n of total")
    import matplotlib.pyplot as plt
    with PdfPages("/dev/null") as scratch:
        k = 0; n_step = 0
        while k < len(steps):
            sh = fab.Sheet(scratch, size, c.key, title, "build steps", 0, 0); k2 = _steps(sh, steps, k); plt.close(sh.fig)
            assert k2 > k, "a build step does not fit on a sheet"
            k = k2; n_step += 1
    total = 2 + n_step
    with PdfPages(path, metadata={"Title": f"{c.key} fabrication sheets", "Author": "Tico Hannan", "Creator": "open-screw-jack", "Producer": "", "CreationDate": None}) as pdf:
        sh = fab.Sheet(pdf, size, c.key, title, "general arrangement", 1, total); _views(sh, c); sh.save()
        sh = fab.Sheet(pdf, size, c.key, title, "cut list", 2, total); _cuts(sh, c); sh.save()
        k = 0
        for n in range(n_step):
            sh = fab.Sheet(pdf, size, c.key, title, "build steps", 3 + n, total); k = _steps(sh, steps, k); sh.save()
    return total
