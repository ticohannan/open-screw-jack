# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Layer 2: nonlinear 2D stack model in OpenSeesPy.

The jack and whatever is under/over it are a chain of
  * beam-column elements (pipe, screw, timber post) with yielding fibre sections and
    corotational geometry (large displacement, P-delta, plastic hinges), and
  * zero-length "bearing interfaces": a row of compression-only springs across the
    contact width that can lift off at one edge and crush at the other.
The head of the stack stays level (it is pressed against the house) and is either
free to move sideways (house not braced) or driven sideways (racking / lean).

Procedure for one run: apply the vertical load P, then push the head sideways under
displacement control and record the horizontal force H needed.  H > 0 means the stack
pushes back (stable); the lean where H returns to zero is the tip-over point.
"""
import math
import numpy as np
import openseespy.opensees as ops
from .data import E_STEEL

NF = 48  # springs across each interface
HARD = 0.002  # post-crushing stiffness ratio (pine side grain keeps a nearly flat plateau to ~30 % strain)
EPS0 = 1e-6  # in; break point just on the open side of zero so the first iteration sees the closed stiffness


def _iface_section(sec, mat0, it):
    w, d, ks, fu = it["w"], it["d"], it["ks"], it["fu"]
    hole = it.get("hole")
    ys = (np.arange(NF) + 0.5) / NF * w - w / 2
    dy = w / NF
    if fu is None:
        ops.uniaxialMaterial("ElasticMultiLinear", mat0, "-strain", -1.0, EPS0, 1.0, "-stress", -ks, 0.0, 1e-7 * ks)
    else:
        ey = fu / ks
        ops.uniaxialMaterial("ElasticMultiLinear", mat0, "-strain", -1.0, -ey, EPS0, 1.0,
                             "-stress", -(fu + HARD * ks * (1.0 - ey)), -fu, 0.0, 1e-7 * ks)
    ops.section("Fiber", sec)
    for y in ys:
        if hole:   # hex/round nut face with a central hole: chord of the annulus
            ro, ri = w / 2, hole / 2
            dep = 2 * math.sqrt(max(ro**2 - y**2, 0)) - 2 * math.sqrt(max(ri**2 - y**2, 0))
        else:
            dep = d
        if dep > 0:
            ops.fiber(float(y), 0.0, dep * dy, mat0)


def _beam_section(sec, mat0, s):
    if s[0] == "rect":
        _, b, d, E, _ = s
        ops.section("Elastic", sec, E, b * d, b**3 * d / 12.0)
        return
    Fy = s[-1]
    ops.uniaxialMaterial("Steel01", mat0, Fy, E_STEEL, 0.005)
    ops.section("Fiber", sec)
    if s[0] == "pipe":
        _, OD, t, _ = s
        ops.patch("circ", mat0, 24, 2, 0.0, 0.0, OD / 2 - t, OD / 2, 0.0, 360.0)
    else:
        _, dia, _ = s
        ops.patch("circ", mat0, 24, 6, 0.0, 0.0, 0.0, dia / 2, 0.0, 360.0)


def build(items, nel=4):
    """Create the model. Returns dict with top node, element groups and heights."""
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    ops.geomTransf("Corotational", 1)
    tag = dict(n=0, e=0, s=0)
    def new(k):
        tag[k] += 1
        return tag[k]
    x = y = 0.0
    ang = 0.0
    n0 = new("n"); ops.node(n0, x, y); ops.fix(n0, 1, 1, 1)
    cur = n0
    groups, z_if = {}, []
    for it in items:
        if it["type"] == "iface":
            n2 = new("n"); ops.node(n2, x, y)
            s = new("s"); _iface_section(s, 1000 + s, it)
            e = new("e")
            ops.element("zeroLengthSection", e, cur, n2, s, "-orient", 0.0, 1.0, 0.0, -1.0, 0.0, 0.0)
            # shear is carried by friction (checked separately); the upper node is the retained
            # one so that the head node stays a free degree of freedom for displacement control
            if cur == n0:
                ops.equalDOF(cur, n2, 1)
            else:
                ops.equalDOF(n2, cur, 1)
            groups.setdefault("iface", []).append((it["name"], e, it))
            z_if.append(y)
            cur = n2
        elif it["type"] == "hinge":
            n2 = new("n"); ops.node(n2, x, y); ops.equalDOF(n2, cur, 1, 2); cur = n2
        else:
            ang += it.get("kink", 0.0)
            n_e = nel if it["type"] == "beam" else 1
            if it["type"] == "beam":
                s = new("s"); _beam_section(s, 1000 + s, it["sec"])
                ops.beamIntegration("Lobatto", s, s, 4)
            for _ in range(n_e):
                x += it["L"] / n_e * math.sin(ang); y += it["L"] / n_e * math.cos(ang)
                n2 = new("n"); ops.node(n2, x, y)
                e = new("e")
                if it["type"] == "beam":
                    ops.element("dispBeamColumn", e, cur, n2, 1, s)
                else:
                    ops.element("elasticBeamColumn", e, cur, n2, 50.0, E_STEEL, 500.0, 1)
                groups.setdefault(it["name"], []).append(e)
                cur = n2
    ops.fix(cur, 0, 0, 1)        # head stays level
    return dict(top=cur, groups=groups, height=y, z_if=z_if, x_top=x)


def _solve(top, dof, du):
    ops.integrator("DisplacementControl", top, dof, du)
    for alg in (("Newton",), ("ModifiedNewton",), ("NewtonLineSearch", "-type", "Bisection")):
        ops.algorithm(*alg)
        if ops.analyze(1) == 0:
            return True
    return False


def rack(items, P, lean_max_deg=14.0, nsteps=280, nel=4, sec_props=None):
    """Vertical load P, then push the head sideways. Returns dict of arrays."""
    m = build(items, nel)
    top, H0 = m["top"], m["height"]
    ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1); ops.load(top, 0.0, -P, 0.0)
    ops.constraints("Transformation"); ops.numberer("RCM"); ops.system("UmfPack")
    ops.test("NormDispIncr", 1e-7, 60); ops.algorithm("Newton")
    ops.integrator("LoadControl", 0.05); ops.analysis("Static")
    ok = ops.analyze(20) == 0
    out = dict(P=P, height=H0, gravity_ok=ok, lean=[], H=[], Mscrew=[], dv=[])
    if not ok:
        return out
    ops.loadConst("-time", 0.0)
    ops.timeSeries("Linear", 2); ops.pattern("Plain", 2, 2); ops.load(top, 1.0, 0.0, 0.0)
    dmax = H0 * math.tan(math.radians(lean_max_deg))
    du = dmax / nsteps
    scr = m["groups"].get("screw", [])
    x0 = m["x_top"]
    i = 0
    while i < nsteps:
        step = du
        for _ in range(4):               # halve the step up to three times before giving up
            if _solve(top, 1, step):
                break
            step /= 2
        else:
            break
        i += 1
        d = ops.nodeDisp(top, 1)
        if abs(ops.getTime()) > 2 * P:   # spurious branch
            break
        out["lean"].append(math.degrees(math.atan((d) / H0)))
        out["H"].append(ops.getTime())
        out["dv"].append(-ops.nodeDisp(top, 2))
        Mm = 0.0
        for e in scr:
            f = ops.eleForce(e)
            Mm = max(Mm, abs(f[2]), abs(f[5]))
        out["Mscrew"].append(Mm)
    for k in ("lean", "H", "Mscrew", "dv"):
        out[k] = np.array(out[k])
    return out


def summarize(out, screw_d=None, Fy=None):
    """Tip angle (H returns to zero after its peak), peak sideways resistance, first screw yield."""
    r = dict(P=out["P"], height=out["height"], tip_deg=0.0, H_peak=0.0, lean_at_peak=0.0, yield_deg=np.nan, k0=np.nan)
    if not out["gravity_ok"] or len(out["H"]) < 3:
        r["status"] = "unstable under vertical load alone"
        return r
    H, lean = out["H"], out["lean"]
    r["k0"] = H[0] / max(lean[0], 1e-9)
    if H[0] <= 0:
        r["status"] = "unstable under vertical load alone"
        return r
    ip = int(np.argmax(H)); r["H_peak"] = float(H[ip]); r["lean_at_peak"] = float(lean[ip])
    neg = np.where(H[ip:] <= 0)[0]
    if len(neg):
        k = ip + neg[0]
        r["tip_deg"] = float(lean[k - 1] + (lean[k] - lean[k - 1]) * H[k - 1] / (H[k - 1] - H[k]))
        r["status"] = "tips"
    else:
        r["tip_deg"] = float(lean[-1]); r["status"] = "no tip within range" if len(H) > 250 else "solver stopped"
    if screw_d and Fy:
        S = math.pi * screw_d**3 / 32; A = math.pi * screw_d**2 / 4
        My = (Fy - out["P"] / A) * S
        iy = np.where(out["Mscrew"] >= My)[0]
        if len(iy):
            r["yield_deg"] = float(lean[iy[0]])
    return r


def euler_check(L=60.0, OD=2.375, t=0.1432, nel=8):
    """Validation: pinned-pinned elastic pipe. Infers Pcr from the amplification of a small
    sideways deflection (Southwell), returns (Pcr_model, Pcr_euler)."""
    I = math.pi / 64 * (OD**4 - (OD - 2 * t)**4); A = math.pi / 4 * (OD**2 - (OD - 2 * t)**2)
    Pe = math.pi**2 * E_STEEL * I / L**2
    res = []
    for frac in (0.0, 0.5):
        ops.wipe(); ops.model("basic", "-ndm", 2, "-ndf", 3); ops.geomTransf("Corotational", 1)
        for i in range(nel + 1):
            ops.node(i + 1, 0.0, L * i / nel)
        ops.fix(1, 1, 1, 0); ops.fix(nel + 1, 1, 0, 0)
        for i in range(nel):
            ops.element("elasticBeamColumn", i + 1, i + 1, i + 2, A, E_STEEL, I, 1)
        ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1)
        ops.load(nel + 1, 0.0, -frac * Pe, 0.0); ops.load(nel // 2 + 1, 1.0, 0.0, 0.0)
        ops.constraints("Plain"); ops.numberer("RCM"); ops.system("BandGeneral"); ops.test("NormDispIncr", 1e-9, 50)
        ops.algorithm("Newton"); ops.integrator("LoadControl", 0.1); ops.analysis("Static"); ops.analyze(10)
        res.append(ops.nodeDisp(nel // 2 + 1, 1))
    amp = res[1] / res[0]
    u = math.pi / 2 * math.sqrt(0.5)      # exact beam-column amplification for a midspan load at P = 0.5 Pe
    return amp, 3 * (math.tan(u) - u) / u**3, Pe
