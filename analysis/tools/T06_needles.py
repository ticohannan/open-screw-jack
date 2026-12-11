# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T06 - Needle beams under a wall
# Run from the repo root:  `python analysis/tools/T06_needles.py`
# Writes `docs/tools/needles.md`, `results/tools/needle_*.csv` and `results/figs/T06_needle.png`.
#
# A needle is a timber passed under a wall, square to it, and carried by a jack outside and a jack inside, so the
# beam or sill under the wall can be taken out. Calculated, not tested. Formulas in `osj/tools/needles.py`; the wall's
# line loads are those of `osj/house.py`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from osj import kit, house, cost
from osj.drawings import frac
from osj.plotstyle import use, SERIES, MUTED, INK2
from osj.tools.fmt import lb as lbf, din
from osj.tools import needles as nd
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
TAB.mkdir(parents=True, exist_ok=True); DOC.mkdir(parents=True, exist_ok=True)
MM = 25.4
usd = lambda v: f"${v:,.2f}"
psi = lambda v: f"{v:,.0f} psi ({v * 6.894757e-3:.2f} MPa)"
ft = lambda v: f"{v:.1f} ft ({v * 0.3048:.2f} m)"
plf = lambda v: f"{v:,.0f} lb/ft ({v * 1.488164:,.0f} kg/m)"
inmm = lambda x: f"{frac(round(x * 16) / 16)} in ({x * MM:.0f} mm)"

# %% [markdown]
# ## The walls and the needles
# Line loads of the worked house: the load to lift (dead load and contents) and the load to hold (with people in
# the house). Each needle is checked under 1,000 lb for its ratios, and the largest spacing along each wall follows.

# %%
H = house.House(); LN = H.lines()
WALLS = {"gable end wall": LN["gable end wall (perimeter 4x6)"], "eave wall": LN["eave wall (perimeter 4x6)"]}
JACKS = {f"{kit.DEMAND_WORK:,.0f} lb": kit.DEMAND_WORK}        # each jack held to the worked pier load, which every recommended build carries
CAP_FT = 6.0                                                   # published practice: a support about every 6 ft [FHB-NEEDLE]
crow, srow = [], []
for key in nd.OPTIONS:
    c = nd.check(key, 1000.0)
    for nm, (f, F) in c["rows"].items():
        crow.append(dict(needle=key, name=nd.OPTIONS[key]["name"], check=nm, stress_psi_per_kip=f, allowable_psi=F, ratio_per_kip=f / F, governs=nm == c["governs"]))
    for an, (ao, ai) in nd.ARMS.items():
        ca = nd.check(key, 1000.0, ao, ai)
        for wn, w in WALLS.items():
            for jn, jl in JACKS.items():
                s, why, parts = nd.spacing(key, w["design"], jl, ao, ai)
                srow.append(dict(needle=key, name=nd.OPTIONS[key]["name"], jacks=an, a_out_in=ao, a_in_in=ai, wall=wn, hold_plf=w["design"], lift_plf=w["lift"], jack_limit=jn, spacing_ft=s, set_by=why,
                                 wall_load_lb=s * w["design"], P_allow_lb=ca["P_allow"], P_sag_lb=ca["P_sag"], sag_per_kip_in=ca["sag"], depth_over_width=ca["slender"],
                                 outside_jack_lb=s * w["design"] * ai / (ai + ao), inside_jack_lb=s * w["design"] * ao / (ai + ao)))
checks = pd.DataFrame(crow); checks.to_csv(TAB / "needle_checks.csv", index=False)
sp = pd.DataFrame(srow); sp.to_csv(TAB / "needle_spacing.csv", index=False)
print(sp[["needle", "jacks", "wall", "jack_limit", "spacing_ft", "set_by"]].to_string(index=False))

# %% [markdown]
# ## Check: the beam formulas against a direct integration
# The moment and the sag under the load of `needles.check` against a numerical integration of the same beam.

# %%
import numpy as np
c = nd.check("4x6", 1000.0); s_ = nd.section("4x6"); Lb = nd.A_OUT + nd.A_IN
x = np.linspace(0, Lb, 4001); Mx = np.where(x <= nd.A_OUT, c["R_out"] * x, c["R_out"] * x - 1000.0 * (x - nd.A_OUT))
th = np.cumsum(Mx / (s_["E"] * s_["I"])) * (x[1] - x[0]); y = np.cumsum(th) * (x[1] - x[0]); y -= x / Lb * y[-1]
sag_num = float(-y[np.argmin(np.abs(x - nd.A_OUT))])
chk = pd.DataFrame([dict(quantity="moment under the wall, in-lb per kip", formula=c["M"], integration=float(Mx.max()), ratio=c["M"] / float(Mx.max())),
                    dict(quantity="sag under the wall, in per kip", formula=c["sag"], integration=sag_num, ratio=c["sag"] / sag_num)])
chk.to_csv(TAB / "needle_formula_check.csv", index=False); print(chk.to_string(index=False))
assert abs(chk.ratio - 1).max() < 0.01

# %% [markdown]
# ## Cut list and cost of one needle position

# %%
prow = []
for key in nd.OPTIONS:
    for p in nd.pieces(key):
        if p["stock"].endswith("common"):
            prow.append(dict(needle=key, **p, sticks=0, cost=0.0, status="", source="")); continue
        Ls, price, status, tag = nd.lumber_price(p["stock"])
        prow.append(dict(needle=key, **p, sticks=p["qty"] * p["cut_in"] / Ls, cost=price * p["qty"] * p["cut_in"] / Ls, status=status, source=tag))
pieces = pd.DataFrame(prow); pieces.to_csv(TAB / "needle_pieces.csv", index=False)
buy = []
for key in nd.OPTIONS:
    q = pieces[(pieces.needle == key) & (pieces.sticks > 0)]
    for stock, g in q.groupby("stock", sort=False):
        Ls, price, status, tag = nd.lumber_price(stock); n = math.ceil(g.sticks.sum() - 1e-9)
        buy.append(dict(needle=key, stock=stock, sticks=n, cost=n * price, status=status, source=tag))
buy = pd.DataFrame(buy); buy.to_csv(TAB / "needle_buy.csv", index=False)

# %% [markdown]
# ## Drawing

# %%
use()
fig, ax = plt.subplots(figsize=(9.0, 4.6))
s4 = nd.section("4x6"); Lt = nd.A_OUT + nd.A_IN + 2 * nd.END; x0 = -nd.A_OUT - nd.END; zt = 0.0; zb = -s4["d"]
ax.add_patch(Rectangle((x0, zb), Lt, s4["d"], fc="#d9c7a3", ec=INK2, lw=1.0))                       # the needle
ax.add_patch(Rectangle((-nd.RIM_W / 2, zt), nd.RIM_W, 7.25, fc="#c9b68f", ec=INK2, lw=1.0))        # doubled rim
ax.add_patch(Rectangle((-1.75, zt + 7.25), 3.5, 1.5, fc="#c9b68f", ec=INK2, lw=0.8))               # sole plate
ax.add_patch(Rectangle((-1.75, zt + 8.75), 3.5, 9.0, fc="#efe6d2", ec=INK2, lw=0.8)); ax.text(0, zt + 13.5, "wall", ha="center", va="center", fontsize=8, color=INK2)
ax.add_patch(Rectangle((nd.RIM_W / 2, zt), 14.5, 7.25, fc="#e6dcc3", ec=MUTED, lw=0.7, ls="--")); ax.text(nd.RIM_W / 2 + 7.2, zt + 3.6, "block", ha="center", va="center", fontsize=7.5, color=INK2)
ax.add_patch(Rectangle((nd.RIM_W / 2 + 14.5, zt), 1.5, 7.25, fc="#c9b68f", ec=INK2, lw=0.8))       # next joist
ax.add_patch(Rectangle((-1.75, zb), 3.5, s4["d"], fc="none", ec=MUTED, lw=0.9, ls=":")); ax.text(0, zb - 1.6, "old sill beside the needle,\nto be cut out", ha="center", va="top", fontsize=7, color=MUTED)
zg = zb - 16.0
for xj, nm in ((-nd.A_OUT, "outside jack\non its pad"), (nd.A_IN, "inside jack\non its crib or pad")):
    ax.add_patch(Rectangle((xj - 3, zb - 0.5), 6, 0.5, fc="#8a8f98", ec=INK2, lw=0.8))             # head plate
    ax.add_patch(Rectangle((xj - 0.5, zb - 6.0), 1.0, 5.5, fc="#2a78d6", ec=INK2, lw=0.6))         # screw
    ax.add_patch(Rectangle((xj - 1.2, zb - 13.0), 2.4, 7.0, fc="#4a4f58", ec=INK2, lw=0.6))        # body
    ax.add_patch(Rectangle((xj - 12, zg), 24, 3.0, fc="#d9c7a3", ec=INK2, lw=0.8))                 # pad
    ax.text(xj, zg - 1.2, nm, ha="center", va="top", fontsize=7.5, color=INK2)
ax.plot([x0 - 6, x0 + Lt + 6], [zg, zg], color=MUTED, lw=0.8)
yd = zt + 20.5
for xa, xb, lab in ((-nd.A_OUT, 0, inmm(nd.A_OUT)), (0, nd.A_IN, inmm(nd.A_IN))):
    ax.annotate("", (xa, yd), (xb, yd), arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.8)); ax.text((xa + xb) / 2, yd + 0.6, lab, ha="center", fontsize=7.5, color=INK2)
for xv in (-nd.A_OUT, 0, nd.A_IN):
    ax.plot([xv, xv], [zt + 18.5 if xv == 0 else zt + 0.5, yd + 0.4], color=MUTED, lw=0.5, ls=":")
ax.text(x0 + 1, zb + s4["d"] / 2, "needle", va="center", fontsize=8, color=INK2)
ax.text(-nd.A_OUT - 14, zt + 9, "outside", fontsize=8, color=MUTED); ax.text(nd.A_IN + 6, zt + 9, "inside", fontsize=8, color=MUTED)
ax.set_xlim(x0 - 14, x0 + Lt + 14); ax.set_ylim(zg - 7, yd + 3); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(FIG / "T06_needle.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## The page

# %%
best = sp
L = ["# Needle beams under a wall", "",
     "A needle is a timber passed under a wall, square to it, and carried by a jack outside and a jack inside. It holds the wall while the beam or sill under it is cut out, "
     "where the floor joists run along the wall and give nothing to lift from. Calculated, not tested. Written by `analysis/tools/T06_needles.py`; formulas in `osj/tools/needles.py`.", "",
     "![needle beam](../../results/figs/T06_needle.png)", "",
     f"The wall's rim joist is doubled over the needle and blocked to the next joist, so the wall bears on the needle through {inmm(nd.RIM_W)} of wood [FHB-NEEDLE]. "
     f"The outside jack stands {inmm(nd.A_OUT)} from the wall line and the inside jack {inmm(nd.A_IN)}, clear of the trench for the new sill; the needle runs {inmm(nd.END)} past each jack.", "",
     "## How far apart", "",
     f"Line loads of the worked house (`osj/house.py`): the gable end wall holds {plf(WALLS['gable end wall']['design'])} and the eave wall {plf(WALLS['eave wall']['design'])} with people in the house "
     f"({plf(WALLS['gable end wall']['lift'])} and {plf(WALLS['eave wall']['lift'])} to lift). The spacing is the smallest of three limits: the needle's own checks below, its sag under the wall "
     f"({din(nd.DEFL_LIMIT, 2)}, a working figure that still lets a new sill be fitted), and the load the outside jack may take, which is {nd.A_IN / (nd.A_IN + nd.A_OUT):.2f} of the wall load on the needle.", "",
     f"Two jack positions: wide ({inmm(nd.ARMS['wide'][0])} outside, {inmm(nd.ARMS['wide'][1])} inside, as drawn) and close ({inmm(nd.ARMS['close'][0])} and {inmm(nd.ARMS['close'][1])}), "
     "the nearest a jack's pad can stand to a trench under the wall.", "",
     "| needle | jacks | wall | jack carrying up to | needles no farther apart than | set by | wall load on one needle | outside jack | inside jack |", "|---|---|---|---|---|---|---|---|---|"]
for r in sp.itertuples():
    k = min(1.0, CAP_FT / r.spacing_ft)
    L.append(f"| {r.name} | {r.jacks} | {r.wall} | {r.jack_limit} | {ft(min(r.spacing_ft, CAP_FT))} | {r.set_by if k == 1.0 else f'the {CAP_FT:g} ft cap (the needle allows {r.spacing_ft:.1f} ft)'} | {lbf(k * r.wall_load_lb)} | {lbf(k * r.outside_jack_lb)} | {lbf(k * r.inside_jack_lb)} |")
g46 = best[(best.needle == "4x6") & (best.jacks == "wide")].set_index("wall")
ev = best[(best.wall == "eave wall")].sort_values("spacing_ft", ascending=False).iloc[0]
L += ["", f"Method: hand, a simple beam on two supports with one load, NDS allowable stresses for Southern Pine No.2 used wet, no increase for a short load. "
      f"With jacks held to {lbf(kit.DEMAND_WORK)} (the worked pier load, `kit.DEMAND_WORK`) a 4x6 needle goes every {ft(g46.loc['eave wall'].spacing_ft)} under the eave wall "
      f"and every {ft(min(g46.loc['gable end wall'].spacing_ft, CAP_FT))} under the gable end wall with the jacks wide: bending of the needle sets it, and a 4x6 is a needle for the light gable wall only. "
      f"Under the eave wall, which carries the roof, the best timber needle here is {ev['name']} with the jacks {ev.jacks}, every {ft(ev.spacing_ft)} ({ev.set_by}). "
      "Published practice is a support about every 6 ft (1.83 m) [FHB-NEEDLE]. "
      "How far the wall's own plates and studs can bridge between needles is not checked here, so the table stops at that 6 ft.", "",
      "## The needle's checks", "",
      "Stress per 1,000 lb (4.4 kN) of wall load on the needle with the jacks wide, against its allowable. The largest ratio sets the needle's own limit.", "",
      "| needle | check | stress per 1,000 lb | allowable | ratio per 1,000 lb | governs |", "|---|---|---|---|---|---|"]
for r in checks.itertuples():
    L.append(f"| {r.name} | {r.check} | {psi(r.stress_psi_per_kip)} | {psi(r.allowable_psi)} | {r.ratio_per_kip:.2f} | {'yes' if r.governs else ''} |")
one = sp.drop_duplicates(["needle", "jacks"])
L += ["", "| needle | jacks | own limit | load at the sag limit | sag per 1,000 lb | depth over width |", "|---|---|---|---|---|---|"]
for r in one.itertuples():
    L.append(f"| {r.name} | {r.jacks} | {lbf(r.P_allow_lb)} | {lbf(r.P_sag_lb)} | {din(r.sag_per_kip_in)} | {r.depth_over_width:.1f} |")
L += ["", f"Bending strengths of the 4x6, 6x6, 2x8, 2x10 and 2x12 are recalled values* (`house.FB`); the 4x4's is confirmed [SP-DV]. Bearing across the grain uses the wet value with the bearing-area factor [NDS-Cb] "
      f"where the bearing is shorter than 6 in. The built-up needles are {one[one.needle.str.endswith('x2')].depth_over_width.min():.1f} to {one[one.needle.str.endswith('x2')].depth_over_width.max():.1f} times deeper than wide: hold their ends from rolling (a block each side at each jack). "
      f"Check of the formulas: moment and sag from `needles.check` against a numerical integration of the same beam agree within {100 * abs(chk.ratio - 1).max():.2f} % (`results/tools/needle_formula_check.csv`).", "",
      "## Cut list, one needle position", "",
      "| needle | part | stock | cut | qty | what it is |", "|---|---|---|---|---|---|"]
for r in pieces.itertuples():
    cut = inmm(r.cut_in) if r.cut_in else ""
    L.append(f"| {nd.OPTIONS[r.needle]['name']} | {r.part} | {r.stock} | {cut} | {r.qty} | {r.what} |")
L += ["", "| needle | to buy | cost | price | source |", "|---|---|---|---|---|"]
for r in buy.itertuples():
    L.append(f"| {nd.OPTIONS[r.needle]['name']} | {r.sticks} x {r.stock}, 8 ft (2.44 m), pressure-treated Southern Pine No.2 | {usd(r.cost)} | {r.status} | [{r.source}] |")
L += ["", "Lumber from The Home Depot or Lowe's in Houston ([HD], [LOWES], [HD-2X8]); 16d common nails from the same counter. Two jacks, their pads and a crib are those of [`site_kit.md`](../site_kit.md) and [`cribs.md`](cribs.md).", "",
      "## Build steps", "",
      "1. Find the joist next to the wall and mark each needle position on the wall, no farther apart than the table and never more than 6 ft (1.83 m).",
      f"2. At each position spike the second rim piece to the inside face of the rim joist with 16d nails at {inmm(6)} in two rows, and fit a solid block each side of the needle's line between the doubled rim and the next joist, nailed through both.",
      f"3. Cut the needle {inmm(nd.A_OUT + nd.A_IN + 2 * nd.END)} long for jacks set wide ({inmm(sum(nd.ARMS['close']) + 2 * nd.END)} for jacks set close), ends square. For a built-up needle, nail the two pieces face to face with {nd.NAIL} nails at {inmm(nd.NAIL_PITCH)} in two rows, staggered.",
      "4. Cut or dig a pocket under the rim just deep enough to pass the needle, beside the length of sill that will come out, not through sound sill that is to stay.", "",
      "## Use steps", "",
      "1. Probe the rim and the joist where the needle will bear; move the position if the wood is soft.",
      f"2. Pass the needle through, square to the wall, with the outside and inside jacks at the distances of the row of the table being used. Set each jack on its pad or crib, head plate long side along the needle, centered under it.",
      "3. Run both jacks up until the needle touches the doubled rim along its whole width. Shim with one plywood shim if it does not.",
      "4. Take the load a quarter turn at a time, outside and inside jack in turn, and each needle along the wall in turn, until the wall just lifts off the sill. Watch the plaster and the door heads above.",
      "5. Cut out and replace the sill or beam. Keep a crib snug under the rim beside each needle while anyone works under the wall.",
      "6. Let the wall down onto the new sill a quarter turn at a time, in the reverse order, and take the needles out.", "",
      "## Not checked", "",
      "- The wall above: its plates and studs bridging from needle to needle, and the rim's nails. The 6 ft (1.83 m) cap is practice, not a calculation.",
      "- The jacks standing free under a needle that can move sideways: each jack is taken at a load it carries standing free; brace the needle to the floor framing if it can roll or slide.",
      "- The soil under the outside jack's pad when it stands in a wet trench (`site_kit.md` gives the pad sizes for 1,500 psf (72 kPa)).",
      "- A steel needle. No solid model. No test.", ""]
(DOC / "needles.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/needles.md")
