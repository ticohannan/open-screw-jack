# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 10 - Design search: cost-optimized and strength-and-stability-optimized short jacks
# Run from the repo root:  `python analysis/10_optimize.py`
# Every combination of the stock sizes below is checked with the Layer-1 limit states and the closed-form
# rocking estimate, priced per inch of stock used, and filtered against the McIlhenny house demands.
# Writes `results/tables/opt_candidates.csv`, `opt_pareto.csv`, `results/figs/O_pareto.png`.

# %%
import sys, pathlib, itertools, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
from osj import designs as dz, cost, cutlist as cl
from osj.data import Pipe
from osj.plotstyle import use, SERIES, MUTED, note
plt = use()
TAB, FIG = ROOT / "results/tables", ROOT / "results/figs"
SITE = dz.SITES["4x beam"]
# demands from analysis/09_mcilhenny.py (heaviest pier, 8 ft spacing on the spine)
import json
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
R_BRACED, R_FREE, R_TURN = dem["braced_required_lb"], dem["free_required_lb"], dem["turn_required_lb"]

# A standard 1 in x 6 hex bolt has about 2-1/4 in of thread, too little for a long nut plus travel, so only all-thread is searched.
SCREWS = {  # name: (thread, material, bolt?, guide pipe or plate, guide clearance)
    '1"-8 rod':         (dz.UNC_1, "LCROD", False, Pipe("1"), 1.049 - 1.0),
    '1-1/4"-7 rod':     (dz.UNC_1_1_4, "LCROD", False, Pipe("1-1/4", 80), 1.278 - 1.25),
    '1-1/4"-5 Acme':    (dz.ACME_1_1_4, "ACME-LC", False, Pipe("1-1/4", 80), 1.278 - 1.25),
    '1-1/2"-4 Acme':    (dz.ACME_1_1_2, "ACME-LC", False, "plate", 0.0625),
}
PIPES = {"2": (Pipe("2"), 4.0), "2-1/2": (Pipe("2-1/2"), 4.0), "3": (Pipe("3"), 4.5)}


def make(scr, long_nut, guide, pipe, base, bt, hl, ht, ext, lag):
    th, mat, bolt, gp, clr = SCREWS[scr]
    if bolt and (guide or ext > 4):
        return None                                   # a 6 in bolt cannot reach through a guide
    body, cap = PIPES[pipe]
    heavy = th.D > 1.0
    nh = dz.nut_height(th.D, heavy)
    kw = dict(body=body, body_len=12, base=(base, bt), cap=(cap, bt), screw=th, screw_mat=mat, ext=ext, nut_heavy=heavy,
              top=("plate", 4, ht), head_len=hl, weld=(0.1875, "E7018"), lag=(dz.LAG38 if lag else None))
    if long_nut:
        kw["nut_len"] = 2.75 if th.form == "UN" and th.D == 1.0 else (2 * nh)
        if th.form == "UN" and th.D > 1.0:
            return None                               # no cheap long nut priced for 1-1/4-7
    if guide:
        gl = 5.0 if th.D > 1.0 else 3.875
        kw.update(guide_len=gl, guide_slop=clr / gl)
        if gp == "plate":
            kw["guide_plate"] = (2.125, 0.375)
            if pipe != "3":
                return None
        else:
            kw["guide_pipe"] = gp
            if gp.OD > body.ID - 0.1:
                return None
    elif not bolt and th.form == "ACME":
        pass
    return dz.Jack("cand", "", "search", **kw)


rows = []
grid = itertools.product(SCREWS, (False, True), (False, True), PIPES, (4, 5, 6, 8), (0.375, 0.5), (4, 6, 8),
                         (0.375, 0.5, 0.75), (3.0, 4.0, 5.0), (False, True))
for scr, ln, gd, pp, b, bt, hl, ht, ext, lag in grid:
    j = make(scr, ln, gd, pp, b, bt, hl, ht, ext, lag)
    if j is None:
        continue
    ev = dz.evaluate(j, SITE)
    braced = dz.governing(ev)["allowable"]
    turn = next(r["allowable"] for r in ev if "turning" in r["mode"])
    rows.append(dict(screw=scr, long_nut=ln, guide=gd, pipe=pp, base=b, plate_t=bt, head_len=hl, head_t=ht, ext=ext, lag=lag,
                     braced=braced, governs=dz.governing(ev)["mode"], turn=turn, cost=cost.prorata_each(j), weight=cl.weight(j),
                     _j=j))
df = pd.DataFrame(rows)
print(len(df), "candidates built")
ok = df[(df.braced >= R_BRACED) & (df.turn >= R_TURN)].copy()
print(len(ok), "meet the braced and turning demands")
# free-standing capacity is the slow part: only for candidates that are not dominated on (cost, braced) within their screw/guide family
ok["free2"] = [dz.freestanding_allowable(j, SITE, 2.0) for j in ok._j]
ok["free2_lagged"] = [dz.freestanding_allowable(j, SITE, 2.0, lagged=True) if j.lag else np.nan for j in ok._j]
ok["tip_deg_at_demand"] = [dz.sway_tip_angle(j, SITE, R_FREE)[0] for j in ok._j]
ok = ok.drop(columns="_j")
ok.round(2).to_csv(TAB / "opt_candidates.csv", index=False)
feas = ok[ok.free2 >= R_FREE]
print(len(feas), "also meet the free-standing demand")

# Pareto front: lowest cost for a given free-standing capacity
feas_s = feas.sort_values(["cost", "free2"], ascending=[True, False])
front, best = [], -1.0
for _, r in feas_s.iterrows():
    if r.free2 > best + 1.0:
        front.append(r); best = r.free2
front = pd.DataFrame(front)
front.round(2).to_csv(TAB / "opt_pareto.csv", index=False)
pd.set_option("display.width", 250)
print(front[["screw", "long_nut", "guide", "pipe", "base", "plate_t", "head_len", "head_t", "ext", "lag", "braced", "turn", "free2", "cost", "weight"]].round(1).to_string(index=False))
cheapest = feas_s.iloc[0]
strongest = feas.sort_values(["free2", "cost"], ascending=[False, True]).iloc[0]
knee = front.assign(v=front.free2 / front.cost).sort_values("v", ascending=False).iloc[0]
pick = pd.DataFrame([cheapest, knee, strongest]); pick.insert(0, "pick", ["lowest cost", "most free-standing capacity per dollar", "most free-standing capacity"])
pick.round(2).to_csv(TAB / "opt_picks.csv", index=False)
print(pick.drop(columns=["governs"]).round(1).to_string(index=False))
# what the hold-only relaxation (lift with a bottle jack) would buy
hold = df[(df.braced >= R_BRACED)].sort_values("cost").head(1)
print("cheapest hold-only:", hold.drop(columns=["_j"]).round(1).to_string(index=False))

fig, ax = plt.subplots(figsize=(7.6, 4.6))
for i, (scr, g) in enumerate(feas.groupby("screw")):
    ax.scatter(g.cost, g.free2 / 1000, s=9, color=SERIES[i % len(SERIES)], alpha=0.35, label=scr, linewidths=0)
ax.plot(front.cost, front.free2 / 1000, "-", color="#0b0b0b", lw=1.5, label="lowest cost for the capacity")
for _, r in pick.iterrows():
    ax.annotate(r.pick, (r.cost, r.free2 / 1000), xytext=(6, 6), textcoords="offset points", fontsize=8)
    ax.plot([r.cost], [r.free2 / 1000], "o", ms=7, mfc="none", mec="#0b0b0b")
ax.axhline(R_FREE / 1000, color=MUTED, lw=1, ls="--"); ax.text(feas.cost.max(), R_FREE / 1000, " demand", va="bottom", ha="right", fontsize=8, color=MUTED)
ax.set_xlabel("material cost per jack, $ (per inch of stock used)"); ax.set_ylabel("free-standing allowable at 2° lean, kip")
ax.set_title("Short-jack design search: candidates that meet all three McIlhenny demands")
ax.legend(fontsize=8, frameon=False, loc="lower right")
fig.savefig(FIG / "O_pareto.png", dpi=150, bbox_inches="tight")

# %% [markdown]
# ## Write-up

# %%
import copy
def md(df, fmt="{:,.0f}"):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (bool, np.bool_)):
                cells.append("yes" if v else "no")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (fmt.format(v) if abs(v) >= 100 else f"{v:.3g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


cols = ["screw", "long_nut", "guide", "pipe", "base", "plate_t", "head_len", "head_t", "ext", "braced", "turn", "free2", "cost", "weight"]
ren = dict(long_nut="long nut", plate_t="plate thickness", head_len="head length", head_t="head thickness", ext="screw exposed", braced="braced allowable, lb",
           turn="turning limit, lb", free2="free-standing at 2 deg, lb", cost="cost, $", weight="weight, lb")
byscrew = feas.sort_values("cost").groupby("screw").head(1)[cols].rename(columns=ren)
guided = feas[feas.guide].sort_values("cost").head(1); unguided = feas[~feas.guide & (feas.screw.isin(guided.screw))].sort_values("cost").head(1)
final = []
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant") if (TAB / "allowable_vs_lean.csv").exists() else None
for k in ("D1-B", "M1-F", "M1-H", "C1", "S1"):
    j = dz.BY_KEY[k]; ev = dz.evaluate(j, SITE)
    sad = copy.deepcopy(j); sad.top = ("plate", 3, .375); sad.head_len = 8.0; sad.head_stiff = True; sad.lugs = (2.0, .375, 1.625)
    final.append({"design": k, "braced allowable, lb": dz.governing(ev)["allowable"], "turning limit, lb": next(r["allowable"] for r in ev if "turning" in r["mode"]),
                  "free-standing at 2 deg, closed form, lb": dz.freestanding_allowable(j, SITE, 2.0),
                  "free-standing at 2 deg, with the stack model, lb": float(lean.loc[k, "2 deg"]) if lean is not None and k in lean.index else np.nan,
                  "lagged, closed form, lb": dz.freestanding_allowable(j, SITE, 2.0, lagged=True) if j.lag else np.nan,
                  "on a single 2x, flat head, lb": dz.governing(dz.evaluate(j, dz.SITES["2x on edge"]))["allowable"],
                  "on a single 2x, saddle head, lb": dz.governing(dz.evaluate(sad, dz.SITES["2x on edge"]))["allowable"],
                  "cost, stock used, $": cost.prorata_each(j), "weight, lb": cl.weight(j)})
# the search's present lowest-cost pick, as a twin of C1 (same pipe, plates and head; 1-1/4 in-5 Acme screw, two heavy hex nuts)
import dataclasses
c1 = dz.BY_KEY["C1"]
twin = dataclasses.replace(c1, key="C1 with a 1-1/4 in Acme screw", screw=dz.ACME_1_1_4, screw_mat="ACME-LC", nut_heavy=True, nut_len=2.5, af_nut=None)
ev = dz.evaluate(twin, SITE)
final.append({"design": twin.key, "braced allowable, lb": dz.governing(ev)["allowable"], "turning limit, lb": next(r["allowable"] for r in ev if "turning" in r["mode"]),
              "free-standing at 2 deg, closed form, lb": dz.freestanding_allowable(twin, SITE, 2.0), "free-standing at 2 deg, with the stack model, lb": np.nan,
              "lagged, closed form, lb": dz.freestanding_allowable(twin, SITE, 2.0, lagged=True), "on a single 2x, flat head, lb": dz.governing(dz.evaluate(twin, dz.SITES["2x on edge"]))["allowable"],
              "on a single 2x, saddle head, lb": np.nan, "cost, stock used, $": cost.prorata_each(twin), "weight, lb": cl.weight(twin)})
bc1, btw = cost.batch_cost(c1, 10)["retail_each"], cost.batch_cost(twin, 10)["retail_each"]
ROTON_NUT = 20.30                              # the maker's own 1-1/4-5 hex nut, each [ROTON]
nutline = next(l for l in cost.batch_cost(twin, 10)["lines"] if "Acme" in l["item"] and "nut" in l["item"])
btw_roton = btw - nutline["cost"] / 10 + 2 * ROTON_NUT
final = pd.DataFrame(final); final.to_csv(TAB / "opt_final.csv", index=False)
fin = final.set_index("design")
bk = pd.read_csv(TAB / "fea_whole_jack_buckling.csv").set_index("variant")
S = f"""# Design search: cost-optimized and strength-optimized builds

Made by `analysis/10_optimize.py`. Everything here is calculated, not tested.

## Summary

- **Cost build, C1:** 2 in pipe, 1 in-8 all-thread, a coupling nut, every plate from one 3/8 x 4 flat bar. It meets all three McIlhenny demands with all-thread and a coupling nut, which fastener suppliers stock in plain finish.
- **C1A replaces C1 as the first cost build.** With the prices corrected on 2026-11-25 (plain rod, listed coupling nut), the search's lowest-cost pick is the same jack with a 1-1/4 in-5 Acme screw and two nuts: ${btw:.0f} against ${bc1:.0f} each at ten, and {fin.loc[twin.key, 'free-standing at 2 deg, closed form, lb']:,.0f} lb free-standing at 2 degrees against {fin.loc['C1', 'free-standing at 2 deg, closed form, lb']:,.0f} lb. It is built as C1A (`portfolio/C1A.md`). Its nut price is confirmed at Zoro (12 for $38.28, plain Grade 5); the next listings are $8.66 and $11.99 each, and with the maker's own nut at $20.30 it costs about ${btw_roton:.0f}, when C1 is cheaper. The nuts sit loose on the cap plate, so their medium-carbon steel is never welded.
- **Strength build, S1:** 2 in pipe, 1-1/2 in-4 Acme screw with two nuts, 6 x 3/8 base, 4 x 8 x 3/4 head. It gives the most free-standing capacity per dollar: about {final.set_index('design').loc['S1', 'free-standing at 2 deg, with the stack model, lb']:,.0f} lb at 2 degrees against {final.set_index('design').loc['M1-H', 'free-standing at 2 deg, with the stack model, lb']:,.0f} lb for the earlier M1-H, at less weight.
- **The screw diameter is what buys stability.** Tipping is governed by the screw bending at both ends of its exposed length. A wider base, a thicker pipe or a guide sleeve changes little.
- **A long nut is what lets the screw lift.** One standard nut limits turning under load to about 2,000 lb (1 in-8) or 3,300 lb (1-1/4 in Acme). A coupling nut or two nuts run together doubles or triples that for a few dollars.
- **For a 2x on edge, change the head, not the jack.** An 8 in saddle with side lugs raises the allowable on a single joist to 6,780 lb on any of these builds.
- **Tall:** a treated 4x4 on a screw foot (TC) is the cheap build; 2 in pipe telescoping in 2-1/2 in (TS) is the strong one. See `mcilhenny.md` section 7 and `ranking.md`.

## Demands

From `mcilhenny.md`: braced allowable at least {R_BRACED:,.0f} lb, free-standing at 2 degrees at least {R_FREE:,.0f} lb, screw turned under at least {R_TURN:,.0f} lb.

## What was searched

{len(df):,} combinations of: screw (1 in-8 all-thread, 1-1/4 in-7 all-thread, 1-1/4 in-5 Acme, 1-1/2 in-4 Acme); one nut or a long nut; with or without a guide;
pipe 2, 2-1/2 or 3 in Schedule 40; base 4, 5, 6 or 8 in square; plates 3/8 or 1/2 in; head 4 in wide by 4, 6 or 8 in long, 3/8, 1/2 or 3/4 in thick; 3, 4 or 5 in of screw exposed.
Each was checked with the limit states of `osj/designs.py` against a 4x beam, priced per inch of stock, and given a closed-form free-standing allowable at 2 degrees.
{len(ok):,} meet the braced and turning demands; {len(feas):,} also meet the free-standing demand.

A standard 1 in x 6 hex bolt has only about 2-1/4 in of thread, too little for a long nut plus travel, so the bolt of the published D1 design was not searched.

![search](../results/figs/O_pareto.png)

Cheapest passing combination for each screw:

{md(byscrew)}

Lowest cost for each step up in free-standing capacity:

{md(front[cols].rename(columns=ren))}

## Reading

1. **Screw diameter.** Along the front, capacity steps up with the screw: 1 in, then 1-1/4 in Acme, then 1-1/2 in Acme. Within one screw size the head and base add a few hundred pounds.
2. **Exposed length.** Every combination on the front keeps 3 in of screw exposed. Use a longer pipe, not a longer screw, to gain height.
3. **Guide sleeve.** No guided combination is on the front. In this model a guide fixes the screw at its root, but the clearance it needs lets the screw tilt first, and that uses up lean. Cheapest passing guided build: ${guided.cost.iloc[0]:.0f} for {guided.free2.iloc[0]:,.0f} lb; the same screw without a guide: ${unguided.cost.iloc[0]:.0f} for {unguided.free2.iloc[0]:,.0f} lb. The guided M1 designs stay in the repo; contact analysis in SolidWorks is the way to settle this (`handoff/solidworks/KIT_GAPS.md` G4).
4. **Pipe.** A 2 in pipe is enough. The 1-1/2 in Acme nut is 2-3/8 in across flats and sits directly over the pipe wall, so the cap plate is not in bending.
5. **Lag holes.** Lagging the plates changes little on the 1 in screw and adds about {final.set_index('design').loc['S1', 'lagged, closed form, lb'] - final.set_index('design').loc['S1', 'free-standing at 2 deg, closed form, lb']:,.0f} lb on S1 (closed form). They are there to stop kick-out.

## The builds chosen, and what was added to the search result

- **C1** was the lowest-cost pick when the search was first run, with a 4 x 6 head instead of 4 x 4 to make room for two lag holes on the beam's center line. At today's prices its Acme twin (last row, built as C1A) is a dollar or two cheaper and carries more sideways.
- **S1** is the "most free-standing capacity per dollar" pick with a second nut (turning limit 9,400 lb instead of 4,700 lb) and lag holes in base and head.

{md(final)}

The stack-model column is the value used on the design sheets (the lower of the OpenSeesPy model and the closed form at every load).
Whole-jack elastic buckling by CalculiX: C1 {bk.loc['C1', 'solid_fe_pcr_kip']:.0f} kip, S1 {bk.loc['S1', 'solid_fe_pcr_kip']:.0f} kip (`results/tables/fea_whole_jack_buckling.csv`), far above the allowables.

## Heads for 2x and 4x lumber

| Head | For | Allowable on a 4x beam | on a single 2x on edge |
|---|---|---|---|
| 4 x 6 x 3/8 plate (C1) | 4x beams, doubled 2x, flat wall plates | {final.set_index('design').loc['C1', 'braced allowable, lb']:,.0f} lb | {final.set_index('design').loc['C1', 'on a single 2x, flat head, lb']:,.0f} lb |
| 4 x 8 x 3/4 plate (S1) | the same, heavier piers | {final.set_index('design').loc['S1', 'braced allowable, lb']:,.0f} lb | {final.set_index('design').loc['S1', 'on a single 2x, flat head, lb']:,.0f} lb |
| 3 x 8 x 3/8 saddle, two 3/8 x 2 lugs 1-5/8 in apart | one joist or rafter on edge | not for 4x | {final.set_index('design').loc['C1', 'on a single 2x, saddle head, lb']:,.0f} lb |

The saddle welds to the screw end in place of the flat head. Its lugs stiffen the plate along its whole length and stop the joist rolling; put one screw through each lug into the joist.
For several joists use a 4x6 on edge or a 6x6 as a spreader (`mcilhenny.md` section 4).

## What the search does not cover

- Fatigue, corrosion and weld quality.
- Wear of the screw beyond the flank-pressure limit used for turning under load.
- Anything above 3 in of pipe or 8 in of base.
- Prices read from one listing each (`cost.md`). The lowest-cost pick turns on the price of the 1-1/4 in Acme nut.
"""
(ROOT / "docs/optimization.md").write_text(dual(S))
print("wrote docs/optimization.md")
