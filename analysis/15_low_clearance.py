# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 15 - Low-clearance jacks (X1, X2) and joist jacks (J1, J1-C)
# Run from the repo root:  `python analysis/15_low_clearance.py`   (after 01 and 02; 09 for the house demands)
#
# X1 and X2 start a lift where a sunken pier leaves about 5 in between the soil and the beam.
# J1 and J1-C raise one sagging 2x floor joist for a repair or a sister.
# Writes `docs/low_clearance.md`, tables `low_*.csv`, `joist_*.csv`, `torque_lubricant.csv`, `wrench_sizes.csv`, figures `LC_*.png`.

# %%
import sys, pathlib, math, json, dataclasses
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
from osj import designs as dz, checks as ck, house as hs, cutlist as cl, cost
from osj.drawings import frac
from osj.plotstyle import use, SERIES, MUTED, INK2
plt = use()
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
LIFT, R_B, R_F, R_T = dem["lift_reaction_lb"], dem["braced_required_lb"], dem["free_required_lb"], dem["turn_required_lb"]
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
rec = pd.read_csv(TAB / "fea_recess_base.csv").set_index("variant")
GAP, PAD = 5.0, 1.5


def md(df, fmt="{:,.0f}"):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (bool, np.bool_)):
                cells.append("yes" if v else "no")
            elif isinstance(v, (int, np.integer)):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (fmt.format(v) if abs(v) >= 100 else f"{v:.3g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


X = [dz.BY_KEY["X1"], dz.BY_KEY["X2"]]
J = [dz.BY_KEY["J1"], dz.BY_KEY["J1-C"]]
C1 = dz.BY_KEY["C1"]

# %% [markdown]
# ## 1. Heights: what fits in the gap

# %%
c1_stack = C1.base[1] + C1.cap[1] + C1.nut_h + C1.top[2]
c1_min_pipe = max(C1.guide_len + 1.0, 4.0) + 1.0
BOTTLE = [("Pro-Lift B-S12D 12 ton shorty", 6.0, 10.5, "ZORO-BJ"), ("JET JHJ-12-1/2L 12-1/2 ton low profile", 6.75, 13.375, "JET-BJ"),
          ("Sunex 4412S 12 ton short", 7.5, 14.375, "ZORO-BJ")]
rows = []
for j in X:
    rows.append(dict(tool=f"{j.key} on a 2x12 pad", closed=j.collapsed, needs=PAD + j.collapsed, lift=j.travel, reaches=PAD + j.collapsed + j.travel,
                     note=f"needs a {f'{dz.ground_hole_d(j):g}'} in hole {math.ceil(j.below[1] - PAD + 0.5)} in deep in the ground under the pad; with a packer on the head it reaches {GAP - (GAP - PAD - j.collapsed) % 0.5 + j.travel:.2f} in from a {GAP:g} in gap"))
for nm, lo, hi, tag in BOTTLE:
    rows.append(dict(tool=f"{nm} on a 2x12 pad", closed=lo, needs=PAD + lo, lift=hi - lo, reaches=PAD + hi, note=f"seller's heights [{tag}]; ram and screw together"))
rows.append(dict(tool=f"C1 with its shortest pipe ({c1_min_pipe:g} in)", closed=c1_min_pipe + c1_stack, needs=PAD + c1_min_pipe + c1_stack, lift=C1.ext,
                 reaches=PAD + c1_min_pipe + c1_stack + C1.ext, note="the pipe must swallow the screw"))
rows.append(dict(tool="C1 as drawn (12 in pipe)", closed=12 + c1_stack, needs=PAD + 12 + c1_stack, lift=C1.ext, reaches=PAD + 12 + c1_stack + C1.ext, note=""))
fit = pd.DataFrame(rows)
fit.columns = ["tool", "closed height, in", "gap it needs, in", "lift, in", "gap it can reach, in", "note"]
fit.to_csv(TAB / "low_clearance_fit.csv", index=False)
print(fit.to_string(index=False))


def stages(j, gap0=GAP):
    """Staged lift from gap0 with jack j, then the shortest bottle jack, then a short C1: list of (label, gap)."""
    S = [("start", gap0)]
    packer = math.floor((gap0 - PAD - j.collapsed) * 2) / 2            # lumber or plywood packer on the head, to the half inch below
    g = PAD + j.collapsed + packer + j.travel
    S.append((f"{j.key}: pad, jack, {frac(packer)} in packer, full stroke", g))
    S.append(("crib and shim beside it; let down 1/8 in onto the crib", g - 0.125)); g -= 0.125
    lo, hi = BOTTLE[0][1], BOTTLE[0][2]
    if g >= PAD + lo:
        g2 = min(PAD + hi, g + (hi - lo))
        S.append(("short bottle jack on the pad, full stroke", g2)); S.append(("crib and shim; let down 1/8 in", g2 - 0.125)); g = g2 - 0.125
    need = PAD + c1_min_pipe + c1_stack
    if g >= need:
        S.append((f"C1 with a {c1_min_pipe:g} in pipe fits (needs {need:.1f} in)", g))
    return S, packer


st = {j.key: stages(j) for j in X}
fig, ax = plt.subplots(figsize=(7.6, 4.2))
for i, j in enumerate(X):
    S, _ = st[j.key]
    ax.step(range(len(S)), [g for _, g in S], where="post", color=SERIES[i], label=j.key)
    ax.plot(range(len(S)), [g for _, g in S], "o", color=SERIES[i], ms=4)
for nm, lo, hi, tag in BOTTLE[:1]:
    ax.axhline(PAD + lo, color=MUTED, lw=1, ls="--"); ax.text(0.02, PAD + lo, " short bottle jack fits", va="bottom", fontsize=8, color=MUTED)
ax.axhline(PAD + c1_min_pipe + c1_stack, color=MUTED, lw=1, ls="--"); ax.text(0.02, PAD + c1_min_pipe + c1_stack, " C1 with its shortest pipe fits", va="bottom", fontsize=8, color=MUTED)
ax.set_xticks(range(len(st["X1"][0]))); ax.set_xticklabels(["start", "low jack\nstroke", "crib", "bottle jack\nstroke", "crib", "short C1\nfits"][:len(st["X1"][0])], fontsize=8)
ax.set_ylabel("gap under the beam, in"); ax.set_ylim(0); ax.set_title("From a 5 in gap to a jack that fits"); ax.legend(fontsize=8, frameon=False, loc="lower right")
fig.savefig(FIG / "LC_stages.png", dpi=150, bbox_inches="tight"); plt.close(fig)
pd.DataFrame([dict(jack=k, step=i, what=a, gap_in=round(g, 3)) for k, (S, _) in st.items() for i, (a, g) in enumerate(S)]).to_csv(TAB / "low_clearance_stages.csv", index=False)

# %% [markdown]
# ## 2. Capacity of X1 and X2

# %%
crow, lims = [], {}
for j in X:
    for nm, site in (("dry", dz.Site()), ("wet pad and beam", dz.Site(wet=True))):
        ev = dz.evaluate(j, site); g = dz.governing(ev)
        turn = next(r["allowable"] for r in ev if r["kind"] == "operation")
        f2c = dz.freestanding_allowable(j, site, 2.0)
        f2 = float(lean.loc[j.key, "2 deg"]) if (nm == "dry" and j.key in lean.index) else f2c
        tip = dz.sway_tip_angle(j, site, LIFT)[0]
        crow.append({"design": j.key, "lumber": nm, "braced allowable, lb": g["allowable"], "governed by": g["mode"].split(" (")[0],
                     "free-standing at 2 deg, lb": f2, "turning limit, lb": turn, f"tips at, deg, under {LIFT:,.0f} lb": round(tip, 1),
                     "meets all three": (g["allowable"] >= R_B) and (f2 >= R_F) and (turn >= R_T)})
        if nm == "dry":
            lims[j.key] = pd.DataFrame([dict(mode=r["mode"], allowable=r["allowable"], note=r["note"]) for r in sorted(ev, key=lambda r: r["allowable"])])
cap = pd.DataFrame(crow); cap.to_csv(TAB / "low_clearance_capacity.csv", index=False); print(cap.to_string(index=False))

# pad on soil
prow = []
ov = hs.pad_overhang_limit(1.5)
for j in X:
    for L in (12, 16, 24):
        eff = min(L, j.base[0] + 2 * ov)
        A = 11.25 * eff - math.pi / 4 * dz.pad_hole_d(j)**2
        prow.append({"design": j.key, "2x12 pad length, in": L, "length that works, in": round(eff, 1), f"soil pressure under {LIFT:,.0f} lb, psf": LIFT / A * 144,
                     "against 1,500 psf": "over" if LIFT / A * 144 > hs.SOIL_PSF else "within"})
pads = pd.DataFrame(prow); pads.to_csv(TAB / "low_clearance_pad.csv", index=False); print(pads.to_string(index=False))

# %% [markdown]
# ## 3. Torque, wrench pull and lubricant

# %%
# Thread friction: steel screw in a steel nut, dry 0.15 to 0.25, machine oil 0.11 to 0.17 [SHIGLEY-F].  Engine oil is taken as machine oil.
# No sourced coefficient was found for moly grease or anti-seize on a power screw: the torque-coefficient table for bolts [BOWMAN-K] gives
# lubricated 0.18 and anti-seize 0.12, a ratio of 2/3, so 2/3 of the oil value is used and marked as an estimate.
LUBE = [("dry, clean", 0.20, "middle of 0.15 to 0.25 [SHIGLEY-F]"), ("dry, rusty or dirty", 0.30, "assumed; above the dry range"),
        ("SAE 30 engine oil", 0.14, "middle of 0.11 to 0.17 for machine oil [SHIGLEY-F]"),
        ("moly EP grease or anti-seize", 0.095, "estimate: 2/3 of the oil value, from the ratio in [BOWMAN-K]")]


def turning(j, P, f):
    dcol = ((j.head_af or j.af) + j.screw.D + j.hole_clear) / 2
    T, Tt, lock = ck.raise_torque(j.screw, P, f, f, d_collar=dcol)
    return T, lock


trow = []
for j in [dz.BY_KEY[k] for k in ("X1", "X2", "C1", "S1", "J1", "J1-C")]:
    Pd = 1500.0 if j.role == "joist" else LIFT
    for nm, f, src in LUBE:
        T, lock = turning(j, Pd, f)
        lead = j.screw.p
        trow.append({"design": j.key, "screw": j.screw.label, "load, lb": Pd, "lubricant": nm, "friction": f, "torque, ft-lb": T / 12, "pull on an 18 in wrench, lb": T / 18,
                     "turns per inch": 1 / lead, "self-locking margin": f / (math.tan(j.screw.lead_angle) * math.cos(j.screw.half_angle))})
tq = pd.DataFrame(trow); tq.to_csv(TAB / "torque_lubricant.csv", index=False)
print(tq.to_string(index=False))

fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
for ax, k in zip(axs, ("X1", "X2")):
    j = dz.BY_KEY[k]; Ps = np.linspace(500, 7000, 30)
    for i, (nm, f, _) in enumerate(LUBE):
        ax.plot(Ps / 1000, [turning(j, p, f)[0] / 18 for p in Ps], color=SERIES[i], label=nm)
    ax.axvline(LIFT / 1000, color=MUTED, lw=1, ls="--"); ax.axvline(R_T / 1000, color=MUTED, lw=1, ls=":")
    ax.set_title(f"{k}: {j.screw.label}", fontsize=10); ax.set_xlabel("load on the jack, kip")
axs[0].set_ylabel("pull on an 18 in wrench, lb"); axs[0].legend(fontsize=7.5, frameon=False)
axs[0].text(LIFT / 1000, axs[0].get_ylim()[1], " pier", va="top", fontsize=7.5, color=MUTED); axs[0].text(R_T / 1000, axs[0].get_ylim()[1], " leading", va="top", fontsize=7.5, color=MUTED)
fig.savefig(FIG / "LC_torque.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# wrench sizes for every proposed build
ADJ = "an adjustable wrench that opens that far (jaw openings vary by maker: check)"
W = []
def wr(k, part, af, turned, src):
    W.append({"design": k, "what you turn": part, "across flats, in": frac(af), "to lift": turned, "size from": src})
wr("C1", '1"-8 coupling nut', 1.375, "the nut, on the cap plate", "two sellers' listings [ZORO-CN], [USCC]")
wr("C1A", '1-1/4"-5 Acme heavy hex nuts (pair)', 2.0, "the nut, on the cap plate", "seller's listing [ZORO], maker's page [ROTON]")
wr("S1", '1-1/2"-4 Acme hex nuts (pair)', 2.375, "the nut, on the cap plate", "maker's page [ROTON-150]")
wr("X1", '1"-8 hex nut welded on the screw', 1.5, "the screw, under the loose head plate", "seller's listing [USCC]")
wr("X2", '1-1/2"-4 Acme hex nut welded on the screw', 2.375, "the screw, under the loose head plate", "maker's page [ROTON-150]")
wr("J1", '3/4"-10 coupling nut', 1.0, "the nut, on the cap plate", "listings show 1 in (plain Grade A) and 1-1/8 in (zinc Grade 2) [ZORO-CN]: measure yours")
wr("J1-C", '1"-8 coupling nut', 1.375, "the nut, on the cap plate", "[ZORO-CN], [USCC]")
wr("TC", '1"-8 coupling nut under the post socket', 1.375, "the nut", "[ZORO-CN], [USCC]")
wr("TS", '1-1/4"-5 Acme hex nut (pair)', 2.0, "the nut, on the cap plate", "maker's page [ROTON]")
wr("M1 family", '1-1/4"-5 Acme hex nut', 2.0, "the nut, on the cap plate", "maker's page [ROTON]")
wr("TS pin", "5/8 in bolt used as the pin", 0.9375, "not turned under load", "standard hex head, recalled*")
wr("3/8 lag screws", "base and head lags", 0.5625, "-", "standard hex head, recalled*")
wr("1/4 lag screws", "joist lags on J1", 0.4375, "-", "standard hex head, recalled*")
wrench = pd.DataFrame(W); wrench.to_csv(TAB / "wrench_sizes.csv", index=False)

# %% [markdown]
# ## 4. Joist jacks

# %%
jrow = []
for size in ("2x6", "2x8", "2x10"):
    for sp in (16, 24):
        lv20, per, _ = hs.joist_prop(size, sp, 12, 20); lv50, _, _ = hs.joist_prop(size, sp, 12, 50)
        fb1 = hs.joist_stress_at_prop(size, 12, per)
        Fb = hs.FB[size] * 1.15                                   # repetitive-member factor [NDS]*
        push = Fb / fb1                                           # inches past level at which the jack alone puts the joist at its allowable bending stress
        jrow.append({"joist": size, "spacing, in": sp, "to hold level, room nearly empty (20 psf), lb": lv20, "to hold level, full code load (50 psf), lb": lv50,
                     "more for each inch pushed past level, lb": per, "push past level that reaches allowable bending, in": round(push, 2),
                     "most the jack should see, lb": lv50 + per * push})
jd = pd.DataFrame(jrow); jd.to_csv(TAB / "joist_demand.csv", index=False); print(jd.to_string(index=False))
J_LEVEL = float(jd["to hold level, full code load (50 psf), lb"].max()); J_DEM = float(jd["most the jack should see, lb"].max())
J_SAG = float(jd["more for each inch pushed past level, lb"].max())

B = dz.blk
SUP = {"2x12 pad on the ground": {}, "one solid 8x8x16 block, 2x8 cap": dict(below=[dict(w=7.25, d=16, t=1.5, grade="SP No.2 2x6/4x6")]),
       "two layers of crossed 4x4 crib": dict(below=[dict(w=10.5, d=18, t=3.5, grade="SP No.2 2x4/4x4")] * 2),
       "one 4x4 block (3.5 wide)": dict(below=[B(3.5, 3.5, 12)])}
krow, jl = [], {}
for j in J:
    site = dz.design_site(j)
    ev = dz.evaluate(j, site); g = dz.governing(ev)
    turn = next(r["allowable"] for r in ev if r["kind"] == "operation")
    steel = min(r["allowable"] for r in ev if r["kind"] == "strength")
    r = {"design": j.key, "allowable under one 2x, lb": g["allowable"], "governed by": g["mode"].split(" (")[0], "weakest steel part, lb": steel,
         "turning limit, lb": turn, "weight, lb": round(cl.weight(j), 1)}
    for nm, kw in SUP.items():
        r[f"free-standing at 2 deg on {nm}, lb"] = dz.freestanding_allowable(j, dz.design_site(j, **kw), 2.0)
    for n in (4, 10, 16):
        r[f"each in a batch of {n}, $"] = cost.batch_cost(j, n)["retail_each"]
    krow.append(r)
    jl[j.key] = pd.DataFrame([dict(mode=x["mode"], allowable=x["allowable"]) for x in sorted(ev, key=lambda x: x["allowable"])])
jc = pd.DataFrame(krow); jc.to_csv(TAB / "joist_capacity.csv", index=False); print(jc.T.to_string())

gap = J[0].lugs[2]
shim = pd.DataFrame([{"joist thickness, in": frac(t), "shim each side, in": frac((gap - t) / 2), "make it from": m} for t, m in
                     ((1.5, "1/4 plywood + 1/16 sheet metal"), (1.625, "1/4 plywood"), (1.75, "1/8 hardboard + 1/16 sheet metal"), (2.0, "1/16 sheet metal"))])
Zlag = ck.lag_lateral_steel_plate(0.25, 1.0, 0.25)

# %% [markdown]
# ## 5. Write-up

# %%
x1, x2 = cap[(cap.design == "X1") & (cap.lumber == "dry")].iloc[0], cap[(cap.design == "X2") & (cap.lumber == "dry")].iloc[0]
j1, j1c = jc.iloc[0], jc.iloc[1]
cx = {j.key: {n: cost.batch_cost(j, n) for n in (4, 10, 16)} for j in X + J}
S1k, p1 = st["X1"]; S2k, p2 = st["X2"]
tql = tq[tq.design.isin(["X1", "X2"])][["design", "lubricant", "friction", "torque, ft-lb", "pull on an 18 in wrench, lb", "self-locking margin"]]
doc = f"""# Low-clearance jacks and joist jacks

Made by `analysis/15_low_clearance.py`. Calculated, not tested. Loads are the estimates in `docs/mcilhenny.md`.
Portfolio pages with drawings, cut lists and build steps: [X1](portfolio/X1.md), [X2](portfolio/X2.md), [J1](portfolio/J1.md), [J1-C](portfolio/J1-C.md).

## Summary

- **X1 stands {frac(x1_c := X[0].collapsed)} in above its pad and lifts {frac(X[0].travel)} in.** Its coupling nut is welded through the base plate and hangs below it, so only the base plate, a wrench nut and a loose head plate are above the pad. X2 is the same layout with the 1-1/2 in Acme screw: {frac(X[1].collapsed)} in and {frac(X[1].travel)} in.
- **Both need a hole in the ground.** The nut and the screw tail pass through the pad: about {frac(dz.pad_hole_d(X[0]))} in across and {math.ceil(X[0].below[1] - PAD + 0.5)} in deep for X1, {frac(dz.pad_hole_d(X[1]))} in and {math.ceil(X[1].below[1] - PAD + 0.5)} in for X2. Without the hole the travel is under 1 in. `docs/coring_press.md` describes a tool that cuts it under a low beam.
- **From a 5 in gap, one stroke of X1 reaches {S1k[1][1]:.2f} in** (pad, jack, a {frac(p1)} in packer, full travel). A short bottle jack on a pad needs {PAD + BOTTLE[0][1]:.1f} to {PAD + BOTTLE[2][1]:.1f} in, so it fits next; a C1 with its shortest pipe needs {PAD + c1_min_pipe + c1_stack:.1f} in.
- **X1 meets all three McIlhenny pier demands:** {x1['braced allowable, lb']:,.0f} lb braced, {x1['free-standing at 2 deg, lb']:,.0f} lb free-standing at 2 degrees, screw turned under {x1['turning limit, lb']:,.0f} lb. X2: {x2['braced allowable, lb']:,.0f} / {x2['free-standing at 2 deg, lb']:,.0f} / {x2['turning limit, lb']:,.0f} lb.
- **The welds around the recessed nut carry the whole load.** One fillet is counted ({lims['X1'][lims['X1']['mode'].str.startswith('weld')].allowable.iloc[0]:,.0f} lb allowable on X1); a second is made on the other face.
- **Cost each in a batch of 4 / 10 / 16:** X1 ${cx['X1'][4]['retail_each']:.0f} / ${cx['X1'][10]['retail_each']:.0f} / ${cx['X1'][16]['retail_each']:.0f}; X2 ${cx['X2'][4]['retail_each']:.0f} / ${cx['X2'][10]['retail_each']:.0f} / ${cx['X2'][16]['retail_each']:.0f}.
- **J1 is sized to the joist.** Six inches of a 2x edge takes {j1['allowable under one 2x, lb']:,.0f} lb; J1's weakest steel part is at {j1['weakest steel part, lb']:,.0f} lb and its screw may be turned under {j1['turning limit, lb']:,.0f} lb. J1-C is the same head on C1 stock.
- **A joist needs far less than a pier:** {jd['to hold level, room nearly empty (20 psf), lb'].min():,.0f} to {J_LEVEL:,.0f} lb to hold it level, and no more than about {J_DEM:,.0f} lb before the joist itself reaches its allowable bending stress.
- **A set sag cannot be jacked out.** Pushing a 12 ft 2x10 only {jd[jd.joist == '2x10']['push past level that reaches allowable bending, in'].iloc[0]:.2f} in past level puts it at its allowable bending stress. Hold the joist where it is sound and fit the sister to it.
- **Cost each in a batch of 4 / 10 / 16:** J1 ${cx['J1'][4]['retail_each']:.0f} / ${cx['J1'][10]['retail_each']:.0f} / ${cx['J1'][16]['retail_each']:.0f}; J1-C ${cx['J1-C'][4]['retail_each']:.0f} / ${cx['J1-C'][10]['retail_each']:.0f} / ${cx['J1-C'][16]['retail_each']:.0f}.

## 1. The 5 in gap

A pier that has sunk takes the beam down with it. With 5 in between soil and beam, a 1-1/2 in pad leaves 3-1/2 in for a jack.
A screw that stands above its nut cannot do much in that height: the travel is the height less the plates and one screw diameter of thread, about 1-3/4 in from a 4-3/8 in jack.
X1 and X2 put the nut and the screw tail below the base plate instead, in a hole through the pad and into the ground.

![X1](../cad/img/X1.png)

{md(fit, '{:,.2f}')}

### A staged lift

![stages](../results/figs/LC_stages.png)

| step | X1: gap, in | X2: gap, in |
|---|---|---|
""" + "\n".join(f"| {a if 'X1' not in a else a.replace('X1: ', '')} | {g:.2f} | {S2k[i][1]:.2f} |" for i, (a, g) in enumerate(S1k)) + f"""

X2 uses a {frac(p2)} in packer in step 1. Rules for every step:

1. Make the hole first, then bed the pad level over it. Under a beam with a 5 in gap there is no room to dig straight down: the coring press (`docs/coring_press.md`) cuts X1's hole using the beam as its reaction. Grain of the pad across the beam.
2. Put the packer between the head plate and the beam, not under the jack.
3. Build a crib beside the jack before lifting and follow the beam up with shims, never more than 1/2 in behind. The pad, the packer and the crib are each one defined piece: `docs/site_kit.md` (pad A is the 1-1/2 in pad these heights assume; pad B is the 3 in pad that keeps the soil within its presumptive value).
4. Lift one pier at most 1/4 in ahead of its neighbors unless the neighbors are free to follow (`docs/mcilhenny.md`).
5. Let the beam down onto the crib before moving the jack. Nobody reaches under a beam that is held by a jack alone.

If the hole cannot be made (rock, a footing, a pipe), stack two pads with the hole through both: the stack is {2 * PAD + X[0].collapsed:.2f} in, and the screw has about {2 * PAD - X[0].below[0]:.1f} in of travel before its tail reaches the ground. Lift, shim, add a third pad, repeat.

## 2. Capacity of X1 and X2

{md(cap)}

Demands: {R_B:,.0f} lb braced, {R_F:,.0f} lb free-standing at 2 degrees, {R_T:,.0f} lb while turning. Free-standing values with dry lumber are the lower of the stack model and the closed form (`analysis/02`); wet values are closed form only.

### X1 limit states, plumb, dry

{md(lims['X1'])}

### X2 limit states, plumb, dry

{md(lims['X2'])}

- **The base plate governs when dry.** Its first yield around the nut sets the allowable; the wood bearing limits are next.
- **The base plate bears on less wood than it looks:** the pad hole takes {math.pi / 4 * dz.pad_hole_d(X[0])**2:.1f} sq in of X1's 16 and {math.pi / 4 * dz.pad_hole_d(X[1])**2:.1f} of X2's 36. That is counted.
- **Lean matters little at this height.** At full travel X1 is {X[0].height:.1f} in tall on a 4 in base; under {LIFT:,.0f} lb the closed form tips it at about {x1[f'tips at, deg, under {LIFT:,.0f} lb']:.0f} degrees. The loose head plate is a hinge, so the screw is not bent by a beam that is out of square.
- **The base plate was checked in a solid model** (`analysis/03_solid_fea.py f6`): the peak stress around the nut is {rec.loc['X1', 'plate_vm_psi_per_kip'] / rec.loc['X1', 'strip_cantilever_psi_per_kip']:.2f} (X1) and {rec.loc['X2', 'plate_vm_psi_per_kip'] / rec.loc['X2', 'strip_cantilever_psi_per_kip']:.2f} (X2) times a simple strip value; first yield at {rec.loc['X1', 'first_yield_lb']:,.0f} and {rec.loc['X2', 'first_yield_lb']:,.0f} lb. The allowable is held at or below that. The welds are checked by hand only.

![X1 base plate](../results/figs/L3_recess_X1.png)

### The pad

{md(pads)}

A 2x pad spreads load only about {ov:.0f} in past the base plate before it bends or shears (`osj/house.py`), so a longer pad does not help.
Every case is over the 1,500 psf presumptive value [IRC-SOIL]. That value is for permanent footings; under a jack the pad will bed in, and part of the first stroke goes into the ground.
A second 2x12 crosswise under the first (hole through both) brings X1 to about {LIFT / (11.25 * min(24, 11.25 + 2 * ov)) * 144:,.0f} psf.

## 3. Turning effort and lubricant

![wrench pull](../results/figs/LC_torque.png)

{md(tql, '{:,.1f}')}

Load {LIFT:,.0f} lb. Self-locking margin is the friction divided by what the thread needs to hold without turning back; collar friction adds to it.
Lubricant choice, sources and prices are in [`docs/supplies.md`](supplies.md).

- **X1** rises 1/8 in per turn: 28 turns for the full stroke, a sixth of a turn per bite of an open-end wrench under the beam.
- **X2** rises 1/4 in per turn for about {tq[(tq.design == 'X2') & (tq.lubricant == 'SAE 30 engine oil')]['torque, ft-lb'].iloc[0] / tq[(tq.design == 'X1') & (tq.lubricant == 'SAE 30 engine oil')]['torque, ft-lb'].iloc[0]:.1f} times the torque.
- **Grease both the thread and the top of the wrench nut**, where it rubs the loose head plate. That rubbing face is about half the torque.

## 4. Joist jacks

![J1](../cad/img/J1.png)

The head is a 4 x 6 plate with two 1/4 x 2 flats welded on edge, {frac(gap)} in apart: a channel that holds one joist loosely. Shims take up the difference, and one 1/4 x 1-1/2 lag through a 5/16 in hole in each side ties the head to the joist.
The jack stands on solid blocks or cribbing built up to within reach.

### What a joist asks of the jack (estimated)

Joists span 12 ft from the eave beam to the spine. Lifting at mid-span:

{md(jd)}

- **Holding a joist level takes 5/8 of the load on it.** With the room nearly empty that is a few hundred pounds.
- **Pushing past level bends the joist the other way, and it has little room for that.** The fourth column is the push at which the jack force alone brings a No.2 joist to its allowable bending stress (bending values recalled*, with the 1.15 repetitive-member factor). Deeper joists are stiffer, so they get there sooner.
- **So a sag that has set over a century stays.** Lift until the joist is carrying nothing or the floor above starts to move, then stop. A sister is scribed or planed to the old joist, or the floor is shimmed off the sister.
- **The most a joist jack should see is about {J_DEM:,.0f} lb.** Feeling much more than that at the wrench means something else is being lifted: a partition, the subfloor nailed to its neighbors, or the beam.
- **1920 joists may be full-size and denser** than the dressed No.2 sizes used here. Measure them.

### Capacity

{md(jc.set_index('design').T.reset_index().rename(columns=dict(index='')))}

#### J1 limit states under one 2x

{md(jl['J1'])}

- **The joist edge governs both:** 1-1/2 in x 6 in x 565 psi = {1.5 * 6 * 565:,.0f} lb. J1's steel is sized just above that; J1-C carries steel it cannot use.
- **Free-standing values are low because a 2x edge gives the head almost nothing to rock on.** Lag the head to the joist: the floor then holds the top, and the braced value applies.
- **Two 1/4 in lags hold about {2 * Zlag:,.0f} lb sideways** (NDS yield-limit value, recalled equations*). They keep the head on the joist; they carry no lift load.
- **On hollow concrete block,** put a solid cap block or a 2x across the webs under the base plate. Hollow cells crack under a point load.

### Fitting the channel

{md(shim)}

Drive the lags after the shims are in. For a sister, set the jack 6 to 12 in to one side of where the new joist's end will bear, or lift on the old joist and slide the sister past the lugs: the channel is open at both ends.

## Not done

- No test of any kind. Proof-load each jack to 1.5 times its working load with cribbing beside it before trusting it.
- The fillet welds around the recessed nut are not in the solid model.
- Under a beam whose underside slopes: the screw stress of X1 and X2 with their loose heads is on [`head_options.md`](head_options.md), from a solid model with the base plate held; the same case with the base on its pad was not run.
- Soil bearing is a presumptive code value, not measured.
- A wedge-type low jack was not designed; it would need no hole but has about 1 in of lift.
"""
(DOC / "low_clearance.md").write_text(dual(doc))
print("wrote docs/low_clearance.md")
