# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Piers on soft ground beside a lift: how much of a pier's load the jack replacing it takes when the neighbors stand
on clay that gives (docs/soil.md, "Piers on soft ground").

A beam of equal spans on piers; each pier stands on a pad on the ground, so it is a spring: the pad on clay (a rigid
footing on an elastic half-space: k = 2 E r / (1 - nu^2), r the radius of a circle of the pad's area) in series with
the pier itself, taken as rigid. One interior pier is taken out and a jack set tight in its place first (on its own
pad on the same ground, in series with the jack's own stiffness, `step.stiffness`). The pier's load then goes to the
jack and the neighbors in proportion to their stiffness. The jack is then turned up to lift the beam at that point by
a given amount, which unloads the neighbors further.

E of the clay: undrained (the lift is made in minutes) = EU_SU x Su, Su from the soil case (q_allow = 5.14 Su / 3).
Lengths in inches, forces in lb; downward positive."""
import math
import numpy as np

from . import house, kit, soil as sl, geotech as gt, step as st
from .data import WOOD

EU_SU = 300.0          # undrained Young's modulus over Su [EU-SU]: the stiff end of 100 to 300 for clays with PI over 50; f22 also runs 150 and 600
NU_U = 0.45            # undrained Poisson's ratio used with it (0.5 is the limit)


def pad_spring(q_psf, area_in2, eu_su=EU_SU):
    """lb/in, a rigid pad of the given area on clay whose allowable pressure is q_psf (undrained)."""
    Su = q_psf * gt.FS_BEARING / gt.NC_SURFACE / 144.0
    r = math.sqrt(area_in2 / math.pi)
    return 2 * eu_su * Su * r / (1 - NU_U**2)


def beam(size, s_ft, w_plf, n_spans, nel=8):
    """Stiffness and load vectors of the beam (2 dof a node: down, rotation) and the dof of each support."""
    b, d = house.DRESSED[size]
    E = WOOD["SP No.2 6x6" if size == "6x6" else "SP No.2 2x6/4x6"]["E"]
    K, _, f = st._beam(n_spans, s_ft * 12.0, E * b * d**3 / 12, w_plf / 12.0, nel)
    sup = [2 * nel * i for i in range(n_spans + 1)]
    return K, f, sup


def solve(K, f, springs):
    """Displacements with springs {dof: k} added."""
    Kt = K.copy()
    for d, k in springs.items():
        Kt[d, d] += k
    return np.linalg.solve(Kt, f)


def replace_pier(size="4x6", s_ft=8.0, w_plf=380.0, n_spans=6, at=3, k_pier=None, k_jack=None, lift_in=0.25):
    """Take out pier `at` (an interior one) and put a jack in its place, then turn the jack up by lift_in.
    k_pier: lb/in of every pier on its pad; k_jack: lb/in of the jack on its pad. Returns reactions before, with the jack
    holding, and after the lift."""
    K, f, sup = beam(size, s_ft, w_plf, n_spans)
    sp = {d: k_pier for d in sup}
    u0 = solve(K, f, sp)
    R0 = {d: k_pier * u0[d] for d in sup}
    sp1 = dict(sp); sp1[sup[at]] = k_jack                       # the jack set tight at the beam's level: it starts at no load
    dR = np.zeros_like(f); dR[sup[at]] = R0[sup[at]]            # the pier's load let go onto the beam at that point
    du = solve(K, dR, sp1)
    R1 = {d: (R0[d] + k_pier * du[d]) if d != sup[at] else k_jack * du[d] for d in sup}
    # lift: the jack pushes the beam up by lift_in relative to where it stands; with the jack's spring in series, a
    # prescribed beam movement up of lift_in at the jack: solve with that dof held
    free = [i for i in range(len(f)) if i != sup[at]]
    Kt = K.copy()
    for d, k in sp.items():
        if d != sup[at]:
            Kt[d, d] += k
    ub = np.zeros_like(f); ub[sup[at]] = -lift_in
    rhs = -Kt[np.ix_(free, [sup[at]])].ravel() * ub[sup[at]]
    ub[free] = np.linalg.solve(Kt[np.ix_(free, free)], rhs)
    R2 = {d: R1[d] + (k_pier * ub[d] if d != sup[at] else 0.0) for d in sup}
    R2[sup[at]] = R1[sup[at]] - float((Kt[sup[at], :] @ ub))      # the extra load the jack pushes with (the force that holds the beam up by lift_in)
    jack_ground_settle = R2[sup[at]] / k_jack if k_jack else 0.0
    return dict(before=[R0[d] for d in sup], holding=[R1[d] for d in sup], lifted=[R2[d] for d in sup], k_pier=k_pier, k_jack=k_jack,
                settle_neighbors_in=float(du[sup[at - 1]]), jack_total_travel_in=lift_in + R2[sup[at]] / k_jack if k_jack else lift_in)
