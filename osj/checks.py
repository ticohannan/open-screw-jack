# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Layer 1: closed-form limit-state checks.

Every function returns nominal strength in lb (expected onset of that failure
mode with code-minimum material) so that different safety factors can be
applied afterwards.  ASD safety factors (omega) follow AISC 360 for steel;
wood values are NDS allowable stresses and already contain their own margin.
"""
import math
from .data import E_STEEL, FC_PERP_MEAN_FACTOR

# ---------------- steel ---------------------------------------------------

def aisc_column(A, r, KL, Fy, E=E_STEEL):
    """AISC 360-16 Eq. E3-1..E3-4 flexural buckling, nominal Pn."""
    if KL <= 0:
        return Fy * A
    sl = KL / r
    Fe = math.pi**2 * E / sl**2
    Fcr = 0.658**(Fy / Fe) * Fy if sl <= 4.71 * math.sqrt(E / Fy) else 0.877 * Fe
    return Fcr * A


def euler(E, I, KL):
    return math.pi**2 * E * I / KL**2


def fillet_weld(w, length, FEXX):
    """AISC 360 J2.4: Rn = 0.60 FEXX (0.707 w) L ; omega = 2.00."""
    return 0.60 * FEXX * 0.707 * w * length


def thread_strip(th, Le, Fu_screw, Fu_nut):
    """Thread stripping (shear rupture 0.6 Fu As) of screw threads and nut threads.

    UN shear areas from the FED-STD-H28 expressions reduced to basic dimensions:
    screw threads shear at the nut minor diameter over 75 % of the cylinder,
    nut threads shear at the screw major diameter over 87.5 %.
    Acme: tooth thickness at the root = 0.629 p (29 deg flanks).
    """
    if th.form == "UN":
        As_s = math.pi * th.d_minor_nut * Le * 0.75
        As_n = math.pi * th.D * Le * 0.875
    else:
        As_s = math.pi * th.d_minor_nut * Le * 0.629
        As_n = math.pi * th.D * Le * 0.629
    return min(0.6 * Fu_screw * As_s, 0.6 * Fu_nut * As_n)


def thread_bearing_area(th, Le):
    """Projected flank contact area of the engaged threads."""
    return math.pi * th.d_pitch * th.h_contact * Le / th.p


def raise_torque(th, P, f_thread=0.15, f_collar=0.15, d_collar=None):
    """Torque to raise load P (power-screw equation with collar friction).

    Returns (T_total, T_thread, self_locking) in in-lb.
    """
    lam, alpha = th.lead_angle, th.half_angle
    fe = f_thread / math.cos(alpha)
    Tt = P * th.d_pitch / 2 * (math.tan(lam) + fe) / (1 - fe * math.tan(lam))
    Tc = P * f_collar * (d_collar or 1.25 * th.D) / 2
    return Tt + Tc, Tt, fe > math.tan(lam)


def plate_bearing_steel(A, Fy):
    """AISC 360 J7 bearing on finished/contact surfaces: Rn = 1.8 Fy Apb; omega 2.00."""
    return 1.8 * Fy * A


def ring_plate_collapse(P_unit_mp, R, r0, clamped=False):
    """Yield-line collapse load of a circular plate of radius R loaded over a
    central circle of radius r0: P = 2 pi mp / (1 - 2 r0 / (3 R)); clamped edge doubles it."""
    P = 2 * math.pi * P_unit_mp / (1 - 2 * r0 / (3 * R))
    return 2 * P if clamped else P


def punch_plate_collapse(mp, R, r0, clamped=False):
    """Yield-line collapse load of a circular plate (support radius R) pushed by a stiff
    punch of radius r0 (the nut): P = 2 pi mp / (1 - r0 / R); a clamped edge doubles it.
    Checked against the solid FE models in analysis/03: for 1/4 and 3/8 in plates the simply supported
    value is within about 20 % of FE first yield, and FE collapse lies above the clamped value."""
    P = 2 * math.pi * mp / (1 - r0 / R)
    return 2 * P if clamped else P


def punching_shear(d_punch, t, Fy):
    """AISC 360 J4.2 shear yielding on the cylinder under the nut: 0.60 Fy (pi d t); omega 1.50."""
    return 0.60 * Fy * math.pi * d_punch * t


def mp_plate(t, Fy):
    return Fy * t**2 / 4.0


def plate_effective_overhang(t, Fy, fp, omega=1.67):
    """Cantilever length a plate of thickness t can spread a bearing pressure fp
    before the plate itself reaches its allowable bending stress
    (AISC Design Guide 1 base-plate method, ASD: t = m sqrt(2 fp omega / Fy))."""
    return t / math.sqrt(2 * fp * omega / Fy)


def mp_round(d, Fy):
    return Fy * d**3 / 6.0


def mpc_round(d, Fy, P):
    """Plastic moment of a solid round bar reduced for axial load (lower-bound
    parabolic interaction)."""
    Py = Fy * math.pi / 4 * d**2
    x = min(abs(P) / Py, 1.0)
    return mp_round(d, Fy) * (1 - x**2)


def bolt_shear(d, Fu, planes=2, threads_in_plane=True):
    """AISC 360 J3.6: Fnv = 0.45 Fu (threads in plane) or 0.563 Fu; omega 2.00."""
    Fnv = (0.45 if threads_in_plane else 0.563) * Fu
    return Fnv * math.pi / 4 * d**2 * planes


def hole_bearing(d, t, Fu, walls=2):
    """AISC 360 J3.10 bearing at bolt holes (deformation not a concern): 3.0 d t Fu
    capped here at the 2.4 d t Fu deformation-limited value; omega 2.00."""
    return 2.4 * d * t * Fu * walls

# ---------------- wood ----------------------------------------------------

def bearing_area_factor(lb):
    """NDS 3.10.4: Cb = (lb + 0.375) / lb for bearing length lb < 6 in measured
    along the grain and at least 3 in from the member end."""
    return (lb + 0.375) / lb if lb < 6.0 else 1.0


def wood_bearing(width_cross, length_along, Fc_perp, use_cb=True, CM=1.0):
    """Allowable bearing perpendicular to grain (NDS 3.10.2): Fc_perp' * A."""
    cb = bearing_area_factor(length_along) if use_cb else 1.0
    return Fc_perp * CM * cb * width_cross * length_along


def wood_crush_mean(width_cross, length_along, Fc_perp, CM=1.0):
    """Estimated mean load at which side-grain crushing reaches 0.04 in (see data.FC_PERP_MEAN_FACTOR)."""
    return FC_PERP_MEAN_FACTOR * Fc_perp * CM * width_cross * length_along


def nds_column(b, d, le, Fc, Emin, CD=1.0, CF=1.0, CM_fc=1.0, CM_E=1.0, c=0.8):
    """NDS 3.7.1 column stability factor; returns (allowable P, Cp, le/d)."""
    dmin = min(b, d)
    Fcs = Fc * CD * CF * CM_fc
    FcE = 0.822 * Emin * CM_E / (le / dmin)**2
    ratio = FcE / Fcs
    Cp = (1 + ratio) / (2 * c) - math.sqrt(((1 + ratio) / (2 * c))**2 - ratio / c)
    return Fcs * Cp * b * d, Cp, le / dmin

# ---------------- rocking / sway stability ---------------------------------

def stress_block_arm(P, width_in_plane, depth_out, f_u):
    """Lever arm of a rigid-plastic no-tension bearing interface carrying axial P:
    stress block length a = P / (f_u * depth); arm = (width - a) / 2 (>= 0)."""
    if f_u is None:                      # steel on steel: resultant can reach the edge
        return width_in_plane / 2
    a = P / (f_u * depth_out)
    return max((width_in_plane - a) / 2, 0.0)


def stepped_cantilever_pcr(segments, n=40):
    """Elastic critical load of a fixed-free column made of segments [(L, EI), ...] listed
    from the fixed end, by a beam finite-element eigenvalue solve (independent of OpenSees/CalculiX)."""
    import numpy as np
    from scipy.linalg import eigh
    els = []
    for L, EI in segments:
        m = max(2, int(round(n * L / sum(s[0] for s in segments))))
        els += [(L / m, EI)] * m
    N = len(els) + 1
    K = np.zeros((2 * N, 2 * N)); G = np.zeros_like(K)
    for i, (l, EI) in enumerate(els):
        k = EI / l**3 * np.array([[12, 6 * l, -12, 6 * l], [6 * l, 4 * l * l, -6 * l, 2 * l * l],
                                  [-12, -6 * l, 12, -6 * l], [6 * l, 2 * l * l, -6 * l, 4 * l * l]])
        g = 1 / (30 * l) * np.array([[36, 3 * l, -36, 3 * l], [3 * l, 4 * l * l, -3 * l, -l * l],
                                     [-36, -3 * l, 36, -3 * l], [3 * l, -l * l, -3 * l, 4 * l * l]])
        d = slice(2 * i, 2 * i + 4)
        K[d, d] += k; G[d, d] += g
    w = eigh(K[2:, 2:], G[2:, 2:], eigvals_only=True)
    return float(w[0])


def stepped_column_pcr(segments, bc="pinned-pinned", n=120):
    """Elastic critical load of a column of segments [(L, EI), ...] with end conditions
    'pinned-pinned', 'fixed-free' or 'fixed-pinned' (first end listed first), by a beam eigen-solve."""
    import numpy as np
    from scipy.linalg import eigh
    Lt = sum(s[0] for s in segments)
    els = []
    for L, EI in segments:
        m = max(4, int(round(n * L / Lt)))
        els += [(L / m, EI)] * m
    N = len(els) + 1
    K = np.zeros((2 * N, 2 * N)); G = np.zeros_like(K)
    for i, (l, EI) in enumerate(els):
        k = EI / l**3 * np.array([[12, 6 * l, -12, 6 * l], [6 * l, 4 * l * l, -6 * l, 2 * l * l],
                                  [-12, -6 * l, 12, -6 * l], [6 * l, 2 * l * l, -6 * l, 4 * l * l]])
        g = 1 / (30 * l) * np.array([[36, 3 * l, -36, 3 * l], [3 * l, 4 * l * l, -3 * l, -l * l],
                                     [-36, -3 * l, 36, -3 * l], [3 * l, -l * l, -3 * l, 4 * l * l]])
        d = slice(2 * i, 2 * i + 4)
        K[d, d] += k; G[d, d] += g
    fixed = {"pinned-pinned": [0, 2 * N - 2], "fixed-free": [0, 1], "fixed-pinned": [0, 1, 2 * N - 2]}[bc]
    keep = [i for i in range(2 * N) if i not in fixed]
    w = eigh(K[np.ix_(keep, keep)], G[np.ix_(keep, keep)], eigvals_only=True)
    return float(w[0])


# ---------------- lag screws (NDS chapter 12; equations recalled, see bibliography) -----------

LAG_ROOT = {0.25: 0.173, 0.3125: 0.227, 0.375: 0.265, 0.5: 0.371, 0.625: 0.471}   # root diameter, NDS Table L2*
LAG_FYB = {0.25: 70e3, 0.3125: 60e3, 0.375: 45e3, 0.5: 45e3, 0.625: 45e3}          # bending yield, NDS Table 12J note*
G_SP = 0.55                                                                          # Southern Pine specific gravity [NDS]*


def lag_withdrawal(D, pen, G=G_SP, wet=False):
    """NDS reference withdrawal design value, lb: W = 1800 G^1.5 D^0.75 per inch of thread in side grain
    (confirmed, [NDS-LAG]).  Wet service factor 0.7*.  The Wood Handbook mean ultimate is 4.5 times this."""
    return 1800.0 * G**1.5 * D**0.75 * pen * (0.7 if wet else 1.0)


def lag_lateral_steel_plate(D, pen, t_plate, G=G_SP, perp=True, Fu_plate=58e3, wet=False):
    """NDS yield-limit reference lateral design value Z, lb, of one lag screw through a steel side plate
    into wood (single shear).  perp=True loads the wood across the grain (the conservative direction)."""
    Dr, Fyb = LAG_ROOT[D], LAG_FYB[D]
    Fem = 6100.0 * G**1.45 / math.sqrt(D) if perp else 11200.0 * G
    Fes = 1.5 * Fu_plate
    lm, ls = pen, t_plate
    Re, Rt = Fem / Fes, lm / ls
    Kt = 1.25 if perp else 1.0
    k1 = (math.sqrt(Re + 2 * Re**2 * (1 + Rt + Rt**2) + Rt**2 * Re**3) - Re * (1 + Rt)) / (1 + Re)
    k2 = -1 + math.sqrt(2 * (1 + Re) + 2 * Fyb * (1 + 2 * Re) * Dr**2 / (3 * Fem * lm**2))
    k3 = -1 + math.sqrt(2 * (1 + Re) / Re + 2 * Fyb * (2 + Re) * Dr**2 / (3 * Fem * ls**2))
    Z = min(Dr * lm * Fem / (4 * Kt), Dr * ls * Fes / (4 * Kt), k1 * Dr * ls * Fes / (3.6 * Kt),
            k2 * Dr * lm * Fem / ((1 + 2 * Re) * 3.2 * Kt), k3 * Dr * ls * Fem / ((2 + Re) * 3.2 * Kt),
            Dr**2 / (3.2 * Kt) * math.sqrt(2 * Fem * Fyb / (3 * (1 + Re))))
    return Z * (0.7 if wet else 1.0)
