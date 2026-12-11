# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Nails and other small dowels in wood: one fastener by the NDS yield-limit equations, a group by the elastic
method, and a ledger hung on studs. Units: in, lb, psi."""
import math
import numpy as np
from osj.checks import G_SP

NAILS = {"16d common": (0.162, 3.5), "10d common": (0.148, 3.0), "8d common": (0.131, 2.5)}    # shank diameter, length, in [NDS-L4]
SLIP_WOOD, SLIP_STEEL = 180000.0, 270000.0      # load/slip modulus = this x D^1.5, lb/in, wood or steel side member [NDS-SLIP]*
TOENAIL = 0.83                                  # toe-nail factor on Z [AWC-DA2]


def nail_fyb(D):
    """Bending yield strength of a common wire nail, psi [NDS-12]*."""
    return 100e3 if D <= 0.142 else 90e3 if D <= 0.177 else 80e3


def dowel_bearing(G, D):
    """Dowel bearing strength of wood, psi, for a dowel under 1/4 in [NDS-12]*."""
    assert D < 0.25
    return 16600.0 * G**1.84


def dowel_Z(D, ls, lm, G_side=G_SP, G_main=G_SP, Fyb=None):
    """Reference lateral design value Z, lb, and the governing yield mode, of one dowel under 1/4 in in single shear
    through a wood side member (thickness ls) into a wood main member (penetration lm) [NDS-12]."""
    Fyb = Fyb or nail_fyb(D)
    Fes, Fem = dowel_bearing(G_side, D), dowel_bearing(G_main, D)
    Rd = 2.2 if D <= 0.17 else 10 * D + 0.5
    Re, Rt = Fem / Fes, lm / ls
    k1 = (math.sqrt(Re + 2 * Re**2 * (1 + Rt + Rt**2) + Rt**2 * Re**3) - Re * (1 + Rt)) / (1 + Re)
    k2 = -1 + math.sqrt(2 * (1 + Re) + 2 * Fyb * (1 + 2 * Re) * D**2 / (3 * Fem * lm**2))
    k3 = -1 + math.sqrt(2 * (1 + Re) / Re + 2 * Fyb * (2 + Re) * D**2 / (3 * Fem * ls**2))
    modes = {"Im": D * lm * Fem / Rd, "Is": D * ls * Fes / Rd, "II": k1 * D * ls * Fes / Rd,
             "IIIm": k2 * D * lm * Fem / ((1 + 2 * Re) * Rd), "IIIs": k3 * D * ls * Fem / ((2 + Re) * Rd),
             "IV": D**2 / Rd * math.sqrt(2 * Fem * Fyb / (3 * (1 + Re)))}
    m = min(modes, key=modes.get)
    return modes[m], m


BOLT_FYB = 45000.0              # psi, bending yield of a common steel bolt [TR12] [CALTRANS-D12]
STEEL_FES = 87000.0             # psi, dowel bearing of an A36 side plate (1.5 Fu) [TR12]
CM_DOWEL = 0.7                  # wet-service factor on Z for dowels in lumber used wet [AWC-CONN]


def group_action(n, s, D, EA_main, EA_side, steel_side=False):
    """Group action factor Cg for n dowels in a row at spacing s (NDS equation 11.3-1 [CALTRANS-D12]): the end
    dowels of a row carry more than the middle ones because the members stretch between them."""
    if n < 2:
        return 1.0
    g = slip_modulus(D, steel_side); u = 1 + g * s / 2 * (1 / EA_main + 1 / EA_side); m = u - math.sqrt(u * u - 1)
    R = min(EA_side / EA_main, EA_main / EA_side)
    return m * (1 - m**(2 * n)) / (n * ((1 + R * m**n) * (1 + m) - 1 + m**(2 * n))) * (1 + R) / (1 - m)


def bolt_Z(D, t_side, t_main, steel_side=False, double=True, G=G_SP, Fyb=BOLT_FYB):
    """Reference lateral design value Z, lb, and the governing yield mode, of one bolt (1/4 in or more) loaded along the
    grain: a main member t_main thick between two side members t_side thick (double shear) or against one (single shear).
    Side members wood of the same species, or steel plate [NDS-12]. Dowel bearing of wood along the grain: 11,200 G*."""
    Fem = 11200.0 * G; Fes = STEEL_FES if steel_side else Fem; Re = Fem / Fes; Rt = t_main / t_side; ls, lm = t_side, t_main
    k1 = (math.sqrt(Re + 2 * Re**2 * (1 + Rt + Rt**2) + Rt**2 * Re**3) - Re * (1 + Rt)) / (1 + Re)
    k2 = -1 + math.sqrt(2 * (1 + Re) + 2 * Fyb * (1 + 2 * Re) * D**2 / (3 * Fem * lm**2))
    k3 = -1 + math.sqrt(2 * (1 + Re) / Re + 2 * Fyb * (2 + Re) * D**2 / (3 * Fem * ls**2))
    if double:
        modes = {"Im": D * lm * Fem / 4.0, "Is": 2 * D * ls * Fes / 4.0, "IIIs": 2 * k3 * D * ls * Fem / ((2 + Re) * 3.2),
                 "IV": 2 * D**2 / 3.2 * math.sqrt(2 * Fem * Fyb / (3 * (1 + Re)))}
    else:
        modes = {"Im": D * lm * Fem / 4.0, "Is": D * ls * Fes / 4.0, "II": k1 * D * ls * Fes / 3.6, "IIIm": k2 * D * lm * Fem / ((1 + 2 * Re) * 3.2),
                 "IIIs": k3 * D * ls * Fem / ((2 + Re) * 3.2), "IV": D**2 / 3.2 * math.sqrt(2 * Fem * Fyb / (3 * (1 + Re)))}
    m = min(modes, key=modes.get)
    return modes[m], m


def nail_Z(name, side_t, G=G_SP):
    """Z of a named common nail driven through a side member of thickness side_t into the same species."""
    D, L = NAILS[name]
    return dowel_Z(D, side_t, L - side_t, G, G)


def slip_modulus(D, steel_side=False):
    """Load/slip modulus of one dowel at working load, lb/in."""
    return (SLIP_STEEL if steel_side else SLIP_WOOD) * D**1.5


def group_elastic(xy, force, at):
    """Force on each fastener of a group of equal fasteners at points xy (n x 2) from a load `force` (2-vector) whose
    line of action passes through `at`: an equal share plus the twist about the group's center. Returns (n x 2)."""
    xy = np.asarray(xy, float); force = np.asarray(force, float); c = xy.mean(axis=0); r = xy - c
    M = (at[0] - c[0]) * force[1] - (at[1] - c[1]) * force[0]
    J = float((r**2).sum())
    tw = np.column_stack([-r[:, 1], r[:, 0]]) * (M / J if J > 0 else 0.0)
    return force / len(xy) + tw


def ledger_on_studs(length, stud_sp, post_sp, w, EI, k_stud):
    """A ledger of the given length (in) fastened to studs every stud_sp and carried by posts every post_sp, lifting
    a wall that weighs w (lb/in) and moves as one stiff piece (its plates and sheathing tie the studs together).
    Each stud's fasteners are a spring k_stud (lb/in). Returns dict(x of studs, stud forces, post reactions,
    largest ledger moment). With a limp wall every stud would simply bring its own share w x stud_sp."""
    xs = np.arange(0.0, length + 1e-9, stud_sp); xp = np.arange(0.0, length + 1e-9, post_sp)
    x = np.unique(np.round(np.concatenate([xs, xp]), 6)); n = len(x)
    K = np.zeros((2 * n + 1, 2 * n + 1)); d = 2 * n                      # last dof: the wall's drop
    for i in range(n - 1):
        L = x[i + 1] - x[i]; k = EI / L**3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L],
                                                        [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
        ix = [2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3]
        K[np.ix_(ix, ix)] += k
    si = [int(np.argmin(abs(x - v))) for v in xs]; pi = [int(np.argmin(abs(x - v))) for v in xp]
    for i in si:                                                         # spring between the wall (dof d) and the ledger, both positive down
        K[2 * i, 2 * i] += k_stud; K[d, d] += k_stud; K[2 * i, d] -= k_stud; K[d, 2 * i] -= k_stud
    F = np.zeros(2 * n + 1); F[d] = w * length
    free = [j for j in range(2 * n + 1) if j not in {2 * i for i in pi}]
    u = np.zeros(2 * n + 1); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    stud = np.array([k_stud * (u[d] - u[2 * i]) for i in si])
    R = K @ u - F; post = np.array([-R[2 * i] for i in pi])
    Mmax = 0.0
    for i in range(n - 1):
        L = x[i + 1] - x[i]; ue = u[[2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3]]
        m1 = EI / L**2 * (-6 * ue[0] - 4 * L * ue[1] + 6 * ue[2] - 2 * L * ue[3]); m2 = EI / L**2 * (6 * ue[0] + 2 * L * ue[1] - 6 * ue[2] + 4 * L * ue[3])
        Mmax = max(Mmax, abs(m1), abs(m2))
    return dict(x=xs, stud=stud, post=post, moment=Mmax, drop=float(u[d]))
