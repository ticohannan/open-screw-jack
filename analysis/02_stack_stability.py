# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 02 - Out-of-plumb, racking and overload behaviour of each stack (OpenSeesPy)
# Run from the repo root:  `python analysis/02_stack_stability.py`
#
# For every variant and load the head of the jack is pushed sideways while it stays level
# (the house moving over the jack, or a jack that was set leaning).  Recorded:
# sideways force H the stack can still resist, the lean where H falls to zero (tip-over if
# nothing else braces the house), and the lean where the screw first yields.

# %%
import sys, pathlib, math, io, contextlib, os
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import stack as st, designs as dz, checks as ck
from osj.data import Pipe, E_STEEL
from osj.plotstyle import use, SERIES, SEQ, STATUS, MUTED, INK2, note
plt = use()
TAB, FIG = ROOT / "results/tables", ROOT / "results/figs"
SF_STAB = 2.5      # margin on the mean-property tip-over load (same ratio Ellis applies to its load tests)
LOADS = np.array([0.5, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40]) * 1000.0
LEANS = [0.5, 1, 2, 3, 4, 5, 7.5, 10]


@contextlib.contextmanager
def quiet():
    """OpenSees writes solver chatter to stderr at C level; silence it."""
    fd = os.dup(2); null = os.open(os.devnull, os.O_WRONLY); os.dup2(null, 2)
    try:
        yield
    finally:
        os.dup2(fd, 2); os.close(null); os.close(fd)


def run(j, site, P, items=None, stopped_is_tip=False):
    items = items or dz.layout(j, site)
    with quiet():
        o = st.rack(items, float(P))
    s = st.summarize(o, j.screw.d_minor, j.Fy_s)
    if s["status"] == "solver stopped":          # retry once with half the step
        with quiet():
            o2 = st.rack(items, float(P), nsteps=560)
        s2 = st.summarize(o2, j.screw.d_minor, j.Fy_s)
        if s2["status"] != "solver stopped" or s2["tip_deg"] > s["tip_deg"]:
            o, s = o2, s2
    if s["status"] == "solver stopped" and not stopped_is_tip:
        s["tip_deg"] = float("nan")       # the solver gave up while the stack was still pushing back: no model answer,
    return o, s                           # the closed-form estimate is used for this load instead


def envelope(tips):
    """Tip-over lean cannot grow with load: a running minimum removes solver artefacts (conservative)."""
    return np.fmin.accumulate(np.asarray(tips, float))

# %% [markdown]
# ## 0. Validation of the model against closed-form answers

# %%
val = []
with quiet():
    amp, amp_exact, Pe = st.euler_check()
val.append(dict(case="elastic pinned pipe, sideways deflection amplification at P = 0.5 Pe", model=round(amp, 3), exact=round(amp_exact, 3)))
b, Hh = 4.0, 24.0
for ks, fu, P, lab in ((3e7, None, 5000.0, "rigid block on rigid no-tension seats, tip lean (deg)"),
                       (8e4, 945.0, 8000.0, "rigid block on crushing seats (945 psi), tip lean (deg)")):
    items = [dict(type="iface", name="base", w=b, d=b, ks=ks, fu=fu), dict(type="rigid", name="blk", L=Hh),
             dict(type="iface", name="top", w=b, d=b, ks=ks, fu=fu)]
    with quiet():
        s = st.summarize(st.rack(items, P))
    ex = math.degrees(math.atan((b - (0 if fu is None else P / (fu * b))) / Hh))
    val.append(dict(case=lab, model=round(s["tip_deg"], 2), exact=round(ex, 2)))
val = pd.DataFrame(val); val["ratio"] = (val.model / val.exact).round(3)
val.to_csv(TAB / "validation_stack_model.csv", index=False); print(val.to_string(index=False))

# %% [markdown]
# ## 1. Every variant on a wood pad under a 4x6 beam

# %%
rows, curves = [], {}
site0 = dz.Site()
ONLY = [k for k in os.environ.get("OSJ_STACK_KEYS", "").split(",") if k]   # e.g. OSJ_STACK_KEYS=C1A reruns one design and keeps the other rows
RUN = [j for j in dz.VARIANTS if j.key != "D4" and (not ONLY or j.key in ONLY)]
for j in RUN:
    sj = dz.design_site(j)                 # one 2x on edge for the joist jacks, a 4x beam for the rest
    for P in LOADS:
        o, s = run(j, sj, P)
        hand = dz.sway_tip_angle(j, sj, P)
        rows.append(dict(variant=j.key, P_lb=P, tip_deg=round(s["tip_deg"], 2), hand_tip_deg=round(hand[0], 2),
                         hand_mechanism=hand[1], H_peak_over_P=round(s["H_peak"] / P, 4),
                         lean_at_peak=round(s["lean_at_peak"], 2), screw_yield_deg=round(s["yield_deg"], 2),
                         status=s["status"], height_in=round(s["height"], 1)))
        curves[(j.key, P)] = o
res = pd.DataFrame(rows)
if ONLY:
    old = pd.read_csv(TAB / "stack_racking.csv")
    old = old[~old.variant.isin(ONLY)][[c for c in res.columns]]
    res = pd.concat([old, res]).set_index("variant").loc[[v.key for v in dz.VARIANTS if v.key != "D4"]].reset_index()
res["tip_model_raw"] = res.tip_deg
res["tip_deg"] = res.groupby("variant", sort=False).tip_deg.transform(lambda v: envelope(v.values))
res["tip_used_deg"] = np.fmin(res.tip_deg, res.hand_tip_deg)         # lower of model and closed form (closed form alone where the solver stopped)
res.to_csv(TAB / "stack_racking.csv", index=False)
print(res.pivot(index="variant", columns="P_lb", values="tip_deg").to_string())

# %%
def p_at_lean(sub, lean):
    """Largest load whose tip-over lean is still >= `lean` (linear interpolation on the load grid)."""
    P = sub.P_lb.values
    t = envelope(sub["tip_used_deg"].values if "tip_used_deg" in sub else sub.tip_deg.values)
    if t[0] < lean:
        return 0.0
    for i in range(1, len(P)):
        if t[i] < lean:
            return float(P[i - 1] + (P[i] - P[i - 1]) * (t[i - 1] - lean) / max(t[i - 1] - t[i], 1e-9))
    return float(P[-1])

l1 = pd.read_csv(TAB / "summary_layer1.csv").set_index("variant")
cap = []
for key, sub in res.groupby("variant", sort=False):
    row = dict(variant=key, plumb_allow_lb=l1.loc[key, "allow_lb"])
    for a in LEANS:
        row[f"{a:g} deg"] = int(round(min(p_at_lean(sub, a) / SF_STAB, l1.loc[key, "allow_lb"]), -1))
    cap.append(row)
cap = pd.DataFrame(cap); cap.to_csv(TAB / "allowable_vs_lean.csv", index=False); print(cap.to_string(index=False))

# %%
import json
cj = {}
for (key, P), o in curves.items():
    if P in (1000., 2000., 3000., 4000., 6000., 8000., 10000., 12000.) and len(o["H"]) > 5:
        idx = np.unique(np.linspace(0, len(o["H"]) - 1, 45).astype(int))
        cj.setdefault(key, {})[str(int(P))] = dict(lean=[round(float(v), 2) for v in o["lean"][idx]],
                                                  h_pct=[round(float(v) / P * 100, 2) for v in o["H"][idx]])
if ONLY:
    cj = {**{k: v for k, v in json.loads((TAB / "racking_curves.json").read_text()).items() if k not in ONLY}, **cj}
(TAB / "racking_curves.json").write_text(json.dumps(cj))

# %% [markdown]
# House braced sideways: the jack cannot fall over, but it pushes on the house. Thrust as % of vertical load.

# %%
thr = []
for j in RUN:
    for P in (3000.0, 6000.0):
        o = curves[(j.key, P)]
        row = dict(variant=j.key, P_lb=P)
        for a in (1, 2, 3, 5):
            row[f"H/P % at {a} deg"] = (round(float(np.interp(a, o["lean"], o["H"])) / P * 100, 1)
                                        if len(o["H"]) and o["lean"][-1] >= a else np.nan)
        thr.append(row)
thr = pd.DataFrame(thr)
if ONLY:
    thr = pd.concat([pd.read_csv(TAB / "sideways_force_vs_lean.csv").query("variant not in @ONLY"), thr])
thr.to_csv(TAB / "sideways_force_vs_lean.csv", index=False); print(thr.to_string(index=False))

# %%
if ONLY:
    raise SystemExit(f"reran {ONLY}; figures and the later sections are unchanged")
fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.4))
for ax, key in zip(axs, ["D1-B", "M1-F"]):
    for P, c in zip([2000., 5000., 8000., 12000.], SEQ[1::2] + [SEQ[-1]]):
        o = curves[(key, P)]
        if len(o["H"]):
            ax.plot(o["lean"], o["H"] / P * 100, color=c, label=f"{P / 1000:g} kip")
    ax.axhline(0, color=MUTED, lw=1); ax.set_xlabel("lean of the jack, degrees"); ax.set_xlim(0, 14)
    ax.set_title(f"{key}: sideways force the stack can resist"); ax.legend(title="vertical load")
axs[0].set_ylabel("sideways resistance H, % of vertical load")
note(axs[0], "Above zero the stack pushes back toward plumb. Where a curve crosses zero the stack falls over unless the house itself is braced.")
fig.savefig(FIG / "L2_H_vs_lean.png"); plt.close(fig)

fams = [("Welded pipe jacks (D1)", ["D1-A", "D1-B", "D1-C", "D1-D"]), ("Telescoping and post jacks", ["D2-A", "D2-B", "D5"]),
        ("Threaded-rod jacks (D3)", ["D3-A", "D3-B", "D3-M"]), ("Proposed modifications", ["M1", "M1-F", "M1-H", "M2"])]
fig, axs = plt.subplots(2, 2, figsize=(11.5, 8), sharex=True, sharey=True)
for ax, (ttl, keys) in zip(axs.ravel(), fams):
    for key, c in zip(keys, SERIES):
        sub = res[res.variant == key]
        ax.plot(sub.P_lb / 1000, sub.tip_deg, "-o", color=c, ms=4, label=key)
        ax.plot(sub.P_lb / 1000, sub.hand_tip_deg, ":", color=c, lw=1.2)
    ax.set_title(ttl); ax.legend(); ax.set_ylim(0, 14); ax.set_xlim(0, 20.5)
for ax in axs[1]: ax.set_xlabel("vertical load, kip")
for ax in axs[:, 0]: ax.set_ylabel("lean at tip-over, degrees")
note(axs[1, 0], "Solid: OpenSeesPy stack model (steel strain-hardens). Dotted: closed-form rocking estimate with no strain hardening. "
     "Allowables use the lower of the two. Mean wood crushing strength, no safety factor, head free to sway.")
fig.savefig(FIG / "L2_tip_lean_vs_load.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.6, 4.5))
for key, c in zip(["D1-B", "D3-B", "M1-F", "M1", "D5"], SERIES):
    sub = res[(res.variant == key) & res.screw_yield_deg.notna()]
    ax.plot(sub.P_lb / 1000, sub.screw_yield_deg, "-o", color=c, ms=4, label=key)
ax.set_xlabel("vertical load, kip"); ax.set_ylabel("lean at first yield of the screw, degrees"); ax.set_ylim(0, 2.5); ax.set_xlim(0, 20.5)
ax.set_title("How little lean it takes to start bending the screw"); ax.legend()
note(ax, "A head plate fixed to the screw forces the screw to bend whenever the jack is not square to the beam. M1 has a swivel head.")
fig.savefig(FIG / "L2_screw_yield_lean.png"); plt.close(fig)

# %% [markdown]
# ## 2. Cribbing under the jack and headers above it

# %%
B = dz.blk
sites = {
    "S0 wood pad, 4x6 beam": dz.Site(),
    "S1 one 4x4 block (3.5 wide)": dz.Site(below=[B(3.5, 3.5, 12)]),
    "S2 three 4x4 blocks stacked in line": dz.Site(below=[B(3.5, 3.5, 12)] * 3),
    "S3 two 2x6 flat shims": dz.Site(below=[B(5.5, 1.5, 12, "SP No.2 2x6/4x6")] * 2),
    "S3b two 2x4 flat shims (3.5 wide)": dz.Site(below=[B(3.5, 1.5, 12)] * 2),
    "S4 one 6x6 block": dz.Site(below=[B(5.5, 5.5, 12, "SP No.2 6x6")]),
    "S5 crossed 4x4 crib, 3 per layer, 2 layers": dz.Site(below=[dict(w=10.5, d=18, t=3.5, grade="SP No.2 2x4/4x4"),
                                                               dict(w=18, d=10.5, t=3.5, grade="SP No.2 2x4/4x4")]),
    "S6 as S5, 4 layers": dz.Site(below=[dict(w=10.5, d=18, t=3.5, grade="SP No.2 2x4/4x4"),
                                         dict(w=18, d=10.5, t=3.5, grade="SP No.2 2x4/4x4")] * 2),
    "S7 wood pad + 4x6 header flat under beam": dz.Site(header=dict(w=5.5, d=18, t=3.5, grade="SP No.2 2x6/4x6")),
    "S7b wood pad + 6x6 header under beam": dz.Site(header=dict(w=5.5, d=18, t=5.5, grade="SP No.2 6x6")),
    "S8 wet lumber (>19 % MC), wood pad": dz.Site(wet=True),
}
srow = []
for sname, site in sites.items():
    for key in ["D1-B", "D3-B", "M1-F", "M1"]:
        j = dz.BY_KEY[key]
        g = dz.governing(dz.evaluate(j, site))
        sub = []
        for P in LOADS:
            o, s = run(j, site, P)
            sub.append(dict(P_lb=P, tip_deg=s["tip_deg"], tip_used_deg=float(np.fmin(s["tip_deg"], dz.sway_tip_angle(j, site, P)[0]))))
        sub = pd.DataFrame(sub); sub["tip_used_deg"] = envelope(sub.tip_used_deg.values)
        srow.append(dict(site=sname, variant=key, height_in=round(o["height"], 1), plumb_allow_lb=int(round(g["allowable"], -1)),
                         governs=g["mode"], tip_deg_at_3kip=round(float(sub[sub.P_lb == 3000].tip_used_deg.iloc[0]), 2),
                         tip_deg_at_6kip=round(float(sub[sub.P_lb == 6000].tip_used_deg.iloc[0]), 2),
                         allow_at_2deg_lb=int(round(min(p_at_lean(sub, 2.0) / SF_STAB, g["allowable"]), -1)),
                         allow_at_5deg_lb=int(round(min(p_at_lean(sub, 5.0) / SF_STAB, g["allowable"]), -1))))
sdf = pd.DataFrame(srow); sdf.to_csv(TAB / "cribbing_header_study.csv", index=False)
print(sdf.drop(columns=["governs"]).to_string(index=False))

fig, ax = plt.subplots(figsize=(10, 6))
names = list(sites); y = np.arange(len(names))[::-1]
for k, (key, c) in enumerate(zip(["D1-B", "D3-B", "M1-F", "M1"], SERIES)):
    v = [float(sdf[(sdf.site == n) & (sdf.variant == key)].allow_at_2deg_lb.iloc[0]) / 1000 for n in names]
    ax.barh(y + 0.3 - k * 0.2, v, height=0.18, color=c, label=key)
ax.set_yticks(y); ax.set_yticklabels(names); ax.grid(axis="y", visible=False)
ax.set_xlabel("allowable load with the jack 2 degrees out of plumb, kip"); ax.legend(loc="lower right")
ax.set_title("What the jack stands on changes what it can safely carry")
note(ax, f"Lesser of the plumb allowable and (tip-over load at 2 deg) / {SF_STAB}. Head free to sway, mean crushing strength.")
fig.savefig(FIG / "L2_cribbing_header.png"); plt.close(fig)

# %% [markdown]
# ## 3. Tall lifts: pipe extension joints and timber posts

# %%
ext = []
base = dz.BY_KEY["M1-F"]
import copy
for H_in in (24, 36, 48, 60, 72, 96):
    for kink_deg, lab in ((0.0, "one-piece or flanged pipe"), (0.5, "threaded coupling, 0.5 deg kink"), (1.0, "threaded coupling, 1 deg kink"), (2.0, "sloppy sleeve, 2 deg kink")):
        j = copy.deepcopy(base); j.key = f"M1-F {H_in} in"; j.body_len = H_in - (base.height - base.body_len)
        L = dz.layout(j, site0)
        if kink_deg:                 # split the body in two with a kink at mid-height
            i = next(k for k, it in enumerate(L) if it["name"] == "body")
            half = dict(L[i]); half["L"] = L[i]["L"] / 2
            L[i:i + 1] = [half, dict(half, kink=math.radians(kink_deg))]
        sub = []
        for P in LOADS:
            o, s_ = run(j, site0, P, items=L)
            hand = max(dz.sway_tip_angle(j, site0, P)[0] - kink_deg, 0.0)      # closed form, the kink counted as lean
            # the lower of model and closed form, as in the short-jack sweeps; the closed form alone where the solver
            # stops (a stop used to count as tipping, and where it stops differs between machines).
            # OSJ_TALL_MODEL_ONLY=1 gives the model's answer alone, as published before 2026-11-30.
            only = os.environ.get("OSJ_TALL_MODEL_ONLY") == "1" and not np.isnan(s_["tip_deg"])
            sub.append(dict(P_lb=P, model=s_["tip_deg"], tip_deg=s_["tip_deg"] if only else float(np.fmin(s_["tip_deg"], hand))))
        sub = pd.DataFrame(sub); nstop = int(sub.model.isna().sum())
        sub["tip_deg"] = envelope(sub.tip_deg.values)
        ext.append(dict(height_in=H_in, joint=lab, loads_without_answer=nstop, tip_load_at_1deg_lb=int(round(p_at_lean(sub, 1.0), -1)),
                        allow_at_1deg_lb=int(round(min(p_at_lean(sub, 1.0) / SF_STAB, l1.loc["M1-F", "allow_lb"]), -1)),
                        allow_at_3deg_lb=int(round(min(p_at_lean(sub, 3.0) / SF_STAB, l1.loc["M1-F", "allow_lb"]), -1))))
ext = pd.DataFrame(ext); ext.to_csv(TAB / "tall_pipe_extension.csv", index=False); print(ext.to_string(index=False))
fig, ax = plt.subplots(figsize=(7.6, 4.5))
for lab, c in zip(ext.joint.unique(), SERIES):
    sub = ext[ext.joint == lab]
    ax.plot(sub.height_in / 12, sub.allow_at_1deg_lb / 1000, "-o", color=c, ms=4, label=lab)
ax.set_xlabel("overall height of the jack, ft"); ax.set_ylabel("allowable load at 1 degree lean, kip")
ax.set_title('Tall lifts on a 3" Sch 40 body (M1-F head and base)'); ax.legend(); ax.set_ylim(0)
note(ax, "Free-standing (head free to sway). A kink at a mid-height joint acts like extra lean.")
fig.savefig(FIG / "L2_tall_extension.png"); plt.close(fig)

post = []
for Lft in (2, 3, 4, 5, 6, 8):
    j = copy.deepcopy(dz.BY_KEY["D5"]); j.post = dict(j.post, length=Lft * 12.0 - 8.0)
    g = dz.governing(dz.evaluate(j, site0)); sub = []
    for P in LOADS:
        o, s = run(j, site0, P)
        sub.append(dict(P_lb=P, tip_deg=s["tip_deg"], tip_used_deg=float(np.fmin(s["tip_deg"], dz.sway_tip_angle(j, site0, P)[0]))))
    sub = pd.DataFrame(sub); sub["tip_used_deg"] = envelope(sub.tip_used_deg.values)
    post.append(dict(shore_height_ft=Lft, plumb_allow_lb=int(round(g["allowable"], -1)), governs=g["mode"],
                     allow_at_1deg_lb=int(round(min(p_at_lean(sub, 1.0) / SF_STAB, g["allowable"]), -1)),
                     allow_at_2deg_lb=int(round(min(p_at_lean(sub, 2.0) / SF_STAB, g["allowable"]), -1)),
                     tip_deg_at_3kip=round(float(sub[sub.P_lb == 3000].tip_used_deg.iloc[0]), 2)))
post = pd.DataFrame(post); post.to_csv(TAB / "timber_post_jack.csv", index=False); print(post.to_string(index=False))
