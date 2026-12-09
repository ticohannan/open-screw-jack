# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T01 - Nails and lags of the shoring tools: one fastener, a group, a ledger on studs
# Run from the repo root:  `python analysis/tools/T01_fasteners.py`
# Writes `docs/tools/fasteners.md` and `results/tools/fastener_*.csv`.
#
# Calculated, not tested. The formulas are in `osj/tools/fasteners.py`; lags use `osj/checks.py`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import checks, kit
from osj.kit import inch, psi
from osj.tools import fasteners as fa
from osj.tools.fmt import lb as lbf, din
TAB, DOC = ROOT / "results/tools", ROOT / "docs/tools"
TAB.mkdir(parents=True, exist_ok=True); DOC.mkdir(parents=True, exist_ok=True)
WET = 0.7                       # wet-service factor on a dowel's lateral value [NDS]*
SIDE = 1.5                      # in, a 2x side member
W_WALL = 260.0 / 12             # lb/in hung from the ledger: roof, ceiling and wall (docs/mcilhenny.md estimate)

# %% [markdown]
# ## One nail

# %%
rows = []
for name, (D, L) in fa.NAILS.items():
    Z, mode = fa.nail_Z(name, SIDE)
    rows.append(dict(nail=name, D_in=D, L_in=L, side_in=SIDE, Z_lb=round(Z, 1), mode=mode, Z_wet_lb=round(WET * Z, 1),
                     Z_toenail_lb=round(fa.TOENAIL * fa.dowel_Z(D, L / 3, L * math.cos(math.radians(30)) - L / 3)[0], 1), slip_modulus_lb_in=round(fa.slip_modulus(D))))
nails = pd.DataFrame(rows); nails.to_csv(TAB / "fastener_nails.csv", index=False)
# the same function against a published table: toe-nailed values for G = 0.55 [AWC-DA2]
pub = [(0.162, 5.0, 1.67, 2.66, 128), (0.148, 3.0, 1.00, 1.60, 107), (0.131, 2.5, 0.83, 1.33, 88), (0.113, 2.0, 0.67, 1.07, 65)]
chk = pd.DataFrame([dict(D_in=D, L_in=L, side_in=ts, penetration_in=p, here_lb=round(fa.TOENAIL * fa.dowel_Z(D, ts, p)[0], 1), published_lb=z) for D, L, ts, p, z in pub])
chk["ratio"] = (chk.here_lb / chk.published_lb).round(3); chk.to_csv(TAB / "fastener_check.csv", index=False)
print(nails.to_string(index=False)); print(chk.to_string(index=False))
Z16 = float(nails.Z_lb[nails.nail == "16d common"].iloc[0]); D16 = fa.NAILS["16d common"][0]

# %% [markdown]
# ## Raker top cleat: a nail group
# A 2x4 cleat 30 in long on the wall plate, nails in two rows 1-1/2 in apart. The raker pushes along the cleat. If
# its push is off the center line of the rows the nails near the ends work harder (elastic method).

# %%
rows = []
for n, ang in ((20, 60), (14, 45)):
    xy = [(1.5 + i * (27.0 / (n / 2 - 1)), r) for i in range(n // 2) for r in (-0.75, 0.75)]
    for off in (0.0, 0.5, 1.0):
        f = fa.group_elastic(xy, (1.0, 0.0), (15.0, off)); worst = float(np.hypot(*f.T).max()) * n
        along = n * Z16 / worst
        rows.append(dict(nails=n, raker_deg=ang, offset_in=off, worst_over_even=round(worst, 3), along_plate_lb=round(along), along_plate_wet_lb=round(WET * along),
                         horizontal_lb=round(along / math.tan(math.radians(ang))),
                         slip_at_rating_in=round(Z16 / fa.slip_modulus(D16), 4)))
cleat = pd.DataFrame(rows); cleat.to_csv(TAB / "fastener_cleat.csv", index=False); print(cleat.to_string(index=False))

# %% [markdown]
# ## Ledger on studs
# 24 ft of wall. The wall is taken as one stiff piece, so the studs beside a post bring more than their share; a
# limp wall would bring `w x spacing` on every stud.

# %%
LEDGER = {"2x10 on edge": (1.5, 9.25, 800.0), "4x6 on edge": (3.5, 5.5, 1000.0)}      # b, d, in; allowable bending, psi [NDS-15.4]*
E = 1.4e6
rows = []
for led, (b, d, Fb) in LEDGER.items():
    I, S = b * d**3 / 12, b * d**2 / 6
    for sp, nn in ((16.0, 3), (24.0, 4)):
        for post in (48.0, 72.0):
            r = fa.ledger_on_studs(288.0, sp, post, W_WALL, E * I, nn * fa.slip_modulus(D16))
            even = W_WALL * sp; worst = float(r["stud"][1:-1].max())
            rows.append(dict(ledger=led, stud_spacing_in=sp, nails_per_stud=nn, post_spacing_in=post, even_share_lb=round(even), worst_stud_lb=round(worst),
                             worst_over_even=round(worst / even, 2), nails_needed=math.ceil(worst / Z16), nails_needed_wet=math.ceil(worst / (WET * Z16)),
                             post_lb=round(float(r["post"].max())), ledger_psi=round(r["moment"] / S), ledger_allow_psi=Fb, ledger_ok=r["moment"] / S <= Fb))
led = pd.DataFrame(rows); led.to_csv(TAB / "fastener_ledger.csv", index=False); print(led.to_string(index=False))

# %% [markdown]
# ## Lag group at the end of a steel brace
# 3/8 x 3 in lags through a 1/4 in plate, six per end in two rows of three (3 in apart along the brace, rows
# 1-1/2 in apart), pulled along the brace.

# %%
LAG_D, LAG_L, PL = 0.375, 3.0, 0.25
Zlag = checks.lag_lateral_steel_plate(LAG_D, LAG_L - PL, PL, perp=False); Zlag_p = checks.lag_lateral_steel_plate(LAG_D, LAG_L - PL, PL, perp=True)
T_BRACE = 1464.0                # lb, tension of the diagonal brace that holds 1,035 lb of wall shear (screening estimate)
xy = [(i * 3.0, r) for i in range(3) for r in (-0.75, 0.75)]
rows = []
for off in (0.0, 0.5, 1.0):
    f = fa.group_elastic(xy, (T_BRACE, 0.0), (3.0, off)); worst = float(np.hypot(*f.T).max())
    rows.append(dict(offset_in=off, brace_tension_lb=T_BRACE, worst_lag_lb=round(worst), Z_along_grain_lb=round(Zlag), Z_across_grain_lb=round(Zlag_p),
                     ok_along=worst <= Zlag, ok_across=worst <= Zlag_p, group_along_lb=round(6 * Zlag * (T_BRACE / 6) / worst)))
lag = pd.DataFrame(rows); lag.to_csv(TAB / "fastener_lags.csv", index=False); print(lag.to_string(index=False))

# %% [markdown]
# ## What each check looks like (schematic)

# %%
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Circle
FIG = ROOT / "results/figs"
WOODC, WOOD2, STEELC, REDC = "#e6cfa5", "#d9b98a", "#c9ced6", "#c62828"


def _arr(ax, p, q, txt="", dx=0.12, dy=0.0, **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=REDC, lw=1.6, **kw))
    if txt:
        ax.text(q[0] + dx, q[1] + dy, txt, color=REDC, fontsize=8.5, va="center")


def _panel(ax, title, cap, xl, yl):
    import textwrap
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_title(title, fontsize=10, loc="left")
    ax.text(0.0, -0.03, "\n".join(textwrap.wrap(cap, 52)), fontsize=8, va="top", color="0.2", transform=ax.transAxes)

fig, axs = plt.subplots(1, 4, figsize=(15, 5.6))
ax = axs[0]; _panel(ax, "1. One nail in single shear", "A 2x side piece nailed to a main piece and pulled along the joint. Checked: the nail's lateral value Z by the yield-limit equations (wood crushing under the nail, the nail bending), wet, and toe-nailed.", (-3.2, 3.4), (-2.6, 3.2))
ax.add_patch(Rectangle((-3, -0.75), 5.2, 1.5, fc=WOODC, ec="k")); ax.add_patch(Rectangle((-2.2, -2.25), 5.2, 1.5, fc=WOOD2, ec="k"))
ax.add_patch(Rectangle((-0.06, -1.9), 0.12, 2.65, fc="#555", ec="k", lw=0.5)); ax.add_patch(Rectangle((-0.2, 0.75), 0.4, 0.08, fc="#555", ec="k", lw=0.5))
_arr(ax, (-3.0, 1.6), (-2.0, 1.6), "", 0); ax.text(-3.1, 2.0, "load on the 2x", color=REDC, fontsize=8.5); _arr(ax, (3.0, -1.5), (2.0, -1.5)); ax.text(1.2, -1.15, "held", color=REDC, fontsize=8.5)
ax.text(-2.9, 0.95, "side piece (2x)", fontsize=8); ax.text(0.9, -2.05, "main piece", fontsize=8); ax.annotate("nail", (0.06, -0.2), xytext=(1.0, 2.2), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
ax = axs[1]; _panel(ax, "2. Raker top cleat: a nail group", "A cleat nailed to the wall plate in two rows; the raker pushes along it. If the push is off the rows' center line the group also turns, and the end nails work hardest (elastic method).", (-3.4, 3.4), (-2.6, 3.2))
ax.add_patch(Rectangle((-3.2, -0.2), 6.4, 1.6, fc=WOOD2, ec="k")); ax.add_patch(Rectangle((-2.8, 0.15), 5.6, 0.9, fc=WOODC, ec="k"))
for x in (-2.4, -1.6, -0.8, 0, 0.8, 1.6, 2.4):
    for y in (0.4, 0.8):
        ax.add_patch(Circle((x, y), 0.06, fc="#444", ec="k", lw=0.4))
ax.add_patch(Polygon([(-3.3, -2.3), (-2.7, -2.3), (-2.3, 0.15), (-2.8, 0.15)], closed=True, fc=WOODC, ec="k")); ax.text(-2.4, -2.1, "raker", fontsize=8)
_arr(ax, (-2.75, 1.25), (-1.3, 1.25), "push along the cleat"); ax.text(-3.1, 1.75, "wall plate", fontsize=8); ax.text(0.2, -0.6, "cleat, two rows of nails", fontsize=8)
ax.plot([-2.8, 2.8], [0.6, 0.6], color="0.4", lw=0.5, ls=(0, (6, 3)))
ax = axs[2]; _panel(ax, "3. Ledger on studs, lifted by posts", "The ledger is nailed to every stud and pushed up by posts. With the wall taken as one stiff piece, the studs beside a post carry more than an even share of the load.", (-3.4, 3.4), (-2.6, 3.2))
for x in (-3, -2, -1, 0, 1, 2, 3):
    ax.add_patch(Rectangle((x - 0.08, 0.2), 0.16, 2.8, fc=WOODC, ec="k", lw=0.6)); _arr(ax, (x, 2.95), (x, 2.3))
ax.add_patch(Rectangle((-3.3, 0.5), 6.6, 0.5, fc=WOOD2, ec="k")); ax.text(-3.3, -2.5, "ledger (the wide piece), nailed to each stud", fontsize=8)
for x in (-1.5, 1.5):
    ax.add_patch(Rectangle((x - 0.15, -2.3), 0.3, 2.8, fc=WOODC, ec="k")); _arr(ax, (x, -2.3), (x, -1.4))
ax.text(1.8, -1.9, "posts", fontsize=8); ax.text(-3.3, 3.05, "wall load on every stud", color=REDC, fontsize=8.5)
ax = axs[3]; _panel(ax, "4. Lag group at the end of a steel brace", "Six lags through a steel plate into wood, pulled along the brace. Checked: one lag's lateral value with a steel side plate, the group, and the spacing and end distance.", (-3.4, 3.4), (-2.6, 3.2))
ax.add_patch(Rectangle((-3.2, -1.2), 6.4, 2.4, fc=WOODC, ec="k")); ax.add_patch(Rectangle((-2.6, -0.6), 3.8, 1.2, fc=STEELC, ec="k")); ax.add_patch(Rectangle((1.2, -0.25), 2.2, 0.5, fc=STEELC, ec="k"))
for x in (-2.0, -0.7, 0.6):
    for y in (-0.3, 0.3):
        ax.add_patch(Polygon([(x + 0.13 * math.cos(a), y + 0.13 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]], closed=True, fc="#666", ec="k", lw=0.5))
_arr(ax, (2.4, 0.9), (3.3, 0.9)); ax.text(1.2, 1.5, "pull along the brace", color=REDC, fontsize=8.5); ax.text(-3.1, -1.6, "wood member; plate with six lags", fontsize=8)
fig.suptitle("What is checked on this page (schematic, not to scale)", fontsize=11)
fig.tight_layout(rect=(0, 0.2, 1, 0.95)); fig.savefig(FIG / "T01_checks.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Page

# %%
L = ["# Nails and lags of the shoring tools", "",
     "Calculated, not tested. Reference design values for normal load duration, Southern Pine (specific gravity 0.55). Written by `analysis/tools/T01_fasteners.py`; "
     "formulas in `osj/tools/fasteners.py`; tables in `results/tools/`. Sources are tagged as in [`docs/bibliography.md`](../bibliography.md); a `*` marks a value recalled and not yet confirmed.", "",
     "![what is checked](../../results/figs/T01_checks.png)", "",
     "All four are hand calculations (NDS yield-limit equations and the elastic method for groups); none is a solid model and none was tested.", "",
     "## One nail through a 2x into Southern Pine", "",
     "| nail | size | lateral value Z | yield mode | wet in service (x 0.7*) | toe-nailed | load/slip modulus* |", "|---|---|---|---|---|---|---|"]
for r in nails.itertuples():
    L.append(f"| {r.nail} | {din(r.D_in)} x {inch(r.L_in, 1)} | {lbf(r.Z_lb)} | {r.mode} | {lbf(r.Z_wet_lb)} | {lbf(r.Z_toenail_lb)} | {r.slip_modulus_lb_in:,.0f} lb/in ({r.slip_modulus_lb_in * 0.175127:,.0f} N/mm) |")
L += ["", f"Yield-limit equations of the wood design specification [NDS-12]. The emergency shoring guide's 225 lb per 16d nail includes a 60 % short-term increase [DHS-BIPS08]; "
      f"without it that figure is {lbf(141)}, {100 * (1 - 141 / Z16):.0f} % under the value here. Toe-nailed: side thickness one third of the nail, driven at 30 degrees, factor {fa.TOENAIL:g}.", "",
      "The same function against a published table of toe-nailed values [AWC-DA2]:", "",
      "| nail | side member | penetration | here | published | ratio |", "|---|---|---|---|---|---|"]
for r in chk.itertuples():
    L.append(f"| {din(r.D_in)} x {inch(r.L_in, 1)} | {din(r.side_in, 2)} | {din(r.penetration_in, 2)} | {lbf(r.here_lb)} | {lbf(r.published_lb)} | {r.ratio:.3f} |")
L += ["", "## Raker top cleat as a nail group", "",
      "A 2x4 cleat 30 in (762 mm) long nailed to the wall plate with 16d common nails in two rows 1-1/2 in (38 mm) apart [DHS-BIPS08]; the raker pushes along it.", "",
      "| nails | raker angle | push off the rows' center line | worst nail / even share | allowable along the plate | same, wet | horizontal load held |", "|---|---|---|---|---|---|---|"]
for r in cleat.itertuples():
    L.append(f"| {r.nails} | {r.raker_deg} deg | {din(r.offset_in, 1)} | {r.worst_over_even:.2f} | {lbf(r.along_plate_lb)} | {lbf(r.along_plate_wet_lb)} | {lbf(r.horizontal_lb)} |")
L += ["", f"Slip of a nail at its lateral value: about {din(cleat.slip_at_rating_in.iloc[0])} by the load/slip modulus*.", "",
      "## Ledger nailed to the studs, lifted by posts", "",
      f"Load hung from the ledger {W_WALL * 12:.0f} lb/ft ({W_WALL * 12 * 1.48816:.0f} kg/m), 24 ft (7.3 m) of wall taken as one stiff piece, 16d common nails. "
      "The even share is what each stud brings if the wall is limp.", "",
      "| ledger | studs | posts | even share per stud | worst stud | worst / even | nails needed per stud (dry / wet) | load on a post | ledger bending | allowable* |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in led.itertuples():
    L.append(f"| {r.ledger} | {inch(r.stud_spacing_in)} | {r.post_spacing_in / 12:.0f} ft ({r.post_spacing_in * 0.0254:.2f} m) | {lbf(r.even_share_lb)} | {lbf(r.worst_stud_lb)} | {r.worst_over_even:.2f} | "
             f"{r.nails_needed} / {r.nails_needed_wet} | {lbf(r.post_lb)} | {psi(r.ledger_psi)} | {psi(r.ledger_allow_psi)}{'' if r.ledger_ok else ' (over)'} |")
L += ["", "## Lag group at the end of a steel brace", "",
      f"3/8 x 3 in lags through a 1/4 in (6.4 mm) plate, six per end in two rows of three, 3 in (76 mm) apart along the brace and rows 1-1/2 in (38 mm) apart. "
      f"One lag: {lbf(Zlag)} loaded along the grain, {lbf(Zlag_p)} across it (`osj.checks.lag_lateral_steel_plate`).", "",
      "| pull off the group's center line | brace tension | worst lag | within the value along the grain | within the value across the grain | group allowable along the grain |", "|---|---|---|---|---|---|"]
for r in lag.itertuples():
    L.append(f"| {din(r.offset_in, 1)} | {lbf(r.brace_tension_lb)} | {lbf(r.worst_lag_lb)} | {'yes' if r.ok_along else 'no'} | {'yes' if r.ok_across else 'no'} | {lbf(r.group_along_lb)} |")
L += [""]
(DOC / "fasteners.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/fasteners.md")
