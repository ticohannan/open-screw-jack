# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 19 - Pads, packers and cribs: sizes, cut lists and checks
# Run from the repo root:  `python analysis/19_site_kit.py`
# Writes `docs/site_kit.md`, `results/tables/kit_*.csv` and `results/figs/KIT_pieces.png`.
#
# The sizes live in `osj/kit.py`; every page that mentions a pad, a packer or a crib points here.

# %%
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from osj import kit, house, designs as dz
from osj.kit import inch, lbf, psf, psi
TAB, DOC, FIG = ROOT / "results/tables", ROOT / "docs", ROOT / "results/figs"
X1, X2 = dz.BY_KEY["X1"], dz.BY_KEY["X2"]
SOIL = house.SOIL_PSF

# %% [markdown]
# ## Pads

# %%
rows = []
for j in (X1, X2):
    for p in kit.PADS.values():
        a, b = p.footprint(j.base[0]); h = dz.pad_hole_d(j)
        for P in (kit.DEMAND_WORK, kit.DEMAND_BRACED):
            q = p.soil_psf(P, j.base[0], h)
            rows.append(dict(jack=j.key, pad=p.key, thickness_in=p.t, bearing_in=f"{a:.1f} x {b:.1f}", load_lb=P, soil_psf=round(q), limit_psf=SOIL, ok=q <= SOIL))
pads = pd.DataFrame(rows); pads.to_csv(TAB / "kit_pads.csv", index=False)

# %% [markdown]
# ## Cribs

# %%
rows = []
for c in kit.CRIBS.values():
    rows.append(dict(crib=c.key, piece=f"{c.piece} x {c.length:g} in", per_layer=c.per_layer, contacts=c.contacts, capacity_lb=round(c.capacity, -1),
                     max_height_in=c.max_height, layers_to_max=int((c.max_height - c.base.t) // c.layer_t),
                     base_soil_psf_work=round(c.base_soil_psf(kit.DEMAND_WORK)), base_soil_psf_braced=round(c.base_soil_psf(kit.DEMAND_BRACED))))
cribs = pd.DataFrame(rows); cribs.to_csv(TAB / "kit_cribs.csv", index=False)
print(pads.to_string(index=False)); print(cribs.to_string(index=False))

# %% [markdown]
# ## Figure: plan views

# %%
fig, ax = plt.subplots(1, 5, figsize=(16, 4.2))
def board(a, x, y, w, h, c="#d9b38c", z=1):
    a.add_patch(Rectangle((x, y), w, h, fc=c, ec="k", lw=0.8, zorder=z))
def frame(a, title, lim=16):
    a.set_xlim(-lim, lim); a.set_ylim(-lim, lim); a.set_aspect("equal"); a.set_title(title, fontsize=9)
    a.set_xlabel("in, across the beam"); a.tick_params(labelsize=7)
hx = dz.pad_hole_d(X1)
A, B = kit.PAD_A, kit.PAD_B
board(ax[0], -12, -5.625, 24, 11.25); ax[0].add_patch(Circle((0, 0), hx / 2, fc="w", ec="k", zorder=3))
ax[0].add_patch(Rectangle((-2, -2), 4, 4, fill=False, ec="b", lw=1, zorder=4)); frame(ax[0], f"Pad A: one 2x12 x {A.layers[0].length:g} in\nhole {hx:g} in, X1 base plate in blue")
for k in (0, 1):
    board(ax[1], -11.25 + 11.25 * k, -13.5, 11.25, 27, c="#c49a6c")
board(ax[1], -12, -5.625, 24, 11.25, z=2); ax[1].add_patch(Circle((0, 0), hx / 2, fc="w", ec="k", zorder=3))
frame(ax[1], f"Pad B: pad A on two 2x12 x {B.layers[1].length:g} in\n(lower boards run along the beam)")
c = kit.CRIB_SHORT; L = c.length; e = kit.CRIB_OVERHANG
for k in (0, 1):
    board(ax[2], -11.25 + 11.25 * k, -L / 2, 11.25, L, c="#c49a6c")
for y in (-L / 2 + e, L / 2 - e - 3.5):
    board(ax[2], -L / 2, y, L, 3.5, z=2)
for x in (-L / 2 + e, L / 2 - e - 3.5):
    board(ax[2], x, -L / 2, 3.5, L, c="#e8cfa8", z=3)
frame(ax[2], f"Short crib: 4x4 x {L:g} in, two per layer, crossed,\n{e:g} in past each crossing, on two 2x12 x {c.base.length:g} in")
board(ax[3], -2.75, -4, 5.5, 8); ax[3].add_patch(Rectangle((-2, -3), 4, 6, fill=False, ec="b", lw=1, zorder=4))
frame(ax[3], f"Packer: 2x6 x {kit.PACKER.length:g} in flat on the head plate\n(X1 head plate 4 x 6 in in blue)", lim=8)
C = kit.PAD_C; lc = C.layers[2].length
for k in (0, 1):
    board(ax[4], -lc / 2, -11.25 + 11.25 * k, lc, 11.25, c="#a8794f")                  # bottom boards across the beam
for k in (0, 1):
    board(ax[4], -11.25 + 11.25 * k, -13.5, 11.25, 27, c="#c49a6c", z=2)              # pad B's lower boards
board(ax[4], -12, -5.625, 24, 11.25, z=3); ax[4].add_patch(Circle((0, 0), hx / 2, fc="w", ec="k", zorder=4))
frame(ax[4], f"Pad C (soft clay): pad B on two 2x12 x {lc:g} in\n(bottom boards across the beam)", lim=19)
fig.tight_layout(); fig.savefig(FIG / "KIT_pieces.png", dpi=130); plt.close(fig)

# %% [markdown]
# ## Page

# %%
def padrow(j, p):
    a, b = p.footprint(j.base[0]); h = dz.pad_hole_d(j)
    q1, q2 = p.soil_psf(kit.DEMAND_WORK, j.base[0], h), p.soil_psf(kit.DEMAND_BRACED, j.base[0], h)
    return f"| {j.key} | {p.key} | {inch(p.t)} | {a:.1f} x {b:.1f} in ({a * 25.4:.0f} x {b * 25.4:.0f} mm) | {psf(q1)} {'ok' if q1 <= SOIL else '**over**'} | {psf(q2)} {'ok' if q2 <= SOIL else '**over**'} |"

t4, w4 = kit.ACTUAL["4x4"]; t12, w12 = kit.ACTUAL["2x12"]; t6, w6 = kit.ACTUAL["2x6"]
cs, cl = kit.CRIB_SHORT, kit.CRIB_LONG
L = ["# Pads, packers and cribs", "",
     "The wood that goes with a jack on site, with one size for each piece and the check behind it. Other pages refer to these pieces by name. "
     "Sizes are defined in `osj/kit.py`; this page is written by `analysis/19_site_kit.py`.", "",
     "![pieces](../results/figs/KIT_pieces.png)", "",
     "## Lumber", "",
     "Ground-contact pressure-treated Southern Yellow Pine, No.2 or better, as sold over the counter at Home Depot and lumber yards in Houston [HD-PT]. "
     "Read the end tag: it must say Ground Contact. Use hot-dip galvanized or coated deck screws in it.", "",
     "| nominal | actual |", "|---|---|"] + \
    [f"| {n} | {inch(t)} x {inch(w, 0)} |" for n, (t, w) in kit.ACTUAL.items()] + \
    ["", f"Treated lumber is sold wet. Bearing across the grain is therefore taken at {psi(kit.FC_PERP_WET)}: the Southern Pine No.2 value "
     f"({psi(kit.WOOD[kit.GRADE]['Fc_perp'])}) times the wet-service factor {kit.CM_WET['Fc_perp']:g} [SP-DV].", "",
     "## Loads used here", "",
     f"The worked example is one pier of the McIlhenny house (`docs/mcilhenny.md`): {lbf(kit.DEMAND_WORK)} on the jack, and twice that, {lbf(kit.DEMAND_BRACED)}, "
     f"as the braced demand (`docs/low_clearance.md`). Soil: {psf(SOIL)} presumptive bearing for clay [IRC-SOIL], a value for permanent footings. "
     "For another load, scale the soil pressures in proportion.", "",
     "## Pads under X1 and X2", "",
     "| piece | cut | notes |", "|---|---|---|",
     f"| Pad A | one 2x12, {inch(A.layers[0].length)} long | grain across the beam; hole in the middle: {inch(dz.pad_hole_d(X1))} for X1, {inch(dz.pad_hole_d(X2))} for X2 (hole saw) |",
     f"| Pad B | pad A, plus two 2x12 {inch(B.layers[1].length)} long | the two lower boards lie side by side, grain along the beam, the joint under the middle of pad A; "
     f"cut a half-round {inch(dz.pad_hole_d(X1))} notch (X2: {inch(dz.pad_hole_d(X2))}) in each board's edge at mid-length so the hole goes through; "
     "fasten pad A to them with eight 2-1/2 in deck screws, clear of the hole |",
     f"| Pad C | pad B, plus two 2x12 {inch(kit.PAD_C.layers[2].length)} long under it | for soft clay: the bottom boards lie side by side across the beam, under pad B's boards; "
     f"cut the same notches; screw pad B's boards to them with eight 2-1/2 in deck screws. {inch(kit.PAD_C.t)} thick: bed the lower layers into the ground where the gap is small |", "",
     f"The hole in the ground under the pad is {dz.ground_hole_d(X1):g} in ({dz.ground_hole_d(X1) * 25.4:.0f} mm) across for X1 and {dz.ground_hole_d(X2):g} in "
     f"({dz.ground_hole_d(X2) * 25.4:.0f} mm) for X2, 5 in (127 mm) deep below the top of the ground under pad A; see `docs/coring_press.md`.", "",
     "| jack | pad | thickness | bearing on the soil | soil pressure, working load | soil pressure, braced demand |", "|---|---|---|---|---|---|"] + \
    [padrow(j, p) for j in (X1, X2) for p in kit.PADS.values()] + \
    ["", f"Each board spreads load along its grain only as far as it can before it bends or shears: {house.pad_overhang_limit(t12):.1f} in "
     f"({house.pad_overhang_limit(t12) * 25.4:.0f} mm) past the piece above for a 2x laid flat (`osj/house.py`); across its grain it is counted over its full width.", "",
     f"- **Pad B is the standard pad.** It keeps the soil at or under {psf(SOIL)} at the braced demand. It is {inch(B.t)} thick.",
     f"- **Pad C is for soft clay.** It holds the braced demand at {psf(max(kit.PAD_C.soil_psf(kit.DEMAND_BRACED, j.base[0], dz.pad_hole_d(j)) for j in (X1, X2)))}. "
     "What each pad and crib carries on weaker ground, Houston's clay among it, is on [`soil.md`](soil.md).",
     f"- **Pad A is for the lowest beams.** It is {inch(A.t)} thick and is over the presumptive soil value even at the working load, so it beds into the ground: "
     "expect to lose part of the first stroke, re-shim, and do not leave a pier on it.",
     f"- **Under a 5 in (127 mm) gap:** X1 stands {inch(X1.collapsed)} on its pad. Pad A and X1 take {inch(A.t + X1.collapsed)} and leave {inch(5 - A.t - X1.collapsed)} for the packer. "
     f"Pad B and X1 take {inch(B.t + X1.collapsed)}: scrape a flat recess {inch(B.layers[1].width, 0)} x {inch(B.layers[1].length)} and {inch(t12)} deep for the two lower boards, "
     "so that pad A sits at ground level, or use pad B only where the gap is 5-1/4 in (133 mm) or more.", "",
     "## Packer", "",
     f"One 2x6, {inch(kit.PACKER.length)} long, laid flat between the head plate and the beam, its length along the beam so that it covers the whole head plate. It makes up {inch(t6)} of height. "
     f"For less, use {inch(kit.SHIM, 1)} plywood shims the size of the head plate, no more than {kit.MAX_LOOSE_SHIMS} loose "
     f"({inch(kit.SHIM * kit.MAX_LOOSE_SHIMS, 0)}); beyond that change to a 2x. The shim limit is this project's rule, not a code value.", "",
     "## Cribs", "",
     "A crib stands beside the jack and is built up as the beam rises, so that the beam can be let down onto it. Pieces are short so they can be placed by hand under a low beam.", "",
     "| piece | cut | notes |", "|---|---|---|",
     f"| Crib base | two 2x12, {inch(cs.base.length)} long | side by side on leveled ground, {inch(cs.base.width, 0)} x {inch(cs.base.length)} |",
     f"| Short crib piece | 4x4, {inch(cs.length)} long | five from one 8 ft 4x4; two per layer |",
     f"| Long crib piece | 4x4, {inch(cl.length)} long | four from one 8 ft 4x4; two per layer; base boards {inch(cl.base.length)} long |", "",
     f"Build: first layer of two pieces across the base boards' grain, each {inch(kit.CRIB_OVERHANG)} from the base's ends; every layer above at right angles to the one below, "
     f"each piece running {inch(kit.CRIB_OVERHANG)} past the pieces it crosses [CRIB]. Top it with 2x6 flats and plywood shims to follow the beam, never more than 1/2 in (13 mm) behind it.", "",
     "| crib | capacity | tallest | 4x4 layers to that | soil under the base, working load | soil, braced demand |", "|---|---|---|---|---|---|"] + \
    [f"| {c.name} | {lbf(round(c.capacity, -1))} | {inch(c.max_height)} | {int((c.max_height - c.base.t) // c.layer_t)} | "
     f"{psf(c.base_soil_psf(kit.DEMAND_WORK))} | {psf(c.base_soil_psf(kit.DEMAND_BRACED))} |" for c in kit.CRIBS.values()] + \
    ["", f"- **Capacity** is bearing across the grain where the pieces cross: {cs.contacts} crossings of {cs.contact_area:.2f} sq in at {psi(kit.FC_PERP_WET)}. "
     "Rescue-shoring practice counts 6,000 lb per 4x4 crossing [CRIB]; the wet-wood value used here is lower.",
     f"- **Height** is limited to {kit.CRIB_HEIGHT_RATIO:g} times the usable width (the piece length less the two {inch(kit.CRIB_OVERHANG)} overhangs) [CRIB].",
     f"- **A crib carries the pier's working load, not the braced demand:** the beam rests on it with nobody lifting. The short crib's base keeps the soil under {psf(SOIL)} at {lbf(kit.DEMAND_WORK)}.",
     f"- **Under a 5 in (127 mm) gap** the crib is the base and one layer: {inch(cs.height(1))}. Add a layer for every {inch(cs.layer_t)} of lift.", "",
     "## Holding the head: what \"braced\" means on these pages", "",
     "A braced value applies when the top of the jack cannot move sideways: the head plate is lagged to the beam with the lag screws listed on the design's sheet "
     "(`docs/design_sheets/`), and the floor above is still tied to the rest of the house. A jack that is only standing under a beam uses the free-standing value. "
     "Lag screws hold the jack to the house; they do not hold the house (`docs/mcilhenny.md`).", "",
     "## Sources", "",
     "[HD-PT] lumber sizes and treatment; [SP-DV] Southern Pine design values and wet-service factor; [IRC-SOIL] presumptive soil bearing (IRC Table R401.4.1); "
     "[CRIB] crib capacity per crossing, overhang and height rule. Full entries in `docs/bibliography.md`.", ""]
(DOC / "site_kit.md").write_text("\n".join(L))
print("wrote docs/site_kit.md")
