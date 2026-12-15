# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 22 - Guide: the builds, the tools that go with them, and how they are used together
# Run from the repo root:  `python analysis/22_guide.py`   (after 21, T03 and T04; reads their tables, runs no solver)
# Writes `docs/guide.md`, the notice at the top of `README.md`, `results/tables/guide_builds.csv`, `results/figs/GUIDE_setup.png` and `results/figs/GUIDE_pick.png`.

# %%
import sys, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from osj.units import dual
from osj import designs as dz, kit, notes, tall
TAB, TOOLS, FIG, DOC = ROOT / "results/tables", ROOT / "results/tools", ROOT / "results/figs", ROOT / "docs"
rd = lambda p: pd.read_csv(p)
lb = lambda x: f"{float(x):,.0f} lb"
usd = lambda x: f"${float(x):,.2f}"

dec = rd(TAB / "decision_table.csv").set_index("variant")
rank = rd(TAB / "ranking.csv").set_index("design")
costq = rd(TAB / "cost_by_quantity.csv").set_index("design")
fit = rd(TAB / "low_clearance_fit.csv")
joist = rd(TAB / "joist_capacity.csv").set_index("design")
ctall = rd(TAB / "cost_tall.csv")
tslope = rd(TAB / "tall_slope.csv").set_index("build")
slope = rd(TAB / "head_slope_limits.csv")
rock = rd(TAB / "head_rocker_slope.csv")
pads = rd(TAB / "kit_pads.csv")
kcribs = rd(TAB / "kit_cribs.csv")
cribs = rd(TOOLS / "crib_builds.csv")
shores = rd(TOOLS / "shores.csv")
sbuild = rd(TOOLS / "shore_builds.csv")
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
HOLD, TURN, BRACED = dem["free_required_lb"], dem["turn_required_lb"], dem["braced_required_lb"]

# %% [markdown]
# ## The builds this guide suggests

# %%
TALL_FT = 8
SITUATION = {
    "X1": "gap under the beam too small for a pier jack", "X2": "the same gap, more load",
    "C1A": "pier, ordinary crawl space", "C1": "pier, ordinary crawl space, hardware-store thread", "S1": "pier, heavy or free-standing",
    "J1": "one sagging joist", "J1-C": "one joist, made from C1 stock",
    "TC": f"wall plate or upper beam, {TALL_FT} ft up", "TS": f"the same height, more load"}
rows = []
for k in ["X1", "X2", "C1A", "C1", "S1", "J1", "J1-C", "TC", "TS"]:
    if k in ("TC", "TS"):
        c = ctall[(ctall.design == k) & (ctall["height, ft"] == TALL_FT)].iloc[0]
        rows.append(dict(build=k, use=SITUATION[k], braced=c["allowable held at both ends, lb"], free2=0.0, turn=np.nan, each10=c["10: each, $"], weight=c["weight, lb"]))
    else:
        d = dec.loc[k]
        each = joist.loc[k, "each in a batch of 10, $"] if k in joist.index else costq.loc[k, "10 jacks: each, $"]
        wt = joist.loc[k, "weight, lb"] if k in joist.index else costq.loc[k, "weight, lb"]
        rows.append(dict(build=k, use=SITUATION[k], braced=d["braced_plumb"], free2=d["free 2 deg"], turn=d["turn under load"], each10=each, weight=wt))
B = pd.DataFrame(rows); B.to_csv(TAB / "guide_builds.csv", index=False)
print(B.to_string(index=False))

# %% [markdown]
# ## Figure: allowable load of each build against the worked house's demands

# %%
INK, MUTED, C_BR, C_FR = "#1f2328", "#6b7280", "#3b6ea8", "#d98324"
fig, ax = plt.subplots(figsize=(9.2, 4.6))
y = np.arange(len(B))[::-1]
ax.barh(y + 0.2, B.braced, 0.36, color=C_BR, label="plumb, top held sideways")
ax.barh(y - 0.2, B.free2, 0.36, color=C_FR, label="standing free, 2 deg lean")
for yi, r in zip(y, B.itertuples()):
    ax.text(r.braced + 150, yi + 0.2, f"{r.braced:,.0f}", va="center", fontsize=8, color=INK)
    ax.text(r.free2 + 150, yi - 0.2, f"{r.free2:,.0f}" if r.free2 else "do not stand free", va="center", fontsize=8, color=INK)
for v, t in ((HOLD, "one pier,\nlifting"), (TURN, "leading\nthe lift"), (BRACED, "neighbors\nunloaded")):
    ax.axvline(v, color=MUTED, lw=1, ls=(0, (4, 3)), zorder=0); ax.text(v, len(B) - 0.3, t, ha="center", va="bottom", fontsize=7.5, color=INK, bbox=dict(fc="white", ec="none", pad=1.5))
ax.set_yticks(y); ax.set_yticklabels(B.build); ax.set_ylim(-0.6, len(B) + 0.55)
ax.set_xlabel("allowable load at first yield, lb (1,000 lb = 4.45 kN)"); ax.set_xlim(0, B.braced.max() * 1.12)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0); ax.grid(axis="x", color="#e5e7eb", lw=0.6); ax.set_axisbelow(True)
ax.legend(loc="lower right", frameon=False, fontsize=8.5)
fig.tight_layout(); fig.savefig(FIG / "GUIDE_pick.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Figure: one pier during a lift, with every piece in place

# %%
WOOD1, WOOD2, STEEL, BLOCK = "#e6cfa0", "#f1e6cf", "#c9ccd1", "#d7d3cc"
j = dz.BY_KEY["C1A"]; H = float(dec.loc["C1A", "height_in"])
padB = kit.PAD_B; pad_t = sum(l.t for l in padB.layers); pk_t = kit.PACKER.t
cr = kit.CRIB_SHORT; W4 = cr.layer_t; Lc = cr.length
beam_d = tall.BEAM_DEPTH if isinstance(tall.BEAM_DEPTH, (int, float)) else 5.5
z_beam = pad_t + H + pk_t                                              # underside of the beam
n_lay = int((z_beam - cr.base.t) // W4)                                # crib layers that fit under the beam
gap = z_beam - cr.base.t - n_lay * W4
fig, ax = plt.subplots(figsize=(10, 3.9))
ax.add_patch(plt.Rectangle((-58, -6), 122, 6, fc="#efe9df", ec="none")); ax.plot([-58, 64], [0, 0], color=INK, lw=1)
ax.add_patch(plt.Rectangle((-58, z_beam), 122, beam_d, fc=WOOD1, ec=INK))                       # beam
nb = int(z_beam // 8)                                                                           # old pier: 8 in blocks, then a wood cap to the beam
for k_ in range(nb):
    ax.add_patch(plt.Rectangle((-52, k_ * 8), 16, 8, fc=BLOCK, ec=INK, lw=0.7))
ax.add_patch(plt.Rectangle((-52, nb * 8), 16, z_beam - nb * 8, fc=WOOD2, ec=INK, lw=0.7))
x0 = 0.0                                                                                         # jack
ax.add_patch(plt.Rectangle((x0 - 13.5, 0), 27, pad_t / 2, fc=WOOD1, ec=INK)); ax.add_patch(plt.Rectangle((x0 - 12, pad_t / 2), 24, pad_t / 2, fc=WOOD2, ec=INK))
ax.add_patch(plt.Rectangle((x0 - 2, pad_t), 4, 0.375, fc=STEEL, ec=INK)); ax.add_patch(plt.Rectangle((x0 - 1.19, pad_t + 0.375), 2.38, H * 0.62, fc=STEEL, ec=INK))
ax.add_patch(plt.Rectangle((x0 - 0.62, pad_t + H * 0.62), 1.24, H * 0.38 - 0.375, fc="#9aa0a8", ec=INK)); ax.add_patch(plt.Rectangle((x0 - 1.1, pad_t + H * 0.62), 2.2, 2.0, fc=STEEL, ec=INK))
ax.add_patch(plt.Rectangle((x0 - 3, pad_t + H - 0.375), 6, 0.375, fc=STEEL, ec=INK)); ax.add_patch(plt.Rectangle((x0 - 4, pad_t + H), 8, pk_t, fc=WOOD2, ec=INK))
xc = 34.0                                                                                        # crib
ax.add_patch(plt.Rectangle((xc - cr.base.width / 2, 0), cr.base.width, cr.base.t, fc=WOOD1, ec=INK))
cc = (cr.usable_width - W4) / 2
for k_ in range(n_lay):
    z = cr.base.t + k_ * W4
    if k_ % 2 == 0:
        ax.add_patch(plt.Rectangle((xc - Lc / 2, z), Lc, W4, fc=WOOD1, ec=INK))
    else:
        for sg in (-1, 1): ax.add_patch(plt.Rectangle((xc + sg * cc - W4 / 2, z), W4, W4, fc=WOOD2, ec=INK))


def call(n, xy, xt):
    ax.annotate(str(n), xy, xt, ha="center", va="center", fontsize=9, color="white", bbox=dict(boxstyle="circle,pad=0.25", fc=INK, ec="none"),
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))


call(1, (-44, z_beam * 0.5), (-56, z_beam * 0.5 + 8)); call(2, (x0 + 10, pad_t * 0.5), (x0 + 19, -3.4)); call(3, (x0 + 1.2, pad_t + H * 0.35), (x0 - 13, pad_t + H * 0.4))
call(4, (x0 + 3.5, pad_t + H + pk_t * 0.5), (x0 + 13, pad_t + H - 3.5)); call(5, (xc + 6, cr.base.t + n_lay * W4 * 0.5), (xc + 22, cr.base.t + n_lay * W4 * 0.5))
call(6, (xc, z_beam - gap * 0.5), (xc + 22, z_beam - 2.5)); call(7, (-20, z_beam + beam_d * 0.5), (-20, z_beam + beam_d + 5))
ax.set_xlim(-60, 66); ax.set_ylim(-6.5, z_beam + beam_d + 8); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("One pier during a lift: C1A on a double pad, a short crib beside it", fontsize=10, color=INK)
fig.tight_layout(pad=0.3); fig.savefig(FIG / "GUIDE_setup.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## The page

# %%
P = lambda k: f"[{k}](portfolio/{k}.md)"
c6 = slope[slope.load_lb == BRACED]; c3 = slope[slope.load_lb == HOLD]
dry = rock[(rock.bar == "dry")]; dry_ok = dry.slope_at_first_yield_deg.isna().all(); dry_run = dry.slope_run_deg.min()
padA_psf = pads[(pads["pad"] == "A") & (pads.load_lb == HOLD)].soil_psf.max(); padB_psf = pads[(pads["pad"] == "B") & (pads.load_lb == BRACED)].soil_psf.max()
soil = pads.limit_psf.iloc[0]
x1, x2 = fit.iloc[0], fit.iloc[1]
maker = shores[shores.build.str.contains("12 in apart")].set_index("height_ft"); single = shores[shores.build == "single post"].set_index("height_ft")


oth = rd(TAB / "head_slope_low_gap_joist.csv") if (TAB / "head_slope_low_gap_joist.csv").exists() else pd.DataFrame()
other_rows = "\n".join(f"| {'loose head' if r.head_type.startswith('loose') else 'channel head'}, {P(r.jack)} | "
                       f"{f'{r.rated_first_yield_deg:.2f} deg' if r.rated_first_yield_deg == r.rated_first_yield_deg else f'no yield up to {r.slope_run_deg:g} deg'} | {lb(r.load_lb)} |" for r in oth.itertuples())


def build_row(r):
    k = r.build
    free = lb(r.free2) if r.free2 else "none: hold both ends"
    turn = lb(r.turn) if r.turn == r.turn else "see its page"
    return f"| {P(k)} | {r.use} | {lb(r.braced)} | {free} | {turn} | {r.weight:.1f} lb ({r.weight * 0.45359:.1f} kg) | {usd(r.each10)} |"


gallery = ["| | | |", "|:-:|:-:|:-:|"]
keys = list(B.build)
for i in range(0, len(keys), 3):
    gallery.append("| " + " | ".join(f'<img src="portfolio/img/{k}_views.png" width="250"><br>{P(k)}: {dz.BY_KEY[k].title.split(":")[0]}' for k in keys[i:i + 3]) + " |")

crib_rows = "\n".join(f"| {r.crib}, {r.layers} layers | {r.height_in:g} in | {lb(r.allowable_lb)} | {r.side_share * 100:.0f} % of the load | {usd(r.priced_usd)} plus two 2x12 |" for r in cribs.itertuples())
shore_rows = "\n".join(f"| {r.shore_ft} ft | {r.reach_min_in:g} to {r.reach_max_in:g} in | {lb(r.allowable_lb)} | {lb(single.loc[r.shore_ft, 'allowable_lb'])} | {usd(r.total_usd)} |" for r in sbuild.itertuples())
tall_rows = "\n".join(f"| {P(k)} | {lb(tslope.loc[k].iloc[2])} | {lb(tslope.loc[k].iloc[3])} | {lb(tslope.loc[k].iloc[5])} | {lb(tslope.loc[k].iloc[6])} | {lb(tslope.loc[k].iloc[7])} |" for k in ("TC", "TS"))

page = f"""# Guide: which jack, which tools beside it, and how they work together

> {notes.DISCLAIMER}

This page is the way in. It walks through one lift at one pier, names the piece used at each point, gives the
figure that limits it and links the page where that figure is worked out. Every number is read from a table in
`results/` and every load is a first-yield allowable for code-minimum material; where a collapse load is shown on
a linked page it is margin, never a load to use.

![One pier during a lift](../results/figs/GUIDE_setup.png)

| | piece | what it is for | page |
|---|---|---|---|
| 1 | the old pier | stays in place while the beam is lifted beside it | [worked house](mcilhenny.md) |
| 2 | pad | spreads the jack's load on the ground | [pads, packers and cribs](site_kit.md) |
| 3 | jack | lifts by its screw, then holds | [design portfolio](portfolio/README.md) |
| 4 | packer, or a rocker head | wood between the head plate and the beam; the rocker head follows a sloping beam | [site kit](site_kit.md), [head options](head_options.md) |
| 5 | crib | stands beside the jack and takes the beam if anything lets go | [cribs](tools/cribs.md) |
| 6 | the gap above the crib | kept under one layer by adding a layer as the beam rises | [cribs](tools/cribs.md) |
| 7 | the beam | its weight, depth, wetness and the slope of its underside set most limits | [worked house](mcilhenny.md) |

## 1. Know the load before choosing anything

The worked house is 24 ft wide with piers at 6 or 8 ft ([`mcilhenny.md`](mcilhenny.md) section 2). Its three demands
on a jack are used on every page:

| demand | load | when |
|---|---|---|
| holding | {lb(HOLD)} | one pier's share while the house is lifted evenly |
| turning | {lb(TURN)} | the jack that leads the lift carries half as much again and its screw is turned under that |
| braced | {lb(BRACED)} | both neighbors unloaded: the most one jack can see, with the beam held sideways |

A different house needs its own three numbers; the method on that page is a tributary-area sum and takes a tape measure.

## 2. Pick the jack by the gap and the load

{chr(10).join(gallery)}

![Allowable load of each build against the three demands](../results/figs/GUIDE_pick.png)

| build | for | plumb, top held sideways | standing free at 2 deg lean | turn the screw under no more than | weight | each, batch of 10 |
|---|---|---|---|---|---|---|
{chr(10).join(build_row(r) for r in B.itertuples())}

- **Gap under about 10 in:** {P("X1")} starts from a {x1["gap it needs, in"]:g} in gap and {P("X2")} from {x2["gap it needs, in"]:g} in, each on a 2x12 pad with a
  hole in the ground under it for the screw ([`low_clearance.md`](low_clearance.md); the hole is made with the [coring press](coring_press.md)).
  Lift in stages: X jack, crib, then a pier jack once it fits.
- **Ordinary crawl space:** {P("C1A")}, {P("C1")} or {P("S1")}. These three meet all three demands of the worked house
  ([`ranking.md`](ranking.md)); the earlier as-published builds do not, and their pages say why ([`findings.md`](findings.md)).
- **One joist:** {P("J1")} or {P("J1-C")}, with a channel head that holds a single 2x. Each can be built with the head welded or loose
  (J1L, J1-CL): loose where the joist slopes at the jack, welded where the jack must stand without a brace ([`head_options.md`](head_options.md#loose-channel-head-for-the-joist-jacks-j1l-j1-cl)).
- **Above about 4 ft:** {P("TC")} (a 4x4 post on a screw foot) or {P("TS")} (telescoping pipe). A tall jack does not stand on its own
  at any load: both ends are held sideways ([`tall_lifts.md`](tall_lifts.md) sections 3 and 4).

"Standing free" means the jack is the only thing keeping the beam from moving sideways. With the house still on its other
piers or on cribs the first column applies; [`site_kit.md`](site_kit.md) says what counts as held.

## 3. Look at the underside of the beam: welded head or rocker head

An old beam is rarely level. A head plate welded to the screw has to follow the beam's slope by bending the screw.

![Welded head and rocker head](../results/figs/ROCKER_head.png)

| head | slope it follows before the screw first yields | at |
|---|---|---|
| welded, C1 / C1A / S1 | {c6.slope_at_first_yield_deg.min():.2f} to {c6.slope_at_first_yield_deg.max():.2f} deg | {lb(BRACED)} |
| welded, C1 / C1A / S1 | {c3.slope_at_first_yield_deg.min():.2f} to {c3.slope_at_first_yield_deg.max():.2f} deg | {lb(HOLD)} |
| rocker, bar left dry | {"no yield up to " + f"{dry_run:g} deg, the end of the runs" if dry_ok else "see the page"} | both loads |
{other_rows}

A quarter of a degree is 1/16 in over 12 in (1.3 mm over 305 mm): a welded head wants a level beam or a tapered packer.
The low-gap jacks have a loose head plate that rocks on a nut; the joist jacks' channel head is welded and behaves like the welded plate, unless it is built loose (J1L, J1-CL): then the screw
does not yield under a joist's ordinary load in the slopes that were run, and at the full rating its limit is close to the welded one's.
The rocker head is a top plate lagged to the beam that turns on a 1 in bar; pieces, build steps, use steps and checks are in
[`head_options.md`](head_options.md). For the tall builds the same question is answered as a lower allowable:

| tall build, {TALL_FT} ft | on its page | level beam | 0.5 deg | 1 deg | 2 deg |
|---|---|---|---|---|---|
{tall_rows}

## 4. Under the jack: pads. On top: a packer

- A single 2x12 pad under an X jack puts up to {padA_psf:,.0f} psf on the ground at {lb(HOLD)}; the double pad keeps it to
  {padB_psf:,.0f} psf at {lb(BRACED)}, under the {soil:,.0f} psf that page takes for the soil. Sizes and cut lists: [`site_kit.md`](site_kit.md).
  On softer ground, Houston's clay among it, the ground can give out before any tool: the load each pad, crib, carriage, shore and raker can be used at on
  five soils, and the pad each McIlhenny load needs, are on [`soil.md`](soil.md).
- The packer is a 2x6 flat between the head plate and the beam. No more than {kit.MAX_LOOSE_SHIMS} loose {kit.inch(kit.SHIM)} shims; past that, a 2x flat.
- Wet lumber crushes sooner than dry. The wet rows are on [`low_clearance.md`](low_clearance.md) and [`solid_cases.md`](solid_cases.md).

## 5. Beside the jack: a crib

A jack lifts; a crib holds. The crib goes up before the lift starts and gains a layer for each {kit.CRIB_SHORT.layer_t:g} in of rise, so the
beam never has more than one layer to fall. It is no taller than {kit.CRIB_HEIGHT_RATIO:g} times its usable width.

![Crib and seat](../results/figs/T04_crib.png)

| crib | height | allowable | side force that starts to move it | 4x4 lumber |
|---|---|---|---|---|
{crib_rows}

When a jack has to stand on a crib it stands on a 6 x 6 x 3/8 steel seat over the crossings, never between them.
Keep every jack snug and the crib within a shim of the beam: what a jack sees when load arrives suddenly, and what each build has in hand for it, is in
[`step_load.md`](step_load.md).
Cut list, build and use steps, and the solid-model checks: [`tools/cribs.md`](tools/cribs.md).

## 6. Holding something higher: timber shores

To hold a ledger, a wall plate or a beam for days, a 4x4 post is cheaper than a jack. Two posts lapped and clamped
adjust in length but carry less than one post, because the load steps sideways at the lap:

![Lapped shore](../results/figs/T03_shore.png)

| shore | reach | allowable, lapped and clamped | one 4x4 of the same length | lumber and clamps |
|---|---|---|---|---|
{shore_rows}

Cut list, clamp spacing, build and use steps: [`tools/shores.md`](tools/shores.md). A post that bears on the side grain of a
header or sole plate gets a post bearing plate ([`tools/cribs.md`](tools/cribs.md)).

## 7. What holds the rest together

| question | page |
|---|---|
| how much a nail or a lag holds, a nailed ledger, a brace's lag group | [`tools/fasteners.md`](tools/fasteners.md) |
| whether wedges back out, a post foot slides, a beam slides on its pier | [`tools/sliding.md`](tools/sliding.md) |
| lag screws through the jack's plate holes as bracing | [`mcilhenny.md`](mcilhenny.md) section 6 |
| which wrench, which grease, how hard the screw turns | [`supplies.md`](supplies.md), [`low_clearance.md`](low_clearance.md) section 3 |

## 8. One lift, start to finish

1. Work out the pier's three loads (section 1). Measure the gap and the slope of the beam's underside over 12 in.
2. Choose the jack from section 2 and the head from section 3. Check the row for your lumber: wet or dry, 2x or 4x.
3. Build the crib beside the pier first, on its 2x12 base, to within one layer of the beam ([`tools/cribs.md`](tools/cribs.md)).
4. Set the pad level, the jack plumb on it, the packer or rocker plate on the head. Check plumb with a level: the standing-free column of section 2 is for 2 deg of lean and falls quickly past it ([`decision_table.md`](decision_table.md)).
5. Lift a little at each pier in turn. The jack that leads carries the turning load of section 1; above the
   "turn the screw" figure of section 2, lift with a bottle jack beside it and run the nut up by hand.
6. Add a crib layer each {kit.CRIB_SHORT.layer_t:g} in. When the beam is at height, set it down on the crib or the new pier at once [OSHA].
7. Anything held high or for days goes on shores or tall jacks held at both ends (sections 2 and 6).

## 9. What stands behind the numbers

| layer | what it does | page |
|---|---|---|
| hand checks | closed-form limit states for every part: bearing, plate bending, threads, welds, buckling | [`methods.md`](methods.md), [`decision_table.md`](decision_table.md) |
| stability sweeps | lean, racking and tip-over of the jack on its base as a nonlinear stack model | [`findings.md`](findings.md) section 5 |
| solid finite elements | plates on wood, the screw in its nut, sloping beams, cribs and lapped shores with contact and yield | [`solid_cases.md`](solid_cases.md) |
| cross-checks | the same cases repeated in a second solver and in SolidWorks | [`cad_crosscheck.md`](cad_crosscheck.md), [`solidworks/`](../solidworks/README.md) |
| cost | every part priced at a named seller on a stated date | [`cost.md`](cost.md), [`supplies.md`](supplies.md) |

What was checked for each build, by which method, and what was not: [`evidence.md`](evidence.md).

Not done: no jack, crib or shore on these pages has been load-tested. What is assumed or left out is listed at the end of
[`findings.md`](findings.md), [`tall_lifts.md`](tall_lifts.md) and [`low_clearance.md`](low_clearance.md). Sources are in [`bibliography.md`](bibliography.md).
"""
(DOC / "guide.md").write_text(dual(page))
print("wrote docs/guide.md", len(page.splitlines()), "lines")

# %% [markdown]
# ## The same notice at the top of the README

# %%
import re
rm = ROOT / "README.md"; s = rm.read_text()
s2 = re.sub(r"<!-- DISCLAIMER_START -->.*?<!-- DISCLAIMER_END -->", lambda m: f"<!-- DISCLAIMER_START -->\n> {notes.DISCLAIMER}\n<!-- DISCLAIMER_END -->", s, flags=re.S)
rm.write_text(s2); print("README notice", "written" if "DISCLAIMER_START" in s else "markers missing")
