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
from osj import fea, checks as ck, designs as dz, kit
from osj.data import E_STEEL, Pipe
from osj.plotstyle import use, SERIES, SEQ, MUTED, INK2, note
plt = use()
TAB, FIG, FEA = ROOT / "results/tables", ROOT / "results/figs", ROOT / "results/fea"
# Which cases run: names on the command line (v1 f2 f12 ...), or OSJ_CASES="v1 f12" / OSJ_CASES=all.
# In a notebook with neither, the laptop set runs: the pipe benchmark and the head plates at their coarse mesh (a few
# minutes, under 2 GB). The published tables come from finer meshes; docs/solid_cases.md shows which.
LAPTOP_SET = ["v1", "f12"]
if os.environ.get("OSJ_CASES"):
    ONLY = [] if os.environ["OSJ_CASES"].strip() == "all" else os.environ["OSJ_CASES"].split()
elif "ipykernel" in sys.modules:
    ONLY = LAPTOP_SET
else:
    ONLY = sys.argv[1:]


def want(k):
    return not ONLY or k in ONLY


NO_RESULTS = []        # runs whose solver wrote no results: the script exits non-zero at its end, so a batch step does not read as done


def no_results_cause(s, job):
    """Why a solve wrote nothing, from its log: a bad element in the mesh, or (the usual case) memory at solver setup."""
    log = s.dir / f"{job}.log"
    txt = log.read_text(errors="ignore") if log.exists() else ""
    if "nonpositive jacobian" in txt:
        return "the mesh has an inverted element (nonpositive jacobian in the solver log): rerun at another mesh size"
    return "a crash at setup is usually memory"

def limit3(f, u):
    """Load factor where u reaches 3 times the elastic line through the first increment, interpolated; None if never."""
    k0 = u[0] / f[0]; i = np.where(u > 3 * k0 * f)[0]
    if not len(i) or i[0] == 0:
        return None
    i = i[0]; g0 = u[i - 1] - 3 * k0 * f[i - 1]; g1 = u[i] - 3 * k0 * f[i]
    return float(f[i - 1] + (f[i] - f[i - 1]) * (-g0) / (g1 - g0))


def merge_rows(name, df, keys):
    """Write df into results/tables/<name>, replacing rows with the same keys and keeping the others."""
    old = pd.read_csv(TAB / name) if (TAB / name).exists() else pd.DataFrame()
    df = df.copy()
    for k in keys:                       # a key the table has but this row doesn't set (e.g. crush_psi on an elastic push) is an empty cell
        if k not in df.columns:
            df[k] = pd.NA
    if len(old) and all(k in old.columns for k in keys):
        kk = lambda d: d[keys].astype(object).where(d[keys].notna(), "").astype(str).agg("|".join, axis=1)   # an empty cell must become text too
        old = old[~kk(old).isin(set(kk(df)))]
    out = pd.concat([old, df]) if len(old) else df
    out.sort_values(keys).to_csv(TAB / name, index=False)
    return out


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
            row["fe_defl_ratio_at_max"] = round(float(u[-1] / (k0 * f[-1])), 2) if not len(soft) else np.nan    # past collapse it means nothing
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
        rows.append(dict(quantity=f"extreme-fiber stress at 5 kip, load {th} deg off the screw axis, psi",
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
        center = float(np.nanmean(szz[under & (np.hypot(x, y) < 1.3)]))
        rows.append(dict(plate=f"{b_:g} x {b_:g} x {t_:g}", nodes=nn, mean_psi=round(P / b_**2), under_pipe_psi=round(center),
                         p95_psi=round(float(np.nanpercentile(szz[under], 95))), edge_mid_psi=round(float(np.nanmean(szz[under & (np.abs(np.abs(x) - b_ / 2) < 0.3) & (np.abs(y) < 0.5)]))),
                         ratio_center_to_mean=round(center / (P / b_**2), 2), settle_in=round(float(-np.nanmin(U[:, 2])), 4),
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
    F5_ALL = ["D1-B", "D1-D", "D3-B", "M1-F", "C1", "C1A", "S1", "J1"]      # J1-C has the C1 stack: same model, same result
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
        s.plot(FIG / f"L3_buckle_{key}.png", np.linalg.norm(U, axis=1), f"buckling mode 1 ({bf[0]:.0f} kip)", disp=U, scale=2.0, clip_normal=None, units="normalized")
        print(rows[-1])
    f5 = pd.DataFrame(rows)
    if set(F5_KEYS) != set(F5_ALL) and (TAB / "fea_whole_jack_buckling.csv").exists():
        old = pd.read_csv(TAB / "fea_whole_jack_buckling.csv")
        f5 = pd.concat([old[~old.variant.isin(F5_KEYS)], f5]).set_index("variant").reindex([k for k in F5_ALL if k in set(old.variant) | set(F5_KEYS)]).reset_index()
    f5.to_csv(TAB / "fea_whole_jack_buckling.csv", index=False); print(f5.to_string(index=False))

# %% [markdown]
# ## F6. Base plate around a recessed jacking nut (X1, X2)
# The nut is held along its bore (the screw) and the pad pushes up on the whole underside of the plate with a uniform pressure
# (the narrow ring over the pad hole is loaded too, which moves a little load toward the nut).  Plate and nut are bonded through the plate thickness; the fillet welds themselves are not modeled.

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
        bore = lambda x, y, z, zm=zn0 + j.nut_h / 2: math.hypot(x, y) < 1e-3 and abs(z - zm) < 1e-3      # the bore: the only face centered at the nut's mid-height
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
    F6C_F = [float(x) for x in os.environ.get("OSJ_F6C_F", "1.0,1.5").split(",")]      # OSJ_F6C_F=2.0 with OSJ_F6C_KEYS=X2: one finer workstation run
    for key in os.environ.get("OSJ_F6C_KEYS", "X1,X2").split(","):
        j = dz.BY_KEY[key]; b, t = j.base
        zn0 = t + dz.RECESS_PROUD - j.nut_h
        for f in F6C_F:                              # the finer meshes use the iterative solver (direct runs out of 8 GB on X2)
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
    print(merge_rows("fea_recess_base_keepout.csv", f6c, ["variant", "mesh_factor"]).to_string(index=False))

# %% [markdown]
# ## f12 - bending of the head plate on the end of the screw
# The head plate sits on the screw's end and the beam presses on it over the bearing patch of the layout (beam width
# by the bearing length). Model: a stub of the screw at its root diameter, fixed 2 diameters below the plate; the
# plate; for welded heads the fillet weld as a cone of the weld's leg; the load as a uniform pressure on a 0.5 mm
# pad the size of the bearing patch. Elastic, 1,000 lb. Stress is read on the plate's underside and on the pad's
# top, each with nodes within 3 mm of the face's edges left out (the junction with the screw or weld is a sharp
# corner). First yield = 36 ksi over the larger of the two, per lb. The strip figure beside it is a hand value: the
# pressure beyond the screw's edge, bending the full plate width as a cantilever (an average across the width, so
# it is higher than the solid model's first yield).
# Support (OSJ_F12_SUPPORT): "design" takes the design's own: welded heads sit on the screw end with the weld; the
# loose heads of the recess builds sit on the top of the wrench nut. "root" = bare screw end; "nut" = top of the nut;
# "edge" = a 1/4 in strip at one flat of the nut, with the beam's pressure rising linearly so that its resultant is
# over the strip (a beam out of square); "point" = a 0.5 in contact (rounded screw end). OSJ_F12_T tries another
# plate thickness. OSJ_F12_HOLE=1 drills a screw hole through a loose plate (the X heads before 2026-11-29; they are
# solid now, centered by a pipe-slice collar that is not modeled). The supports are bonded to the plate.
# Designs from OSJ_F12_KEYS; plate mesh sizes from OSJ_F12_H (in) or OSJ_F12_DIV (elements through the thickness). Writes results/tables/fea_head_plate.csv.
# Meshes above OSJ_ITER_NODES nodes (default 150000, sized for 8 GB of memory) use CalculiX's iterative solver, which
# runs on one thread; on a machine with more memory raise it so the direct solver (multithreaded) is used.

# %%
if want("f12"):
    rows = []; KO = 3.0 / 25.4; PAD = 0.5 / 25.4
    site = dz.Site()
    SUP = os.environ.get("OSJ_F12_SUPPORT", "design")       # design | root | nut | edge | point
    for key in os.environ.get("OSJ_F12_KEYS", "C1,C1A,S1,X1,X2,TS").split(","):
        j = dz.BY_KEY[key]; kind, hw, ht = j.top; hl = j.head_len or hw
        ht = float(os.environ.get("OSJ_F12_T", ht))                      # plate thickness to try instead of the design's
        hb = [it for it in dz.layout(j, site, "mean") if it["name"] == "head/beam"][0]
        pw, pd_ = min(hb["w"], hw - 0.04), min(hb["d"], hl - 0.04)
        if j.lugs:                                                       # a channel head: the 2x sits between the lugs
            pw = 1.5
        rs = j.screw.d_minor / 2; leg = j.weld[0] if kind == "plate" else 0.0; Ls = 2 * j.screw.D
        sup = SUP if SUP != "design" else ("root" if kind == "plate" else "nut")
        haf = j.head_af or j.af                                          # the nut the loose plate rests on
        ecc = 0.0
        if sup == "root":
            label, r_sup = ("screw end, welded" if leg else "screw end at root diameter"), rs      # strip overhang from the root radius
        elif sup == "nut":
            label, r_sup, leg = f"top of the {haf:g} in nut", haf / 2, 0.0
            if os.environ.get("OSJ_F12_HOLE", "0") == "1": label += ", plate with its screw hole"
        elif sup == "edge":                                              # beam out of square: the plate bears on one edge of the nut
            label, r_sup, leg, ecc = f"one edge of the {haf:g} in nut", haf / 2, 0.0, haf / 2 - 0.125
            if os.environ.get("OSJ_F12_HOLE", "0") == "1": label += ", plate with its screw hole"
        else:
            label, r_sup, leg = "rounded screw end, 0.5 in contact", 0.25, 0.0
        hs = ([round(ht / float(x), 4) for x in os.environ["OSJ_F12_DIV"].split(",")] if os.environ.get("OSJ_F12_DIV")
              else [float(x) for x in os.environ.get("OSJ_F12_H", "0.15").split(",")])
        for h in hs:
            tag = f"f12_head_{key}_{int(round(h * 1000))}" + ("" if SUP == "design" and kind == "plate" and ht == j.top[2] else f"_{sup}_{int(round(ht * 1000))}" + ("h" if kind == "swivel" and sup in ("nut", "edge") and os.environ.get("OSJ_F12_HOLE", "0") == "1" else ""))
            s = fea.Solid(tag, FEA / tag)
            if sup == "root":
                s.cyl(-Ls, Ls, rs, "STEEL", h)
                if leg:
                    s.vols.append((s.occ.addCone(0, 0, -leg, 0, 0, leg, rs, rs + leg), "STEEL", h / 2))
            elif sup == "nut":
                s.hexprism(-Ls, Ls, haf, "STEEL", h, r_in=j.screw.D / 2)
            elif sup == "edge":                                          # a 1/4 in strip of the nut's top at its +y flat
                s.vols.append((s.occ.addBox(-0.2887 * haf, haf / 2 - 0.25, -Ls, 0.5774 * haf, 0.25, Ls), "STEEL", h))
            else:
                s.cyl(-Ls, Ls, 0.25, "STEEL", h)
            pl = s.occ.addBox(-hw / 2, -hl / 2, 0, hw, hl, ht); pa = s.occ.addBox(-pw / 2, -pd_ / 2, ht, pw, pd_, PAD)
            if j.lugs:                                                   # lugs on edge along the plate, welded to it (bonded)
                lh, lt, gap = j.lugs
                for sgn in (1, -1):
                    s.vols.append((s.occ.addBox(sgn * gap / 2 if sgn > 0 else -gap / 2 - lt, -hl / 2, ht, lt, hl, lh), "STEEL", h))
            rh = 0.0
            if kind == "swivel" and os.environ.get("OSJ_F12_HOLE", "0") == "1":      # a loose head has a hole for the screw's end
                rh = (j.screw.D + j.hole_clear) / 2
                cut = s.occ.addCylinder(0, 0, -1, 0, 0, ht + PAD + 2, rh)
                (pl, pa) = [t[1] for t in s.occ.cut([(3, pl), (3, pa)], [(3, cut)])[0]]
            s.vols.append((pl, "STEEL", h)); s.vols.append((pa, "STEEL", h))
            nn, ne = s.mesh(hmax=2 * h)
            down, area = s.traction(lambda x, y, z: abs(z - ht - PAD) < 1e-6, (0, 0, -1000.0))
            if ecc:                                                      # pressure rising linearly toward the bearing edge: resultant over it
                for n in down:
                    down[n] = down[n] * (1 + 12 * ecc * s.xyz[s.idx[n]][1] / pd_**2)
                tot = sum(v[2] for v in down.values())
                down = {n: v * (-1000.0 / tot) for n, v in down.items()}
            job = s.write([fea.STEEL_EL], lambda x, y, z: abs(z + Ls) < 1e-6, [dict(kind="static", loads=down, iterative=nn > int(os.environ.get("OSJ_ITER_NODES", "150000")))])
            assert s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000"))) == 0
            vm = s.mises(s.field([b for b in s.read_frd(job) if b["name"] == "STRESS"][-1], 6))
            x, y, z = s.xyz[:len(vm)].T; r = np.hypot(x, y)
            if sup == "edge":
                clear = (np.abs(x) > 0.2887 * haf + KO) | (y > haf / 2 + KO) | (y < haf / 2 - 0.25 - KO)
            else:
                clear = r > (r_sup / (0.866 if sup == "nut" else 1.0)) + leg + KO    # outside the weld toe or the hex's corners
            under = (np.abs(z) < 1e-6) & clear & (np.abs(x) < hw / 2 - KO) & (np.abs(y) < hl / 2 - KO)
            top = (np.abs(z - ht - PAD) < 1e-6) & (np.abs(x) < pw / 2 - KO) & (np.abs(y) < pd_ / 2 - KO) & (r > rh + (KO if rh else 0.0))
            under = under & (r > rh + (KO if rh else 0.0))
            su, st_ = float(np.nanmax(vm[under])), float(np.nanmax(vm[top])); sm = max(su, st_)
            arm = pd_ / 2 - r_sup + ecc                                  # strip: pressure beyond the support's edge on the full width
            strip = 6 * (1000.0 / (pw * pd_)) * pw * arm**2 / 2 / (hw * ht**2)
            if j.lugs and "lugs" not in label: label += ", lugs on the plate"
            rows.append(dict(variant=key, head=f"{hw:g} x {hl:g} x {ht:g}", support=label, patch_in=f"{pw:.2f} x {pd_:.2f}", plate_h_in=h, nodes=nn,
                             under_keepout_psi_per_kip=round(su), top_keepout_psi_per_kip=round(st_), max_mpa_per_kip=round(sm * 0.00689476, 2),
                             p995_all_psi_per_kip=round(float(np.nanpercentile(vm[(z >= -1e-6)], 99.5))),
                             first_yield_lb=round(36e3 / sm * 1000, -1), strip_psi_per_kip=round(strip), strip_first_yield_lb=round(36e3 / strip * 1000, -1)))
            print(rows[-1], flush=True)
            merge_rows("fea_head_plate.csv", pd.DataFrame(rows[-1:]), ["variant", "head", "support", "plate_h_in"])        # saved after every run
    print(pd.read_csv(TAB / "fea_head_plate.csv").to_string(index=False))

# %% [markdown]
# ## f2e - C1 cap plate collapse with the nut loose (load on a thin seat)
# As f2's plastic run, but loaded as in f2d: a 0.5 mm elastic seat the nut's size on an elastic-plastic plate and
# pipe stub (A36, 36 ksi, 58 ksi at 20 %). Collapse is read the same way as f2 (deflection 3 times the elastic line),
# with the deflection followed at the seat's inner edge, where it is largest.
# Writes results/tables/fea_cap_collapse_seat.csv and cap_plastic_curve_C1_seat.csv.

# %%
if want("f2e"):
    z0 = 3.0; PAD = 0.5 / 25.4
    SEAT_PL = os.environ.get("OSJ_F2E_SEAT", "plastic") == "plastic"      # default since 2026-11-28: the seat yields with the plate
    rows = []
    # designs from OSJ_F2E_KEYS (default C1); plate mesh sizes, in, from OSJ_F2E_H=0.14,0.085 (the finer run needs a workstation)
    for key in os.environ.get("OSJ_F2E_KEYS", "C1").split(","):
        j = dz.BY_KEY[key]; hole = j.screw.D + j.hole_clear; t = j.cap[1]
        curves = []
        for h in [float(x) for x in os.environ.get("OSJ_F2E_H", "0.14").split(",")]:
            tag = ("" if abs(h - 0.14) < 1e-9 else f"_{int(round(h * 1000))}") + ("_plseat" if SEAT_PL else "")
            s = fea.Solid(f"f2e_seat_{key}_plastic{tag}", FEA / f"f2e_seat_{key}_plastic{tag}")
            s.cyl(0, z0, j.body.OD / 2, "STEEL", min(0.16, 1.4 * h), r_in=j.body.ID / 2)
            s.box(-j.cap[0] / 2, -j.cap[0] / 2, z0, j.cap[0], j.cap[0], t, "STEEL", h, hole_r=hole / 2)
            seat_mat = "STEEL" if SEAT_PL else "BOLT"     # plastic: the seat yields with the plate, as in the SOLIDWORKS part (one body)
            s.cyl(z0 + t, PAD, j.af / 2, seat_mat, min(0.06, h), r_in=hole / 2)          # round seat (pad_d = across flats)
            nn, ne = s.mesh(hmax=0.35 if h >= 0.14 else 0.3)
            ztop = z0 + t + PAD
            top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
            base = lambda x, y, z: abs(z) < 1e-6
            Papp = 0.9 * 36e3 * math.pi / 4 * (j.body.OD**2 - j.body.ID**2)           # below squash of the pipe stub
            ax, _ = s.traction(top, (0, 0, -Papp))
            mon = s.nearest(hole / 2, 0, ztop)        # seat's inner edge: where it deflects most
            job = s.write([fea.STEEL_PL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=BOLT")], base, [dict(kind="plastic", loads=ax)], monitor=mon)
            rc = s.run(job, timeout=1500)
            f, u = np.array(s.monitor_curve(job)).T
            lim = limit3(f, u); k0 = u[0] / f[0]
            rows.append(dict(variant=key, load="seat, nut loose" + (", seat yields" if SEAT_PL else ""), plate_h_in=h, nodes=nn, finished=rc == 0,
                             fe_collapse_lb=None if lim is None else int(round(lim * Papp, -1)),
                             fe_max_load_run_lb=int(round(f[-1] * Papp, -1)), fe_defl_ratio_at_max=round(float(u[-1] / (k0 * f[-1])), 2) if lim is None else None,
                             first_yield_lb=None))
            curves.append(pd.DataFrame(dict(plate_h_in=h, seat="plastic" if SEAT_PL else "elastic", load_lb=f * Papp, defl_in=u)))
            print(rows[-1], flush=True)
        cname = f"cap_plastic_curve_{key}_seat.csv"
        oldc = pd.read_csv(TAB / cname) if (TAB / cname).exists() else pd.DataFrame()
        newc = pd.concat(curves)
        if len(oldc):
            kk = lambda d: d.plate_h_in.round(4).astype(str) + d.seat
            oldc = oldc[~kk(oldc).isin(set(kk(newc)))]
        pd.concat([oldc, newc]).sort_values(["plate_h_in", "seat", "load_lb"]).to_csv(TAB / cname, index=False)
    nr = pd.DataFrame(rows); nr["plate_h_in"] = nr.plate_h_in.round(4)
    old = pd.read_csv(TAB / "fea_cap_collapse_seat.csv"); old["plate_h_in"] = old.plate_h_in.round(4)
    kk = lambda d: d.variant + "|" + d["load"] + "|" + d.plate_h_in.astype(str)
    pd.concat([old[~kk(old).isin(set(kk(nr)))], nr]).sort_values(["variant", "load", "plate_h_in"]).to_csv(TAB / "fea_cap_collapse_seat.csv", index=False)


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
# uniform pressure on the top face. Elastic: center deflection against thin-plate theory p a^4 / (64 D). Plastic:
# A36 bilinear (STEEL_PL), center deflection followed, limit where it is 3 times the elastic line (interpolated).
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
        rim = lambda x, y, z: abs(z - t / 2) < 1e-4 and math.hypot(x, y) < 1e-4    # the side face: its center of mass is on the axis at mid-thickness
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
        rows.append(dict(case="f9 clamped plate", mesh_h_in=h, nodes=nn, center_defl_per_100psi_in=w_fe, thin_plate_theory_in=w_th,
                         limit_pressure_psi=None if lim is None else round(lim, 1), tresca_limit_psi=round(p_tr, 1), finished=rc == 0))
        pd.DataFrame(dict(mesh_h_in=h, pressure_psi=f * pmax, center_defl_in=u)).to_csv(TAB / f"plate_plastic_curve_{tag}.csv", index=False)
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(TAB / "fea_plate_benchmark.csv", index=False)



# %% [markdown]
# ## f6e - X1 and X2 base plates: plastic collapse
# The f6c model (hex nut through the plate, held along its bore, load on the plate's underside) with plate and nut
# elastic-plastic (A36 bilinear; one body, so the nut yields with the plate, as the SOLIDWORKS part does). The
# deflection of a top corner of the plate is followed; collapse where it is 3 times the elastic line.
# Mesh factors from OSJ_F6E_F (default 1.0; 1.5 and 2.0 are workstation runs), designs from OSJ_F6E_KEYS.
# Writes results/tables/fea_recess_base_collapse.csv.

# %%
if want("f6e"):
    rows = []
    for key in os.environ.get("OSJ_F6E_KEYS", "X1,X2").split(","):
        j = dz.BY_KEY[key]; b, t = j.base
        zn0 = t + dz.RECESS_PROUD - j.nut_h
        for f in [float(x) for x in os.environ.get("OSJ_F6E_F", "1.0").split(",")]:
            h = min(t / 2.5, 0.14) / f
            tag = f"f6e_recess_{key}_{int(round(f * 10))}"
            s = fea.Solid(tag, FEA / tag)
            s.box(-b / 2, -b / 2, 0.0, b, b, t, "STEEL", h, hole_hex_af=j.af)
            s.hexprism(zn0, j.nut_h, j.af, "STEEL", h, r_in=(j.screw.D + 0.2 / 25.4) / 2)
            nn, ne = s.mesh(hmax=0.25 / f)
            bore = lambda x, y, z, zm=zn0 + j.nut_h / 2: math.hypot(x, y) < 1e-3 and abs(z - zm) < 1e-3
            under = lambda x, y, z: abs(z) < 1e-6
            Pmax = 60e3 if key == "X1" else 120e3
            up, _ = s.traction(under, (0, 0, Pmax))
            mon = s.nearest(b / 2, b / 2, t)
            job = s.write([fea.STEEL_PL], bore, [dict(kind="plastic", loads=up)], monitor=mon)
            rc = s.run(job, timeout=1500)
            ff, u = np.array(s.monitor_curve(job)).T
            lim = limit3(ff, u)
            rows.append(dict(variant=key, mesh_factor=f, plate_h_in=round(h, 4), nodes=nn, finished=rc == 0,
                             collapse_lb=None if lim is None else int(round(lim * Pmax, -1)), max_load_run_lb=int(round(ff[-1] * Pmax, -1)),
                             elastic_corner_defl_per_kip_in=float(u[0] / (ff[0] * Pmax) * 1000)))
            pd.DataFrame(dict(load_lb=ff * Pmax, corner_defl_in=u)).to_csv(TAB / f"recess_plastic_curve_{key}_{int(round(f * 10))}.csv", index=False)
            print(rows[-1], flush=True)
    print(merge_rows("fea_recess_base_collapse.csv", pd.DataFrame(rows), ["variant", "mesh_factor"]).to_string(index=False))


# %% [markdown]
# ## f5t - TS (telescoping tall build) at full extension, everything bonded: elastic buckling
# Outer 2-1/2 in pipe 60 in, inner 2 in pipe lapped 30 in and standing 28 in above it, the lap's gap filled (bonded),
# cap plate, nut, screw at its root diameter, head plate. Base fixed, head free. This is an upper bound for the real
# jack, whose telescope has clearance and a pin. Compared with the stepped-beam eigenvalue. Mesh from OSJ_F5T_H
# (default 0.35 in; a workstation run). Writes results/tables/fea_ts_buckling.csv.

# %%
def ts_segments(j):
    """[(length, EI)] from the base up for the bonded TS model."""
    o, i = j.body, j.tele["inner"]; lap, ext = j.tele["lap"], j.tele["ext"]
    I = lambda od, idd: math.pi / 64 * (od**4 - idd**4)
    EIo, EIi = E_STEEL * I(o.OD, o.ID), E_STEEL * I(i.OD, i.ID)
    EIlap = E_STEEL * I(o.OD, i.ID)
    return [(j.base[1] + j.body_len - lap, EIo), (lap, EIlap), (ext + j.cap[1], EIi), (j.nut_h, E_STEEL * math.pi / 64 * j.af**4),
            (j.h_screw - j.nut_h, E_STEEL * j.screw.I_root), (j.top[2], 50 * EIo)]


if want("f5t"):
    j = dz.BY_KEY["TS"]; o, inn = j.body, j.tele["inner"]; lap, ext = j.tele["lap"], j.tele["ext"]
    h = float(os.environ.get("OSJ_F5T_H", "0.35"))
    s = fea.Solid("f5t_buckle_TS", FEA / "f5t_buckle_TS")
    z = 0.0
    s.box(-j.base[0] / 2, -j.base[0] / 2, z, j.base[0], j.base[0], j.base[1], "STEEL", h); z += j.base[1]
    s.cyl(z, j.body_len - lap, o.OD / 2, "STEEL", h, r_in=o.ID / 2)
    s.cyl(z + j.body_len - lap, lap, o.OD / 2, "STEEL", h, r_in=inn.ID / 2)          # lap: outer wall, filled gap and inner wall as one
    z += j.body_len
    s.cyl(z, ext, inn.OD / 2, "STEEL", h, r_in=inn.ID / 2); z += ext
    s.box(-j.cap[0] / 2, -j.cap[0] / 2, z, j.cap[0], j.cap[0], j.cap[1], "STEEL", h); z += j.cap[1]
    s.cyl(z, j.nut_h, j.af / 2, "STEEL", min(h, 0.25))
    s.cyl(z + j.nut_h, j.h_screw - j.nut_h, j.screw.d_minor / 2, "STEEL", min(h, 0.2)); z += j.h_screw
    s.box(-j.top[1] / 2, -j.top[1] / 2, z, j.top[1], j.top[1], j.top[2], "STEEL", h); z += j.top[2]
    nn, ne = s.mesh(hmax=1.3 * h)
    ax, _ = s.traction(lambda x, y, zz, zt=z: abs(zz - zt) < 1e-6, (0, 0, -1000.0))
    job = s.write([fea.STEEL_EL], lambda x, y, zz: abs(zz) < 1e-6, [dict(kind="buckle", loads=ax, nmodes=2)])
    rc = s.run(job)
    bf = s.buckling_factors(job) if rc == 0 else [float("nan")]
    beam = ck.stepped_cantilever_pcr(ts_segments(j), n=120)
    row = dict(variant="TS", height_in=round(z, 1), mesh_h_in=h, nodes=nn, solid_fe_pcr_lb=round(bf[0] * 1000), beam_fe_pcr_lb=round(beam), finished=rc == 0)
    pd.DataFrame([row]).to_csv(TAB / "fea_ts_buckling.csv", index=False); print(row)


# %% [markdown]
# ## f10 - C1 cap plate under a loose nut, with contact
# The pipe stub and cap plate of f2d, but the nut is its own body (1 in of the hex coupling nut) resting on the plate:
# surface-to-surface contact, no tension, friction 0.2. The nut's top face is held sideways (the screw) and carries the
# load. Reports the same plate stress measures as f2d, per kip, at OSJ_F10_LB (default 5,000 lb), so the thin-seat
# stand-in of f2d can be judged. Mesh from OSJ_F10_H. Writes results/tables/fea_cap_plate_contact.csv.

# %%
if want("f10"):
    import gmsh
    j = dz.BY_KEY["C1"]; hole = j.screw.D + j.hole_clear
    KO = 3.0 / 25.4; z0 = 3.0; t = j.cap[1]; NUT = 1.0
    P = float(os.environ.get("OSJ_F10_LB", "5000"))
    rows = []
    for h in [float(x) for x in os.environ.get("OSJ_F10_H", "0.14").split(",")]:
        tag = f"f10_contact_C1_{int(round(h * 1000))}"
        s = fea.Solid(tag, FEA / tag)
        s.cyl(0, z0, j.body.OD / 2, "STEEL", min(0.16, 1.4 * h), r_in=j.body.ID / 2)
        s.box(-j.cap[0] / 2, -j.cap[0] / 2, z0, j.cap[0], j.cap[0], t, "STEEL", h, hole_r=hole / 2)
        s.hexprism(z0 + t, NUT, j.af, "NUT", min(h, 0.1), r_in=hole / 2)
        nn, ne = s.mesh(hmax=0.3)
        iface = [tg for d, tg in gmsh.model.getEntities(2)
                 if abs(gmsh.model.occ.getCenterOfMass(2, tg)[2] - (z0 + t)) < 1e-6 and gmsh.model.getBoundingBox(2, tg)[3] < 0.9 * j.af]
        master, slave = s.split(iface, {"NUT"})
        ztop = z0 + t + NUT
        top = lambda x, y, z, zt=ztop: abs(z - zt) < 1e-6
        ax, _ = s.traction(top, (0, 0, -P))
        hold = "*BOUNDARY\n" + "\n".join(f"{n}, 1, 2" for n in s.surf_nodes(top))
        extra = s.contact_cards(master, slave, k=1.0e8, mu=0.2) + "\n" + hold
        job = s.write([fea.STEEL_EL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=NUT")], lambda x, y, z: abs(z) < 1e-6,
                      [dict(kind="nl", loads=ax)], extra=extra)
        rc = s.run(job, timeout=1500)
        row = dict(variant="C1", plate_h_in=h, nodes=nn, load_lb=P, finished=rc == 0)
        if rc == 0:
            b = [blk for blk in s.read_frd(job) if blk["name"] == "STRESS"]; S = s.field(b[-1], 6); vm = s.mises(S) * 1000.0 / P          # per kip, last increment
            x, y, z = s.xyz.T; r = np.hypot(x, y)
            inplate = (z >= z0 - 1e-6) & (z <= z0 + t + 1e-6) & (r > hole / 2 - 1e-6)
            inplate[len(x) - len(s.dup):] = False                                             # the copies belong to the nut
            d_junc = np.minimum(np.hypot(r - j.body.OD / 2, z - z0), np.hypot(r - j.body.ID / 2, z - z0))
            clear = (d_junc > KO) & (r - hole / 2 > KO)
            under = inplate & (np.abs(z - z0) < 1e-6) & ((r > j.body.OD / 2) | (r < j.body.ID / 2))
            um = float(np.nanmax(vm[under & clear]))
            row.update(under_max_keepout_psi_per_kip=round(um), under_max_keepout_mpa_per_kip=round(um * 0.00689476, 2),
                       p995_all_psi_per_kip=round(float(np.nanpercentile(vm[inplate], 99.5))), first_yield_lb=round(36e3 / um * 1000, -1))
        rows.append(row); print(row, flush=True)
    print(merge_rows("fea_cap_plate_contact.csv", pd.DataFrame(rows), ["variant", "plate_h_in"]).to_string(index=False))


# %% [markdown]
# ## f13 - the pin joint of the telescoping jack (TS)
# The inner pipe hangs its load on a 5/8 in pin through both pipes. Model: a quarter (two symmetry planes through the
# pin's axis and the pipes' axis) of a 4.5 in stub of each pipe and the pin, all elastic-plastic (36 ksi; the pin is
# A307, which has no specified yield, so this is on the low side for it). The pin fits its holes with no clearance and
# is in contact with them (friction 0.2); the pipes do not touch each other (their 0.047 in annular gap is modeled).
# Outer stub fixed below, load on top of the inner stub, raised to 24,000 lb in steps of 1,200 lb. Read: the elastic stiffness, and the
# load where the inner pipe's drop reaches 3 times the elastic line (margin only). The closed-form checks (pin double
# shear, bearing in the holes) stay the rating. Mesh from OSJ_F13_H. Writes results/tables/fea_ts_pin.csv.

# %%
if want("f13"):
    import gmsh
    j = dz.BY_KEY["TS"]; po, pi_ = j.body, j.tele["inner"]; rp = j.tele["pin_d"] / 2
    Pmax = 24e3; rows = []
    chk = {r["mode"]: r for r in dz.evaluate(j, dz.design_site(j))}
    for h in [float(x) for x in os.environ.get("OSJ_F13_H", "0.08").split(",")]:
        tag = f"f13_ts_pin_{int(round(h * 1000))}"
        s = fea.Solid(tag, FEA / tag); occ = s.occ
        def quarter(v):
            return occ.intersect([(3, v)], [(3, occ.addBox(0, 0, -10, 10, 10, 20))])[0][0][1]
        def tube(z0, L, p):
            return occ.cut([(3, occ.addCylinder(0, 0, z0, 0, 0, L, p.OD / 2))], [(3, occ.addCylinder(0, 0, z0, 0, 0, L, p.ID / 2))])[0][0][1]
        pin = quarter(occ.addCylinder(0, 0, 0, po.OD / 2 + 0.375, 0, 0, rp))
        outer = occ.cut([(3, quarter(tube(-3.0, 4.5, po)))], [(3, pin)], removeTool=False)[0][0][1]
        inner = occ.cut([(3, quarter(tube(-1.5, 4.5, pi_)))], [(3, pin)], removeTool=False)[0][0][1]
        s.vols += [(outer, "STEEL", h), (inner, "STEEL", h), (pin, "PIN", h)]
        nn, ne = s.mesh(hmax=3 * h)
        lat = [tg for d, tg in gmsh.model.getEntities(2)
               if (lambda b: b[4] < rp + 1e-4 and b[5] < rp + 1e-4 and b[2] > -rp - 1e-4 and b[4] > 0.5 * rp)(gmsh.model.getBoundingBox(2, tg))]
        master, slave = s.split(lat, {"PIN"})
        top = lambda x, y, z: abs(z - 3.0) < 1e-6
        ax, _ = s.traction(top, (0, 0, -Pmax / 4))
        sym = "*BOUNDARY\n" + "\n".join([f"{int(n)}, 1, 1" for n, c in zip(s.nid, s.xyz) if abs(c[0]) < 1e-6] +
                                          [f"{int(n)}, 2, 2" for n, c in zip(s.nid, s.xyz) if abs(c[1]) < 1e-6])
        mon = s.nearest((pi_.OD + pi_.ID) / 4, 0.0, 3.0)
        job = s.write([fea.STEEL_PL, fea.STEEL_PL.replace("NAME=STEEL", "NAME=PIN")], lambda x, y, z: abs(z + 3.0) < 1e-6,
                      [dict(kind="plastic", loads=ax)], monitor=mon, extra=s.contact_cards(master, slave, k=1.0e8, mu=0.2) + "\n" + sym)
        rc = s.run(job, timeout=3000)
        cur = s.monitor_curve(job)
        row = dict(variant="TS", mesh_h_in=h, nodes=nn, contact_faces=len(master), finished=rc == 0)
        if len(cur) > 1:
            ff, u = np.array(cur).T; lim = limit3(ff, u)
            row.update(drop_per_kip_in=float(u[0] / (ff[0] * Pmax) * 1000), collapse_lb=None if lim is None else int(round(lim * Pmax, -1)),
                       max_load_run_lb=int(round(ff[-1] * Pmax, -1)),
                       pin_shear_allow_lb=round(chk["telescope: pin double shear"]["allowable"]), pin_shear_nominal_lb=round(chk["telescope: pin double shear"]["nominal"]),
                       bearing_inner_allow_lb=round(chk["telescope: pin bearing in inner pipe holes"]["allowable"]))
            pd.DataFrame(dict(load_lb=ff * Pmax, drop_in=u)).to_csv(TAB / f"ts_pin_curve_{int(round(h * 1000))}.csv", index=False)
        rows.append(row); print(row, flush=True)
    print(merge_rows("fea_ts_pin.csv", pd.DataFrame(rows), ["variant", "mesh_h_in"]).to_string(index=False))


# %% [markdown]
# ## f11 - rocking of the screw between the nut seat and the beam (free-standing check)
# The closed-form free-standing rating (`designs.sway_tip_angle`) says the stack tips by the screw rocking on two
# no-tension seats: the nut on the cap plate and the head plate under the beam. Here that link is modeled: pipe stub
# and cap plate (fixed below), the nut, screw (root diameter, elastic-plastic) and head plate as a second body, and a
# rigid level platen for the beam. Contact nut / cap plate: steel, friction 0.3. Contact head / platen: the wood's
# bearing stiffness (linear, no tension), friction 0.3. The formula caps the wood pressure at its crushing value; this
# model does not (a capped pressure law did not converge in CalculiX 2.21), so where the wood would crush the model
# tips later than the formula. Step 1 puts the load on
# the platen; step 2 moves the platen sideways. The sideways force needed falls to zero where the stack tips. Large
# displacements on. Designs from OSJ_F11_KEYS, loads from OSJ_F11_LB, mesh from OSJ_F11_H.
# With OSJ_F11_SLOPE (degrees) step 2 instead tilts the beam along its length to that slope with the stack held
# upright and the steel elastic, and the largest von Mises stress in the screw between the nut and the head (3 mm
# clear of both) is read against the slope: the slope a welded head can follow before the screw first yields.
# The screw is bonded into its nut and its head, so those two corners are sharp and the largest stress near them
# grows as the mesh is refined. A nominal reading beside it (`*_nominal_*`) fits the axial stress and the bending
# gradient over seven thin slices of the free screw, at least a radius from either corner, and carries the
# extreme-fiber stress along the screw (linear, as the moment is) to the nut's top face and to the head; this is the
# stress of beam theory, the one the hand checks use. OSJ_F11_REREAD=1 reads results already on disk again.
# Where the beam turns sets how far its underside slides over the head, and so the side push: OSJ_F11_PIVOT=<height>
# turns it about a line that height (in) above its underside (0: the underside, no slide; 2.75: a 4x6's axis); the
# default is 0.3 in above the 1 in wood layer. Rocker diagnostics: OSJ_F11_PIVOT=bar turns the beam about the bar's axis (no side push on the head),
# OSJ_F11_HEAD_MU sets the friction between the head and the wood alone; the table gains the platen's side force and
# the bar's shift against the pipe at the end of the tilt. Slope runs also read the wood just above the head: its
# largest pressure (nodal stress, so it overshoots near the head's edge) against its crushing value, and the slope at
# which it reaches it. Without OSJ_F11_SLOPE, a rocker build is pushed sideways across the beam, where the bar
# bears along its 3 in length and the rocker does not turn (the formula column uses that direction too).
# OSJ_F11_WOOD sets the wood under the beam: columns (default; 1 in of separate square columns that crush at the
# wood's bearing strength), columns_elastic (the same columns kept elastic, so a push shears them without crushing)
# or linear (no columns: the head bears on the platen with the wood's linear bearing stiffness), or beam (one solid
# piece of the beam, OSJ_F11_BEAM_D deep (default: twice the pivot's height, so the beam turns about its mid-depth)
# and OSJ_F11_BEAM_EXT beyond each end of the head, orthotropic and elastic,
# grain along the beam, the platen on its top face: the wood spreads the load as a beam does and cannot crush).
# Each slope run also gives the largest screw reading over the run and how far it falls after it (a dry bar may
# stick, then slip), and writes its per-increment curve to results/fea/<case>/slope_curve.csv. OSJ_F11_RUN=<label>
# gives a check run (finer increments, say) its own folder and its own table row.
# Writes results/tables/fea_slope.csv.
# Writes results/tables/fea_rocking.csv.

# %%
def BY_KEY_SEAT_W(j):
    """Width (across the beam) of the welded head plate under a rocker: the base build's head plate."""
    return dz.BY_KEY[j.key[:-1]].top[1]


if want("f11"):
    import gmsh, re, dataclasses
    site = dz.Site()
    rows = []
    for key in os.environ.get("OSJ_F11_KEYS", "C1").split(","):
        j = dz.BY_KEY[key]; hole = j.screw.D + j.hole_clear
        site = dz.design_site(j)                                      # a 4x beam, or one 2x on edge for the joist jacks
        lay = dz.layout(j, site, "mean")
        Htot = sum(it["L"] for it in lay if "L" in it)
        hb = [it for it in lay if it["name"] == "head/beam"][0]
        for P in [float(x) for x in os.environ.get("OSJ_F11_LB", "9000").split(",")]:
            h = float(os.environ.get("OSJ_F11_H", "0.2"))
            jt = dataclasses.replace(j, top=("plate",) + j.top[1:]) if j.rocker else j     # rocking here is across the beam, where the rocker does not turn
            ang, pair = dz.sway_tip_angle(jt, site, P)
            d_cf = math.tan(math.radians(ang)) * Htot
            wood = os.environ.get("OSJ_F11_WOOD", "columns")          # columns: the wood can crush; columns_elastic: same columns, no crushing; linear: no columns
            assert wood in ("columns", "columns_elastic", "linear", "beam"), wood
            _pv = os.environ.get("OSJ_F11_PIVOT", "beam")
            BEAM_D = float(os.environ.get("OSJ_F11_BEAM_D", str(2 * float(_pv)) if _pv not in ("beam", "bar", "0") else str(site.beam["t"]))); BEAM_EXT = float(os.environ.get("OSJ_F11_BEAM_EXT", "3.0"))   # solid beam: its depth, and its length beyond each end of the head
            hc = 1.0 if wood in ("columns", "columns_elastic") else BEAM_D if wood == "beam" else 0.0   # height of the wood layer (the beam's depth for a solid beam)
            run = os.environ.get("OSJ_F11_RUN", "")                   # label for a variant run (own folder, curve and table row)
            mu = float(os.environ.get("OSJ_F11_MU", "0.3")); inc = float(os.environ.get("OSJ_F11_INC", "0.015"))
            elastic = os.environ.get("OSJ_F11_MAT", "plastic") == "elastic"      # steel kept elastic: separates yielding from contact trouble
            slope = float(os.environ.get("OSJ_F11_SLOPE", "0"))       # deg: step 2 tilts the beam along its length instead of pushing it sideways
            sfx = ("_beam" if wood == "beam" else "_col" if hc else "") + ("el" if wood == "columns_elastic" else "") + (f"_{run}" if run else "") + ("_slope" if slope else "") + \
                  ("" if os.environ.get("OSJ_F11_PIVOT", "beam") == "beam" else "_pv" + os.environ["OSJ_F11_PIVOT"].replace(".", "p")) + \
                  (f"_hm{int(round(100 * float(os.environ['OSJ_F11_HEAD_MU'])))}" if "OSJ_F11_HEAD_MU" in os.environ else "") + \
                  (f"_mu{int(round(100 * float(os.environ.get('OSJ_F11_PIN_MU', dz.ROCKER_MU['greased']))))}" if j.rocker else "")
            tag = f"f11_rock_{key}_{int(P)}_{int(round(h * 1000))}" + sfx
            s = fea.Solid(tag, FEA / tag)
            ht = j.top[2]; hl = j.head_len; hw = j.top[1]; bw = site.beam["w"]
            rk = j.rocker; rec = bool(j.recess)
            loose = rec or j.head_nut > 0 or os.environ.get("OSJ_F11_HEAD", "") == "loose"   # the head plate sits on a nut with contact; welded otherwise
            haf = j.head_af if (rec or j.head_nut > 0) else j.af          # the nut under a loose head: the build's own, or (option on a welded build) as wide as its jacking nut
            BTN = float(os.environ.get("OSJ_F11_BUTTON", "0")) if loose else 0.0   # option: a round button of this diameter on the nut, so the plate bears near the center
            BTN_H = 0.125
            if rec:     # low-gap build: the nut is welded through the base plate and the screw stands up out of it; the base plate's
                        # underside is held (stiffer than a pad, so the screw's bending is not understated). A wrench nut is welded
                        # on the screw's top and the head plate sits loose on it.
                z0 = 0.0; t = j.base[1]; zc = t + dz.RECESS_PROUD; zh = zc + j.h_screw      # zc: top of the nut; zh: top of the wrench nut
                rn = j.af / math.cos(math.radians(30)) / 2                                    # the nut as a round sleeve through the plate
                s.box(-j.base[0] / 2, -j.base[0] / 2, 0.0, j.base[0], j.base[0], t, "STEEL", h, hole_r=rn)
                s.cyl(0.0, zc, rn, "NUT", h, r_in=j.screw.d_minor / 2)
                s.cyl(0.0, zh, j.screw.d_minor / 2, "NUT", min(h, 0.15))
                s.hexprism(zh - j.wrench_h, j.wrench_h, j.head_af, "NUT", h, r_in=j.screw.d_minor / 2)
                za_f, zb_f = zc, zh - j.wrench_h                                              # the free screw: nut top to wrench nut
                PADB = os.environ.get("OSJ_F11_BASE", "held") == "pad"                        # the base plate on its wood pad (contact, can lift) instead of held
                if PADB:
                    bp = [it for it in lay if it["name"] == "base plate/wood pad"][0]; tp = kit.PAD_A.layers[0].t * int(os.environ.get("OSJ_F11_PAD_LAYERS", "1")); rp = dz.pad_hole_d(j) / 2   # one 2x flat, or two
                    assert rp > rn + 0.02, "the pad's hole must clear the nut"
                    s.box(-j.base[0] / 2 - 1.0, -j.base[0] / 2 - 1.0, -tp, j.base[0] + 2.0, j.base[0] + 2.0, tp, "PADW", 1.5 * h, hole_r=rp)
            else:
                PADB = os.environ.get("OSJ_F11_BASE", "held") == "pad"   # option: the whole body on its base plate on the wood pad, not a 2 in stub held at its foot
                if PADB:
                    bp = [it for it in lay if it["name"] == "base plate/wood pad"][0]; tp = kit.PAD_A.layers[0].t * int(os.environ.get("OSJ_F11_PAD_LAYERS", "1"))
                    tb = j.base[1]; Lb = [it for it in lay if it["name"] == "body"][0]["L"]; z0 = tb + Lb
                    s.box(-j.base[0] / 2 - 1.0, -j.base[0] / 2 - 1.0, -tp, j.base[0] + 2.0, j.base[0] + 2.0, tp, "PADW", 1.5 * h)
                    s.box(-j.base[0] / 2, -j.base[0] / 2, 0.0, j.base[0], j.base[0], tb, "STEEL", 1.5 * h)
                    s.cyl(tb, Lb, j.body.OD / 2, "STEEL", 2.0 * h, r_in=j.body.ID / 2)
                else:
                    z0 = 2.0
                    s.cyl(0, z0, j.body.OD / 2, "STEEL", 1.5 * h, r_in=j.body.ID / 2)
                t = j.cap[1]; zc = z0 + t; zh = zc + j.h_screw
                s.box(-j.cap[0] / 2, -j.cap[0] / 2, z0, j.cap[0], j.cap[0], t, "STEEL", h, hole_r=hole / 2)
                s.hexprism(zc, j.nut_h, j.af, "NUT", h, r_in=j.screw.d_minor / 2)
                s.cyl(z0 - 0.5, 0.5 + t + j.h_screw, j.screw.d_minor / 2, "NUT", min(h, 0.15))
                za_f, zb_f = zc + j.nut_h, zh
                if loose:      # the head not welded but loose on a nut welded to the screw's top: the build's head nut (J1L, J1-CL), or the option on a welded build
                    LNUT = j.head_nut if j.head_nut > 0 else float(os.environ.get("OSJ_F11_HEAD_NUT_H", "0.5"))
                    s.hexprism(zh - LNUT, LNUT, haf, "NUT", h, r_in=j.screw.d_minor / 2); zb_f = zh - LNUT
            if rk:      # rocker head: welded head plate, half pipe on it, bar under a loose top plate; rocking line along x (across the beam)
                occ = s.occ; hr = min(h, max(0.06, h / 5)); st_t, Lr = rk["seat_t"], rk["len"]
                Ro_, Ri_, Rb_ = rk["pipe"].OD / 2, rk["pipe"].ID / 2, rk["bar_d"] / 2
                zp = zh + st_t + Ro_ - 0.01                           # pipe center: the pipe set 0.01 in into the head plate
                ring = occ.cut([(3, occ.addCylinder(-Lr / 2, 0, zp, Lr, 0, 0, Ro_))], [(3, occ.addCylinder(-Lr, 0, zp, 2 * Lr, 0, 0, Ri_))])[0][0][1]
                ring = occ.intersect([(3, ring)], [(3, occ.addBox(-Lr, -2, zp - 2, 2 * Lr, 4, 2))])[0][0][1]
                sw_ = BY_KEY_SEAT_W(j)
                seat = occ.cut([(3, occ.addBox(-sw_ / 2, -rk["seat_len"] / 2, zh, sw_, rk["seat_len"], st_t))], [(3, ring)], removeTool=False)[0][0][1]
                zb_ = zp - (Ri_ - Rb_) + 5e-5                         # bar center, resting in the bottom of the pipe
                bar = occ.addCylinder(-Lr / 2, 0, zb_, Lr, 0, 0, Rb_)
                ztp = zb_ + Rb_ - 0.05                                # underside of the top plate: the bar set 0.05 in into it (its welds)
                top_ = occ.cut([(3, occ.addBox(-hw / 2, -hl / 2, ztp, hw, hl, ht))], [(3, bar)], removeTool=False)[0][0][1]
                s.vols += [(seat, "NUT", 1.5 * h), (ring, "NUT", hr), (bar, "PIN", hr), (top_, "NUT", 1.5 * h)]
                zt_ = ztp + ht
            else:
                zhp = zh + (BTN_H if BTN else 0.0)                   # underside of the head plate
                if BTN:
                    s.cyl(zh, BTN_H, BTN / 2, "NUT", min(h, 0.1))
                s.vols.append((s.occ.addBox(-hw / 2, -hl / 2, zhp, hw, hl, ht), "HEAD" if loose else "NUT", 1.5 * h))
                zt_ = zhp + ht
                if j.lugs:                                            # channel head: a lug each side of the joist, along it
                    lh, lt, lg = j.lugs
                    for sg in (-1, 1):
                        s.vols.append((s.occ.addBox(sg * (lg / 2 + lt / 2) - lt / 2, -hl / 2, zt_, lt, hl, lh), "NUT", 1.5 * h))
            ext = BEAM_EXT if wood == "beam" else 0.25               # the wood and the platen beyond each end of the head
            if wood == "beam":                                        # one solid piece of the beam, grain along y, elastic and orthotropic: it spreads the load as wood does and cannot crush
                fill = 1.0
                s.vols.append((s.occ.addBox(-bw / 2, -hl / 2 - ext, zt_, bw, hl + 2 * ext, hc), "WOOD", float(os.environ.get("OSJ_F11_BEAM_H", str(max(2 * h, 0.35))))))
            elif hc:                                                  # separate square wood columns, free to bulge sideways
                pc, gap = 0.5, 0.04
                nx, ny = int(round(bw / pc)), int(round((hl + 0.5) / pc))
                fill = (bw / nx - gap) * ((hl + 0.5) / ny - gap) / (bw / nx * (hl + 0.5) / ny)      # the gaps carry nothing
                for a in range(nx):
                    for b in range(ny):
                        s.vols.append((s.occ.addBox(-bw / 2 + a * bw / nx + gap / 2, -hl / 2 - 0.25 + b * (hl + 0.5) / ny + gap / 2, zt_,
                                                    bw / nx - gap, (hl + 0.5) / ny - gap, hc), "WOOD", max(h, 0.25)))
            s.vols.append((s.occ.addBox(-bw / 2, -hl / 2 - ext, zt_ + hc, bw, hl + 2 * ext, 0.3), "PLAT", 2.5 * h))
            nn, ne = s.mesh(hmax=0.4)
            com = lambda tg: gmsh.model.occ.getCenterOfMass(2, tg); bb = lambda tg: gmsh.model.getBoundingBox(2, tg)
            i1 = [tg for d, tg in gmsh.model.getEntities(2) if abs(com(tg)[2] - zc) < 1e-6 and abs(bb(tg)[5] - bb(tg)[2]) < 1e-6 and bb(tg)[3] < j.cap[0] / 2 - 1e-3]
            i2 = [tg for d, tg in gmsh.model.getEntities(2) if abs(com(tg)[2] - zt_) < 1e-6 and abs(bb(tg)[5] - bb(tg)[2]) < 1e-6
                  and bb(tg)[3] < bw / 2 + 1e-3 and bb(tg)[4] < hl / 2 + 1e-3]
            if not rec:
                m1, s1 = s.split(i1, {"NUT"})
            m2, s2 = s.split(i2, {"PLAT", "WOOD"} & set(s.elems))         # m2: head top faces, s2: platen or wood faces
            if loose:                                                 # the loose head plate on the nut and the screw's end, or on the button
                rw = (BTN / 2 if BTN else haf / math.cos(math.radians(30)) / 2) + 1e-3
                i4 = [tg for d, tg in gmsh.model.getEntities(2) if abs(com(tg)[2] - zhp) < 1e-6 and abs(bb(tg)[5] - bb(tg)[2]) < 1e-6
                      and bb(tg)[3] < rw and bb(tg)[4] < rw and bb(tg)[0] > -rw and bb(tg)[1] > -rw]
                assert i4, "no face between the wrench nut and the head plate"
                m4, s4 = s.split(i4, {"HEAD"})                        # m4: nut and screw top; s4: head plate underside
            if PADB:
                if PADB:
                    i5 = [tg for d, tg in gmsh.model.getEntities(2) if abs(com(tg)[2]) < 1e-6 and abs(bb(tg)[5] - bb(tg)[2]) < 1e-6
                          and max(abs(bb(tg)[0]), abs(bb(tg)[3]), abs(bb(tg)[1]), abs(bb(tg)[4])) < j.base[0] / 2 + 1e-3]
                    assert i5, "no face between the base plate and the pad"
                    m5, s5 = s.split(i5, {"PADW"})                    # m5: base plate underside; s5: pad top
            plat = sorted({int(v) for v in s.elems["PLAT"][1].ravel()})
            R, Q = int(s.nid.max()) + 1, int(s.nid.max()) + 2
            pivot = os.environ.get("OSJ_F11_PIVOT", "beam")          # where the beam turns: "beam" (default, 0.3 in above the wood layer),
            if rk and pivot == "bar":                                 # "bar" (the rocker's bar: no side push), or a height in inches
                zR = zb_                                              # above the beam's underside (0: the underside; 2.75: a 4x6's axis)
            elif pivot not in ("beam", "bar"):
                zR = zt_ + float(pivot)
            else:
                zR = zt_ + hc + 0.3
            s.xyz = np.vstack([s.xyz, [[0, 0, zR], [0, 0, zR]]]); s.nid = np.concatenate([s.nid, [R, Q]])
            s.idx = {int(tg): i for i, tg in enumerate(s.nid)}
            wk = [s.nearest(j.af / 2, 0, zc + j.nut_h / 2), s.nearest(-j.af / 2, 0, zc + j.nut_h / 2)]
            e0 = ne + 1
            extra = "\n".join([
                *([] if rec else [s.contact_cards(m1, s1, k=1.0e7, mu=mu, name="C1", stick=2.0e5)]),
                *([s.contact_cards(s4, m4, k=1.0e7, mu=float(os.environ.get("OSJ_F11_SEAT_MU", mu)), name="C4", stick=2.0e5)] if loose else []),   # head plate on its nut or button
                s.contact_cards(s2, m2, k=1.0e6 if hc else hb["ks"], mu=float(os.environ.get("OSJ_F11_HEAD_MU", mu)), name="C2",
                                stick=1.0e5 if hc else hb["ks"]),      # slave: head top; master: platen
                "*NSET, NSET=PLAT"] + [", ".join(str(v) for v in plat[i:i + 12]) for i in range(0, len(plat), 12)] + [
                f"*NSET, NSET=NREF\n{R}", f"*NSET, NSET=NROT\n{Q}", f"*RIGID BODY, NSET=PLAT, REF NODE={R}, ROT NODE={Q}",
                f"*BOUNDARY\n{Q}, 1, 3\n{R}, 1, 2",
                f"*ELEMENT, TYPE=SPRING1, ELSET=WKX\n{e0}, {wk[0]}\n{e0 + 1}, {wk[1]}", "*SPRING, ELSET=WKX\n1\n20.",
                f"*ELEMENT, TYPE=SPRING1, ELSET=WKY\n{e0 + 2}, {wk[0]}\n{e0 + 3}, {wk[1]}", "*SPRING, ELSET=WKY\n2\n20."])
            if rk:      # the bar on the inside of the half pipe, with the friction of the pin
                def lateral(r, zc_):
                    out = []
                    for d_, tg in gmsh.model.getEntities(2):
                        try:
                            if gmsh.model.getType(2, tg) != "Cylinder": continue
                        except Exception: continue
                        b_ = gmsh.model.getBoundingBox(2, tg)
                        if abs((b_[4] - b_[1]) / 2 - r) < 3e-3 and abs(b_[2] - (zc_ - r)) < 3e-3 and b_[3] - b_[0] > 0.5: out.append(tg)
                    return out
                pm, ps = s.faces(lateral(Ri_, zp)), s.faces(lateral(Rb_, zb_))
                assert pm and ps, (len(pm), len(ps))
                mu_r = float(os.environ.get("OSJ_F11_PIN_MU", str(dz.ROCKER_MU["greased"])))
                wt = [s.nearest(hw / 2, 0, zt_ - ht / 2), s.nearest(-hw / 2, 0, zt_ - ht / 2)]
                extra += "\n" + s.contact_cards(pm, ps, k=2.0e8, mu=mu_r, name="C3", stick=2.0e6) + "\n" + "\n".join([
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTX\n{e0 + 4}, {wt[0]}\n{e0 + 5}, {wt[1]}", "*SPRING, ELSET=WTX\n1\n20.",
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTY\n{e0 + 6}, {wt[0]}\n{e0 + 7}, {wt[1]}", "*SPRING, ELSET=WTY\n2\n20.",
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTZ\n{e0 + 8}, {wt[0]}\n{e0 + 9}, {wt[1]}", "*SPRING, ELSET=WTZ\n3\n20."])   # hold the loose top plate until its contacts close
            if PADB:    # the base plate on the pad: contact that can open, friction as wood on steel; soft springs stop it drifting
                wb = [s.nearest(j.base[0] / 2, 0, j.base[1] / 2), s.nearest(-j.base[0] / 2, 0, j.base[1] / 2)]
                extra += "\n" + "\n".join([
                    s.contact_cards(s5, m5, k=2.0e5, mu=mu, name="C5", stick=2.0e4),
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WBX\n{e0 + 10}, {wb[0]}\n{e0 + 11}, {wb[1]}", "*SPRING, ELSET=WBX\n1\n20.",
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WBY\n{e0 + 12}, {wb[0]}\n{e0 + 13}, {wb[1]}", "*SPRING, ELSET=WBY\n2\n20."])
            if loose:   # hold the loose head plate until its contacts close
                wt = [s.nearest(hw / 2, 0, zhp + ht / 2), s.nearest(-hw / 2, 0, zhp + ht / 2)]
                extra += "\n" + "\n".join([
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTX\n{e0 + 4}, {wt[0]}\n{e0 + 5}, {wt[1]}", "*SPRING, ELSET=WTX\n1\n20.",
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTY\n{e0 + 6}, {wt[0]}\n{e0 + 7}, {wt[1]}", "*SPRING, ELSET=WTY\n2\n20.",
                    f"*ELEMENT, TYPE=SPRING1, ELSET=WTZ\n{e0 + 8}, {wt[0]}\n{e0 + 9}, {wt[1]}", "*SPRING, ELSET=WTZ\n3\n20."])
            dmax = max(3.0 * d_cf, 0.4)
            st1 = f"*STEP, NLGEOM, INC=100\n*STATIC\n0.25, 1., 1e-6, 0.5\n*CLOAD\n{R}, 3, {-P:.6g}\n*NODE PRINT, NSET=NREF\nU, RF\n*END STEP"
            st2 = f"*STEP, NLGEOM, INC=400\n*STATIC\n{min(0.005, inc):g}, 1., 1e-7, {inc:g}\n*BOUNDARY\n{R}, 1, 1, {dmax:.6g}\n*NODE PRINT, NSET=NREF\nU, RF\n*NODE FILE\nU\n*END STEP"
            if slope:
                sinc = os.environ.get("OSJ_F11_SLOPE_INC", "0.05")
                st1 = st1.replace("*END STEP", "*NODE FILE\nU\n*EL FILE\nS\n*END STEP")
                st2 = (f"*STEP, NLGEOM, INC=400\n*STATIC\n{sinc}, 1., 1e-6, {sinc}\n*BOUNDARY\n{Q}, 1, 1, {math.radians(slope):.8g}\n"
                       "*NODE PRINT, NSET=NROT\nRF\n*NODE PRINT, NSET=NREF\nRF\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP")
            st_ = fea.STEEL_EL if (elastic or slope) else fea.STEEL_PL
            mats = [st_, st_.replace("NAME=STEEL", "NAME=NUT"), fea.STEEL_EL.replace("NAME=STEEL", "NAME=PLAT")] + ([st_.replace("NAME=STEEL", "NAME=PIN")] if rk else []) + ([st_.replace("NAME=STEEL", "NAME=HEAD")] if loose else []) + ([f"*MATERIAL, NAME=PADW\n*ELASTIC\n{bp['ks'] * kit.PAD_A.layers[0].t:.1f}, 0.\n"] if PADB else [])
            if wood == "beam":
                mats.append(fea.pine(dz.WOOD[site.beam["grade"]]["E"] * (dz.CM_WET["E"] if site.wet else 1.0), "WOOD"))
            elif hc:    # stiffness ks over the layer's height and crushing pressure fu, both per unit of plan area (gaps counted)
                mats.append(f"*MATERIAL, NAME=WOOD\n*ELASTIC\n{hb['ks'] * hc / fill * float(os.environ.get('OSJ_F11_BED', '1')):.6g}, 0.\n" +   # OSJ_F11_BED: the wood bed that many times stiffer (crushing value unchanged)
                            ("" if wood == "columns_elastic" else f"*PLASTIC\n{hb['fu'] / fill:.6g}, 0.\n{1.1 * hb['fu'] / fill:.6g}, 1.\n"))
            ymap = os.environ.get("OSJ_F11_MAP", "") == "1"           # vertical load only: where and when the steel yields
            if ymap:
                st1 = st1.replace("0.25, 1., 1e-6, 0.5", "0.1, 1., 1e-6, 0.1").replace("*END STEP", "*EL FILE\nS, PEEQ\n*END STEP")
            zfix = -tp if PADB else 0.0
            job = s.write(mats, lambda x, y, z: abs(z - zfix) < 1e-6, [dict(kind="raw", text=st1)] + ([] if ymap else [dict(kind="raw", text=st2)]), extra=extra,
                          orient={"O_WOOD": (0, 1, 0, 1, 0, 0)} if wood == "beam" else None)
            if slope and os.environ.get("OSJ_F11_REREAD") == "1" and (FEA / tag / f"{job}.frd").exists():
                rc = 0                                                # read the results already on disk again, no solve
            else:
                rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000")))
            if ymap:
                x_, y_, z_ = s.xyz[:len(s.nid)].T; r_ = np.hypot(x_, y_)
                reg = {"cap plate": (z_ >= z0 - 1e-6) & (z_ <= zc + 1e-6) & (r_ > hole / 2 - 1e-6),
                       "nut": (z_ > zc - 1e-6) & (z_ <= zc + j.nut_h + 1e-6) & (r_ > j.screw.d_minor / 2 + 0.02),
                       "screw": (r_ <= j.screw.d_minor / 2 + 1e-6) & (z_ < zh - 0.05),
                       "head plate": (z_ >= zh - 1e-6) & (z_ <= zh + ht + 1e-6)}
                pe = [b for b in s.read_frd(job) if b["name"] == "PE"]
                mrows = []
                for i, b in enumerate(pe):
                    e = s.field(b, 1)[:, 0]
                    mrows.append(dict(variant=key, mesh_h_in=h, load_lb=round(P * (i + 1) / len(pe)),
                                      **{f"{k} max plastic strain": round(float(np.nanmax(e[m])), 5) for k, m in reg.items()},
                                      **{f"{k} share of nodes yielded": round(float(np.nanmean(e[m] > 1e-5)), 3) for k, m in reg.items()}))
                print(merge_rows("fea_rocking_yield_map.csv", pd.DataFrame(mrows), ["variant", "mesh_h_in", "load_lb"]).to_string(index=False))
                continue
            if slope:                                                 # screw between the nut and the head: stress against the beam's slope
                KO = 3.0 / 25.4
                x_, y_, z_ = s.xyz[:len(s.nid)].T
                scr = (np.hypot(x_, y_) <= j.screw.d_minor / 2 + 1e-6) & (z_ > za_f + KO) & (z_ < zb_f - KO)
                bl = [b for b in s.read_frd(job) if b["name"] == "STRESS"]
                smax = lambda b: float(np.nanmax(s.mises(s.field(b, 6))[scr]))
                b1 = [b for b in bl if b["time"] <= 1 + 1e-9]; b2 = [b for b in bl if b["time"] > 1 + 1e-9]      # frd times run on from step 1
                # nominal reading: axial stress and bending gradient fitted over thin slices across the free screw, the
                # extreme-fiber stress taken as linear along it and carried to the nut's top face and to the head
                rs = j.screw.d_minor / 2; za, zb = za_f, zb_f
                st_z = np.linspace(za + rs, zb - rs, 7); dz_ = max(0.6 * min(h, 0.15), 0.03)
                sl_ = [(np.hypot(x_, y_) <= rs + 1e-6) & (np.abs(z_ - zi) < dz_) for zi in st_z]
                Afit = [np.column_stack([np.ones(m.sum()), x_[m], y_[m]]) for m in sl_]
                def snom(b):
                    szz = s.field(b, 6)[:, 2]
                    ext = []
                    for m, A_ in zip(sl_, Afit):
                        c_ = np.linalg.lstsq(A_, szz[m], rcond=None)[0]
                        ext.append(abs(c_[0]) + rs * math.hypot(c_[1], c_[2]))
                    k_, c0 = np.polyfit(st_z, ext, 1)
                    return float(max(k_ * za + c0, k_ * zb + c0))
                v1 = smax(b1[-1]) if b1 else float("nan")
                th_ = ([0.0] if b1 else []) + [(b["time"] - 1.0) * slope for b in b2]; vm = ([v1] if b1 else []) + [smax(b) for b in b2]
                vn = ([snom(b1[-1])] if b1 else []) + [snom(b) for b in b2]
                kn = next((i for i, v in enumerate(vn) if v >= 36e3), None)
                fyn = None if kn is None else (th_[0] if kn == 0 else float(th_[kn - 1] + (th_[kn] - th_[kn - 1]) * (36e3 - vn[kn - 1]) / (vn[kn] - vn[kn - 1])))
                txt = (FEA / tag / f"{job}.dat").read_text(); num = r"([-0-9.E+]+)"
                M = [abs(float(m.group(2))) for m in re.finditer(rf"forces.*?NROT.*?time\s+{num}\s*\n\s*\n\s*\d+\s+{num}", txt)]
                at = lambda d: round(float(np.interp(d, th_, vm))) if th_ and th_[-1] >= d - 1e-9 else None
                k = next((i for i, v in enumerate(vm) if v >= 36e3), None)
                fy = None if k is None else (th_[0] if k == 0 else float(th_[k - 1] + (th_[k] - th_[k - 1]) * (36e3 - vm[k - 1]) / (vm[k] - vm[k - 1])))
                Mth = [(b["time"] - 1.0) * slope for b in b2]
                side = [float(m.group(3)) for m in re.finditer(rf"forces.*?NREF.*?time\s+{num}\s*\n\s*\n\s*\d+\s+{num}\s+{num}", txt)]
                shift = None
                if rk and b2:
                    ud = [b_ for b_ in s.read_frd(job) if b_["name"] == "DISP"]
                    if ud:
                        U = s.field(ud[-1], 3); ib, ip = s.idx[s.nearest(-Lr / 2, 0.0, zb_)], s.idx[s.nearest(0.0, 0.0, zh + st_t)]     # bar end center; head plate top
                        shift = (round(float(U[ib, 1] - U[ip, 1]), 4), round(float(U[ib, 2] - U[ip, 2]), 4))
                wd = {}; wv = []
                if hc and "WOOD" in s.elems:                              # wood just above the head: peak pressure against its crushing value
                    wn = np.unique(s.elems["WOOD"][1].ravel()); wi = np.array([s.idx[int(n_)] for n_ in wn if int(n_) in s.idx])
                    wi = wi[np.abs(s.xyz[wi, 2] - zt_) < 0.05]
                    crush = hb["fu"] / fill
                    wp = lambda b: float(-np.nanmin(s.field(b, 6)[wi, 2])) if len(wi) else float("nan")
                    wv = ([wp(b1[-1])] if b1 else []) + [wp(b) for b in b2]
                    wd = dict(wood_crush_psi=round(crush), wood_peak_level_psi=round(wv[0]) if wv else None,
                              **{f"wood_peak_{lab}deg_psi": (round(float(np.interp(dg, th_, wv))) if th_ and th_[-1] >= dg - 1e-9 else None)
                                 for lab, dg in (("0p25", 0.25), ("0p5", 0.5), ("1", 1.0))},
                              wood_crush_slope_deg=next((round(float(np.interp(crush, wv[k_ - 1:k_ + 1], th_[k_ - 1:k_ + 1])), 3) if k_ else 0.0
                                                         for k_, v_ in enumerate(wv) if v_ >= crush), None))
                srow_x = dict(pivot=pivot, **wd, head_mu=float(os.environ.get("OSJ_F11_HEAD_MU", mu)),
                              platen_side_force_end_lb=round(abs(side[-1])) if side else None,
                              bar_shift_end_y_in=None if shift is None else shift[0], bar_shift_end_z_in=None if shift is None else shift[1])
                srow = dict(variant=key + (f" pin {float(os.environ.get('OSJ_F11_PIN_MU', dz.ROCKER_MU['greased'])):g}" if rk else ""), load_lb=P, mesh_h_in=h, wood=wood, solver_rung=s.ladder["used"], nodes=nn, finished=rc == 0, slope_run_deg=round(th_[-1], 3) if th_ else 0.0,
                            screw_psi_level=None if not b1 else round(v1), screw_psi_0p25deg=at(0.25), screw_psi_0p5deg=at(0.5), screw_psi_1deg=at(1.0),
                            slope_at_36ksi_deg=None if fy is None else round(fy, 3),
                            moment_at_36ksi_inlb=None if (fy is None or len(M) != len(Mth)) else round(float(np.interp(fy, [0.0] + Mth, [0.0] + M))),
                            screw_nominal_psi_level=None if not b1 else round(vn[0]),
                            screw_nominal_psi_0p25deg=round(float(np.interp(0.25, th_, vn))) if th_ and th_[-1] >= 0.25 else None,
                            screw_nominal_psi_0p5deg=round(float(np.interp(0.5, th_, vn))) if th_ and th_[-1] >= 0.5 else None,
                            screw_nominal_psi_1deg=round(float(np.interp(1.0, th_, vn))) if th_ and th_[-1] >= 1.0 - 1e-9 else None,
                            slope_at_36ksi_nominal_deg=None if fyn is None else round(fyn, 3),
                            moment_at_36ksi_nominal_inlb=None if (fyn is None or len(M) != len(Mth)) else round(float(np.interp(fyn, [0.0] + Mth, [0.0] + M))))
                im = int(np.nanargmax(vn)) if vn else None             # largest reading over the run (a dry bar can stick, then slip)
                srow_x.update(screw_psi_max=round(max(vm)) if vm else None, screw_nominal_psi_max=None if im is None else round(vn[im]),
                              slope_at_nominal_max_deg=None if im is None else round(th_[im], 3),
                              screw_nominal_drop_after_max_pct=None if im is None or vn[im] <= 0 else round(100 * (vn[im] - vn[-1]) / vn[im], 1))
                cv = pd.DataFrame(dict(slope_deg=np.round(th_, 4), screw_peak_psi=np.round(vm), screw_nominal_psi=np.round(vn)))
                if wd and len(wv) == len(th_):
                    cv["wood_peak_psi"] = np.round(wv)
                if len(M) == len(Mth) and b1:
                    cv["moment_inlb"] = [0.0] + [round(m_) for m_ in M]
                    if side and len(side) == len(M):
                        cv["side_force_lb"] = [0.0] + [round(abs(v_)) for v_ in side]      # the beam's sideways push on the head, per increment
                if len(side) == len(th_):
                    cv["platen_side_force_lb"] = np.round(np.abs(side))
                cv.to_csv(FEA / tag / "slope_curve.csv", index=False)  # per-increment curve beside the deck
                tagv = ("" if pivot == "beam" else f" pivot {pivot}") + ("" if "OSJ_F11_HEAD_MU" not in os.environ else f" head {srow_x['head_mu']:g}") + (f" {run}" if run else "")
                srow["variant"] += tagv; srow.update(srow_x)
                print(srow, flush=True)
                merge_rows("fea_slope.csv", pd.DataFrame([srow]), ["variant", "load_lb", "mesh_h_in", "wood"])
                continue
            txt = (FEA / tag / f"{job}.dat").read_text()
            num = r"([-0-9.E+]+)"
            U = [(float(m.group(1)), float(m.group(2))) for m in re.finditer(rf"displacements.*?time\s+{num}\s*\n\s*\n\s*\d+\s+{num}", txt)]
            F = [(float(m.group(1)), float(m.group(2))) for m in re.finditer(rf"forces.*?time\s+{num}\s*\n\s*\n\s*\d+\s+{num}", txt)]
            n1 = next((i for i, (tm, _) in enumerate(U) if abs(tm - 1.0) < 1e-9), len(U) - 1) + 1      # end of step 1
            d = np.array([u for _, u in U[n1:]]); H = np.array([f for _, f in F[n1:]])
            n = min(len(d), len(H)); d, H = d[:n], H[:n]
            tip = None
            if n > 1:
                sg = np.where((H[:-1] > 0) & (H[1:] <= 0))[0]
                if len(sg):
                    i = sg[0]; tip = float(d[i] + (d[i + 1] - d[i]) * H[i] / (H[i] - H[i + 1]))
            rows.append(dict(variant=key, load_lb=P, mesh_h_in=h, wood=wood, run=run or "base", nodes=nn, finished=rc == 0, steps_read=int(n), solver_rung=s.ladder["used"],
                             fe_tip_offset_in=None if tip is None else round(tip, 4), fe_tip_lean_deg=None if tip is None else round(math.degrees(math.atan(tip / Htot)), 2),
                             fe_peak_side_force_lb=round(float(H.max()), 1) if n else None, fe_last_offset_in=round(float(d[-1]), 4) if n else None,
                             formula_tip_offset_in=round(d_cf, 4), formula_tip_lean_deg=round(ang, 2), formula_pair=pair))
            pd.DataFrame(dict(offset_in=d, side_force_lb=H)).to_csv(TAB / (f"rocking_curve_{key}_{int(P)}" + sfx + ".csv"), index=False)
            print(rows[-1], flush=True)
    if rows:
        print(merge_rows(os.environ.get("OSJ_F11_OUT", "fea_rocking.csv"), pd.DataFrame(rows), ["variant", "load_lb", "mesh_h_in", "wood", "run"]).to_string(index=False))



# %% [markdown]
# ## f14 - two loose steel plates of the shoring tools: rocker top plate and toe plate
# Elastic steel, 1,000 lb, stress read as in f12 (largest von Mises stress on the plate's faces, 3 mm clear of the
# support's edge). Both are compared with a strip (cantilever) formula.
# - `rocker`: the loose top plate of a one-axis rocker head. A 1 in round bar is welded under the plate's center line,
#   across the beam; the bar with its two welds is taken as a bonded strip 1 in wide and 3-1/2 in long, fixed below.
#   The beam (3-1/2 in wide) presses evenly on the top. Strip: each half is a cantilever from the bar's edge, times the
#   1.15 used for welded heads (`designs.HEAD_SCF_WELDED`).
# - `toe`: a flat bar standing 3 in out of a heel that holds 1-1/2 in of it on both faces, with the load
#   on a 1 in long patch centered 1-1/2 in from the heel. Strip: 6 P a / (w t^2).
# Plates from OSJ_F14_KEYS (default all six); elements through the plate from OSJ_F14_DIV (default 3).
# Writes results/tables/fea_tool_plates.csv.

# %%
F14 = {  # key: (kind, width in, length in (rocker: along the beam; toe: out of the heel), thickness in)
    "rocker_4x6x1/2": ("rocker", 4.0, 6.0, 0.5), "rocker_4x6x5/8": ("rocker", 4.0, 6.0, 0.625), "rocker_4x8x3/4": ("rocker", 4.0, 8.0, 0.75),
    "toe_3/4x4": ("toe", 4.0, 3.0, 0.75), "toe_1x3": ("toe", 3.0, 3.0, 1.0), "toe_1x4": ("toe", 4.0, 3.0, 1.0),
}
if want("f14"):
    KO = 3.0 / 25.4; PAD = 0.5 / 25.4; BEAM = 3.5; PIN = 1.0; ARM = 1.5
    for key in os.environ.get("OSJ_F14_KEYS", ",".join(F14)).split(","):
        kind, w, Lp, t = F14[key]
        for div in [float(x) for x in os.environ.get("OSJ_F14_DIV", "3").split(",")]:
            h = round(t / div, 4); tag = f"f14_{key.replace('/', '-')}_{int(round(h * 1000))}"
            s = fea.Solid(tag, FEA / tag)
            if kind == "rocker":
                s.box(-BEAM / 2, -PIN / 2, -0.5, BEAM, PIN, 0.5, "STEEL", h)                       # the bar and its welds
                s.box(-w / 2, -Lp / 2, 0, w, Lp, t, "STEEL", h)
                s.box(-BEAM / 2, -Lp / 2 + 0.02, t, BEAM, Lp - 0.04, PAD, "STEEL", h)              # the beam's footprint
                fix = lambda x, y, z: abs(z + 0.5) < 1e-6
                arm = Lp / 2 - PIN / 2
                strip = dz.HEAD_SCF_WELDED * 6 * (1000.0 / Lp) * arm**2 / 2 / (w * t**2)
            else:
                s.box(-1.5, -w / 2, 0, 1.5, w, t, "STEEL", h)                                      # the part inside the heel
                s.box(0, -w / 2, 0, Lp, w, t, "STEEL", h)
                s.box(ARM - 0.5, -w / 2 + 0.02, t, 1.0, w - 0.04, PAD, "STEEL", h)
                fix = lambda x, y, z, t=t: (abs(z) < 1e-6 or abs(z - t) < 1e-6) and x < 0
                strip = 6 * 1000.0 * ARM / (w * t**2)
            nn, ne = s.mesh(hmax=2 * h)
            down, _ = s.traction(lambda x, y, z: abs(z - t - PAD) < 1e-6, (0, 0, -1000.0))
            job = s.write([fea.STEEL_EL], fix, [dict(kind="static", loads=down, iterative=nn > int(os.environ.get("OSJ_ITER_NODES", "150000")))])
            assert s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000"))) == 0
            vm = s.mises(s.field([b for b in s.read_frd(job) if b["name"] == "STRESS"][-1], 6))
            x, y, z = s.xyz[:len(vm)].T
            if kind == "rocker":
                under = (np.abs(z) < 1e-6) & ((np.abs(y) > PIN / 2 + KO) | (np.abs(x) > BEAM / 2 + KO)) & (np.abs(x) < w / 2 - KO) & (np.abs(y) < Lp / 2 - KO)
                top = (np.abs(z - t) < 1e-6) & (np.abs(x) < w / 2 - KO) & (np.abs(y) < Lp / 2 - KO)
            else:
                under = (np.abs(z) < 1e-6) & (x > KO) & (np.abs(y) < w / 2 - KO)
                top = (np.abs(z - t) < 1e-6) & (x > KO) & (x < ARM - 0.5 - KO) & (np.abs(y) < w / 2 - KO)
            su, st_ = float(np.nanmax(vm[under])), float(np.nanmax(vm[top])); sm = max(su, st_)
            row = dict(case=kind, plate=key.split("_")[1], plate_h_in=h, nodes=nn, under_keepout_psi_per_kip=round(su), top_keepout_psi_per_kip=round(st_),
                       max_mpa_per_kip=round(sm * 0.00689476, 2), first_yield_lb=round(36e3 / sm * 1000, -1), strip_psi_per_kip=round(strip), strip_first_yield_lb=round(36e3 / strip * 1000, -1))
            print(row, flush=True)
            merge_rows("fea_tool_plates.csv", pd.DataFrame([row]), ["case", "plate", "plate_h_in"])
    print(pd.read_csv(TAB / "fea_tool_plates.csv").to_string(index=False))


# %% [markdown]
# ## f15 - wood crushing across the grain under a crib crossing, a post end and a jack on a crib
# Quarter models (two symmetry planes), every joint bonded, bottom of the lower timber fixed (it lies on a full
# support). Wood loaded across the grain: isotropic, E = `data.E_perp`, Poisson 0.3, flat from the mean crushing stress
# (`data.FC_PERP_MEAN_FACTOR` x Fc_perp; wet: x `data.CM_WET`) to 1.2 times it at 50 % strain. Taking the lower
# timber isotropic at its across-grain values leaves out the grain's stiffness along the piece, so load spreads
# along it less than in the wood. A post (grain upright) is elastic at E. Steel is elastic-plastic A36.
# - `cross_dry`, `cross_wet`: two 4x4s crossed, loaded over the crossing's footprint on top of the upper one.
# - `post_bare`, `post_plate`: a 4x4 post end on the 3-1/2 in edge of a 4x6 header, wet; with a 3-1/2 x 7-1/2 x 3/8 plate between.
# - `seat_bare`, `seat_plate`: C1's 4 x 4 base on a solid layer of wet 4x4s; with a 6 x 6 x 3/8 plate between.
#   The load is on the pipe's footprint, over a joint of the layer; the pieces are 0.01 in apart and do not hold each
#   other sideways.
# The load rises to 2.5 times the allowable of the hand check (bearing area x Fc_perp), 4 times for the jack on a
# crib (3 times with the plate, which stops converging soon after the plate yields): there the load is on part of the wood's face, and an isotropic plastic material holds up such a punch with
# about three times its crushing stress, which wood across the grain is not known to do. Those rows show the model's
# behavior, not a capacity. Read: the squeeze under the
# load per 1,000 lb, the load where the squeeze is 1.25 times the elastic line (the bend of the curve) and 3 times it
# (margin only), and the load where the steel plate first reaches 36 ksi 3 mm clear of the edge of what stands on it.
# Keys from OSJ_F15_KEYS, wood mesh sizes from OSJ_F15_H. Writes results/tables/fea_wood_bearing.csv and
# wood_bearing_curve_<key>_<mesh>.csv.

# %%
def limitk(f, u, k):
    """As limit3 with another multiple of the elastic line."""
    k0 = u[0] / f[0]; i = np.where(u > k * k0 * f)[0]
    if not len(i) or i[0] == 0:
        return None
    i = i[0]; g0 = u[i - 1] - k * k0 * f[i - 1]; g1 = u[i] - k * k0 * f[i]
    return float(f[i - 1] + (f[i] - f[i - 1]) * (-g0) / (g1 - g0))

F15 = ["cross_dry", "cross_wet", "post_bare", "post_plate", "seat_bare", "seat_plate"]
if want("f15"):
    import gmsh
    from osj import data as od
    KO = 3.0 / 25.4; W4 = 3.5; wd = od.WOOD["SP No.2 2x4/4x4"]; TP = 0.375
    c1 = dz.BY_KEY["C1"]
    for key in os.environ.get("OSJ_F15_KEYS", ",".join(F15)).split(","):
        wet = not key.endswith("dry"); plate = key.endswith("plate")
        fcp = wd["Fc_perp"] * (od.CM_WET["Fc_perp"] if wet else 1.0); fu = od.FC_PERP_MEAN_FACTOR * fcp
        Ex = od.E_perp(wd["E"] * (od.CM_WET["E"] if wet else 1.0))
        for h in [float(x) for x in os.environ.get("OSJ_F15_H", "0.5").split(",")]:
            tag = f"f15_{key}_{int(round(h * 1000))}"
            s = fea.Solid(tag, FEA / tag); occ = s.occ; hs = min(h, TP / 2)
            zt = TP if plate else 0.0                                                       # underside of what stands on the wood or the plate
            if key.startswith("cross"):
                s.box(0, 0, -W4, W4 / 2, 4.0, W4, "WOODX", h)                               # lower piece, along y
                s.box(0, 0, 0, 4.0, W4 / 2, W4, "WOODX", h)                                 # upper piece, along x
                s.box(0, 0, W4, W4 / 2, W4 / 2, 0.02, "WOODX", h); ztop = W4 + 0.02
                area, label, foot = W4 * W4, "two 4x4s crossed", (W4 / 2, W4 / 2)
            elif key.startswith("post"):
                s.box(0, 0, -5.5, W4 / 2, 7.0, 5.5, "WOODX", h)                             # header on edge, along y
                if plate: s.box(0, 0, 0, W4 / 2, 3.75, TP, "STEEL", hs)
                s.box(0, 0, zt, W4 / 2, W4 / 2, W4, "POST", h); ztop = zt + W4
                area, label, foot = W4 * (7.5 if plate else W4 + 0.375), "4x4 post on a 4x6 header" + (", 3-1/2 x 7-1/2 x 3/8 plate" if plate else ""), (W4 / 2, W4 / 2)
            else:
                b, tb = c1.base; ro, ri = c1.body.OD / 2, c1.body.ID / 2
                s.box(0.005, 0, -W4, W4 - 0.01, 6.0, W4, "WOODX", h)                        # a closed layer of 4x4s, a joint under the center,
                s.box(W4 + 0.005, 0, -W4, 6.0 - W4 - 0.005, 6.0, W4, "WOODX", h)            # the pieces 0.01 in apart so they do not hold each other
                if plate: s.box(0, 0, 0, 3.0, 3.0, TP, "STEEL", hs)
                s.box(0, 0, zt, b / 2, b / 2, tb, "STEEL", min(h, tb / 2))
                ring = occ.cut([(3, occ.addCylinder(0, 0, zt + tb, 0, 0, 0.25, ro))], [(3, occ.addCylinder(0, 0, zt + tb - 1, 0, 0, 2, ri))])[0][0][1]
                ring = occ.intersect([(3, ring)], [(3, occ.addBox(0, 0, -10, 10, 10, 20))])[0][0][1]
                s.vols.append((ring, "STEEL", min(h, tb / 2))); ztop = zt + tb + 0.25
                area, label, foot = (36.0 if plate else b * b), "C1 base on a layer of 4x4s" + (", 6 x 6 x 3/8 plate" if plate else ""), (b / 2, b / 2)
            allow = area * fcp; Pmax = (3.0 if key == "seat_plate" else 4.0 if key.startswith("seat") else 2.5) * allow
            nn, ne = s.mesh(hmax=2.5 * h)
            ax, _ = s.traction(lambda x, y, z: abs(z - ztop) < 1e-6, (0, 0, -Pmax / 4))
            sym = "*BOUNDARY\n" + "\n".join([f"{int(n)}, 1, 1" for n, c in zip(s.nid, s.xyz) if abs(c[0]) < 1e-6] +
                                              [f"{int(n)}, 2, 2" for n, c in zip(s.nid, s.xyz) if abs(c[1]) < 1e-6])
            tp_ = "*TIME POINTS, NAME=TP\n" + ", ".join(f"{0.1 * k:.1f}" for k in range(1, 11))
            mon = s.nearest(*((c1.body.OD + c1.body.ID) / 4 if key.startswith("seat") else 0.0, 0.0, ztop))
            mats = [f"*MATERIAL, NAME=WOODX\n*ELASTIC\n{Ex:.6g}, 0.3\n*PLASTIC\n{fu:.6g}, 0.\n{1.2 * fu:.6g}, 0.5\n",
                    f"*MATERIAL, NAME=POST\n*ELASTIC\n{wd['E']:.6g}, 0.3\n", fea.STEEL_PL]
            mats = [m for m in mats if m.split("NAME=")[1].split("\n")[0] in s.elems]
            step = ("*STEP, INC=50\n*STATIC\n0.05, 1.0, 1e-3, 0.05\n*CLOAD\n" + "\n".join(f"{n}, 3, {v[2]:.8g}" for n, v in ax.items()) +
                    "\n*NODE PRINT, NSET=MON\nU\n*NODE FILE, TIME POINTS=TP\nU\n*EL FILE, TIME POINTS=TP\nS\n*END STEP")
            job = s.write(mats, lambda x, y, z, zb=(-5.5 if key.startswith("post") else -W4): abs(z - zb) < 1e-6, [dict(kind="raw", text=step)],
                          monitor=mon, extra=tp_ + "\n" + sym)
            rc = s.run(job, timeout=3000)
            cur = s.monitor_curve(job)
            row = dict(key=key, case=label, lumber="wet" if wet else "dry", mesh_h_in=h, nodes=nn, finished=rc == 0, fc_perp_psi=round(fcp), hand_allow_lb=round(allow))
            if len(cur) > 1:
                ff, u = np.array(cur).T
                bend, lim = limitk(ff, u, 1.25), limit3(ff, u)
                row.update(squeeze_per_kip_in=float(u[0] / (ff[0] * Pmax) * 1000), bend_lb=None if bend is None else int(round(bend * Pmax, -1)),
                           bend_over_hand=None if bend is None else round(bend * Pmax / allow, 2),
                           limit3_lb=None if lim is None else int(round(lim * Pmax, -1)), max_load_run_lb=int(round(ff[-1] * Pmax, -1)))
                pd.DataFrame(dict(load_lb=ff * Pmax, squeeze_in=u)).to_csv(TAB / f"wood_bearing_curve_{key}_{int(round(h * 1000))}.csv", index=False)
                if plate:                                                                   # steel plate: load where it first reaches yield
                    blocks = [b for b in s.read_frd(job) if b["name"] == "STRESS"]
                    x, y, z = s.xyz.T
                    face = ((np.abs(z) < 1e-6) | (np.abs(z - TP) < 1e-6)) & ((x > foot[0] + KO) | (y > foot[1] + KO) | (np.abs(z) < 1e-6))
                    sm = [float(np.nanmax(s.mises(s.field(b, 6))[face])) for b in blocks]
                    pl = [b["time"] * Pmax for b in blocks]
                    k = next((i for i, v in enumerate(sm) if v >= 0.995 * 36e3), None)
                    fy = None if k is None else float(np.interp(0.995 * 36e3, [0.0] + sm[:k + 1], [0.0] + pl[:k + 1]))
                    row.update(plate_first_yield_lb=None if fy is None else int(round(fy, -1)), plate_psi_at_hand_allow=round(float(np.interp(allow, [0] + pl, [0] + sm))))
            print(row, flush=True)
            merge_rows("fea_wood_bearing.csv", pd.DataFrame([row]), ["key", "mesh_h_in"])
    print(pd.read_csv(TAB / "fea_wood_bearing.csv").to_string(index=False))


# %% [markdown]
# ## f16 - a round bar in a lengthwise half of pipe (the rocker's pin and seat)
# A slice across the pin, one half (symmetry), held in plane strain: 1 in bar in a half of 1 in Sch 40 pipe (inside
# diameter from `OSJ_F16_ID`, default 1.049 and 1.082 in for a wall 12.5 % thin), the pipe on a 3/8 in plate fixed
# below and bonded to it along a strip 0.23 in wide (the pipe is set 0.01 in into the plate). Steel elastic,
# frictionless contact; the load is on a flat at the top of the bar and rises to 1.5 times the comparison load.
# Read: the load on a 3-1/2 in pin at which the largest von Mises stress within 0.2 in of the contact reaches 36 ksi,
# the contact pressure there and the depth of that stress below the pipe's inside surface. The edge of the bonded strip
# is a sharp notch whose stress grows without end as the mesh is refined; in the jack that notch is filled by the
# flare-bevel welds, which are checked by hand. It is left out of the reading (3 mm around it) and reported beside it. Comparison: Hertz line contact of a cylinder in a cylindrical seat with yield taken
# where the peak pressure is 1.67 Fy. Mesh sizes from OSJ_F16_H. Writes results/tables/fea_pin_seat.csv.

# %%
if want("f16"):
    import gmsh
    RP, RO, LPIN, EST = 0.5, 1.315 / 2, 3.5, 29.0e6 / (1 - 0.3**2)
    for idp in [float(x) for x in os.environ.get("OSJ_F16_ID", "1.049,1.082").split(",")]:
        RI = idp / 2; Rrel = RP * RI / (RI - RP)
        q_y = 2 * np.pi * Rrel * (1.67 * 36e3)**2 / EST            # Hertz: p0^2 = q E* / (pi R), E* = E / (2 (1 - nu^2))
        hertz = q_y * LPIN
        for h in [float(x) for x in os.environ.get("OSJ_F16_H", "0.03").split(",")]:
            tag = f"f16_pin_{int(round(idp * 1000))}_{int(round(h * 10000))}"
            s = fea.Solid(tag, FEA / tag); occ = s.occ; th = 2 * h; zc = -(RI - RP) + 5e-5      # bar center; 0.00005 in clear at the start, inside the contact law's reach
            half = lambda v: occ.intersect([(3, v)], [(3, occ.addBox(0, -1, -5, 5, 2 + th, 10))])[0][0][1]
            pin = occ.intersect([(3, half(occ.addCylinder(0, 0, zc, 0, th, 0, RP)))], [(3, occ.addBox(-1, -1, -5, 5, 2 + th, 5 + zc + 0.45))])[0][0][1]
            pipe = occ.cut([(3, occ.addCylinder(0, 0, 0, 0, th, 0, RO))], [(3, occ.addCylinder(0, -1, 0, 0, 2 + th, 0, RI))])[0][0][1]
            pipe = occ.intersect([(3, half(pipe))], [(3, occ.addBox(-1, -1, -5, 5, 2 + th, 5))])[0][0][1]
            zp = -RO + 0.01
            plate = occ.cut([(3, occ.addBox(0, 0, zp - 0.375, 1.0, th, 0.375))], [(3, pipe)], removeTool=False)[0][0][1]
            s.vols += [(pin, "PIN", h), (pipe, "STEEL", h), (plate, "STEEL", 2 * h)]
            nn, ne = s.mesh(hmax=3 * h)
            def lateral(r, c):
                out = []
                for d, tg in gmsh.model.getEntities(2):
                    try:
                        if gmsh.model.getType(2, tg) != "Cylinder": continue
                    except Exception: continue
                    b = gmsh.model.getBoundingBox(2, tg)
                    if abs(b[3] - r) < 2e-3 and abs(b[2] - (c - r)) < 2e-3: out.append(tg)
                return out
            master, slave = s.faces(lateral(RI, 0.0)), s.faces(lateral(RP, zc))
            assert master and slave, (len(master), len(slave))
            Pmax = 1.5 * hertz; ztop = zc + 0.45
            ax, _ = s.traction(lambda x, y, z: abs(z - ztop) < 1e-6, (0, 0, -Pmax / LPIN * th / 2))
            bc = "*BOUNDARY\nNALL, 2, 2\n" + "\n".join(f"{int(n)}, 1, 1" for n, c in zip(s.nid, s.xyz) if abs(c[0]) < 1e-6)
            tp_ = "*TIME POINTS, NAME=TP\n" + ", ".join(f"{0.05 * k:.2f}" for k in range(1, 11)) + "\n" + ", ".join(f"{0.05 * k:.2f}" for k in range(11, 21))
            wk = f"*ELEMENT, TYPE=SPRING1, ELSET=WK\n{ne + 1}, {s.nearest(0.0, th / 2, ztop)}\n*SPRING, ELSET=WK\n3\n20."      # holds the bar until the contact closes
            step = ("*STEP, INC=200\n*STATIC\n0.01, 1.0, 1e-5, 0.05\n*CLOAD\n" + "\n".join(f"{n}, 3, {v[2]:.8g}" for n, v in ax.items()) +
                    "\n*NODE FILE, TIME POINTS=TP\nU\n*EL FILE, TIME POINTS=TP\nS\n*END STEP")
            el = fea.STEEL_EL
            job = s.write([el, el.replace("NAME=STEEL", "NAME=PIN")], lambda x, y, z: abs(z - (zp - 0.375)) < 1e-6, [dict(kind="raw", text=step)],
                          extra=tp_ + "\n" + bc + "\n" + wk + "\n" + s.contact_cards(master, slave, k=2.0e9, mu=0.0))
            rc = s.run(job, timeout=3000)
            blocks = [b for b in s.read_frd(job) if b["name"] == "STRESS"]
            x, y, z = s.xyz.T
            KO = 3.0 / 25.4; xj = math.sqrt(RO**2 - (RO - 0.01)**2)                 # edge of the pipe-to-plate joint: a notch where the welds go
            joint = np.hypot(np.abs(x) - xj, z - zp) <= KO
            near = (np.hypot(x, z + RI) < 0.2) & ~joint
            cn = s.idx[s.nearest(0.0, th / 2, zc - RP)]
            fields = [s.mises(s.field(b, 6)) for b in blocks]
            vm = [float(np.nanmax(f[near])) for f in fields]; vj = [float(np.nanmax(f[joint])) for f in fields]
            at = [int(np.nanargmax(np.where(near, f, -1.0))) for f in fields]
            p0 = [float(-s.field(b, 6)[cn, 2]) for b in blocks]
            pl = [b["time"] * Pmax for b in blocks]
            if len(vm) > 1 and vm[0] > vm[1]:                                   # the increment in which the contact first closes is not a settled state
                vm, vj, at, p0, pl = vm[1:], vj[1:], at[1:], p0[1:], pl[1:]
            fy = float(np.interp(36e3, vm, pl)) if vm and vm[-1] >= 36e3 else None
            k = None if fy is None else int(np.searchsorted(pl, fy))
            row = dict(pipe_id_in=idp, mesh_h_in=h, nodes=nn, finished=rc == 0, relative_radius_in=round(Rrel, 2),
                       first_yield_lb=None if fy is None else int(round(fy, -1)), contact_psi_at_first_yield=None if fy is None else int(round(np.interp(fy, pl, p0), -2)),
                       depth_of_max_in=None if k is None else round(float(-RI - z[at[min(k, len(at) - 1)]]), 3),
                       joint_psi_at_first_yield=None if fy is None else int(round(np.interp(fy, pl, vj), -2)),
                       hertz_first_yield_lb=int(round(hertz, -1)), hertz_contact_psi=int(round(1.67 * 36e3, -2)), max_load_run_lb=int(round(pl[-1], -1)) if pl else 0)
            print(row, flush=True)
            merge_rows("fea_pin_seat.csv", pd.DataFrame([row]), ["pipe_id_in", "mesh_h_in"])
    print(pd.read_csv(TAB / "fea_pin_seat.csv").to_string(index=False))


# %% [markdown]
# ## f18 - two 4x4 posts lapped and clamped (timber shore), against the frame model of `osj/tools/shores.py`
# Two wet SP No.2 4x4s side by side, the lower one from the floor to (H + lap)/2, the upper one from (H - lap)/2 to H,
# 0.02 in apart. Each clamp is a block filling that gap over 3 in (76 mm) of height, 3 in from an end of the lap,
# bonded to both posts: the clamp holds without slip (the frame model's slip is small at these loads). Elsewhere along
# the lap the posts meet through a contact pair with friction 0.4* if they close. The ends sit on 1/4 in wide steel
# strips (a hinge), the lower strip fixed, the upper one held sideways and loaded. Wood isotropic at E_min wet (the
# frame model's stiffness), Poisson 0.3; steel elastic. Geometric nonlinearity on, so the P-delta moments are the
# model's own. The load is the frame model's allowable without slip, so at a perfect match the largest combined
# ratio (fc/Fc*)^2 + fb/Fb in a post is 1.0. Axial stress and bending are fitted across slices of each post every 2 in;
# slices within half a post's depth of a clamp carry the clamp's local shear transfer and are reported apart
# (`clamp_zone_peak_ratio`), as the notch readings of the other cases are.
# The clamp blocks are centered 4.5 in from the ends of the lap unless OSJ_F18_CLAMP_C says otherwise (3.0 is where the
# frame model has them: a lap of 18 in then gives the maker's 12 in between clamps).
# Cases from OSJ_F18_CASES as height_in x lap_in (default 120x36,120x24,96x36), mesh from OSJ_F18_H.
# Writes results/tables/fea_lapped_shore.csv and lapped_shore_sections_<case>_<mesh>.csv.

# %%
if want("f18"):
    import gmsh
    from osj.tools import shores as shr
    from osj.data import WOOD as WD_, CM_WET as CMW_
    for cs in os.environ.get("OSJ_F18_CASES", "120x36,120x24,96x36").split(","):
        H, lap = (float(v) for v in cs.lower().split("x"))
        Fc_, Fb_, E_ = shr._post_limits(H)
        P = shr.shore(H, lap, with_slip=False)["allowable"]
        d = shr.POST["d"]; b = shr.POST["b"]; g = 0.02; ck_h = 3.0
        cc_ = float(os.environ.get("OSJ_F18_CLAMP_C", "4.5"))                        # in from an end of the lap to a clamp's center; 3.0 puts them where the frame model has them
        kz = (up_bot_ := (H - lap) / 2) + cc_ - ck_h / 2, (H + lap) / 2 - cc_ - ck_h / 2   # bottoms of the two clamp blocks
        y0, y1 = -b / 2, b / 2
        lo_top, up_bot = (H + lap) / 2, (H - lap) / 2
        xs2 = d / 2 + g + d / 2                                                      # upper post's axis
        for h in [float(x) for x in os.environ.get("OSJ_F18_H", "0.75").split(",")]:
            tag = f"f18_lap_{int(H)}_{int(lap)}_{int(round(h * 1000))}" + ("" if cc_ == 4.5 else f"_c{cc_:g}".replace(".", "p"))
            s = fea.Solid(tag, FEA / tag)
            s.box(-d / 2, y0, 0.0, d, b, lo_top, "WOOD", h)
            s.box(d / 2 + g, y0, up_bot, d, b, H - up_bot, "WOOD2", h)
            for zc in kz:                                                          # the two clamps
                s.box(d / 2, y0, zc, g, b, ck_h, "KEY", min(h, 0.5))
            s.box(-0.125, y0, -0.25, 0.25, b, 0.25, "STEEL", min(h, 0.25))           # hinge strips
            s.box(xs2 - 0.125, y0, H, 0.25, b, 0.25, "STEEL", min(h, 0.25))
            nn, ne = s.mesh(hmax=2 * h)
            extra = ""
            if os.environ.get("OSJ_F18_CONTACT", "1") == "1":
                keys_z = [(zc, zc + ck_h) for zc in kz]
                inlap = lambda z: up_bot < z < lo_top and not any(a - 1e-6 <= z <= b_ + 1e-6 for a, b_ in keys_z)
                m_ = s.faces(s.surfaces(lambda x, y, z: abs(x - d / 2) < 1e-6 and inlap(z)))
                sl_ = s.faces(s.surfaces(lambda x, y, z: abs(x - d / 2 - g) < 1e-6 and inlap(z)))
                m_ = [f for f in m_ if f[0] in set(s.elems["WOOD"][0])]; sl_ = [f for f in sl_ if f[0] in set(s.elems["WOOD2"][0])]
                if m_ and sl_:
                    extra = s.contact_cards(m_, sl_, k=1.0e6, mu=0.4, name="C1")
            top = [int(n) for n, c in zip(s.nid, s.xyz) if abs(c[2] - H - 0.25) < 1e-6]
            ax, _ = s.traction(lambda x, y, z: abs(z - H - 0.25) < 1e-6, (0, 0, -P))
            extra += "\n*NSET, NSET=TOPN\n" + "\n".join(str(n) for n in top) + "\n*BOUNDARY\nTOPN, 1, 2"
            mats = [f"*MATERIAL, NAME=WOOD\n*ELASTIC\n{E_:.6g}, 0.3\n", f"*MATERIAL, NAME=WOOD2\n*ELASTIC\n{E_:.6g}, 0.3\n",
                    "*MATERIAL, NAME=KEY\n*ELASTIC\n29.0e6, 0.3\n", fea.STEEL_EL]
            step = ("*STEP, NLGEOM, INC=100\n*STATIC\n0.1, 1.0, 1e-4, 0.1\n*CLOAD\n" + "\n".join(f"{n}, 3, {v[2]:.8g}" for n, v in ax.items()) +
                    "\n*NODE PRINT, NSET=TOPN\nU\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP")
            job = s.write(mats, lambda x, y, z: abs(z + 0.25) < 1e-6, [dict(kind="raw", text=step)], extra=extra)
            rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "7200")))
            row = dict(case=f"{H / 12:g} ft, lap {lap:g} in", height_in=H, lap_in=lap, clamp_spacing_in=lap - 2 * cc_, mesh_h_in=h, nodes=nn, finished=rc == 0,
                       load_lb=round(P), frame_ratio=1.0)
            bl = [bk for bk in s.read_frd(job) if bk["name"] == "STRESS"] if rc == 0 or (FEA / tag / f"{job}.frd").exists() else []
            if bl:
                szz = s.field(bl[-1], 6)[:, 2]; x_, y_, z_ = s.xyz[:len(s.nid)].T if len(s.xyz) == len(s.nid) else s.xyz.T
                srows = []
                for post, xc, za, zb in (("lower", 0.0, 0.0, lo_top), ("upper", xs2, up_bot, H)):
                    on = (np.abs(x_ - xc) <= d / 2 + 1e-6)
                    for zi in np.arange(za + 2.0, zb - 1.0, 2.0):
                        m = on & (np.abs(z_ - zi) < max(0.3 * h, 0.1)) & np.isfinite(szz)
                        if m.sum() < 6:
                            continue
                        A_ = np.column_stack([np.ones(m.sum()), x_[m] - xc, y_[m]])
                        c_ = np.linalg.lstsq(A_, szz[m], rcond=None)[0]
                        fc, fb = abs(c_[0]), abs(c_[1]) * d / 2
                        srows.append(dict(post=post, z_in=round(float(zi), 2), fc_psi=round(fc, 1), fb_psi=round(fb, 1),
                                          ratio=round((fc / Fc_)**2 + fb / Fb_, 3)))
                sec = pd.DataFrame(srows)
                zones = [(zc - d / 2, zc + ck_h + d / 2) for zc in kz]   # a clamp and half a post's depth each side
                sec["in_clamp_zone"] = [any(a <= z <= b_ for a, b_ in zones) for z in sec.z_in]
                sec.to_csv(TAB / (tag.replace("f18_lap_", "lapped_shore_sections_") + ".csv"), index=False)
                out = sec[~sec.in_clamp_zone]; w = out.loc[out.ratio.idxmax()]
                row.update(solid_ratio=float(w.ratio), at_post=w.post, at_z_in=float(w.z_in), solid_over_frame=round(float(w.ratio), 3),
                           clamp_zone_peak_ratio=float(sec[sec.in_clamp_zone].ratio.max()))
            print(row, flush=True)
            merge_rows("fea_lapped_shore.csv", pd.DataFrame([row]), ["height_in", "lap_in", "mesh_h_in"])
    print(pd.read_csv(TAB / "fea_lapped_shore.csv").to_string(index=False))


# %% [markdown]
# ## f17 - a crib of 4x4s, two to a layer, standing out of level with a side load (`osj/kit.py` cribs)
# Each piece is its own body; the layers rest on each other through contact pairs at the crossings (no tension,
# friction 0.4*), so a crossing can lift. Weak springs hold each piece until its contacts close. The bottom layer is
# fixed to the floor. A 6 x 6 x 3/8 steel seat (`kit` crib seat) is bonded on top, centered, and carries the load P with a
# side load of (tan 2 deg + 0.02) P along the top pieces: the crib 2 deg out of level with a 2 % side load, as in the
# hand check (hardest crossing P/4 x (1 + offset / half the crossing spacing)). Wood isotropic at its across-grain
# modulus, wet, elastic (the crossings' share of load, not their crushing); geometric nonlinearity on. Read: the force
# on each crossing (mean pressure over its 3-1/2 x 3-1/2 in footprint x the footprint), the hardest one as a share
# of the force through its interface (the sum, which should be P, is reported as a check of the reading) against the hand check, how many crossings lift, and the load at which the hardest reaches the wet bearing
# allowable (Fc_perp x the footprint). Where the 6 x 6 seat would not reach the two top pieces (the long crib), a solid
# top layer of three 4x4s carries it, as the site kit asks under a jack. With OSJ_F17_PUSH=<in> the side load is left out
# and a second step moves the seat sideways by that much with the load held: the side force against travel, its peak
# as a share of the load against sliding (friction 0.4*) and tipping about the base's edge (results/tables/
# fea_crib_push.csv, crib_push_curve_<case>_<mesh>.csv). OSJ_F17_SOLVE=dynamic runs the push as a slow implicit dynamic step
# (OSJ_F17_PERIOD s, default 10) so inertia carries the stack through a crossing that opens all at once; OSJ_F17_CREFINE=<in>
# meshes the crossings' footprints finer (up to OSJ_F17_CREFINE_Z in, default 14: the lowest four interfaces) so an opening moves across them gradually. Cases from OSJ_F17_CASES as <crib>x<layers> (default short x 4, 8, 12 and
# long x 12), mesh from OSJ_F17_H. Writes results/tables/fea_crib_tower.csv and crib_crossings_<case>_<mesh>.csv.

# %%
if want("f17"):
    import gmsh
    from osj import data as od, kit
    W4 = 3.5; wd = od.WOOD[kit.GRADE]; MU_W = 0.4
    fcp = wd["Fc_perp"] * od.CM_WET["Fc_perp"]; Ex = od.E_perp(wd["E"] * od.CM_WET["E"])
    tilt = math.tan(math.radians(2.0)) + 0.02
    for cs in os.environ.get("OSJ_F17_CASES", "shortx4,shortx8,shortx12,longx12").split(","):
        cname, nl = cs.split("x"); nl = int(nl); cr = kit.CRIBS[cname]
        Lp = cr.length; cc = (cr.usable_width - W4) / 2                              # crossing centers at +/- cc
        cap = cc - W4 / 2 > 3.0 - 0.5                                                # the 6 x 6 seat would not reach the top pieces:
        nlay = nl + (1 if cap else 0); Hc = nl * W4; Htop = nlay * W4                # a solid top layer of three 4x4s carries it
        allow_x = fcp * W4 * W4; PUSH = float(os.environ.get("OSJ_F17_PUSH", "0"))   # in, sideways travel of the seat (push mode)
        hand = 0.25 * (1 + tilt * Htop / cc)                                        # hardest crossing, share of P, at the base
        hand_slide, hand_tip = MU_W, (cc + W4 / 2) / Htop                            # side force / P to slide a layer, to tip about the base's edge
        for h in [float(x) for x in os.environ.get("OSJ_F17_H", "1.0").split(",")]:
            SPR, PDOF = float(os.environ.get("OSJ_F17_SPRING", "5")), int(os.environ.get("OSJ_F17_PUSH_DOF", "1"))   # lb/in holding each loose piece; 1 pushes along the base layer's pieces, 2 across them
            P0_ = float(os.environ.get("OSJ_F17_LB", "6080"))
            GRAV = os.environ.get("OSJ_F17_GRAV", "") == "1"                           # the pieces' own weight: a piece the load has left still sits on the one below
            DYN = os.environ.get("OSJ_F17_SOLVE", "static") == "dynamic"               # the push as a slow implicit dynamic step: inertia carries the stack through the sudden opening of a crossing
            CREF = float(os.environ.get("OSJ_F17_CREFINE", "0") or 0)                  # in, element size on the crossings' footprints (0: the pieces' own size)
            CRUSH = float(os.environ.get("OSJ_F17_CRUSH", "0") or 0)                   # psi: the pieces go plastic at this stress (the mean crushing stress across the grain; a margin value, never an allowable), rising 20 % over the next 100 % of strain
            var = "" if (SPR == 5.0 and PDOF == 1 and P0_ == 6080.0 and not GRAV and not DYN and not CREF and not CRUSH) else (f"_k{SPR:g}_d{PDOF}".replace(".", "p") + ("" if P0_ == 6080.0 else f"_lb{int(P0_)}")
                   + ("_g" if GRAV else "") + ("_dyn" if DYN else "") + (f"_cr{CREF:g}".replace(".", "p") if CREF else "") + (f"_crush{int(round(CRUSH))}" if CRUSH else ""))   # a check run: its own folder, curve file and table
            tag = f"f17_crib_{cname}_{nl}_{int(round(h * 1000))}" + (f"_push{PUSH:g}".replace(".", "p") + var if PUSH else "")
            s = fea.Solid(tag, FEA / tag)
            pieces = []
            for k in range(nl):
                z0 = k * W4
                for sg in (-1, 1):
                    if k % 2 == 0:   # along x
                        s.box(-Lp / 2, sg * cc - W4 / 2, z0, Lp, W4, W4, f"L{k}", h)
                    else:            # along y
                        s.box(sg * cc - W4 / 2, -Lp / 2, z0, W4, Lp, W4, f"L{k}", h)
                    pieces.append((k, sg))
            if cap:
                for off in (-W4, 0.0, W4):
                    if nl % 2 == 0:
                        s.box(-Lp / 2, off - W4 / 2, Hc, Lp, W4, W4, f"L{nl}", h)
                    else:
                        s.box(off - W4 / 2, -Lp / 2, Hc, W4, Lp, W4, f"L{nl}", h)
                pieces.append((nl, 0))
            s.box(-3.0, -3.0, Htop, 6.0, 6.0, 0.375, "STEEL", min(h, 0.1875))
            if CREF:                                                                 # the corners of every crossing's footprint (at +/- cc +/- W4/2 in plan)
                zr = float(os.environ.get("OSJ_F17_CREFINE_Z", "14"))               # in, only the crossings up to this height: the lowest ones unload first (the largest moment)
                s.refine = [(lambda X, Y, Z: abs(abs(X) - cc) <= W4 / 2 + 1e-3 and abs(abs(Y) - cc) <= W4 / 2 + 1e-3 and 0 < Z < min(zr, Htop) + 1e-3, CREF)]
            nn, ne = s.mesh(hmax=2 * h)
            extra = []
            for k in range(nlay - 1):                                                # unbond each layer from the next
                zi = (k + 1) * W4
                surf = s.surfaces(lambda x, y, z, zi=zi: abs(z - zi) < 1e-6)
                m_, sl_ = s.split(surf, {f"L{k + 1}"})
                extra.append(s.contact_cards(m_, sl_, k=2.0e5, mu=MU_W, stick=2.0e4, name=f"C{k + 1}"))
            e0 = max(int(ids.max()) for ids, _ in s.elems.values())
            sp = []
            for i, (k, sg) in enumerate(pieces):
                if k == 0:
                    continue
                cx, cy = (0.0, sg * cc) if k % 2 == 0 else (sg * cc, 0.0)                # (the cap layer: one body, at its center)
                n_ = s.nearest(cx, cy, k * W4 + W4 / 2)
                for dof in (1, 2, 3):
                    e0 += 1; sp.append(f"*ELEMENT, TYPE=SPRING1, ELSET=WS{e0}\n{e0}, {n_}\n*SPRING, ELSET=WS{e0}\n{dof}\n{float(SPR if PUSH else 5.0)!r}")   # repr keeps the decimal point: CalculiX reads a bare "5" here as no stiffness
            top = lambda x, y, z: abs(z - Htop - 0.375) < 1e-6
            av, _ = s.traction(top, (0, 0, -1.0)); hv, _ = s.traction(top, (1.0, 0, 0))
            P = float(os.environ.get("OSJ_F17_LB", "6080"))
            from osj.tools import cribs as _cribs
            rho = _cribs.WOOD_PCF / 1728.0 / 386.09
            mats = [f"*MATERIAL, NAME=L{k}\n*ELASTIC\n{Ex:.6g}, 0.3\n" + (f"*PLASTIC\n{CRUSH:.6g}, 0.\n{1.2 * CRUSH:.6g}, 1.\n" if CRUSH and PUSH else "") + (f"*DENSITY\n{rho:.6e}\n" if (GRAV or DYN) else "") for k in range(nlay)] + [fea.STEEL_EL + ("*DENSITY\n7.33e-4\n" if DYN else "")]
            grav = ("*DLOAD\n" + "\n".join(f"E_L{k}, GRAV, 386.09, 0., 0., -1." for k in range(nlay)) + "\n") if GRAV else ""
            st1 = ("*STEP, NLGEOM, INC=100\n*STATIC\n0.1, 1.0, 1e-5, 0.25\n" + grav + "*CLOAD\n" +
                   "\n".join(f"{n}, 3, {P * v[2]:.8g}" for n, v in av.items()) + "\n" +
                   ("" if PUSH else "\n".join(f"{n}, 1, {tilt * P * v[0]:.8g}" for n, v in hv.items())) +
                   "\n*NODE FILE\nU\n*EL FILE\nS\n" + ("*EL PRINT, ELSET=E_L0, TOTALS=ONLY\nELSE\n" if DYN else "") + "*END STEP")   # CalculiX: a later dynamic step needs energy output asked for in the first
            steps_ = [dict(kind="raw", text=st1)]
            if PUSH:                                                                 # step 2: the seat's top moved sideways, load held
                topn = [int(n) for n, c in zip(s.nid, s.xyz) if top(*c)]
                sp.append("*NSET, NSET=TOPN\n" + "\n".join(str(n) for n in topn))
                TDYN = float(os.environ.get("OSJ_F17_PERIOD", "10"))                 # s over which the dynamic push runs: tens of the stack's own rocking periods (about 0.05 s), so inertia stays small
                if DYN:
                    sp.append(f"*AMPLITUDE, NAME=PUSHRAMP\n0., 0., {TDYN:.6g}, 1.")
                    head2 = ("*STEP, NLGEOM, INC=20000\n*DYNAMIC, ALPHA=-0.05\n" + f"{min(0.004, 0.002 / PUSH) * TDYN:.6g}, {TDYN:.6g}, {1e-8 * TDYN:.6g}, {min(0.04, 0.04 / PUSH) * TDYN:.6g}"
                             + "\n*BOUNDARY, AMPLITUDE=PUSHRAMP\n")
                else:
                    head2 = "*STEP, NLGEOM, INC=2000\n*STATIC\n" + f"{min(0.004, 0.002 / PUSH):.6g}, 1.0, 1e-8, {min(0.04, 0.04 / PUSH):.6g}" + "\n*BOUNDARY\n"   # first 0.002 in, at most 0.04 in a step
                steps_.append(dict(kind="raw", text=head2 + f"TOPN, {PDOF}, {PDOF}, {PUSH:.6g}" +
                                   "\n*NODE PRINT, NSET=TOPN, TOTALS=ONLY\nRF\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP"))
            job = s.write(mats, lambda x, y, z: abs(z) < 1e-6, steps_, extra="\n".join(extra + sp))
            rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "7200")))
            row = dict(crib=cr.name, layers=nl, height_in=Hc, mesh_h_in=h, nodes=nn, finished=rc == 0, load_lb=P,
                       side_share=round(tilt, 4), hand_hardest_share=round(hand, 3), hand_allowable_lb=round(allow_x / hand),
                       solid_top_layer=cap, solver_rung=s.ladder["used"])
            if PUSH:                                                                 # side force on the seat against its travel
                txt = (FEA / tag / f"{job}.dat").read_text(errors="ignore") if (FEA / tag / f"{job}.dat").exists() else ""
                import re
                pr = re.findall(r"total force \(fx,fy,fz\) for set TOPN and time\s+([0-9.Ee+-]+)\s+([0-9.Ee+-]+)\s+([0-9.Ee+-]+)", txt)
                if not pr:                                                           # the deck never solved (an input error, say): no row, and say so
                    print(f"f17 push {cname}x{nl}: no increment in {job}.dat; solver said: {s.ladder.get('attempts', [])[-1:] }")
                    raise SystemExit(3)
                cur = pd.DataFrame([dict(travel_in=round(PUSH * (float(t_) - 1.0) / (TDYN if DYN else 1.0), 4), side_force_lb=round(abs(float(fy if PDOF == 2 else fx)), 1)) for t_, fx, fy in pr])  # step 2 runs from total time 1
                prow = dict(crib=cr.name, layers=nl, height_to_load_in=Htop, mesh_h_in=h, nodes=nn, load_lb=P, push_in=PUSH, solver_rung=s.ladder["used"],
                            hand_slide_share=hand_slide, hand_tip_share=round(hand_tip, 3), increments=len(cur))
                if len(cur):
                    cur.to_csv(TAB / (f"crib_push_curve_{cname}_{nl}_{int(round(h * 1000))}_{PUSH:g}".replace("_0.", "_0p") + var + ".csv"), index=False)
                    ip = int(cur.side_force_lb.idxmax())
                    prow.update(peaked=bool(ip < len(cur) - 1 and cur.side_force_lb.iloc[-1] < 0.98 * cur.side_force_lb[ip]),   # False: still rising, a lower bound
                                peak_side_share=round(float(cur.side_force_lb[ip]) / P, 3), travel_at_peak_in=float(cur.travel_in[ip]),
                                travel_end_in=float(cur.travel_in.iloc[-1]), side_share_end=round(float(cur.side_force_lb.iloc[-1]) / P, 3))
                print(prow, flush=True)
                # where each piece is at the last converged increment: sideways travel, lift and tilt, to see which one lets go
                frd_ = FEA / tag / f"{job}.frd"
                dl = [bk for bk in s.read_frd(job) if bk["name"] == "DISP"] if frd_.exists() else []
                dl = [bk for bk in dl if np.nanmax(np.abs(s.field(bk, 3))) < 5.0 * max(PUSH, 1.0)]     # drop blocks written from an increment that blew up
                if dl:
                    u = s.field(dl[-1], 3); x_, y_, z_ = s.xyz.T; mrow = []; ax = PDOF - 1
                    for mat, (ids, conn) in s.elems.items():
                        if not (mat.startswith("L") and mat[1:].isdigit()):
                            continue
                        k_ = int(mat[1:]); nd = np.array([s.idx[int(n_)] for n_ in np.unique(conn)]); cross = (y_ if k_ % 2 == 0 else x_)[nd]
                        groups = [("whole", np.ones(len(nd), bool))] if (top and k_ == nl) or np.ptp(cross) < W4 + 1e-6 else [("-", cross < 0), ("+", cross >= 0)]
                        for nm_, m_ in groups:
                            q = nd[m_]; q = q[~np.isnan(u[q, 0])]
                            if len(q) < 4:
                                continue
                            c_ = (x_ if ax == 0 else y_)[q]; tilt = float(np.polyfit(c_ - c_.mean(), u[q, 2], 1)[0]) if np.ptp(c_) > 1e-6 else 0.0
                            mrow.append(dict(layer=k_, piece=nm_, runs_along="x" if k_ % 2 == 0 else "y", z_mid_in=round(float(z_[q].mean()), 2), travel_in=round(float(u[q, ax].mean()), 4),
                                             other_way_in=round(float(u[q, 1 - ax].mean()), 4), lift_in=round(float(u[q, 2].mean()), 4), lift_max_in=round(float(u[q, 2].max()), 4),
                                             tilt_deg=round(math.degrees(math.atan(tilt)), 3)))
                    if mrow:
                        ml = pd.DataFrame(mrow).sort_values(["layer", "piece"]); ml["slip_on_layer_below_in"] = ml.travel_in - ml.layer.map(ml.groupby("layer").travel_in.mean().shift(1)).fillna(0.0)
                        ml.to_csv(TAB / (f"crib_push_layers_{cname}_{nl}_{int(round(h * 1000))}_{PUSH:g}".replace("_0.", "_0p") + var + ".csv"), index=False)
                        print(ml.to_string(index=False), flush=True)
                if var:
                    prow.update(spring_lb_in=SPR, push_dof=PDOF, own_weight=int(GRAV))
                    if DYN or CREF:
                        prow.update(solve="dynamic" if DYN else "static", crossing_mesh_in=CREF or h)
                    if CRUSH:
                        prow.update(crush_psi=CRUSH)
                    merge_rows("fea_crib_push_checks.csv", pd.DataFrame([prow]), ["crib", "layers", "mesh_h_in", "push_in", "spring_lb_in", "push_dof", "load_lb"] + (["own_weight"] if GRAV else [])
                               + (["solve", "crossing_mesh_in"] if (DYN or CREF) else [])
                               + (["crush_psi"] if CRUSH or ((TAB / "fea_crib_push_checks.csv").exists() and "crush_psi" in pd.read_csv(TAB / "fea_crib_push_checks.csv", nrows=0).columns) else []))
                else:
                    merge_rows("fea_crib_push.csv", pd.DataFrame([prow]), ["crib", "layers", "mesh_h_in", "push_in"])
                continue
            frd = FEA / tag / f"{job}.frd"
            bl = [bk for bk in s.read_frd(job) if bk["name"] == "STRESS"] if frd.exists() else []
            if bl:
                szz = s.field(bl[-1], 6)[:, 2]; x_, y_, z_ = s.xyz.T
                lvl_of = {}
                for mat, (ids, conn) in s.elems.items():
                    if mat.startswith("L"):
                        for nd in np.unique(conn):
                            lvl_of[int(nd)] = int(mat[1:])
                lvl = np.array([lvl_of.get(int(n_), -1) for n_ in s.nid])
                xr = []
                for k in range(nl - 1):                                              # crossing between layer k (below) and k+1
                    zi = (k + 1) * W4
                    for sx in (-1, 1):
                        for sy in (-1, 1):
                            m = (lvl == k) & (np.abs(z_ - zi) < 1e-6) & (np.abs(x_ - sx * cc) <= W4 / 2 + 1e-6) & (np.abs(y_ - sy * cc) <= W4 / 2 + 1e-6) & np.isfinite(szz)
                            F = float(-np.nanmean(szz[m]) * W4 * W4) if m.any() else float("nan")
                            xr.append(dict(interface=k + 1, height_in=zi, x=sx * cc, y=sy * cc, force_lb=round(F, 1), share=round(F / P, 4)))
                xt = pd.DataFrame(xr)
                tot = xt.groupby("interface").force_lb.transform("sum")                  # the mean nodal pressure reads a few % low:
                xt["share"] = (xt.force_lb / tot).round(4)                               # share of the load through that interface
                row.update(fe_interface_sum_min=round(float(xt.groupby("interface").force_lb.sum().min() / P), 3))
                xt.to_csv(TAB / f"crib_crossings_{cname}_{nl}_{int(round(h * 1000))}.csv", index=False)
                w = xt.loc[xt.share.idxmax()]
                row.update(fe_hardest_share=float(w.share), fe_hardest_at_in=float(w.height_in),
                           fe_crossings_lifted=int((xt.force_lb < 0.01 * P / 4).sum()), fe_crossings=len(xt),
                           fe_allowable_lb=round(allow_x / float(w.share)) if w.share > 0 else None,
                           fe_over_hand=round(float(w.share) / hand, 3))
            print(row, flush=True)
            merge_rows("fea_crib_tower.csv", pd.DataFrame([row]), ["crib", "layers", "mesh_h_in"])
    print(pd.read_csv(TAB / "fea_crib_tower.csv").to_string(index=False))


# %% [markdown]
# ## f19 - the wood under a tall build's head: how stiffly a beam resists a square face turning into it
# The slope check of the tall builds (`osj/tall.py`, `head_ecc`) treats the beam over the head as a bed of springs, each
# as long as the beam is deep, with no spreading of load beyond the face. This case checks that bed against a solid
# beam: an orthotropic block (grain along the beam), its top face held, and a rigid square face pressed into its underside
# and turned about the axis across the beam. Linear, no lift-off: it gives the stiffness the hand model starts from,
# not the cap at load on the edge. Small enough to run on a laptop.

# %%
if want("f19"):
    from osj import data as od, tall as tl
    import re
    rows = []
    g = tl.WOOD["SP No.2 2x6/4x6"]; D = tl.BEAM_DEPTH; BW = 3.5
    for wet in (True, False):
        EL = g["E"] * (tl.CM_WET["E"] if wet else 1.0); o = od.WOOD_ORTHO
        ET, ER = o["ET_EL"] * EL, o["ER_EL"] * EL; Ep = od.E_perp(EL)
        for face in [float(x) for x in os.environ.get("OSJ_F19_FACES", "3.5,4.0").split(",")]:
            for h in [float(x) for x in os.environ.get("OSJ_F19_H", "0.5,0.35").split(",")]:
                fx = min(face, BW); Lb = face + 4 * D                                    # beam length: two depths clear each side
                tag = f"f19_bed_{'wet' if wet else 'dry'}_{int(round(face * 100))}_{int(round(h * 1000))}"
                s = fea.Solid(tag, FEA / tag)
                s.box(-BW / 2, -Lb / 2, 0.0, BW, Lb, D, "BEAM", h)
                s.box(-fx / 2, -face / 2, 0.0, fx, face, D, "BEAM", h)                  # a block under the face, so the face is a patch of the mesh
                nn, ne = s.mesh(hmax=1.5 * h)
                x_, y_, z_ = s.xyz.T
                fn = [int(n) for n, c in zip(s.nid, s.xyz) if abs(c[2]) < 1e-6 and abs(c[0]) <= fx / 2 + 1e-6 and abs(c[1]) <= face / 2 + 1e-6]
                # x across the beam (T), y along the grain (L), z through the depth (R): engineering constants E1,E2,E3,nu12,nu13,nu23,G12,G13,G23
                mat = (f"*MATERIAL, NAME=BEAM\n*ELASTIC, TYPE=ENGINEERING CONSTANTS\n{ET:.6g}, {EL:.6g}, {ER:.6g}, {o['nuLT'] * ET / EL:.6g}, {o['nuRT'] * ET / ER:.6g}, {o['nuLR']:.6g}, "
                       f"{o['GLT_EL'] * EL:.6g}, {o['GRT_EL'] * EL:.6g},\n{o['GLR_EL'] * EL:.6g}\n")
                d0, th0 = 0.01, 0.001                                                     # in, rad
                def step(dd, th):
                    return ("*STEP\n*STATIC\n*BOUNDARY\n" + "\n".join(f"{n}, 3, 3, {dd + th * s.xyz[s.idx[n], 1]:.8g}" for n in fn) +
                            "\n*NODE PRINT, NSET=FACE, TOTALS=ONLY\nRF\n*NODE PRINT, NSET=FACE\nRF\n*END STEP")
                job = s.write([mat], lambda x, y, z: abs(z - D) < 1e-6, [dict(kind="raw", text=step(d0, 0.0)), dict(kind="raw", text=step(0.0, th0))],
                              extra="*NSET, NSET=FACE\n" + ",\n".join(str(n) for n in fn))
                rc = s.run(job, timeout=1500)
                txt = (FEA / tag / f"{job}.dat").read_text(errors="ignore")
                blocks = re.split(r"forces \(fx,fy,fz\) for set FACE and time", txt)[1:]
                def read(bk):
                    out = {}
                    for ln in bk.splitlines()[1:]:
                        p_ = ln.split()
                        if len(p_) == 4 and p_[0].isdigit():
                            out[int(p_[0])] = float(p_[3])
                        elif out and not p_:
                            continue
                    return out
                rf = [read(bk) for bk in blocks]
                if len(rf) < 2 or not rf[0] or not rf[1]:
                    print(f"f19 {tag}: no reactions read (rc {rc})"); raise SystemExit(3)
                P1 = sum(rf[0].values()); M2 = sum(v * s.xyz[s.idx[n], 1] for n, v in rf[1].items())
                kv_fe = abs(P1) / d0; K_fe = abs(M2) / th0
                A = fx * face; I = fx * face**3 / 12; kb = Ep / D
                rows.append(dict(lumber="wet" if wet else "dry", face_in=face, face_across_in=fx, mesh_h_in=h, nodes=nn, finished=rc == 0,
                                 hand_bed_psi_per_in=round(kb), kv_hand_lb_per_in=round(kb * A), kv_fe_lb_per_in=round(kv_fe), kv_fe_over_hand=round(kv_fe / (kb * A), 3),
                                 K_hand_inlb_per_rad=round(kb * I), K_fe_inlb_per_rad=round(K_fe), K_fe_over_hand=round(K_fe / (kb * I), 3)))
                print(rows[-1], flush=True)
    print(merge_rows("fea_tall_head_bed.csv", pd.DataFrame(rows), ["lumber", "face_in", "mesh_h_in"]).to_string(index=False))

# %% [markdown]
# ## f20 - toe-jack carriage for a bottle jack (`osj/tools/toe.py`, `docs/tools/toe_carriage.md`)
# Two linear models of each build, every weld bonded, 1,000 lb on the toe's lip:
# - `carriage`: sleeve, arms, seat plate, apron and toe plate. The sleeve's bore is held sideways (x and y) over
#   `toe.SLEEVE_END` at each end, where it bears on the mast; the seat's underside is held vertically over the ram's
#   saddle. Nothing else is held, so the ram carries no side load and the frame's moment goes to the sleeve's ends.
# - `mast`: the mast on the base plate on a 3 in wood pad (isotropic at the across-grain stiffness, bottom held),
#   loaded by the sleeve's two side forces P e / lever on bands of the mast and by the jack on its footprint.
# Read 3 mm clear of welded corners: apron (between the toe joint and the arms), toe plate (underside, in front of
# the apron), arms (between the seat and the sleeve), mast (1/2 to 1-1/2 in above the base plate), base plate (in
# front of the jack). The hand value beside each is the nominal stress of the check in `toe.Carriage.checks`.
# Keys from OSJ_F20_KEYS, mesh from OSJ_F20_H (in). Writes results/tables/fea_toe_carriage.csv.
# Truer versions of the carriage, each with its own rows:
# - OSJ_F20_GROOVE=pjp: the toe-to-apron joint as the build's partial-penetration groove weld. The apron's foot is not fused
#   to the toe plate over `toe.PJP_LOSS` each side of its mid-plane (a slot), a `toe.COVER` fillet lies on the lip, and the
#   beam bears beyond the fillet. The joint is read by the inch of its length from the apron just above it: a line through
#   the stress across the apron's thickness gives force and moment, and the hand check's formula turns them into the
#   stress on the weld's throats. The table's "force through the joint" must come out near 1,000 lb (fea_toe_carriage_groove.csv).
# - OSJ_F20_SIDE=<share>: that share of the load also pushes sideways on the toe. The sleeve's bands are held along the
#   radius only (it can turn on the round mast) and the apron's edge is held on a line over `toe.GUIDE_LAP`, where a swing
#   guide stands at full lift. The stop's reaction is compared with statics (fea_toe_carriage_side.csv).
# - Trial values, each labeled in its rows: OSJ_F20_FRONT=t,w (the front flat bar), OSJ_F20_ARM=t,h (the arms), OSJ_F20_COVER and OSJ_F20_PJP_LOSS (the groove
#   weld's cover fillet and the root the arc does not reach; the hand figure beside the row uses the same value).
# - OSJ_F20_PLAY=real (with OSJ_F20_SLEEVE=contact): the mast at its own diameter, leaning in the sleeve until it bears on
#   the bore's back at the top end and its front at the bottom end, as the play leaves it under load.

# %%
if want("f20"):
    from osj.tools import toe
    from osj import data as od
    KO = 3.0 / 25.4
    ROOT_GAP = 0.02                                             # in, height of the slot that stands for an unfused root
    GROOVE_SLAB = (0.375, 0.875)                                # in above the joint: the slab of the apron its force and moment are read on, clear of the cover fillet

    def moving_mean(P, v, r):
        """Highest mean of v over the points of P within r of one of them: a peak read over a patch of stated size, which a
        finer mesh cannot sharpen the way it sharpens a single node's value. Centers tried: the 2,000 highest points."""
        from scipy.spatial import cKDTree
        ok = np.isfinite(v); P = P[ok]; v = v[ok]
        if len(v) == 0:
            return float("nan")
        tr_ = cKDTree(P); cen = np.argsort(v)[-2000:]
        return float(max(v[i_].mean() for i_ in tr_.query_ball_point(P[cen], r)))
    BALL, PATCH = 0.5, 0.25   # in: radius of the moving mean in plates and bars (a 1 in ball) and on pipe walls (a 1/2 in patch)
    def joint_bands(along, across, sig, a0, a1, mid, t, te, band=1.0):
        """A partial-penetration joint read from the plate it ends: on a slab of that plate just clear of the joint, per
        `band` of the joint's length, a least-squares line of the stress along the plate through its thickness gives the
        force N and the moment M about its mid-plane (lb and in-lb per in); then the hand check's own formula on them
        (two throats of depth te inside the faces of a plate t thick), psi. Returns rows (center, N, M, psi) and the
        total force, which must equal the load through the joint."""
        S1 = (t**3 - max(t - 2 * te, 0.0) ** 3) / (6 * t); out = []; tot = 0.0
        for b0 in np.arange(a0, a1 - 1e-9, band):
            inb = (along >= b0 - 1e-9) & (along <= b0 + band + 1e-9)
            if inb.sum() < 6:
                continue
            sl_, ic_ = np.polyfit(across[inb] - mid, sig[inb], 1); N = ic_ * t; M = sl_ * t**3 / 12
            out.append((b0 + band / 2, N, M, abs(N) / (2 * te) + abs(M) / S1)); tot += N * band
        return out, tot

    F20_TOE0 = dict(COVER=toe.COVER, PJP_LOSS=toe.PJP_LOSS)        # the build's own values, put back for each key
    for key in os.environ.get("OSJ_F20_KEYS", ",".join(toe.BUILDS)).split(","):
        c = toe.BUILDS[key]
        import dataclasses
        if os.environ.get("OSJ_F20_FRONT"):                   # a trial front flat bar (apron, toe and seat): "thickness,width" in inches; rows are labeled with it
            _t, _w = (float(v) for v in os.environ["OSJ_F20_FRONT"].split(","))
            c = dataclasses.replace(c, front=(_t, _w)); key = f"{key} front {_t:g}x{_w:g}"
        if os.environ.get("OSJ_F20_ARM"):                     # trial arms (two flat bars on edge): "thickness,height" in inches; rows are labeled with it
            _t, _w = (float(v) for v in os.environ["OSJ_F20_ARM"].split(","))
            c = dataclasses.replace(c, arm=(_t, _w)); key = f"{key} arms {_t:g}x{_w:g}"
        for _env, _attr, _lab in (("OSJ_F20_COVER", "COVER", "cover"), ("OSJ_F20_PJP_LOSS", "PJP_LOSS", "root loss")):   # trial values of the groove weld's cover fillet and of the root the arc does not reach (in);
            setattr(toe, _attr, F20_TOE0[_attr])                                                                         # the hand figure beside each row uses the same value
            if os.environ.get(_env):
                setattr(toe, _attr, float(os.environ[_env])); key = f"{key} {_lab} {getattr(toe, _attr):g}"
        if os.environ.get("OSJ_F20_BASE"):                    # a trial base plate: "thickness,width,forward" in inches; rows are labeled with it
            import dataclasses
            _t, _w, _f = (float(v) for v in os.environ["OSJ_F20_BASE"].split(","))
            c = dataclasses.replace(c, base=(_t, _w), base_fwd=_f); key = f"{key} base {_t:g}x{_w:g}+{_f:g}"
        F20_DBL = os.environ.get("OSJ_F20_DOUBLER", "")           # a trial doubler on the base plate: "thickness" or "thickness,edge" in inches (edge: joined only by its perimeter weld, contact elsewhere)
        if F20_DBL:
            import dataclasses
            c = dataclasses.replace(c, doubler=float(F20_DBL.split(",")[0]))
        DBL_EDGE = F20_DBL.endswith(",edge")
        assert not DBL_EDGE or os.environ.get("OSJ_F20_PAD") == "contact", "a doubler joined at its edge needs OSJ_F20_PAD=contact (the contact step)"
        if c.doubler:
            key = f"{key} doubler {c.doubler:g}" + (" edge" if DBL_EDGE else "")
        F20_ONLY = os.environ.get("OSJ_F20_ONLY", "")             # "mast" or "carriage": one of the two models
        F20_TOE = os.environ.get("OSJ_F20_TOE", "")               # where the beam sits on the lip: "" all of it, "tip" the outer third, "edge" one side third of the width
        F20_PAD = os.environ.get("OSJ_F20_PAD", "")               # "contact": the pad is not bonded to the base plate, it pushes only (friction toe.PAD_MU)
        if os.environ.get("OSJ_F20_SLEEVE_LEN"):                  # a trial sleeve length, in
            import dataclasses
            c = dataclasses.replace(c, sleeve_len=float(os.environ["OSJ_F20_SLEEVE_LEN"])); key = f"{key} sleeve {c.sleeve_len:g} in"
        F20_COL = os.environ.get("OSJ_F20_COLLAR", "") or (f"{c.collar[0]:g},{c.collar[1]:g}" if c.collar else "")   # end collars on the sleeve: "length,wall" in inches, a ring around each end
        if F20_COL:
            key = f"{key} collars {F20_COL.replace(',', 'x')}"
        F20_SLV = os.environ.get("OSJ_F20_SLEEVE", "")            # "contact": the sleeve bears on a length of mast through contact, not on ideal supports
        if F20_SLV:
            key = f"{key} sleeve {F20_SLV}" + (" play real" if os.environ.get("OSJ_F20_PLAY") else "") + (f" pipes {float(os.environ['OSJ_F20_PIPE_H']):g}" if os.environ.get("OSJ_F20_PIPE_H") else "")
        F20_WELD = os.environ.get("OSJ_F20_WELD", "")             # "fillet": the mast stands on the base plate unfused and is joined only by its fillet weld, modeled as a ring
        if F20_WELD:
            key = f"{key} weld {F20_WELD}"
        if F20_TOE:
            key = f"{key} toe {F20_TOE}"
        F20_HEEL = float(os.environ.get("OSJ_F20_HEEL", "0"))       # in, a trial: toe and apron as one rolled angle, with this fillet radius in the corner the beam sits in; the beam bears beyond the fillet
        if F20_HEEL:
            key = f"{key} heel {F20_HEEL:g}"
        if F20_PAD:
            key = f"{key} pad {F20_PAD}"
        F20_RELIEF = float(os.environ.get("OSJ_F20_RELIEF", "0"))   # in: the sleeve's bore opened by this much on the radius between its two end bands, and the seat held over its whole underside.
        if F20_RELIEF:                                               # A model any other program can set up from faces alone (the held bands and the seat are then whole faces); rows labeled with it.
            key = f"{key} bore relief {F20_RELIEF:g}"
        F20_GROOVE = os.environ.get("OSJ_F20_GROOVE", "")           # "pjp": the toe-to-apron joint as the partial-penetration groove of the build: the root left unfused over toe.PJP_LOSS each side of the apron's
        if F20_GROOVE:                                               # mid-plane and a toe.COVER fillet on the lip side (the back face is flush with the toe plate's end: no shelf for one); the beam bears beyond the fillet
            assert F20_GROOVE == "pjp" and not F20_HEEL, "OSJ_F20_GROOVE=pjp, without OSJ_F20_HEEL"
            key = f"{key} groove {F20_GROOVE}"
        F20_SIDE = float(os.environ.get("OSJ_F20_SIDE", "0"))       # a side force on the toe, this share of the load, with the sleeve free to turn about the mast (its end bands held along the radius only) and the
        if F20_SIDE:                                                 # apron's side held where a swing guide stands at full lift (toe.GUIDE_LAP of the apron's foot): the carriage pushed sideways against its stop
            assert not os.environ.get("OSJ_F20_SLEEVE") and not F20_RELIEF, "OSJ_F20_SIDE runs on the carriage held at its bands"
            key = f"{key} side {F20_SIDE:g}"
        F20_PIPE_H = float(os.environ.get("OSJ_F20_PIPE_H", "0") or 0)   # in: element size on the sleeve, its collars and the leaning mast alone (with OSJ_F20_PLAY=real), finer than OSJ_F20_H: the mast-wall reading
        F20_PLAY = os.environ.get("OSJ_F20_PLAY", "")                    # under the sleeve's ends is the one that keeps moving with the mesh. Rows are labeled "pipes <size>".               # "real" (with OSJ_F20_SLEEVE=contact): the mast at its own diameter, tilted in the sleeve until it touches at both ends, as the play leaves it under load
        if F20_PLAY:
            assert F20_PLAY == "real" and os.environ.get("OSJ_F20_SLEEVE") == "contact", "OSJ_F20_PLAY=real goes with OSJ_F20_SLEEVE=contact"
        assert not F20_PIPE_H or F20_PLAY, "OSJ_F20_PIPE_H goes with OSJ_F20_PLAY=real"
        F20_FIXALL = os.environ.get("OSJ_F20_FIXALL") == "1"         # with OSJ_F20_RELIEF: the two bands and the seat held in all three directions (a fixed support, which every program has)
        if F20_FIXALL:
            assert F20_RELIEF, "OSJ_F20_FIXALL goes with OSJ_F20_RELIEF"
            key = f"{key} fixed"
        J = c.J; ta, ha = c.arm; tf, wf = c.front; tb, wb = c.base; m, sl = c.mast_pipe, c.sleeve_pipe
        key_c = key.replace(f" doubler {c.doubler:g}" + (" edge" if DBL_EDGE else ""), "") if c.doubler else key      # the carriage model does not see the doubler
        key_m = key.replace(f" collars {F20_COL.replace(',', 'x')}", "") if F20_COL else key                         # the mast model does not see the collars
        F20_TAG = os.environ.get("OSJ_F20_TAG", "")             # a label for a repeat of a run on another solver or machine ("linux gpu"): its own folder and rows, never rated on
        if F20_TAG:
            key, key_c, key_m = (k_ + f" run {F20_TAG}" for k_ in (key, key_c, key_m))
        zs = c.z_seat + toe.SEAT_T + ha - c.sleeve_len; zt = c.toe_low - tb; za = c.z_seat + toe.SEAT_T
        chk = {q["mode"]: q["allowable"] for q in c.checks()}
        hand = lambda mode, fy: fy / next(v for k_, v in chk.items() if k_.startswith(mode)) * 1000.0      # nominal psi per 1,000 lb on the toe
        for h in [float(x) for x in os.environ.get("OSJ_F20_H", "0.3").split(",")]:
            rows = []
            ktag = key.replace(" ", "_").replace("+", "f").replace(".", "p")
            if F20_ONLY != "mast":
                # ---- the carriage ----
                tag = f"f20_{ktag}_carriage_{int(round(h * 1000))}"; s = fea.Solid(tag, FEA / tag); hp = F20_PIPE_H or h
                if F20_RELIEF:
                    for z0_, L_, ri_ in ((zs, toe.SLEEVE_END, sl.ID / 2), (zs + toe.SLEEVE_END, c.sleeve_len - 2 * toe.SLEEVE_END, sl.ID / 2 + F20_RELIEF), (zs + c.sleeve_len - toe.SLEEVE_END, toe.SLEEVE_END, sl.ID / 2)):
                        s.cyl(z0_, L_, sl.OD / 2, "STEEL", h, x=c.x_mast, r_in=ri_)
                else:
                    s.cyl(zs, c.sleeve_len, sl.OD / 2, "STEEL", hp, x=c.x_mast, r_in=sl.ID / 2)
                for sg in (1, -1):
                    y0 = sl.OD / 2 - 0.08 if sg > 0 else -sl.OD / 2 + 0.08 - ta                                # let into the sleeve's wall: the weld
                    s.box(c.x_mast - sl.OD / 2, y0, za, c.arm_len, ta, ha, "STEEL", h)
                s.box(-1.6, -(sl.OD / 2 - 0.08 + ta), c.z_seat, 3.2, 2 * (sl.OD / 2 - 0.08 + ta), toe.SEAT_T, "STEEL", h)
                if F20_GROOVE:                                                  # the apron's foot with its unfused root as a slot, and the cover fillet on the lip
                    ap_ = s.occ.addBox(c.x_apron, -wf / 2, zt + tf, tf, wf, c.apron_len)
                    slot = s.occ.addBox(c.x_apron + tf / 2 - toe.PJP_LOSS, -wf / 2 - 1.0, zt + tf, 2 * toe.PJP_LOSS, wf + 2.0, ROOT_GAP)
                    s.vols.append((s.occ.cut([(3, ap_)], [(3, slot)])[0][0][1], "STEEL", h))
                    pts_ = [s.occ.addPoint(c.x_apron + tf + dx_, -wf / 2, zt + tf + dz_) for dx_, dz_ in ((0, 0), (toe.COVER, 0), (0.25 * toe.COVER, 0.75 * toe.COVER), (0, toe.COVER))]   # the fillet's upper toe blunted so the elements there are sound
                    lp_ = s.occ.addCurveLoop([s.occ.addLine(pts_[i], pts_[(i + 1) % 4]) for i in range(4)])
                    s.vols.append(([e_ for e_ in s.occ.extrude([(2, s.occ.addPlaneSurface([lp_]))], 0, wf, 0) if e_[0] == 3][0][1], "STEEL", min(h, toe.COVER / 2)))
                else:
                    s.box(c.x_apron, -wf / 2, zt + tf, tf, wf, c.apron_len, "STEEL", h)
                s.box(c.x_apron, -wf / 2, zt, c.toe_len, wf, tf, "STEEL", h)
                if F20_SIDE:
                    s.box(c.x_apron + tf / 2 - 0.03, wf / 2, zt + tf, 0.06, 0.03, toe.GUIDE_LAP, "STEEL", h)   # where the guide bears on the apron's side at full lift: a line up the middle of the apron's edge (a stop as wide as the edge would also hold the apron from turning, which a guide that can only push does not)
                if F20_HEEL:
                    b_ = s.occ.addBox(c.x_apron + tf, -wf / 2, zt + tf, F20_HEEL, wf, F20_HEEL); c_ = s.occ.addCylinder(c.x_apron + tf + F20_HEEL, -wf / 2 - 1.0, zt + tf + F20_HEEL, 0, wf + 2.0, 0, F20_HEEL)
                    s.vols.append((s.occ.cut([(3, b_)], [(3, c_)])[0][0][1], "STEEL", min(h, F20_HEEL / 4)))       # the fillet sized from its radius: a coarser curved face inverts elements
                fp0 = max(0.05, F20_HEEL, toe.COVER if F20_GROOVE else 0.0)     # the beam's footprint starts this far from the apron's face
                if F20_TOE == "tip":
                    s.box(c.x_apron + tf + 0.05 + 2 * (c.lip - 0.1) / 3, -wf / 2 + 0.05, zt + tf, (c.lip - 0.1) / 3, wf - 0.1, 0.03, "STEEL", h)
                elif F20_TOE == "edge":
                    s.box(c.x_apron + tf + fp0, wf / 2 - 0.05 - (wf - 0.1) / 3, zt + tf, c.lip - 0.05 - fp0, (wf - 0.1) / 3, 0.03, "STEEL", h)
                else:
                    s.box(c.x_apron + tf + fp0, -wf / 2 + 0.05, zt + tf, c.lip - 0.05 - fp0, wf - 0.1, 0.03, "STEEL", h)  # the beam's footprint on the lip
                if F20_COL:
                    cl_, ct_ = (float(v) for v in F20_COL.split(","))
                    for z0_ in (zs, zs + c.sleeve_len - cl_):
                        s.cyl(z0_, cl_, sl.OD / 2 + ct_, "STEEL", hp, x=c.x_mast, r_in=sl.OD / 2)
                GAPS = 0.005                                                    # in, radial gap in the contact model (the real play only tilts the carriage: toe.py slop)
                if F20_SLV == "contact" and F20_PLAY:                           # the mast at its own size, leaning in the sleeve: it touches the bore's back at the top end and its front at the bottom end
                    from scipy.optimize import brentq
                    R_, r_, L_ = sl.ID / 2, m.OD / 2, c.sleeve_len
                    TILT = brentq(lambda a: L_ / 2 * math.tan(a) + r_ / math.cos(a) - R_, 0.0, 0.2) - 2e-4 / (L_ / 2)      # short of touching by 0.0002 in at each end
                    mt_ = s.occ.cut([(3, s.occ.addCylinder(c.x_mast, 0, zs - 1.0, 0, 0, L_ + 2.0, r_))], [(3, s.occ.addCylinder(c.x_mast, 0, zs - 2.0, 0, 0, L_ + 4.0, m.ID / 2))])[0][0][1]
                    s.occ.rotate([(3, mt_)], c.x_mast, 0.0, zs + L_ / 2, 0, 1, 0, -TILT)
                    s.vols.append((mt_, "MAST", hp))
                elif F20_SLV == "contact":                                      # a length of mast inside the sleeve, held at both ends
                    s.cyl(zs - 1.0, c.sleeve_len + 2.0, sl.ID / 2 - GAPS, "MAST", h, x=c.x_mast, r_in=m.ID / 2 - (m.OD / 2 - (sl.ID / 2 - GAPS)))
                nn, ne = s.mesh(hmax=2 * h)
                x, y, z = s.xyz.T; rr = np.hypot(x - c.x_mast, y)
                bore = (np.abs(rr - sl.ID / 2) < 2e-3) & ((z < zs + toe.SLEEVE_END) | (z > zs + c.sleeve_len - toe.SLEEVE_END))
                seat = (np.abs(z - c.z_seat) < 1e-6) & ((np.hypot(x, y) < 0.8) | (F20_RELIEF > 0) & (np.abs(x) < 1.6 + 1e-6))
                nset = lambda nm, mask: f"*NSET, NSET={nm}\n" + "\n".join(", ".join(str(int(t)) for t in s.nid[mask][i:i + 12]) for i in range(0, int(mask.sum()), 12)) + "\n"
                down, _ = s.traction(lambda X, Y, Z: abs(Z - (zt + tf + 0.03)) < 1e-6, (0, 0, -1000.0))
                if F20_SLV == "contact":
                    import gmsh
                    bbx = lambda tg: gmsh.model.getBoundingBox(2, tg)
                    cylf = lambda r_, z0_, z1_: [tg for d_, tg in gmsh.model.getEntities(2) if abs((bbx(tg)[3] - bbx(tg)[0]) / 2 - r_) < 2e-3 and abs((bbx(tg)[4] - bbx(tg)[1]) / 2 - r_) < 2e-3
                                                 and abs(bbx(tg)[2] - z0_) < 2e-3 and abs(bbx(tg)[5] - z1_) < 2e-3]
                    f_s = cylf(sl.ID / 2, zs, zs + c.sleeve_len)
                    if F20_PLAY:                                                # the leaning mast's faces from its own volume: the larger cylinder is its outside, the planes its ends
                        bm_ = [tg for d_, tg in gmsh.model.getBoundary([(3, v_) for v_ in set(s.mat_vols["MAST"])], oriented=False)]
                        cy_ = sorted((tg for tg in bm_ if gmsh.model.getType(2, tg) == "Cylinder"), key=lambda tg: s.occ.getMass(2, tg))
                        f_m = cy_[-1:]; en_ = set()
                        for tg in bm_:
                            if gmsh.model.getType(2, tg) == "Plane":
                                en_.update(int(n_) for n_ in gmsh.model.mesh.getNodes(2, tg, includeBoundary=True)[0])
                        ends = np.isin(s.nid, sorted(en_))
                    else:
                        f_m = cylf(sl.ID / 2 - GAPS, zs - 1.0, zs + c.sleeve_len + 1.0)
                        ends = (np.abs(rr) < sl.ID / 2 - GAPS + 1e-3) & ((np.abs(z - (zs - 1.0)) < 1e-6) | (np.abs(z - (zs + c.sleeve_len + 1.0)) < 1e-6))
                    assert f_m and f_s and ends.sum(), "mast or bore surface not found"
                    hold = np.where(seat)[0][:4]; e0 = int(max(int(ids.max()) for ids, _ in s.elems.values())) + 1
                    spr = "\n".join([f"*ELEMENT, TYPE=SPRING1, ELSET=WKX\n" + "\n".join(f"{e0 + i}, {int(s.nid[t])}" for i, t in enumerate(hold)), "*SPRING, ELSET=WKX\n1\n20.",
                                     f"*ELEMENT, TYPE=SPRING1, ELSET=WKY\n" + "\n".join(f"{e0 + 10 + i}, {int(s.nid[t])}" for i, t in enumerate(hold)), "*SPRING, ELSET=WKY\n2\n20."]) + "\n"
                    extra = (nset("MEND", ends) + nset("SEAT", seat) + "*BOUNDARY\nMEND, 1, 3\nSEAT, 3, 3\n" + spr
                             + fea.Solid.contact_cards(s.faces(f_m), s.faces(f_s), k=1.0e7, mu=toe.SLEEVE_MU_MODEL, name="S"))
                    job = s.write([fea.STEEL_EL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=MAST")], None,
                                  [dict(kind="nl", loads=down, head="*STEP, INC=100\n*STATIC\n0.1, 1.0, 1e-5, 0.25")], extra=extra)
                elif F20_SIDE:
                    stop = np.abs(y - (wf / 2 + 0.03)) < 1e-6
                    for t_, v_ in down.items():
                        v_[1] = F20_SIDE * abs(v_[2])                           # the side force enters with the load, on the beam's footprint, toward the stop
                    extra = (nset("BORE", bore) + nset("SEAT", seat) + nset("STOP", stop) + f"*TRANSFORM, NSET=BORE, TYPE=C\n{c.x_mast:.8g}, 0., 0., {c.x_mast:.8g}, 0., 1.\n"
                             + "*BOUNDARY\nBORE, 1, 1\nSEAT, 3, 3\nSTOP, 2, 2\n")
                    cl_ = "\n".join(f"{t_}, {k_ + 1}, {v_[k_]:.8g}" for t_, v_ in down.items() for k_ in range(3) if abs(v_[k_]) > 1e-12)
                    job = s.write([fea.STEEL_EL], None, [dict(kind="raw", text="*STEP\n*STATIC" + (", SOLVER=ITERATIVE CHOLESKY" if nn > int(os.environ.get("OSJ_ITER_NODES", "150000")) else "")
                                  + "\n*CLOAD\n" + cl_ + "\n*NODE FILE\nU\n*EL FILE\nS\n*NODE PRINT, NSET=STOP, TOTALS=YES\nRF\n*END STEP")], extra=extra)
                else:
                    extra = nset("BORE", bore) + nset("SEAT", seat) + ("*BOUNDARY\nBORE, 1, 3\nSEAT, 1, 3\n" if F20_FIXALL else "*BOUNDARY\nBORE, 1, 2\nSEAT, 3, 3\n")
                    job = s.write([fea.STEEL_EL], None, [dict(kind="static", loads=down, iterative=nn > int(os.environ.get("OSJ_ITER_NODES", "150000")))], extra=extra)
                assert s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000"))) == 0
                vm = s.mises(s.field([b for b in s.read_frd(job) if b["name"] == "STRESS"][-1], 6)); n_ = len(vm); x, y, z = s.xyz[:n_].T
                reg = dict(apron=((x >= c.x_apron - 1e-6) & (x <= c.x_apron + tf + 1e-6) & (z > zt + tf + 1.0) & (z < c.z_seat - 0.5), "apron: tension", FY := 36e3),
                           toe=((np.abs(z - zt) < 1e-6) & (x > c.x_apron + tf + KO) & (np.abs(y) < wf / 2 - KO), "toe plate", 36e3),
                           arms=((z >= za - 1e-6) & (x > c.x_mast + sl.OD / 2 + KO) & (x < -1.6 - KO) & (np.abs(y) > sl.OD / 2 - 0.09), "arms", 36e3))
                if F20_HEEL:                                                  # the rolled corner: everything within the fillet's reach of it, the fillet's own surface included
                    hm_ = (x > c.x_apron - 1e-6) & (x < c.x_apron + tf + F20_HEEL + 1e-6) & (z > zt - 1e-6) & (z < zt + tf + F20_HEEL + 1e-6) & (np.abs(y) < wf / 2 - KO)
                    fv = float(np.nanmax(vm[hm_]))
                    rows.append(dict(build=key_c, model="carriage", where="heel of the rolled angle", mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=float("nan"), first_yield_lb=round(36e3 / fv * 1000, -1)))
                if F20_SLV == "contact":                                      # the walls where the sleeve's ends bear, read on the faces away from the contact line
                    rr_ = np.hypot(x - c.x_mast, y); ri_m = m.ID / 2 - (m.OD / 2 - (sl.ID / 2 - GAPS)); rm_ = rr_
                    if F20_PLAY:                                              # the leaning mast's inside wall: distance from its own axis
                        ri_m = m.ID / 2; zc_ = zs + c.sleeve_len / 2
                        rm_ = np.hypot((x - c.x_mast) * math.cos(TILT) + (z - zc_) * math.sin(TILT), y)
                    for nm, mask, fy in ((("sleeve wall, outside", (np.abs(rr_ - sl.OD / 2) < 2e-3) & (np.abs(y) < sl.OD / 4) & (z > zs + KO) & (z < zs + c.sleeve_len - KO), toe.FY_PIPE),
                                         ("mast wall, inside", (np.abs(rm_ - ri_m) < 2e-3) & (z > zs - 0.5) & (z < zs + c.sleeve_len + 0.5), toe.FY_PIPE))
                                        + ((("sleeve collars, outside", (np.abs(rr_ - (sl.OD / 2 + ct_)) < 2e-3) & (np.abs(y) < sl.OD / 4), toe.FY_PIPE),) if F20_COL else ())):
                        if mask.sum():
                            fv = float(np.nanmax(vm[mask]))
                            rows.append(dict(build=key_c, model="carriage", where=nm, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=float("nan"), first_yield_lb=round(fy / fv * 1000, -1)))
                            fm_ = moving_mean(s.xyz[:n_][mask], vm[mask], PATCH)
                            rows.append(dict(build=key_c, model="carriage", where=nm + ", moving 1/2 in mean", mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fm_), hand_psi_per_kip=float("nan"), first_yield_lb=round(fy / fm_ * 1000, -1)))
                if F20_RELIEF:                                                # readings a second program takes on the same faces: largest von Mises on a face with its edges kept out, and the toe's end face movement
                    U = s.field([b for b in s.read_frd(job) if b["name"] == "DISP"][-1], 3)[:n_]
                    K3, K10 = 3.0 / 25.4, 10.0 / 25.4
                    toe_u = (np.abs(z - zt) < 1e-6) & (x > c.x_apron + K3) & (x < c.x_apron + c.toe_len - K3) & (np.abs(y) < wf / 2 - K3)
                    apr_f = (np.abs(x - (c.x_apron + tf)) < 1e-6) & (np.abs(y) < wf / 2 - K10) & (z > zt + tf + K10) & (z < zt + tf + c.apron_len - K10)
                    tip = np.abs(x - (c.x_apron + c.toe_len)) < 1e-6
                    frow = {"build": key_c, "mesh_h_in": h, "nodes": nn,
                            "toe end face move in per kip": float(np.max(np.linalg.norm(U[tip], axis=1))),
                            "toe underside max psi per kip, 3 mm keep-out": round(float(np.nanmax(vm[toe_u]))),
                            "apron front face max psi per kip, 10 mm keep-out": round(float(np.nanmax(vm[apr_f])))}
                    print(frow, flush=True)
                    merge_rows("fea_toe_carriage_faces.csv", pd.DataFrame([frow]), ["build", "mesh_h_in"])
                for nm, (mask, mode, fy) in reg.items():
                    hv = hand(mode, fy) / (toe.TOE_SCF if nm == "toe" else 1.0)
                    if mask.sum() == 0:
                        continue
                    fv = float(np.nanmax(vm[mask]))
                    rows.append(dict(build=key_c, model="carriage", where=nm, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv), first_yield_lb=round(fy / fv * 1000, -1)))
                    fm_ = moving_mean(s.xyz[:n_][mask], vm[mask], BALL)
                    rows.append(dict(build=key_c, model="carriage", where=nm + ", moving 1 in mean", mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fm_), hand_psi_per_kip=float("nan"), first_yield_lb=round(fy / fm_ * 1000, -1)))
                if F20_GROOVE:                                                # the joint by the inch of its length: the apron's force and moment just above it, then the hand check's formula on them
                    S6g = s.field([b for b in s.read_frd(job) if b["name"] == "STRESS"][-1], 6)[:n_]
                    sl0_ = toe.COVER - F20_TOE0["COVER"]                          # a larger trial cover fillet moves the slab up with it
                    pl_ = (z >= zt + tf + GROOVE_SLAB[0] + sl0_ - 1e-6) & (z <= zt + tf + GROOVE_SLAB[1] + sl0_ + 1e-6) & (x >= c.x_apron - 1e-6) & (x <= c.x_apron + tf + 1e-6)
                    te_ = min(toe.pjp_throat(tf / 2, toe.COVER), tf / 2)
                    bands, tot = joint_bands(y[pl_], x[pl_], S6g[pl_, 2], -wf / 2, wf / 2, c.x_apron + tf / 2, tf, te_)
                    hv = hand("toe to apron", toe.WELD_PSI); worst = max(bands, key=lambda b_: b_[3]); mean_ = float(np.mean([b_[3] for b_ in bands]))
                    for nm, fv in (("toe to apron groove weld, the hardest inch of the joint", worst[3] * 1000.0 / tot), ("toe to apron groove weld, mean over the joint", mean_ * 1000.0 / tot)):
                        rows.append(dict(build=key_c, model="carriage", where=nm, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv), first_yield_lb=round(toe.WELD_PSI / fv * 1000, -1)))
                    grow = {"build": key_c, "mesh_h_in": h, "nodes": nn, "force through the joint, lb per kip (1,000 if the reading is whole)": round(tot, 1), "hardest inch at y, in": worst[0],
                            **{f"psi per kip at y {b_[0]:+.1f} in": round(b_[3] * 1000.0 / tot) for b_ in bands}}
                    print(grow, flush=True); merge_rows("fea_toe_carriage_groove.csv", pd.DataFrame([grow]), ["build", "mesh_h_in"])
                if F20_SIDE:                                                  # the stop's reaction against statics (the side force's torque about the mast over the stop's lever), and the largest stress anywhere clear of supports and load
                    import re
                    dat = (s.dir / f"{job}.dat").read_text(); mrf = re.findall(r"total force.*?\n\s*\n?\s*([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)", dat)
                    rf_y = abs(float(mrf[-1][1])) if mrf else float("nan")
                    rws_ = re.findall(r"forces \(fx,fy,fz\) for set STOP.*?\n\s*\n((?:\s*\d+\s+[-+0-9.eE]+\s+[-+0-9.eE]+\s+[-+0-9.eE]+\s*\n)+)", dat)
                    rw_ = np.array([[float(v_) for v_ in l_.split()] for l_ in rws_[-1].strip().splitlines()]) if rws_ else np.zeros((0, 4))
                    zr_ = np.array([s.xyz[s.idx[int(t_)], 2] for t_ in rw_[:, 0]])                # where the reaction sits in the lap: between 0 (the apron's foot) and 1 (the guide's top) a guide that only pushes can give it
                    lap_at = float((zr_ * rw_[:, 2]).sum() / rw_[:, 2].sum() - (zt + tf)) / toe.GUIDE_LAP if len(rw_) else float("nan")
                    stat = F20_SIDE * 1000.0 * (c.x_toe - c.x_mast + (fp0 - 0.05) / 2) / (c.x_apron + tf / 2 - c.x_mast)
                    srow = {"build": key_c, "mesh_h_in": h, "nodes": nn, "side share": F20_SIDE, "stop reaction lb per kip": round(rf_y, 1), "by statics lb per kip": round(stat, 1), "reaction's height in the lap (0 foot, 1 top)": round(lap_at, 3)}
                    print(srow, flush=True); merge_rows("fea_toe_carriage_side.csv", pd.DataFrame([srow]), ["build", "mesh_h_in"])
                    for nm, mask, fy in (("apron above the stop, side push", (x >= c.x_apron - 1e-6) & (x <= c.x_apron + tf + 1e-6) & (z > zt + tf + toe.GUIDE_LAP + KO) & (z <= zt + tf + toe.GUIDE_LAP + 1.0) & (np.abs(y) < wf / 2 - KO), 36e3),
                                         ("sleeve between its end bands, side push", (np.abs(np.hypot(x - c.x_mast, y) - sl.OD / 2) < 2e-3) & (z > zs + toe.SLEEVE_END + KO) & (z < min(zs + c.sleeve_len - toe.SLEEVE_END, za) - KO), toe.FY_PIPE)):
                        if mask.sum():
                            fv = float(np.nanmax(vm[mask]))
                            rows.append(dict(build=key_c, model="carriage", where=nm, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=float("nan"), first_yield_lb=round(fy / fv * 1000, -1)))
                # arms to sleeve weld: the arms' bending moment at their root (a least-squares line of sigma_x through each arm's depth, on a slab across the arm between the sleeve
                # (or its collar) and the seat plate), over the four fillets' line-group modulus of the hand check; the hand check takes the whole moment P e there
                S6c = s.field([b for b in s.read_frd(job) if b["name"] == "STRESS"][-1], 6)[:n_]
                x_out = c.x_mast + sl.OD / 2 + (float(F20_COL.split(",")[1]) if F20_COL else 0.0); x_sec = (x_out + (-1.6)) / 2; half = max(0.06, (-1.6 - x_out) / 4)
                if -1.6 - x_out > 0.1:
                    Mfe = 0.0; nsl = 0
                    for sg in (1, -1):
                        y_in = sg * (sl.OD / 2 - 0.08); y_out = sg * (sl.OD / 2 - 0.08 + ta)
                        sl_ = (np.abs(x - x_sec) <= half) & (y >= min(y_in, y_out) - 1e-6) & (y <= max(y_in, y_out) + 1e-6) & (z >= za - 1e-6) & (z <= za + ha + 1e-6)
                        if sl_.sum() >= 6:
                            zc_ = za + ha / 2; bfit = np.polyfit(z[sl_] - zc_, S6c[sl_, 0], 1)[0]
                            Mfe += abs(bfit) * ta * ha**3 / 12; nsl += int(sl_.sum())
                    if nsl:
                        Sw2 = 4 * ha**2 / 6 * 0.707 * 0.25
                        fv = Mfe / Sw2; hv = hand("arms to sleeve", toe.WELD_PSI)
                        rows.append(dict(build=key_c, model="carriage", where="arms to sleeve weld, from the arms' moment at their root", mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv),
                                         first_yield_lb=round(toe.WELD_PSI / fv * 1000, -1)))
            if F20_ONLY == "carriage":
                for r_ in rows:
                    print(r_, flush=True)
                merge_rows("fea_toe_carriage.csv", pd.DataFrame(rows), ["build", "model", "where", "mesh_h_in"])
                continue
            # ---- the mast on its base plate on the pad ----
            tag = f"f20_{ktag}_mast_{int(round(h * 1000))}"; s = fea.Solid(tag, FEA / tag)
            s.box(c.x_base0, -wb / 2, -tb, c.base_len, wb, tb, "STEEL", h)
            z0 = c.doubler                                                    # the mast and the jack stand on the doubler's top
            if c.doubler and not DBL_EDGE:
                s.box(c.x_base0, -wb / 2, 0.0, c.doubler_len, wb, z0, "STEEL", h)                       # fused to the base plate over its whole face
            elif c.doubler:
                we = toe.DOUBLER_WELD                                         # the perimeter weld as a strip of this width, fused; the rest of the doubler on the plate through contact
                frame = s.occ.addBox(c.x_base0, -wb / 2, 0.0, c.doubler_len, wb, z0)
                inner = s.occ.addBox(c.x_base0 + we, -wb / 2 + we, 0.0, c.doubler_len - 2 * we, wb - 2 * we, z0)
                s.vols.append((s.occ.cut([(3, frame)], [(3, inner)], removeTool=False)[0][0][1], "STEEL", h)); s.vols.append((inner, "DBL", h))
            wleg = math.ceil(m.t * 16) / 16                                   # the hand check's fillet (toe.Carriage.checks)
            if F20_WELD == "fillet":
                s.cyl(z0 + 0.02, z0 + c.mast_len - 0.02, m.OD / 2, "STEEL", h, x=c.x_mast, r_in=m.ID / 2)        # root gap: the pipe's end does not touch the plate
                ring = s.occ.addCone(c.x_mast, 0.0, z0, 0, 0, wleg, m.OD / 2 + wleg, m.OD / 2 + 0.25 * wleg)                 # the upper toe blunted so the elements there are sound
                core = s.occ.addCylinder(c.x_mast, 0.0, z0 - 1.0, 0, 0, wleg + 2.0, m.OD / 2)
                s.vols.append((s.occ.cut([(3, ring)], [(3, core)])[0][0][1], "STEEL", min(h, wleg / 2)))
            else:
                s.cyl(z0, z0 + c.mast_len, m.OD / 2, "STEEL", h, x=c.x_mast, r_in=m.ID / 2)
            s.box(-J["base_x"] / 2, -J["base_y"] / 2 if J["base_y"] < wb else -wb / 2 + 0.05, z0, J["base_x"], min(J["base_y"], wb - 0.1), 0.03, "STEEL", h)       # the jack's footprint
            s.box(c.x_base0 - 1.5, -wb / 2 - 0.75, -tb - 3.0, c.base_len + 3.0, wb + 1.5, 3.0, "PAD", 2 * h)
            nn, ne = s.mesh(hmax=3 * h)
            wd = dz.WOOD["SP No.2 2x6/4x6"]; Ex = od.E_perp(wd["E"] * od.CM_WET["E"])
            PADM = f"*MATERIAL, NAME=PAD\n*ELASTIC\n{Ex:.6g}, 0.3\n"
            loads, _ = s.traction(lambda X, Y, Z: abs(Z - (z0 + 0.03)) < 1e-6, (0, 0, -1000.0))
            x, y, z = s.xyz.T; rr = np.hypot(x - c.x_mast, y); H = 1000.0 * c.e / c.lever
            for zc, sg in ((zs + toe.SLEEVE_END / 2, -1.0), (zs + c.sleeve_len - toe.SLEEVE_END / 2, 1.0)):
                band = np.where((np.abs(rr - m.OD / 2) < 2e-3) & (np.abs(z - zc) < toe.SLEEVE_END / 2 + h / 2))[0]
                for i in band:
                    t = int(s.nid[i]); loads[t] = loads.get(t, np.zeros(3)) + np.array([sg * H / len(band), 0.0, 0.0])
            if F20_PAD == "contact":
                i5 = s.surfaces(lambda X, Y, Z: abs(Z + tb) < 1e-6 and c.x_base0 - 1e-6 < X < c.x_base0 + c.base_len + 1e-6 and abs(Y) < wb / 2 + 1e-6)
                assert i5, "no face between the base plate and the pad"
                m5, s5 = s.split(i5, {"PAD"})                                 # m5: base plate underside; s5: pad top
                cards = fea.Solid.contact_cards(m5, s5, k=1.0e6, mu=toe.PAD_MU, name="P")
                if DBL_EDGE:
                    i6 = s.surfaces(lambda X, Y, Z: abs(Z) < 1e-6 and c.x_base0 + toe.DOUBLER_WELD - 1e-6 < X < c.x_base0 + c.doubler_len - toe.DOUBLER_WELD + 1e-6 and abs(Y) < wb / 2 - toe.DOUBLER_WELD + 1e-6)
                    m6, s6_ = s.split(i6, {"DBL"}); cards += "\n" + fea.Solid.contact_cards(m6, s6_, k=1.0e6, mu=0.3, name="D")
                job = s.write([fea.STEEL_EL, PADM] + ([fea.STEEL_EL.replace("NAME=STEEL", "NAME=DBL")] if DBL_EDGE else []), lambda X, Y, Z: abs(Z + tb + 3.0) < 1e-6,
                              [dict(kind="nl", loads=loads, head="*STEP, INC=100\n*STATIC\n0.25, 1.0, 1e-5, 0.5")], extra=cards)
            else:
                job = s.write([fea.STEEL_EL, PADM], lambda X, Y, Z: abs(Z + tb + 3.0) < 1e-6, [dict(kind="static", loads=loads, iterative=nn > int(os.environ.get("OSJ_ITER_NODES", "150000")))])
            assert s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000"))) == 0
            blk = [b for b in s.read_frd(job) if b["name"] == "STRESS"][-1]; S6 = s.field(blk, 6); vm = s.mises(S6); n_ = len(vm); x, y, z = s.xyz[:n_].T; rr = np.hypot(x - c.x_mast, y)
            mast = (rr > m.ID / 2 - 1e-3) & (rr < m.OD / 2 + 1e-3) & (z > z0 + 0.5) & (z < z0 + 1.5)
            plate = (z <= 1e-6) & (z >= -tb - 1e-6) & (x > J["base_x"] / 2 + KO) & (np.abs(y) < wb / 2 - KO) & (x < c.x_base0 + c.base_len - KO)
            padt = (np.abs(z + tb) < 1e-6) & (x > c.x_base0 + KO) & (x < c.x_base0 + c.base_len - KO) & (np.abs(y) < wb / 2 - KO)
            for nm, mask, mode, fy, val in (("mast", mast, "mast: bending", toe.FY_PIPE, vm), ("base plate", plate, "base plate: bending", 36e3, vm), ("pad under the plate", padt, "base plate on its wood pad", None, -S6[:, 2])):
                if mask.sum() == 0:
                    continue
                fy = fy or dz.WOOD["SP No.2 2x6/4x6"]["Fc_perp"] * od.CM_WET["Fc_perp"]
                fv = float(np.nanmax(val[mask])); hv = hand(mode, fy)
                rows.append(dict(build=key_m, model="mast and base", where=nm, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv), first_yield_lb=round(fy / fv * 1000, -1)))
            if F20_WELD == "fillet":                                           # the weld's line force from the plate's face under it, on the throat, by 15 deg sectors
                ang = np.degrees(np.arctan2(y, x - c.x_mast)); under = (np.abs(z - z0) < 1e-6) & (rr > m.OD / 2 - 1e-3) & (rr < m.OD / 2 + wleg + 1e-3)
                sec = [float(np.nanmean(S6[under & (ang >= a0) & (ang < a0 + 15), 2])) for a0 in range(-180, 180, 15) if (under & (ang >= a0) & (ang < a0 + 15)).sum() >= 3]
                fv = max(abs(v) for v in sec) / 0.707; hv = hand("mast to base plate", toe.WELD_PSI)
                rows.append(dict(build=key_m, model="mast and base", where="mast weld, on the throat", mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv), first_yield_lb=round(toe.WELD_PSI / fv * 1000, -1)))
            # the pad's pressure as a mean over a patch: the peak sits under the plate's edge and grows with the mesh like a corner stress
            pz = -S6[:, 2]; ip = np.where(padt)[0]; best = 0.0; PT = toe.PAD_PATCH
            for xc in np.arange(c.x_base0 + KO + PT / 2, c.x_base0 + c.base_len - KO - PT / 2 + 1e-9, PT / 4):
                for yc in np.arange(-wb / 2 + KO + PT / 2, wb / 2 - KO - PT / 2 + 1e-9, PT / 4):
                    sel = ip[(np.abs(x[ip] - xc) <= PT / 2 + 1e-9) & (np.abs(y[ip] - yc) <= PT / 2 + 1e-9)]
                    if len(sel) >= 4:
                        best = max(best, float(np.nanmean(pz[sel])))
            if best > 0:
                fyp = dz.WOOD["SP No.2 2x6/4x6"]["Fc_perp"] * od.CM_WET["Fc_perp"]
                rows.append(dict(build=key_m, model="mast and base", where=toe.PAD_PATCH_ROW, mesh_h_in=h, nodes=nn, fe_psi_per_kip=round(best, 1),
                                 hand_psi_per_kip=round(hand("base plate on its wood pad", fyp)), first_yield_lb=round(fyp / best * 1000, -1)))
            for r_ in rows:
                print(r_, flush=True)
            merge_rows("fea_toe_carriage.csv", pd.DataFrame(rows), ["build", "model", "where", "mesh_h_in"])
    print(pd.read_csv(TAB / "fea_toe_carriage.csv").to_string(index=False))

# %% [markdown]
# ## f21: the shop-built shore saddle, bolts carrying the whole load
# The welded saddle of `osj/tools/shores.py` (JOINTS) bolted to the lower 4x4 with its seat clear of the post's end, so
# every pound passes through the bolts: straps and seat fused (welded), bolts tight in the straps' holes, loose in the
# post's holes by the hole slack, bearing through contact; the upper post stands on the seat through contact. Load: the
# joint's hand limit. Read: how much the saddle slips on the post, the wood's bearing stress on the holes, the bolts',
# straps' and seat's stress. OSJ_F21_KEYS (saddle,saddle4), OSJ_F21_H (mesh, in), OSJ_F21_SLACK (hole over bolt, in),
# OSJ_F21_LB (load), OSJ_F21_INC (the step's increment line). The key `scab` runs the wood-scab joint (`f21_scab`): two posts
# end to end with a 1 in gap, two 2x4 scabs, bolts through both posts.
# Writes results/tables/fea_shore_joint.csv.

# %%
def f21_scab(key, j, D, nb, pt, SL, P, b, GAP):
    """The wood-scab joint: two posts end to end with a gap between their ends, so every pound passes from the upper post's
    bolts through the two scabs to the lower post's bolts. Scabs are 2x4 laid flat on two opposite faces, grain along the
    posts, drilled at bolt size (taken tight: bolts fused to the scabs); the posts' holes are over the bolt by the slack and
    bear through contact. Lower bolts rest on the bottom of their holes, upper bolts against the top of theirs."""
    import gmsh
    from osj.tools import shores as shr21, fasteners as fa21
    from osj.data import WOOD as WOOD21, CM_WET as CM21
    out = []
    G = 1.0; ts_, ws = j["side_t"], b                                         # gap between the posts' ends; the scab's thickness and width (2x4 flat)
    e, grp = j["end_in"], (nb - 1) * pt
    zlo = [-G / 2 - e - i * pt for i in range(nb)]; zup = [G / 2 + e + i * pt for i in range(nb)]
    blo = [z0 - SL / 2 + 0.002 for z0 in zlo]; bup = [z0 + SL / 2 - 0.002 for z0 in zup]          # bolt axes
    Ls = j["scab_len"]; z_lo, z_top = -G / 2 - e - grp - 4.0, G / 2 + e + grp + 4.0
    for h in [float(x) for x in os.environ.get("OSJ_F21_H", "0.25").split(",")]:
        tag = f"f21_{key}_{int(round(h * 1000))}" + ("" if SL == shr21.HOLE_SLACK else f"_s{int(round(SL * 1000))}")
        s = fea.Solid(tag, FEA / tag)
        lo = s.occ.addBox(-b / 2, -b / 2, z_lo, b, b, -G / 2 - z_lo); up = s.occ.addBox(-b / 2, -b / 2, G / 2, b, b, z_top - G / 2)
        for z0 in zlo:
            lo = s.occ.cut([(3, lo)], [(3, s.occ.addCylinder(-b, 0, z0, 2 * b, 0, 0, D / 2 + SL / 2))])[0][0][1]
        for z0 in zup:
            up = s.occ.cut([(3, up)], [(3, s.occ.addCylinder(-b, 0, z0, 2 * b, 0, 0, D / 2 + SL / 2))])[0][0][1]
        s.vols.append((lo, "LO", 2 * h)); s.vols.append((up, "UP", 2 * h))
        axes = zlo + zup + blo + bup
        s.refine = [(lambda X, Y, Z: any(math.hypot(Y, Z - z0) < D / 2 + SL / 2 + 0.01 for z0 in axes), min(h, D / 2))]   # the holes are curved: elements no larger than half a bolt there
        for sg in (-1, 1):
            sc = s.occ.addBox(sg * (b / 2 + GAP) - (ts_ if sg < 0 else 0), -ws / 2, -Ls / 2, ts_, ws, Ls)
            for z0 in blo + bup:
                sc = s.occ.cut([(3, sc)], [(3, s.occ.addCylinder(-b, 0, z0, 2 * b, 0, 0, D / 2))])[0][0][1]
            s.vols.append((sc, "SCAB", 2 * h))
        xb = b / 2 + GAP + ts_
        for z0 in blo + bup:
            s.vols.append((s.occ.addCylinder(-xb, 0, z0, 2 * xb, 0, 0, D / 2), "BOLT", min(h, D / 4)))
        nn, ne = s.mesh(hmax=2 * h)
        bbx = lambda tg: gmsh.model.getBoundingBox(2, tg)
        cyl = lambda r_, zc: [tg for d_, tg in gmsh.model.getEntities(2) if abs((bbx(tg)[5] - bbx(tg)[2]) / 2 - r_) < 2e-3 and abs((bbx(tg)[5] + bbx(tg)[2]) / 2 - zc) < 2e-3
                              and bbx(tg)[0] > -b / 2 - GAP - 1e-3 and bbx(tg)[3] < b / 2 + GAP + 1e-3 and bbx(tg)[3] - bbx(tg)[0] > 0.5]
        cards = ""
        for i, (z0, zb_) in enumerate(list(zip(zlo, blo)) + list(zip(zup, bup))):
            fb_, fh_ = cyl(D / 2, zb_), cyl(D / 2 + SL / 2, z0)
            assert fb_ and fh_, f"bolt {i}: surfaces not found ({len(fb_)}, {len(fh_)})"
            cards += ("\n" if cards else "") + fea.Solid.contact_cards(s.faces(fb_), s.faces(fh_), k=1.0e6, mu=0.3, name=f"B{i}")
        x, y, z = s.xyz.T
        top = (np.abs(z - z_top) < 1e-6)
        nset = lambda nm, mask: f"*NSET, NSET={nm}\n" + "\n".join(", ".join(str(int(t)) for t in s.nid[mask][i:i + 12]) for i in range(0, int(mask.sum()), 12)) + "\n"
        hold = np.where((np.abs(z + Ls / 2) < 1e-6) & (np.abs(np.abs(x) - (b / 2 + GAP + ts_)) < 1e-6))[0][:4]          # weak springs on the scabs' lower ends until the bolts bear
        hold = np.concatenate([hold, np.where((np.abs(z - G / 2) < 1e-6) & (np.abs(np.abs(x) - b / 2) < 1e-6) & (np.abs(np.abs(y) - b / 2) < 1e-6))[0][:2]])   # and the upper post's foot
        e0 = int(max(int(ids.max()) for ids, _ in s.elems.values())) + 1
        spr = "".join(f"*ELEMENT, TYPE=SPRING1, ELSET=WK{dof}\n" + "\n".join(f"{e0 + 10 * dof + i}, {int(s.nid[t])}" for i, t in enumerate(hold)) + f"\n*SPRING, ELSET=WK{dof}\n{dof}\n{20.0!r}\n" for dof in (1, 2, 3))
        extra = cards.rstrip("\n") + "\n" + nset("TOPN", top) + "*BOUNDARY\nTOPN, 1, 2\n" + spr
        down, _ = s.traction(lambda X, Y, Z: abs(Z - z_top) < 1e-6, (0, 0, -P))
        EL = WOOD21[shr21.POST["grade"]]["E"] * CM21["E"]; ES = WOOD21["SP No.2 2x4/4x4"]["E"] * CM21["E"]
        job = s.write([fea.pine(EL, "LO"), fea.pine(EL, "UP"), fea.pine(ES, "SCAB"), fea.STEEL_EL.replace("NAME=STEEL", "NAME=BOLT")], lambda X, Y, Z: abs(Z - z_lo) < 1e-6,
                      [dict(kind="nl", loads=down, head="*STEP, INC=200\n*STATIC\n" + os.environ.get("OSJ_F21_INC", "0.05, 1.0, 1e-6, 0.2"))],
                      orient={"O_LO": (0, 0, 1, 1, 0, 0), "O_UP": (0, 0, 1, 1, 0, 0), "O_SCAB": (0, 0, 1, 1, 0, 0)}, extra=extra)
        rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "7200")))
        blks = s.read_frd(job)
        if not any(b_["name"] == "STRESS" for b_ in blks):
            print(f"{tag}: the solver wrote no results (exit {rc}); {no_results_cause(s, job)}", flush=True); NO_RESULTS.append(tag)
            out.append(dict(joint=key, mesh_h_in=h, nodes=nn, slack_in=SL, load_lb=P, finished=False))
            merge_rows("fea_shore_joint.csv", pd.DataFrame(out[-1:]), ["joint", "mesh_h_in", "slack_in", "load_lb"])
            continue
        S6 = s.field([b_ for b_ in blks if b_["name"] == "STRESS"][-1], 6); vm = s.mises(S6); n_ = len(vm); x, y, z = s.xyz[:n_].T
        U = s.field([b_ for b_ in blks if b_["name"] == "DISP"][-1], 3)[:n_]
        el_of = {}
        for mat, (ids, conn) in s.elems.items():
            for c_ in conn:
                for nd in c_:
                    el_of.setdefault(int(nd), mat)
        matn = np.array([el_of.get(int(t), "") for t in s.nid[:n_]])
        lo_m, up_m, sc_m, bo_m = (matn == "LO"), (matn == "UP"), (matn == "SCAB"), (matn == "BOLT")
        slip = float(np.mean(U[up_m & (np.abs(z - (G / 2 + 0.25)) < 0.3), 2]) - np.mean(U[lo_m & (np.abs(z - (-G / 2 - 0.25)) < 0.3), 2]))   # the posts' ends close up by this
        fe_w = 11200.0 * fa21.G_SP
        per = []
        for z0 in zlo:                                                       # lower post: bolts bear on the bottom of its holes
            hm = lo_m & (np.abs(np.sqrt((z - z0)**2 + y**2) - (D / 2 + SL / 2)) < 2e-3) & (z < z0 - 0.35 * D)
            per.append((float(np.nanmax(-S6[hm, 2])) if hm.sum() else float("nan"), float(np.nanmean(np.clip(-S6[hm, 2], 0, None))) if hm.sum() else float("nan")))
        for z0 in zup:                                                       # upper post: it bears down on the top of its bolts
            hm = up_m & (np.abs(np.sqrt((z - z0)**2 + y**2) - (D / 2 + SL / 2)) < 2e-3) & (z > z0 + 0.35 * D)
            per.append((float(np.nanmax(-S6[hm, 2])) if hm.sum() else float("nan"), float(np.nanmean(np.clip(-S6[hm, 2], 0, None))) if hm.sum() else float("nan")))
        psc = []
        for zb_, side in [(v, 1) for v in blo] + [(v, -1) for v in bup]:     # scabs: on the lower bolts they bear down on the top of the hole; on the upper ones the bolts push down on the bottom
            hm = sc_m & (np.abs(np.sqrt((z - zb_)**2 + y**2) - D / 2) < 2e-3) & (side * (z - zb_) > 0.35 * D)
            psc.append(float(np.nanmean(np.clip(-S6[hm, 2], 0, None))) if hm.sum() else float("nan"))
        ks_hand = nb * 2 * fa21.slip_modulus(D, False) / 2                   # two shear planes a bolt, two groups in series
        out.append(dict(joint=key, mesh_h_in=h, nodes=nn, slack_in=SL, load_lb=P, finished=rc == 0, slip_in=-slip, stiffness_lb_in=P / max(-slip, 1e-9), stiffness_hand_lb_in=ks_hand,
                        wood_peak_psi=max(p_[0] for p_ in per), wood_mean_psi=max(p_[1] for p_ in per), wood_mean_by_bolt=" ".join(f"{p_[1]:.0f}" for p_ in per),
                        wood_dowel_bearing_psi=fe_w, wood_hand_psi=P / (nb * D * b), bolt_mises_psi=float(np.nanmax(vm[bo_m])), bolt_fyb_psi=fa21.BOLT_FYB,
                        scab_mean_psi=max(psc), scab_hand_psi=P / (nb * D * 2 * ts_), scab_mises_psi=float(np.nanmax(vm[sc_m & (np.abs(y) > D)]))))
        print(out[-1], flush=True)
        merge_rows("fea_shore_joint.csv", pd.DataFrame(out[-1:]), ["joint", "mesh_h_in", "slack_in", "load_lb"])
    return out


if want("f21"):
    import gmsh
    from osj.tools import shores as shr21, fasteners as fa21
    from osj.data import WOOD as WOOD21, CM_WET as CM21
    rows = []
    for key in os.environ.get("OSJ_F21_KEYS", "saddle").split(","):
        j = shr21.joint_parts(key); D, nb, pt = j["D"], j["bolts"], j["pitch"]; ts, tst, ws = j.get("seat_t"), j["side_t"], j.get("strap_w")
        SL = float(os.environ.get("OSJ_F21_SLACK", str(shr21.HOLE_SLACK))); P = float(os.environ.get("OSJ_F21_LB", j["limit_lb"]))
        b = shr21.POST["d"]; GAP = 0.03; CLR = 1.0                              # strap clear of the post's face; seat clear of the post's end
        if j["kind"] == "scab":
            rows += f21_scab(key, j, D, nb, pt, SL, P, b, GAP)
            continue
        zb = [-CLR - j["end_in"] - i * pt for i in range(nb)]                   # bolt axes; z = 0 is the seat's underside
        z_foot = zb[-1] - shr21.STRAP_FOOT; z_lo = z_foot - 4.0; Lu = 8.0
        for h in [float(x) for x in os.environ.get("OSJ_F21_H", "0.25").split(",")]:
            tag = f"f21_{key}_{int(round(h * 1000))}" + ("" if SL == shr21.HOLE_SLACK else f"_s{int(round(SL * 1000))}")
            s = fea.Solid(tag, FEA / tag)
            lo = s.occ.addBox(-b / 2, -b / 2, z_lo, b, b, -CLR - z_lo)
            for z0 in zb:                                                       # the post's holes, over the bolt by the slack
                lo = s.occ.cut([(3, lo)], [(3, s.occ.addCylinder(-b, 0, z0, 2 * b, 0, 0, D / 2 + SL / 2))])[0][0][1]
            s.vols.append((lo, "LO", min(h, D / 2)))                       # the holes are curved: elements no larger than half a bolt there
            for sg in (-1, 1):                                                  # the straps, drilled at bolt size
                st = s.occ.addBox(sg * (b / 2 + GAP) - (tst if sg < 0 else 0), -ws / 2, z_foot, tst, ws, ts + 2.0 - z_foot)
                for z0 in zb:
                    st = s.occ.cut([(3, st)], [(3, s.occ.addCylinder(-b, 0, z0 - SL / 2 + 0.002, 2 * b, 0, 0, D / 2))])[0][0][1]
                s.vols.append((st, "STEEL", h))
            s.box(-b / 2 - GAP, -ws / 2, 0.0, b + 2 * GAP, ws, ts, "STEEL", h)  # the seat, between the straps
            xb = b / 2 + GAP + tst
            for z0 in zb:                                                       # the bolts, resting 0.002 in above the bottom of the post's holes
                s.vols.append((s.occ.addCylinder(-xb, 0, z0 - SL / 2 + 0.002, 2 * xb, 0, 0, D / 2), "BOLT", min(h, D / 4)))
            s.box(-b / 2, -b / 2, ts, b, b, Lu, "UP", 2 * h)
            nn, ne = s.mesh(hmax=2 * h)
            i5 = s.surfaces(lambda X, Y, Z: abs(Z - ts) < 1e-6 and abs(X) < b / 2 and abs(Y) < b / 2)
            m5, s5 = s.split(i5, {"UP"})                                         # the upper post only stands on the seat
            cards = fea.Solid.contact_cards(m5, s5, k=1.0e6, mu=0.3, name="S")
            bbx = lambda tg: gmsh.model.getBoundingBox(2, tg)
            cyl = lambda r_, zc: [tg for d_, tg in gmsh.model.getEntities(2) if abs((bbx(tg)[5] - bbx(tg)[2]) / 2 - r_) < 2e-3 and abs((bbx(tg)[5] + bbx(tg)[2]) / 2 - zc) < 2e-3
                                  and bbx(tg)[0] > -b / 2 - GAP - 1e-3 and bbx(tg)[3] < b / 2 + GAP + 1e-3 and bbx(tg)[3] - bbx(tg)[0] > 0.5]
            for i, z0 in enumerate(zb):
                fb_, fh_ = cyl(D / 2, z0 - SL / 2 + 0.002), cyl(D / 2 + SL / 2, z0)
                assert fb_ and fh_, f"bolt {i}: surfaces not found ({len(fb_)}, {len(fh_)})"
                cards += "\n" + fea.Solid.contact_cards(s.faces(fb_), s.faces(fh_), k=1.0e6, mu=0.3, name=f"B{i}")
            x, y, z = s.xyz.T
            top = (np.abs(z - (ts + Lu)) < 1e-6)                                 # the upper post's top: loaded, held sideways
            nset = lambda nm, mask: f"*NSET, NSET={nm}\n" + "\n".join(", ".join(str(int(t)) for t in s.nid[mask][i:i + 12]) for i in range(0, int(mask.sum()), 12)) + "\n"
            hold = np.where((np.abs(z - z_foot) < 1e-6) & (np.abs(np.abs(x) - (b / 2 + GAP + tst)) < 1e-6))[0][:4]      # weak springs on the straps' feet until the bolts bear
            e0 = int(max(int(ids.max()) for ids, _ in s.elems.values())) + 1
            spr = "".join(f"*ELEMENT, TYPE=SPRING1, ELSET=WK{dof}\n" + "\n".join(f"{e0 + 10 * dof + i}, {int(s.nid[t])}" for i, t in enumerate(hold)) + f"\n*SPRING, ELSET=WK{dof}\n{dof}\n{20.0!r}\n" for dof in (1, 2, 3))
            extra = cards.rstrip("\n") + "\n" + nset("TOPN", top) + "*BOUNDARY\nTOPN, 1, 2\n" + spr
            down, _ = s.traction(lambda X, Y, Z: abs(Z - (ts + Lu)) < 1e-6, (0, 0, -P))
            EL = WOOD21[shr21.POST["grade"]]["E"] * CM21["E"]
            job = s.write([fea.pine(EL, "LO"), fea.pine(EL, "UP"), fea.STEEL_EL, fea.STEEL_EL.replace("NAME=STEEL", "NAME=BOLT")], lambda X, Y, Z: abs(Z - z_lo) < 1e-6,
                          [dict(kind="nl", loads=down, head="*STEP, INC=200\n*STATIC\n" + os.environ.get("OSJ_F21_INC", "0.05, 1.0, 1e-6, 0.2"))], orient={"O_LO": (0, 0, 1, 1, 0, 0), "O_UP": (0, 0, 1, 1, 0, 0)}, extra=extra)
            rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "7200")))
            blks = s.read_frd(job)
            if not any(b_["name"] == "STRESS" for b_ in blks):               # the solver wrote no results: say so and keep the row as unfinished
                print(f"{tag}: the solver wrote no results (exit {rc}); {no_results_cause(s, job)}", flush=True); NO_RESULTS.append(tag)
                rows.append(dict(joint=key, mesh_h_in=h, nodes=nn, slack_in=SL, load_lb=P, finished=False))
                merge_rows("fea_shore_joint.csv", pd.DataFrame(rows[-1:]), ["joint", "mesh_h_in", "slack_in", "load_lb"])
                continue
            S6 = s.field([b_ for b_ in blks if b_["name"] == "STRESS"][-1], 6); vm = s.mises(S6); n_ = len(vm); x, y, z = s.xyz[:n_].T
            U = s.field([b_ for b_ in blks if b_["name"] == "DISP"][-1], 3)[:n_]
            el_of = {}
            for mat, (ids, conn) in s.elems.items():
                for c_ in conn:
                    for nd in c_:
                        el_of.setdefault(int(nd), mat)
            matn = np.array([el_of.get(int(t), "") for t in s.nid[:n_]])
            lo_m, up_m, st_m, bo_m = (matn == "LO"), (matn == "UP"), (matn == "STEEL"), (matn == "BOLT")
            slip = float(np.mean(U[st_m & (np.abs(z - z_foot) < 1e-6), 2]) - np.mean(U[lo_m & (np.abs(z - (z_foot - 1.0)) < 2 * h), 2]))
            fe_w = 11200.0 * fa21.G_SP                                           # dowel bearing strength of the wood along the grain
            per = []
            for z0 in zb:                                                        # each hole: the wood's bearing stress on its lower half
                hm = lo_m & (np.abs(np.sqrt((z - z0)**2 + y**2) - (D / 2 + SL / 2)) < 2e-3) & (z < z0 - 0.35 * D)
                per.append((float(np.nanmax(-S6[hm, 2])) if hm.sum() else float("nan"), float(np.nanmean(np.clip(-S6[hm, 2], 0, None))) if hm.sum() else float("nan")))
            ks_hand = nb * 2 * fa21.slip_modulus(D, True)                        # the bolts' slip modulus, two shear planes each
            seat_m = st_m & (z > 1e-6) & (z < ts - 1e-6) & (np.abs(x) < b / 2 - 0.25)
            strap_m = st_m & (np.abs(x) > b / 2 + GAP + 1e-6) & (np.abs(y) > D)   # the straps away from the holes' edges
            rows.append(dict(joint=key, mesh_h_in=h, nodes=nn, slack_in=SL, load_lb=P, finished=rc == 0, slip_in=-slip, stiffness_lb_in=P / max(-slip, 1e-9), stiffness_hand_lb_in=ks_hand,
                             wood_peak_psi=max(p_[0] for p_ in per), wood_mean_psi=max(p_[1] for p_ in per), wood_mean_by_bolt=" ".join(f"{p_[1]:.0f}" for p_ in per),
                             wood_dowel_bearing_psi=fe_w, wood_hand_psi=P / (nb * D * b), bolt_mises_psi=float(np.nanmax(vm[bo_m])), bolt_fyb_psi=fa21.BOLT_FYB,
                             strap_mises_psi=float(np.nanmax(vm[strap_m])) if strap_m.sum() else float("nan"), seat_mises_psi=float(np.nanmax(vm[seat_m])) if seat_m.sum() else float("nan"),
                             seat_hand_psi=shr21.FY_PLATE * P / j["seat_lb"]))
            print(rows[-1], flush=True)
            merge_rows("fea_shore_joint.csv", pd.DataFrame(rows[-1:]), ["joint", "mesh_h_in", "slack_in", "load_lb"])


# %% [markdown]
# ## f22: a site-kit pad on clay, loaded to failure of the ground
# A kit pad (`osj/kit.py` PADS: its boards in layers, each layer its own body, grain alternating) under a jack's
# square base plate, on a block of clay. Clay: undrained, elastic E = EU_SU x Su, then plastic at sqrt(3) x Su (von
# Mises, the undrained shear strength in pure shear). Su from a soil case of `osj/soil.py`: q_allow = 5.14 Su / 3.
# Layers on each other and the pad on the clay through contact (they can part at the edges); the plate bonded to the
# top board. A quarter model (two symmetry planes). The load is ramped toward 1.5 times the clay's ultimate on the whole
# bottom layer and the run goes as far as it converges.
# Read: the plate's settlement against load; the load at the kit's allowable (soil case q_allow on the kit's footprint,
# `Pad.footprint`); the ultimate the model reaches (settlement of 10 % of the bottom layer's least width, or the last
# converged load as a lower bound); model allowable = ultimate / 3 against the kit's figure.
# OSJ_F22_PADS (A,B,C), OSJ_F22_SOILS (soil keys), OSJ_F22_H (mesh under the pad, in), OSJ_F22_JACK (X1).
# Writes results/tables/fea_pad_soil.csv.

# %%
if want("f22"):
    from osj import soil as sl22, kit as kit22, geotech as gt22
    EU_SU = float(os.environ.get("OSJ_F22_EU", "300"))   # undrained Young's modulus over Su for soft to firm clay (recalled*); OSJ_F22_EU brackets it
    NU_CLAY = 0.45                                 # near-incompressible (undrained); 0.5 would lock the elements
    j22 = dz.BY_KEY[os.environ.get("OSJ_F22_JACK", "X1")]
    bp, tp = j22.base
    for pk in os.environ.get("OSJ_F22_PADS", "A,B,C").split(","):
        pad = kit22.PADS[pk]
        for sk in os.environ.get("OSJ_F22_SOILS", "hou_worst").split(","):
            soil = sl22.by_key()[sk]
            Su = soil.q_psf * gt22.FS_BEARING / gt22.NC_SURFACE / 144.0          # psi
            for h in [float(x) for x in os.environ.get("OSJ_F22_H", "1.0").split(",")]:
                tag = f"f22_pad{pk}_{sk}_{int(round(h * 1000))}" + ("" if EU_SU == 300.0 else f"_eu{int(EU_SU)}"); s = fea.Solid(tag, FEA / tag)
                # the layers, top down; layer i has its grain along x when i is even (pad A's grain), along y when odd
                dims, z = [], 0.0
                for l_ in pad.layers:
                    dims.append((l_.length if len(dims) % 2 == 0 else l_.width, l_.width if len(dims) % 2 == 0 else l_.length, l_.t))
                ztop = sum(d[2] for d in dims)
                zc = ztop
                for i, (dx, dy, t_) in enumerate(dims):
                    s.box(0, 0, zc - t_, dx / 2, dy / 2, t_, f"L{i}", h); zc -= t_
                s.box(0, 0, ztop, bp / 2, bp / 2, tp, "STEEL", min(h, 0.5))
                bx, by = dims[-1][0], dims[-1][1]; B = min(bx, by)
                W = 3.0 * max(bx, by); D = 2.0 * max(bx, by)
                s.box(0, 0, -D, W / 2, W / 2, D, "CLAY", max(3.0, 6 * h))                          # far clay, coarse
                s.box(0, 0, -B, bx / 2 + B / 2, by / 2 + B / 2, B, "CLAY", 2 * h)                  # clay under and around the pad, finer
                nn, ne = s.mesh(hmax=max(3.0, 6 * h))
                cards = []
                zc = ztop
                for i in range(len(dims)):                                                         # each interface below layer i parts
                    zc -= dims[i][2]
                    lo_x, lo_y = (dims[i + 1][0], dims[i + 1][1]) if i + 1 < len(dims) else (W, W)
                    ux, uy = min(dims[i][0], lo_x) / 2, min(dims[i][1], lo_y) / 2
                    tags_ = s.surfaces(lambda X, Y, Z, zc=zc, ux=ux, uy=uy: abs(Z - zc) < 1e-6 and X < ux + 1e-6 and Y < uy + 1e-6)
                    m_, s_ = s.split(tags_, {f"L{k}" for k in range(i + 1)} | {"STEEL"})
                    cards.append(fea.Solid.contact_cards(m_, s_, k=(1.0e4 if i + 1 == len(dims) else 1.0e6), mu=(0.3 if i + 1 == len(dims) else 0.4), name=f"P{i}"))
                sym = lambda pred: s.surf_nodes(pred)
                bc = ["*NSET, NSET=SYMX"] + [", ".join(str(n) for n in v[k:k + 12]) for v in [sym(lambda X, Y, Z: abs(X) < 1e-6)] for k in range(0, len(v), 12)]
                bc += ["*NSET, NSET=SYMY"] + [", ".join(str(n) for n in v[k:k + 12]) for v in [sym(lambda X, Y, Z: abs(Y) < 1e-6)] for k in range(0, len(v), 12)]
                bc += ["*BOUNDARY", "SYMX, 1, 1", "SYMY, 2, 2"]
                Pmax = 1.5 * gt22.NC_SURFACE * Su * bx * by                                        # whole pad (both halves), lb
                loads, _ = s.traction(lambda X, Y, Z: abs(Z - (ztop + tp)) < 1e-6, (0, 0, -Pmax / 4))
                mon = s.nearest(0, 0, ztop + tp)
                clay = (f"*MATERIAL, NAME=CLAY\n*ELASTIC\n{EU_SU * Su:.6g}, {NU_CLAY}\n*PLASTIC\n{math.sqrt(3) * Su:.6g}, 0.\n{math.sqrt(3) * Su * 1.001:.6g}, 1.0\n")
                woods = [fea.pine(1.4e6, f"L{i}") for i in range(len(dims))]
                orient = {f"O_L{i}": ((1, 0, 0, 0, 1, 0) if i % 2 == 0 else (0, 1, 0, -1, 0, 0)) for i in range(len(dims))}
                inc = os.environ.get("OSJ_F22_INC", "0.02, 1.0, 1e-6, 0.05")
                step = ("*STEP, INC=400\n*STATIC\n" + inc + "\n*CLOAD\n" + "\n".join(f"{n}, 3, {f[2]:.8g}" for n, f in loads.items()) +
                        "\n*NODE PRINT, NSET=MON\nU\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP")
                job = s.write([fea.STEEL_EL, clay] + woods, lambda X, Y, Z: abs(Z + D) < 1e-6 or abs(X - W / 2) < 1e-6 or abs(Y - W / 2) < 1e-6,
                              [dict(kind="raw", text=step)], orient=orient, monitor=str(mon), extra="\n".join(bc + cards))
                rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "14400")))
                cur = s.monitor_curve(job)
                if not cur:
                    print(f"{tag}: the solver wrote no results (exit {rc}); {no_results_cause(s, job)}", flush=True); NO_RESULTS.append(tag)
                a_, b_ = pad.footprint(bp); P_kit = soil.q_psf * (a_ * b_ - math.pi / 4 * dz.pad_hole_d(j22) ** 2) / 144.0
                f_ = np.array([c[0] for c in cur]); u_ = np.array([c[1] for c in cur]); P_ = f_ * Pmax
                u_kit = float(np.interp(P_kit, P_, u_)) if len(P_) and P_.max() >= P_kit else float("nan")
                u_lim = 0.10 * B
                hit = np.nonzero(u_ >= u_lim)[0]
                P_ult = float(np.interp(u_lim, u_[: hit[0] + 1], P_[: hit[0] + 1])) if len(hit) else (float(P_.max()) if len(P_) else float("nan"))
                row = dict(pad=pk, soil=sk, jack=j22.key, mesh_h_in=h, nodes=nn, su_psi=Su, q_allow_psf=soil.q_psf, eu_psi=EU_SU * Su, load_max_lb=Pmax,
                           reached_lb=float(P_.max()) if len(P_) else float("nan"), finished=bool(len(hit)) or (len(P_) and P_.max() >= 0.999 * Pmax),
                           ult_by="settlement 10 % of width" if len(hit) else "last converged load (lower bound)",
                           kit_allow_lb=P_kit, kit_footprint_in=f"{a_:.1f} x {b_:.1f}", settle_at_kit_in=u_kit, ult_lb=P_ult, model_allow_lb=P_ult / gt22.FS_BEARING,
                           ratio_model_kit=P_ult / gt22.FS_BEARING / P_kit, ult_hand_whole_pad_lb=gt22.NC_SURFACE * Su * bx * by,
                           ult_hand_kit_shape_lb=gt22.NC_SURFACE * (1 + 0.2 * min(a_, b_) / max(a_, b_)) * Su * a_ * b_,      # the kit's footprint with Skempton's shape factor (recalled*)
                           ult_hand_whole_shape_lb=gt22.NC_SURFACE * (1 + 0.2 * B / max(bx, by)) * Su * bx * by, eu_su=EU_SU)
                print(row, flush=True)
                merge_rows("fea_pad_soil.csv", pd.DataFrame([row]), ["pad", "soil", "jack", "mesh_h_in", "eu_su"])

# %% [markdown]
# ## f23 - a swing guide of the toe-jack carriage, pushed sideways by the apron (`toe.guide_mounts`)
# One guide: a 2 x 2 x 1/4 angle with its rolled fillet, standing on its wing (a block held at the edge that is welded to
# the base plate), its foot fused to the wing. The apron's side edge pushes 1,000 lb on the inside of one leg over the
# top `toe.GUIDE_LAP`, the apron's own thickness wide, as at full lift. Linear. The wing's root is not read: its force and
# moment are fixed by statics and are a hand check. Read on the angle 3 mm clear of the foot and of the push: near the
# foot (compared with the hand figure, force x arm over the angle's section modulus about the axis along the pushed
# leg) and on the back of the pushed leg behind the push (the leg bending across its width, which the hand check does
# not see). Keys from OSJ_F23_KEYS, mesh of the angle from OSJ_F23_H (in). Trials: OSJ_F23_ANGLE "leg,thickness" (another
# angle), OSJ_F23_PUSH=heel (the guide set so the apron's edge bears in line with the leg that stands out, at the heel,
# instead of on the middle of the pushed leg). Writes results/tables/fea_toe_guides.csv.
# OSJ_F23_ROOT=pjp holds the wing as its double-bevel groove weld does (the middle of the root, `toe.PJP_LOSS` each side of
# mid-thickness, not fused) and reads the root's reactions by the inch of its length against the hand figure, which spreads
# them evenly (fea_toe_guides_root.csv).

# %%
if want("f23"):
    from osj.tools import toe
    import gmsh
    KO = 3.0 / 25.4
    for key in os.environ.get("OSJ_F23_KEYS", ",".join(k for k, c in toe.BUILDS.items() if c.guides)).split(","):
        c = toe.BUILDS[key]; leg, tg = (float(v) for v in os.environ.get("OSJ_F23_ANGLE", f"{toe.GUIDE_ANGLE['leg']},{toe.GUIDE_ANGLE['t']}").split(",")); tb = c.base[0]; tf = c.front[0]
        at = os.environ.get("OSJ_F23_PUSH", "center"); xp = 0.0 if at == "center" else -leg / 2 + tf / 2          # center of the apron's edge on the pushed leg
        S_ang = toe.angle_S(leg, tg); alab = f"{leg:g} x {leg:g} x {tg:g}"
        hg = math.ceil((c.toe_low + c.stroke + toe.GUIDE_LAP - tb) * 2) / 2; lap = toe.GUIDE_LAP; arm = hg - lap / 2
        rf = float(os.environ.get("OSJ_F23_FILLET", "0.25"))                 # in, the angle's rolled fillet at its heel (0: a sharp corner)
        gm = next(r for r in toe.guide_mounts(c) if r["mount"] == "wings")
        WING23 = tuple(float(v) for v in os.environ["OSJ_F23_WING"].split(",")) if os.environ.get("OSJ_F23_WING") else toe.WING   # a trial wing: "length,width" in inches (with OSJ_F23_ROOT=pjp)
        assert WING23 == toe.WING or os.environ.get("OSJ_F23_ROOT", "") == "pjp", "OSJ_F23_WING goes with OSJ_F23_ROOT=pjp"
        ROOT23 = os.environ.get("OSJ_F23_ROOT", "") == "pjp"                # the wing's root as its partial-penetration groove weld, read by the inch from the reactions (fea_toe_guides_root.csv); the guide's own rows are not rewritten
        for h in [float(x) for x in os.environ.get("OSJ_F23_H", "0.125").split(",")]:
            tag = (f"f23_{key}_guide_{int(round(h * 1000))}" + ("" if rf == 0.25 else f"_r{int(round(rf * 1000))}") + ("" if at == "center" else f"_{at}") + ("_rootpjp" if ROOT23 else "") + ("" if WING23 == toe.WING else f"_wing{WING23[0]:g}x{WING23[1]:g}".replace(".", "p"))
                   + ("" if (leg, tg) == (toe.GUIDE_ANGLE["leg"], toe.GUIDE_ANGLE["t"]) else f"_L{leg:g}x{tg:g}".replace(".", "p"))); s = fea.Solid(tag, FEA / tag)
            s.box(-leg / 2, 0.0, 0.0, leg, tg, hg, "STEEL", h)                              # the leg the apron pushes on, inside face at y = 0
            s.box(-leg / 2, tg, 0.0, tg, leg - tg, hg, "STEEL", h)                          # the leg that stands out from it
            if rf > 0:
                b_ = s.occ.addBox(-leg / 2 + tg, tg, 0.0, rf, rf, hg); c_ = s.occ.addCylinder(-leg / 2 + tg + rf, tg + rf, -1.0, 0, 0, hg + 2.0, rf)
                s.vols.append((s.occ.cut([(3, b_)], [(3, c_)])[0][0][1], "STEEL", h))
            s.box(-WING23[0] / 2, -toe.GUIDE_CLEAR, -tb, WING23[0], max(WING23[1], leg + 0.5), tb, "STEEL", 3 * h)   # the wing, its root edge at y = -GUIDE_CLEAR
            s.box(xp - tf / 2, -0.03, hg - lap, tf, 0.03, lap, "STEEL", h)                      # the apron's edge on the leg
            nn, ne = s.mesh(hmax=3 * h)
            push, _ = s.traction(lambda X, Y, Z: abs(Y + 0.03) < 1e-6, (0, 1000.0, 0))
            if ROOT23:                                                   # the wing held as its groove weld holds it: the root's middle (toe.PJP_LOSS each side of mid-thickness) is not fused; the reactions are printed
                x_, y_, z_ = s.xyz.T; held = (np.abs(y_ + toe.GUIDE_CLEAR) < 1e-6) & (z_ <= 1e-6) & (np.abs(z_ + tb / 2) >= toe.PJP_LOSS - 1e-6)
                ex_ = "*NSET, NSET=ROOT\n" + "\n".join(", ".join(str(int(t_)) for t_ in s.nid[held][i:i + 12]) for i in range(0, int(held.sum()), 12)) + "\n*BOUNDARY\nROOT, 1, 3\n"
                cl_ = "\n".join(f"{t_}, {k_ + 1}, {v_[k_]:.8g}" for t_, v_ in push.items() for k_ in range(3) if abs(v_[k_]) > 1e-12)
                job = s.write([fea.STEEL_EL], None, [dict(kind="raw", text="*STEP\n*STATIC" + (", SOLVER=ITERATIVE CHOLESKY" if nn > int(os.environ.get("OSJ_ITER_NODES", "150000")) else "")
                              + "\n*CLOAD\n" + cl_ + "\n*NODE FILE\nU\n*EL FILE\nS\n*NODE PRINT, NSET=ROOT, TOTALS=YES\nRF\n*END STEP")], extra=ex_)
            else:
                job = s.write([fea.STEEL_EL], lambda X, Y, Z: abs(Y + toe.GUIDE_CLEAR) < 1e-6 and Z <= 1e-6,
                              [dict(kind="static", loads=push, iterative=nn > int(os.environ.get("OSJ_ITER_NODES", "150000")))])
            rc = s.run(job, timeout=int(os.environ.get("OSJ_CCX_TIMEOUT", "3000")))
            blocks = [b for b in s.read_frd(job) if b["name"] == "STRESS"] if rc == 0 else []
            if not blocks:
                print(f"{tag}: the solver wrote no results (exit {rc}); {no_results_cause(s, job)}", flush=True); NO_RESULTS.append(tag); continue
            vm = s.mises(s.field(blocks[-1], 6)); n_ = len(vm); x, y, z = s.xyz[:n_].T
            if ROOT23:                                                   # per inch of the root: force across the joint and moment about the plate's mid-thickness from the nodes' reactions, then toe.pjp_double_bevel's formula
                import re
                dat = (s.dir / f"{job}.dat").read_text()
                rws_ = re.findall(r"forces \(fx,fy,fz\) for set ROOT.*?\n\s*\n((?:\s*\d+\s+[-+0-9.eE]+\s+[-+0-9.eE]+\s+[-+0-9.eE]+\s*\n)+)", dat)
                rw_ = np.array([[float(v_) for v_ in l_.split()] for l_ in rws_[-1].strip().splitlines()]); pr_ = np.array([s.xyz[s.idx[int(t_)]] for t_ in rw_[:, 0]])
                te_ = toe.pjp_throat(tb / 2); S1 = (tb**3 - max(tb - 2 * te_, 0.0) ** 3) / (6 * tb); Lw = WING23[0]; bands = []
                for b0 in np.arange(-Lw / 2, Lw / 2 - 1e-9, 1.0):
                    m_ = (pr_[:, 0] >= b0 - 1e-9) & (pr_[:, 0] < b0 + 1.0 + (1e-9 if b0 + 1.0 >= Lw / 2 - 1e-9 else -1e-9))
                    N_ = float(rw_[m_, 2].sum()); M_ = float((rw_[m_, 2] * (pr_[m_, 2] + tb / 2)).sum())
                    bands.append((b0 + 0.5, N_, M_, abs(N_) / (2 * te_) + abs(M_) / S1))
                tot = sum(b_[1] for b_ in bands); hv = toe.pjp_double_bevel(tb, Lw, 1000.0, 1000.0 * (arm + tb / 2)); worst = max(bands, key=lambda b_: b_[3])
                slide = []                                                # the same inch moved along the root in 0.1 in steps: fixed bands split a peak that sits on a band's edge
                for b0 in np.arange(-Lw / 2, Lw / 2 - 1.0 + 1e-9, 0.1):
                    m_ = (pr_[:, 0] >= b0 - 1e-9) & (pr_[:, 0] <= b0 + 1.0 + 1e-9)
                    N_ = float(rw_[m_, 2].sum()); M_ = float((rw_[m_, 2] * (pr_[m_, 2] + tb / 2)).sum()); slide.append((b0 + 0.5, abs(N_) / (2 * te_) + abs(M_) / S1))
                sw_ = max(slide, key=lambda b_: b_[1])
                print(f"ROOT {tag}: hardest inch, fixed bands {worst[3]:.0f} psi per 1,000 lb of push = {worst[3] * gm['stop_force_lb'] / 1000.0 / toe.WELD_PSI:.3f} of the weld's allowable at the stop force; moving inch {sw_[1]:.0f} = {sw_[1] * gm['stop_force_lb'] / 1000.0 / toe.WELD_PSI:.3f}, centered {sw_[0]:+.2f} in from the wing's middle; force through the root {abs(tot):.1f} per 1,000", flush=True)
                WW_ = (WING23[0], max(WING23[1], leg + 0.5)); rrow = {"build": key if WW_ == toe.WING else f"{key} wing {WW_[0]:g}x{WW_[1]:g}", "angle": alab, "push_at": at, "mesh_h_in": h, "nodes": nn, "force through the root, lb per kip of push (1,000 if the reading is whole)": round(abs(tot), 1),
                        "hand psi per kip, the root taken evenly": round(hv), "hardest inch psi per kip": round(worst[3]), "hardest inch over hand": round(worst[3] / hv, 3), "hardest inch at x, in": worst[0],
                        "share of the weld's allowable at the stop force, hardest inch": round(worst[3] * gm["stop_force_lb"] / 1000.0 / toe.WELD_PSI, 3),
                        "sliding inch psi per kip": round(sw_[1]), "sliding inch at x, in": round(float(sw_[0]), 2), "share of the weld's allowable at the stop force, sliding inch": round(sw_[1] * gm["stop_force_lb"] / 1000.0 / toe.WELD_PSI, 3),
                        **{f"psi per kip at x {b_[0]:+.1f} in": round(b_[3]) for b_ in bands}}
                print(rrow, flush=True); merge_rows("fea_toe_guides_root.csv", pd.DataFrame([rrow]), ["build", "angle", "push_at", "mesh_h_in"]); continue
            ang = (z > 1e-6) & (y >= -1e-6)
            hand = 1000.0 * arm / S_ang
            F = gm["stop_force_lb"]; rows = []
            for nm, mask, hv in (("guide near its foot", ang & (z > KO) & (z < 1.0), hand),
                                 ("pushed leg behind the push", ang & (np.abs(y - tg) < 1e-6) & (x > -leg / 2 + tg + rf + KO) & (z > hg - lap - 0.5), float("nan")),
                                 ("guide, anywhere clear of the foot and the push", ang & (z > KO) & ((y > KO) | (z < hg - lap - KO) | (np.abs(x - xp) > tf / 2 + KO)), float("nan"))):
                fv = float(np.nanmax(vm[mask]))
                rows.append(dict(build=key, angle=alab, push_at=at, where=nm, mesh_h_in=h, fillet_in=rf, nodes=nn, guide_height_in=hg, arm_in=arm, fe_psi_per_kip=round(fv), hand_psi_per_kip=round(hv) if hv == hv else float("nan"),
                                 ratio_fe_hand=fv / hv if hv == hv else float("nan"), stop_force_lb=F, share_of_yield_at_stop=fv * F / 1000.0 / toe.FY, first_yield_push_lb=round(toe.FY / fv * 1000, -1)))
            for r_ in rows:
                print(r_, flush=True)
            merge_rows("fea_toe_guides.csv", pd.DataFrame(rows), ["build", "angle", "push_at", "where", "mesh_h_in", "fillet_in"])
            # two readings on whole faces, which a second program can take on the same faces (`analysis/14_solidworks_handoff.py`)
            U = s.field([b for b in s.read_frd(job) if b["name"] == "DISP"][-1], 3)[:n_]
            top = np.abs(z - hg) < 1e-6
            back = ang & (np.abs(y - tg) < 1e-6) & (x > -leg / 2 + tg + rf + KO) & (x < leg / 2 - KO) & (z > KO) & (z < hg - KO)
            cmp_ = dict(build=key, angle=alab, push_at=at, mesh_h_in=h, fillet_in=rf, nodes=nn, guide_height_in=hg,
                        top_move_in_per_kip=float(np.max(np.linalg.norm(U[top], axis=1))), back_face_keepout_psi_per_kip=round(float(np.nanmax(vm[back]))))
            print(cmp_, flush=True)
            merge_rows("fea_toe_guides_faces.csv", pd.DataFrame([cmp_]), ["build", "angle", "push_at", "mesh_h_in", "fillet_in"])

# %%
if NO_RESULTS and "ipykernel" not in sys.modules:
    sys.exit(f"no results from: {', '.join(NO_RESULTS)}")
