# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Load that arrives suddenly on a jack already carrying load (docs/step_load.md).

Three ways it can arrive, each with a closed form and a time history that is checked against it:
  ramp   the added load comes on over a rise time (a neighboring jack let down fast, a crib settling);
  lost   a neighboring support is gone in an instant and the beam passes its load along (beam on jacks, time history);
  drop   the beam falls through a gap onto the head (a shim or packer kicked out).
Lengths in inches, forces in lb, time in seconds; downward is positive."""
import math, pathlib
import numpy as np
from .data import E_STEEL, E_perp, WOOD, CM_WET
from . import house, kit

G = 386.09                                  # in/s^2
JOIST_HOLD = 1300.0                         # lb, the joist jacks' ordinary load (the lower load of case f11 for J1 and J1-C)
ZETAS = (0.0, 0.02, 0.05)                   # fraction of critical damping tried: none, and a low and an ordinary figure for a timber floor (assumed range)
SOFT = (1.0, 0.25, 0.0625)                  # support stiffness tried as a fraction of the jack's own: the ground under the pad is not in `stiffness`
WALL = (1.0, 10.0, 100.0)                   # beam stiffness tried as a multiple of the bare beam's: a wall standing on the beam bends with it


# ---- closed forms ---------------------------------------------------------------------------------------------------
def period(W, k):
    """Natural period of a weight W on a spring k."""
    return 2 * math.pi * math.sqrt(W / G / k)


def ramp_factor(tr, T):
    """Peak response / static response of an undamped mass on a spring when the load rises evenly over tr and then stays."""
    x = math.pi * tr / T
    return 2.0 if x < 1e-9 else 1.0 + abs(math.sin(x)) / x


def step_factor(zeta):
    """The same for a load put on in an instant, with damping: 1 + exp(-pi z / sqrt(1 - z^2))."""
    return 1.0 + math.exp(-math.pi * zeta / math.sqrt(1 - zeta**2))


def drop_factor(h, dst):
    """Peak force / weight when a weight falls h onto a spring it compresses dst at rest: 1 + sqrt(1 + 2 h / dst)."""
    return 1.0 + math.sqrt(1.0 + 2.0 * h / dst)


def drop_gap(factor, dst):
    """The fall that gives `factor` (drop_factor turned round); 0 if the factor is 2 or less."""
    return max(0.0, ((factor - 1.0)**2 - 1.0) * dst / 2.0)


# ---- the jack as a spring -------------------------------------------------------------------------------------------
def bed_kv_ratio(face, wet=False):
    """Solid beam / spring bed for a face pressed straight in (case f19, column kv_fe_over_hand, finest mesh); 1.0 without the table."""
    f = pathlib.Path(__file__).resolve().parents[1] / "results/tables/fea_tall_head_bed.csv"
    if not f.exists():
        return 1.0
    import pandas as pd
    d = pd.read_csv(f); d = d[(d.lumber == ("wet" if wet else "dry")) & d.finished.astype(str).str.lower().isin(["true", "1"])]
    if not len(d):
        return 1.0
    d = d[d.face_in == min(d.face_in.unique(), key=lambda v: abs(v - face))]
    return float(d.sort_values("mesh_h_in").kv_fe_over_hand.iloc[0])


def stiffness(j, beam_w=3.5, beam_t=5.5, grade="SP No.2 2x6/4x6", pad=None, wet=False):
    """Axial stiffness of a jack between the beam and the top of the ground, lb/in: dict of the parts in series and `total`.
    screw: bare screw between nut and head, root area; body: the pipe; head bed: the beam's side grain under the head plate
    (across-grain modulus over the beam depth, times the solid-beam ratio of case f19); pad: the wood pad under the base plate,
    compressed only under the plate. The ground is left out: see SOFT."""
    pad = pad or kit.PAD_A
    Ep = E_perp(WOOD[grade]["E"]) * (CM_WET["E"] if wet else 1.0)
    b = j.top[1]
    parts = {"screw": E_STEEL * j.screw.A_root / max(j.ext, 0.5)}
    if j.body:
        parts["body"] = E_STEEL * j.body.A / j.body_len
    parts["head bed"] = Ep / beam_t * bed_kv_ratio(b, wet) * b * min(b, beam_w)
    parts["pad"] = Ep * j.base[0]**2 / pad.t
    parts["total"] = 1.0 / sum(1.0 / v for v in parts.values())
    return parts


# ---- time integration -----------------------------------------------------------------------------------------------
def newmark(M, C, K, f, u0, dt, n, contact=None):
    """Average-acceleration Newmark for M a + C v + K u + sum_i ks_i max(u_i, 0) e_i = f(t), from rest at u0.
    `contact`: list of (dof, ks): one-way springs that push only while u > 0 (a jack cannot pull the beam down).
    Returns t (n+1), u (n+1, ndof)."""
    M, C, K = (np.atleast_2d(np.asarray(a, float)) for a in (M, C, K))
    nd = len(u0); contact = contact or []
    def Kc(u):
        Ka = K.copy()
        for d, ks in contact:
            if u[d] > 0:
                Ka[d, d] += ks
        return Ka
    u = np.array(u0, float); v = np.zeros(nd)
    a = np.linalg.solve(M, f(0.0) - C @ v - Kc(u) @ u)
    U = np.empty((n + 1, nd)); U[0] = u
    a0, a1 = 4.0 / dt**2, 2.0 / dt
    for i in range(1, n + 1):
        rhs = f(i * dt) + M @ (a0 * u + 2 * a1 * v + a) + C @ (a1 * u + v)
        un = u
        for _ in range(12):                                   # settle which one-way springs are in contact at the end of the step
            Ka = Kc(un)
            un2 = np.linalg.solve(a0 * M + a1 * C + Ka, rhs)
            same = all((un2[d] > 0) == (un[d] > 0) for d, _ in contact)
            un = un2
            if same:
                break
        vn = a1 * (un - u) - v
        an = a0 * (un - u) - 2 * a1 * v - a
        u, v, a = un, vn, an; U[i] = u
    return np.arange(n + 1) * dt, U


def ramp_history(W0, dW, k, tr, zeta=0.0, cycles=6, per=200):
    """A jack holding W0 gets dW more over rise time tr (the mass is the whole weight, W0 + dW). Returns
    (peak added force / dW, period): one mass on one spring, integrated in time."""
    m = (W0 + dW) / G; T = 2 * math.pi * math.sqrt(m / k); dt = min(T, max(tr, T / 50)) / per
    c = 2 * zeta * math.sqrt(k * m)
    f = lambda t: np.array([W0 + dW * min(1.0, t / tr if tr > 0 else 1.0)])
    n = int((tr + cycles * T) / dt)
    _, U = newmark([[m]], [[c]], [[k]], f, [W0 / k], dt, n)
    return (k * U[:, 0].max() - W0) / dW, T


def drop_history(W, k, h, per=400):
    """A weight W falls h onto a spring k that only pushes. Returns peak force / W."""
    m = W / G; T = 2 * math.pi * math.sqrt(m / k); dt = T / per
    tf = math.sqrt(2 * h / G)
    n = int((tf + 3 * T) / dt) + 1
    _, U = newmark([[m]], [[0.0]], [[0.0]], lambda t: np.array([W]), [-h], dt, n, contact=[(0, k)])
    return k * U[:, 0].max() / W


# ---- a beam on jacks, one of them lost ------------------------------------------------------------------------------
def _beam(n_spans, s, EI, w, nel):
    """Stiffness, consistent mass and gravity load of a uniform beam of n_spans x s carrying w (lb/in); 2 dof a node (down, rotation)."""
    nn = n_spans * nel + 1; le = s / nel; nd = 2 * nn
    K = np.zeros((nd, nd)); M = np.zeros((nd, nd)); f = np.zeros(nd)
    ke = EI / le**3 * np.array([[12, 6 * le, -12, 6 * le], [6 * le, 4 * le**2, -6 * le, 2 * le**2],
                                [-12, -6 * le, 12, -6 * le], [6 * le, 2 * le**2, -6 * le, 4 * le**2]])
    me = w / G * le / 420 * np.array([[156, 22 * le, 54, -13 * le], [22 * le, 4 * le**2, 13 * le, -3 * le**2],
                                      [54, 13 * le, 156, -22 * le], [-13 * le, -3 * le**2, -22 * le, 4 * le**2]])
    fe = w * le * np.array([0.5, le / 12, 0.5, -le / 12])
    for e in range(nn - 1):
        ix = np.arange(2 * e, 2 * e + 4)
        K[np.ix_(ix, ix)] += ke; M[np.ix_(ix, ix)] += me; f[ix] += fe
    return K, M, f


def lost_support(size, s_ft, w_plf, kj, lost, n_spans=5, zeta=0.0, wall=1.0, E=None, nel=6, t_end=None, one_way=True, dt_div=1):
    """A beam of `n_spans` equal spans stands on jacks of stiffness kj and carries w_plf. Support number `lost` (0 = the end)
    is gone at t = 0. Supports push only. Returns a dict: reactions before, at rest after, and the peak in time on every
    support that is left; the factor (peak rise / rise at rest) on the worst neighbor; the beam's sag and bending stress
    under the lost support at rest and at the peak; the slowest period of the beam as it is left."""
    b, d = house.DRESSED[size]; E = E or WOOD["SP No.2 2x6/4x6"]["E"]
    s = s_ft * 12.0; w = w_plf / 12.0
    EIb = E * b * d**3 / 12; EI = EIb * wall
    K, M, f = _beam(n_spans, s, EI, w, nel)
    sup = [2 * i * nel for i in range(n_spans + 1)]
    def spr(live):
        Ks = np.zeros_like(K)
        for i in live:
            Ks[sup[i], sup[i]] += kj
        return Ks
    every = list(range(n_spans + 1)); left = [i for i in every if i != lost]
    u0 = np.linalg.solve(K + spr(every), f); R0 = kj * u0[sup]
    live = list(left)                                           # at rest after the loss; supports that would pull are let go
    for _ in range(n_spans):
        u1 = np.linalg.solve(K + spr(live), f)
        pull = [i for i in live if u1[sup[i]] < 0]
        if not pull or not one_way:
            break
        live = [i for i in live if i not in pull]
    R1 = np.array([kj * max(u1[sup[i]], 0.0) if (i in live or not one_way) and i != lost else 0.0 for i in every])
    if not one_way:
        R1 = np.array([kj * u1[sup[i]] if i != lost else 0.0 for i in every])
    K1 = K + spr(live)
    lam = np.sort(np.real(np.linalg.eigvals(np.linalg.solve(M, K1)))); om = np.sqrt(lam[lam > 1e-6][:2])
    T1 = 2 * math.pi / om[0]
    if zeta > 0:                                                # Rayleigh damping set at the two slowest modes
        a_m = 2 * zeta * om[0] * om[1] / (om[0] + om[1]); a_k = 2 * zeta / (om[0] + om[1])
    else:
        a_m = a_k = 0.0
    Tj = 2 * math.pi * math.sqrt(w * s / G / kj)                # one bay's weight on one jack
    dt = min(T1 / 400, Tj / 12) / dt_div; t_end = t_end or 4 * T1; n = int(t_end / dt)
    if one_way:
        C = a_m * M + a_k * K1
        t, U = newmark(M, C, K, lambda tt: f, u0, dt, n, contact=[(sup[i], kj) for i in left])
        Rt = kj * np.clip(U[:, [sup[i] for i in left]], 0, None)
    else:
        C = a_m * M + a_k * K1
        t, U = newmark(M, C, K1, lambda tt: f, u0, dt, n)
        Rt = kj * U[:, [sup[i] for i in left]]
    Rpk = np.zeros(n_spans + 1); Rmin = np.zeros(n_spans + 1)
    for c, i in enumerate(left):
        Rpk[i] = Rt[:, c].max(); Rmin[i] = Rt[:, c].min()
    nb = [i for i in (lost - 1, lost + 1) if 0 <= i <= n_spans]
    worst = max(nb, key=lambda i: Rpk[i])
    def moment(u):                                             # bending moment at the lost support, from the element on its side that exists
        e = sup[lost] // 2 - (1 if lost == n_spans else 0); le = s / nel
        ue = u[2 * e:2 * e + 4]
        xi = 1.0 if lost == n_spans else 0.0
        B = np.array([-6 + 12 * xi, le * (-4 + 6 * xi), 6 - 12 * xi, le * (-2 + 6 * xi)]) / le**2
        return EI * float(B @ ue)
    # the largest moment anywhere in the beam at rest after the loss (nodes), on the bare beam's section
    le = s / nel
    def mmax(u):
        best = 0.0
        for e in range(n_spans * nel):
            ue = u[2 * e:2 * e + 4]
            for xi in (0.0, 1.0):
                B = np.array([-6 + 12 * xi, le * (-4 + 6 * xi), 6 - 12 * xi, le * (-2 + 6 * xi)]) / le**2
                best = max(best, abs(EIb * float(B @ ue)))     # the bare beam's share of the curvature
        return best
    S = b * d**2 / 6
    return dict(size=size, span_ft=s_ft, w_plf=w_plf, kj=kj, lost=lost, zeta=zeta, wall=wall, R0=R0, R1=R1, Rpk=Rpk, Rmin=Rmin,
                neighbor=worst, hold_lb=float(R0[worst]), rest_lb=float(R1[worst]), peak_lb=float(Rpk[worst]),
                added_rest_lb=float(R1[worst] - R0[worst]), added_peak_lb=float(Rpk[worst] - R0[worst]),
                factor=float((Rpk[worst] - R0[worst]) / (R1[worst] - R0[worst])),
                peak_over_hold=float(Rpk[worst] / R0[worst]), lifted=[i for i in left if Rmin[i] <= 0.0],
                sag_rest_in=float(u1[sup[lost]]), sag_peak_in=float(U[:, sup[lost]].max()),
                fb_rest_psi=mmax(u1) / S, fb_peak_psi=max(mmax(u) for u in U[::max(1, n // 400)]) / S,
                T_beam_s=float(T1), T_jack_s=float(Tj), t=t, R_t=Rt[:, left.index(worst)])
