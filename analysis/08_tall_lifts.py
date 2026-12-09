# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 08 - Tall jack extensions: buckling, sideways deflection and bracing
# Run from the repo root:  `python analysis/08_tall_lifts.py`
# A 1-1/4 in Acme screw jack on the end of a pipe or a Southern Pine post, 6 to 14 ft tall, as used to
# lift a roof truss or an upper-floor beam. Writes `docs/tall_lifts.md`, tables, figures and STEP files.

# %%
import sys, pathlib, math, os, copy, contextlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
from osj.units import dual          # metric values in parentheses after inch-pound ones
import numpy as np, pandas as pd
import openseespy.opensees as ops
from osj import tall, checks as ck, designs as dz, stack as st
from osj.data import Pipe, E_STEEL, WOOD
from osj.plotstyle import use, SERIES, MUTED, note
plt = use()
TAB, FIG, DOC = ROOT / "results/tables", ROOT / "results/figs", ROOT / "docs"
HFT = [6, 8, 10, 12, 14]
SCREW_ALLOW = dz.governing(dz.evaluate(dz.BY_KEY["M1-F"]), kinds=("strength",))["allowable"]
SF_STAB = 2.5


@contextlib.contextmanager
def quiet():
    fd = os.dup(2); null = os.open(os.devnull, os.O_WRONLY); os.dup2(null, 2)
    try:
        yield
    finally:
        os.dup2(fd, 2); os.close(null); os.close(fd)


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (int, np.integer)):
                cells.append(f"{v:,}")
            elif isinstance(v, (float, np.floating)):
                cells.append("-" if np.isnan(v) else ("no limit" if np.isinf(v) else (f"{v:,.0f}" if abs(v) >= 100 else f"{v:.3g}")))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)

# %% [markdown]
# ## 1. Validation of the beam-column formulas against OpenSeesPy

# %%
def ops_column(col, L, bow, P_frac=None, fiber=False, nel=12):
    """Pin-ended column with a sine bow. Elastic: returns mid-height deflection growth at P_frac * Pe.
    Fiber (steel pipe): pushes down to failure and returns the peak load."""
    A, I, dep, E = tall.props(col)
    ops.wipe(); ops.model("basic", "-ndm", 2, "-ndf", 3); ops.geomTransf("Corotational", 1)
    for i in range(nel + 1):
        y = L * i / nel
        ops.node(i + 1, bow * math.sin(math.pi * y / L), y)
    ops.fix(1, 1, 1, 0); ops.fix(nel + 1, 1, 0, 0)
    if fiber:
        p = col["pipe"]
        ops.uniaxialMaterial("Steel01", 1, p.Fy, E_STEEL, 0.005); ops.section("Fiber", 1)
        ops.patch("circ", 1, 24, 2, 0.0, 0.0, p.OD / 2 - p.t, p.OD / 2, 0.0, 360.0)
        ops.beamIntegration("Lobatto", 1, 1, 4)
        for i in range(nel):
            ops.element("dispBeamColumn", i + 1, i + 1, i + 2, 1, 1)
    else:
        for i in range(nel):
            ops.element("elasticBeamColumn", i + 1, i + 1, i + 2, A, E, I, 1)
    ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1)
    ops.constraints("Plain"); ops.numberer("RCM"); ops.system("BandGeneral"); ops.test("NormDispIncr", 1e-8, 50); ops.algorithm("Newton")
    if not fiber:
        Pe = math.pi**2 * E * I / L**2
        ops.load(nel + 1, 0.0, -P_frac * Pe, 0.0)
        ops.integrator("LoadControl", 0.05); ops.analysis("Static"); ops.analyze(20)
        return bow + ops.nodeDisp(nel // 2 + 1, 1)
    ops.load(nel + 1, 0.0, -1.0, 0.0)
    ops.integrator("DisplacementControl", nel + 1, 2, -L / 20000.0); ops.analysis("Static")
    peak = 0.0
    for _ in range(600):
        if ops.analyze(1) != 0:
            break
        peak = max(peak, ops.getTime())
        if ops.getTime() < 0.8 * peak:
            break
    return peak

val = []
c3, c46 = tall.COLUMNS["3 in Sch 40 pipe"], tall.COLUMNS["4x6 SP No.2 post"]
with quiet():
    for name, col, L in (("3 in pipe, 10 ft", c3, 120.0), ("4x6 post, 10 ft", c46, 120.0)):
        bow = tall.BOW[col["kind"]] * L
        Pe = tall.euler(col, L, with_screw=False)
        val.append(dict(check=f"{name}: mid-height offset at 0.5 Pe, in", opensees=round(ops_column(col, L, bow, 0.5), 4),
                        formula=round(tall.sideways(col, L, 0.5 * Pe, with_screw=False), 4)))
    for L in (72.0, 120.0, 168.0):
        peak = ops_column(c3, L, L / 1000.0, fiber=True)
        p = c3["pipe"]
        val.append(dict(check=f"3 in pipe, {L / 12:.0f} ft: peak load with an L/1000 bow, lb (fiber model vs AISC nominal)", opensees=round(peak),
                        formula=round(ck.aisc_column(p.A, p.r, L, p.Fy))))
val = pd.DataFrame(val); val["ratio"] = (val.opensees / val.formula).round(3)
val.to_csv(TAB / "tall_validation.csv", index=False); print(val.to_string(index=False))

# %% [markdown]
# ## 2. Allowable load with both ends held sideways

# %%
rows = []
for name, col in tall.COLUMNS.items():
    dep = tall.props(col)[2]
    for h in HFT:
        L = h * 12.0
        a0 = tall.allowable(col, L, bow=0.0, with_screw=False)
        a1 = tall.allowable(col, L)
        a2 = tall.allowable(col, L, ecc=dep / 6)
        Pe = tall.euler(col, L)
        use_ = min(a2, SCREW_ALLOW)
        rows.append(dict(column=name, height_ft=h, slenderness=round(tall.eff_length(col, L) / (col["pipe"].r if col["kind"] == "pipe" else dep / math.sqrt(12))),
                         euler_lb=round(Pe, -1), ideal_lb=round(a0, -1), with_bow_lb=round(a1, -1), with_bow_and_ecc_lb=round(a2, -1),
                         usable_lb=round(use_, -1),
                         offset_at_usable_in=round(tall.sideways(col, L, use_, ecc=dep / 6), 2) if use_ > 0 else np.nan,
                         offset_at_2kip_in=round(tall.sideways(col, L, 2000.0, ecc=dep / 6), 2),
                         offset_at_4kip_in=round(tall.sideways(col, L, 4000.0, ecc=dep / 6), 2),
                         shortening_at_4kip_in=round(tall.shortening(col, L, 4000.0), 3),
                         wet_lb=round(min(tall.allowable(col, L, ecc=dep / 6, wet=True), SCREW_ALLOW), -1) if col["kind"] == "wood" else np.nan))
br = pd.DataFrame(rows); br.to_csv(TAB / "tall_braced.csv", index=False)
print(br.pivot(index="column", columns="height_ft", values="usable_lb").loc[list(tall.COLUMNS)].to_string())

fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6), sharey=True)
H = np.linspace(5, 14, 46)
for ax, kind, ttl in zip(axs, ("pipe", "wood"), ("Schedule 40 pipe extensions", "Southern Pine No.2 posts")):
    for (name, col), c in zip([(n, c_) for n, c_ in tall.COLUMNS.items() if c_["kind"] == kind], SERIES):
        dep = tall.props(col)[2]
        ax.plot(H, [min(tall.allowable(col, h * 12, ecc=dep / 6), SCREW_ALLOW) / 1000 for h in H], color=c, label=name.replace(" Sch 40 pipe", "").replace(" SP No.2 post", ""))
        ax.plot(H, [min(tall.allowable(col, h * 12), SCREW_ALLOW) / 1000 for h in H], color=c, ls="--", lw=1.1)
    ax.set_title(ttl); ax.set_xlabel("height, ft"); ax.legend()
axs[0].set_ylabel("allowable load, kip"); axs[0].set_ylim(0, 18)
note(axs[0], "Both ends held sideways. Solid: initial bow plus load one-sixth of the depth off center. Dashed: bow only. Capped at the screw's 16.6 kip.")
fig.savefig(FIG / "T_allowable_vs_height.png"); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
for ax, (name, L) in zip(axs, (("3 in Sch 40 pipe", 120.0), ("4x6 SP No.2 post", 120.0))):
    col = tall.COLUMNS[name]; dep = tall.props(col)[2]; Pe = tall.euler(col, L)
    P = np.linspace(0, 0.9 * Pe, 80)
    ax.plot(P / 1000, [tall.sideways(col, L, p, ecc=dep / 6) for p in P], color=SERIES[0], label="short-term")
    if col["kind"] == "wood":
        KC = tall.CREEP["wet"]                              # treated posts are used wet
        Pc = np.linspace(0, 0.9 * Pe / KC, 80)
        ax.plot(Pc / 1000, [tall.sideways(col, L, p, ecc=dep / 6, creep=KC) for p in Pc], color=SERIES[1], label=f"load left on (creep factor {KC:g}, wet lumber)")
    a = min(tall.allowable(col, L, ecc=dep / 6), SCREW_ALLOW)
    ax.axvline(a / 1000, color=MUTED, lw=1, ls=":"); ax.text(a / 1000, ax.get_ylim()[1] * 0.92, " allowable", fontsize=8, color=MUTED)
    ax.axvline(Pe / 1000, color=SERIES[7], lw=1, ls="--"); ax.text(Pe / 1000, ax.get_ylim()[1] * 0.80, " elastic buckling", fontsize=8, color=SERIES[7], ha="right")
    ax.set_title(f"{name}, 10 ft: sideways bow at mid-height"); ax.set_xlabel("load, kip"); ax.set_ylabel("offset from a straight line, in"); ax.legend(loc="upper left")
note(axs[0], "The bow grows without limit as the load nears the elastic buckling load. Visible bowing under load is the warning.")
fig.savefig(FIG / "T_sideways_deflection.png"); plt.close(fig)

# %% [markdown]
# ## 3. Free-standing (nothing but the jack holds the top sideways)

# %%
def tall_jack(name, col, L):
    base = dz.BY_KEY["M1-F"]
    if col["kind"] == "pipe":
        j = copy.deepcopy(base); j.body = col["pipe"]; j.body_len = L - (base.height - base.body_len)
        j.base = (max(6.0, math.ceil(col["pipe"].OD + 3)), 0.5); j.cap = (max(4.5, col["pipe"].OD + 1), 0.5)
    else:
        j = copy.deepcopy(dz.BY_KEY["D5"]); j.base = (6.0, 0.5); j.ext = 5.0
        j.post = dict(b=col["b"], d=col["d"], length=L - (j.base[1] + j.h_screw), grade=col["grade"])
    j.key = f"T {name} {L / 12:.0f} ft"; j.title = f"Tall extension: {name}, {L / 12:.0f} ft, 1-1/4 in Acme screw"
    return j

LOADS = np.array([0.25, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 30]) * 1000.0
fr = []
for name in ("3 in Sch 40 pipe", "4 in Sch 40 pipe", "4x4 SP No.2 post", "4x6 SP No.2 post", "6x6 SP No.2 post"):
    col = tall.COLUMNS[name]
    for h in (6, 8, 10, 12):
        j = tall_jack(name, col, h * 12.0); site = dz.Site()
        tips = []
        for P in LOADS:
            hand = dz.sway_tip_angle(j, site, P)[0]
            with quiet():
                s = st.summarize(st.rack(dz.layout(j, site), float(P), lean_max_deg=8.0))
            m = s["tip_deg"] if s["status"] in ("tips", "unstable under vertical load alone") else np.nan
            tips.append(float(np.fmin(m, hand)))
        tips = np.fmin.accumulate(np.array(tips))
        def p_at(lean):
            if tips[0] < lean:
                return 0.0
            for i in range(1, len(LOADS)):
                if tips[i] < lean:
                    return float(LOADS[i - 1] + (LOADS[i] - LOADS[i - 1]) * (tips[i - 1] - lean) / max(tips[i - 1] - tips[i], 1e-9))
            return float(LOADS[-1])
        cap = float(br[(br.column == name) & (br.height_ft == h)].usable_lb.iloc[0])
        fr.append(dict(column=name, height_ft=h, tip_deg_at_1kip=round(float(tips[2]), 2), tip_deg_at_3kip=round(float(tips[5]), 2),
                       **{f"allow_{a:g}deg_lb": int(round(min(p_at(a) / SF_STAB, cap), -1)) for a in (0.5, 1, 2)}))
fr = pd.DataFrame(fr); fr.to_csv(TAB / "tall_freestanding.csv", index=False); print(fr.to_string(index=False))

fig, ax = plt.subplots(figsize=(7.6, 4.5))
for name, c in zip(fr.column.unique(), SERIES):
    sub = fr[fr.column == name]
    ax.plot(sub.height_ft, sub.tip_deg_at_3kip, "-o", color=c, ms=4, label=name.replace(" SP No.2", ""))
ax.set_xlabel("height, ft"); ax.set_ylabel("lean at tip-over under 3 kip, degrees"); ax.set_ylim(0); ax.legend()
ax.set_title("Free-standing tall jacks tip at very small leans")
note(ax, "6 x 6 x 1/2 base plate (7 x 7 under 4 in pipe), head against a 4x beam, mean wood strength, no safety factor. 1 degree is 2.1 in of lean in 10 ft.")
fig.savefig(FIG / "T_freestanding_tip.png"); plt.close(fig)

# %% [markdown]
# ## 4. Solid-model check and CAD

# %%
fe = None
try:
    from osj import fea
    j = tall_jack("3 in Sch 40 pipe", tall.COLUMNS["3 in Sch 40 pipe"], 72.0)
    s = fea.Solid("t1_buckle_3in_6ft", ROOT / "results/fea/t1_buckle_3in_6ft")
    z = 0.0
    s.box(-3, -3, z, 6, 6, 0.5, "STEEL", 0.5); z += 0.5
    s.cyl(z, j.body_len, 1.75, "STEEL", 0.5, r_in=j.body.ID / 2); z += j.body_len
    s.box(-2.25, -2.25, z, 4.5, 4.5, 0.5, "STEEL", 0.35, hole_r=0.66); z += 0.5
    s.cyl(z, j.nut_h, j.af / 2, "STEEL", 0.3, r_in=0.525)
    s.cyl(z - 1.0, 1.0 + j.h_screw, 0.525, "STEEL", 0.22); z += j.h_screw
    s.box(-2.5, -2.5, z, 5, 5, 0.5, "STEEL", 0.4); z += 0.5
    nn, ne = s.mesh(hmax=0.6)
    ax_, _ = s.traction(lambda x, y, zz, zt=z: abs(zz - zt) < 1e-6, (0, 0, -1000.0))
    job = s.write([fea.STEEL_EL], lambda x, y, zz: abs(zz) < 1e-6, [dict(kind="buckle", loads=ax_, nmodes=2)])
    if s.run(job, timeout=900) == 0:
        EIp = E_STEEL * math.pi / 64 * (3.5**4 - j.body.ID**4)
        beam = ck.stepped_column_pcr([(0.5 + j.body_len + 0.5, EIp), (j.nut_h, E_STEEL * math.pi / 64 * j.af**4), (j.ext, tall.SCREW_EI), (0.5, 50 * EIp)], bc="fixed-free")
        fe = dict(case="3 in pipe jack, 6 ft, fixed base, free head: elastic buckling, lb", solid_fe=round(1000 * s.buckling_factors(job)[0]), beam_solver=round(beam), nodes=nn)
        fe["ratio"] = round(fe["solid_fe"] / fe["beam_solver"], 3)
        pd.DataFrame([fe]).to_csv(TAB / "tall_solid_check.csv", index=False); print(fe)
except Exception as ex:                      # the solid check is optional (needs ccx and memory)
    print("solid check skipped:", ex)

try:
    from osj import cad
    for name, h in (("3 in Sch 40 pipe", 10), ("4x6 SP No.2 post", 10), ("6x6 SP No.2 post", 12)):
        j = tall_jack(name, tall.COLUMNS[name], h * 12.0)
        tag = "T-" + name.split()[0].replace("x", "x") + ("in-pipe" if "pipe" in name else "-post") + f"-{h}ft"
        cad.assembly(j, context=False).save(str(ROOT / "cad/step" / f"{tag}.step"))
        print("STEP", tag)
except Exception as ex:
    print("CAD skipped:", ex)

# %% [markdown]
# ## 5. Write docs/tall_lifts.md

# %%
def piv(colname, kind=None):
    t = br if kind is None else br[br.column.isin([n for n, c in tall.COLUMNS.items() if c["kind"] == kind])]
    p = t.pivot(index="column", columns="height_ft", values=colname).loc[[n for n in tall.COLUMNS if n in set(t.column)]].reset_index()
    p.columns = ["column"] + [f"{h} ft" for h in HFT]
    return p


def pivm(colname, unit, kind=None):
    """The same table with the metric value in parentheses in every cell: lb (kN) or in (mm)."""
    p = piv(colname, kind)
    def cell(v):
        if not isinstance(v, (int, float, np.integer, np.floating)) or np.isnan(v):
            return "-" if not isinstance(v, str) else v
        if np.isinf(v):
            return "no limit"
        return f"{v:,.0f} lb ({v * 4.448222e-3:.3g} kN)" if unit == "lb" else f"{v:.3g} in ({v * 25.4:.2g} mm)"
    for c in p.columns[1:]:
        p[c] = [cell(v) for v in p[c]]
    return p

g = lambda n, h, c: float(br[(br.column == n) & (br.height_ft == h)][c].iloc[0])
f = lambda n, h, c: float(fr[(fr.column == n) & (fr.height_ft == h)][c].iloc[0])
S = []; A = S.append
A("# Tall jack extensions: pipe and timber posts, 6 to 14 ft\n")
A("Written by `analysis/08_tall_lifts.py`; every number is read from `results/tables/tall_*.csv`. Calculated, not tested.\n")
A("Scope: a 1-1/4 in-5 Acme screw jack (the M1 head, 5 in of screw exposed) on the end of a Schedule 40 pipe or a Southern Pine No.2 post, "
  "used to lift or hold a roof truss, a ceiling beam or an upper-floor beam from the floor below. Short crawl-space jacks are covered in `findings.md`.\n")
A("## The short version\n")
A(f"- **A tall jack must be held sideways at the top and the bottom.** Standing on its own, a 10 ft 4x6 post on a 6 in plate tips at "
  f"{f('4x6 SP No.2 post', 10, 'tip_deg_at_3kip'):.1f} degrees under 3 kip and a 10 ft 3 in pipe at {f('3 in Sch 40 pipe', 10, 'tip_deg_at_3kip'):.1f} degrees "
  "(1 degree is 2.1 in of lean in 10 ft). Lag or nail the head to the member being lifted, fix the base, and brace anything over about 6 ft in two directions.\n"
  f"- **With both ends held, buckling sets the load, and timber runs out fast.** At 10 ft: 4x4 {g('4x4 SP No.2 post', 10, 'usable_lb') / 1000:.1f} kip, "
  f"4x6 {g('4x6 SP No.2 post', 10, 'usable_lb') / 1000:.1f} kip, 6x6 {g('6x6 SP No.2 post', 10, 'usable_lb') / 1000:.1f} kip, 2 in pipe {g('2 in Sch 40 pipe', 10, 'usable_lb') / 1000:.1f} kip, "
  f"3 in pipe {g('3 in Sch 40 pipe', 10, 'usable_lb') / 1000:.1f} kip, 4 in pipe {g('4 in Sch 40 pipe', 10, 'usable_lb') / 1000:.1f} kip.\n"
  f"- **A 4x6 is no better than a 4x4 in its weak direction** unless it is braced that way: both buckle about the 3.5 in dimension. "
  f"The 4x6 only carries more in proportion to its area ({g('4x6 SP No.2 post', 12, 'usable_lb'):,.0f} against {g('4x4 SP No.2 post', 12, 'usable_lb'):,.0f} lb at 12 ft).\n"
  f"- **Watch the bow.** At its allowable load a 10 ft 4x6 already bows {g('4x6 SP No.2 post', 10, 'offset_at_usable_in'):.2f} in at mid-height and a 12 ft one "
  f"{g('4x6 SP No.2 post', 12, 'offset_at_usable_in'):.2f} in; the bow grows without limit as the load approaches the elastic buckling load "
  f"({g('4x6 SP No.2 post', 12, 'euler_lb'):,.0f} lb at 12 ft, short-term). A bow that keeps growing as you lift is the warning: stop and add a brace or a second post.\n"
  "- **Timber creeps.** Left under load, a post's bow keeps growing; treat a tall timber shore as a short-term lift and replace it with framing or a steel column.\n")

A("## 1. Both ends held sideways: allowable load, lb (kN)\n")
A("Assumptions: pin ends; an initial bow of length/500 for pipe (allowing for one joint) and length/240 for lumber; the load one-sixth of the depth off center at the ends "
  "(a head plate bearing on one edge); the soft screw at one end included in the buckling length; AISC 360 H1 for pipe (A53-B, 35 ksi), "
  f"NDS 15.4 for posts, normal load duration, dry. Capped at {SCREW_ALLOW:,.0f} lb, the allowable of the 1-1/4 in screw itself.\n")
A(md(pivm("usable_lb", "lb")) + "\n")
A("![allowable vs height](../results/figs/T_allowable_vs_height.png)\n")
A("How much the imperfections cost (lb): a perfectly straight, centered column, then with the bow, then with bow and eccentricity.\n")
t = br[br.height_ft.isin([8, 12])][["column", "height_ft", "slenderness", "euler_lb", "ideal_lb", "with_bow_lb", "with_bow_and_ecc_lb"]]
t.columns = ["column", "height, ft", "slenderness KL/r", "elastic buckling, lb", "straight and centered, lb", "with bow, lb", "with bow and eccentricity, lb"]
A(md(t) + "\n")
A("Wet lumber (above 19 % moisture, which includes most freshly bought treated posts), lb:\n")
A(md(pivm("wet_lb", "lb", "wood")) + "\n")
A("The post or pipe is not the only limit. A post end bearing on a pine beam is limited by side-grain crushing to about 7.7 kip for a 4x4 and 11.6 kip for a 4x6 on a 3.5 in wide member; "
  "use a steel plate or a hardwood cap to spread it. NDS does not allow a column more slender than length/depth = 50, which is 14 ft 7 in for a 3.5 in post.\n")

A("## 2. Sideways bow at mid-height, in (mm)\n")
A("Offset of the middle of the column from a straight line between its ends, including the initial bow, with the load one-sixth of the depth off center. Short-term stiffness.\n")
A("Under 2 kip:\n\n" + md(pivm("offset_at_2kip_in", "in")) + "\n")
A("Under 4 kip (`no limit` means the load is at or above the elastic buckling load):\n\n" + md(pivm("offset_at_4kip_in", "in")) + "\n")
A("At the allowable load:\n\n" + md(pivm("offset_at_usable_in", "in")) + "\n")
A("![sideways deflection](../results/figs/T_sideways_deflection.png)\n")
A("Axial shortening of the column and screw under 4 kip (the lift you lose to squeeze, not counting crushing at the wood faces), in (mm):\n\n" + md(pivm("shortening_at_4kip_in", "in")) + "\n")

A("## 3. Standing on its own: do not\n")
A("Stack model and closed-form rocking estimate as in `methods.md`, 6 x 6 x 1/2 base plate, head against a 4x beam. Allowable = tip-over load / 2.5, capped by the braced value.\n")
t = fr.copy(); t.columns = ["column", "height, ft", "tip-over lean at 1 kip, deg", "at 3 kip, deg", "allowable at 0.5 deg, lb", "at 1 deg, lb", "at 2 deg, lb"]
A(md(t) + "\n")
A("![free-standing](../results/figs/T_freestanding_tip.png)\n")
A("Half a degree is 1 in of lean in 10 ft, which is about what a careful set-up with a level achieves. At 2 degrees nothing 10 ft or taller keeps more than about 1 kip.\n")

# ---- the tall builds under a beam whose underside slopes
from osj import designs as dz_
srows = []


def _spring_only(j, sdeg):
    """The same allowable with the plain spring bed (ratio 1), for comparison."""
    col, scr = tall.column_of(j); best = 0.0
    for i in range(1, 401):
        P_ = 50.0 * i
        if tall.allowable(col, j.height, ecc=tall.head_ecc(col, j.height, P_, sdeg, j.top[1], wet=True, screw=scr, bed=1.0), wet=True, screw=scr) >= P_:
            best = P_
    return best


for key in ("TC", "TS"):
    j = dz_.BY_KEY[key]; col_, scr_ = tall.column_of(j); dep_ = tall.props(col_)[2]
    base = tall.allowable(col_, j.height, ecc=dep_ / 6, wet=True, screw=scr_)
    row = {"build": key, "height, ft": j.height / 12, "head face, in": j.top[1], "allowable on this page (eccentricity depth/6), lb": int(round(base, -1)),
           "level beam, lb": int(tall.allowable_on_slope(j, 0.0)[0])}
    for sdeg in tall.SLOPES_DEG:
        row[f"{sdeg:g} deg, lb"] = int(tall.allowable_on_slope(j, sdeg)[0])
    lo_, hi_ = 0.0, 5.0                                                   # slope at which the sloped-beam allowable falls to the page's
    for _ in range(30):
        m_ = 0.5 * (lo_ + hi_)
        lo_, hi_ = (m_, hi_) if tall.allowable_on_slope(j, m_)[0] > base else (lo_, m_)
    row["slope the page's allowable covers, deg"] = round(lo_, 2)
    row["bed stiffness: solid / springs"] = round(tall.bed_ratio(j.top[1]), 2)
    row["at 0.5 deg with the plain spring bed, lb"] = int(_spring_only(j, 0.5))
    srows.append(row)
ts = pd.DataFrame(srows); ts.to_csv(TAB / "tall_slope.csv", index=False); print(ts.to_string(index=False))
A("## 3a. Under a beam whose underside slopes\n")
A("The head of a tall build is square to its post, so under a sloping beam the load moves toward the high edge of the head. "
  "Beam-column allowable with both ends held, wet lumber, and the post or pipe free to turn its head toward the slope as it bends (`tall.head_ecc`). "
  "The beam over the head is a bed of springs with no tension. A bed of springs as long as the beam is deep (across-grain modulus over 5.5 in) is too soft: "
  "a solid model of the beam, grain along it, resists a square face turning into it several times more stiffly, because the load spreads along the grain "
  "(case f19, [`solid_cases.md`](solid_cases.md), `results/tables/fea_tall_head_bed.csv`). The spring stiffness is multiplied by that ratio, shown in the table; "
  "the last column is what the plain springs gave at 0.5 deg.\n\n" + md(ts) + "\n")
A(f"- The allowables in section 1 assume the load one-sixth of the depth off center. That covers a slope of about {ts["slope the page's allowable covers, deg"].min():.1f} deg "
  f"({12 * math.tan(math.radians(ts["slope the page's allowable covers, deg"].min())):.2f} in per ft); measure the beam's underside with a digital level over 2 ft before setting a tall build.\n"
  "- Steeper than that, use the table's figure for the slope measured.\n"
  "- Other limits (the screw, the base, bearing) cap these figures as they do in section 1. Calculated with a beam model whose head stiffness comes from the solid case above. "
  "That case is linear and holds the beam's top face, so it is the stiff end of what a real beam does; no solid model of a whole tall build under a slope has been run.\n")

A("## 4. Bracing and set-up\n")
A("- **Brace force.** A brace that holds a leaning column plumb must resist the load times the tangent of the lean, plus a stability allowance. "
  "With 1 degree of lean and the customary 2 % allowance (a long-standing rule of thumb that covers the brace's strength, not its stiffness [BRACE-2PCT]), design each brace and its fasteners for about 4 % of the load: "
  "160 lb for a 4 kip lift. Braces go in two directions at the top, or the top is fastened to framing that cannot move.\n"
  "- **Mid-height brace.** Bracing a 4x4 or the weak direction of a 4x6 at mid-height halves the buckling length. "
  f"A 12 ft 4x6 braced at 6 ft in its weak direction is then governed by the 6 ft value ({g('4x6 SP No.2 post', 6, 'usable_lb'):,.0f} lb) or by its strong direction, whichever is less.\n"
  "- **Screw at the bottom, short.** Keep 5 in or less of screw exposed and put the jack where it can be reached and watched. The screw is the softest part of the column: "
  f"on a 6 ft 4 in pipe it lengthens the buckling length by {tall.eff_length(tall.COLUMNS['4 in Sch 40 pipe'], 72.0) / 72.0 - 1:.0%}, on a 12 ft one by {tall.eff_length(tall.COLUMNS['4 in Sch 40 pipe'], 144.0) / 144.0 - 1:.0%}.\n"
  "- **Pipe joints.** One-piece pipe, or flanged joints with plates welded square. A threaded coupling adds a kink that acts as extra bow; "
  "the tables assume length/500, which is 0.24 in at 10 ft. Check a jointed pipe with a string line before loading it.\n"
  "- **Lift in small steps** and re-check plumb and bow at each one. Follow the lift with cribbing or temporary studs so the jack never carries the load alone for long.\n"
  "- **Illustrative demand.** One roof truss end on a 24 ft span at 2 ft spacing and 35 psf is about 0.85 kip; a post under a header picking up 8 ft of that wall carries about 3.4 kip. Measure the real spans.\n")

A("## 5. Checks\n")
A(md(val) + "\n")
A("The elastic beam-column formula used for the bow matches OpenSeesPy. The fiber-model peak loads sit above the AISC nominal strength, as expected: the AISC curve also allows for residual stress, which the model leaves out.\n")
if fe:
    A(f"Solid model (CalculiX, {fe['nodes']:,} nodes): {fe['case']} {fe['solid_fe']:,} against {fe['beam_solver']:,} from the beam eigen-solver (ratio {fe['ratio']}).\n")
A("## 6. What is assumed or not done\n")
A("- Initial bow (length/500 and length/240) and end eccentricity (depth/6) are assumptions, not measurements. Sight down the actual post.\n"
  "- The bending values for 4x6 (1,000 psi) and 6x6 (850 psi) are confirmed [SPIB-DV]. The creep factor is 2.0 for wet lumber and 1.5 for seasoned lumber [NDS-CREEP]; the plot uses 2.0. The 2 % brace allowance is a rule of thumb [BRACE-2PCT]. "
  "The eccentric-load interaction is that of NDS 15.4 [NDS-15.4]; its terms were read against the posted 2018 edition.\n"
  "- Knots, splits and grade below No.2 are not covered. Spliced posts are not covered.\n"
  "- CAD for three representative assemblies is in `cad/step/T-*.step`.\n")
(DOC / "tall_lifts.md").write_text(dual("\n".join(S))); print("wrote docs/tall_lifts.md")

# %% [markdown]
# ## Design sheets for the two tall builds
# The same check table as the other designs' sheets, at the 8 ft (2.44 m) height of `designs.TALL_VARIANTS`.

# %%
for j in dz.TALL_VARIANTS:
    rows = dz.evaluate(j, dz.design_site(j)); g = dz.governing(rows)
    T = [f"# {j.key}: {j.title}", "",
         f"Tall build at {j.height:.0f} in ({j.height / 12:.1f} ft) under the beam. The whole study of tall lifts, with other heights, bracing and "
         f"what limits each build, is in [`docs/tall_lifts.md`](../tall_lifts.md); how to build this one is in [`docs/portfolio/{j.key}.md`](../portfolio/{j.key}.md). "
         "Pads, packers and cribs: [`docs/site_kit.md`](../site_kit.md).", "",
         "## Allowable load", "",
         f"**{g['allowable']:,.0f} lb**, set by: {g['mode']}. "
         "A tall jack is never used free-standing: the tall-lifts page gives the bracing each one needs.", "",
         "## Checks", "", "| limit state | nominal, lb | safety factor | allowable, lb | note |", "|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["allowable"]):
        T.append(f"| {r['mode']} | {r['nominal']:,.0f} | {'in the wood value' if r['omega'] is None else format(r['omega'], 'g')} | {r['allowable']:,.0f} | {r.get('note', '')} |")
    T += ["", "Ratings are first yield or the code's allowable; none is a collapse load. Solid-model results for this build (whole-jack buckling"
          + (", the pin joint" if j.tele else "") + ") are in [`docs/solid_cases.md`](../solid_cases.md).", ""]
    (DOC / "design_sheets" / f"{j.key}.md").write_text(dual("\n".join(T))); print(f"wrote docs/design_sheets/{j.key}.md")

