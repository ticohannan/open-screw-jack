# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 09 - McIlhenny house: loads at each pier, bearing on 2x and 4x lumber, pads, spreader boards,
# lag screws as minimal bracing, and tall lifts at 7, 8 and 9 ft
# Run from the repo root:  `python analysis/09_mcilhenny.py`
# Writes `docs/mcilhenny.md`, `results/tables/mcilhenny_*.csv|json`, `results/figs/M_*.png`.

# %%
import sys, pathlib, math, json, copy
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
from osj import house as hs, designs as dz, checks as ck, tall
from osj.data import WOOD
from osj.plotstyle import use, SERIES, MUTED, note
plt = use()
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"


def md(df, fmt="{:,.0f}"):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (int, np.integer)) and not isinstance(v, bool):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else (fmt.format(v) if abs(v) >= 100 else f"{v:.3g}"))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


H = hs.House()

# %% [markdown]
# ## 1. Loads

# %%
lines = H.lines()
rows = []
for nm, v in lines.items():
    for s in H.pier_spacings_ft:
        rows.append({"beam line": nm, "pier spacing, ft": s, "dead, lb/ft": v["dead"], "lifting, lb/ft": v["lift"],
                     "pier reaction while lifting, lb": v["lift"] * s, "leading the lift (x1.5), lb": 1.5 * v["lift"] * s,
                     "neighbors unloaded (x2), lb": 2 * v["lift"] * s, "in service with live load, lb": v["design"] * s})
piers = pd.DataFrame(rows); piers.to_csv(TAB / "mcilhenny_piers.csv", index=False)
print(piers.round(0).to_string(index=False))
worst = piers["pier reaction while lifting, lb"].max()
demand = dict(house=H.name, lift_reaction_lb=round(worst, -1), free_required_lb=round(worst, -1), turn_required_lb=round(1.5 * worst, -1),
              braced_required_lb=round(2 * worst, -1), service_reaction_lb=round(piers["in service with live load, lb"].max(), -1),
              top_plate_line_plf=H.top_plate_line(), top_plate_with_wall_plf=H.top_plate_line(True))
(TAB / "mcilhenny_demand.json").write_text(json.dumps(demand, indent=1))
print(demand)
lead = pd.DataFrame([{"beam": b, "pier spacing, ft": s, "extra reaction per inch of lead, lb": hs.beam_lead_stiffness(b, s, WOOD["SP No.2 6x6" if b == "6x6" else "SP No.2 2x6/4x6"]["E"])}
                     for b in ("4x6", "6x6") for s in H.pier_spacings_ft])
beam = pd.DataFrame([{"beam": b, "pier spacing, ft": s, "line load": nm.split(" (")[0], "bending stress, psi": hs.beam_bending(b, s, lines[nm][k])[0],
                      "allowable, psi": hs.beam_bending(b, s, lines[nm][k])[1], "load": lab}
                     for b, nm in (("4x6", "eave wall (perimeter 4x6)"), ("6x6", "spine (6x6)")) for s in H.pier_spacings_ft
                     for k, lab in (("lift", "while lifting"), ("design", "in service with live load"))])
beam["ratio"] = (beam["bending stress, psi"] / beam["allowable, psi"]).round(2)

fig, ax = plt.subplots(figsize=(7.6, 4.2))
lab = [f'{r["beam line"].split(" (")[0]}\n{r["pier spacing, ft"]:g} ft' for _, r in piers.iterrows()]
x = np.arange(len(piers)); w = 0.2
for i, (c, nm) in enumerate((("pier reaction while lifting, lb", "lifting (dead + contents)"), ("leading the lift (x1.5), lb", "leading the lift, x1.5"),
                             ("neighbors unloaded (x2), lb", "neighbors unloaded, x2"), ("in service with live load, lb", "in service, with live load"))):
    ax.bar(x + (i - 1.5) * w, piers[c] / 1000, w * 0.9, color=SERIES[i], label=nm)
ax.set_xticks(x); ax.set_xticklabels(lab, fontsize=8); ax.set_ylabel("load on one pier or jack, kip")
ax.set_title("McIlhenny house: estimated load at one pier"); ax.legend(fontsize=8, frameon=False)
fig.savefig(FIG / "M_pier_reactions.png", dpi=150, bbox_inches="tight")

# %% [markdown]
# ## 2. Bearing of a head against 2x and 4x lumber

# %%
HEADS = [("bare 1 in nut", None), ("3 x 3 x 1/4 plate", (3, 3, .25)), ("4 x 4 x 3/8 plate", (4, 4, .375)), ("4 x 4 x 1/2 plate", (4, 4, .5)),
         ("5 x 5 x 1/2 plate", (5, 5, .5)), ("4 x 6 x 3/8 plate", (4, 6, .375)), ("4 x 8 x 1/2 plate", (4, 8, .5)), ("4 x 8 x 3/4 plate", (4, 8, .75)),
         ("3 x 8 x 3/8 saddle with two 3/8 x 2 lugs", (3, 8, .375, True))]
brg = []
for nm, h in HEADS:
    row = {"head": nm}
    for sk, site in dz.SITES.items():
        if h is None:
            j = copy.deepcopy(dz.BY_KEY["D1-C"])
        else:
            j = copy.deepcopy(dz.BY_KEY["M1-F"]); j.top = ("plate", h[0], h[2]); j.head_len = h[1]; j.head_stiff = len(h) > 3
        r = next(r for r in dz.evaluate(j, site) if r["mode"].startswith("top:"))
        row[sk] = round(r["allowable"], -1)
    brg.append(row)
brg = pd.DataFrame(brg); brg.to_csv(TAB / "mcilhenny_head_bearing.csv", index=False); print(brg.to_string(index=False))

# %% [markdown]
# ## 3. Spreader (header) boards and ground pads

# %%
sp = []
for size, flat in (("2x6", True), ("4x4", False), ("4x6", True), ("4x6", False), ("6x6", False)):
    for space in (16, 24):
        row = {"board": f"{size} {'flat' if flat else 'on edge'}" if size != "4x4" and size != "6x6" else size, "joist spacing, in": space}
        for n in (2, 3, 4):
            cap, why = hs.spreader_capacity(size, flat, n, space)
            row[f"{n} joists, lb"] = round(cap, -1); row[f"{n}: limit"] = why.replace("_", " ")
        sp.append(row)
sp = pd.DataFrame(sp); sp.to_csv(TAB / "mcilhenny_spreaders.csv", index=False); print(sp.to_string(index=False))
pads = pd.DataFrame([{"load, lb": P, "pad area, sq ft": P / hs.SOIL_PSF, "square pad side, in": hs.pad_side_in(P),
                      "side at 2,000 psf, in": hs.pad_side_in(P, 2000.0)} for P in (2000, 3000, 4000, 5000, 6000, 8000)])
over = {t: hs.pad_overhang_limit(t) for t in (1.5, 3.5)}

# %% [markdown]
# ## 4. Lag screws through the plate holes as minimal bracing

# %%
Z = ck.lag_lateral_steel_plate(0.375, 2.5, 0.375); W = ck.lag_withdrawal(0.375, 2.5)
lagrows = []
for P in (2000, 3000, 4000, 5000, 6000):
    lagrows.append({"jack load, lb": P, "thrust at 1 deg lean, lb": P * math.tan(math.radians(1)), "at 2 deg, lb": P * math.tan(math.radians(2)),
                    "at 4 deg, lb": P * math.tan(math.radians(4)), "two head lags hold, lb": 2 * Z, "four base lags hold, lb": 4 * Z,
                    "lean the head lags can hold, deg": math.degrees(math.atan(2 * Z / P))})
lagt = pd.DataFrame(lagrows)
tipr = []
shorts = [dz.BY_KEY[k] for k in ("C1", "S1")]
talls = [dz.tall_jack(k, h) for k in dz.TALL_KEYS for h in (7, 8, 9)]
for j in shorts + talls:
    site = dz.Site(wet=(j.key == "TC"))
    nm = j.key + (f" at {j.height / 12:.0f} ft" if j.height > 40 else "")
    for P in (1000, 2000, 3000, 5000):
        a0, a1 = dz.sway_tip_angle(j, site, P)[0], dz.sway_tip_angle(j, site, P, lagged=True)[0]
        tipr.append({"jack": nm, "load, lb": P, "tips at, deg (loose)": round(a0, 1), "tips at, deg (lagged)": ("held by the lags" if a1 > 60 else round(a1, 1))})
    tipr[-1]["free-standing allowable at 1 deg, lagged, lb"] = round(dz.freestanding_allowable(j, site, 1.0, lagged=True), -1)
    tipr[-1]["free-standing allowable at 1 deg, loose, lb"] = round(dz.freestanding_allowable(j, site, 1.0), -1)
tipr = pd.DataFrame(tipr); tipr.to_csv(TAB / "mcilhenny_lag_tip.csv", index=False); print(tipr.to_string(index=False))

fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=False)
Ps = np.linspace(500, 6000, 23)
for ax, group, ttl in ((axs[0], shorts, "short jacks"), (axs[1], [dz.tall_jack(k, 8) for k in dz.TALL_KEYS], "tall jacks at 8 ft")):
    for i, j in enumerate(group):
        site = dz.Site(wet=(j.key == "TC"))
        ax.plot(Ps / 1000, [dz.sway_tip_angle(j, site, p, lagged=True)[0] for p in Ps], color=SERIES[i], label=f"{j.key}, plates lagged")
        ax.plot(Ps / 1000, [dz.sway_tip_angle(j, site, p)[0] for p in Ps], color=SERIES[i], ls="--", lw=1.2, label=f"{j.key}, loose")
    ax.set_xlabel("load, kip"); ax.set_title(ttl, fontsize=10); ax.legend(fontsize=8, frameon=False); ax.set_ylim(0, 25)
axs[0].set_ylabel("lean at which the jack tips, degrees")
fig.suptitle("What lag screws through the plate holes do to the tip-over lean (closed-form estimate)", fontsize=10)
fig.savefig(FIG / "M_lag_effect.png", dpi=150, bbox_inches="tight")

# %% [markdown]
# ## 5. Tall lifts at 7, 8 and 9 ft

# %%
tl = []
for h in (7, 8, 9):
    for k in dz.TALL_KEYS:
        j = dz.tall_jack(k, h)
        wet = k == "TC"
        a, g, bc = tall.braced(j, wet=wet)
        tl.append({"design": k, "height, ft": h, "allowable, held at both ends, lb": round(a, -1), "governed by": g,
                   "sideways bow at allowable, in": round(tall.sideways_of(j, a), 2), "bow at 1,500 lb, in": round(tall.sideways_of(j, 1500.0), 2),
                   "free-standing at 1 deg, lagged, lb": round(dz.freestanding_allowable(j, dz.Site(wet=wet), 1.0, lagged=True), -1),
                   "free-standing at 1 deg, loose, lb": round(dz.freestanding_allowable(j, dz.Site(wet=wet), 1.0), -1)})
tl = pd.DataFrame(tl); tl.to_csv(TAB / "mcilhenny_tall.csv", index=False); print(tl.to_string(index=False))
gen = []
SCREW_ALLOW = dz.governing(dz.evaluate(dz.BY_KEY["M1-F"]), kinds=("strength",))["allowable"]
for name, col in tall.COLUMNS.items():
    if name.startswith(("3-1/2", "4 in")):
        continue
    dep = tall.props(col)[2]
    row = {"column": name}
    for h in (7, 8, 9):
        row[f"{h} ft"] = round(min(tall.allowable(col, h * 12.0, ecc=dep / 6), SCREW_ALLOW), -1)
        if col["kind"] == "wood":
            row[f"{h} ft, treated (wet)"] = round(min(tall.allowable(col, h * 12.0, ecc=dep / 6, wet=True), SCREW_ALLOW), -1)
    gen.append(row)
gen = pd.DataFrame(gen); gen.to_csv(TAB / "mcilhenny_tall_columns.csv", index=False); print(gen.to_string(index=False))
tp = pd.DataFrame([{"post spacing, ft": s, "roof and ceiling only, lb": H.top_plate_line() * s, "leading (x1.5), lb": 1.5 * H.top_plate_line() * s,
                    "with the wall hanging from the plate, lb": H.top_plate_line(True) * s, "with the wall, leading (x1.5), lb": 1.5 * H.top_plate_line(True) * s}
                   for s in (2, 4, 6, 8)])

fig, ax = plt.subplots(figsize=(7.6, 4.2))
hh = np.linspace(6.5, 9.5, 13)
for i, k in enumerate(dz.TALL_KEYS):
    ys = []
    for h in hh:
        try:
            ys.append(tall.braced(dz.tall_jack(k, h), wet=(k == "TC"))[0] / 1000)
        except ValueError:
            ys.append(np.nan)
    ax.plot(hh, ys, color=SERIES[i], label=f"{k}: {'treated 4x4 post' if k == 'TC' else 'telescoping 2 in / 2-1/2 in pipe'}")
for i, name in enumerate(("4x6 SP No.2 post", "6x6 SP No.2 post", "2 in Sch 40 pipe")):
    col = tall.COLUMNS[name]; dep = tall.props(col)[2]
    ax.plot(hh, [min(tall.allowable(col, h * 12, ecc=dep / 6, wet=(col["kind"] == "wood")), SCREW_ALLOW) / 1000 for h in hh], color=SERIES[i + 2], ls="--", lw=1.2,
            label=name.replace(" SP No.2", " treated").replace(" Sch 40", ""))
lo, hi = H.top_plate_line() * 4 / 1000, 1.5 * H.top_plate_line(True) * 8 / 1000
ax.axhspan(lo, hi, color=MUTED, alpha=0.15, lw=0); ax.text(6.55, hi, " eave top-plate lift: 4 ft spacing to 8 ft spacing leading", fontsize=8, va="bottom", color=MUTED)
ax.set_xlabel("overall height, ft"); ax.set_ylabel("allowable load held at both ends, kip"); ax.set_title("Tall jacks at 7 to 9 ft against the McIlhenny roof-lift demand")
ax.legend(fontsize=8, frameon=False); ax.set_ylim(0)
fig.savefig(FIG / "M_tall_7_8_9.png", dpi=150, bbox_inches="tight")

# %% [markdown]
# ## 6. Write-up

# %%
u = pd.DataFrame([
    ("floor dead load", f"{H.floor_dead:g} psf", "estimate (joists and plank floor)"),
    ("roof dead load, on plan", f"{H.roof_dead:g} psf", "estimate (rafters, deck, one layer of shingles)"),
    ("ceiling dead load", f"{H.ceiling_dead:g} psf", "estimate"),
    ("exterior wall", f"{H.wall_dead:g} psf of wall, {H.wall_height_ft:g} ft high", "estimate; wall height assumed"),
    ("interior bearing wall on the spine", f"{H.partition_dead:g} psf of wall", "estimate; assumes ceiling joists bear on a center wall"),
    ("contents left in during the lift", f"{H.contents:g} psf of floor", "estimate"),
    ("floor live load (in service)", f"{H.floor_live:g} psf", "IRC Table R301.5, confirmed"),
    ("attic live load (in service)", f"{H.attic_live:g} psf", "IRC Table R301.5, attic without storage, confirmed"),
    ("roof live load (in service)", f"{H.roof_live:g} psf", "IRC, recalled"),
    ("roof overhang", f"{H.overhang_ft:g} ft", "assumed"),
    ("soil under pads", f"{hs.SOIL_PSF:,.0f} psf", "IRC Table R401.4.1 presumptive value for clay, recalled"),
], columns=["item", "value used", "basis"])
S = f"""# {H.name}: loads, bearing, pads, lag bracing and tall lifts

Calculated with `analysis/09_mcilhenny.py` from the description of the house: 24 ft wide, single story, built 1920,
4x6 perimeter beams, a 6x6 beam down the middle, cinderblock piers at 6 or 8 ft, 2x4 walls and plates.
Nothing here was measured. Every unit load below is an estimate to be replaced by a measurement; the
tables scale in proportion.

## Summary

- **A pier under an eave wall or the spine carries about {piers[~piers['beam line'].str.startswith('gable')]['pier reaction while lifting, lb'].min():,.0f} to {worst:,.0f} lb while lifting** (dead load plus contents, 6 and 8 ft spacing); under the gable ends about {piers[piers['beam line'].str.startswith('gable')]['pier reaction while lifting, lb'].min():,.0f} to {piers[piers['beam line'].str.startswith('gable')]['pier reaction while lifting, lb'].max():,.0f} lb. Leading a lift raises that toward {1.5 * worst:,.0f} lb, and the bound with both neighbors unloaded is {2 * worst:,.0f} lb.
- **Jack demands used for the design search:** allowable when braced at least {demand['braced_required_lb']:,.0f} lb, free-standing at 2 degrees at least {demand['free_required_lb']:,.0f} lb, screw turned under at least {demand['turn_required_lb']:,.0f} lb.
- **Against a 2x on edge a flat plate carries less than half of what it carries on a 4x.** A 4 x 4 plate is allowed {brg.loc[brg['head'] == '4 x 4 x 1/2 plate', '2x on edge'].iloc[0]:,.0f} lb on a single joist against {brg.loc[brg['head'] == '4 x 4 x 1/2 plate', '4x beam'].iloc[0]:,.0f} lb on a 4x beam. An 8 in saddle with side lugs brings a single joist to {brg.iloc[-1]['2x on edge']:,.0f} lb.
- **Lag screws through the plate holes keep the jack from being kicked out; they do not make a short jack much harder to tip.** Two 3/8 in lags in the head hold {2 * Z:,.0f} lb sideways, which covers the thrust of a 5,000 lb jack leaning {math.degrees(math.atan(2 * Z / 5000)):.1f} degrees. The tip-over lean of the short jacks barely changes because the screw bends first.
- **On a tall post the lags matter.** A 9 ft treated 4x4 (TC) at 1,000 lb tips at {tipr[(tipr.jack == 'TC at 9 ft') & (tipr['load, lb'] == 1000)]['tips at, deg (loose)'].iloc[0]} degrees loose and {tipr[(tipr.jack == 'TC at 9 ft') & (tipr['load, lb'] == 1000)]['tips at, deg (lagged)'].iloc[0]} degrees lagged. That is a margin against being bumped, not a substitute for bracing.
- **Tall lifts at 7 to 9 ft:** the treated 4x4 build (TC) is allowed {tl[(tl.design == 'TC') & (tl['height, ft'] == 9)]['allowable, held at both ends, lb'].iloc[0]:,.0f} lb at 9 ft and the telescoping pipe build (TS) {tl[(tl.design == 'TS') & (tl['height, ft'] == 9)]['allowable, held at both ends, lb'].iloc[0]:,.0f} lb, both held at both ends. Lifting the eave top plate needs {H.top_plate_line() * 4:,.0f} lb per post at 4 ft spacing and up to {1.5 * H.top_plate_line(True) * 8:,.0f} lb at 8 ft when leading with the wall hanging.
- **Check the beams themselves.** By these load estimates a dressed No.2 4x6 spanning 8 ft under the eave wall is at {beam[(beam.beam == '4x6') & (beam['pier spacing, ft'] == 8) & (beam.load == 'while lifting')]['ratio'].iloc[0]:.2f} times its bending allowable before any live load. The original beams are probably full-size, denser lumber and the wall above shares the load, so this is a flag to measure, not a finding.

## 1. Unit loads used

{md(u)}

Roof framing is assumed to bear on the two eave walls; floor joists span from each eave beam to the spine.

## 2. Load on one pier

![pier reactions](../results/figs/M_pier_reactions.png)

{md(piers)}

"In service" is dead load plus 0.75 of floor, attic and roof live load, or dead plus full floor live load, whichever is greater. It is what a pier sees after the work, not what a jack lifts.

Raising one support ahead of its neighbors adds load through the beam's stiffness, as long as the neighbors stay in contact:

{md(lead)}

The wall on top of the beam is far stiffer than the beam, so in practice a leading jack picks up load quickly until the neighboring piers unload. That is why twice the tributary load is used as the bound.

Beam bending between piers (continuous beam, modern dressed sizes and No.2 values; 4x6 and 6x6 bending values recalled):

{md(beam[['beam', 'pier spacing, ft', 'load', 'bending stress, psi', 'allowable, psi', 'ratio']])}

## 3. Head bearing against 2x and 4x lumber

Allowable load, lb, by head and by what it pushes against (Southern Pine No.2, dry, bearing across the grain, NDS bearing-area factor included). A plate only counts as far as it is stiff: about 4.4 times its thickness beyond the screw.

{md(brg)}

- A 1920 "2x" is often 1-5/8 to 2 in thick and denser than modern lumber. The table uses 1-1/2 in, which is the low side.
- The saddle is a 3 x 8 x 3/8 plate with two 3/8 x 2 flats welded on edge, 1-5/8 in apart. The lugs stiffen the plate over its whole length and keep the joist from rolling off.
- A 2x4 wall plate lying flat bears like a 4x beam, but it is only 1-1/2 in thick: put the head under a stud, or use a spreader.

## 4. Spreader boards under several joists

One jack at the center of a board that picks up 2, 3 or 4 joists (equal joist loads, 6 in head, 7-day load duration factor 1.25). Total load on the jack, lb:

{md(sp)}

A 2x laid flat is not a spreader: it bends at a few hundred pounds. Use a 4x6 on edge or a 6x6, and keep the outer joists within about 16 in of the jack.

## 5. Ground pads

At the presumptive {hs.SOIL_PSF:,.0f} psf for clay (not measured for this site; soft or wet gumbo can be less):

{md(pads, '{:,.1f}')}

- A board laid flat spreads load only about {over[1.5]:.0f} in past the piece above it for a 2x and {over[3.5]:.0f} in for a 4x (bending along the grain). Across the grain a single layer splits, so build pads in two crossed layers.
- Example for 5,000 lb: three 2x8 x 24 in side by side, with three more laid across them, gives 21.75 x 24 in under a 6 in base plate.
- On a cinderblock, do not stand the plate on the hollow cores. Use a solid cap block or a 2x pad that spans to the face shells.

## 6. Lag screws through the plate holes

The optimized builds have four 7/16 in holes in the base plate and two in the head plate for 3/8 x 4 lag screws
(2-1/2 in of thread in the wood, 5/16 in pilot holes). NDS reference values per screw in Southern Pine:
{W:,.0f} lb withdrawal and {Z:,.0f} lb sideways across the grain through a 3/8 in plate (yield-limit equations, recalled).

What they are for, in order of value:

1. **Stopping kick-out and walking.** A leaning jack under a braced house pushes sideways with the load times the tangent of the lean. The lags carry it:

{md(lagt)}

2. **Making the end of a tall post a real connection**, so the brace force (about 4 % of the load, section 7 of `tall_lifts.md`) has somewhere to go.
3. **Some resistance to tipping.** Each lag in tension is counted at twice its NDS reference withdrawal value (mean ultimate is about 4.5 times), and the tip-over load is still divided by 2.5:

![lag effect](../results/figs/M_lag_effect.png)

{md(tipr.fillna(''))}

Short jacks gain little because the hinge that forms first is the screw at its root, which the lags cannot stiffen.
The strength build gains more because its 1-1/2 in screw is strong enough for the lagged plates to matter.
A 2x on edge is too narrow for a lag from below: screw through the saddle lugs into the side of the joist instead (two 1/4 x 1-1/2 in screws), which locates the head but adds no tipping resistance.

Lag screws are minimal bracing. They hold the jack to the house; they do not hold the house. Diagonal braces or cribbing still have to stop the house moving sideways.

## 7. Tall lifts at 7, 8 and 9 ft

Demand when the eave wall's top plate is lifted, per post:

{md(tp)}

The two optimized tall builds (TC values use wet-service factors because treated posts are sold wet):

![tall](../results/figs/M_tall_7_8_9.png)

{md(tl)}

Other columns with the 1-1/4 in Acme screw, held at both ends, lb:

{md(gen)}

- Lumber bow is taken as length/240 and pipe bow as length/500, with the load one-sixth of the depth off center. Sight down the actual post and reject one that is worse.
- At 9 ft a treated 4x4 is good for one post every 4 to 6 ft under the eave plate, not every 8 ft. Use TS, a 4x6 braced in its weak direction, or closer posts for more.
- None of the tall builds may stand free. Lag both ends and brace in two directions (`tall_lifts.md`).
"""
(DOC / "mcilhenny.md").write_text(dual(S))
print("wrote docs/mcilhenny.md")
