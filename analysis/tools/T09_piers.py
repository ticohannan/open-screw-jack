# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T09 - Permanent piers: block, pad, cap and shims
# Run from the repo root:  `python analysis/tools/T09_piers.py`  (after `28_geotech.py` and `09_mcilhenny.py`)
# Writes `docs/tools/piers.md`, `results/tools/pier_*.csv` and `results/figs/T09_pier.png`.
#
# What goes back under the beam when the jacks come out: a dry-stacked concrete block pier on a concrete pad sized for
# the soil, a solid cap, plates and a pair of shims. Limits of the block pier from the federal installation standard
# for manufactured homes [HUD-3285]; pad area from the soil cases (`osj/soil.py`); pad thickness as plain concrete.
# Formulas in `osj/tools/piers.py`. Calculated, not tested.

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from osj import soil as sl, kit
from osj.kit import inch, lbf, psf
from osj.plotstyle import use, MUTED, INK2
from osj.tools import piers as pr
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
dem = json.loads((ROOT / "results/tables/mcilhenny_demand.json").read_text())
P = dem["service_reaction_lb"]                     # a pier in service, with live load
S = sl.soils()
BLOCK_USD, CAP_USD = 2.36, 2.18                    # [HD-CMU], listing read 2026-12-15
usd = lambda v: f"${v:,.2f}"

# %% [markdown]
# ## Pad for each soil

# %%
LOADS = (4000.0, P, pr.SINGLE_LB)
prow = []
for s in S:
    for L_ in LOADS:
        d = pr.pad_for(L_, s.q_psf)
        prow.append(dict(soil=s.name, soil_key=s.key, q_psf=s.q_psf, load_lb=L_, side_in=d and d["side"], t_in=d and d["t"], t_need_in=d and d["t_need"],
                         soil_at_load_psf=d and d["soil_psf"], bags_80lb=d and d["bags"]))
pads = pd.DataFrame(prow); pads.to_csv(TAB / "pier_pads.csv", index=False)

# %% [markdown]
# ## Pier for each height

# %%
HEIGHTS = (12, 16, 20, 24, 30, 35, 40, 48)
hrow = []
for h in HEIGHTS:
    d = pr.pier(float(h), P)
    f = d.get("fill")
    hrow.append(dict(height_in=h, stack=d["stack"], blocks=d.get("blocks"), caps=d.get("caps"), gap_in=d.get("gap"),
                     fill="; ".join(f"{c} x {nm}" for nm, c in f[0]) if f else ("" if d["stack"] else d["why"]), shims_in=f[1] if f else float("nan"),
                     limit_lb=d.get("limit"), share=d.get("share"), blocks_usd=(d.get("blocks", 0) * BLOCK_USD + d.get("caps", 0) * CAP_USD) if d["stack"] else float("nan")))
hts = pd.DataFrame(hrow); hts.to_csv(TAB / "pier_heights.csv", index=False)

# %% [markdown]
# ## Drawing: the worked house's pier on the worst Houston clay

# %%
H_EX = 24.0
ex = pr.pier(H_EX, P); pad = pr.pad_for(P, sl.by_key()["hou_worst"].q_psf)
use()
fig, ax = plt.subplots(figsize=(7.5, 6.2))
z = 0.0
ax.add_patch(Rectangle((-pad["side"] / 2, -pad["t"]), pad["side"], pad["t"], fc="#c9ccd1", ec="k", lw=0.8))
for i in range(ex["courses"]):
    ax.add_patch(Rectangle((-pr.BLOCK[2] / 2, z), pr.BLOCK[2], pr.BLOCK[1], fc="#e3e5e8", ec="k", lw=0.8)); z += pr.BLOCK[1]
ax.add_patch(Rectangle((-pr.BLOCK[2] / 2, z), pr.BLOCK[2], pr.CAP_T, fc="#b8bcc4", ec="k", lw=0.8)); z_cap = z; z += pr.CAP_T
zf = z
for nm, c in ex["fill"][0]:
    t_ = dict((n_, t) for n_, t, _ in pr.FILL_PIECES)[nm]
    for _ in range(c):
        ax.add_patch(Rectangle((-pr.BLOCK[2] / 2, zf), pr.BLOCK[2], t_, fc="#c49a6c" if "plate" in nm else "#b8bcc4", ec="k", lw=0.8)); zf += t_
ax.add_patch(Rectangle((-3.0, zf), 6.0, ex["fill"][1], fc="#8c6239", ec="k", lw=0.8))
zb = zf + ex["fill"][1]
ax.add_patch(Rectangle((-2.75, zb), 5.5, 7.25, fc="#e7c79a", ec="k", lw=0.8))
ax.plot([-26, 26], [0, 0], color=MUTED, lw=1.0, ls="--")
xr = pr.BLOCK[2] / 2
lab = [("1 pad, cast concrete", (pad["side"] / 2 - 2, -pad["t"] / 2), (xr + 10, -pad["t"] - 3)), ("2 blocks, 8 x 8 x 16, cells up,\n   long side across the beam", (xr, pr.BLOCK[1]), (xr + 10, pr.BLOCK[1] - 3)),
       ("3 cap, 4 in solid block", (xr, z_cap + pr.CAP_T / 2), (xr + 10, z_cap + 0.5)),
       ("4 fill: solid block and plate", (xr, (z + zf) / 2), (xr + 10, (z + zf) / 2 + 1.5)), ("5 shims, a pair", (3.0, zf + ex["fill"][1] / 2), (xr + 10, zb + 4.0)),
       ("beam, seen from its end", (2.75, zb + 5.0), (xr + 10, zb + 9.0))]
for t, xy, xt in lab:
    ax.annotate(t, xy, xt, fontsize=8.5, color=INK2, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.set_xlim(-30, 50); ax.set_ylim(-pad["t"] - 6, zb + 13); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(f"Pier {H_EX:g} in high for {P:,.0f} lb on the worst Houston clay: pad {pad['side']:g} in square x {pad['t']:g} in", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T09_pier.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Write the page

# %%
k = lambda x: f"{x:,.0f}"
hw = sl.by_key()["hou_worst"]
L = ["# Permanent piers: block, pad, cap and shims", "",
     "Written by `analysis/tools/T09_piers.py`. Formulas: `osj/tools/piers.py`. Calculated, not tested.", "",
     "What goes back under the beam when the jacks come out. The pier is dry-stacked 8 x 8 x 16 concrete block on a cast concrete pad, with a solid cap, "
     "plates to fill the gap and a pair of shims. Its limits here are those of the federal installation standard for manufactured homes [HUD-3285] "
     "(Texas has the same pier in 10 TAC 80.23 [TX-TAC-80.23]). That standard is not written for a site-built house: a permanent foundation repair is the building department's "
     "and an engineer's call, and this page is the arithmetic to bring to them.", "",
     "## The pier", "",
     f"- **Single stack**, blocks with their cells vertical and their long side across the beam, less than {inch(pr.SINGLE_MAX_H)} high: {lbf(pr.SINGLE_LB)}.",
     f"- **Double stack**, two blocks a course, each course turned across the one below, for {pr.SINGLE_MAX_H:g} to {inch(pr.DOUBLE_MAX_H)}: {lbf(pr.DOUBLE_LB)}.",
     "- Mortar is not required by the standard. A solid cap spreads the load over the hollow blocks.",
     f"- The worked house's pier carries {lbf(P)} in service with live load ([`mcilhenny.md`](../mcilhenny.md)): {P / pr.SINGLE_LB:.2f} of a single stack.", "",
     "## The pad, by soil", "",
     f"A square pad of plain cast concrete, sized so the soil stays at its allowable ([`soil.md`](../soil.md)) and thick enough that the concrete beyond the block does not crack in bending "
     f"(tension kept to {pr.PHI_PLAIN:g} x 5 sqrt(f'c) with f'c = {pr.FC:,.0f} psi under {pr.LOAD_FACTOR:g} times the load, counting {pr.CAST_LOSS:g} in less than the pad's thickness because it is cast against soil [ACI318-PLAIN]). Bags are 80 lb bags of concrete mix at {pr.BAG_CUFT:g} cu ft a bag [QUIKRETE-1101].", "",
     "| soil | allowable | " + " | ".join(f"{lbf(L_)}" for L_ in LOADS) + " |", "|---|---|" + "---|" * len(LOADS)]
for s in S:
    cells = []
    for L_ in LOADS:
        r = pads[(pads.soil_key == s.key) & (pads.load_lb == L_)].iloc[0]
        cells.append(f"{r.side_in:g} in square x {r.t_in:g} in ({r.side_in * 25.4:.0f} x {r.t_in * 25.4:.0f} mm), {int(r.bags_80lb)} bag{'s' if r.bags_80lb > 1 else ''}" if pd.notna(r.side_in) else "larger than 42 in: spread the load over two piers")
    L.append(f"| {s.name} | {psf(s.q_psf)} | " + " | ".join(cells) + " |")
L += ["", f"The kit's wood pads ([`site_kit.md`](../site_kit.md)) are for lifting, not for leaving: treated wood in the ground lasts years, not the life of the house.", "",
      "## The stack, by height", "",
      f"Height from the top of the pad to the underside of the beam, for {lbf(P)}. Fill pieces are those the standard allows: 4 in and 2 in solid block, hardwood or treated plates no thicker "
      f"than 2 in nominal, then one pair of shims (nominal 4 x 6 x 1 wedges, driven from both sides) taking up no more than {inch(pr.SHIM_MAX)}.", "",
      "| height | stack | blocks | caps | fill between cap and beam | shims take up | limit | load / limit | blocks and caps |", "|---|---|---|---|---|---|---|---|---|"]
for r in hts.itertuples():
    L.append(f"| {inch(r.height_in)} | {r.stack} | {int(r.blocks)} | {int(r.caps)} | {r.fill or 'none'} | {r.shims_in:.3f} in ({r.shims_in * 25.4:.0f} mm) | {lbf(r.limit_lb)} | {r.share:.2f} | {usd(r.blocks_usd)} |")
L += ["", f"Block prices: 8 x 8 x 16 block {usd(BLOCK_USD)}, 4 x 8 x 16 solid block {usd(CAP_USD)} [HD-CMU]. Concrete mix, plates and shims not priced.", "",
      "![pier](../../results/figs/T09_pier.png)", "",
      f"## Cut list: one pier {H_EX:g} in high on the worst Houston clay", "",
      "| # | piece | size | count | where bought |", "|---|---|---|---|---|",
      f"| 1 | pad | cast concrete {inch(pad['side'])} square x {inch(pad['t'])}, formed {inch(pad['t'])} deep | {pad['bags']} bags of 80 lb concrete mix | Home Depot or a masonry yard (price not read) |",
      f"| 2 | block | 8 x 8 x 16 concrete block (ASTM C90) | {ex['blocks']} | Home Depot [HD-CMU] |",
      f"| 3 | cap | 4 x 8 x 16 solid concrete block | {ex['caps']} | Home Depot [HD-CMU] |"]
n_ = 4
for nm, c in ex["fill"][0]:
    L.append(f"| {n_} | fill | {nm}" + (", 8 x 16 in" if "plate" in nm else "") + f" | {c} | Home Depot or a lumber yard |"); n_ += 1
L += [f"| {n_} | shims | hardwood or treated wedges, nominal 4 x 6 x 1 | 2 | lumber yard, or cut from a treated 2x4 |", "",
      "## Build steps", "",
      f"1. With the beam on jacks ([`lift_plan.md`](lift_plan.md)), dig to firm undisturbed soil at the pier's place, at least the pad's size, bottom level. Do not set a pad on fill or on roots.",
      f"2. Form and cast the pad ({inch(pad['side'])} square x {inch(pad['t'])} on the worst Houston clay; the table above for other soils), top level and troweled flat. Keep it damp and let it cure {pr.CURE_DAYS} days before loading it (the mix reaches the strength taken here at 7 days [QUIKRETE-1101]).",
      "3. Stack the blocks dry, cells up, long side across the beam, each bearing fully on the one below. No block that rocks: rub its bed or change it.",
      "4. Set the solid cap, then the fill pieces, largest at the bottom.",
      "5. Drive the pair of shims in from both sides until tight under the beam, keeping them within the cap's edges and no more than 1 in high together.",
      "6. Let the jacks down a quarter turn at a time until the pier carries the beam; check the shims are still tight, then take the jacks out.", "",
      "## Use steps (looking after it)", "",
      "1. After the first wet season and the first dry one, check each pier: shims tight, blocks not cracked or leaning, pad not tilted. Clay near here moves with water ([`soil.md`](../soil.md)).",
      "2. Re-shim with the beam on a jack, never by driving wedges against a loaded pier.",
      "3. Keep roof water and plumbing leaks away from the pads.", "",
      "## Leaving a screw jack in place", "",
      "- A jack of this repo left under a beam is a steel post with a thread in it. Its rating does not change with time (first yield; [`decision_table.md`](../decision_table.md)), but the things around it do.",
      "- It must stand on a concrete pad sized as above, not on the wood kit pad, and be painted or galvanized against rust in a crawlspace.",
      "- Lock the screw: a jam nut run down hard, or the nut tack-welded to the screw once the height is final.",
      "- A jack that stands free relies on the load to stay put ([`step_load.md`](../step_load.md)); fix its head to the beam and its base to the pad if it stays.",
      "- Many building departments require adjustable steel columns to be listed products with the adjustment disabled*: ask before leaving a shop-built jack as a permanent support.", "",
      "## Checks", "",
      f"- Pad area: the soil pressure at the load is at or under the allowable in every row (largest {max((r.soil_at_load_psf / r.q_psf) for r in pads.dropna(subset=['side_in']).itertuples()):.2f} of it).",
      f"- Pad thickness: the thickness needed is {pads.t_need_in.min():.1f} to {pads.t_need_in.max():.1f} in across the table; every pad is the next stock form depth up.",
      f"- Stack: heights of {hts.height_in.min()} to {hts.height_in.max()} in fill to within the 1 in the shims may take ({int(hts.fill.notna().sum())} of {len(hts)} heights).", "",
      "## Limits", "",
      "- The block limits are a standard for manufactured homes, used as a rule of thumb for a house. Block prices are a national listing, not a Houston shelf price.",
      "- No sideways load on the pier (wind on a house standing on dry-stacked piers is carried elsewhere), no frost depth (none in Houston), no flood scour.",
      "- Old piers left in place are not checked here: their pads are usually the unknown ([`soil.md`](../soil.md), piers on soft ground)."]
(DOC / "piers.md").write_text("\n".join(L) + "\n")
print("wrote docs/tools/piers.md")
