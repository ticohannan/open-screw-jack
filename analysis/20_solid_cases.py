# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 20 - Solid-model results as they stand
# Run from the repo root:  `python analysis/20_solid_cases.py`   (after 03; reads its tables, runs no solver)
# Writes `docs/solid_cases.md`: one section per solid case added after the first release, each with the finest
# finished mesh and the mesh series beside it. The method for each case is in `docs/methods.md`, section 5.

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import designs as dz
TAB, DOC = ROOT / "results/tables", ROOT / "docs"
KN, MM, MPA = 4.448222e-3, 25.4, 6.894757e-3
def lb(x): return f"{x:,.0f} lb ({x * KN:.1f} kN)"
def per_kip(psi): return f"{psi * MPA:.1f} MPa ({psi / 1000:.2f} ksi) per kip"
def series(v, f=lambda x: f"{x:,.0f}"): return " / ".join(f(x) for x in v)
def rd(n):
    p = TAB / n
    return pd.read_csv(p) if p.exists() else pd.DataFrame()
summ = rd("summary_layer1.csv").set_index("variant")
L = ["# Solid-model results as they stand", "",
     "Written by `analysis/20_solid_cases.py` from the tables in `results/tables/`. Each figure is from the finest finished mesh; the series beside it runs coarse to fine. "
     "What each case models is in [`docs/methods.md`](methods.md), section 5. **Ratings are first yield; collapse loads are shown only as margin.** "
     "Loads are in lb with kN in parentheses; stresses are per 1,000 lb of load.", ""]

# ---- head plates (f12)
hp = rd("fea_head_plate.csv")
if len(hp):
    L += ["## Head plate in bending (case f12)", "",
          "| design | head plate | support | first yield, finest mesh | over the meshes run, lb | plate elements through the thickness | allowable now |", "|---|---|---|---|---|---|---|"]
    for (v, hd, sp), g in hp.groupby(["variant", "head", "support"], sort=False):
        g = g.sort_values("plate_h_in", ascending=False); t = float(hd.split(" x ")[-1])
        own = hd.endswith(f" x {dz.BY_KEY[v].top[2]:g}")
        L.append(f"| {v} | {hd} in{'' if own else ' (not the design)'} | {sp} | {lb(g.first_yield_lb.iloc[-1])} | {series(g.first_yield_lb)} | {series(t / g.plate_h_in, lambda x: f'{x:.1f}')} | "
                 f"{lb(summ.allow_lb[v]) if v in summ.index else ''} |")
    L += ["", "Welded heads sit on the screw end; the loose heads of X1 and X2 sit on their wrench nut, and the row that sets their check is \"one edge of the nut\" (a beam out of square). "
          "Rows marked \"screw end at root diameter\" for X1 and X2, and rows marked \"not the design\", are kept for comparison only.", ""]

# ---- cap plate (f2d, f10, f2e)
seat, con, col = rd("fea_cap_plate_seat.csv"), rd("fea_cap_plate_contact.csv"), rd("fea_cap_collapse_seat.csv")
L += ["## C1 cap plate under the nut (cases f2d, f10, f2e)", "", "| model | stress under the plate, 3 mm keep-out | first local yield | meshes |", "|---|---|---|---|"]
if len(seat):
    s = seat.sort_values("plate_h_in").iloc[0]
    L.append(f"| load on a thin seat the nut's size (f2d), lower bound | {per_kip(s.under_max_keepout_psi)} | {lb(36e3 / s.under_max_keepout_psi * 1000)} | plate mesh {series(sorted(seat.plate_h_in, reverse=True), str)} in |")
if len(con):
    c = con.sort_values("plate_h_in", ascending=False)
    L.append(f"| nut as a separate body in contact (f10) | {per_kip(c.under_max_keepout_psi_per_kip.iloc[-1])} | {lb(c.first_yield_lb.iloc[-1])} | {series(c.first_yield_lb)} lb at {series(c.plate_h_in, str)} in |")
if len(col):
    L += ["", "| design | seat | plastic collapse (margin only) | largest load run | meshes |", "|---|---|---|---|---|"]
    for (v, ld), g in col.groupby(["variant", "load"], sort=False):
        g = g.sort_values("plate_h_in", ascending=False); f = g.fe_collapse_lb.iloc[-1]
        L.append(f"| {v} | {ld} | {lb(f) if pd.notna(f) else 'none up to the largest load run'} | {lb(g.fe_max_load_run_lb.iloc[-1])} | {series(g.plate_h_in, str)} in |")
L.append("")

# ---- X base plates (f6c, f6e)
ko, bc = rd("fea_recess_base_keepout.csv"), rd("fea_recess_base_collapse.csv")
if len(ko):
    L += ["## X1 and X2 base plates around the recessed nut (cases f6c, f6e)", "", "| design | stress on the top face, 3 mm keep-out | first yield | plastic collapse (margin only) | collapse over the meshes, lb |", "|---|---|---|---|---|"]
    for v, g in ko.groupby("variant", sort=False):
        g = g.sort_values("mesh_factor"); b = bc[bc.variant == v].sort_values("mesh_factor") if len(bc) else bc
        L.append(f"| {v} | {per_kip(g.top_max_keepout_psi.iloc[-1])} | {lb(36e3 / g.top_max_keepout_psi.iloc[-1] * 1000)} | {lb(b.collapse_lb.iloc[-1]) if len(b) else ''} | {series(b.collapse_lb) if len(b) else ''} |")
    L += ["", "The rating of each X jack is the design check's first yield (`docs/low_clearance.md`), not the collapse load.", ""]

# ---- buckling
wb, ts = rd("fea_whole_jack_buckling.csv"), rd("fea_ts_buckling.csv")
L += ["## Whole-jack elastic buckling, every joint bonded (cases f5, f5t)", "", "| design | height | solid model | stepped beam | ratio |", "|---|---|---|---|---|"]
for _, r in wb.iterrows():
    L.append(f"| {r.variant} | {r.height_in:g} in ({r.height_in * MM:.0f} mm) | {lb(r.solid_fe_pcr_kip * 1000)} | {lb(r.beam_fe_pcr_kip * 1000)} | {r.ratio:.2f} |")
for _, r in (ts.sort_values("mesh_h_in").drop_duplicates(["variant", "height_in"]) if len(ts) else ts).iterrows():
    L.append(f"| {r.variant} | {r.height_in:g} in ({r.height_in * MM:.0f} mm) | {lb(r.solid_fe_pcr_lb)} | {lb(r.beam_fe_pcr_lb)} | {r.solid_fe_pcr_lb / r.beam_fe_pcr_lb:.2f} |")
L += ["", "Elastic buckling of a bonded model is an upper bound; the ratings use the column formulas of Layer 1.", ""]

# ---- TS pin joint
tp = rd("fea_ts_pin.csv")
if len(tp):
    tp = tp.sort_values("mesh_h_in", ascending=False); r = tp.iloc[-1]
    L += ["## Pin joint of the telescoping jack TS (case f13)", "",
          "| pin double shear, allowable (the check) | pin double shear, nominal | load where the joint's drop is 3 times the elastic line (margin only) | over the meshes, lb | elastic drop |", "|---|---|---|---|---|",
          f"| {lb(r.pin_shear_allow_lb)} | {lb(r.pin_shear_nominal_lb)} | {lb(r.collapse_lb)} | {series(tp.collapse_lb)} at mesh {series(tp.mesh_h_in, str)} in | "
          f"{r.drop_per_kip_in * 1000:.2f} thousandths of an inch per kip ({r.drop_per_kip_in * MM * 1000:.0f} micrometers) |", "",
          f"TS is rated by its inner pipe as a column ({lb(dz.governing(dz.evaluate(dz.BY_KEY['TS'], dz.design_site(dz.BY_KEY['TS'])))['allowable'])}), far below the pin joint. The joint softens by local yielding at the holes and bending of the pin before the pin shears.", ""]

# ---- rocking
rk = pd.concat([rd("fea_rocking.csv"), rd("fea_rocking_elastic.csv"), rd("fea_rocking_small.csv")], ignore_index=True)
if len(rk):
    rk = rk[(rk.mesh_h_in == rk.mesh_h_in.min())]
    L += ["## Rocking under a sideways push (case f11)", "", "| design | load | wood | run | tips at, solid model | tips at, formula | reached without tipping |", "|---|---|---|---|---|---|---|"]
    names = {"base": "steel yields", "el": "steel kept elastic", "inc4": "steel yields, steps a quarter the size"}
    for _, r in rk.sort_values(["variant", "load_lb", "wood", "run"]).iterrows():
        tip = f"{r.fe_tip_offset_in:.2f} in ({r.fe_tip_offset_in * MM:.0f} mm), {r.fe_tip_lean_deg:.1f} deg" if pd.notna(r.fe_tip_offset_in) else "not reached"
        L.append(f"| {r.variant} | {lb(r.load_lb)} | {r.wood} | {names.get(r.run, r.run)} | {tip} | {r.formula_tip_offset_in:.2f} in ({r.formula_tip_offset_in * MM:.0f} mm), {r.formula_tip_lean_deg:.1f} deg | "
                 f"{'' if pd.notna(r.fe_tip_offset_in) else (f'{r.fe_last_offset_in:.2f} in' if r.steps_read else 'no sideways step converged')} |")
    L += ["", "Where the solid model tips, it tips later than the formula. The free-standing ratings use the formula.", ""]

# ---- shoring-tool plates (f14)
tpl = rd("fea_tool_plates.csv")
if len(tpl):
    L += ["## Loose plates of the shoring tools (case f14)", "",
          "| plate | first yield, finest mesh | over the meshes run, lb | plate elements through the thickness | strip formula |", "|---|---|---|---|---|"]
    nm = {"rocker": "rocker top plate on a 1 in (25.4 mm) bar", "toe": "toe plate, load 1-1/2 in (38 mm) from the heel"}
    for (c, pl_), g in tpl.groupby(["case", "plate"], sort=False):
        g = g.sort_values("plate_h_in", ascending=False); tt = eval(pl_.split("x")[-1 if c == "rocker" else 0])
        L.append(f"| {nm[c]}, {pl_.replace('x', ' x ')} in | {lb(g.first_yield_lb.iloc[-1])} | {series(g.first_yield_lb)} | {series(tt / g.plate_h_in, lambda x: f'{x:.1f}')} | {lb(g.strip_first_yield_lb.iloc[-1])} |")
    L += ["", "These plates are not part of a jack; they are checked ahead of the shoring tools they belong to. The toe plate's largest stress is at the edge of the heel and still moves with the mesh.", ""]

# ---- rocker pin in its seat (f16) and a welded head under a sloped beam (f11 slope)
ps = rd("fea_pin_seat.csv")
ps = ps[ps.joint_psi_at_first_yield.notna()] if "joint_psi_at_first_yield" in ps else ps.iloc[0:0]      # rows read with the joint left out
if len(ps):
    L += ["## The rocker's pin in a half pipe (case f16)", "",
          "| seat | first yield, finest mesh | over the meshes run, lb | contact pressure there | depth of the largest stress | stress at the edge of the joint then | Hertz first yield |", "|---|---|---|---|---|---|---|"]
    for idp, g in ps.groupby("pipe_id_in", sort=False):
        g = g.sort_values("mesh_h_in", ascending=False); r = g.iloc[-1]
        L.append(f"| 1 in (25.4 mm) bar in a half pipe of {idp:g} in ({idp * MM:.1f} mm) inside diameter | {lb(r.first_yield_lb)} | {series(g.first_yield_lb)} | "
                 f"{r.contact_psi_at_first_yield / 1000:.1f} ksi ({r.contact_psi_at_first_yield * 0.00689476:.0f} MPa) | {r.depth_of_max_in:.3f} in ({r.depth_of_max_in * MM:.2f} mm) | "
                 f"{r.joint_psi_at_first_yield / 1000:.1f} ksi ({r.joint_psi_at_first_yield * 0.00689476:.0f} MPa) | {lb(r.hertz_first_yield_lb)} |")
    L += ["", "Loads are for a pin 3-1/2 in (89 mm) long. The depth is below the inside surface of the pipe. The edge of the joint between the half pipe and its plate is a sharp notch in the model; in the jack the flare-bevel welds fill it, so it is left out of the first-yield reading and its stress is listed beside it.", ""]
sl = rd("fea_slope.csv")
if len(sl):
    L += ["## A welded head under a beam sloped along its length (case f11 with a slope)", "",
          "| jack | load | screw stress with the beam level | at 0.25 deg | at 0.5 deg | at 1 deg | slope where the screw first yields | mesh |", "|---|---|---|---|---|---|---|---|"]
    ks = lambda v: f"{v / 1000:.1f} ksi ({v * 0.00689476:.0f} MPa)" if pd.notna(v) else "not run"
    for (v, P), g in sl.groupby(["variant", "load_lb"], sort=False):
        r = g.sort_values("mesh_h_in").iloc[0]
        L.append(f"| {v} | {lb(P)} | {ks(r.screw_psi_level)} | {ks(r.screw_psi_0p25deg)} | {ks(r.screw_psi_0p5deg)} | {ks(r.screw_psi_1deg)} | "
                 f"{(f'{r.slope_at_36ksi_deg:.2f} deg' if pd.notna(r.slope_at_36ksi_deg) else 'not reached')} | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) |")
    L += ["", "A slope of 1/8 in per foot is 0.6 deg. The stack is held upright and the steel is kept elastic, so stresses over 36 ksi (248 MPa) only show how fast the stress climbs.", ""]

# ---- wood crushing (f15)
wb_ = rd("fea_wood_bearing.csv")
if len(wb_):
    L += ["## Wood crushing across the grain (case f15)", "",
          "| case | lumber | hand allowable (area x Fc_perp) | load where the squeeze curve bends | bend / hand allowable | 3-times load (margin only) | steel plate first yields | largest load run | mesh |", "|---|---|---|---|---|---|---|---|---|"]
    opt = lambda v: lb(v) if pd.notna(v) else "not reached"
    for k, g in wb_.groupby("key", sort=False):
        r = g.sort_values("mesh_h_in").iloc[0]
        L.append(f"| {r.case.replace('3-1/2 x 7-1/2 x 3/8 plate', '3-1/2 x 7-1/2 x 3/8 in (89 x 191 x 9.5 mm) plate').replace('6 x 6 x 3/8 plate', '6 x 6 x 3/8 in (152 x 152 x 9.5 mm) plate')} | {r.lumber} | {lb(r.hand_allow_lb)} | {opt(r.get('bend_lb'))} | {r.bend_over_hand if pd.notna(r.get('bend_over_hand')) else ''} | {opt(r.get('limit3_lb'))} | "
                 f"{(opt(r.get('plate_first_yield_lb')) if 'plate' in k else '')} | {lb(r.max_load_run_lb)} | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) |")
    L += ["", f"The hand allowable is the design value; the wood's mean crushing stress is {__import__('osj.data', fromlist=['x']).FC_PERP_MEAN_FACTOR:g} times it, so a bend near that multiple is what the hand check expects. "
          "The wood is taken isotropic at its across-grain values (`docs/methods.md`, section 5); the layer under the jack is a closed layer of loose pieces with a joint under the jack's center (cribs: [`docs/site_kit.md`](site_kit.md)). In the jack-on-a-crib rows the load is on part of the wood's face; an isotropic plastic material carries such a load at about three times its crushing stress, which wood across the grain is not known to do, so those rows do not raise the hand allowable.", ""]

# ---- crib tower (f17) and lapped clamp shore (f18): solid checks of the shoring tools' hand and frame models
ct, ls_ = rd("fea_crib_tower.csv"), rd("fea_lapped_shore.csv")
if len(ct) and "fe_hardest_share" in ct:
    L += ["## A crib of 4x4s out of level with a side load (case f17)", "",
          "| crib | height | hardest crossing, share of the load: solid model | hand check | crossings that lift | allowable by the wet bearing of the hardest crossing: solid / hand | mesh |", "|---|---|---|---|---|---|---|"]
    for (c, n), g in ct.groupby(["crib", "layers"], sort=False):
        r = g.sort_values("mesh_h_in").iloc[0]
        if pd.isna(r.fe_hardest_share):                                     # the run did not finish: say so, no figures
            L.append(f"| {c}, {n} layers | {r.height_in:g} in ({r.height_in * MM:.0f} mm) | not finished | {r.hand_hardest_share:.3f} | - | - / {lb(r.hand_allowable_lb)} | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) |")
            continue
        L.append(f"| {c}, {n} layers | {r.height_in:g} in ({r.height_in * MM:.0f} mm) | {r.fe_hardest_share:.3f} | {r.hand_hardest_share:.3f} | {int(r.fe_crossings_lifted)} of {int(r.fe_crossings)} | "
                 f"{lb(r.fe_allowable_lb)} / {lb(r.hand_allowable_lb)} | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) |")
    L += ["", "The crib stands 2 deg out of level with a side load of 2 % of the load, on a 6 x 6 x 3/8 in (152 x 152 x 9.5 mm) seat; the layers rest on each other through contact at the crossings and can lift. "
          "The hand check (cribs: [`docs/site_kit.md`](site_kit.md)) gives the hardest crossing P/4 x (1 + offset / half the crossing spacing).", ""]
cp_ = rd("fea_crib_push.csv")
if len(cp_) and "peak_side_share" in cp_:
    L += ["Pushed sideways at the seat with the load held (case f17, push mode), the side force as a share of the load:", "",
          "| crib | load | side force / load at the knee: solid model | to slide a layer (friction 0.4*) | to tip about the base's edge | the same with the knee's travel taken off | seat travel at the knee | pushed to | side force / load at the end | run |", "|---|---|---|---|---|---|---|---|---|---|"]
    from osj.tools import cribs as _cb
    _ck = pd.read_csv(TAB / "fea_crib_push_checks.csv") if (TAB / "fea_crib_push_checks.csv").exists() else None
    for r in _cb.push_readings(TAB, cp_, _ck).itertuples():
        kn = pd.notna(r.knee_share)
        L.append(f"| {r.crib}, {r.layers} layers, {r.run} | {lb(r.load_lb)} | {f'{r.knee_share:.3f}' if kn else 'no knee reached'} | {r.hand_slide_share:.2f} | {r.hand_tip_share:.3f} | "
                 f"{f'{r.hand_tip_at_knee_travel:.3f}' if kn else '-'} | {f'{r.knee_travel_in:.2f} in ({r.knee_travel_in * MM:.1f} mm)' if kn else '-'} | "
                 f"{r.travel_end_in:.2f} of {r.push_in:g} in ({r.travel_end_in * MM:.0f} mm) | {r.end_share:.3f} | {r.solver_rung} |")
    cp_ = cp_.iloc[0:0]
    cp_ = cp_.assign(pk_ok=cp_.get("peaked", pd.Series(False, index=cp_.index)).fillna(False).astype(bool)) if "peaked" in cp_ else cp_.assign(pk_ok=cp_.travel_at_peak_in < cp_.travel_end_in)
    for r in cp_.sort_values(["crib", "layers", "pk_ok", "push_in", "mesh_h_in"], ascending=[True, True, False, False, True]).drop_duplicates(["crib", "layers"]).itertuples():   # a run that peaked first, else the longest push
        pk = "not finished" if pd.isna(r.peak_side_share) else (f"{r.peak_side_share:.3f}" if r.pk_ok else f"at least {r.peak_side_share:.3f}")
        tv = "-" if pd.isna(r.peak_side_share) else f"{r.travel_at_peak_in:.2f} in ({r.travel_at_peak_in * MM:.1f} mm)" + ("" if r.pk_ok else " (still rising at the end)")
        L.append(f"| {r.crib}, {r.layers} layers | {lb(r.load_lb)} | {pk} | {r.hand_slide_share:.2f} | {r.hand_tip_share:.3f} | {tv} | {r.solver_rung} |")
    L += ["", f"The knee is the first point of the push curve whose slope is under {_cb.KNEE_STIFFNESS:.0%} of its starting slope: the crib has started to rock or slide. "
          "The low crib holds past its hand tipping figure and gives way near the friction value. The taller cribs rock below the hand tipping figure: the far crossings unload one by one before the crib tips as a block, "
          "and by the knee the load has moved sideways with the seat. Past the knee the force in the model creeps up as the push goes on; that is not counted as resistance "
          "(elastic wood, so piece edges cannot crush; a 5 lb/in spring holds each loose piece). Rows with softer springs or pushed the other way check that the knee belongs to the crib and not to those helpers; "
          "the build table takes the lowest. Friction 0.4* is an assumed value for wood on wood.", ""]
tb_ = rd("fea_tall_head_bed.csv")
if len(tb_):
    L += ["## The wood over a tall build's head (case f19)", "",
          "The slope check of the tall builds needs to know how stiffly the beam resists the head turning into it. By hand that is a bed of springs, each as long as the beam is deep, "
          "under the head's face only. Here a solid beam (3-1/2 in wide, 5-1/2 in deep, grain along it, its top face held) has a rigid face pressed and turned into its underside. "
          "Linear, face bonded: it gives the stiffness at small slopes, not the limit when the load reaches the face's edge.", "",
          "| lumber | face along the beam | mesh | nodes | pressing in: solid / springs | turning: solid / springs |", "|---|---|---|---|---|---|"]
    for r in tb_.sort_values(["lumber", "face_in", "mesh_h_in"]).itertuples():
        L.append(f"| {r.lumber} | {r.face_in:g} in ({r.face_in * MM:.0f} mm) | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) | {int(r.nodes):,} | {r.kv_fe_over_hand:.2f} | {r.K_fe_over_hand:.2f} |")
    L += ["", f"The solid beam is {tb_.K_fe_over_hand.min():.1f} to {tb_.K_fe_over_hand.max():.1f} times as stiff in turning as the springs: the load spreads along the grain, which separate springs cannot do. "
          "[`tall_lifts.md`](tall_lifts.md) section 3a multiplies its bed by the ratio at the finest mesh. The wood over the short jacks' heads in case f11 is a bed of separate columns too.", ""]
if len(ls_) and "solid_ratio" in ls_:
    L += ["## Two 4x4s lapped and clamped (case f18)", "",
          "| shore | load (frame model's allowable) | largest combined ratio in a post: solid model | frame model | where | at the clamps (local) | mesh |", "|---|---|---|---|---|---|---|"]
    for (H_, lp), g in ls_.groupby(["height_in", "lap_in"], sort=False):
        r = g.sort_values("mesh_h_in").iloc[0]
        if pd.isna(r.solid_ratio):
            continue
        L.append(f"| {H_ / 12:g} ft ({H_ * 0.0254:.2f} m), lap {lp:g} in ({lp * MM:.0f} mm) | {lb(r.load_lb)} | {r.solid_ratio:.3f} | 1.000 | {r.at_post} post, {r.at_z_in:g} in ({r.at_z_in * MM:.0f} mm) up | {r.clamp_zone_peak_ratio:.2f} | {r.mesh_h_in:g} in ({r.mesh_h_in * MM:.1f} mm) |")
    L += ["", "Combined ratio (fc/Fc*)^2 + fb/Fb, axial stress and bending fitted across each post every 2 in (51 mm); the frame model is `osj/tools/shores.py` ([`docs/tools/shores.md`](tools/shores.md)). "
          "Within half a post's depth of a clamp the clamp passes the load between the posts and the slices are not beam-like; that local peak is listed apart.", ""]

# ---- benchmarks
ph, pb = rd("fea_pipe_hinge.csv"), rd("fea_plate_benchmark.csv")
L += ["## Benchmarks for the plastic set-up (cases f8, f9)", ""]
if len(ph):
    r = ph.iloc[-1]; L.append(f"- Plastic hinge of the 36 in pipe: {r.limit_load_n:,.1f} N in the solid model against {r.beam_theory_n:,.1f} N from beam theory.")
if len(pb):
    L.append("- Clamped disc under pressure: `results/tables/fea_plate_benchmark.csv`.")
L += ["", "A second analysis of the cases marked in `handoff/solidworks/TEST_MATRIX.md` is in `solidworks/comparison/`.", ""]
(DOC / "solid_cases.md").write_text("\n".join(L)); print("wrote docs/solid_cases.md")
