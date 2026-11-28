# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 03 - 3D solid finite elements (Gmsh + CalculiX)
# Run from the repo root:  `python analysis/03_solid_fea.py`
# Every CalculiX input deck is kept in `results/fea/<case>/<case>.inp`; re-run any one with
# `ccx -i <case>` inside that folder.

# %%
import os, sys, pathlib, math, json
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import fea, checks as ck, designs as dz
from osj.data import E_STEEL, Pipe
from osj.plotstyle import use, SERIES, SEQ, MUTED, INK2, note
plt = use()
TAB, FIG, FEA = ROOT / "results/tables", ROOT / "results/figs", ROOT / "results/fea"
ONLY = sys.argv[1:]          # optionally name the cases to run: v1 f2 f3 f4 f5


def want(k):
    return not ONLY or k in ONLY

# %% [markdown]
# ## V1. Validation: cantilever 2" Sch 40 pipe, tip deflection and Euler buckling

# %%
if want("v1"):
    OD, t, L = 2.375, 0.154, 36.0
    s = fea.Solid("v1_pipe_cantilever", FEA / "v1_pipe_cantilever")
    s.cyl(0, L, OD / 2, "STEEL", 0.3, r_in=OD / 2 - t)
    nn, ne = s.mesh(hmax=0.35)
    top = lambda x, y, z: abs(z - L) < 1e-6
    base = lambda x, y, z: abs(z) < 1e-6
    lat, _ = s.traction(top, (100.0, 0, 0)); ax, _ = s.traction(top, (0, 0, -1000.0))
    job = s.write([fea.STEEL_EL], base, [dict(kind="static", loads=lat), dict(kind="buckle", loads=ax, nmodes=2)])
    assert s.run(job) == 0
    b = s.read_frd(job); U = s.field(b[0], 3)
    I = math.pi / 64 * (OD**4 - (OD - 2 * t)**4)
    v1 = pd.DataFrame([
        dict(check="tip deflection under 100 lb sideways, in", solid_fe=round(float(np.nanmax(U[:, 0])), 5), closed_form=round(100 * L**3 / (3 * E_STEEL * I), 5)),
        dict(check="buckling load, fixed-free, lb", solid_fe=round(1000 * s.buckling_factors(job)[0]), closed_form=round(math.pi**2 * E_STEEL * I / (2 * L)**2))])
    v1["ratio"] = (v1.solid_fe / v1.closed_form).round(3); v1["nodes"] = nn
    v1.to_csv(TAB / "validation_solid_fe.csv", index=False); print(v1.to_string(index=False))

# %% [markdown]
# ## F2. Cap plate under the jacking nut: elastic stress and plastic collapse

# %%
def cap_model(name, pipe, cap_b, cap_t, D, d_root, af, nut_h, hole, stub=3.0, above=1.0, plastic=False, h=None):
    s = fea.Solid(name, FEA / name)
    h = h or min(cap_t / 2, 0.14)
    s.cyl(0, stub, pipe.OD / 2, "STEEL", 0.16, r_in=pipe.ID / 2)
    s.box(-cap_b / 2, -cap_b / 2, stub, cap_b, cap_b, cap_t, "STEEL", h, hole_r=hole / 2)
    bolt = "BOLT" if plastic else "STEEL"
    s.cyl(stub + cap_t, nut_h, af / 2, bolt, 0.16, r_in=d_root / 2)
    s.cyl(stub - 1.0, 1.0 + cap_t + nut_h + above, d_root / 2, bolt, 0.14)
    ztop = stub + cap_t + nut_h + above
    return s, ztop

if want("f2"):
    rows = []
    F2_ALL = ["D1-A", "D1-B", "D3-A", "D3-B", "C1"]
    F2_KEYS = [k for k in os.environ.get("OSJ_F2_KEYS", ",".join(F2_ALL)).split(",") if k]     # e.g. OSJ_F2_KEYS=C1 reruns one design and keeps the other rows
    for key in F2_KEYS:
        j = dz.BY_KEY[key]
        hole = j.screw.D + j.hole_clear
        s, ztop = cap_model(f"f2_cap_{key}", j.body, j.cap[0], j.cap[1], j.screw.D, j.screw.d_minor, j.af, j.nut_h, hole)
        nn, ne = s.mesh(hmax=0.3)
        top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
        base = lambda x, y, z: abs(z) < 1e-6
        ax, _ = s.traction(top, (0, 0, -1000.0))
        job = s.write([fea.STEEL_EL], base, [dict(kind="static", loads=ax)])
        assert s.run(job) == 0
        b = s.read_frd(job); S = s.field(b[1], 6); vm = s.mises(S)
        zc = 3.0 + j.cap[1] / 2
        inplate = (np.abs(s.xyz[:, 2] - zc) <= j.cap[1] / 2 + 1e-6) & (np.hypot(s.xyz[:, 0], s.xyz[:, 1]) > hole / 2 - 1e-6)
        peak = float(np.nanpercentile(vm[inplate], 99.5))          # 99.5th percentile: ignores the re-entrant corner singularity
        R = (j.body.OD - j.body.t_nom) / 2
        Pss = ck.punch_plate_collapse(ck.mp_plate(j.cap[1], 36e3), R, j.af / 2)
        Pv = ck.punching_shear(j.af, j.cap[1], 36e3)
        row = dict(variant=key, cap=f"{j.cap[0]:g} x {j.cap[1]:g}", pipe=j.body.label, nodes=nn,
                   plate_vm_psi_per_kip=round(peak), first_yield_lb=int(round(36e3 / peak * 1000, -1)),
                   yield_line_ss_lb=int(round(Pss, -1)), yield_line_clamped_lb=int(round(2 * Pss, -1)), punching_shear_lb=int(round(Pv, -1)))
        Pshow = dz.governing(dz.evaluate(j), kinds=("strength",))["allowable"]
        s.plot(FIG / f"L3_cap_{key}.png", vm * Pshow / 1000, f"von Mises at {Pshow / 1000:.1f} kip", clim=(0, 36000))
        # plastic collapse: plate and pipe yield, bolt and nut kept elastic
        sp, ztop = cap_model(f"f2_cap_{key}_plastic", j.body, j.cap[0], j.cap[1], j.screw.D, j.screw.d_minor, j.af, j.nut_h, hole, plastic=True)
        sp.mesh(hmax=0.35)
        Papp = min(1.6 * Pv, 0.9 * 36e3 * math.pi / 4 * (j.body.OD**2 - j.body.ID**2))   # stay below squash of the pipe stub
        axp, _ = sp.traction(top, (0, 0, -Papp))
        mon = sp.nearest(0, 0, ztop)
        jobp = sp.write([fea.STEEL_PL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=BOLT")], base, [dict(kind="plastic", loads=axp)], monitor=mon)
        sp.run(jobp, timeout=900)      # stop a run that stalls at collapse; the converged part of the curve is kept
        cur = sp.monitor_curve(jobp)
        if len(cur) > 2:
            f, u = np.array(cur).T
            k0 = u[0] / f[0]
            soft = np.where(u > 3.0 * k0 * f)[0]          # load where deflection is 3x the elastic line
            row["fe_collapse_lb"] = int(round(f[soft[0]] * Papp, -1)) if len(soft) else np.nan
            row["fe_max_load_run_lb"] = int(round(f[-1] * Papp, -1))
            row["fe_defl_ratio_at_max"] = round(float(u[-1] / (k0 * f[-1])), 2)
            pd.DataFrame(dict(load_lb=f * Papp, defl_in=u)).to_csv(TAB / f"cap_plastic_curve_{key}.csv", index=False)
        rows.append(row); print(row)
    f2 = pd.DataFrame(rows)
    if set(F2_KEYS) != set(F2_ALL) and (TAB / "fea_cap_plate.csv").exists():
        old = pd.read_csv(TAB / "fea_cap_plate.csv")
        f2 = pd.concat([old[~old.variant.isin(F2_KEYS)], f2]).set_index("variant").reindex([k for k in F2_ALL if k in set(old.variant) | set(F2_KEYS)]).reset_index()
    f2.to_csv(TAB / "fea_cap_plate.csv", index=False); print(f2.to_string(index=False))
    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    for key, c in zip(f2.variant, SERIES):
        p = TAB / f"cap_plastic_curve_{key}.csv"
        if p.exists():
            d = pd.read_csv(p); ax.plot(d.defl_in, d.load_lb / 1000, color=c, label=f"{key} ({f2[f2.variant == key]['cap'].iloc[0]} on {f2[f2.variant == key]['pipe'].iloc[0]})")
    ax.set_xlabel("downward movement of the screw, in"); ax.set_ylabel("load on the screw, kip"); ax.set_xlim(0, 0.25)
    ax.set_title("Cap plate under the nut: elastic-plastic load-deflection (CalculiX)"); ax.legend()
    note(ax, "A36 plate and A53 pipe yield at 36 ksi with strain hardening; nut and screw kept elastic to isolate the plate.")
    fig.savefig(FIG / "L3_cap_plate_collapse.png"); plt.close(fig)

# %% [markdown]
# ## F3. Screw bending when the load is not along the screw (D1-B, 4 in exposed)

# %%
if want("f3"):
    j = dz.BY_KEY["D1-B"]; hole = j.screw.D + j.hole_clear
    s, ztop = cap_model("f3_screw_offaxis_D1-B", j.body, j.cap[0], j.cap[1], j.screw.D, j.screw.d_minor, j.af, j.nut_h, hole, above=j.ext)
    nn, ne = s.mesh(hmax=0.3)
    top = lambda x, y, z: abs(z - ztop) < 1e-6
    base = lambda x, y, z: abs(z) < 1e-6
    ax, _ = s.traction(top, (0, 0, -1000.0)); lat, _ = s.traction(top, (100.0, 0, 0))
    job = s.write([fea.STEEL_EL], base, [dict(kind="static", loads=ax), dict(kind="static", loads=lat)])
    assert s.run(job) == 0
    b = s.read_frd(job)
    Sa, Sl = s.field(b[1], 6), s.field(b[4], 6)
    zn = 3.0 + j.cap[1] + j.nut_h
    slab = (np.abs(s.xyz[:, 2] - (zn + 0.5)) < 0.12) & (np.hypot(s.xyz[:, 0], s.xyz[:, 1]) < j.screw.d_minor / 2 + 1e-3)
    sa = float(np.nanmean(np.abs(Sa[slab, 2])))
    # bending stress: least-squares plane through the axial stress over the cross-section slab (robust to nodal noise)
    slope = np.polyfit(s.xyz[slab, 0], Sl[slab, 2], 1)[0]
    sl = abs(slope) * j.screw.d_minor / 2
    d = j.screw.d_minor
    sa_h = 1000 / (math.pi / 4 * d**2); sl_h = 100 * (j.ext - 0.5) / (math.pi * d**3 / 32)
    rows = [dict(quantity="axial stress per kip, psi (0.5 in above the nut)", solid_fe=round(sa), closed_form=round(sa_h)),
            dict(quantity="bending stress per 100 lb sideways at the head, psi", solid_fe=round(sl), closed_form=round(sl_h))]
    for th in (1, 2, 3, 5):
        P = 5000.0
        rows.append(dict(quantity=f"extreme-fibre stress at 5 kip, load {th} deg off the screw axis, psi",
                         solid_fe=round(P / 1000 * sa + P * math.tan(math.radians(th)) / 100 * sl * j.ext / (j.ext - 0.5)),
                         closed_form=round(P / 1000 * sa_h + P * math.tan(math.radians(th)) * j.ext / (math.pi * d**3 / 32))))
    f3 = pd.DataFrame(rows); f3["ratio"] = (f3.solid_fe / f3.closed_form).round(3)
    f3.to_csv(TAB / "fea_screw_offaxis.csv", index=False); print(f3.to_string(index=False))
    U = s.field(b[3], 3)
    s.plot(FIG / "L3_screw_offaxis_D1-B.png", s.mises(Sa * 5 + Sl * 50 * math.tan(math.radians(3))), "von Mises, 5 kip at 3 deg off axis",
           clim=(0, 36000), disp=U * 50 * math.tan(math.radians(3)), scale=20.0)

# %% [markdown]
# ## F4. Steel plate on Southern Pine side grain: does a thin plate spread the load?

# %%
if want("f4"):
    rows, prof = [], {}
    P = 5000.0
    for b_, t_ in ((4.0, 0.25), (4.0, 0.5), (6.0, 0.25), (6.0, 0.5)):
        name = f"f4_plate_on_pine_{b_:g}x{t_:g}"
        s = fea.Solid(name, FEA / name)
        pipe = Pipe("2")
        s.box(-6, -6, 0, 12, 12, 3.5, "PINE", 0.6)             # mesh sizes chosen to stay under ~70k nodes (4 GB of RAM)
        s.box(-b_ / 2, -b_ / 2, 3.5, b_, b_, t_, "STEEL", max(t_ / 1.25, 0.2))
        s.cyl(3.5 + t_, 2.0, pipe.OD / 2, "STEEL", 0.2, r_in=pipe.ID / 2)
        nn, ne = s.mesh(hmax=0.7)
        ztop = 3.5 + t_ + 2.0
        ax, _ = s.traction(lambda x, y, z: abs(z - ztop) < 1e-6, (0, 0, -P))
        job = s.write([fea.STEEL_EL, fea.pine()], lambda x, y, z: abs(z) < 1e-6, [dict(kind="static", loads=ax)])
        assert s.run(job) == 0
        blk = s.read_frd(job); S = s.field(blk[1], 6); U = s.field(blk[0], 3)
        x, y, z = s.xyz.T
        under = (np.abs(z - 3.25) < 0.13) & (np.abs(x) <= b_ / 2) & (np.abs(y) <= b_ / 2)        # 1/4 in below the contact face
        line = (np.abs(z - 3.25) < 0.13) & (np.abs(y) < 0.25) & (np.abs(x) <= b_ / 2 + 1.5)
        szz = -S[:, 2]
        prof[(b_, t_)] = (x[line], szz[line])
        centre = float(np.nanmean(szz[under & (np.hypot(x, y) < 1.3)]))
        rows.append(dict(plate=f"{b_:g} x {b_:g} x {t_:g}", nodes=nn, mean_psi=round(P / b_**2), under_pipe_psi=round(centre),
                         p95_psi=round(float(np.nanpercentile(szz[under], 95))), edge_mid_psi=round(float(np.nanmean(szz[under & (np.abs(np.abs(x) - b_ / 2) < 0.3) & (np.abs(y) < 0.5)]))),
                         ratio_centre_to_mean=round(centre / (P / b_**2), 2), settle_in=round(float(-np.nanmin(U[:, 2])), 4),
                         layer1_effective_size_in=round(dz.eff_plate(b_, t_, pipe.OD, 565.0), 2)))
        if (b_, t_) in ((6.0, 0.25), (6.0, 0.5)):
            s.plot(FIG / f"L3_pine_bearing_{b_:g}x{t_:g}.png", szz, f"bearing stress in pine, {P / 1000:g} kip", clim=(0, 600), mats=["PINE"], cmap="magma_r")
    f4 = pd.DataFrame(rows); f4.to_csv(TAB / "fea_plate_on_pine.csv", index=False); print(f4.to_string(index=False))
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    for ax, b_ in zip(axs, (4.0, 6.0)):
        for t_, c in ((0.25, SERIES[1]), (0.5, SERIES[0])):
            xx, ss = prof[(b_, t_)]; o = np.argsort(xx)
            xs = np.linspace(xx.min(), xx.max(), 60); sm = [np.mean(ss[np.abs(xx - v) < 0.25]) for v in xs]
            ax.plot(xs, sm, color=c, label=f"{t_:g} in plate")
        ax.axhline(P / b_**2, color=MUTED, lw=1, ls=":", label="uniform (rigid plate)"); ax.axhline(565, color=SERIES[7], lw=1, ls="--", label="NDS allowable 565 psi")
        ax.set_title(f'{b_:g} x {b_:g} base plate under a 2" pipe, {P / 1000:g} kip'); ax.set_xlabel("distance from the pipe axis along the grain, in"); ax.legend()
    axs[0].set_ylabel("vertical stress 1/4 in below the plate, psi")
    note(axs[0], "Orthotropic Southern Pine block 3.5 in thick, grain horizontal, plate bonded to the wood (no lift-off).")
    fig.savefig(FIG / "L3_plate_on_pine_profiles.png"); plt.close(fig)

# %% [markdown]
# ## F5. Whole-jack elastic buckling, fixed base and free head (solid model vs beam model)

# %%
if want("f5"):
    rows = []
    F5_ALL = ["D1-B", "D1-D", "D3-B", "M1-F", "C1", "C1A", "S1"]
    F5_KEYS = [k for k in os.environ.get("OSJ_F5_KEYS", ",".join(F5_ALL)).split(",") if k]     # e.g. OSJ_F5_KEYS=C1A reruns one design and keeps the other rows
    for key in F5_KEYS:
        j = dz.BY_KEY[key]; hole = j.screw.D + j.hole_clear
        s = fea.Solid(f"f5_buckle_{key}", FEA / f"f5_buckle_{key}")
        z = 0.0
        s.box(-j.base[0] / 2, -j.base[0] / 2, z, j.base[0], j.base[0], j.base[1], "STEEL", 0.3); z += j.base[1]
        s.cyl(z, j.body_len, j.body.OD / 2, "STEEL", 0.3, r_in=j.body.ID / 2); z += j.body_len
        s.box(-j.cap[0] / 2, -j.cap[0] / 2, z, j.cap[0], j.cap[0], j.cap[1], "STEEL", 0.25, hole_r=hole / 2); z += j.cap[1]
        s.cyl(z, j.nut_h, j.af / 2, "STEEL", 0.25, r_in=j.screw.d_minor / 2)
        s.cyl(z - 1.0, 1.0 + j.h_screw, j.screw.d_minor / 2, "STEEL", 0.2); z += j.h_screw
        s.box(-j.top[1] / 2, -j.top[1] / 2, z, j.top[1], j.top[1], j.top[2], "STEEL", 0.3); z += j.top[2]
        nn, ne = s.mesh(hmax=0.4)
        ax, _ = s.traction(lambda x, y, zz, zt=z: abs(zz - zt) < 1e-6, (0, 0, -1000.0))
        job = s.write([fea.STEEL_EL], lambda x, y, zz: abs(zz) < 1e-6, [dict(kind="buckle", loads=ax, nmodes=2)])
        assert s.run(job) == 0
        bf = s.buckling_factors(job)
        EIp = E_STEEL * math.pi / 64 * (j.body.OD**4 - j.body.ID**4); EIs = E_STEEL * j.screw.I_root
        EIn = E_STEEL * math.pi / 64 * j.af**4            # screw is bonded inside the nut over the nut height
        beam = ck.stepped_cantilever_pcr([(j.base[1] + j.body_len + j.cap[1], EIp), (j.nut_h, EIn), (j.ext, EIs), (j.top[2], 50 * EIp)], n=80)
        rows.append(dict(variant=key, height_in=round(z, 1), nodes=nn, solid_fe_pcr_kip=round(bf[0], 1), beam_fe_pcr_kip=round(beam / 1000, 1),
                         ratio=round(bf[0] * 1000 / beam, 3), screw_only_euler_kip=round(math.pi**2 * EIs / (2 * j.h_screw)**2 / 1000, 1),
                         screw_yield_kip=round(j.Fy_s * j.screw.A_root / 1000, 1)))
        b = s.read_frd(job); U = s.field(b[0], 3)
        U = U / np.nanmax(np.linalg.norm(U, axis=1))
        s.plot(FIG / f"L3_buckle_{key}.png", np.linalg.norm(U, axis=1), f"buckling mode 1 ({bf[0]:.0f} kip)", disp=U, scale=2.0, clip_normal=None, units="normalised")
        print(rows[-1])
    f5 = pd.DataFrame(rows)
    if set(F5_KEYS) != set(F5_ALL) and (TAB / "fea_whole_jack_buckling.csv").exists():
        old = pd.read_csv(TAB / "fea_whole_jack_buckling.csv")
        f5 = pd.concat([old[~old.variant.isin(F5_KEYS)], f5]).set_index("variant").reindex([k for k in F5_ALL if k in set(old.variant) | set(F5_KEYS)]).reset_index()
    f5.to_csv(TAB / "fea_whole_jack_buckling.csv", index=False); print(f5.to_string(index=False))

# %% [markdown]
# ## F6. Base plate round a recessed jacking nut (X1, X2)
# The nut is held along its bore (the screw) and the pad pushes up on the whole underside of the plate with a uniform pressure
# (the narrow ring over the pad hole is loaded too, which moves a little load toward the nut).  Plate and nut are bonded through the plate thickness; the fillet welds themselves are not modelled.

# %% [markdown]
# ## f2c - C1 cap plate: stress measures that can be compared with another solver
# The f2 figure (99.5th percentile over every plate node) depends on how a solver samples the plate. Here the
# same C1 model is run at three plate mesh sizes and reports measures that do not depend on that: the largest von
# Mises on the plate's underside and the 99.5th percentile over plate nodes, both with nodes within 3 mm of the
# pipe-to-plate junction, the screw hole and the nut's edge left out, and the plate's dish (sag of the hole edge
# relative to the pipe wall). Writes results/tables/fea_cap_plate_compare.csv.

# %%
if want("f2c"):
    j = dz.BY_KEY["C1"]; hole = j.screw.D + j.hole_clear
    KO = 3.0 / 25.4; z0 = 3.0; t = j.cap[1]
    rows = []
    for h in (0.14, 0.09):        # 0.06 in failed to run (CalculiX returned an error)
        s, ztop = cap_model(f"f2c_cap_C1_{int(h * 1000)}", j.body, j.cap[0], t, j.screw.D, j.screw.d_minor, j.af, j.nut_h, hole, h=h)
        nn, ne = s.mesh(hmax=0.3)
        top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
        base = lambda x, y, z: abs(z) < 1e-6
        ax, _ = s.traction(top, (0, 0, -1000.0))
        job = s.write([fea.STEEL_EL], base, [dict(kind="static", loads=ax)])
        assert s.run(job) == 0
        b = s.read_frd(job); U = s.field(b[0], 3); S = s.field(b[1], 6); vm = s.mises(S)
        x, y, z = s.xyz.T; r = np.hypot(x, y)
        inplate = (np.abs(z - (z0 + t / 2)) <= t / 2 + 1e-6) & (r > hole / 2 - 1e-6)
        d_junc = np.minimum(np.hypot(r - j.body.OD / 2, z - z0), np.hypot(r - j.body.ID / 2, z - z0))
        d_hole = r - hole / 2
        d_nut = np.where(z >= z0 + t - 1e-6, np.minimum(np.abs(r - j.af / 2), np.abs(r - j.af / math.sqrt(3))), 1e9)
        clear = (d_junc > KO) & (d_hole > KO) & (d_nut > KO)
        under = inplate & (np.abs(z - z0) < 1e-6) & ((r > j.body.OD / 2) | (r < j.body.ID / 2))
        ring = (np.abs(z - z0) < 1e-6) & (r >= j.body.ID / 2 - 1e-6) & (r <= j.body.OD / 2 + 1e-6)
        edge = inplate & (np.abs(z - z0) < 1e-6) & (r < hole / 2 + 0.05)
        rows.append(dict(plate_h_in=h, nodes=nn, median_psi=round(float(np.nanmedian(vm[inplate]))), p995_all_psi=round(float(np.nanpercentile(vm[inplate], 99.5))),
                         p995_keepout_psi=round(float(np.nanpercentile(vm[inplate & clear], 99.5))),
                         under_max_keepout_psi=round(float(np.nanmax(vm[under & clear]))),
                         under_max_psi=round(float(np.nanmax(vm[under]))),
                         dish_in=float(np.mean(U[ring, 2]) - np.mean(U[edge, 2]))))
        print(rows[-1])
    cmp_ = pd.DataFrame(rows)
    for c in [c for c in cmp_.columns if c.endswith("_psi")]:
        cmp_[c.replace("_psi", "_mpa")] = (cmp_[c] * 0.00689476).round(2)
    cmp_.to_csv(TAB / "fea_cap_plate_compare.csv", index=False)
    print(cmp_.to_string(index=False))

# %% [markdown]
# ## f2d - C1 cap plate loaded through a thin seat, no nut
# Same plate and pipe stub as f2, but the 1 kip goes onto a 0.5 mm seat the nut's size (as the SolidWorks study
# sw-parts:osj_c1_cap_plate does). In f2 the nut is fused to the plate, which stiffens the middle of the plate; a
# real nut sits loose on it. Writes results/tables/fea_cap_plate_seat.csv.

# %%
if want("f2d"):
    j = dz.BY_KEY["C1"]; hole = j.screw.D + j.hole_clear
    KO = 3.0 / 25.4; z0 = 3.0; t = j.cap[1]; PAD = 0.5 / 25.4
    rows = []
    for h in (0.14, 0.09):
        s = fea.Solid(f"f2d_seat_C1_{int(h * 1000)}", FEA / f"f2d_seat_C1_{int(h * 1000)}")
        s.cyl(0, z0, j.body.OD / 2, "STEEL", 0.16, r_in=j.body.ID / 2)
        s.box(-j.cap[0] / 2, -j.cap[0] / 2, z0, j.cap[0], j.cap[0], t, "STEEL", h, hole_r=hole / 2)
        s.cyl(z0 + t, PAD, j.af / 2, "STEEL", min(h, 0.06), r_in=hole / 2)
        nn, ne = s.mesh(hmax=0.3)
        ztop = z0 + t + PAD
        top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
        base = lambda x, y, z: abs(z) < 1e-6
        ax, _ = s.traction(top, (0, 0, -1000.0))
        job = s.write([fea.STEEL_EL], base, [dict(kind="static", loads=ax)])
        assert s.run(job) == 0
        b = s.read_frd(job); U = s.field(b[0], 3); S = s.field(b[1], 6); vm = s.mises(S)
        x, y, z = s.xyz.T; r = np.hypot(x, y)
        inplate = (np.abs(z - (z0 + t / 2)) <= t / 2 + 1e-6) & (r > hole / 2 - 1e-6)
        d_junc = np.minimum(np.hypot(r - j.body.OD / 2, z - z0), np.hypot(r - j.body.ID / 2, z - z0))
        clear = (d_junc > KO) & (r - hole / 2 > KO) & (np.hypot(r - j.af / 2, z - (z0 + t)) > KO)
        under = inplate & (np.abs(z - z0) < 1e-6) & ((r > j.body.OD / 2) | (r < j.body.ID / 2))
        rows.append(dict(plate_h_in=h, nodes=nn, p995_all_psi=round(float(np.nanpercentile(vm[inplate], 99.5))),
                         p995_keepout_psi=round(float(np.nanpercentile(vm[inplate & clear], 99.5))),
                         under_max_keepout_psi=round(float(np.nanmax(vm[under & clear]))),
                         median_psi=round(float(np.nanmedian(vm[inplate])))))
        print(rows[-1])
    sd = pd.DataFrame(rows)
    for c in [c for c in sd.columns if c.endswith("_psi")]:
        sd[c.replace("_psi", "_mpa")] = (sd[c] * 0.00689476).round(2)
    sd.to_csv(TAB / "fea_cap_plate_seat.csv", index=False)
    print(sd.to_string(index=False))

# %%
if want("f6"):
    rows = []
    for key in ["X1", "X2"]:
        j = dz.BY_KEY[key]; b, t = j.base
        zn0 = t + dz.RECESS_PROUD - j.nut_h
        rp = dz.pad_hole_d(j) / 2
        s = fea.Solid(f"f6_recess_{key}", FEA / f"f6_recess_{key}")
        h = min(t / 2.5, 0.14)
        s.box(-b / 2, -b / 2, 0.0, b, b, t, "STEEL", h, hole_r=j.af / 2)
        s.cyl(zn0, j.nut_h, j.af / 2, "STEEL", h, r_in=j.screw.D / 2)
        nn, ne = s.mesh(hmax=0.25)
        bore = lambda x, y, z, zm=zn0 + j.nut_h / 2: math.hypot(x, y) < 1e-3 and abs(z - zm) < 1e-3      # the bore: the only face centred at the nut's mid-height
        under = lambda x, y, z: abs(z) < 1e-6
        up, _ = s.traction(under, (0, 0, 1000.0))
        job = s.write([fea.STEEL_EL], bore, [dict(kind="static", loads=up)])
        assert s.run(job) == 0
        bl = s.read_frd(job); U = s.field(bl[0], 3); S = s.field(bl[1], 6); vm = s.mises(S)
        r_ = np.hypot(s.xyz[:, 0], s.xyz[:, 1])
        inplate = (s.xyz[:, 2] >= -1e-6) & (s.xyz[:, 2] <= t + 1e-6) & (r_ > j.af / 2 + 0.02)
        peak = float(np.nanpercentile(vm[inplate], 99.5))
        A = b * b - math.pi * (j.af / 2)**2; q = 1000.0 / A
        m = b / 2 - j.af / 2                               # strip cantilever from the nut to the middle of an edge
        strip = 6 * (q * m**2 / 2) / t**2
        Pa = dz.governing(dz.evaluate(j))["allowable"]
        rows.append(dict(variant=key, base=f"{b:g} x {t:g}", nodes=nn, plate_vm_psi_per_kip=round(peak), first_yield_lb=int(round(36e3 / peak * 1000, -1)),
                         strip_cantilever_psi_per_kip=round(strip), mean_shear_at_nut_psi_per_kip=round(1000 / (math.pi * j.af * t)),
                         corner_lift_in_per_kip=round(float(np.nanmax(U[:, 2])), 5), allowable_lb=round(Pa), vm_at_allowable_psi=round(peak * Pa / 1000)))
        s.plot(FIG / f"L3_recess_{key}.png", vm * Pa / 1000, f"von Mises at {Pa / 1000:.1f} kip", clim=(0, 36000))
        print(rows[-1])
    f6 = pd.DataFrame(rows); f6.to_csv(TAB / "fea_recess_base.csv", index=False); print(f6.to_string(index=False))

# %% [markdown]
# ## f6c - X1 and X2 base plates: the largest von Mises on the plate's top face with a 3 mm keep-out
# As f6 but with a hex nut (as the SolidWorks part; f6 uses a round one), at two mesh sizes. Nodes within 3 mm of the top face's edges (the plate's outer edges and the
# nut's weld line) are left out, so the figure does not land on the singular corner where the nut meets the
# plate. This is what the SolidWorks studies sw-parts:osj_x1_base_plate / osj_x2_base_plate probe.
# Writes results/tables/fea_recess_base_keepout.csv.

# %%
if want("f6c"):
    rows = []; KO = 3.0 / 25.4
    for key in ["X1", "X2"]:
        j = dz.BY_KEY[key]; b, t = j.base
        zn0 = t + dz.RECESS_PROUD - j.nut_h
        for f in (1.0, 1.5):                         # the finer mesh uses the iterative solver (direct runs out of 8 GB on X2)
            h = min(t / 2.5, 0.14) / f
            s = fea.Solid(f"f6c_recess_{key}_{int(f * 10)}", FEA / f"f6c_recess_{key}_{int(f * 10)}")
            s.box(-b / 2, -b / 2, 0.0, b, b, t, "STEEL", h, hole_hex_af=j.af)       # hex nut, as the SolidWorks part
            s.hexprism(zn0, j.nut_h, j.af, "STEEL", h, r_in=(j.screw.D + 0.2 / 25.4) / 2)
            nn, ne = s.mesh(hmax=0.25 / f)
            bore = lambda x, y, z, zm=zn0 + j.nut_h / 2: math.hypot(x, y) < 1e-3 and abs(z - zm) < 1e-3
            under = lambda x, y, z: abs(z) < 1e-6
            up, _ = s.traction(under, (0, 0, 1000.0))
            job = s.write([fea.STEEL_EL], bore, [dict(kind="static", loads=up, iterative=f > 1.0)])
            assert s.run(job) == 0
            bl = s.read_frd(job); S = s.field(bl[1], 6); vm = s.mises(S)
            x, y, z = s.xyz.T; r = np.hypot(x, y)
            # distance outside the hex: largest of the three flat-normal projections minus af/2
            hexd = np.max(np.abs(np.stack([y, x * math.sin(math.radians(60)) + y * 0.5, x * math.sin(math.radians(60)) - y * 0.5])), axis=0) - j.af / 2
            top = (np.abs(z - t) < 1e-6) & (hexd > 1e-6)
            clear = (hexd > KO) & (np.abs(x) < b / 2 - KO) & (np.abs(y) < b / 2 - KO)
            inplate = (z >= -1e-6) & (z <= t + 1e-6) & (hexd > 0.02)
            rows.append(dict(variant=key, mesh_factor=f, nodes=nn, top_max_keepout_psi=round(float(np.nanmax(vm[top & clear]))),
                             top_max_psi=round(float(np.nanmax(vm[top]))), p995_all_psi=round(float(np.nanpercentile(vm[inplate], 99.5)))))
            print(rows[-1])
    f6c = pd.DataFrame(rows)
    for c in [c for c in f6c.columns if c.endswith("_psi")]:
        f6c[c.replace("_psi", "_mpa")] = (f6c[c] * 0.00689476).round(2)
    f6c.to_csv(TAB / "fea_recess_base_keepout.csv", index=False); print(f6c.to_string(index=False))

# %% [markdown]
# ## f2e - C1 cap plate collapse with the nut loose (load on a thin seat)
# As f2's plastic run, but loaded as in f2d: a 0.5 mm elastic seat the nut's size on an elastic-plastic plate and
# pipe stub (A36, 36 ksi, 58 ksi at 20 %). Collapse is read the same way as f2 (deflection 3 times the elastic line),
# with the deflection followed at the seat's inner edge, where it is largest.
# Writes results/tables/fea_cap_collapse_seat.csv and cap_plastic_curve_C1_seat.csv.

# %%
if want("f2e"):
    j = dz.BY_KEY["C1"]; hole = j.screw.D + j.hole_clear
    z0 = 3.0; t = j.cap[1]; PAD = 0.5 / 25.4
    rows, curves = [], []
    SEAT_PL = os.environ.get("OSJ_F2E_SEAT", "elastic") == "plastic"
    # plate mesh sizes, in: OSJ_F2E_H=0.14,0.085 (the finer run needs a workstation: about 130k nodes, hours on 2 threads)
    for h in [float(x) for x in os.environ.get("OSJ_F2E_H", "0.14").split(",")]:
        tag = ("" if abs(h - 0.14) < 1e-9 else f"_{int(round(h * 1000))}") + ("_plseat" if SEAT_PL else "")
        s = fea.Solid(f"f2e_seat_C1_plastic{tag}", FEA / f"f2e_seat_C1_plastic{tag}")
        s.cyl(0, z0, j.body.OD / 2, "STEEL", min(0.16, 1.4 * h), r_in=j.body.ID / 2)
        s.box(-j.cap[0] / 2, -j.cap[0] / 2, z0, j.cap[0], j.cap[0], t, "STEEL", h, hole_r=hole / 2)
        seat_mat = "STEEL" if SEAT_PL else "BOLT"     # OSJ_F2E_SEAT=plastic: the seat yields with the plate, as in the SOLIDWORKS part (one body)
        s.cyl(z0 + t, PAD, j.af / 2, seat_mat, min(0.06, h), r_in=hole / 2)          # round seat, as f2d and the SOLIDWORKS body part (pad_d = across flats)
        nn, ne = s.mesh(hmax=0.35 if h >= 0.14 else 0.3)
        ztop = z0 + t + PAD
        top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
        base = lambda x, y, z: abs(z) < 1e-6
        Papp = 0.9 * 36e3 * math.pi / 4 * (j.body.OD**2 - j.body.ID**2)           # below squash of the pipe stub
        ax, _ = s.traction(top, (0, 0, -Papp))
        mon = s.nearest(hole / 2, 0, ztop)        # seat's inner edge: where it deflects most (the SOLIDWORKS study takes the seat's largest deflection)
        job = s.write([fea.STEEL_PL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=BOLT")], base, [dict(kind="plastic", loads=ax)], monitor=mon)
        rc = s.run(job, timeout=1500)
        f, u = np.array(s.monitor_curve(job)).T
        k0 = u[0] / f[0]
        soft = np.where(u > 3.0 * k0 * f)[0]
        lim = None
        if len(soft):     # crossing of u = 3 k f, interpolated between the increments either side
            i = soft[0]; g0 = u[i - 1] - 3 * k0 * f[i - 1]; g1 = u[i] - 3 * k0 * f[i]
            lim = (f[i - 1] + (f[i] - f[i - 1]) * (-g0) / (g1 - g0)) * Papp
        rows.append(dict(variant="C1", load="seat, nut loose" + (", seat yields" if SEAT_PL else ""), plate_h_in=h, nodes=nn, finished=rc == 0,
                         fe_collapse_lb=None if lim is None else int(round(lim, -1)),
                         fe_max_load_run_lb=int(round(f[-1] * Papp, -1)), fe_defl_ratio_at_max=round(float(u[-1] / (k0 * f[-1])), 2),
                         first_yield_lb=None))
        curves.append(pd.DataFrame(dict(plate_h_in=h, seat="plastic" if SEAT_PL else "elastic", load_lb=f * Papp, defl_in=u)))
        print(rows[-1], flush=True)
    new_rows, new_curves = pd.DataFrame(rows), pd.concat(curves)
    for name, df in (("fea_cap_collapse_seat.csv", new_rows), ("cap_plastic_curve_C1_seat.csv", new_curves)):
        old = pd.read_csv(TAB / name) if (TAB / name).exists() else pd.DataFrame()
        if "plate_h_in" not in old.columns and len(old):
            old["plate_h_in"] = 0.14
        if len(old) and "seat" not in old.columns and "load_lb" in old.columns:
            old["seat"] = "elastic"
        if len(old):
            key = (lambda d: d.plate_h_in.round(4).astype(str) + (d["load"] if "load" in d else d["seat"]))
            newk = set(key(df))
            old = old[~key(old).isin(newk)]
        pd.concat([old, df]).sort_values(["plate_h_in"] + (["load_lb"] if "load_lb" in df else []), ascending=[False] + ([True] if "load_lb" in df else [])).to_csv(TAB / name, index=False)


# %% [markdown]
# ## f8 - plastic hinge of the 36 in pipe cantilever (checks the CalculiX plasticity set-up)
# 2 in Sch 40 pipe, 36 in long, base fixed, sideways load on the top face, A36 bilinear (STEEL_PL). Limit load where
# the top's sideways deflection is 3 times the elastic line, interpolated between increments. Beam theory for the
# same rule (section moment-curvature integrated along the pipe): 3,628.8 N. About 140k nodes at the default size:
# a workstation run. Writes results/tables/fea_pipe_hinge.csv.

# %%
if want("f8"):
    import re
    P2 = Pipe("2"); L = 36.0
    h = float(os.environ.get("OSJ_F8_H", "0.16"))
    s = fea.Solid("f8_pipe_hinge", FEA / "f8_pipe_hinge")
    s.cyl(0, L, P2.OD / 2, "STEEL", h, r_in=P2.ID / 2)
    nn, ne = s.mesh(hmax=0.6)
    Pmax = 3628.8 / 4.44822 * 1.6
    ax, _ = s.traction(lambda x, y, z: abs(z - L) < 1e-6, (Pmax, 0, 0))
    mon = s.nearest(P2.OD / 2, 0, L)
    job = s.write([fea.STEEL_PL], lambda x, y, z: abs(z) < 1e-6, [dict(kind="plastic", loads=ax)], monitor=mon)
    rc = s.run(job, timeout=1500)
    txt = (FEA / "f8_pipe_hinge" / f"{job}.dat").read_text()
    cur = np.array([(float(m.group(1)), abs(float(m.group(2)))) for m in
                    re.finditer(r"displacements.*?time\s+([-0-9.E+]+)\s*\n\s*\n\s*\d+\s+([-0-9.E+]+)\s+([-0-9.E+]+)\s+([-0-9.E+]+)", txt)])
    f, u = cur.T; k = u[0] / f[0]; i = np.where(u > 3 * k * f)[0]
    lim = None
    if len(i):
        i = i[0]; g0 = u[i - 1] - 3 * k * f[i - 1]; g1 = u[i] - 3 * k * f[i]
        lim = (f[i - 1] + (f[i] - f[i - 1]) * (-g0) / (g1 - g0)) * Pmax * 4.44822
    row = dict(case="f8 pipe hinge", mesh_h_in=h, nodes=nn, finished=rc == 0, limit_load_n=None if lim is None else round(lim, 1),
               beam_theory_n=3628.8, max_load_n=round(f[-1] * Pmax * 4.44822, 1))
    pd.DataFrame([row]).to_csv(TAB / "fea_pipe_hinge.csv", index=False); print(row)


# %% [markdown]
# ## f9 - clamped circular plate under pressure (plate plasticity benchmark)
# Solid disc 3.75 in radius, 3/8 in thick (radius / thickness 10), edge clamped (its rim fixed through the thickness),
# uniform pressure on the top face. Elastic: centre deflection against thin-plate theory p a^4 / (64 D). Plastic:
# A36 bilinear (STEEL_PL), centre deflection followed, limit where it is 3 times the elastic line (interpolated).
# Theory for a perfectly plastic plate: Tresca, clamped, 11.26 M0 / a^2 with M0 = fy t^2 / 4 (Hopkins and Prager 1953,
# recalled). Mesh from OSJ_F9_H (in), default 0.12. Writes results/tables/fea_plate_benchmark.csv.

# %%
if want("f9"):
    import re
    a, t = 3.75, 0.375
    rows = []
    for h in [float(x) for x in os.environ.get("OSJ_F9_H", "0.12").split(",")]:
        tag = f"{int(round(h * 1000))}"
        s = fea.Solid(f"f9_plate_{tag}", FEA / f"f9_plate_{tag}")
        s.cyl(0, t, a, "STEEL", h)
        nn, ne = s.mesh(hmax=0.3)
        rim = lambda x, y, z: abs(z - t / 2) < 1e-4 and math.hypot(x, y) < 1e-4    # the side face: its centre of mass is on the axis at mid-thickness
        p_el = 100.0
        top = lambda x, y, z: abs(z - t) < 1e-6
        A = math.pi * a**2
        ax, _ = s.traction(top, (0, 0, -p_el * A))
        job = s.write([fea.STEEL_EL], rim, [dict(kind="static", loads=ax)])
        assert s.run(job) == 0
        U = s.field(s.read_frd(job)[0], 3)
        c = s.nearest(0, 0, t)
        w_fe = abs(U[c, 2])
        D = E_STEEL * t**3 / (12 * (1 - 0.3**2))
        w_th = p_el * a**4 / (64 * D)
        # plastic
        sp = fea.Solid(f"f9_plate_pl_{tag}", FEA / f"f9_plate_pl_{tag}")
        sp.cyl(0, t, a, "STEEL", h)
        sp.mesh(hmax=0.3)
        M0 = 36e3 * t**2 / 4
        p_tr = 11.26 * M0 / a**2
        pmax = 2.0 * p_tr
        ax, _ = sp.traction(top, (0, 0, -pmax * A))
        mon = sp.nearest(0, 0, t)
        job = sp.write([fea.STEEL_PL], rim, [dict(kind="plastic", loads=ax)], monitor=mon)
        rc = sp.run(job, timeout=1500)
        f, u = np.array(sp.monitor_curve(job)).T
        k0 = u[0] / f[0]; i = np.where(u > 3 * k0 * f)[0]
        lim = None
        if len(i):
            i = i[0]; g0 = u[i - 1] - 3 * k0 * f[i - 1]; g1 = u[i] - 3 * k0 * f[i]
            lim = (f[i - 1] + (f[i] - f[i - 1]) * (-g0) / (g1 - g0)) * pmax
        rows.append(dict(case="f9 clamped plate", mesh_h_in=h, nodes=nn, centre_defl_per_100psi_in=w_fe, thin_plate_theory_in=w_th,
                         limit_pressure_psi=None if lim is None else round(lim, 1), tresca_limit_psi=round(p_tr, 1), finished=rc == 0))
        pd.DataFrame(dict(mesh_h_in=h, pressure_psi=f * pmax, centre_defl_in=u)).to_csv(TAB / f"plate_plastic_curve_{tag}.csv", index=False)
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(TAB / "fea_plate_benchmark.csv", index=False)

