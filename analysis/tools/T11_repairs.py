# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T11 - Joist and beam repairs made while the jacks hold the floor
# Run from the repo root:  `python analysis/tools/T11_repairs.py`  (after `09_mcilhenny.py` and `T09_piers.py`)
# Writes `docs/tools/repairs.md`, `results/tools/repair_*.csv` and `results/figs/T11_repairs.png`.
#
# A full-length sister, a nailed scab over a crack, a beam joint over a pier and a notched joist end, for Southern Pine
# No.2 joists under an ordinary floor load. Formulas in `osj/tools/repairs.py`. Hand calculation, not tested.

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from osj import house as hs
from osj.kit import inch, lbf
from osj.plotstyle import use, MUTED, INK2
from osj.tools import repairs as rp, fasteners as fa, piers as pr
TAB, DOC, FIG = ROOT / "results/tools", ROOT / "docs/tools", ROOT / "results/figs"
H = hs.House(); D_, L_ = H.floor_dead, H.floor_live
dem = json.loads((ROOT / "results/tables/mcilhenny_demand.json").read_text()); P = dem["service_reaction_lb"]
ft = lambda v: f"{v:.1f} ft ({v * 0.3048:.2f} m)"
psi = lambda v: f"{v:,.0f} psi ({v * 0.006895:.1f} MPa)"

# %% [markdown]
# ## How far a joist spans alone

# %%
srow = []
for s in rp.JOISTS:
    for sp in (16.0, 24.0):
        L, k = rp.max_span(s, sp, D_, L_); j = rp.joist(s, L, sp, D_, L_)
        srow.append(dict(size=s, spacing_in=sp, max_span_ft=L, governs=k, check=max(j["fb"] / j["Fb"], j["fv"] / j["Fv"], j["defl"] / j["defl_limit"])))
spans = pd.DataFrame(srow); spans.to_csv(TAB / "repair_spans.csv", index=False)

# %% [markdown]
# ## A nailed scab over a crack at mid span

# %%
CASES = (("2x6", 9.0), ("2x8", 10.0), ("2x8", 11.5), ("2x10", 12.0), ("2x10", 14.0), ("2x12", 16.0))
crow = []
for s, L in CASES:
    for faces in (1, 2):
        r = rp.scab(s, L, 16.0, D_, L_, faces)
        crow.append(dict(size=s, span_ft=L, faces=faces, M_inlb=r["M"], scab_len_in=r.get("scab_len"), nails_per_group=r.get("nails_per_group"), nails_total=r.get("nails_total"),
                         nail_force_lb=r.get("nail_force"), nail_Z_lb=r.get("nail_Z"), fb_scab=r["fb_scab"], Fb=r["Fb"], scab_ok=r["scab_ok"]))
scabs = pd.DataFrame(crow); scabs.to_csv(TAB / "repair_scabs.csv", index=False)

# %% [markdown]
# ## A beam joint over a pier, and a notched joist end

# %%
brow = []
for s in ("4x6", "6x6"):
    need = rp.bearing_length(s, P / 2)
    for nm, along in (("single stack, long side across the beam", pr.BLOCK[0]), ("double stack", pr.BLOCK[2])):
        brow.append(dict(beam=s, pier=nm, reaction_each_lb=P / 2, need_in=need, have_in=along / 2, ok=need <= along / 2))
brg = pd.DataFrame(brow); brg.to_csv(TAB / "repair_bearing.csv", index=False)
nrow = []
for s in rp.JOISTS:
    L = float(spans[(spans["size"] == s) & (spans.spacing_in == 16.0)].max_span_ft.iloc[0]); j = rp.joist(s, L, 16.0, D_, L_)
    vn, v0 = rp.notched_shear(s)
    nrow.append(dict(size=s, span_ft=L, reaction_lb=j["V"], whole_lb=v0, notched_lb=vn, ok=j["V"] <= vn, bearing_need_in=rp.bearing_length(s, j["V"])))
notch = pd.DataFrame(nrow); notch.to_csv(TAB / "repair_notch.csv", index=False)

# %% [markdown]
# ## Checks

# %%
ex = rp.scab("2x8", 11.5, 16.0, D_, L_, 2); xy = rp.scab_group("2x8", ex["scab_len"])
far = np.array([1e6, 0.0]); Fg = fa.group_elastic(xy, np.array([0.0, ex["M"] / 2 / (far[0] - xy.mean(axis=0)[0])]), far)   # a small force far away = a pure twist
chk_group = float(np.sqrt((Fg**2).sum(axis=1)).max()) / ex["nail_force"]
assert abs(chk_group - 1) < 0.01, chk_group
assert abs(spans.check.max() - 1) < 1e-6 and abs(spans.check.min() - 1) < 1e-6

# %% [markdown]
# ## Drawing

# %%
use(); fig, ax = plt.subplots(figsize=(9, 3.6)); d = rp.section("2x8")[1]; Ls = ex["scab_len"]; Lj = 11.5 * 12
ax.add_patch(Rectangle((0, 0), Lj, d, fc="#f0dcc0", ec="k", lw=0.8))
ax.add_patch(Rectangle((Lj / 2 - Ls / 2, 0), Ls, d, fc="#d9b48a", ec="k", lw=0.9, alpha=0.9))
ax.plot([Lj / 2, Lj / 2 + 1.5], [0, d * 0.7], color="#b3261e", lw=1.6)
for sgn in (-1, 1):
    ax.plot(Lj / 2 + sgn * xy[:, 0], xy[:, 1] + d / 2, "o", ms=2.6, color="k")
for x in (0, Lj):
    ax.add_patch(Rectangle((x - 2.75, -5.5), 5.5, 5.5, fc="#e3e5e8", ec="k", lw=0.8))
ax.annotate("crack", (Lj / 2 + 1, d * 0.5), (Lj / 2 + 8, d + 7), fontsize=8.5, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.annotate(f"scab, 2x8 x {Ls / 12:g} ft, one on each face", (Lj / 2 - Ls / 4, d), (Lj / 2 - Ls / 2 - 30, d + 7), fontsize=8.5, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.annotate(f"16d nails, two rows at {rp.NAIL_PITCH:g} in,\n{ex['nails_per_group']} each side of the crack on each face", (Lj / 2 + Ls / 4, d / 2), (Lj / 2 + Ls / 2 + 4, d + 6), fontsize=8.5, color=INK2,
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
ax.text(0, -9.5, "beam", ha="center", fontsize=8.5, color=INK2); ax.text(Lj, -9.5, "beam", ha="center", fontsize=8.5, color=INK2)
ax.set_xlim(-8, Lj + 8); ax.set_ylim(-12, d + 14); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Scab over a crack at mid span of a 2x8 joist spanning 11.5 ft (side view)", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "T11_repairs.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Write the page

# %%
Z = rp.nail_value(); n_sis = math.ceil(11.5 * 12 / rp.SISTER_NAILS[1]) * rp.SISTER_NAILS[0]
L = ["# Joist and beam repairs made while the jacks hold the floor", "",
     "Written by `analysis/tools/T11_repairs.py`. Formulas: `osj/tools/repairs.py`. Hand calculation, not tested.", "",
     f"For Southern Pine No.2 joists and beams under a floor of {D_:g} psf dead and {L_:g} psf live load [IRC-LOADS]. Allowable bending from the grade's design values "
     f"([`bibliography.md`](../bibliography.md), SP-DV; sizes over 2x4 recalled*) times {rp.CR:g} for joists that share load [NDS-ADJ]*, shear {hs.FV:g} psi, live-load sag held to span/{rp.DEFL_LIVE:g} [IRC-DEFL]*. "
     f"Nails are taken as in wet wood (crawl space): one 16d common through a 2x into a 2x holds {lbf(Z)} sideways ([`fasteners.md`](fasteners.md)).", "",
     "Lift the joist or beam back to line first ([`lift_plan.md`](lift_plan.md); the joist jack in the [design portfolio](../portfolio/README.md)), fasten the repair with the load on the jack, then let down.", "",
     "## How far a joist spans alone", "",
     "This is also the table for a **full-length sister**: a new joist of the same depth beside the old one, bearing on both beams, sized as if the old one were not there.", "",
     "| joist | at 16 in (406 mm) | set by | at 24 in (610 mm) | set by |", "|---|---|---|---|---|"]
for s in rp.JOISTS:
    a = spans[(spans["size"] == s) & (spans.spacing_in == 16)].iloc[0]; b = spans[(spans["size"] == s) & (spans.spacing_in == 24)].iloc[0]
    L.append(f"| {s} | {ft(a.max_span_ft)} | {a.governs} | {ft(b.max_span_ft)} | {b.governs} |")
L += ["", f"Method: one joist on two supports, uniform load; bending, shear and live-load sag by beam formulas. A span longer than its row is over-stressed already, new wood or old: add a beam line or deeper sisters rather than patching.", "",
      f"Nails for a full-length sister: {rp.SISTER_NAILS[0]} x 16d in a line every {inch(rp.SISTER_NAILS[1])}, staggered top and bottom, plus construction adhesive if wanted. "
      "They only tie the two together; each joist carries its own share to its own bearing, so the count is common practice, not a calculated number.", "",
      "## A nailed scab over a crack", "",
      "A scab is a short piece of the joist's own size nailed over a crack or a bad notch. The joist carries no bending at the crack, so the scabs carry all of it there, "
      f"and the nails on each side of the crack hand it back to the joist as a twist on the nail group. Two rows of 16d at {inch(rp.NAIL_PITCH)}, {inch(rp.NAIL_EDGE)} from the edges, crack at mid span (the worst place), joists at 16 in.", "",
      "| joist | span | scabs | bending at the crack | shortest scab | nails each side of the crack, each face | all nails | most loaded nail / its value | bending in the scab / allowable |", "|---|---|---|---|---|---|---|---|---|"]
for r in scabs.itertuples():
    L.append(f"| {r.size} | {ft(r.span_ft)} | {'one face' if r.faces == 1 else 'both faces'} | {r.M_inlb / 12:,.0f} lb-ft ({r.M_inlb * 0.000113:.2f} kN-m) | "
             + (f"{r.scab_len_in / 12:g} ft ({r.scab_len_in * 0.0254:.2f} m) | {int(r.nails_per_group)} | {int(r.nails_total)} | {r.nail_force_lb / r.nail_Z_lb:.2f}" if pd.notna(r.scab_len_in) else "none fits | | | ")
             + f" | {r.fb_scab / r.Fb:.2f}{'' if r.scab_ok else ' **over**'} |")
one_over = int((~scabs[scabs.faces == 1].scab_ok).sum()); n1 = len(scabs[scabs.faces == 1])
L += ["", f"- A scab on one face is over its own bending strength in {one_over} of {n1} rows: it is one board doing the joist's whole job with no help. Use both faces, or a full-length sister.",
      f"- A scab is {scabs[scabs.faces == 2].scab_len_in.min() / 12:g} to {scabs[scabs.faces == 2].scab_len_in.max() / 12:g} ft long and takes {int(scabs[scabs.faces == 2].nails_total.min())} to {int(scabs[scabs.faces == 2].nails_total.max())} nails. "
      f"A full-length sister on the 2x8 at 11.5 ft takes about {n_sis}: the sister is less nailing, has no joint that can creep, and is the repair to prefer wherever it can be slid in.",
      "- Method: elastic nail group, each nail's force in proportion to its distance from the group's center; checked against the group formula of the fasteners module "
      f"(ratio {chk_group:.3f}). Splitting of the old joist by this many nails is not checked: pre-drill dry old pine.", "",
      "![scab](../../results/figs/T11_repairs.png)", "",
      "## A beam joint over a pier", "",
      f"Beams are joined only over a pier, each end bearing on it, never between piers. With the service load of the worked house on the pier ({lbf(P)}), half to each end:", "",
      "| beam | pier | bearing needed, each end | bearing there, each end | fits |", "|---|---|---|---|---|"]
for r in brg.itertuples():
    L.append(f"| {r.beam} | {r.pier} | {inch(round(r.need_in, 2))} | {inch(round(r.have_in, 2))} | {'yes' if r.ok else 'no'} |")
L += ["", "A single-stack block pier ([`piers.md`](piers.md)) is turned with its long side across the beam, which leaves under 4 in (102 mm) along the beam for each end of a joint: enough for bearing, little for error. "
      "Put a double stack, or a solid cap laid along the beam on a double stack, under a joint. Tie the two ends with a 2x on each side, 3 ft long, nailed like a sister; the side pieces keep the ends in line and carry no bending.", "",
      "## A notched joist end", "",
      f"A joist notched on its bottom at the bearing loses shear strength faster than it loses depth (the remaining depth squared over the full depth) [NDS-NOTCH]*. With the deepest notch the code allows at an end, {rp.NOTCH_END:g} of the depth [IRC-R502.8]*:", "",
      "| joist | span | end reaction | whole joist holds | notched joist holds | notch ok | bearing length needed |", "|---|---|---|---|---|---|---|"]
for r in notch.itertuples():
    L.append(f"| {r.size} | {ft(r.span_ft)} | {lbf(r.reaction_lb)} | {lbf(r.whole_lb)} | {lbf(r.notched_lb)} | {'yes' if r.ok else 'no'} | {inch(round(r.bearing_need_in, 2))} (code minimum {inch(rp.END_BEARING)} [IRC-R502.6]*) |")
L += ["", "A joist with a deeper notch, or a split running from the notch, gets a full-length sister or a joist hanger on the beam; a scab does not help at an end.", "",
      "## Cut list: one cracked 2x8 joist spanning 11.5 ft", "",
      "| # | piece | size | count | where bought |", "|---|---|---|---|---|",
      "| 1 | sister (preferred) | 2x8 Southern Pine No.2, 12 ft, cut to bear on both beams | 1 | Home Depot or a lumber yard (price not read) |",
      f"| 2 | or scabs | 2x8 Southern Pine No.2, {ex['scab_len'] / 12:g} ft | 2 | the same |",
      f"| 3 | nails | 16d common, 3-1/2 in | {n_sis} for the sister, {ex['nails_total']} for the scabs | Home Depot |",
      "| 4 | adhesive (optional) | construction adhesive, one tube | 1 | Home Depot |", "",
      "## Build steps", "",
      "1. Find why it broke: a knot, a plumber's notch, rot, or a span too long for the size (first table). Rot is cut back to sound wood and the wet source fixed first.",
      "2. Jack the joist to line next to the damage with a pad or a spreader under it, in small steps.",
      "3. Sister: cut the new joist to bear at least 1-1/2 in on each beam, crown up, slide it in, clamp it to the old one, nail in lines every 16 in from the middle outward.",
      f"4. Scabs: center a {ex['scab_len'] / 12:g} ft piece on the crack on each face, clamp, and nail two rows at {inch(rp.NAIL_PITCH)} from both faces, nails staggered so they do not meet.",
      "5. Let the jack down and check the floor above for a hump or a gap.", "",
      "## Use steps (looking after it)", "",
      "1. Look at the repair after a season: nails tight, no new split from the nail rows, no sag at the scab's ends.",
      "2. Do not notch or drill a sister or a scab for pipes or wires.", "",
      "## Limits", "",
      "- Uniform floor load only: a wall, a tub or a piano on the joist is a point load and needs its own check.",
      "- Old lumber is often a true 2 in thick and denser than new; the tables use today's dressed sizes and No.2 values, so they are for the new wood, and the old joist is not credited.",
      "- Values marked * are written from memory. Nail splitting, long-term creep of a nailed joint and decay are not modeled."]
(DOC / "repairs.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/repairs.md")
