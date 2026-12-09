# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 16 - Supplies: where to buy each build, wrenches, lubricant
# Run from the repo root:  `python analysis/16_supplies.py`   (after 15)
# Writes `docs/supplies.md`, `results/tables/supplies_<key>.csv`, `results/tables/sellers.csv` and `results/tables/price_checks.csv`.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
from osj import designs as dz, cost, cutlist as cl, supplies as sp
from osj.drawings import frac
TAB, DOC = ROOT / "results/tables", ROOT / "docs"
KEYS = ["C1A", "C1", "S1", "X1", "X2", "J1", "J1-C", "TC", "TS"]
N = 10


def md(df, fmt="{:,.2f}"):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (int, np.integer)):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else fmt.format(v))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def link(s):
    return f"[{s['seller']}]({s['url']})" if s["url"] else s["seller"]


WELDED = {  # which bought parts are welded in each build
    "C1": "rod (head plate and stop nut), stop nut. The coupling nut is loose.",
    "C1A": "rod (head plate and stop nut), stop nut. The two Acme nuts are loose, so buy plain low-carbon rod, not B7.",
    "S1": "rod (head plate and stop collar); the two Acme nuts are tack-welded to each other.",
    "X1": "rod, coupling nut (structural weld to the base plate), wrench nut.",
    "X2": "rod, both Acme nuts (structural weld), wrench nut.",
    "J1": "rod (head plate and stop nut), stop nut. The coupling nut is loose.",
    "J1-C": "rod (head plate and stop nut), stop nut. The coupling nut is loose.",
    "TC": "rod (to the base plate). The coupling nut is loose.",
    "TS": "rod (head plate and stop collar); the two Acme nuts are tack-welded to each other.",
}
sections = []
for k in KEYS:
    j = dz.BY_KEY[k]
    b = cost.batch_cost(j, N)
    rows = []
    for ln in b["lines"]:
        src = sp.sources(ln["item"])
        first = src[0] if src else dict(seller="-", item="-", url="", note="no source looked up")
        rows.append({"item": ln["item"], f"buy for {N}": ln["buy"] or "-", "cost, $": ln["cost"], "price status": ln["status"],
                     "proposed source": link(first), "item number or description": first["item"], "finish and welding": first["note"],
                     "also": "; ".join(f"{link(s)}: {s['item']}" + (f" ({s['note']})" if s["note"] else "") for s in src[1:]) or "-"})
    df = pd.DataFrame(rows); df.to_csv(TAB / f"supplies_{k}.csv", index=False)
    sections.append(f"### {k}: {j.title}\n\nFor {N} jacks: ${b['retail_total']:,.0f} (${b['retail_each']:.0f} each); {b['estimated_share'] * 100:.0f} % of that is estimated prices. "
                    f"Welded bought parts: {WELDED[k]}\n\n{md(df)}\n")

wr = pd.read_csv(TAB / "wrench_sizes.csv")
# every hex a person puts a wrench on, for each recommended build: from the build's own definition
LAG_HEX = {0.25: 0.4375, 0.3125: 0.5, 0.375: 0.5625, 0.5: 0.75}      # lag screw diameter -> hex head across flats, in (ASME B18.2.1)*
WK = []
for j in [x for x in dz.VARIANTS + dz.TALL_VARIANTS + dz.LOOSE_VARIANTS if dz.standing(x.key)[0] == "recommended"]:
    hold = (f"{frac(j.head_af)} in ({j.head_af * 25.4:.1f} mm): the nut welded to the screw under the loose head" + (" (this is the hex that is turned)" if j.recess else " (hold it if the screw turns)")) if j.head_af else "-"
    turn = "-" if j.recess else f"{frac(j.af)} in ({j.af * 25.4:.1f} mm): the jacking nut" + (", a pair" if j.nut_heavy else "")
    lag = f"{frac(LAG_HEX[j.lag['D']])} in* for the {frac(j.lag['D'])} in lag screws" if j.lag else "as on the build page, if lagged"
    WK.append(dict(build=j.key, screw=j.screw.label, turn=turn, hold=hold, lags=lag, af=[j.af] if not j.recess else [], haf=[j.head_af] if j.head_af else []))
wkit = pd.DataFrame(WK)
sizes = sorted({a for r in WK for a in r["af"] + r["haf"]})
wkit.drop(columns=["af", "haf"]).to_csv(TAB / "wrench_kit.csv", index=False)
wk_md = md(wkit.drop(columns=["af", "haf"]).rename(columns=dict(turn="turned to lift", hold="second hex", lags="lag screws")))
wk_sizes = ", ".join(f"{frac(a)} in ({a * 25.4:.1f} mm) for " + ", ".join(r["build"] for r in WK if a in r["af"] + r["haf"]) for a in sizes)
tq = pd.read_csv(TAB / "torque_lubricant.csv")
piv = tq.pivot_table(index=["design", "screw", "load, lb"], columns="lubricant", values="torque, ft-lb", sort=False).reset_index()
order = ["dry, rusty or dirty", "dry, clean", "SAE 30 engine oil", "moly EP grease or anti-seize"]
piv = piv[["design", "screw", "load, lb"] + order]
piv.columns = ["design", "screw", "load, lb"] + [f"torque, ft-lb: {c}" for c in order]
pull = tq.pivot_table(index=["design"], columns="lubricant", values="pull on an 18 in wrench, lb", sort=False).reset_index()[["design"] + order]
pull.columns = ["design"] + [f"pull on an 18 in wrench, lb: {c}" for c in order]
lock = tq.pivot_table(index=["design"], columns="lubricant", values="self-locking margin", sort=False).reset_index()[["design", "SAE 30 engine oil", "moly EP grease or anti-seize"]]
lub = pd.DataFrame([dict(lubricant=a, price=b, size=c, listing=f"[Walmart]({u})") for a, b, c, u, _ in sp.LUBRICANTS])
lub.columns = ["lubricant", "price, $", "size", "listing"]
bj = pd.DataFrame([{"jack": a, "closed, in": lo, "raised, in": hi, "price, $": (pr if pr else float("nan")), "listing": f"[link]({u})"} for a, lo, hi, pr, u, _ in sp.BOTTLE_JACKS])
x1o = float(tq[(tq.design == "X1") & (tq.lubricant == "SAE 30 engine oil")]["torque, ft-lb"].iloc[0])
x1g = float(tq[(tq.design == "X1") & (tq.lubricant == "moly EP grease or anti-seize")]["torque, ft-lb"].iloc[0])
x1d = float(tq[(tq.design == "X1") & (tq.lubricant == "dry, clean")]["torque, ft-lb"].iloc[0])
holes = pd.DataFrame([
    {"hole": "1-1/16 in", "where": "C1 and J1-C cap plates", "tool": "1-1/16 twist drill or annular cutter"},
    {"hole": "13/16 in", "where": "J1 cap plate", "tool": "13/16 twist drill"},
    {"hole": "1-9/16 in", "where": "S1 cap plate", "tool": "annular cutter or hole saw"},
    {"hole": f"{frac(dz.plate_hole_d(dz.BY_KEY['X1']))} in", "where": "X1 base plate (the coupling nut passes through)", "tool": "bi-metal hole saw or annular cutter; or torch and grind"},
    {"hole": f"{frac(dz.plate_hole_d(dz.BY_KEY['X2']))} in", "where": "X2 base plate", "tool": "hole saw or annular cutter; or torch and grind"},
    {"hole": "7/16 in", "where": "plates drilled for 3/8 lags", "tool": "twist drill"},
    {"hole": "5/16 in", "where": "J1 lugs, for 1/4 lags", "tool": "twist drill"},
    {"hole": f"{frac(dz.pad_hole_d(dz.BY_KEY['X1']))} and {frac(dz.pad_hole_d(dz.BY_KEY['X2']))} in", "where": "2x12 pads under X1 and X2", "tool": "wood hole saw or spade bit"},
])

p1, p2 = dz.head_collar(dz.BY_KEY["X1"]), dz.head_collar(dz.BY_KEY["X2"])
xc1, xc2 = (dz.BY_KEY[k].head_af / 0.8660254 for k in ("X1", "X2"))
sellers = pd.DataFrame(sp.SELLERS, columns=["name", "reach", "kind", "where", "sells", "url", "tag", "status"])
sellers.to_csv(TAB / "sellers.csv", index=False)
checks = pd.DataFrame(sp.PRICE_CHECKS, columns=["item", "seller", "price", "unit", "date_read", "url", "tag"])
checks.to_csv(TAB / "price_checks.csv", index=False)

doc = f"""# Supplies: where to buy, wrenches, lubricant

Made by `analysis/16_supplies.py` from the cut lists, `osj/cost.py` and `osj/supplies.py`. Listings were read on 2026-11-24 and 2026-11-25.
Sellers are proposals from what was found online; a Houston fastener counter may stock the same parts. Tags are in `docs/bibliography.md`, sections 7, 9 and 10.

## Summary

- **Buy threaded rod and every welded nut in plain (black) finish.** The 1 in rod priced in the first cost table was zinc-plated; that was wrong for a welded part and is corrected here. Plain 1"-8 x 3 ft rod is Bolt Depot product 23615, $37.91, or $89.13 for three.
- **Nothing here is hot-dip galvanized.** Zinc-plated parts appear only where they are not welded: lag screws, and the loose coupling nut on J1.
- **Lubricant: a moly EP grease, about $5 a cartridge.** SAE 30 engine oil works and is in the sourced friction range; it takes about {x1o / x1g:.1f} times the torque of grease by this estimate and has to be re-applied, because it runs off a vertical thread.
- **Wrenches:** {wk_sizes}. Table under [Wrenches](#wrenches).
- **Acme parts are mail-order** and the maker's page does not state the steel grade or finish. Ask before welding them.

## Is the all-thread galvanized?

No, but the answer needed checking. What was priced before was Mutual Screw's zinc-plated 1"-8 rod ($18.94 each in a 3-pack). Zinc-plated is electroplated, not hot-dip galvanized, but it should not be welded either: zinc boils out of the joint, leaves a porous weld, and the fume causes metal fume fever [AWS-ZN]*.

| part | what to buy | why |
|---|---|---|
| 1"-8 and 3/4"-10 threaded rod | plain finish, low carbon (A307 / Grade A) | head plates, stop nuts and wrench nuts are welded to it |
| nuts welded to the rod or to a plate | plain finish, Grade 2 or Grade A | low carbon welds without preheat; Grade 5, Grade 8 and 2H nuts are medium carbon or heat treated |
| coupling nut on C1, J1, J1-C, TC | either finish | it is loose on the cap plate, never welded |
| coupling nut on X1 | plain, Grade A | it is welded through the base plate |
| Acme rod and nuts | as the maker supplies; ask the grade | S1 and TS tack them; X2 welds them structurally |
| lag screws | zinc-plated is fine | not welded |
| pipe | black (not galvanized) | wire-brush the mill varnish at the joint |

If a plated part must be welded, grind the plating off to bright steel 1 in back from the joint, weld outdoors or with extraction, and stay out of the plume.
Cost effect of the correction: C1 rises about $6 a jack at ten.

## Shopping lists, 10 jacks

Quantities buy whole sticks; leftovers are in `docs/cost.md`. "excerpt" prices came from a search-result excerpt of the seller's page; "estimate" has no listing behind it.

""" + "\n".join(sections) + f"""
Lists for other quantities: `python -c "from osj import designs as dz, cost; print(cost.batch_cost(dz.BY_KEY['C1'], 4))"`.

## Centering collars for the X head plates

The loose head plate of X1 and X2 is solid; a 1/4 in slice of pipe tack-welded under it, around the wrench nut, keeps it centered (`docs/portfolio/X1.md`, step "Collar").

| jack | wrench nut across corners | pipe | bore | where to get it | cost per collar |
|---|---|---|---|---|---|
| X1 | {xc1:.2f} in | {p1.label} black | {p1.ID:.3f} in | an cutoff of the 2 in pipe bought for C1, C1A or S1; or a 2 x 10 in black steel nipple, Home Depot 202337722, $10.62, which gives about 25 slices [HD-NIP] | about $0.45 from the nipple; nothing from an cutoff |
| X2 | {xc2:.2f} in | {p2.label} black | {p2.ID:.3f} in | a 3 in x close black nipple, Legend Valve 355-200E, $9.49 at Zoro [ZORO-NIP], about 8 slices; or an cutoff at Steel Supply, L.P. [SSLP] | about $1.20 |

Cut with a cut-off wheel, hacksaw or band saw; a pipe cutter leaves a rolled burr inside, which must be filed off so the nut turns freely. Black pipe only: a galvanized nipple must not be welded.

## Wrenches

Every hex a wrench goes on, for each recommended build, from the build's definition (`results/tables/wrench_kit.csv`). Inch wrenches: the metric figure is the same width, not a metric wrench size.

{wk_md}

One set for every build: {wk_sizes}.

Where each size comes from:

{md(wr)}

Values marked * are standard sizes from memory, not read from a listing. Measure the nut you receive: coupling nuts of the same thread are sold in more than one width.
A 15 in adjustable wrench usually opens far enough for 1-1/2 in and a 24 in for 2-3/8 in, but jaw capacity varies by maker; check before relying on one.
Under a low beam an open-end wrench takes a sixth of a turn per bite. A 2-3/8 in open-end is a large tool; a pipe wrench on the hex works and marks it.

### Holes

{md(holes)}

Drill the screw holes; do not torch them. The two large base-plate holes on X1 and X2 are the exception, because the weld closes the gap.

## Lubricant

### What the sources give

- Steel screw in a steel nut: friction 0.15 to 0.25 dry, 0.11 to 0.17 with machine oil [SHIGLEY-F]. SAE 30 engine oil is taken as machine oil.
- No sourced value was found for moly grease or anti-seize on a power screw. A torque-coefficient table for bolts gives 0.30 for plain black steel, 0.18 lubricated and 0.12 with anti-seize [BOWMAN-K]: anti-seize needs two-thirds the torque of an oiled bolt. That ratio is applied here and marked as an estimate (friction about 0.095).

### Torque at the wrench

{md(piv, '{:,.0f}')}

{md(pull, '{:,.0f}')}

Pier jacks at {tq['load, lb'].max():,.0f} lb, joist jacks at 1,500 lb. Greased, X1 takes about {x1g:.0f} ft-lb; oiled {x1o:.0f}; dry {x1d:.0f}.

### What to use

{md(lub)}

1. **Moly EP grease is the recommendation.** It stays on a vertical thread, keeps water out between uses, and its extreme-pressure solids are made for slow sliding under high contact pressure, which is what a jack thread is. One cartridge does every jack here many times over. Brush it into the thread and onto the face the nut turns on.
2. **SAE 30 engine oil is acceptable.** It is inside the sourced range, and the turning limit used in this study (1,450 psi flank pressure) does not depend on which of the two is used. It drains and washes off, so oil the thread before every lift and expect the effort to climb as it thins out.
3. **Anti-seize has the lowest friction and the best protection against galling** of plain steel on plain steel. It costs about twice as much per ounce, stains everything, and holds grit.
4. **Dry is the case to avoid.** Rust or dirt on a dry thread roughly doubles the effort over oil and is where galling starts.

Self-locking: every screw here holds its load with any of these. Margin (friction over what the thread needs, before collar friction):

{md(lock, '{:,.1f}')}

The 1-1/2 in Acme screws (S1, X2) have the least margin. They still hold, but use grease, not a thin low-friction paste, and never leave a loaded jack as the only support.

## Bottle jacks that fit after the first stroke

{md(bj)}

Heights are the sellers' figures. With a 1-1/2 in pad they need 7-1/2 to 9 in under the beam (`docs/low_clearance.md`).

## Sellers to price against

Every seller the pages name, and Houston yards and fastener counters found as alternatives. A status of "listing" means a store or directory page shows the seller and what it stocks; no price was read there. Table `results/tables/sellers.csv`; sources in [`bibliography.md`](bibliography.md) under each tag.

{md(sellers[["name", "reach", "kind", "where", "sells", "tag", "status"]])}

## Prices seen on store pages

Dated web prices, for anyone pricing the same items elsewhere; a store's shelf price may differ. Table `results/tables/price_checks.csv`.

{md(checks[["item", "seller", "price", "unit", "date_read", "tag"]])}

## Not looked up

- Walk-in prices at Houston fastener suppliers, and prices at the lumber yards marked listing.
- 1/4 x 2 and 3/4 x 4 flat bar, and 1-1/4 in Schedule 40 pipe, at Steel Supply: priced by weight.
- The steel grade of Roton's Acme screws and nuts.
"""
(DOC / "supplies.md").write_text(dual(doc))
print("wrote docs/supplies.md")
