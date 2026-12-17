# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 29 - What the ground allows: every tool on five soils
# Run from the repo root:  `python analysis/29_soil.py`  (seconds; after `28_geotech.py` and the tool pages)
#
# Each tool's own rating is for the steel and the wood. On soft ground the soil under its pad can give out first.
# This page puts every ground-bearing piece of the kit (jack pads, crib bases, the toe-jack carriage, shore feet,
# raker soles) on five soils: two code values that apply anywhere in North America, and three Houston cases from
# the borings near the McIlhenny house and the University of Houston (`docs/geotech.md`). It also sets out what a
# soft soil means for the piers beside a lift. Writes `docs/soil.md` and `results/tables/soil_*.csv`.

# %%
import sys, pathlib, json, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import soil as sl, kit, house, designs as dz, geotech as gt
from osj.kit import inch, lbf, psf
from osj.tools import toe, rakers as rk, shores as sh

TAB, DOC = ROOT / "results/tables", ROOT / "docs"
S = sl.soils()
dem = json.loads((TAB / "mcilhenny_demand.json").read_text())
DEMANDS = {"lift": dem["free_required_lb"], "turn": dem["turn_required_lb"], "braced": dem["braced_required_lb"]}
SERVICE = dem["service_reaction_lb"]
X1, X2 = dz.BY_KEY["X1"], dz.BY_KEY["X2"]
k = lambda x: f"{x / 1000:,.1f}k"                     # compact lb in wide tables


def mark(v, need):
    return f"**{k(v)}**" if v < need else k(v)


# %% [markdown]
# ## Soil cases

# %%
soil_tab = pd.DataFrame([dict(key=s.key, soil=s.name, region=s.region, q_psf=round(s.q_psf), basis=s.basis) for s in S])
soil_tab.to_csv(TAB / "soil_cases.csv", index=False)

# %% [markdown]
# ## Pad size each McIlhenny demand needs on each soil, and a general table

# %%
need = pd.DataFrame([dict(soil=s.name, **{f"{n}_side_in": sl.square_side_in(P, s.q_psf) for n, P in {**DEMANDS, "service": SERVICE}.items()}) for s in S])
need.to_csv(TAB / "soil_pad_side.csv", index=False)
GEN = (2000, 4000, 6000, 8000)
gen = pd.DataFrame([dict(soil=s.name, **{f"{P}_lb": sl.square_side_in(P, s.q_psf) for P in GEN}) for s in S])

# %% [markdown]
# ## Jack pads, crib bases, shore feet

# %%
rows = []
for j in (X1, X2):
    for p in kit.PADS.values():
        a, b = p.footprint(j.base[0]); A = a * b - math.pi / 4 * dz.pad_hole_d(j) ** 2
        rows.append(dict(item=f"{j.key} on pad {p.key}", kind="jack pad", area_sqin=A, own_lb=float("nan"), **{s.key: s.q_psf * A / 144 for s in S}))
for c in kit.CRIBS.values():
    A = c.base.width * c.base.length
    rows.append(dict(item=f"{c.name} (base {c.base.n} x {c.base.size} x {c.base.length:g} in)", kind="crib base", area_sqin=A, own_lb=c.capacity, **{s.key: s.q_psf * A / 144 for s in S}))
shb = pd.read_csv(ROOT / "results/tools/shore_builds.csv")
for p in kit.PADS.values():
    a, b = p.footprint(sh.POST["b"]); A = a * b
    rows.append(dict(item=f"shore foot (4x4) on pad {p.key}", kind="shore foot", area_sqin=A, own_lb=float(shb.allowable_lb.max()), **{s.key: s.q_psf * A / 144 for s in S}))
gr = pd.DataFrame(rows); gr.to_csv(TAB / "soil_ground_limits.csv", index=False)

# %% [markdown]
# ## Toe-jack carriage

# %%
tb = pd.read_csv(ROOT / "results/tools/toe_builds.csv").set_index("build")
TOE_DEMAND = {k_: (DEMANDS["turn"] if k_ == "TJ4" else DEMANDS["braced"]) for k_ in toe.BUILDS}
tr = pd.DataFrame([r for k_, c in toe.BUILDS.items() for r in toe.soil_rows(c, DEMANDS, rating=float(tb.loc[k_, "rating_lb"]))])
tr.to_csv(TAB / "soil_toe_carriage.csv", index=False)

# %% [markdown]
# ## Raker soles: the raker presses its sole down with the uplift's twin

# %%
lim = pd.read_csv(ROOT / "results/tools/raker_limits.csv"); lim = lim[lim.governs == True]
rr = []
for r in lim.itertuples():
    a = math.radians(r.angle_deg); g = rk.geometry(r.height_ft, r.angle_deg)
    L = min(g["run_in"] + 36, sh.POST["d"] / math.sin(a) + 2 * house.pad_overhang_limit(sh.POST["b"]))   # 4x4 sole, flat, spread along its grain both ways from the foot
    A = sh.POST["d"] * L
    rr.append(dict(height_ft=r.height_ft, angle_deg=r.angle_deg, holds_lb=r.holds_lb, governs=r.part, sole_bearing_in=L, down_at_rating_lb=r.holds_lb * math.tan(a),
                   **{s.key: s.q_psf * A / 144 / math.tan(a) for s in S}))
rk_t = pd.DataFrame(rr); rk_t.to_csv(TAB / "soil_rakers.csv", index=False)

# %% [markdown]
# ## Piers beside a lift: the neighbors on clay as springs (osj/settle.py)

# %%
from osj import settle as se, step as stp
kjs = stp.stiffness(X1)["total"]
nb = []
for s in S:
    if s.key == "sand":
        continue                                                  # the spring is for clay (undrained); sand settles under drained load
    for pk_ in ("A", "B"):
        a_, b_ = kit.PADS[pk_].footprint(X1.base[0]); kp = se.pad_spring(s.q_psf, a_ * b_)
        kj = 1 / (1 / kjs + 1 / se.pad_spring(s.q_psf, *[x * y for x, y in [kit.PADS["C"].footprint(X1.base[0])]]))
        r = se.replace_pier(k_pier=kp, k_jack=kj, w_plf=DEMANDS["lift"] / 8.0, lift_in=0.25)
        nb.append(dict(soil=s.name, neighbor_pad=pk_, k_pier_lb_in=kp, settle_in=r["settle_neighbors_in"], pier_before_lb=r["before"][3],
                       jack_holding_lb=r["holding"][3], jack_lifted_lb=r["lifted"][3], neighbor_lifted_lb=r["lifted"][2], jack_travel_in=r["jack_total_travel_in"]))
nb = pd.DataFrame(nb); nb.to_csv(TAB / "soil_neighbors.csv", index=False)
p22 = pd.read_csv(TAB / "fea_pad_soil.csv") if (TAB / "fea_pad_soil.csv").exists() else pd.DataFrame()

# %% [markdown]
# ## Write the page

# %%
rep = pd.read_csv(TAB / "geotech_reported.csv")
pvr = rep[rep.item.str.startswith("PVR")].iloc[0]
setl = rep[rep.item.str.contains("ground settlement")].iloc[0]
hw = sl.by_key()["hou_worst"]; cl = sl.by_key()["clay"]
L = ["# What the ground allows: every tool on five soils", "",
     "Written by `analysis/29_soil.py`. Each tool's rating on its own page is for its steel and wood. On soft ground the soil under its pad can give out first, "
     "so this page checks every piece that stands on the ground against five soils and gives the load that is usable on each. Use the code rows anywhere in North America "
     "where nothing is known about the soil; use the Houston rows for the Gulf Coast clay around the University of Houston and the McIlhenny house, and for any site "
     "whose soil is known to be as soft. A boring or a pocket penetrometer at the house replaces all of them.", "",
     "## The soils", "",
     "| soil | where it applies | allowable pressure under a pad | basis |", "|---|---|---|---|"]
L += [f"| {s.name} | {s.region} | {psf(s.q_psf)} | {s.basis} |" for s in S]
L += ["", f"The code values are presumptive values for permanent footings [IRC-SOIL]. The Houston values are the undrained strength of the clay "
      f"(the strength it has while a lift is made, before it can drain) times {gt.NC_SURFACE:g}, divided by a factor of safety of {gt.FS_BEARING:g}, "
      "for the weakest band in the top 6 ft (1.8 m), from [`geotech.md`](geotech.md). The worst upland value is the 10th percentile of the lab tests: "
      "expect it after a wet spell, under a downspout, or over an old filled ditch.", "",
      "## Loads", "",
      f"The McIlhenny house (`docs/mcilhenny.md`): {lbf(DEMANDS['lift'])} on one pier while the house is lifted evenly, {lbf(DEMANDS['turn'])} on the jack leading the lift, "
      f"{lbf(DEMANDS['braced'])} when both neighbors are unloaded, and {lbf(SERVICE)} on a pier in service with live load. "
      "A **bold** value below is one that does not reach the demand it is compared with.", "",
      "## Pad size for a load", "",
      "Side of a square pad, in (mm), that keeps the soil at its allowable value. The McIlhenny demands first, then round loads for other houses.", "",
      "| soil | " + " | ".join(f"{n} ({k(P)} lb)" for n, P in {**DEMANDS, "service": SERVICE}.items()) + " | " + " | ".join(f"{k(P)} lb" for P in GEN) + " |",
      "|---|" + "---|" * (len(DEMANDS) + 1 + len(GEN))]
for s, a, b in zip(S, need.itertuples(), gen.itertuples()):
    L.append(f"| {s.name} | " + " | ".join(f"{v:.0f} ({v * 25.4:.0f})" for v in list(a)[2:]) + " | " + " | ".join(f"{v:.0f} ({v * 25.4:.0f})" for v in list(b)[2:]) + " |")
L += ["", "A board laid flat spreads load only so far past the piece above it (`osj/house.py`), so a bigger pad needs more layers, not just longer boards; "
      "the site kit's pads are built that way ([`site_kit.md`](site_kit.md)).", "",
      "## Jack pads, crib bases and shore feet", "",
      "Load the ground allows under each, in lb (k = 1,000 lb = 4.45 kN). The tool's own rating is in the second column where it has one; the usable load is the lower of the two. "
      f"Compared with the braced demand, {lbf(DEMANDS['braced'])}, or with the tool's own rating where that is lower.", "",
      "| item | own rating | " + " | ".join(s.name for s in S) + " |", "|---|---|" + "---|" * len(S)]
for r in gr.itertuples():
    nd = DEMANDS["braced"] if r.own_lb != r.own_lb else min(r.own_lb, DEMANDS["braced"])        # a shore is compared with its own rating where that is lower
    L.append(f"| {r.item} | {'' if r.own_lb != r.own_lb else k(r.own_lb)} | " + " | ".join(mark(getattr(r, s.key), nd) for s in S) + " |")
L += ["", "The shore's rating is its strongest length (`docs/tools/shores.md`); shorter shores are rated higher than the ground under pad A allows on every soil.", "",
      "## Toe-jack carriage", "",
      "The carriage's resultant sits under the toe, in front of the base plate's center, so the pad bears on a shortened length (Meyerhof's effective area, length less twice the offset). "
      "Three pads: the light pad of two 2x8 the use steps name for firm ground, and the site kit's pads B and C laid with their top boards along the base plate. "
      "Usable = the lower of the carriage's rating and the ground. The last three columns name the lightest pad that reaches each McIlhenny demand.", "",
      "| build | soil | carriage rating | ground, 2x8 pad | ground, pad B | ground, pad C | usable on the light pad | usable on the best pad | lift | turn | braced |",
      "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in tr.itertuples():
    nd = TOE_DEMAND[r.build]
    L.append(f"| {r.build} | {r.soil} | {k(r.rating_lb)} | {k(r.ground_2x8_pad_lb)} | {k(r.ground_pad_B_lb)} | {k(r.ground_pad_C_lb)} | {mark(r.usable_light_lb, nd)} | {mark(r.usable_best_lb, nd)} | "
             f"{r.pad_for_lift} | {r.pad_for_turn} | {r.pad_for_braced} |")
wt = tr[tr.soil_key == "hou_worst"]
firm = tr[tr.q_psf >= cl.q_psf]
L += ["", ("On code clay and firmer the carriage's own rating governs once it stands on pad C. " if (firm.ground_pad_C_lb >= firm.rating_lb).all() else "")
      + f"On the worst Houston clay the ground or the carriage governs: "
      f"{', '.join(f'{r.build} {lbf(r.usable_best_lb)}' for r in wt.itertuples())} on pad C. "
      "There, a carriage leading a lift needs a pad larger than the kit's, or the lift is shared by more jacks so each carries less.", "",
      "## Raker soles", "",
      "A raker pushes the wall sideways and presses its sole into the ground with the same force times the tangent of its angle. The sole (a 4x4 laid flat) spreads that "
      "along its grain. Horizontal push (lb) the ground allows under the sole, against the raker's own limit (`docs/tools/rakers.md`).", "",
      "| height | angle | raker's own limit | set by | " + " | ".join(s.name for s in S) + " |", "|---|---|---|---|" + "---|" * len(S)]
for r in rk_t.itertuples():
    L.append(f"| {r.height_ft:g} ft | {r.angle_deg:g} deg | {k(r.holds_lb)} | {r.governs} | " + " | ".join(mark(getattr(r, s.key), r.holds_lb) for s in S) + " |")
L += ["", "Bold: the ground holds less than the raker. A second 4x4 sole beside the first, or a 2x12 under it, doubles or triples the bearing.", "",
      "## Piers on soft ground", "",
      f"- **Elastic give of the clay does not move the load much.** A pier taken out and replaced by a screw jack on pad C, its neighbors on pad A or B, "
      f"the beam a 4x6 on piers at 8 ft carrying {lbf(DEMANDS['lift'])} a pier: on every clay the neighbors settle {nb.settle_in.min():.4f} to {nb.settle_in.max():.4f} in "
      f"as the pier's load reaches them, and the jack takes {lbf(nb.jack_holding_lb.min())} to {lbf(nb.jack_holding_lb.max())} while holding. Turning it up 1/4 in "
      f"takes it to {lbf(nb.jack_lifted_lb.min())} to {lbf(nb.jack_lifted_lb.max())}, under the {lbf(DEMANDS['turn'])} the leading jack is sized for "
      f"(a short-term, elastic figure: the clay as a spring, E = {se.EU_SU:g} x its strength, `osj/settle.py`, table `soil_neighbors.csv`).",
      f"- **A neighbor can sink under a lift when its pad is too small.** Lifting one pier unloads it onto its neighbors. On soft clay a neighbor's pad that holds its service load of {lbf(SERVICE)} "
      f"needs to be {sl.square_side_in(SERVICE, hw.q_psf):.0f} in square on the worst Houston clay ({sl.square_side_in(SERVICE, cl.q_psf):.0f} in at the code value for clay). "
      "Look at the neighbors' pads before lifting. Where they are smaller than that, plan the lift on the braced demand (both neighbors unloaded) from the start, "
      "and put a jack or a crib under each neighbor before lifting.",
      f"- **A new pier needs a pad sized for the soil, not for the code.** {lbf(SERVICE)} needs {sl.square_side_in(SERVICE, hw.q_psf):.0f} in square on the worst Houston clay "
      f"and {sl.square_side_in(SERVICE, sl.by_key()['hou_bayou'].q_psf):.0f} in near a bayou or gully. Pad C of the kit is 36 x 22-1/2 in.",
      f"- **The clay moves with water, whatever the load.** Near UH the measured potential vertical rise of the top 10 ft (3.0 m) is {pvr.low:g} to {pvr.high:g} in "
      f"[{pvr.tag}], and trees have pulled the ground down {setl.low:g} to {setl.high:g} in under shallow foundations in Houston [{setl.tag}]. "
      "A level set today will not be level next season: re-check after a wet spell and after a dry one, and leave screw jacks with stroke to spare.",
      "- **Water at a pad undoes it.** Keep roof water away from every pad and pier; some of the clay near UH is dispersive and washes out ([`geotech.md`](geotech.md)).", "",
      "## Pads on clay: solid model", "",
      ("Case f22 (`analysis/03_solid_fea.py`) puts each kit pad under a jack's base plate on a block of clay (undrained: elastic, then plastic at the clay's "
       "shear strength), layers and ground in contact so they can part, and loads it until the plate has settled 10 % of the pad's width. "
       "The model's allowable is that load over 3; the kit's figure is the soil case's pressure on the kit's footprint. A ratio above 1 means the boards spread "
       "the load farther on this clay than the kit assumes.") if len(p22) else
      "Case f22 (`analysis/03_solid_fea.py`): each kit pad on clay, loaded to failure of the ground. Not run yet; until it is, the figures above use the kit's footprint.", ""]
if len(p22):
    fine = p22[(p22.eu_su == se.EU_SU) & p22.finished.astype(bool)]
    fine = fine[fine.mesh_h_in == fine.groupby(["pad", "soil"]).mesh_h_in.transform("min")]
    L += ["At the finest finished mesh of each pad and soil the ratio is " + "; ".join(f"pad {pk_} {d_.ratio_model_kit.min():.2f} to {d_.ratio_model_kit.max():.2f}" for pk_, d_ in fine.groupby("pad"))
          + " on every soil: the clay's strength enters the model and the kit's figure alike, so the ratio belongs to the pad. The kit figures are kept; they are on the safe side on every soil. "
          "The ratio falls as the mesh is refined (table), so the finest mesh is the one to read.", ""]
    br = p22[(p22.eu_su != se.EU_SU)]
    if len(br):
        base = p22[p22.eu_su == se.EU_SU].set_index(["pad", "soil", "mesh_h_in"])
        txt = []
        for r in br.sort_values(["pad", "eu_su"]).itertuples():
            b0 = base.loc[(r.pad, r.soil, r.mesh_h_in)]
            txt.append(f"pad {r.pad}, {r.soil}, E = {r.eu_su:g} x strength: ultimate {r.ult_lb / b0.ult_lb:.2f} and settlement at the kit figure {r.settle_at_kit_in / b0.settle_at_kit_in:.2f} times the {se.EU_SU:g} run")
        L += [f"The clay's stiffness is taken as {se.EU_SU:g} times its undrained strength, the stiff end of the 100 to 300 that [EU-SU] gives for clays as plastic as Houston's. Runs beside it: "
              + "; ".join(txt) + ". The stiffness sets how far a pad sinks, not what it holds: read the settlements below as the low end; at 150 x strength they are about 1.6 times larger.", ""]
    L += ["| pad | soil | E / strength | mesh, in | nodes | ultimate, lb | how | model allowable | kit figure | ratio | settlement at the kit figure, in |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in p22.sort_values(["pad", "soil", "eu_su", "mesh_h_in"]).itertuples():
        ult = f"{r.ult_lb:,.0f}" + ("" if bool(r.finished) else " or more (stopped at the time limit)")
        L.append(f"| {r.pad} | {r.soil} | {r.eu_su:g} | {r.mesh_h_in:g} | {r.nodes:,} | {ult} | {r.ult_by} | {r.model_allow_lb:,.0f} | {r.kit_allow_lb:,.0f} | {r.ratio_model_kit:.2f} | {r.settle_at_kit_in:.3f} |")
    L += ["", "Method: solid FE, CalculiX, quadratic tetrahedra, meshes as listed; compared with the kit's hand figure (the soil case's pressure on the kit's footprint) by the ratio column.", ""]
L += ["## Method and limits", "",
      "- Hand checks. Pressure taken uniform over the bearing area; an off-center load over the area less twice its offset. A board spreads load along its grain as far as "
      "`osj/house.py` allows at the code clay value (more on softer soil, so the figures here are on the low side) and across its full width.",
      "- The Houston values are short-term (undrained) with a factor of safety of 3; they are screening values from borings 1 to 3 mi away, not a test at the house.",
      "- Not covered: frost depth (none in Houston; elsewhere a pad on frozen ground can lose its bearing at the thaw), slopes, and the long-term creep of a temporary pad left in place.", ""]
(DOC / "soil.md").write_text("\n".join(L))
print("wrote docs/soil.md")
