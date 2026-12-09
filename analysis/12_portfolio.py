# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 12 - One portfolio page per design
# Run from the repo root:  `python analysis/12_portfolio.py`   (after 00-11)
# For every design with findings: views, section and plate drawings, cut list, weld schedule, build steps,
# a chart and a short reading of every analysis that was run on it, and its cost.
# Writes `docs/portfolio/<key>.md`, `docs/portfolio/img/*`, `docs/portfolio/README.md`, `results/tables/portfolio.json`.

# %%
import sys, pathlib, math, json, os, re
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in brackets after inch-pound ones
import numpy as np, pandas as pd
from osj import designs as dz, cost, cutlist as cl, drawings as dr, tall, checks as ck, house as hs
from osj import evidence as evd
from osj.notes import NOTES
from osj.plotstyle import use, SERIES, MUTED, STATUS, INK2
plt = use()
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
OUT = DOC / "portfolio"; IMG = OUT / "img"; IMG.mkdir(parents=True, exist_ok=True)
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
LIFT, R_B, R_F, R_T = dem["lift_reaction_lb"], dem["braced_required_lb"], dem["free_required_lb"], dem["turn_required_lb"]
lean = pd.read_csv(TAB / "allowable_vs_lean.csv").set_index("variant")
rack = pd.read_csv(TAB / "stack_racking.csv")
thr = pd.read_csv(TAB / "sideways_force_vs_lean.csv")
capfe = pd.read_csv(TAB / "fea_cap_plate.csv").set_index("variant")
buck = pd.read_csv(TAB / "fea_whole_jack_buckling.csv").set_index("variant")
rank = pd.read_csv(TAB / "ranking.csv").set_index("design")
recfe = pd.read_csv(TAB / "fea_recess_base.csv").set_index("variant") if (TAB / "fea_recess_base.csv").exists() else pd.DataFrame()
LEANS = [0.5, 1, 2, 3, 4, 5, 7.5, 10]
SKIP_DRAW = os.environ.get("OSJ_SKIP_DRAW") == "1"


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


def short(mode):
    return (mode.replace(" (side grain)", "").replace(" (fillet all round, no end bearing assumed)", "").replace(" (yield line, simply supported edge)", "")
            .replace(" (K=2.1 on full height)", "").replace(" (K=2.0)", "").replace(" under load (wear/galling)", " under load").replace(" (Ke=1.0, CD=1.0)", ""))


def build_steps(j):
    th = j.screw; S = []
    nk = cl.nut_kind(j) if j.key != "D4" else "hex"
    hole = th.D + j.hole_clear
    if j.key == "D4":
        return ["Square-cut the end of the 4x4 and mark its centre.", "Drill a 1/4 in pilot hole 3 in deep and run the hanger bolt in until 2 in stands out.",
                "Run the nut down, add the washer and fender washer, and set the drilled 2x4 block over the bolt.",
                "Turn the nut with a wrench to lift. Stop at 700 lb or when the washer starts to sink into the block."]
    S.append("**Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.")
    d = []
    if j.recess:
        d.append(f"one {dr.frac(dz.plate_hole_d(j))} in hole in the centre of the base plate (hole saw or annular cutter; a torch-cut hole ground clean also works, the weld fills a 1/16 in gap)")
    if j.lugs:
        d.append("one 5/16 in hole in the centre of each lug")
    if j.body:
        d.append(f"one {dr.frac(hole)} in hole in the centre of the cap plate" + (" and of the guide plate" if j.guide_plate else ""))
    if (j.lag or {}).get("base_n"):
        d.append("four 7/16 in holes in the base plate, 3/4 in in from each edge")
    if (j.lag or {}).get("head_n"):
        d.append("two 7/16 in holes in the head or cap plate on its long centre line, 3/4 in from each end")
    if j.tele:
        d.append(f"{dr.frac(j.tele['pin_d'] + 0.0625)} in cross holes through the inner pipe every {j.tele.get('pitch', 6.0):g} in" +
                 (", and one through the outer pipe 2 in below its top" if j.tele["through_outer"] else ""))
    if j.post:
        d.append(f"a {dr.frac(th.D + 0.125)} in hole {cl.post_bore(j):g} in deep in the centre of the post's lower end (so the screw can be run right down), and the same hole through the socket plate")
    if d:
        S.append("**Drill** (do not torch): " + "; ".join(d) + ".")
    if j.recess:
        two = nk == "double"
        S.append("**Nut:** " + ("run both nuts onto the screw until they touch, snug them together, and weld them to each other all round. " if two else "") +
                 f"Set the {'pair of nuts' if two else 'coupling nut'} in the base plate hole with 1/4 in standing above the top face. Thread the screw in to hold it square, "
                 "check with a square both ways, tack at three flats, then weld all round on the top face and all round underneath. These two welds carry the whole load: "
                 "bright metal, full size, no undercut.")
        S.append(f"**Wrench nut:** run the {'Acme ' if th.form != 'UN' else ''}hex nut onto the top of the screw until the screw end is level with the top of the nut, and weld it to the screw all round, top and bottom. "
                 "Grind the top flat, nut and screw end together, so the head plate bears on the whole nut.")
        S.append(f"**Screw:** thread the screw down through the nut from the top until the wrench nut touches. Mark the screw with paint where it leaves the bottom of the nut "
                 f"at {dr.frac(j.travel)} in of lift, then lay a weld bead across its bottom end as the over-travel stop.")
        cp = dz.head_collar(j); leg, Lt, n = dz.COLLAR_TACK
        S.append(f"**Collar:** cut a {dr.frac(dz.COLLAR_H)} in slice from {cp.label} black pipe ({cp.OD:.3f} in OD, {cp.ID:.3f} in bore), square, and file off the burrs. "
                 "It can come from an offcut of the pipe another jack uses, or from the plain middle of a black pipe nipple (`docs/supplies.md`). "
                 f"Clean the black coating off one face and off the plate where it will sit. Scribe a {dr.frac(cp.OD)} in circle on the centre of the head plate's underside, "
                 f"set the slice on it, and tack it with {n} tacks {dr.frac(Lt)} in long, {dr.frac(leg)} in fillet, equally spaced round the outside. Check that the wrench nut turns freely inside it.")
        S.append("**Head plate:** leave it loose. It is solid, with no hole: it sits on the wrench nut with the collar round the nut, long side along the beam, and stays still while the screw turns under it.")
        S.append(f"**Pad:** bore a {dr.frac(dz.pad_hole_d(j))} in hole through the middle of pad A or pad B (`docs/site_kit.md`), grain of the top board across the beam.")
    elif j.body:
        S.append("**Base:** stand the pipe on the centre of the base plate, tack at four points, check it is square both ways, then weld all round.")
        if j.guide_plate:
            S.append(f"**Guide plate:** clip its corners until it slides into the pipe, set it {j.guide_len:g} in below the top with the screw through it to line it up, and tack it in four places.")
        elif j.guide_len:
            gp = j.guide_pipe or dz.Pipe("1-1/4", 80)
            S.append(f"**Guide:** centre the {gp.label} sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all round.")
        if th.form == "UN" and j.screw_mat == "A307" and not j.guide_len:
            S.append("**Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.")
        else:
            S.append("**Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below" +
                     (" and the guide" if j.guide_len else "") + ", then thread the jacking nut on from the top" +
                     (" (two nuts run together and tack-welded to each other in three places)" if nk == "double" else "") + ".")
        if j.tele:
            S.append("**Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.")
        kind = j.top[0]
        if kind == "nut":
            S.append("**Head:** run the second nut flush with the top of the screw and weld it all round.")
        elif kind == "swivel":
            S.append("**Head:** weld the pipe cup to the centre of the underside of the head plate; round the top of the screw with a grinder; the plate sits loose on it.")
        else:
            S.append("**Head:** centre the head plate on the screw end, long side along the beam, tack, check square, weld all round." +
                     (f" Weld the two lugs on edge along the plate, {dr.frac(j.lugs[2])} in clear between them and square to it: a 2x offcut with a shim each side makes the spacer." if j.lugs else "") + " Keep spatter off the threads with a wet rag or anti-spatter.")
        S.append("**Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all round.")
    elif j.post:
        S.append("**Foot:** stand the screw on the centre of the base plate, check it is square both ways and weld all round.")
        S.append("**Socket:** weld four 1/4 x 4 flats into a box 3-5/8 in square inside, weld the box to the socket plate, and set it on the jacking nut over the screw.")
        if j.lag:
            S.append("**Top cap:** weld four 1/4 x 4 x 4 flats into the same size box under the 4 x 8 cap plate; fix it to the post top with one screw through each strap.")
        S.append("**Post:** cut the post to length (overall height less the foot), square both ends, and stand it in the socket over the screw.")
    S.append(f"**Welds:** {j.weld[1] if j.body else 'E7018'} 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. "
             "Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: "
             "if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.")
    S.append("**Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).")
    S.append("**Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; "
             "no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.")
    return S


def demand_lines(k, braced, free2, turn, tall_h=None):
    ok = lambda a, b: "meets" if a >= b else "short of"
    if tall_h:
        t4 = dem["top_plate_line_plf"] * 4; t8w = 1.5 * dem["top_plate_with_wall_plf"] * 8
        return [f"Eave top-plate lift, a post every 4 ft, roof and ceiling only: {t4:,.0f} lb per post. Allowable {braced:,.0f} lb at {tall_h} ft: {ok(braced, t4)} it.",
                f"A post every 8 ft, leading, with the wall hanging from the plate: {t8w:,.0f} lb per post: {ok(braced, t8w)} it."]
    return [f"Braced allowable {braced:,.0f} lb against {R_B:,.0f} lb (a pier with both neighbours unloaded): {ok(braced, R_B)} it.",
            f"Free-standing allowable at 2 degrees {free2:,.0f} lb against {R_F:,.0f} lb (one pier while lifting): {ok(free2, R_F)} it.",
            f"Turning limit {turn:,.0f} lb against {R_T:,.0f} lb (leading the lift): {ok(turn, R_T)} it" +
            ("." if turn >= R_T else "; lift with a bottle jack and use this jack to hold.")]


def results_figure(j, ev, path, is_tall):
    k = j.key
    fig, axs = plt.subplots(2, 2, figsize=(10.2, 7.6))
    # (a) limit states
    ax = axs[0, 0]
    rows = sorted([r for r in ev if r["kind"] in ("strength", "wood", "operation")], key=lambda r: r["allowable"])[:9][::-1]
    cols = [SERIES[3] if r["kind"] == "operation" else (SERIES[1] if r is rows[-1] or (rows[-1]["kind"] == "operation" and r is rows[-2]) else SERIES[0]) for r in rows]
    ax.barh(range(len(rows)), [r["allowable"] / 1000 for r in rows], color=cols, height=0.68)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([short(r["mode"])[:46] for r in rows], fontsize=7.5)
    ax.set_xlabel("allowable load, kip"); ax.set_title("What limits it when plumb", fontsize=10); ax.grid(axis="y", visible=False)
    # (b) tip lean vs load
    ax = axs[0, 1]
    r = rack[rack.variant == k]
    site = dz.design_site(j, wet=(k == "TC"))
    Ps = np.array([500, 1000, 1500, 2000, 3000, 4000, 5000, 6000, 8000, 10000, 12000], float)
    if len(r):
        rr = r[r.P_lb <= 12000]
        ax.plot(rr.P_lb / 1000, rr.tip_used_deg, color=SERIES[0], label="stack model and closed form, lower of the two")
        ax.plot(rr.P_lb / 1000, rr.hand_tip_deg, color=SERIES[0], ls=":", lw=1.2, label="closed form alone")
        yl = rr.screw_yield_deg
        if yl.notna().any():
            ax.plot(rr.P_lb / 1000, yl, color=SERIES[1], lw=1.4, label="screw first yields")
    elif k != "D4":
        ax.plot(Ps / 1000, [dz.sway_tip_angle(j, site, p)[0] for p in Ps], color=SERIES[0], label="closed form, plates loose")
    if j.lag and k != "D4":
        ax.plot(Ps / 1000, [min(dz.sway_tip_angle(j, site, p, lagged=True)[0], 30) for p in Ps], color=SERIES[2], ls="--", lw=1.4, label="closed form, plates lagged")
    if k == "D4":
        ax.text(0.5, 0.5, "not analysed for lean:\npositioning screw only", ha="center", va="center", transform=ax.transAxes, color=MUTED)
    ax.set_ylim(0, 25 if is_tall or (j.lag and k != "TS") else None); ax.set_xlabel("load, kip"); ax.set_ylabel("lean, degrees")
    ax.set_title("Lean at which it tips if nothing else holds the house", fontsize=10); ax.legend(fontsize=7.5, frameon=False)
    # (c) allowable vs lean / height
    ax = axs[1, 0]
    if is_tall:
        hh = np.linspace(6.5, 9.5, 13); ys = []
        for h in hh:
            try:
                ys.append(tall.braced(dz.tall_jack(k, h), wet=(k == "TC"))[0] / 1000)
            except ValueError:
                ys.append(np.nan)
        ax.plot(hh, ys, color=SERIES[0], label="held at both ends")
        ax.plot(hh, [dz.freestanding_allowable(dz.tall_jack(k, h), site, 1.0, lagged=True) / 1000 if not np.isnan(y) else np.nan for h, y in zip(hh, ys)],
                color=SERIES[2], ls="--", lw=1.4, label="standing free, lagged, 1 degree lean (not a rating)")
        ax.set_xlabel("overall height, ft"); ax.set_ylabel("allowable load, kip"); ax.set_title("Allowable load against height", fontsize=10)
        ax.legend(fontsize=7.5, frameon=False); ax.set_ylim(0)
    elif k in lean.index:
        v = [float(lean.loc[k, f"{a:g} deg"]) / 1000 for a in LEANS]
        ax.bar(range(len(LEANS)), v, color=SERIES[0], width=0.7)
        b = float(lean.loc[k, "plumb_allow_lb"]) / 1000
        ax.axhline(b, color=MUTED, lw=1, ls="--"); ax.text(len(LEANS) - 0.5, b, "plumb and braced ", ha="right", va="bottom", fontsize=7.5, color=MUTED)
        ax.axhline(LIFT / 1000, color=SERIES[1], lw=1); ax.text(len(LEANS) - 0.5, LIFT / 1000, "McIlhenny pier while lifting ", ha="right", va="bottom", fontsize=7.5, color=SERIES[1])
        ax.set_xticks(range(len(LEANS))); ax.set_xticklabels([f"{a:g}°" for a in LEANS]); ax.set_xlabel("out of plumb"); ax.set_ylabel("allowable load, kip")
        ax.set_title("Free-standing allowable against lean", fontsize=10); ax.grid(axis="x", visible=False)
    else:
        ax.text(0.5, 0.5, "not analysed", ha="center", va="center", transform=ax.transAxes, color=MUTED); ax.set_title("Free-standing allowable against lean", fontsize=10)
    # (d) bearing surface or bow
    ax = axs[1, 1]
    if is_tall:
        for i, h in enumerate((7, 8, 9)):
            jj = dz.tall_jack(k, h); a = tall.braced(jj, wet=(k == "TC"))[0]
            P = np.linspace(100, a * 1.6, 40)
            ax.plot(P / 1000, [tall.sideways_of(jj, p) for p in P], color=SERIES[i], label=f"{h} ft")
            ax.plot([a / 1000], [tall.sideways_of(jj, a)], "o", color=SERIES[i], ms=5)
        ax.set_xlabel("load, kip"); ax.set_ylabel("sideways bow at mid-height, in"); ax.set_title("Bow under load (dot = allowable)", fontsize=10)
        ax.legend(fontsize=7.5, frameon=False); ax.set_ylim(0, 3)
    else:
        names, vals = [], []
        for sn, s in dz.SITES.items():
            if k == "D4":
                continue
            names.append(sn.replace(" on edge", "\non edge").replace(" plate flat", "\nplate, flat").replace("doubled ", "doubled\n")); vals.append(dz.governing(dz.evaluate(j, s))["allowable"] / 1000)
        if vals:
            ax.bar(range(len(vals)), vals, color=SERIES[0], width=0.6)
            ax.axhline(LIFT / 1000, color=SERIES[1], lw=1); ax.text(len(vals) - 0.5, LIFT / 1000, "pier while lifting ", ha="right", va="bottom", fontsize=7.5, color=SERIES[1])
            ax.axhline(R_B / 1000, color=MUTED, lw=1, ls="--"); ax.text(len(vals) - 0.5, R_B / 1000, "neighbours unloaded ", ha="right", va="bottom", fontsize=7.5, color=MUTED)
            ax.set_xticks(range(len(vals))); ax.set_xticklabels(names, fontsize=7.5)
        else:
            ax.text(0.5, 0.5, "the fender washer bears on a 2x4 block:\nabout 0.7 kip", ha="center", va="center", transform=ax.transAxes, color=MUTED)
        ax.set_ylabel("allowable load, kip"); ax.set_title("Allowable by what the head pushes against", fontsize=10); ax.grid(axis="x", visible=False)
    fig.suptitle(f"{k}: analysis results (calculated, not tested)", fontsize=11, x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(path, dpi=130); plt.close(fig)


# %%
index, pjson = [], {}
for j in dz.VARIANTS + dz.TALL_VARIANTS:
    k = j.key; is_tall = k in dz.TALL_KEYS
    n = NOTES[k]
    site = dz.design_site(j, base_on_wood=(k != "D4"), wet=(k == "TC"))
    ev = dz.evaluate(j, site)
    turn = next(r["allowable"] for r in ev if r["kind"] == "operation")
    if is_tall:
        braced, gov, bc = tall.braced(j, wet=(k == "TC"))
        col_, scr_ = tall.column_of(j)
        ev = [r for r in ev if not any(t in r["mode"] for t in ("timber post", "body pipe", "inner pipe column"))]
        ev.append(dict(mode="column: with bow, off-centre load and the soft screw", nominal=tall.euler(col_, j.height, screw=scr_), omega=None,
                       allowable=bc, note="held at both ends; onset shown is the elastic buckling load", kind="strength"))
    else:
        g = dz.governing(ev); braced, gov = g["allowable"], g["mode"]
    free2 = float(lean.loc[k, "2 deg"]) if k in lean.index else 0.0
    w = cl.weight(j)
    if not SKIP_DRAW:
        dr.section(j, IMG / f"{k}_section.png"); has_pl = dr.plates(j, IMG / f"{k}_plates.png"); dr.views(j, IMG / f"{k}_views.png")
    else:
        has_pl = (IMG / f"{k}_plates.png").exists()
    results_figure(j, ev, IMG / f"{k}_results.png", is_tall)
    cuts = pd.DataFrame(cl.cutlist(j))
    cuts["stock"] = [cost.stock_label(s) if s[0] != "hardware" else s[1] for s in cuts.stock]
    cuts = cuts[["part", "qty", "stock", "length", "holes", "desc", "weight_lb"]].rename(columns=dict(length="length, in", desc="description", weight_lb="weight, lb"))
    wd = pd.DataFrame([dict(joint=a, size=f"{dr.frac(round(b * 16) / 16) if abs(b * 16 - round(b * 16)) < 0.2 else '5/32'} in fillet", length_in=round(c, 1)) for a, b, c in cl.welds(j)])
    cs = {nq: cost.batch_cost(j, nq) for nq in (4, 10, 16)}
    S = [f"# {k}: {j.title}", "",
         f"Source: {j.source}. Calculated, not tested. Units: inches and pounds.", "",
         f"**Verdict.** {n['verdict']}", "",
         "| | |", "|---|---|",
         f"| Allowable, {'held at both ends, at 8 ft' if is_tall else ('under one 2x joist on edge, lagged to it' if j.role == 'joist' else 'plumb with the house braced')} | **{braced:,.0f} lb** ({short(gov)}) |"]
    if not is_tall and k in lean.index:
        S += [f"| Free-standing at 1, 2, 3, 5 degrees of lean | {float(lean.loc[k, '1 deg']):,.0f} / **{free2:,.0f}** / {float(lean.loc[k, '3 deg']):,.0f} / {float(lean.loc[k, '5 deg']):,.0f} lb |"]
    if is_tall:
        S += [f"| Allowable at 7 / 8 / 9 ft | " + " / ".join(f"{tall.braced(dz.tall_jack(k, h), wet=(k == 'TC'))[0]:,.0f}" for h in (7, 8, 9)) + " lb |"]
    S += [f"| Screw may be turned under | {turn:,.0f} lb |",
          f"| Height at full extension | {j.height:.1f} in" + (f" ({dr.frac(j.collapsed)} in above the pad with the screw down; {dr.frac(j.travel)} in of lift; nut and screw reach {dr.frac(j.below[0])} to {dr.frac(j.below[1])} in below the base plate)" if j.recess else "") + (f" (builds from about {6.0 if k == 'TS' else 5.0:.0f} to 9 ft)" if is_tall else "") + " |",
          f"| Weight | {w:.0f} lb |",
          f"| Material cost each, batch of 4 / 10 / 16 | ${cs[4]['retail_each']:.0f} / ${cs[10]['retail_each']:.0f} / ${cs[16]['retail_each']:.0f} (with surplus steel ${cs[4]['surplus_each']:.0f} / ${cs[10]['surplus_each']:.0f} / ${cs[16]['surplus_each']:.0f}) |"]
    if k in rank.index:
        S += [f"| Ranking among the short jacks | {int(rank.loc[k, 'rank'])} of {len(rank)}: safety {rank.loc[k, 'safety']}, usability {rank.loc[k, 'usability']}, cost {rank.loc[k, 'cost score']} |"]
    S += ["", "## Where it is safe", ""] + [f"- {u}" for u in n["use"]] + ["", "## Where it is not", ""] + [f"- {u}" for u in n["dont"]]
    S += ["", "## Views", "", f"![{k} outside and half section](../../cad/img/{k}.png)", "", f"![{k} four views](img/{k}_views.png)", "",
          f"CAD: [`{k}.step`](../../cad/step/{k}.step) with pad and beam, [`{k}_jack_only.step`](../../cad/step/{k}_jack_only.step). "
          f"SolidWorks hand-off: [`handoff/solidworks/`](../../handoff/solidworks/README.md).", "",
          "## Build", "", "### Drawings", "", f"![{k} section](img/{k}_section.png)", ""]
    if has_pl:
        S += [f"![{k} flat parts](img/{k}_plates.png)", ""]
    S += ["### Cut list", "", md(cuts, "{:,.2f}"), "", "### Weld schedule", ""]
    S += [md(wd.rename(columns=dict(length_in="length, in")), "{:,.1f}") if len(wd) else "No welds.", "",
          "### Steps", ""] + [f"{i + 1}. {s}" for i, s in enumerate(build_steps(j))] + [""]
    if j.recess:
        S += ["### Fitting it under a low beam", "",
              f"Pad 1-1/2 in + jack {dr.frac(j.collapsed)} in = {dr.frac(1.5 + j.collapsed)} in. Fill the rest of the gap with a packer on the head plate, then lift {dr.frac(j.travel)} in. "
              f"The hole in the ground under the pad must be {f'{dz.ground_hole_d(j):g}'} in across and {math.ceil(j.below[1] - 1.5 + 0.5)} in deep. "
              "The staged lift from a 5 in gap is worked through in [`docs/low_clearance.md`](../low_clearance.md).", ""]
    if j.body and not is_tall:
        stack = j.base[1] + j.cap[1] + j.nut_h + (j.top[2] if j.top[0] != "nut" else j.nut_h)
        S += ["### Body length for the space you have", "",
              f"Closed height = pipe length + {stack:.2f} in of plates and nut. Cut the pipe to: clear height under the beam, less the pad, less {stack + 1:.1f} in "
              f"(that leaves 1 in of screw to start on). The pipe must be at least {max(j.guide_len + 1.0, 4.0) + 1:.0f} in long to swallow the screw. "
              f"The 12 in pipe drawn here suits {12 + stack + 1:.0f} to {12 + stack + j.ext:.0f} in of clear height.", ""]
    S += ["### What to buy for 10", "", md(pd.DataFrame(cs[10]["lines"])[["item", "buy", "cost", "status", "source"]].rename(columns=dict(cost="cost, $")), "{:,.2f}"), "",
          f"Total ${cs[10]['retail_total']:,.0f} for 10, or ${cs[10]['retail_each']:.0f} each; {cs[10]['estimated_share'] * 100:.0f} % of that is estimated prices. Sources: [`docs/cost.md`](../cost.md); sellers, item numbers, wrench sizes and lubricant: [`docs/supplies.md`](../supplies.md).", "",
          "## Analysis results", "", f"![{k} results](img/{k}_results.png)", ""]
    # ---- tests
    T = []
    lim = pd.DataFrame([dict(mode=short(r["mode"]), onset=r["nominal"], sf=(r["omega"] if r["omega"] else np.nan), allowable=r["allowable"]) for r in sorted(ev, key=lambda r: r["allowable"])])
    lim.columns = ["failure mode", "expected onset, lb", "safety factor", "allowable, lb"]
    second = sorted([r for r in ev if r["kind"] in ("strength", "wood")], key=lambda r: r["allowable"])[1]
    T += ["### 1. Limit states when plumb (hand checks to AISC 360 and NDS)", "", md(lim), "",
          f"**Reading.** {short(gov).capitalize()} sets the allowable at {braced:,.0f} lb; the next limit is {short(second['mode'])} at {second['allowable']:,.0f} lb. "
          + ("Wood crushing is a slow, visible failure: the plate sinks into the beam before anything breaks." if "bearing" in gov else
             ("Buckling gives little warning: watch the bow." if "column" in gov else "This is a steel limit: it gives less warning than wood crushing.")), ""]
    r = rack[rack.variant == k]
    if len(r):
        tt = r[r.P_lb.isin([1000, 2000, 3000, 4000, 6000, 8000])][["P_lb", "tip_used_deg", "screw_yield_deg", "H_peak_over_P"]].copy()
        tt["H_peak_over_P"] = (tt.H_peak_over_P * 100).round(1)
        tt.columns = ["load, lb", "tips at, deg", "screw first yields at, deg", "most sideways force it resists, % of load"]
        al = pd.DataFrame([{f"{a:g} deg": float(lean.loc[k, f"{a:g} deg"]) for a in LEANS}])
        t3 = float(r[r.P_lb == 3000].tip_used_deg.iloc[0])
        T += ["### 2. Lean and racking (OpenSeesPy stack model, checked against a closed-form rocking estimate)", "", md(tt), "",
              "Free-standing allowable (tip-over load / 2.5, capped by the plumb allowable), lb:", "", md(al), "",
              f"**Reading.** Under 3,000 lb it tips at {t3:.1f} degrees of lean if nothing else holds the house. " +
              ("The screw yields in bending well before that, so a racked jack should be re-plumbed, not forced. " if tt["screw first yields at, deg"].notna().any() else "") +
              f"At 2 degrees it is allowed {free2:,.0f} lb standing alone, against {braced:,.0f} lb braced.", ""]
        h = thr[thr.variant == k]
        if len(h):
            T += ["Sideways force the leaning jack returns to the house (positive) or needs from it (negative), % of the vertical load:", "", md(h.drop(columns=["variant"])), ""]
    elif is_tall:
        rows_ = []
        for hgt in (7, 8, 9):
            jj = dz.tall_jack(k, hgt)
            rows_.append({"height, ft": hgt, "tips at, deg, 1,000 lb loose": round(dz.sway_tip_angle(jj, site, 1000)[0], 1),
                          "lagged": round(min(dz.sway_tip_angle(jj, site, 1000, lagged=True)[0], 90), 1),
                          "2,000 lb loose": round(dz.sway_tip_angle(jj, site, 2000)[0], 1), "2,000 lb lagged": round(dz.sway_tip_angle(jj, site, 2000, lagged=True)[0], 1)})
        T += ["### 2. Standing free (closed-form rocking estimate only)", "", md(pd.DataFrame(rows_)), "",
              "**Reading.** One degree is about 1-5/8 in of lean in 8 ft. A tall jack that is not held at the top tips within a degree or two of that, so it is never rated to stand free. "
              "Lagging the plates raises the tipping lean at light load; it does not replace braces.", ""]
    if not is_tall and k != "D4":
        bs = pd.DataFrame([{"against": s.name, "allowable, lb": dz.governing(dz.evaluate(j, s))["allowable"], "governed by": short(dz.governing(dz.evaluate(j, s))["mode"])} for s in dz.SITES.values()])
        a2 = float(bs.iloc[1]["allowable, lb"])
        T += ["### 3. Bearing against 4x and 2x lumber (NDS, Southern Pine No.2, dry)", "", md(bs), "",
              (f"**Reading.** One 2x on edge is what this jack is made for: {a2:,.0f} lb, set by 6 in of the joist's edge. The channel will not seat on a 4x beam; those rows show the plate alone."
               if j.role == "joist" else
               f"**Reading.** Against a single 2x on edge the allowable is {a2:,.0f} lb, {'enough' if a2 >= LIFT else 'not enough'} for a {LIFT:,.0f} lb pier. "
               "For joists use a joist jack (J1), the 8 in saddle head (6,780 lb on a single 2x) or a 4x6 spreader on edge under two or three joists (`docs/mcilhenny.md`)."), ""]
    if k != "D4":
        tq = pd.DataFrame(dz.torque_table(j, loads=(2000, int(round(LIFT, -2)), 6000), fs=(0.15, 0.30)))[["f", "P", "T_ftlb", "F_18in", "self_locking"]]
        tq.columns = ["friction", "load, lb", "torque, ft-lb", "pull on an 18 in wrench, lb", "holds without creeping back"]
        T += [f"### {4 if not is_tall else 3}. Turning the screw under load (power-screw formula; flank pressure limit 1,450 psi)", "", md(tq), "",
              f"**Reading.** Thread wear, not strength, limits turning under load to {turn:,.0f} lb. " +
              ("That covers a leading pier." if turn >= R_T else f"That is below the {R_T:,.0f} lb of a leading pier: raise the load with a bottle jack and run the nut up behind it.") +
              " Friction 0.15 is a greased thread; 0.30 is dry or rusty and doubles the effort.", ""]
    if k in capfe.index:
        c = capfe.loc[k]
        T += ["### 5. Cap plate under the nut (CalculiX solid model, 10-node tetrahedra)", "",
              f"- von Mises stress in the plate: {c.plate_vm_psi_per_kip:,.0f} psi per kip; first yield at {c.first_yield_lb:,.0f} lb. This model fuses the nut to the plate."]
        if k == "C1" and (TAB / "fea_cap_plate_seat.csv").exists():
            sd = pd.read_csv(TAB / "fea_cap_plate_seat.csv").iloc[-1]
            T += [f"- With the nut loose (load on a thin seat the nut's size, case f2d): {sd.p995_all_psi:,.0f} psi per kip, first yield at about {36e3 / sd.p995_all_psi * 1000:,.0f} lb. "
                  "The real nut is loose, so use this figure. A second analysis is in `solidworks/comparison/`."]
        T += [f"- Hand yield-line value {c.yield_line_ss_lb:,.0f} lb (simply supported) to {c.yield_line_clamped_lb:,.0f} lb (clamped); punching shear {c.punching_shear_lb:,.0f} lb.", "",
              f"![cap plate](../../results/figs/L3_cap_{k}.png)", "",
              "**Reading.** The allowable used for the cap plate stays below first yield in the solid model, so the hand formula is on the safe side here.", ""]
    if k in buck.index:
        b = buck.loc[k]
        T += ["### 6. Whole-jack elastic buckling (CalculiX solid model against a beam model)", "",
              f"- Solid model {b.solid_fe_pcr_kip:.1f} kip, beam model {b.beam_fe_pcr_kip:.1f} kip (ratio {b.ratio:.2f}). The screw alone yields at {b.screw_yield_kip:.1f} kip.", "",
              f"![buckling mode](../../results/figs/L3_buckle_{k}.png)", "",
              "**Reading.** Elastic buckling of the whole jack is several times the allowable: yielding and wood bearing govern, not elastic instability.", ""]
    if k in recfe.index:
        c = recfe.loc[k]
        T += ["### 5. Base plate round the recessed nut (CalculiX solid model, 10-node tetrahedra)", "",
              f"- Nut held along its bore, uniform pad pressure on the underside of the plate. von Mises stress in the plate: {c.plate_vm_psi_per_kip:,.0f} psi per kip; first yield at {c.first_yield_lb:,.0f} lb.",
              f"- A strip cantilevering from the nut gives {c.strip_cantilever_psi_per_kip:,.0f} psi per kip, so the peak is {c.plate_vm_psi_per_kip / c.strip_cantilever_psi_per_kip:.2f} times the strip value. The hand check uses 2.0.",
              f"- Mean shear on the plate round the nut: {c.mean_shear_at_nut_psi_per_kip:,.0f} psi per kip.", "",
              f"![base plate](../../results/figs/L3_recess_{k}.png)", "",
              "**Reading.** The plate first yields at the nut, on the surface, long before it could fold: plastic collapse is about 2.5 times higher. The allowable is kept at or below first yield. "
              "Plate and nut are bonded through the plate thickness in this model; the fillet welds are checked by hand only.", ""]
    if not (k in capfe.index or k in buck.index or k in recfe.index) and not is_tall and k != "D4":
        T += ["### 5. Solid finite-element checks", "",
              "No solid model was run for this design. The cap-plate and whole-jack models were run on D1-A, D1-B, D1-D, D3-A, D3-B and M1-F; "
              "they are the first cases to repeat in SolidWorks (`handoff/solidworks/`).", ""]
    if j.lag and k != "D4":
        Mb, Mh = dz.lag_moments(j, site, LIFT)
        Z = ck.lag_lateral_steel_plate(0.375, 2.5, j.top[2] if not j.post else 0.375)
        T += ["### Lag screws through the plate holes", "",
              f"- Two 3/8 x 4 lags in the head hold {2 * Z:,.0f} lb sideways (NDS yield-limit value, across the grain): the thrust of a {LIFT:,.0f} lb jack leaning {math.degrees(math.atan(2 * Z / LIFT)):.1f} degrees.",
              f"- Counted at twice their reference withdrawal value they add {Mb:,.0f} in-lb at the base and {Mh:,.0f} in-lb at the head to the tipping resistance under {LIFT:,.0f} lb.", "",
              "**Reading.** Lags keep the jack from being kicked out and tie it to the house. They are minimal bracing: they hold the jack, not the house.", ""]
    if is_tall:
        rows_ = []
        for hgt in (7, 8, 9):
            jj = dz.tall_jack(k, hgt); a, g2, bc = tall.braced(jj, wet=(k == "TC"))
            col, scr = tall.column_of(jj)
            rows_.append({"height, ft": hgt, "allowable, lb": a, "governed by": short(g2), "elastic buckling load, lb": tall.euler(col, jj.height, screw=scr),
                          "bow at allowable, in": round(tall.sideways_of(jj, a), 2), "bow at 1,500 lb, in": round(tall.sideways_of(jj, 1500), 2),
                          "bow at 1,500 lb left on (creep 1.5), in": round(tall.sideways_of(jj, 1500, creep=1.5), 2) if k == "TC" else np.nan})
        T += ["### 4. Column with bow, off-centre load and the soft screw (AISC 360 H1 for pipe, NDS 15.4 for the post)", "", md(pd.DataFrame(rows_)), "",
              f"**Reading.** The column, not the screw or the bearing, sets the load at these heights. Initial bow is taken as length/{'240' if k == 'TC' else '500'} "
              + ("and the treated post is taken as wet. " if k == "TC" else "plus the slop of the slip joint. ") +
              "A bow that keeps growing as load goes on is the warning to stop.", ""]
    S += T
    if j.role == "joist":
        jl = []
        for size in ("2x6", "2x8", "2x10"):
            lv, per, _ = hs.joist_prop(size, 24, 12, 50)
            push = hs.FB[size] * 1.15 / hs.joist_stress_at_prop(size, 12, per)
            jl.append(f"{size} at 24 in centres spanning 12 ft: {lv:,.0f} lb holds it level under 50 psf; the joist reaches its own allowable bending stress {push:.2f} in past level, "
                      f"at {lv + per * push:,.0f} lb on the jack. Turning limit {turn:,.0f} lb and allowable {braced:,.0f} lb both cover that.")
        S += ["## Against joist loads (estimated)", ""] + [f"- {x}" for x in jl] + ["", "Worked through in [`docs/low_clearance.md`](../low_clearance.md).", ""]
    else:
        S += ["## Against the McIlhenny house demands", ""] + [f"- {x}" for x in demand_lines(k, braced, free2, turn, 8 if is_tall else None)] + [""]
    if j.assumed:
        S += ["## Assumed", ""] + [f"- {a}" for a in j.assumed] + [""]
    if j.notes:
        S += ["## Notes", "", f"- {j.notes}", ""]
    S += ["## What was checked for this build, and what was not", "",
          "Method levels: hand (closed-form), model (beam, frame or stack model), solid FE (CalculiX). Each consideration links to its method, assumptions and gaps "
          "on [`evidence.md`](../evidence.md). Nothing was load-tested.", ""] + evd.build_table(k, up="../") + [""]
    S += ["## Changes that address the weak points", ""] + [f"- {f}" for f in n["fix"]] + [""]
    (OUT / f"{k}.md").write_text(dual("\n".join(S)))
    index.append(dict(design=f"[{k}]({k}.md)", what=j.title, allowable=round(braced, -1), free2=free2 if not is_tall else np.nan, turn=round(turn, -1),
                      weight=round(w), each10=cs[10]["retail_each"]))
    pjson[k] = dict(title=j.title, tall=is_tall, braced=round(braced), free2=round(free2), turn=round(turn), weight=round(w, 1), height=round(j.height, 1),
                    cost={str(q): dict(each=cs[q]["retail_each"], surplus=cs[q]["surplus_each"]) for q in (4, 10, 16)})
    print(k, "ok")

idx = pd.DataFrame(index)
idx.insert(1, "standing", [dz.standing(re.sub(r"^\[([^\]]+)\].*$", r"\1", str(d)))[1] for d in idx.iloc[:, 0]])
idx.columns = ["design", "standing", "what it is", "allowable, lb", "free-standing at 2 deg, lb", "turn under, lb", "weight, lb", "each in a batch of 10, $"]
(OUT / "README.md").write_text("# Design portfolio\n\nOne page per design: views, drawings, cut list, weld schedule, build steps, every analysis that was run on it with a chart and a reading, cost, "
                               "and how it stands against the McIlhenny house demands. Made by `analysis/12_portfolio.py`. Everything is calculated, not tested.\n\n"
                               "Tall designs (TC, TS) are listed at 8 ft and held at both ends.\n\n" + md(idx) + "\n")
(TAB / "portfolio.json").write_text(json.dumps(pjson, indent=1))
