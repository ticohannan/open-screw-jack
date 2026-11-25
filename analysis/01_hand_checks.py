# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 01 - Closed-form limit states for every design variant
# Run from the repo root:  `python analysis/01_hand_checks.py`
# Writes tables to `results/tables/` and figures to `results/figs/`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import checks as ck, designs as dz
from osj.data import Pipe, Thread, WOOD, CM_WET, STEEL, FC_PERP_MEAN_FACTOR
from osj.plotstyle import use, SERIES, SEQ, STATUS, MUTED, INK2, note
plt = use()
TAB, FIG = ROOT / "results/tables", ROOT / "results/figs"
TAB.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. Limit states per variant (jack on a wood pad, head against a 4x6 Southern Pine beam)

# %%
site = dz.Site()
allrows, summary = [], []
for j in dz.VARIANTS:
    s = dz.design_site(j, base_on_wood=(j.key != "D4"))      # one 2x on edge for the joist jacks, a 4x beam for the rest
    rows = dz.evaluate(j, s)
    for r in rows:
        allrows.append(dict(variant=j.key, **r))
    g_all = dz.governing(rows)
    g_steel = dz.governing(rows, kinds=("strength",))
    turn = [r for r in rows if r["kind"] == "operation"][0]
    summary.append(dict(variant=j.key, title=j.title, height_in=round(j.height, 1),
                        allow_lb=round(g_all["allowable"], -1), governs=g_all["mode"],
                        steel_allow_lb=round(g_steel["allowable"], -1), steel_governs=g_steel["mode"],
                        steel_nominal_lb=round(min(r["nominal"] for r in rows if r["kind"] == "strength"), -1),
                        turn_under_load_lb=round(turn["allowable"], -1)))
df = pd.DataFrame(allrows); df.to_csv(TAB / "limit_states_all.csv", index=False)
sm = pd.DataFrame(summary); sm.to_csv(TAB / "summary_layer1.csv", index=False)
print(sm[["variant", "height_in", "allow_lb", "governs", "steel_allow_lb", "steel_governs", "turn_under_load_lb"]].to_string(index=False))

# %%
fig, ax = plt.subplots(figsize=(9.5, 5.2))
y = np.arange(len(sm))[::-1]
ax.barh(y + 0.2, sm.steel_allow_lb / 1000, height=0.36, color=SERIES[0], label="steel parts only (AISC allowable)")
ax.barh(y - 0.2, sm.allow_lb / 1000, height=0.36, color=SERIES[1], label="whole jack incl. wood bearing (NDS allowable)")
for yi, a, b in zip(y, sm.steel_allow_lb, sm.allow_lb):
    ax.text(a / 1000 + 0.15, yi + 0.2, f"{a / 1000:.1f}", va="center", fontsize=8, color=INK2)
    ax.text(b / 1000 + 0.15, yi - 0.2, f"{b / 1000:.1f}", va="center", fontsize=8, color=INK2)
ax.set_yticks(y); ax.set_yticklabels(sm.variant); ax.set_xlabel("allowable concentric load, kip (1 kip = 1,000 lb)")
ax.set_title("Layer 1: allowable load by variant, plumb and concentric", pad=28)
ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2); ax.grid(axis="y", visible=False)
note(ax, "Wood bearing is against Southern Pine No.2 side grain at 565 psi (dry). Plumb, concentric, new material, sound welds.")
fig.savefig(FIG / "L1_allowable_by_variant.png"); plt.close(fig)

# %% [markdown]
# ## 2. Benchmark: does the NDS column formula reproduce a published commercial shore table?
# Ellis publishes safe loads for a 4x4 Douglas Fir No.1 shore on its 4x4 screw jack.

# %%
ellis = {4: 15000, 6: 12000, 8: 7200, 10: 5000, 12: 3000, 14: 2600}
g = WOOD["DF-L No.1 4x4"]
Ls = np.linspace(3, 15, 100)
nds = [ck.nds_column(3.5, 3.5, L * 12, g["Fc"], g["Emin"], CF=g["CF"])[0] for L in Ls]
sp = WOOD["SP No.2 2x4/4x4"]
nds_sp = [ck.nds_column(3.5, 3.5, L * 12, sp["Fc"], sp["Emin"])[0] for L in Ls]
fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.plot(Ls, np.array(nds) / 1000, color=SERIES[0], label="NDS column, DF-L No.1 4x4 (this repo)")
ax.plot(Ls, np.array(nds_sp) / 1000, color=SERIES[1], label="NDS column, Southern Pine No.2 4x4 (this repo)")
ax.plot(list(ellis), np.array(list(ellis.values())) / 1000, "o", color=SERIES[2], ms=7, label="Ellis published safe load (DF No.1)")
ax.axhline(15, color=MUTED, lw=1, ls=":"); ax.text(13.2, 15.3, "jack hardware cap", fontsize=8, color=MUTED)
ax.set_xlabel("shore height, ft"); ax.set_ylabel("allowable load, kip"); ax.set_ylim(0, 20)
ax.set_title("Benchmark: NDS column formula vs. a published 4x4 shore table"); ax.legend()
fig.savefig(FIG / "L1_benchmark_ellis_vs_nds.png"); plt.close(fig)
bench = pd.DataFrame([dict(height_ft=h, ellis_lb=v, nds_dfl_lb=round(ck.nds_column(3.5, 3.5, h * 12, g["Fc"], g["Emin"], CF=g["CF"])[0]),
                           nds_sp2_lb=round(ck.nds_column(3.5, 3.5, h * 12, sp["Fc"], sp["Emin"])[0])) for h, v in ellis.items()])
bench["ratio_nds_dfl_to_ellis"] = (bench.nds_dfl_lb / bench.ellis_lb).round(2)
bench.to_csv(TAB / "benchmark_ellis.csv", index=False); print(bench.to_string(index=False))

# %% [markdown]
# ## 3. Timber posts and cribbing blocks: Southern Pine No.2

# %%
fig, ax = plt.subplots(figsize=(7.2, 4.4))
for (name, b, d, key), c in zip([("4x4", 3.5, 3.5, "SP No.2 2x4/4x4"), ("4x6", 3.5, 5.5, "SP No.2 2x6/4x6"), ("6x6", 5.5, 5.5, "SP No.2 6x6")], SERIES):
    w = WOOD[key]; L = np.linspace(1, 10, 80)
    ax.plot(L, [ck.nds_column(b, d, x * 12, w["Fc"], w["Emin"])[0] / 1000 for x in L], color=c, label=f"{name} dry")
    ax.plot(L, [ck.nds_column(b, d, x * 12, w["Fc"], w["Emin"], CM_fc=(0.8 if w["Fc"] > 750 else 1.0), CM_E=0.9)[0] / 1000 for x in L], color=c, ls="--", lw=1.3, label=f"{name} wet (>19 % MC)")
ax.set_xlabel("unbraced post length, ft (pinned ends)"); ax.set_ylabel("allowable axial load, kip")
ax.set_title("Southern Pine No.2 posts: NDS allowable column load"); ax.legend(ncol=3)
note(ax, "Normal load duration (CD = 1.0). The end of the post still has to bear on something: a 4x4 end on a pine beam is limited to about 7.7 kip.")
fig.savefig(FIG / "L1_sp_post_columns.png"); plt.close(fig)

# %% [markdown]
# ## 4. Steel plate on pine: how big a plate is actually useful?

# %%
ts = [0.25, 0.375, 0.5, 0.75]
sizes = np.linspace(2, 10, 81)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.3), sharey=True)
for ax, (attach, lab) in zip(axs, [(2.375, 'base plate on 2" Sch 40 pipe'), (1.0, 'head plate welded to a 1" screw')]):
    for t, c in zip(ts, SEQ[1::2] + [SEQ[-1]]):
        cap = [565 * ck.bearing_area_factor(min(b, dz.eff_plate(b, t, attach, 565))) * dz.eff_plate(b, t, attach, 565)**2 / 1000 for b in sizes]
        ax.plot(sizes, cap, color=c, label=f"{t} in plate")
    ax.plot(sizes, 565 * sizes**2 / 1000, color=MUTED, lw=1, ls=":", label="rigid plate")
    ax.set_xlabel("square plate size, in"); ax.set_title(lab)
axs[0].set_ylabel("allowable bearing on pine side grain, kip"); axs[0].legend()
note(axs[0], "Fc-perp = 565 psi (Southern Pine, dry). A plate stops gaining capacity once its overhang exceeds about 4.4 x its thickness.")
fig.savefig(FIG / "L1_plate_on_pine.png"); plt.close(fig)

# %% [markdown]
# ## 5. Screw capacity vs. exposed length, thread stripping and wear

# %%
threads = [(dz.UNC_3_4, "LCROD"), (dz.UNC_1, "A307"), (dz.UNC_1_1_4, "LCROD"), (dz.ACME_1_1_4, "ACME-LC"), (dz.ACME_1_1_2, "ACME-LC")]
h = np.linspace(0.5, 16, 100)
fig, ax = plt.subplots(figsize=(7.6, 4.5))
rows = []
for (th, mat), c in zip(threads, SERIES):
    Fy = STEEL[mat]["Fy"]
    ax.plot(h, [ck.aisc_column(th.A_root, th.r_root, 2.0 * x, Fy) / 1.67 / 1000 for x in h], color=c, label=th.label)
    Le = (1.0 if th.form == "ACME" else 0.875) * th.D
    rows.append(dict(thread=th.label, root_dia=round(th.d_minor, 3), root_area=round(th.A_root, 3),
                     yield_lb=round(Fy * th.A_root), strip_allow_lb=round(ck.thread_strip(th, Le, STEEL[mat]["Fu"], 60e3) / 2),
                     turn_limit_lb=round(dz.P_WEAR * ck.thread_bearing_area(th, Le)),
                     lead_angle_deg=round(math.degrees(th.lead_angle), 2),
                     torque_ftlb_per_kip_f015=round(ck.raise_torque(th, 1000)[0] / 12, 1)))
ax.set_xlabel("exposed screw length above the nut, in"); ax.set_ylabel("allowable axial load, kip")
ax.set_title("Mild-steel screw as a free-standing column (K = 2.0, Fy = 36 ksi)"); ax.legend()
note(ax, "Cantilever assumption: nut end guided, head free to move sideways. AISC 360 E3 with safety factor 1.67.")
fig.savefig(FIG / "L1_screw_vs_extension.png"); plt.close(fig)
pd.DataFrame(rows).to_csv(TAB / "threads.csv", index=False); print(pd.DataFrame(rows).to_string(index=False))

# %% [markdown]
# ## 6. Torque to raise a load

# %%
fig, ax = plt.subplots(figsize=(7.6, 4.5))
P = np.linspace(0, 12000, 50)
for (th, _), c in zip(threads[1:], SERIES[1:]):
    ax.plot(P / 1000, [ck.raise_torque(th, p, 0.15, 0.15)[0] / 12 for p in P], color=c, label=f"{th.label}, f = 0.15 (greased)")
    ax.plot(P / 1000, [ck.raise_torque(th, p, 0.30, 0.30)[0] / 12 for p in P], color=c, ls="--", lw=1.2)
ax.axhline(150, color=MUTED, lw=1, ls=":"); ax.text(0.1, 156, "about 100 lb on an 18 in wrench", fontsize=8, color=MUTED)
ax.set_xlabel("load on the screw, kip"); ax.set_ylabel("torque at the nut, ft-lb"); ax.set_title("Torque to raise a load (solid: greased, dashed: dry/rusty f = 0.30)")
ax.legend()
fig.savefig(FIG / "L1_torque.png"); plt.close(fig)
simplex = ck.raise_torque(Thread(2.0, 2, "ACME"), 2000, 0.15, 0.0)[0]
print(f"check vs Simplex 2x8 house jack (15 lb handle effort per ton): model thread torque {simplex:.0f} in-lb per ton "
      f"= {simplex / 15:.0f} in of bar at 15 lb")

# %% [markdown]
# ## 7. Pipe bodies as columns

# %%
fig, ax = plt.subplots(figsize=(7.6, 4.5))
H = np.linspace(6, 120, 100)
for nps, c in zip(["3/4", "1-1/2", "2", "2-1/2", "3"], SERIES):
    p = Pipe(nps)
    ax.plot(H / 12, [ck.aisc_column(p.A, p.r, 2.1 * x, p.Fy) / 1.67 / 1000 for x in H], color=c, label=p.label)
    ax.plot(H / 12, [ck.aisc_column(p.A, p.r, 1.0 * x, p.Fy) / 1.67 / 1000 for x in H], color=c, ls="--", lw=1.2)
ax.set_xlabel("jack height, ft"); ax.set_ylabel("allowable axial load, kip"); ax.legend()
ax.set_title("A53-B pipe columns (solid: free to sway, K = 2.1; dashed: top held, K = 1.0)")
fig.savefig(FIG / "L1_pipe_columns.png"); plt.close(fig)

# %% [markdown]
# ## 8. Rocking estimate: lean at which a free-standing stack loses equilibrium

# %%
Ps = np.array([1, 2, 3, 4, 5, 6, 8, 10]) * 1000.0
rk = []
for j in dz.VARIANTS:
    if j.key == "D4":
        continue
    for P in Ps:
        ang, mech = dz.sway_tip_angle(j, dz.design_site(j), P)
        rk.append(dict(variant=j.key, P_lb=P, tip_deg=round(ang, 2), mechanism=mech))
rk = pd.DataFrame(rk); rk.to_csv(TAB / "rocking_hand.csv", index=False)
print(rk.pivot(index="variant", columns="P_lb", values="tip_deg").to_string())

# %% [markdown]
# ## 9. Sensitivity: what if the wood crushes at the NDS design value rather than the assumed mean?

# %%
def load_at_lean(j, lean, crush):
    lo, hi = 0.0, 60000.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if dz.sway_tip_angle(j, dz.design_site(j), mid, crush)[0] >= lean:
            lo = mid
        else:
            hi = mid
    return lo
sens = []
for j in dz.VARIANTS:
    if j.key == "D4":
        continue
    a, b = load_at_lean(j, 2.0, "mean"), load_at_lean(j, 2.0, "design")
    sens.append(dict(variant=j.key, tip_load_2deg_mean_crush_lb=round(a, -1), tip_load_2deg_design_crush_lb=round(b, -1), ratio=round(b / a, 2) if a else np.nan))
sens = pd.DataFrame(sens); sens.to_csv(TAB / "rocking_sensitivity.csv", index=False); print(sens.to_string(index=False))
