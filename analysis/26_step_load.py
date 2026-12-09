# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 26 - Load that arrives suddenly on a jack already carrying load
# Run from the repo root:  `python analysis/26_step_load.py`   (after 05 and 10; about a minute, no solver)
# Writes `docs/step_load.md`, `results/tables/step_*.csv` and `results/figs/STEP_*.png`.
#
# A jack under a lifted house holds its share of the beam. This script asks what it sees when more load comes on
# quickly: over a rise time, when a neighboring support is gone in an instant, and when the beam drops onto the head.
# Each closed form is set beside a time history (`osj/step.py`).

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from osj.units import dual
from osj import designs as dz, step, house, kit
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
lb = lambda x: f"{float(x):,.0f} lb"
dec = pd.read_csv(TAB / "decision_table.csv").set_index("variant")
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
HOLD = dem["lift_reaction_lb"]
BUILDS = [k for k in dec.index if dz.standing(k)[0] == "recommended" and k in dz.BY_KEY]
H = house.House(); LINES = H.lines()
EAVE = next(v for k, v in LINES.items() if k.startswith("eave")); SPINE = next(v for k, v in LINES.items() if k.startswith("spine"))
print("recommended builds:", BUILDS, " holding load", HOLD)

# %% [markdown]
# ## The jack as a spring
# Parts in series between the beam and the top of the ground (`step.stiffness`): hand formulas, E A / L for the steel,
# across-grain modulus for the wood, the beam's bed stiffened by the solid-model ratio of case f19.

# %%
rows = []
for k in BUILDS:
    j = dz.BY_KEY[k]; p = step.stiffness(j); hold = step.JOIST_HOLD if j.role == "joist" else HOLD
    rows.append(dict(build=k, role=j.role, hold_lb=hold, **{f"k_{a.replace(' ', '_')}_lb_in": round(v) for a, v in p.items()},
                     settle_at_hold_in=hold / p["total"], period_at_hold_s=step.period(hold, p["total"]),
                     period_soft_s=step.period(hold, p["total"] * min(step.SOFT))))
ks = pd.DataFrame(rows); ks.to_csv(TAB / "step_stiffness.csv", index=False)
print(ks.round(4).to_string(index=False))
KJ = float(ks[ks.build == "C1A"].k_total_lb_in.iloc[0])

# %% [markdown]
# ## Load that comes on over a rise time
# One mass on one spring, load raised evenly over the rise time. Closed form beside the time history.

# %%
rows = []
for soft in step.SOFT:
    for tr in (0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.25, 1.0):
        for z in step.ZETAS:
            f, T = step.ramp_history(HOLD, HOLD, KJ * soft, tr, z)
            rows.append(dict(support_stiffness_share=soft, rise_s=tr, damping=z, period_s=T, factor_history=f,
                             factor_formula=step.ramp_factor(tr, T) if z == 0 else (step.step_factor(z) if tr == 0 else float("nan"))))
ramp = pd.DataFrame(rows); ramp["history_over_formula"] = ramp.factor_history / ramp.factor_formula
ramp.to_csv(TAB / "step_ramp.csv", index=False)
print(ramp[ramp.damping == 0].round(4).to_string(index=False))
chk = ramp.history_over_formula.dropna(); print("history / formula:", chk.min().round(4), "to", chk.max().round(4))
assert abs(chk - 1).max() < 0.01

# %% [markdown]
# ## A neighboring support lost in an instant
# A beam of equal spans on jacks carries the lift load of its line. One support is removed at t = 0; the others push
# only. Newmark time history of the beam (`step.lost_support`), for the end support, the one next to it and an inner one;
# the bare beam and the beam stiffened by a wall on it; the jack's own stiffness and softer ground; three dampings.

# %%
CASES = [("eave wall, 4x6", H.perimeter_beam, EAVE["lift"]), ("spine, 6x6", H.spine_beam, SPINE["lift"])]
rows = []; keep = {}
for line, size, w in CASES:
    for s in H.pier_spacings_ft:
        for lost in (0, 1, 2):
            for wall in step.WALL:
                for soft in step.SOFT:
                    for z in step.ZETAS:
                        r = step.lost_support(size, s, w, KJ * soft, lost, zeta=z, wall=wall)
                        rows.append(dict(line=line, beam=size, span_ft=s, w_plf=round(w), spans=5, lost=("end", "next to the end", "inner")[lost], beam_stiffness_x=wall,
                                         support_stiffness_share=soft, damping=z, neighbor=r["neighbor"], hold_lb=r["hold_lb"], rest_lb=r["rest_lb"], peak_lb=r["peak_lb"],
                                         factor=r["factor"], peak_over_hold=r["peak_over_hold"], supports_lifted=len(r["lifted"]), sag_rest_in=r["sag_rest_in"],
                                         sag_peak_in=r["sag_peak_in"], beam_fb_rest_psi=r["fb_rest_psi"], beam_fb_allow_psi=house.FB[size], period_s=r["T_beam_s"]))
                        if (line, s, lost, wall, soft) == (CASES[0][0], max(H.pier_spacings_ft), 2, 10.0, 1.0):
                            keep[z] = r
for n in (3, 7):                                                # fewer and more spans, one case
    r = step.lost_support(CASES[0][1], max(H.pier_spacings_ft), CASES[0][2], KJ, 1, n_spans=n, zeta=0.02, wall=10.0)
    rows.append(dict(line=CASES[0][0], beam=CASES[0][1], span_ft=max(H.pier_spacings_ft), w_plf=round(CASES[0][2]), spans=n, lost="next to the end", beam_stiffness_x=10.0,
                     support_stiffness_share=1.0, damping=0.02, neighbor=r["neighbor"], hold_lb=r["hold_lb"], rest_lb=r["rest_lb"], peak_lb=r["peak_lb"], factor=r["factor"],
                     peak_over_hold=r["peak_over_hold"], supports_lifted=len(r["lifted"]), sag_rest_in=r["sag_rest_in"], sag_peak_in=r["sag_peak_in"],
                     beam_fb_rest_psi=r["fb_rest_psi"], beam_fb_allow_psi=house.FB[CASES[0][1]], period_s=r["T_beam_s"]))
lost = pd.DataFrame(rows); lost.to_csv(TAB / "step_lost_support.csv", index=False)
RATE_Z = 0.02                                                   # the damping the ratings below are read at
five = lost[lost.spans == 5]
piv = five.pivot_table(index=["line", "span_ft", "lost", "beam_stiffness_x"], columns="damping", values="peak_lb", aggfunc="max")
print(piv.round(0).to_string())
g = five[five.damping == RATE_Z]; worst = g.loc[g.peak_lb.idxmax()]
print("worst at damping", RATE_Z, ":", worst.to_dict())
# the same case at half the time step
wl = {"end": 0, "next to the end": 1, "inner": 2}[worst.lost]
r2 = step.lost_support(worst.beam, worst.span_ft, [c[2] for c in CASES if c[0] == worst.line][0], KJ * worst.support_stiffness_share, wl, zeta=RATE_Z, wall=worst.beam_stiffness_x, dt_div=2)
DT_CHECK = r2["peak_lb"] / worst.peak_lb; print("peak at half the time step / peak:", round(DT_CHECK, 4))
# reactions of a 5-span beam on stiff supports against the textbook coefficients (0.395, 1.132, 0.974 w s)
r0 = step.lost_support("4x6", 8.0, 380.0, 1e9, 2, zeta=0.05, t_end=0.01)["R0"] / (380.0 * 8.0)
print("reactions / (w s) before the loss:", r0.round(3)); assert np.allclose(r0[:3], (0.395, 1.132, 0.974), atol=2e-3)

# %% [markdown]
# ## The beam dropping onto the head
# A weight falling through a gap onto a spring that only pushes: closed form beside the time history.

# %%
rows = []
for soft in step.SOFT:
    for h in (0.0, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 1 / 2):
        dst = HOLD / (KJ * soft)
        rows.append(dict(support_stiffness_share=soft, gap_in=h, settle_in=dst, factor_formula=step.drop_factor(h, dst), factor_history=step.drop_history(HOLD, KJ * soft, h)))
drop = pd.DataFrame(rows); drop["history_over_formula"] = drop.factor_history / drop.factor_formula; drop.to_csv(TAB / "step_drop.csv", index=False)
print(drop.round(4).to_string(index=False))
assert abs(drop.history_over_formula - 1).max() < 0.01 and abs(DT_CHECK - 1) < 0.02

# %% [markdown]
# ## What each build has in hand
# Allowables are the first-yield ratings of the decision table. The sudden-load figures are read at the damping above.

# %%
PEAK = float(worst.peak_lb); FACT = float(g.factor.max()); POH = float(g.peak_over_hold.max())
rows = []
for k in BUILDS:
    j = dz.BY_KEY[k]; kk = ks.set_index("build").loc[k]; hold = kk.hold_lb; br = float(dec.loc[k, "braced_plumb"]); fr = float(dec.loc[k, "free 2 deg"])
    pier = j.role != "joist"
    rows.append(dict(build=k, role="joist" if j.role == "joist" else "pier", hold_lb=hold, braced_lb=br, free2_lb=fr,
                     sudden_added_braced_lb=max(0.0, (br - hold) / 2.0), sudden_added_free2_lb=max(0.0, (fr - hold) / 2.0),
                     lost_neighbor_peak_lb=PEAK if pier else float("nan"), braced_over_peak=br / PEAK if pier else float("nan"), free2_over_peak=fr / PEAK if pier else float("nan"),
                     drop_gap_stiff_in=step.drop_gap(br / hold, hold / kk.k_total_lb_in), drop_gap_soft_in=step.drop_gap(br / hold, hold / (kk.k_total_lb_in * min(step.SOFT)))))
rate = pd.DataFrame(rows); rate.to_csv(TAB / "step_ratings.csv", index=False)
print(rate.round(3).to_string(index=False))

# %% [markdown]
# ## Figures

# %%
fig, ax = plt.subplots(1, 3, figsize=(13, 3.9))
def jack(a, x, y0=0.0, h=1.0, c="0.35"):
    a.add_patch(Rectangle((x - 0.22, y0), 0.44, 0.06, fc=c, ec="none")); a.add_patch(Rectangle((x - 0.07, y0), 0.14, h, fc=c, ec="none")); a.add_patch(Rectangle((x - 0.2, y0 + h - 0.06), 0.4, 0.06, fc=c, ec="none"))
def beam(a, x0, x1, y=1.0, t=0.22, **kw):
    a.add_patch(Rectangle((x0, y), x1 - x0, t, fc="#f3e6c8", ec="0.4", **kw))
def down(a, x, y, n, txt="", c="k"):
    a.annotate("", (x, y), (x, y + n), arrowprops=dict(arrowstyle="->", lw=1.4, color=c))
    if txt: a.text(x + 0.08, y + n * 0.75, txt, fontsize=8, color=c)
a = ax[0]; beam(a, 0.2, 2.8); jack(a, 1.5); down(a, 1.2, 1.22, 0.55, "held"); down(a, 1.8, 1.22, 0.9, "added over\na rise time", "#b35900")
a.set_title("Load added over a rise time", fontsize=10)
a = ax[1]; xs = (0.3, 1.1, 1.9, 2.7); beam(a, 0.1, 2.9)
for x in xs:
    if x == 1.9:
        a.plot([x - 0.2, x + 0.2], [0.1, 0.9], color="#b3261e", lw=2); a.plot([x - 0.2, x + 0.2], [0.9, 0.1], color="#b3261e", lw=2); a.text(x, -0.22, "gone at t = 0", ha="center", fontsize=8, color="#b3261e")
    else:
        jack(a, x)
xx = np.linspace(0.1, 2.9, 80); a.plot(xx, 1.0 - 0.16 * np.exp(-((xx - 1.9) / 0.55)**2), color="0.4", ls="--", lw=1)
for x in np.linspace(0.3, 2.7, 9): down(a, x, 1.24, 0.3)
a.text(1.5, 1.68, "the line's lift load", ha="center", fontsize=8); a.text(1.1, -0.22, "read here", ha="center", fontsize=8)
a.set_title("A neighboring support lost in an instant", fontsize=10)
a = ax[2]; beam(a, 0.2, 2.8, y=1.25); jack(a, 1.5); a.annotate("", (2.2, 1.0), (2.2, 1.25), arrowprops=dict(arrowstyle="<->", lw=0.8)); a.text(2.27, 1.08, "gap", fontsize=8)
down(a, 1.5, 1.5, 0.5, "the beam falls"); a.set_title("The beam drops onto the head", fontsize=10)
for a in ax:
    a.set_xlim(0, 3); a.set_ylim(-0.35, 2.3); a.set_aspect("equal"); a.axis("off"); a.plot([0, 3], [0, 0], color="0.5", lw=1)
fig.tight_layout(rect=(0, 0, 1, 0.97)); fig.savefig(FIG / "STEP_cases.png", dpi=150, bbox_inches="tight", pad_inches=0.15); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.3))
a = ax[0]; x = np.linspace(0, 4, 400); a.plot(x, [step.ramp_factor(v, 1.0) for v in x], color="#0b5cad", lw=2, label="closed form, no damping")
d = ramp[(ramp.damping == 0)]; a.plot(d.rise_s / d.period_s, d.factor_history, "o", ms=6, mfc="w", mec="#0b5cad", label="time history")
a.set_xlim(0, 4); a.set_ylim(1, 2.08); a.set_xlabel("rise time / natural period of the loaded jack"); a.set_ylabel("peak added force / added load")
a.axhline(1.1, color="0.6", lw=0.8, ls=":"); a.text(3.95, 1.105, "1.1", ha="right", va="bottom", fontsize=8, color="0.4"); a.legend(frameon=False, fontsize=8); a.set_title("Load added over a rise time", fontsize=10)
a = ax[1]
for z, c in zip(step.ZETAS, ("#8c959f", "#0b5cad", "#1a7f37")):
    r = keep[z]; a.plot(r["t"], r["R_t"], color=c, lw=1.4 if z else 0.9, label=f"damping {100 * z:g} %")
r = keep[RATE_Z]; a.axhline(r["hold_lb"], color="k", lw=0.8, ls=":"); a.axhline(r["rest_lb"], color="k", lw=0.8, ls="--")
a.text(r["t"][-1], r["hold_lb"], "before ", ha="right", va="bottom", fontsize=8, bbox=dict(fc="w", ec="none", pad=0.5, alpha=0.85)); a.text(r["t"][-1], r["rest_lb"], "at rest after ", ha="right", va="bottom", fontsize=8, bbox=dict(fc="w", ec="none", pad=0.5, alpha=0.85))
a.set_xlabel("time after the support is lost, s"); a.set_ylabel("load on the neighboring jack, lb"); a.legend(frameon=False, fontsize=8, loc="upper right")
a.set_title(f"Inner support lost, {r['size']} at {r['span_ft']:g} ft, beam stiffness x {r['wall']:g}", fontsize=10)
for a in ax:
    for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "STEP_history.png", dpi=150); plt.close(fig)

# %% [markdown]
# ## The page

# %%
k0 = ks.set_index("build"); T_lo, T_hi = ks.period_at_hold_s.min(), ks.period_soft_s.max()
f0 = five[five.damping == 0]; f5 = five[five.damping == 0.05]
bare = g[g.beam_stiffness_x == 1.0]
short = rate[(rate.role == "pier") & (rate.braced_over_peak < 1)]; ok = rate[(rate.role == "pier") & (rate.braced_over_peak >= 1)]
L = ["# Load that arrives suddenly", "",
     "A jack under a lifted house already carries its share. If more load comes onto it quickly, the jack sees more than the added load for a moment, because the house above it is moving when the load arrives. "
     "This page works out how much more, three ways the load can arrive, and what each recommended build has in hand. Ratings are first yield, as everywhere else.", "",
     "![three ways a load arrives suddenly](../results/figs/STEP_cases.png)", "",
     "## Short answers", "",
     f"- **Lowering or raising a neighboring jack by hand is not a sudden load.** A loaded jack's natural period is {1000 * T_lo:.0f} ms on a stiff footing and up to {1000 * T_hi:.0f} ms on soft ground. "
     f"Load that takes longer than {10 / math.pi:.1f} periods to arrive, {10 / math.pi * T_hi:.1f} s at the most, adds less than 10 % over its own weight.",
     f"- **A neighboring support lost in an instant** puts {g.peak_over_hold.min():.1f} to {POH:.1f} times its holding load on the jack next to it for a moment "
     f"({g.factor.min():.1f} to {FACT:.1f} times the load it ends up gaining), at {100 * RATE_Z:g} % damping. The largest peak found is {lb(round(PEAK, -1))}, "
     f"when the support {worst.lost} goes, on the {worst.line.split(',')[0]} line ({worst.beam}) with piers at {worst.span_ft:g} ft.",
     ("- Against that peak: " + ", ".join(f"{r.build} has {r.braced_over_peak:.2f} times it" for r in ok.itertuples()) + " and would stay below first yield; "
      + ", ".join(f"{r.build} has {r.braced_over_peak:.2f}" for r in short.itertuples()) + " and would not. " if len(short) else
      "- Every pier build's braced rating is above that peak. ")
     + ("What is passed first: " + "; ".join(f"{r.build}, {dec.loc[r.build, 'governs'].split(':')[-1].strip()}" for r in short.itertuples()) + ". " if len(short) else "")
     + f"The doubled pier load the builds are sized for ({lb(dem['braced_required_lb'])}) covers a neighbor lost slowly, not one lost in an instant.",
     f"- **Never let a beam drop onto a jack.** On a stiff footing a fall of {rate.drop_gap_stiff_in.max():.2f} in or less at the holding load is enough to reach the braced rating of every build; "
     f"on soft ground {rate.drop_gap_soft_in.min():.2f} in for the build with the least in hand and {rate.drop_gap_soft_in.max():.2f} in for the one with the most. Bring every jack up snug before anything beside it is let down, and keep cribbing within a shim of the beam.", "",
     "## What each build has in hand", "",
     "| build | holds | braced rating | load that may arrive at once, braced | free-standing at 2 deg | load that may arrive at once, free-standing | peak after a lost neighbor | braced rating / peak | free-standing / peak | fall that reaches the braced rating, stiff footing / soft ground |",
     "|---|---|---|---|---|---|---|---|---|---|"]
for r in rate.itertuples():
    pk = lb(round(r.lost_neighbor_peak_lb, -1)) if r.role == "pier" else "none"
    L.append(f"| [{r.build}](portfolio/{r.build}.md) | {lb(r.hold_lb)} | {lb(r.braced_lb)} | {lb(round(r.sudden_added_braced_lb, -1))} | {lb(r.free2_lb)} | {lb(round(r.sudden_added_free2_lb, -1))} | {pk} | "
             + (f"{r.braced_over_peak:.2f} | {r.free2_over_peak:.2f}" if r.role == "pier" else "none | none") + f" | {r.drop_gap_stiff_in:.3f} in / {r.drop_gap_soft_in:.2f} in |")
L += ["", "How each column was obtained:", "",
      "- *Load that may arrive at once*: (rating - holding load) / 2. Hand formula: a load put in an instant on one mass on a spring peaks at twice its weight. "
      f"The time history of one mass gives the same 2.000 with no damping and {step.step_factor(0.05):.2f} at 5 % damping. This is the figure for a load of known size from any source.",
      f"- *Peak after a lost neighbor*: the largest load on a neighboring jack in the beam time histories below, at {100 * RATE_Z:g} % damping, over both beam lines, both pier spacings, three positions of the lost support, "
      "three beam stiffnesses and three support stiffnesses. Model level: a beam of line elements on one-way springs. It is the same figure for every pier build because the jack's own stiffness hardly changes it. "
      "The joist jacks show **none**: a joist's neighbors share load through the floor boards, which this beam model does not describe.",
      "- *Fall that reaches the braced rating*: hand formula for a weight dropped on a spring, the weight being the holding load, with the jack's stiffness from the table below "
      f"(stiff footing) and {min(step.SOFT):g} of it (soft ground). The time history of a mass falling onto a one-way spring agrees within {max(0.01, math.ceil(abs(drop.history_over_formula - 1).max() * 1e4) / 100):.2f} %.", "",
      "The free-standing columns use the allowable at 2 deg of lean. A jack that is not braced has less in hand for the same event; that is one more reason to brace.", "",
      "## The jack as a spring", "",
      "Hand formulas, parts in series between the beam and the top of the ground: the bare screw between nut and head on its root area, the body pipe, the beam's side grain under the head plate "
      "(across-grain modulus over the beam's depth, times the ratio a solid beam model gives in [case f19](tall_lifts.md)), and the wood pad under the base plate. The ground itself is not in the table; "
      f"it is covered by running every case again with the support at {' and '.join(f'{v:g}' for v in step.SOFT[1:])} of this stiffness.", "",
      "| build | screw | body | beam's side grain | pad | all in series | settles under its holding load | natural period, holding load |", "|---|---|---|---|---|---|---|---|"]
kf = lambda v: "none" if pd.isna(v) else f"{v / 1000:,.0f} kip/in"
for r in ks.itertuples():
    L.append(f"| {r.build} | {kf(r.k_screw_lb_in)} | {kf(getattr(r, 'k_body_lb_in', float('nan')))} | {kf(r.k_head_bed_lb_in)} | {kf(r.k_pad_lb_in)} | {kf(r.k_total_lb_in)} | {r.settle_at_hold_in:.4f} in | {1000 * r.period_at_hold_s:.1f} ms |")
L += ["", "The wood is the soft part in every build. The steel differs between builds by a factor of three and the total by less than two.", "",
      "## Load that comes on over a rise time", "",
      "One mass (the holding load plus the added load) on the jack's spring; the added load rises evenly over the rise time and stays. Closed form: 1 + |sin(pi tr / T)| / (pi tr / T), "
      f"tr the rise time and T the natural period. Time history: Newmark's average-acceleration method, 200 steps a period. The two agree to {abs(chk - 1).max() * 100:.2f} % over every row.", "",
      "![factor against rise time, and a time history of a lost support](../results/figs/STEP_history.png)", "",
      "| support stiffness | natural period | rise time | peak added force / added load, no damping | 2 % damping | 5 % damping |", "|---|---|---|---|---|---|"]
for (soft, tr), d in ramp.groupby(["support_stiffness_share", "rise_s"], sort=False):
    if tr in (0.0, 0.005, 0.02, 0.1, 1.0):
        v = d.set_index("damping").factor_history
        L.append(f"| {'the jack alone' if soft == 1 else f'{soft:g} of the jack'} | {1000 * d.period_s.iloc[0]:.0f} ms | {tr:g} s | {v[0.0]:.2f} | {v[0.02]:.2f} | {v[0.05]:.2f} |")
L += ["", "A load that arrives in a few periods or more is a static load. Turning a screw, pumping a bottle jack or easing a neighbor down takes seconds.", "",
      "## A neighboring support lost in an instant", "",
      "A beam of five equal spans stands on jacks and carries the lift load of its line. At t = 0 one support is gone: a jack kicked out, a pad that punches through, a crib that rolls. "
      "The beam is line elements with their own mass; the supports are springs that push and cannot pull, so a beam that rebounds lifts off and comes back down. "
      f"Before the loss the model's reactions match the textbook figures for five spans ({', '.join(f'{v:.3f}' for v in r0[:3])} of the load on one span, at the end, next to it and inside). "
      f"The governing case run again at half the time step gives {DT_CHECK:.3f} of the same peak.", "",
      "Three things are varied because they are not known: the beam's stiffness (the bare beam, and 10 and 100 times it for a wall standing on the beam and bending with it), "
      "the support stiffness (as above) and damping (none; 2 % and 5 % of critical, a low and an ordinary figure for a timber floor*).", "",
      f"| line | spacing | support lost | beam stiffness | load on the neighbor before | at rest after | peak, no damping | peak, {100 * RATE_Z:g} % | peak, 5 % | peak / at-rest gain, {100 * RATE_Z:g} % | sag under the lost support at rest | bare beam's bending stress at rest / allowable |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for (line, s, lo, wall), d in five[five.support_stiffness_share == 1.0].groupby(["line", "span_ft", "lost", "beam_stiffness_x"], sort=False):
    v = d.set_index("damping"); a = v.loc[RATE_Z]
    L.append(f"| {line} | {s:g} ft | {lo} | x {wall:g} | {lb(round(a.hold_lb, -1))} | {lb(round(a.rest_lb, -1))} | {lb(round(v.loc[0.0].peak_lb, -1))} | {lb(round(a.peak_lb, -1))} | {lb(round(v.loc[0.05].peak_lb, -1))} | "
             f"{a.factor:.2f} | {a.sag_rest_in:.2f} in | {a.beam_fb_rest_psi / a.beam_fb_allow_psi:.1f} |")
sp = lost[lost.spans != 5]
L += ["", "Reading it:", "",
      f"- The peak is {g.factor.min():.1f} to {FACT:.1f} times the gain the jack ends up with at {100 * RATE_Z:g} % damping, and {f5.factor.min():.1f} to {f5.factor.max():.1f} at 5 %. "
      f"The figure of 2 for one mass is not a ceiling for a beam: several of its modes add up. With no damping at all the model gives {f0.factor.min():.1f} to {f0.factor.max():.1f}, "
      f"and in {int((f0.supports_lifted > 2).sum())} of {len(f0)} undamped runs the beam leaves more than two supports and lands again; those runs are shown and not used.",
      f"- Softer supports do not raise the peak: over all cases at {100 * RATE_Z:g} % the peak with the support at {min(step.SOFT):g} of the jack's stiffness is "
      f"{(g[g.support_stiffness_share == min(step.SOFT)].peak_lb.values / g[g.support_stiffness_share == 1.0].peak_lb.values).min():.2f} to "
      f"{(g[g.support_stiffness_share == min(step.SOFT)].peak_lb.values / g[g.support_stiffness_share == 1.0].peak_lb.values).max():.2f} of the peak on the jack alone. The beam and the weight on it set the pace, not the jack.",
      f"- The bare beam could not carry the doubled span: its bending stress at rest would be {bare.beam_fb_rest_psi.min() / bare.beam_fb_allow_psi.iloc[0]:.0f} to "
      f"{(bare.beam_fb_rest_psi / bare.beam_fb_allow_psi).max():.0f} times the allowable. Those rows say what the neighbors would see if it did. In a house the wall above carries with the beam, which is the x 10 and x 100 rows.",
      "- Fewer or more spans, one case (support next to the end, x 10, 2 %): " + "; ".join(f"{int(r.spans)} spans, peak {lb(round(r.peak_lb, -1))}" for r in sp.itertuples())
      + f"; five spans, {lb(round(five[(five.line == CASES[0][0]) & (five.span_ft == max(H.pier_spacings_ft)) & (five.lost == 'next to the end') & (five.beam_stiffness_x == 10) & (five.support_stiffness_share == 1) & (five.damping == 0.02)].peak_lb.iloc[0], -1))}.", "",
      "## The beam dropping onto the head", "",
      "A weight W falling a height h onto a spring it would compress by d at rest: peak force = W (1 + sqrt(1 + 2 h / d)). With no fall at all that is 2 W, the instant load again. "
      "A jack on wood settles only a few thousandths of an inch under its load, so a small fall is a large blow.", "",
      "| support stiffness | settles under the holding load | fall | peak force / weight, formula | time history |", "|---|---|---|---|---|"]
for r in drop.itertuples():
    L.append(f"| {'the jack alone' if r.support_stiffness_share == 1 else f'{r.support_stiffness_share:g} of the jack'} | {r.settle_in:.4f} in | {r.gap_in:.3f} in | {r.factor_formula:.2f} | {r.factor_history:.2f} |")
L += ["", "The beam itself bends and softens the blow, and that is not counted here, so these figures are on the high side for a fall in the middle of a span and about right for a fall directly over a jack.", "",
      "## What this leaves out", "",
      "- Everything is elastic. Wood that crushes under the head and steel that yields both take energy out and lower the peak; none of that is used, in keeping with first-yield ratings.",
      "- The house above is a line load on a beam. Floors, walls and roof tie the lines together and share a lost support sideways; the wall-on-beam stiffness is a range, not a measurement.",
      "- Sideways motion. A support that is knocked out usually goes with a sideways push on the beam; the bracing and sliding checks are on [their own pages](tools/README.md).",
      "- Damping is assumed, not measured.",
      "- No test. Jacks are proof-tested by a slow load (120 % of rating in the practice read for this page [NASA-JACKS]); no shock or drop test for jacks was found.", "",
      "## Sources", "",
      "The factor of 2 on loads over a support removed in an instant is the one building codes for progressive collapse use for a static analysis [UFC-PC]. The formulas for a ramp and for a dropped weight are the standard ones for one mass on a spring*. "
      "Timber floor damping of 2 to 5 % is a remembered range*. Tags are in the [bibliography](bibliography.md).", "",
      "Tables: `results/tables/step_stiffness.csv`, `step_ramp.csv`, `step_lost_support.csv`, `step_drop.csv`, `step_ratings.csv`. Code: `osj/step.py`, `analysis/26_step_load.py`.", ""]
(DOC / "step_load.md").write_text(dual("\n".join(L) + "\n")); print("wrote docs/step_load.md")
