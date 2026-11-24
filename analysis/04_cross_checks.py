# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 04 - Cross-checks between solvers and against closed-form answers
# Run from the repo root:  `python analysis/04_cross_checks.py`
# One table that shows each tool reproducing a known answer before it is trusted on the jacks.

# %%
import sys, pathlib, math, os, contextlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
import openseespy.opensees as ops
from Pynite import FEModel3D
from osj import checks as ck
from osj.data import E_STEEL, Pipe
TAB = ROOT / "results/tables"

pipe = Pipe("2"); L = 36.0
A, I = pipe.A, pipe.I
Pe = math.pi**2 * E_STEEL * I / (2 * L)**2
P, H = 0.4 * Pe, 100.0
u = math.pi / 2 * math.sqrt(P / Pe)
exact = 3 * (math.tan(u) - u) / u**3           # beam-column amplification of the tip deflection of a cantilever
d0 = H * L**3 / (3 * E_STEEL * I)
rows = []

# PyNite, P-Delta analysis, 6 members
m = FEModel3D(); n = 6
for i in range(n + 1): m.add_node(f"N{i}", 0, L * i / n, 0)
m.add_material("Steel", E_STEEL, 11.2e6, 0.3, 0.2836); m.add_section("Pipe", A, I, I, 2 * I)
for i in range(n): m.add_member(f"M{i}", f"N{i}", f"N{i + 1}", "Steel", "Pipe")
m.def_support("N0", True, True, True, True, True, True)
m.add_node_load(f"N{n}", "FY", -P); m.add_node_load(f"N{n}", "FX", H)
m.analyze_PDelta()
rows.append(dict(check="cantilever 2 in Sch 40 pipe, 36 in: tip deflection amplification at P = 0.4 Pcr",
                 tool="PyNite (P-Delta)", value=round(m.nodes[f"N{n}"].DX["Combo 1"] / d0, 4), reference=round(exact, 4)))

# OpenSeesPy, corotational elastic elements
ops.wipe(); ops.model("basic", "-ndm", 2, "-ndf", 3); ops.geomTransf("Corotational", 1)
for i in range(n + 1): ops.node(i + 1, 0.0, L * i / n)
ops.fix(1, 1, 1, 1)
for i in range(n): ops.element("elasticBeamColumn", i + 1, i + 1, i + 2, A, E_STEEL, I, 1)
ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1); ops.load(n + 1, H, -P, 0.0)
ops.constraints("Plain"); ops.numberer("RCM"); ops.system("BandGeneral"); ops.test("NormDispIncr", 1e-10, 50)
ops.algorithm("Newton"); ops.integrator("LoadControl", 0.1); ops.analysis("Static"); ops.analyze(10)
rows.append(dict(check=rows[0]["check"], tool="OpenSeesPy (corotational)", value=round(ops.nodeDisp(n + 1, 1) / d0, 4), reference=round(exact, 4)))

# Euler buckling: numpy beam eigen-solver and CalculiX solids (from 03)
rows.append(dict(check="cantilever 2 in Sch 40 pipe, 36 in: elastic buckling load, lb", tool="beam eigen-solver (osj.checks)",
                 value=round(ck.stepped_cantilever_pcr([(L, E_STEEL * math.pi / 64 * (pipe.OD**4 - pipe.ID**4))])),
                 reference=round(math.pi**2 * E_STEEL * math.pi / 64 * (pipe.OD**4 - pipe.ID**4) / (2 * L)**2)))
for name, tool in (("validation_solid_fe.csv", "CalculiX C3D10 solids"),):
    p = TAB / name
    if p.exists():
        v = pd.read_csv(p)
        rows.append(dict(check="cantilever 2 in Sch 40 pipe, 36 in: elastic buckling load, lb", tool=tool, value=v.solid_fe[1], reference=v.closed_form[1]))
        rows.append(dict(check="cantilever 2 in Sch 40 pipe, 36 in: tip deflection under 100 lb, in", tool=tool, value=v.solid_fe[0], reference=v.closed_form[0]))
for name, lab in (("validation_stack_model.csv", "OpenSeesPy stack model"),):
    p = TAB / name
    if p.exists():
        for _, r in pd.read_csv(p).iterrows():
            rows.append(dict(check=r["case"], tool=lab, value=r["model"], reference=r["exact"]))
p = TAB / "fea_screw_offaxis.csv"
if p.exists():
    for _, r in pd.read_csv(p).head(2).iterrows():
        rows.append(dict(check="D1-B screw: " + r["quantity"], tool="CalculiX C3D10 solids", value=r["solid_fe"], reference=r["closed_form"]))
p = TAB / "fea_whole_jack_buckling.csv"
if p.exists():
    for _, r in pd.read_csv(p).iterrows():
        rows.append(dict(check=f"{r['variant']}: whole-jack elastic buckling, fixed base, free head, kip", tool="CalculiX solids vs beam eigen-solver",
                         value=r["solid_fe_pcr_kip"], reference=r["beam_fe_pcr_kip"]))
p = TAB / "benchmark_ellis.csv"
if p.exists():
    for _, r in pd.read_csv(p).iterrows():
        rows.append(dict(check=f"4x4 DF-L No.1 shore, {int(r['height_ft'])} ft: allowable load, lb", tool="NDS column formula (osj.checks) vs Ellis published table",
                         value=r["nds_dfl_lb"], reference=r["ellis_lb"]))
df = pd.DataFrame(rows); df["ratio"] = (df.value / df.reference).round(3)
df.to_csv(TAB / "validation_cross_solver.csv", index=False)
print(df.to_string(index=False))
