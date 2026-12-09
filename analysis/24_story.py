# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 24 - How the designs got here, and the load cases in pictures
# Run from the repo root:  `python analysis/24_story.py`   (after 05, 11 and T99; reads their tables, runs no solver)
# Writes `docs/story.md`, `results/tables/story_families.csv`, `results/figs/STORY_demands.png`,
# `results/figs/STORY_cases.png` and the "Tools" block of `README.md`.

# %%
import sys, pathlib, json, re
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Arc, Patch
from osj.units import dual
from osj import designs as dz, evidence as evd
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
lb = lambda x: f"{float(x):,.0f} lb"
rng = lambda a, b, unit="": (f"{a}{unit}" if a == b else f"{a} to {b}{unit}")      # a range, or the one value when both ends are the same
dec = pd.read_csv(TAB / "decision_table.csv").set_index("variant")
rank = pd.read_csv(TAB / "ranking.csv").set_index("design")
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
R_B, R_F, R_T = dem["braced_required_lb"], dem["free_required_lb"], dem["turn_required_lb"]

# %% [markdown]
# ## Families of builds and what each was short of
# One row per build of the decision table: where it stands (`designs.standing`) and which of the three demands of
# the worked house it meets (braced, free-standing at 2 deg of lean, screw turned under load).

# %%
rows = []
for k, r in dec.iterrows():
    kind, words = dz.standing(k); j = dz.BY_KEY[k]
    rows.append(dict(build=k, source=j.source, standing=kind, standing_words=words, role=j.role, braced_lb=r["braced_plumb"], free2_lb=r["free 2 deg"], turn_lb=r["turn under load"],
                     governs=r["governs"], meets_braced=r["braced_plumb"] >= R_B, meets_free=(r["free 2 deg"] >= R_F) if pd.notna(r["free 2 deg"]) else False, meets_turn=r["turn under load"] >= R_T))
fam = pd.DataFrame(rows); fam["meets"] = fam.meets_braced.astype(int) + fam.meets_free.astype(int) + fam.meets_turn.astype(int)
fam.to_csv(TAB / "story_families.csv", index=False)
pier = fam[fam.role == "pier"]
print(fam[["build", "standing", "braced_lb", "free2_lb", "turn_lb", "meets"]].to_string(index=False))

COL = {"recommended": "#1a7f37", "published": "#b35900", "earlier": "#8c959f", "reference": "#0b5cad"}
fig, axs = plt.subplots(1, 3, figsize=(13, 5.6), sharey=True)
order = pier.sort_values(["standing", "build"], key=lambda s: s.map({"published": 0, "reference": 1, "earlier": 2, "recommended": 3}) if s.name == "standing" else s)
y = np.arange(len(order))
for ax, (col, need, name) in zip(axs, (("braced_lb", R_B, "plumb and braced"), ("free2_lb", R_F, "standing free at 2 deg of lean"), ("turn_lb", R_T, "screw turned under load"))):
    v = order[col].fillna(0).values
    ax.barh(y, v, color=[COL[s] for s in order.standing], height=0.62)
    ax.axvline(need, color="k", lw=1, ls="--"); ax.text(need, len(order) - 0.35, f" needed: {need:,.0f} lb", fontsize=8, va="bottom")
    for yi, vi in zip(y, v):
        ax.text(vi, yi, f" {vi:,.0f}", va="center", fontsize=7.5, color="0.25", bbox=dict(fc="w", ec="none", pad=0.6, alpha=0.85), zorder=5)
    ax.set_title(name, fontsize=10); ax.set_xlabel("allowable, lb (first yield)"); ax.set_xlim(0, max(v.max(), need) * 1.22)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.set_ylim(-0.6, len(order) + 0.4)
axs[0].set_yticks(y); axs[0].set_yticklabels(order.build)
hs = []
for s, c in COL.items():
    if (order.standing == s).any():
        hs.append(Patch(fc=c, label=dz.STANDING[s]))
axs[2].legend(handles=hs, loc="lower right", fontsize=8, frameon=True, facecolor="w", edgecolor="none")
fig.suptitle("The pier jacks against the three demands of the worked house", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "STORY_demands.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## The load cases, drawn
# Schematics, not results: one small picture per kind of check, each named after the consideration in
# `osj/evidence.py` that records its method and what it leaves out.

# %%
STEEL, WOOD, PADC, RED = "#c9ced6", "#e6cfa5", "#d9b98a", "#c62828"


def jack(ax, lean=0.0, bend=0.0, ext=1.0, head_tilt=0.0, x0=0.0, buckle=0.0, shift=0.0):
    """A jack in elevation: pad, base plate, pipe, screw, head plate. `lean` tilts the whole jack (deg), `bend` bows
    the screw sideways, `buckle` bows pipe and screw, `head_tilt` turns the head (deg), `shift` moves the head sideways."""
    t = np.radians(lean); c, s = np.cos(t), np.sin(t)
    P = lambda x, z: (x0 + x * c + z * s, -x * s + z * c)
    poly = lambda pts, fc, **kw: ax.add_patch(Polygon([P(*p) for p in pts], closed=True, fc=fc, ec="k", lw=0.9, **kw))
    ax.add_patch(Rectangle((x0 - 1.3, -0.35), 2.6, 0.35, fc=PADC, ec="k", lw=0.9))
    poly([(-0.9, 0), (0.9, 0), (0.9, 0.12), (-0.9, 0.12)], STEEL)
    zs = np.linspace(0.12, 2.0, 12); bx = buckle * np.sin(np.pi * (zs - 0.12) / (3.4 - 0.12) / 1.0) * 0.6
    poly([(-0.28 + b, z) for b, z in zip(bx, zs)] + [(0.28 + b, z) for b, z in zip(bx[::-1], zs[::-1])], STEEL)
    top = bx[-1]
    poly([(-0.45 + top, 2.0), (0.45 + top, 2.0), (0.45 + top, 2.1), (-0.45 + top, 2.1)], STEEL)
    poly([(-0.22 + top, 2.1), (0.22 + top, 2.1), (0.22 + top, 2.3), (-0.22 + top, 2.3)], "#9aa3ad")
    z2 = np.linspace(2.3, 2.3 + 1.1 * ext, 10); u = (z2 - 2.3) / (1.1 * ext)
    sx = top + bend * u ** 2 + shift * u + buckle * np.sin(np.pi * (z2 - 0.12) / (3.4 - 0.12)) * 0.6 - (buckle * np.sin(np.pi * (2.0 - 0.12) / 3.28) * 0.6 if buckle else 0)
    poly([(-0.1 + a, z) for a, z in zip(sx, z2)] + [(0.1 + a, z) for a, z in zip(sx[::-1], z2[::-1])], "#aab2bc")
    hx, hz = sx[-1], z2[-1]; h = np.radians(head_tilt)
    hp = [(-0.75, 0), (0.75, 0), (0.75, 0.12), (-0.75, 0.12)]
    poly([(hx + a * np.cos(h) - b * np.sin(h), hz + a * np.sin(h) + b * np.cos(h)) for a, b in hp], STEEL)
    return P(hx, hz + 0.12), h


def beam(ax, at, tilt=0.0, w=3.2, d=0.7, off=0.0):
    x, z = at; h = tilt
    pts = [(-w / 2 + off, 0), (w / 2 + off, 0), (w / 2 + off, d), (-w / 2 + off, d)]
    ax.add_patch(Polygon([(x + a * np.cos(h) - b * np.sin(h), z + a * np.sin(h) + b * np.cos(h)) for a, b in pts], closed=True, fc=WOOD, ec="k", lw=0.9))


def arrow(ax, p, q, txt="", **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=RED, lw=1.6, **kw))
    if txt:
        ax.text(q[0] + (0.12 if q[0] >= p[0] else -0.12), (p[1] + q[1]) / 2, txt, color=RED, fontsize=8, ha="left" if q[0] >= p[0] else "right", va="center")


CASES = [
    ("plumb", "1. Plumb and braced", "load straight down the screw: bearing on wood, plates, threads, welds, the screw as a column", ("hand", "wood", "plates_fe")),
    ("lean", "2. Standing free, leaning", "the jack rocks on its base and its head; the lean it tips at falls as load rises", ("freestanding", "push_fe", "sway")),
    ("ecc", "3. Head off the screw's line", "a beam that bears off center bends the screw where it leaves the nut", ("screw_fe", "hand")),
    ("buckle", "4. Buckling", "long screw or long body: the whole jack bows before the steel yields", ("buckle_fe", "tall")),
    ("slope", "5. Sloping beam", "a welded head must follow the beam's slope by bending the screw; a loose or rocker head turns instead", ("slope", "rocker")),
    ("push", "6. Pushed sideways", "wind, a bumped beam, uneven lifting: sideways load at the head", ("push_fe", "freestanding")),
    ("plate", "7. Plates in bending", "cap plate over the pipe, base plate on its pad, head plate under the beam", ("plates_fe", "hand")),
    ("turn", "8. Screw turned under load", "threads wear and gall, torque twists the screw; hold-only screws fail this one", ("hand",)),
]
fig, axs = plt.subplots(2, 4, figsize=(14, 8.4))
for ax, (cid, title, cap, _) in zip(axs.ravel(), CASES):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.4, 2.6); ax.set_ylim(-0.6, 5.4); ax.set_title(title, fontsize=10, loc="left")
    if cid == "plumb":
        top, _ = jack(ax); beam(ax, top); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.75), "P")
    elif cid == "lean":
        top, _ = jack(ax, lean=7); beam(ax, (top[0], top[1] + 0.02)); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.75), "P")
        ax.plot([0, 0], [0, 4.2], ls=":", color="0.4", lw=0.8); ax.add_patch(Arc((0, 0), 5.5, 5.5, angle=90, theta1=-7, theta2=0, color="0.3", lw=0.8)); ax.text(-1.5, 3.2, "lean from plumb", fontsize=8, color="0.3")
    elif cid == "ecc":
        top, _ = jack(ax, bend=0.22); beam(ax, top, off=0.5); arrow(ax, (top[0] + 0.5, 5.2), (top[0] + 0.5, top[1] + 0.75), "P, off center")
        ax.annotate("bending here", (0.1, 2.35), xytext=(-2.3, 2.9), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
    elif cid == "buckle":
        top, _ = jack(ax, buckle=0.55, ext=1.0); beam(ax, top); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.75), "P")
        ax.annotate("bows sideways", (0.45, 1.5), xytext=(1.0, 1.0), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
    elif cid == "slope":
        top, h = jack(ax, bend=0.16, head_tilt=6); beam(ax, top, tilt=np.radians(6)); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.85), "P")
        ax.text(-2.3, 4.6, "beam's underside\nslopes", fontsize=8, color="0.3")
    elif cid == "push":
        top, _ = jack(ax, bend=0.3); beam(ax, top); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.75), "P"); arrow(ax, (top[0] - 2.2, top[1] + 0.35), (top[0] - 1.65, top[1] + 0.35)); ax.text(top[0] - 2.3, top[1] + 0.6, "H", color=RED, fontsize=8)
    elif cid == "plate":
        ax.add_patch(Rectangle((-1.6, 0.3), 3.2, 0.5, fc=PADC, ec="k", lw=0.9)); ax.text(0, 0.05, "wood pad: pressure highest under the pipe", ha="center", fontsize=7.5, color="0.3")
        xs = np.linspace(-1.3, 1.3, 30); sag = 0.16 * (np.abs(xs) / 1.3) ** 2
        ax.add_patch(Polygon(list(zip(xs, 0.8 + sag)) + list(zip(xs[::-1], 0.95 + sag[::-1])), closed=True, fc=STEEL, ec="k", lw=0.9))
        ax.add_patch(Rectangle((-0.4, 0.95), 0.8, 2.2, fc=STEEL, ec="k", lw=0.9)); ax.add_patch(Rectangle((-0.28, 0.95), 0.56, 2.2, fc="w", ec="k", lw=0.6))
        arrow(ax, (0, 4.6), (0, 3.25), "P"); ax.annotate("plate bends up\nat its edges", (1.2, 1.05), xytext=(1.0, 2.2), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
    elif cid == "turn":
        top, _ = jack(ax); beam(ax, top); arrow(ax, (top[0], 5.2), (top[0], top[1] + 0.75), "P")
        ax.add_patch(Arc((0, 2.2), 1.5, 0.5, theta1=200, theta2=520, color=RED, lw=1.6)); ax.text(0.85, 2.2, "torque on the nut", color=RED, fontsize=8, va="center")
    ax.text(-2.4, -0.55, "\n".join(re.findall(r".{1,46}(?:\s|$)", cap)), fontsize=7.8, va="top", color="0.2")
fig.suptitle("What each kind of check is about (schematic; the screw's bend and the lean are drawn many times too large)", fontsize=11)
fig.tight_layout(rect=(0, 0.04, 1, 0.96)); fig.savefig(FIG / "STORY_cases.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Page

# %%
pub = pier[pier.standing == "published"]; ear = pier[pier.standing == "earlier"]; rec = pier[pier.standing == "recommended"]
names = lambda d: ", ".join(d.build)
srcs = ", ".join(sorted({s.split(" (")[0] for s in fam[fam.standing == "published"].source}))
cid_ok = {c["id"]: c for c in evd.C} if isinstance(evd.C, (list, tuple)) else {k: dict(v, id=k) for k, v in evd.C.items()}
link = lambda ids: ", ".join(f"[{cid_ok[i].get('name', i)}](evidence.md)" for i in ids if i in cid_ok) or "[what was checked](evidence.md)"
L = ["# How the designs got here", "",
     "Made by `analysis/24_story.py` from the decision table, the ranking and the evidence record. Calculated, not tested.", "",
     "## From free plans to the builds on these pages", "",
     f"**1. The plans people already use.** The work began with screw-jack plans that are free to read: {srcs}. Each was modeled as written, "
     "with every assumption the source leaves open listed on its design sheet "
     f"([decision table](decision_table.md)). Against the three demands of the [worked house](mcilhenny.md) (carry {lb(R_B)} plumb and braced, {lb(R_F)} standing free at 2 deg of lean, "
     f"and turn the screw under {lb(R_T)}), the published pier jacks ({names(pub)}) meet "
     f"{rng(pub.meets.min(), pub.meets.max())} of the three" + ("; none meets all three. " if pub.meets.max() < 3 else ". ")
     + f"Braced, they carry {lb(pub.braced_lb.min())} to {lb(pub.braced_lb.max())}; their screws can be turned under {lb(pub.turn_lb.min())} to {lb(pub.turn_lb.max())}.", "",
     "What goes wrong in them, in the order it showed up:", "",
     "- **The screw is not for turning under load.** A structural bolt in a plain nut wears and galls; these jacks hold a load a bottle jack lifted, they do not lift it.",
     "- **Thin plates.** A 1/4 in head or base plate yields in bending, or crushes the wood under a small bearing area, long before the pipe or the screw is used up.",
     "- **Nothing stops the head moving sideways.** A swivel or a bare nut under the beam lets the jack rock; standing free it tips at a few degrees of lean.",
     "- **Long screws.** Capacity falls quickly with the length of screw showing above the nut.", "",
     f"**2. First repairs.** The earlier proposals ({names(ear)}) kept the published layouts and fixed one weak point each: a wider, thicker base, a welded head plate along the beam, a guided Acme screw. "
     f"{'Each meets' if ear.meets.min() == ear.meets.max() else 'They meet'} {rng(ear.meets.min(), ear.meets.max())} of the three demands and cost more than the builds that followed, so they stay in the tables as the record of what was tried.", "",
     f"**3. A search, then the recommended builds.** With the limits known, the parts were chosen by a search over stock sizes ([optimization](optimization.md)): "
     f"{names(rec)} " + ("meet all three demands. " if rec.meets.min() == 3 else f"meet {rng(rec.meets.min(), rec.meets.max())} of the three demands. ") + "C1 and C1A are the cost builds, S1 the strength build. "
     "The same parts were then rearranged for jobs a pier jack cannot do: X1 and X2 for a 5 in gap, J1 and J1-C for one joist, TC and TS for tall lifts, "
     "rocker and loose heads for sloping wood ([head options](head_options.md)).", "",
     "![the three demands](../results/figs/STORY_demands.png)", "",
     "Bars: allowable load at first yield from the hand checks. Dashed line: what the worked house needs. Colors: where the build stands.", "",
     "| build | standing | from | plumb and braced | standing free at 2 deg | screw turned under load | demands met |", "|---|---|---|---|---|---|---|"]
for r in pier.sort_values("meets").itertuples():
    L.append(f"| [{r.build}](portfolio/{r.build}.md) | {r.standing_words} | {r.source} | {lb(r.braced_lb)} | {lb(r.free2_lb) if pd.notna(r.free2_lb) else '-'} | {lb(r.turn_lb)} | {r.meets} of 3 |")
L += ["", "## The load cases, in pictures", "",
      "Each recommended build was taken through the same list of questions. The pictures show what each question is about; the links go to the method, its assumptions and what it leaves out.", "",
      "![load cases](../results/figs/STORY_cases.png)", "",
      "| case | what it asks | where the method and the results are |", "|---|---|---|"]
PAGE = {"plumb": "[decision table](decision_table.md), [design sheets](decision_table.md)", "lean": "[findings](findings.md), [solid cases](solid_cases.md)", "ecc": "[solid cases](solid_cases.md)",
        "buckle": "[findings](findings.md), [tall lifts](tall_lifts.md)", "slope": "[head options](head_options.md)", "push": "[solid cases](solid_cases.md)",
        "plate": "[solid cases](solid_cases.md)", "turn": "[decision table](decision_table.md), [supplies: wrenches and lubricant](supplies.md)"}
for cid, title, cap, _ in CASES:
    L.append(f"| {title} | {cap} | {PAGE[cid]}; [what was checked for each build](evidence.md) |")
tools = [(p.read_text().splitlines()[0].lstrip("# ").strip(), p.name) for p in sorted((DOC / "tools").glob("*.md")) if p.name != "README.md"]
extra = [("Pads, packers and cribs: sizes and cut lists", "../site_kit.md"), ("Welded, rocker and loose heads", "../head_options.md"), ("Coring press for the hole under an X1 pad", "../coring_press.md"),
         ("Fabrication sheets, thread profiles and drill templates", "../fabrication.md")]
extra = [(t, u) for t, u in extra if (DOC / "tools" / u).resolve().exists()]
L += ["", "## Tools that go with the jacks", "", "| tool or fixture | page |", "|---|---|"]
L += [f"| {t} | [`tools/{n}`](tools/{n}) |" for t, n in tools] + [f"| {t} | [`{u[3:]}`]({u[3:]}) |" for t, u in extra]
(DOC / "story.md").write_text(dual("\n".join(L) + "\n")); print("wrote docs/story.md")

# %% [markdown]
# ## The tools block of the README

# %%
rm = ROOT / "README.md"; s = rm.read_text()
blk = ["<!-- TOOLS_START -->", "## Tools that go with the jacks", "", "| tool or fixture | page |", "|---|---|"]
blk += [f"| {t} | [`docs/tools/{n}`](docs/tools/{n}) |" for t, n in tools] + [f"| {t} | [`docs/{u[3:]}`](docs/{u[3:]}) |" for t, u in extra]
blk += ["", "How the designs got from published plans to these builds, with the load cases drawn: [`docs/story.md`](docs/story.md).", "<!-- TOOLS_END -->"]
if "<!-- TOOLS_START -->" in s:
    s = re.sub(r"<!-- TOOLS_START -->.*?<!-- TOOLS_END -->", lambda m: "\n".join(blk), s, flags=re.S)
else:
    s = s.replace("## Which design is safe where", "\n".join(blk) + "\n\n## Which design is safe where", 1)
rm.write_text(s); print("README tools block written")
