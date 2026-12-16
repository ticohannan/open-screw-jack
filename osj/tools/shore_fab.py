# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Fabrication sheets of a welded shore saddle (`osj.tools.shores`): side view to scale with every height from the strap's
foot, cut list, build steps. US Letter and A4, on the sheet frame of `osj.fab`."""
import textwrap
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle

from osj import fab
from osj.drawings import frac
from osj.tools import shores as sh

f16 = lambda x: frac(round(x * 16) / 16)


def _view(sh_, key):
    a = sh.saddle_layout(key); post = sh.POST["d"]; L = a["strap_len"]; w = a["strap_w"]
    availh = sh_.top - sh_.bot - 0.6; sc = min(availh / (L + 6.0), 3.6 / (post + 2 * a["strap_t"] + 8))
    sh_.text(sh_.left, sh_.top, f"Face of a strap and section through the saddle on its post, scale 1 : {1 / sc:.2f}. Heights are from the foot of the strap.", fontsize=8.2, weight="bold")
    H = (L + 6.0) * sc
    ax1 = sh_.axes(sh_.left + 0.9, sh_.top - 0.4 - H, (w + 3.0) * sc, H); ax2 = sh_.axes(sh_.left + 0.9 + (w + 4.5) * sc, sh_.top - 0.4 - H, (post + 2 * a["strap_t"] + 5.0) * sc, H)
    # face of the strap
    ax1.add_patch(Rectangle((0, 0), w, L, fc="#c9ced6", ec="k", lw=0.7))
    for n, h in enumerate(a["holes"] + [a["keeper"]], 1):
        ax1.add_patch(Circle((w / 2, h), a["D"] / 2, fc="white", ec="k", lw=0.6)); ax1.text(w + 0.3, h, f"{f16(h)}", fontsize=6.6, va="center")
        ax1.plot([w, w + 0.25], [h, h], color="0.3", lw=0.4)
    for h, lab in ((a["seat_under"], "seat, underside"), (a["seat_top"], "seat, top")):
        ax1.plot([-0.4, w], [h, h], color="0.3", lw=0.5, ls="--"); ax1.text(-0.5, h, f"{f16(h)}", fontsize=6.6, va="center", ha="right")
    ax1.plot([w / 2, w / 2], [-0.5, L + 0.5], color="0.4", lw=0.4, ls=(0, (8, 2, 1, 2)))
    ax1.text(w / 2, -1.2, f"strap {f16(a['strap_t'])} x {w:g} x {L:g}", ha="center", fontsize=6.8); ax1.text(w / 2, L + 0.9, "top", ha="center", fontsize=6.4)
    ax1.set_xlim(-2.0, w + 2.2); ax1.set_ylim(-2.2, L + 2.5)
    # section: straps each side of the post, seat between, upper post above
    t = a["strap_t"]
    ax2.add_patch(Rectangle((0, -3.0), post, a["seat_under"] + 3.0, fc="#f0dcc0", ec="k", lw=0.6)); ax2.add_patch(Rectangle((0, a["seat_top"]), post, L - a["seat_top"] + 2.5, fc="#f6e8d2", ec="k", lw=0.6))
    for x in (-t, post):
        ax2.add_patch(Rectangle((x, 0), t, L, fc="#c9ced6", ec="k", lw=0.7))
    ax2.add_patch(Rectangle((0, a["seat_under"]), post, a["seat_t"], fc="#74c476", ec="k", lw=0.7))
    for h in a["holes"] + [a["keeper"]]:
        ax2.plot([-t - 0.6, post + t + 0.6], [h, h], color="k", lw=1.6)
    for txt, xy, xt in (("1 straps", (post + t / 2, 1.0), (post + 1.6, 0.6)), ("2 seat plate, welded to both straps", (post / 2, a["seat_under"] + a["seat_t"] / 2), (post + 1.6, a["seat_under"] + 1.2)),
                        ("3 bolts through the lower post", (post + t + 0.5, a["holes"][-1]), (post + 1.6, a["holes"][-1] - 1.0)), ("keeper bolt through the upper post", (post + t + 0.5, a["keeper"]), (post + 1.6, a["keeper"] + 1.2)),
                        ("lower post", (post / 2, -1.5), (post + 1.6, -2.2)), ("upper post", (post / 2, L + 1.2), (post + 1.6, L + 1.8))):
        ax2.annotate(txt, xy, xt, fontsize=6.8, va="center", annotation_clip=False, arrowprops=dict(arrowstyle="-", lw=0.4, color="0.3"))
    ax2.set_xlim(-1.5, post + 3.5); ax2.set_ylim(-2.2, L + 2.5)
    sh_.para(sh_.left, sh_.bot + 0.42, f"Holes 5/8 in, on the strap's center line. Both straps are drilled clamped together; the post is drilled through them in place. Seat welds: {f16(a['weld_leg'])} in fillet, both faces of each end of the seat.", fs=7.0)


def _list(sh_, key):
    a = sh.saddle_layout(key); j = sh.joint_parts(key)
    sh_.text(sh_.left, sh_.top, "Cut list", fontsize=9.5, weight="bold")
    rows = [(1, "strap", f"{f16(a['strap_t'])} x {a['strap_w']:g} flat bar, A36", f"{a['strap_len']:g}", 2, f"{len(a['holes']) + 1} holes of 5/8 in each (table on sheet 1)"),
            (2, "seat plate", f"{f16(a['seat_t'])} x {a['strap_w']:g} flat bar, A36", "3-1/2", 1, "square ends; fits between the straps"),
            (3, "bolt", f"5/8 in-11 x {a['bolt_len']:g} in hex bolt, zinc", "", a["n_bolts"], f"with nut and two flat washers; {j['bolts']} carry load, 1 keeps the upper post")]
    W = sh_.right - sh_.left; widths = [0.3, 0.9, 2.2, 0.8, 0.4, W - 4.6]
    y = sh_.table(sh_.left, sh_.top - 0.25, widths, rows, head=("#", "piece", "stock", "length, in", "qty", "note"))
    sh_.text(sh_.left, y - 0.25, "Build steps", fontsize=9.5, weight="bold"); y -= 0.55
    wch = int((sh_.right - sh_.left - 0.1) * 72 / 3.95)
    for i, s in enumerate(sh.saddle_steps(key), 1):
        lines = textwrap.wrap(f"{i}. {s}", wch); sh_.text(sh_.left, y, "\n".join(lines), fontsize=7.8, linespacing=1.2); y -= len(lines) * 0.15 + 0.1
    sh_.para(sh_.left, y - 0.1, "Allowable loads by shore height, use steps and the checks behind them: docs/tools/shores.md. Calculated, not load-tested.", fs=7.6)


def make(key, path, size="letter"):
    """Write the fabrication PDF of saddle `key` on paper `size`; returns the number of pages."""
    name = sh.JOINTS[key]["name"]; title = f"Shore joint for two 4x4 posts in line: {name}"; ident = f"SJ-{key}"
    with PdfPages(path, metadata={"Title": f"{ident} fabrication sheets", "Author": "Tico Hannan", "Creator": "open-screw-jack", "Producer": "", "CreationDate": None}) as pdf:
        s1 = fab.Sheet(pdf, size, ident, title, "strap and section", 1, 2); _view(s1, key); s1.save()
        s2 = fab.Sheet(pdf, size, ident, title, "cut list and steps", 2, 2); _list(s2, key); s2.save()
    return 2
