# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 25 - Fabrication sheets, thread profiles and drill templates
# Run from the repo root:  `python analysis/25_fabrication.py`   (reads the build definitions; runs no solver)
# Writes one PDF per recommended build in US Letter and in A4 (`docs/fab/<build>_letter.pdf`, `_a4.pdf`),
# `docs/fabrication.md`, `results/tables/fabrication_sheets.csv`, `results/tables/thread_profiles.csv` and
# `results/figs/FAB_threads.png`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from osj.units import dual
from osj import designs as dz, fab, drawings as dr
from osj.drawings import frac
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
OUT = DOC / "fab"; OUT.mkdir(exist_ok=True)

# %% [markdown]
# ## The sheets
# Every build that `designs.standing` marks as recommended, including the loose-head joist builds and the rocker heads.

# %%
BUILDS = [j for j in dz.VARIANTS + dz.LOOSE_VARIANTS + dz.ROCKER_VARIANTS + dz.TALL_VARIANTS if dz.standing(j.key)[0] == "recommended"]
rows = []
for j in BUILDS:
    r = dict(build=j.key, title=j.title, screw=j.screw.label)
    for size in fab.SIZES:
        f = OUT / f"{j.key}_{size}.pdf"
        r[f"{size}_pages"] = fab.make(j, f, size); r[f"{size}_kb"] = round(f.stat().st_size / 1024)
    tp = fab.templates(j, "letter")
    r["plates_with_templates"] = ", ".join(dict.fromkeys(p["name"] for p, _, _ in tp))
    r["holes"] = sum(len(p["holes"]) for p in dr.plate_specs(j))
    rows.append(r); print(r["build"], r["letter_pages"], r["a4_pages"], r["letter_kb"], "kB")
sheets = pd.DataFrame(rows); sheets.to_csv(TAB / "fabrication_sheets.csv", index=False)

# %% [markdown]
# ## The threads in use
# One row and one profile per thread size of the recommended builds: the basic profile of the standard, the
# same numbers the hand checks and the solid models take from `osj.data.Thread`.

# %%
threads = {}
for j in BUILDS:
    threads.setdefault(j.screw.label, (j.screw, []))[1].append(j.key)
trow = []
fig, axs = plt.subplots(1, len(threads), figsize=(3.4 * len(threads), 3.6))
for ax, (lab, (th, used)) in zip(axs, threads.items()):
    pts, g = fab.thread_profile(th, 3)
    xs = [p[0] for p in pts]; L = xs[-1]
    ax.add_patch(Polygon(pts + [(L, th.d_minor / 2 - 0.2 * th.D), (0, th.d_minor / 2 - 0.2 * th.D)], closed=True, fc="#c9d3df", ec="k", lw=1.0))
    for r_, nm in ((th.D / 2, "major"), (th.d_pitch / 2, "pitch"), (th.d_minor / 2, "root")):
        ax.plot([0, L], [r_, r_], color="0.45", lw=0.5, ls=(0, (6, 3))); ax.text(L * 1.02, r_, nm, fontsize=7, va="center", color="0.35")
    ax.set_aspect("equal"); ax.set_xlim(-0.02, L * 1.25); ax.set_ylim(th.d_minor / 2 - 0.2 * th.D, th.D / 2 + 0.12 * th.D); ax.axis("off")
    ax.set_title(f"{lab}\n{2 * g['flank_deg']:g} deg, pitch {g['P']:.4f} in", fontsize=9)
    trow.append(dict(thread=lab, form="Unified (ASME B1.1)" if th.form == "UN" else "General Purpose Acme (ASME B1.5)", tpi=th.tpi, pitch_in=round(g["P"], 4), major_in=th.D, pitch_dia_in=round(th.d_pitch, 4),
                     root_dia_in=round(th.d_minor, 4), depth_in=round(g["h"], 4), included_deg=2 * g["flank_deg"], crest_flat_in=round(g["crest"], 4), root_flat_in=round(g["root"], 4),
                     root_area_in2=round(th.A_root, 4), builds=", ".join(used)))
fig.suptitle("Thread profiles of the recommended builds, each drawn over three pitches (not to one scale)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "FAB_threads.png", dpi=130); plt.close(fig)
thr = pd.DataFrame(trow); thr.to_csv(TAB / "thread_profiles.csv", index=False)

# %% [markdown]
# ## Page

# %%
L = ["# Fabrication sheets, thread profiles and drill templates", "",
     "Made by `analysis/25_fabrication.py` from the build definitions (`osj/fab.py`). One PDF per recommended build, in US Letter and in A4. Calculated designs, not load-tested: read the notice on the [guide](guide.md) first.", "",
     "Each PDF holds, in this order:", "",
     "1. **General arrangement:** a section through the center line with numbered parts and numbered welds, the parts list (what each piece is, its cut length, its holes) and the weld schedule (joint, fillet leg, length).",
     "2. **Plates, cut and drill:** every plate in plan with its holes lettered and a table giving each hole's distance from the left and bottom edges, its diameter and how to make it.",
     "3. **Assembly order:** the build steps, in the order they are done, with the wrenches the build needs.",
     "4. **Screw thread:** the real profile of the build's thread, enlarged, with its dimensions and how the calculations and models treat it.",
     "5. **Drill templates, full size:** one page per plate that has holes or a circle to scribe. Print at 100 %, check the two scale bars with a ruler, cut on the outline, tape it to the plate, center-punch the crosses.", "",
     "| build | what it is | US Letter | A4 | pages | plates with a full-size template |", "|---|---|---|---|---|---|"]
for r in sheets.itertuples():
    L.append(f"| [{r.build}]({'head_options.md' if (r.build.endswith('L') and r.build[:-1] in dz.LOOSE_KEYS) or (r.build.endswith('R') and r.build[:-1] in dz.ROCKER_KEYS) else 'portfolio/' + r.build + '.md'}) | {r.title} | [PDF](fab/{r.build}_letter.pdf) | [PDF](fab/{r.build}_a4.pdf) | "
             f"{r.letter_pages}" + (f" / {r.a4_pages}" if r.a4_pages != r.letter_pages else "") + f" | {r.plates_with_templates} |")
wide = sheets[sheets.letter_pages != sheets.a4_pages]
L += ["", "A plate too wide for the paper is split into two half templates with a match line" + (f" ({', '.join(wide.build)}: the page counts of the two paper sizes differ for that reason)." if len(wide) else "."),
      "Text on the sheets sits in tables and numbered balloons, so labels cannot run over each other or over the drawing; each sheet was rendered and read for that before it was published.", "",
      "CAD files of the same builds (STEP) are in [`cad/step/`](../cad/step/); SolidWorks files are under [`solidworks/`](../solidworks/README.md) with their own license.", "",
      "## Threads in use", "",
      "![thread profiles](../results/figs/FAB_threads.png)", "",
      "| thread | standard | threads per inch | pitch | major diameter | pitch diameter | root diameter | thread depth | included angle | flat at crest | flat at root | root area | builds |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in thr.itertuples():
    L.append(f"| {r.thread} | {r.form} | {r.tpi:g} | {r.pitch_in:.4f} in | {r.major_in:.4f} in | {r.pitch_dia_in:.4f} in | {r.root_dia_in:.4f} in | {r.depth_in:.4f} in | {r.included_deg:g} deg | "
             f"{r.crest_flat_in:.4f} in | {r.root_flat_in:.4f} in | {r.root_area_in2:.4f} in2 | {r.builds} |")
L += ["", "Method: the basic profile of each standard (`osj.data.Thread`, `fab.thread_profile`); standards as cited in [`bibliography.md`](bibliography.md). A bought rod or nut is made slightly inside these dimensions. "
      "The hand checks take the root area and the thread shear and bearing areas from this profile. The solid models carry the screw as a plain cylinder of the root diameter bonded to its nut, with no helix, "
      "so they do not give stress at the thread roots. The SolidWorks models show a cosmetic thread where the kit's thread table has the size and a plain cylinder otherwise ([`solidworks/README.md`](../solidworks/README.md)).", "",
      "## Wrenches", "", "The wrench each build needs is on its assembly-order sheet; the full list is under [Wrenches on the supplies page](supplies.md#wrenches).", "",
      "## Not on these sheets yet", "",
      "- Toe-jack carriage: sheets [TJ4 Letter](fab/TJ4_letter.pdf), [TJ4 A4](fab/TJ4_a4.pdf), [TJ12 Letter](fab/TJ12_letter.pdf), [TJ12 A4](fab/TJ12_a4.pdf), written with its page ([`tools/toe_carriage.md`](tools/toe_carriage.md)). "
      "Welded shore saddles: [three bolts Letter](fab/SJ-saddle_letter.pdf), [A4](fab/SJ-saddle_a4.pdf), [four bolts Letter](fab/SJ-saddle4_letter.pdf), [A4](fab/SJ-saddle4_a4.pdf), written with theirs ([`tools/shores.md`](tools/shores.md)); "
      "the drilled straps are the template for the post. The wood tools (cribs, rakers, needles, pads) have cut lists and drawings on their pages and no print sheet.",
      "- Wood tools (pads, packers, cribs, shores) and the coring press: cut lists and steps are on their own pages ([`site_kit.md`](site_kit.md), [`tools/`](tools/README.md), [`coring_press.md`](coring_press.md)); no PDF sheet.",
      "- Tolerances beyond those in the build steps (pipe ends square within 1/16 in, head square to the screw within 1/16 in across the plate)."]
(DOC / "fabrication.md").write_text(dual("\n".join(L) + "\n")); print("wrote docs/fabrication.md")
