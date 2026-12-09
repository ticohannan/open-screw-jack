# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 11 - Material cost for 4, 10 and 16 jacks, and a ranking on safety, usability and cost
# Run from the repo root:  `python analysis/11_cost_ranking.py`   (after 01, 02, 09)
# Writes `docs/cost.md`, `docs/ranking.md`, `results/tables/cost_*.csv`, `ranking.csv`, `results/figs/R_*.png`.

# %%
import sys, pathlib, math, json
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
from osj import designs as dz, cost, cutlist as cl, tall
from osj.plotstyle import use, SERIES, MUTED, STATUS, INK2
plt = use()
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
QTY = (4, 10, 16)
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
l1 = pd.read_csv(TAB / "summary_layer1.csv").set_index("variant")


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


# %% [markdown]
# ## 1. Cost

# %%
crow, lines10 = [], {}
for j in dz.VARIANTS + dz.TALL_VARIANTS:
    r = {"design": j.key}
    for n in QTY:
        b = cost.batch_cost(j, n)
        r[f"{n} jacks: each, $"] = b["retail_each"]; r[f"{n}: surplus steel, each, $"] = b["surplus_each"]
        if n == 10:
            r["share of the 10-jack cost that is estimated"] = b["estimated_share"]; lines10[j.key] = b["lines"]
    r["one jack, stock used only, $"] = round(cost.prorata_each(j), 2)
    r["weight, lb"] = round(cl.weight(j), 1)
    crow.append(r)
costs = pd.DataFrame(crow); costs.to_csv(TAB / "cost_by_quantity.csv", index=False)
print(costs.to_string(index=False))
pd.concat([pd.DataFrame(v).assign(design=k) for k, v in lines10.items()]).to_csv(TAB / "cost_lines_10.csv", index=False)

# %% [markdown]
# ## 2. Ranking of the short jacks

# %%
R_B, R_F, R_T, LIFT = dem["braced_required_lb"], dem["free_required_lb"], dem["turn_required_lb"], dem["lift_reaction_lb"]
rows = []
for j in [v for v in dz.VARIANTS if v.role == "pier"]:       # the low-clearance and joist jacks do other jobs: see docs/low_clearance.md
    k = j.key
    braced = float(l1.loc[k, "allow_lb"]); turn = float(l1.loc[k, "turn_under_load_lb"])
    free2 = float(lean.loc[k, "2 deg"]) if k in lean.index else 0.0
    two_x = dz.governing(dz.evaluate(j, dz.SITES["2x on edge"]))["allowable"] if k != "D4" else braced
    tip = dz.sway_tip_angle(j, dz.Site(), LIFT)[0] if k != "D4" else 0.0
    w = cl.weight(j)
    wl = sum(L for _, _, L in cl.welds(j))
    cuts = sum(r["qty"] for r in cl.cutlist(j) if r["stock"][0] in ("flat", "pipe", "rod"))
    holes = sum(1 for r in cl.cutlist(j) if r["holes"])
    rod = cost.ROD.get((j.screw.label, j.screw_mat))
    mail = j.screw.form == "ACME" or bool(rod and all(o[3] not in ("SSLP", "TIM") for o in rod))   # screw stock only sold online (plain all-thread too)
    rated = min(braced / 2.0, free2, turn / 1.5)
    rated_hold = min(braced / 2.0, free2)
    safety = 10 * (0.40 * min(1, braced / R_B) + 0.30 * min(1, free2 / R_F) + 0.15 * min(1, tip / 10.0) + 0.15 * min(1, two_x / LIFT))
    effort = wl + 3 * cuts + 4 * holes                       # weld inches + 3 per cut + 4 per drilled part
    rows.append(dict(design=k, braced=braced, free2=free2, turn=turn, on_2x=round(two_x, -1), tip_deg=round(tip, 1), weight=round(w, 1),
                     travel=(j.travel if j.recess else j.ext), weld_in=round(wl), cuts=cuts, drilled=holes, mail_order=mail, effort=effort,
                     rated_pier_lb=round(rated, -1), rated_hold_only_lb=round(rated_hold, -1), safety=round(safety, 1)))
rk = pd.DataFrame(rows).merge(costs[["design"] + [f"{n} jacks: each, $" for n in QTY] + [f"{n}: surplus steel, each, $" for n in QTY]], on="design")
emax = rk.effort.max()
rk["usability"] = (10 * (0.35 * np.minimum(1, rk.turn / R_T) + 0.15 * np.clip((45 - rk.weight) / 30, 0, 1) + 0.15 * np.minimum(1, rk.travel / 5.0)
                         + 0.20 * (1 - rk.effort / emax) + 0.15 * np.where(rk.mail_order, 0.6, 1.0))).round(1)
rk["meets_all_three"] = (rk.braced >= R_B) & (rk.free2 >= R_F) & (rk.turn >= R_T)
rk["meets_hold_only"] = (rk.braced >= R_B) & (rk.free2 >= R_F)
for n in QTY:
    rk[f"$ per kip of rated pier load ({n})"] = np.where(rk.rated_pier_lb > 0, rk[f"{n} jacks: each, $"] / (rk.rated_pier_lb / 1000), np.nan).round(1)
c10 = rk["10 jacks: each, $"]
rk["cost score"] = (10 * (1 - (c10 - c10.min()) / (c10.max() - c10.min()))).round(1)
rk["overall"] = (0.45 * rk.safety + 0.30 * rk.usability + 0.25 * rk["cost score"]).round(1)
rk = rk.sort_values(["meets_all_three", "meets_hold_only", "overall"], ascending=[False, False, False]).reset_index(drop=True)
rk.insert(0, "rank", rk.index + 1)
rk.to_csv(TAB / "ranking.csv", index=False)
pd.set_option("display.width", 260)
print(rk[["rank", "design", "meets_all_three", "meets_hold_only", "safety", "usability", "cost score", "overall", "rated_pier_lb", "10 jacks: each, $", "weight"]].to_string(index=False))

# tall
trows = []
for k in dz.TALL_KEYS:
    for h in (7, 8, 9):
        j = dz.tall_jack(k, h)
        a, g, _ = tall.braced(j, wet=(k == "TC"))
        r = {"design": k, "height, ft": h, "allowable held at both ends, lb": round(a, -1), "weight, lb": round(cl.weight(j), 1)}
        for n in QTY:
            b = cost.batch_cost(j, n)
            r[f"{n}: each, $"] = b["retail_each"]; r[f"{n}: surplus, each, $"] = b["surplus_each"]
        r["$ per kip (10)"] = round(r["10: each, $"] / (a / 1000), 1)
        trows.append(r)
tallc = pd.DataFrame(trows); tallc.to_csv(TAB / "cost_tall.csv", index=False); print(tallc.to_string(index=False))

# %% [markdown]
# ## 3. Figures

# %%
fig, ax = plt.subplots(figsize=(7.8, 4.8))
for ok, col, lab in ((True, SERIES[0], "meets all three demands"), (False, MUTED, "does not")):
    s = rk[rk.meets_all_three == ok]
    ax.scatter(s["10 jacks: each, $"], s.rated_pier_lb / 1000, s=42, color=col, label=lab, zorder=3, edgecolor="#fcfcfb", linewidth=1.5)
for _, r in rk.iterrows():
    ax.annotate(r.design, (r["10 jacks: each, $"], r.rated_pier_lb / 1000), xytext=(5, 4), textcoords="offset points", fontsize=8, color=INK2)
ax.axhline(LIFT / 1000, color=MUTED, lw=1, ls="--"); ax.text(ax.get_xlim()[1], LIFT / 1000, "McIlhenny pier while lifting ", ha="right", va="bottom", fontsize=8, color=MUTED)
ax.set_xlabel("material cost per jack in a batch of 10, $"); ax.set_ylabel("rated pier load, kip")
ax.set_title("Short jacks: what a dollar buys"); ax.legend(fontsize=8, frameon=False, loc="upper left")
ax.text(0, -0.17, "Rated pier load = the least of: braced allowable / 2, free-standing allowable at 2 degrees, turning limit / 1.5.", transform=ax.transAxes, fontsize=7.5, color=MUTED)
fig.savefig(FIG / "R_cost_vs_capacity.png", dpi=150, bbox_inches="tight")

fig, ax = plt.subplots(figsize=(7.8, 5.2))
o = rk.sort_values("overall")
y = np.arange(len(o)); h = 0.26
for i, (c, lab) in enumerate((("safety", "safety"), ("usability", "usability"), ("cost score", "cost (batch of 10)"))):
    ax.barh(y + (1 - i) * h, o[c], h * 0.9, color=SERIES[i], label=lab)
ax.set_yticks(y); ax.set_yticklabels([f"{d}{'' if m else ' *'}" for d, m in zip(o.design, o.meets_all_three)], fontsize=8.5)
ax.set_xlabel("score, 0 to 10"); ax.set_xlim(0, 10); ax.set_title("Short jacks scored on safety, usability and cost")
ax.legend(fontsize=8, frameon=False, loc="lower right"); ax.grid(axis="y", visible=False)
ax.text(0, -0.12, "* does not meet all three McIlhenny demands. Weights and formulas: docs/ranking.md.", transform=ax.transAxes, fontsize=7.5, color=MUTED)
fig.savefig(FIG / "R_scores.png", dpi=150, bbox_inches="tight")

fig, ax = plt.subplots(figsize=(7.8, 4.4))
show = costs[costs.design.isin(["D1-B", "M2", "D3-B", "M1-F", "M1-H", "C1", "C1A", "S1", "X1", "X2", "J1", "J1-C", "TC", "TS"])]
x = np.arange(len(show)); w = 0.26
for i, n in enumerate(QTY):
    ax.bar(x + (i - 1) * w, show[f"{n} jacks: each, $"], w * 0.9, color=SERIES[i], label=f"batch of {n}")
    ax.plot(x + (i - 1) * w, show[f"{n}: surplus steel, each, $"], "_", color="#0b0b0b", ms=11, mew=1.6, label="with surplus steel" if i == 0 else None)
ax.set_xticks(x); ax.set_xticklabels(show.design); ax.set_ylabel("material cost per jack, $"); ax.set_title("Cost per jack by batch size (bars: retail cut lengths; ticks: surplus steel)")
ax.legend(fontsize=8, frameon=False); ax.grid(axis="x", visible=False)
fig.savefig(FIG / "R_cost_by_qty.png", dpi=150, bbox_inches="tight")

# %% [markdown]
# ## 4. Write-ups

# %%
def price_table():
    rows = []
    for (t, w), opts in cost.FLAT.items():
        for L, p, st, tag in opts:
            rows.append(("flat bar " + cost.stock_label(("flat", t, w)).replace("flat bar ", ""), f"{L / 12:g} ft", p, p / L * 12, st, tag))
    for (nps, sch), opts in cost.PIPE_STICK.items():
        for L, p, st, tag in opts:
            rows.append((f'{nps}" Sch {sch} black pipe, plain end', f"{L / 12:g} ft", p, p / L * 12, st, tag))
    for (lab, mat), opts in cost.ROD.items():
        for L, p, st, tag, *_ in opts:
            rows.append((f"{lab} rod", f"{L / 12:g} ft", p, p / L * 12, st, tag))
    for nm, opts in cost.LUMBER.items():
        for L, p, st, tag in opts:
            rows.append((f"{nm} treated Southern Pine No.2", f"{L / 12:g} ft", p, p / L * 12, st, tag))
    df = pd.DataFrame(rows, columns=["item", "sold as", "price, $", "$ per ft", "status", "source"])
    hw = pd.DataFrame([(k, v[0], v[1], v[2]) for k, v in cost.HARDWARE.items() if not k.endswith(" ")], columns=["item", "price each, $", "status", "source or basis"])
    return df, hw


pt, hw = price_table()
com = pd.DataFrame(cost.COMMERCIAL, columns=["store-bought item", "price, $", "rating as printed by the seller", "source", "status"])
est_all = costs.set_index("design")["share of the 10-jack cost that is estimated"]
c1, s1 = rk.set_index("design").loc["C1"], rk.set_index("design").loc["S1"]
top = rk[rk.meets_all_three].iloc[0]; c1a = rk.set_index("design").loc["C1A"]
S = f"""# Material cost: 4, 10 and 16 jacks

Made by `analysis/11_cost_ranking.py` from the cut lists (`osj/cutlist.py`) and the price table in `osj/cost.py`.
Prices were read on 2026-11-24 and 2026-11-25 from the sellers' web listings. Where to buy each line, with item numbers: [`supplies.md`](supplies.md). Walk-in prices, tax and delivery will differ, and
labor and tools are not counted.

## Summary

- **The cost builds: C1A is about ${c1a['10 jacks: each, $']:.0f} per jack in a batch of 10 and ${c1a['4 jacks: each, $']:.0f} in a batch of 4; C1 is about ${c1['10 jacks: each, $']:.0f} per jack in a batch of 10 and ${c1['4 jacks: each, $']:.0f} in a batch of 4; with surplus steel about ${c1['10: surplus steel, each, $']:.0f}.** The strength build (S1) is about ${s1['10 jacks: each, $']:.0f} and ${s1['4 jacks: each, $']:.0f}; with surplus steel about ${s1['10: surplus steel, each, $']:.0f}.
- **Batch size matters because steel is sold in sticks.** At 4 jacks most of what you pay for is left over. At 10 to 16 the cost per jack settles.
- **Surplus (less-than-prime) steel roughly halves the steel cost.** Texas Iron & Metal listed plate at $59.50 to $73.50 per 100 lb in its July 2026 specials; $0.75 per lb is used here to allow for small pieces. Retail cut lengths at Steel Supply L.P. work out near $1.47 per lb for flat bar and $2.05 per lb for pipe.
- **Rod and nuts cost more than first priced.** The 1 in rod is now the plain-finish one ($37.91, or $89.13 for three) because it is welded; the first table used a zinc-plated rod at $18.94. The 1-1/2 in Acme rod ($22.31 per ft) and nut ($21.86) are now the maker's listed prices. C1 rose about ${c1['10 jacks: each, $'] - 48:.0f} a jack at ten and S1 about ${s1['10 jacks: each, $'] - 90:.0f}.
- **Low-clearance and joist jacks:** X1 about ${costs.set_index('design').loc['X1', '10 jacks: each, $']:.0f} and X2 about ${costs.set_index('design').loc['X2', '10 jacks: each, $']:.0f} each at ten; J1 about ${costs.set_index('design').loc['J1', '10 jacks: each, $']:.0f} and J1-C about ${costs.set_index('design').loc['J1-C', '10 jacks: each, $']:.0f} (`low_clearance.md`).
- **For a tall 4x4 post, buying the screw hardware is cheaper than building it.** Import 4x4 shore jacks were listed near $39 and the Akron near $94, against ${costs.set_index('design').loc['TC', '10 jacks: each, $']:.0f} per TC including its post, lagged base and cap. Seller ratings were not verified.

## Cost per jack

![cost by quantity](../results/figs/R_cost_by_qty.png)

{md(costs, '{:,.2f}')}

"Each" buys whole sticks at the listed cut lengths and divides by the batch. "Surplus steel" prices plate and pipe by weight at $0.75 per lb and everything else as listed.
"Stock used only" charges just the inches used, which a large batch approaches. Each batch also carries $35 for one large drill bit or cutter, plus electrodes, cut-off wheels and paint.

### Tall builds at 7, 8 and 9 ft

{md(tallc, '{:,.2f}')}

### Store-bought, for comparison

{md(com, '{:,.2f}')}

Light telescoping jack posts are cheap, but their ratings are for a plumb, concentric load and most of the listings read here did not show one. They were not analyzed.

## What to buy for 10 jacks

### C1

{md(pd.DataFrame(lines10['C1'])[['item', 'need_in', 'buy', 'cost', 'left_in', 'status', 'source']].rename(columns=dict(need_in='inches needed', left_in='inches left over', cost='cost, $')), '{:,.2f}')}

### S1

{md(pd.DataFrame(lines10['S1'])[['item', 'need_in', 'buy', 'cost', 'left_in', 'status', 'source']].rename(columns=dict(need_in='inches needed', left_in='inches left over', cost='cost, $')), '{:,.2f}')}

Line items for every design: `results/tables/cost_lines_10.csv`.

## Price table

Status: **listed** = read from the seller's page on 2026-11-24; **excerpt** = from a search-result excerpt of the seller's page, page not opened; **estimate** = no listing found, basis given.
Source tags are in `docs/bibliography.md`, sections 7 and 9.

{md(pt, '{:,.2f}')}

Any flat bar or pipe size not in the table is priced by weight at the retail rates above and marked as an estimate.

{md(hw, '{:,.2f}')}

## How the estimates were made

- **No listing for a size:** price by weight at the listed rate for the nearest listed size from the same seller.
- **Common hardware with no listing read** (bolts, 1-1/4 in nuts): typical hardware-store prices from memory. Replace them with the shelf price.
- **Surplus steel:** $0.75 per lb against listed specials of $0.60 to $0.74 per lb for full plates. Yard prices for small pieces vary; older forum reports for Houston range from $0.50 to $1.50 per lb.
- **Consumables:** weld metal from the weld schedule at 60 % electrode efficiency and $2.70 per lb (E7018, 10 lb box at $26.95); $0.35 of cut-off wheel per cut; $1 of paint per jack.
"""
(DOC / "cost.md").write_text(dual(S))

rk["standing"] = [dz.standing(k)[1] for k in rk.design]
show = rk[["rank", "design", "standing", "meets_all_three", "meets_hold_only", "safety", "usability", "cost score", "overall", "rated_pier_lb", "rated_hold_only_lb",
           "10 jacks: each, $", "$ per kip of rated pier load (10)"]].rename(columns={
    "meets_all_three": "meets all three demands", "meets_hold_only": "meets the two holding demands", "rated_pier_lb": "rated pier load, lb",
    "rated_hold_only_lb": "rated if only holding, lb"})
detail = rk[["design", "braced", "free2", "turn", "on_2x", "tip_deg", "weight", "travel", "weld_in", "cuts", "drilled", "mail_order"]].rename(columns=dict(
    braced="braced allowable, lb", free2="free-standing at 2 deg, lb", turn="turning limit, lb", on_2x="on a single 2x, lb", tip_deg=f"tips at, deg, under {LIFT:,.0f} lb",
    weight="weight, lb", travel="screw travel, in", weld_in="weld, in", cuts="cuts", drilled="drilled parts", mail_order="mail-order screw"))
byq = rk[["design"] + [f"{n} jacks: each, $" for n in QTY] + [f"$ per kip of rated pier load ({n})" for n in QTY]]
top = rk.iloc[0]
R = f"""# Ranking: safety, usability and cost

Made by `analysis/11_cost_ranking.py`. The ranking covers the short pier jacks. The low-clearance jacks (X1, X2) and the joist jacks (J1, J1-C) do other jobs and are in `docs/low_clearance.md`.
It is for the McIlhenny house demands (`docs/mcilhenny.md`):
a pier carries about {LIFT:,.0f} lb while lifting. A jack must be allowed {R_B:,.0f} lb when the house is braced,
{R_F:,.0f} lb free-standing at 2 degrees of lean, and its screw must turn under {R_T:,.0f} lb.
All capacities are calculated, not tested.

## Summary

- **{', '.join(rk[rk.meets_all_three].design)} meet all three demands.** {', '.join(rk[rk.meets_hold_only & ~rk.meets_all_three].design)} meet the two holding demands but their screws should not be turned under a leading pier: lift with a bottle jack and use them to hold.
- **Best overall that meets all three: {top.design}** (safety {top.safety}, usability {top.usability}), about ${top['10 jacks: each, $']:.0f} per jack in a batch of 10, rated for a {top.rated_pier_lb:,.0f} lb pier.
- **C1A is C1 with a 1-1/4 in Acme screw in two heavy hex nuts.** It is rated {c1a.rated_pier_lb:,.0f} lb against C1's {c1.rated_pier_lb:,.0f} lb at about ${c1a['10 jacks: each, $']:.0f} against ${c1['10 jacks: each, $']:.0f}. Its price rests on Zoro's 12-pack of nuts at $3.19 each; other listings are $8.66 (eBay, 3 for $25.99) and $11.99 (GoVets, minimum 3), and the maker's nut is $20.30. With the maker's nuts C1 is the cheaper build.
- **M1-F and M1-H fail only on turning.** A second nut tack-welded to the first would bring their turning limit to about 6,500 lb.
- **Most margin: S1**, rated for a {s1.rated_pier_lb:,.0f} lb pier at about ${s1['10 jacks: each, $']:.0f} per jack. Its Acme screw and nuts are mail-order.
- The order of the top designs does not change between 4, 10 and 16 jacks; only the price per jack does.

![scores](../results/figs/R_scores.png)

{md(show)}

![cost against capacity](../results/figs/R_cost_vs_capacity.png)

## How the scores are made

**Rated pier load** is the largest lifting-load pier the jack suits: the least of braced allowable / 2 (both neighbors may unload), free-standing allowable at 2 degrees, and turning limit / 1.5 (the leading jack).

**Safety, 0 to 10:** 40 % braced allowable against {R_B:,.0f} lb; 30 % free-standing allowable at 2 degrees against {R_F:,.0f} lb; 15 % lean at which it tips under {LIFT:,.0f} lb, against 10 degrees; 15 % allowable on a single 2x on edge against {LIFT:,.0f} lb. Each ratio is capped at 1.

**Usability, 0 to 10:** 35 % turning limit against {R_T:,.0f} lb; 15 % weight (full marks at 15 lb, none at 45 lb); 15 % screw travel against 5 in; 20 % build effort (weld inches + 3 per cut + 4 per drilled part, least is best); 15 % sourcing (1 if everything is on a local shelf, 0.6 if the screw is mail-order).

**Cost, 0 to 10:** cheapest per jack in a batch of 10 scores 10, dearest 0.

**Overall:** 45 % safety, 30 % usability, 25 % cost. Designs that meet all three demands are listed first. The weights are a judgment; change them in the script and rerun.

## Inputs to the scores

{md(detail)}

## Cost-effectiveness at 4, 10 and 16 jacks

{md(byq, '{:,.2f}')}

## Tall builds

{md(tallc[['design', 'height, ft', 'allowable held at both ends, lb', 'weight, lb', '10: each, $', '$ per kip (10)']], '{:,.2f}')}

- **TC** is the cheaper tall build and light enough to stand up alone, but at 9 ft it suits one post every 4 to 6 ft under the eave plate.
- **TS** carries more than twice as much, adjusts from about 6 to 9 ft with one unit, and weighs about 70 lb: a two-person lift.
- Both must be lagged at both ends and braced. Neither is rated to stand free.
"""
(DOC / "ranking.md").write_text(dual(R))
print("wrote docs/cost.md, docs/ranking.md")
