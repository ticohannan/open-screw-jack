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
# its push is off the centre line of the rows the nails near the ends work harder (elastic method).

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
# ## Page

# %%
L = ["# Nails and lags of the shoring tools", "",
     "Calculated, not tested. Reference design values for normal load duration, Southern Pine (specific gravity 0.55). Written by `analysis/tools/T01_fasteners.py`; "
     "formulas in `osj/tools/fasteners.py`; tables in `results/tools/`. Sources are tagged as in [`docs/bibliography.md`](../bibliography.md); a `*` marks a value recalled and not yet confirmed.", "",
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
      "| nails | raker angle | push off the rows' centre line | worst nail / even share | allowable along the plate | same, wet | horizontal load held |", "|---|---|---|---|---|---|---|"]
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
      "| pull off the group's centre line | brace tension | worst lag | within the value along the grain | within the value across the grain | group allowable along the grain |", "|---|---|---|---|---|---|"]
for r in lag.itertuples():
    L.append(f"| {din(r.offset_in, 1)} | {lbf(r.brace_tension_lb)} | {lbf(r.worst_lag_lb)} | {'yes' if r.ok_along else 'no'} | {'yes' if r.ok_across else 'no'} | {lbf(r.group_along_lb)} |")
L += [""]
(DOC / "fasteners.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/fasteners.md")
