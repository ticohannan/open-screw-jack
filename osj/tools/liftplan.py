# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Lift-sequence planner: from a level survey of the piers under one beam line to a turn-by-turn plan for the jacks
(docs/tools/lift_plan.md).

The beam is taken as free of stress in the shape it has settled into (old timber has crept to it). Every pier gets a
jack; each pass turns some jacks up. A pass moves a jack at most `step_in`; within one session no jack may get ahead of
a neighbor by more than `beta` x the pier spacing (the angular distortion the finishes above tolerate); when no jack can
move without breaking that, the session ends and the next starts from the new shape after a rest. The beam's stresses
from the moves are counted from the start of each session (the timber relaxes into its new shape during the rest); the
page also shows them with no relaxation. Each pass is checked
on a continuous beam (osj.step._beam) with the jacks' moves imposed: the load on each jack (the beam's share of the line
load plus what the imposed moves add) against the jack's limit, and the beam's bending stress (dead load on the
continuous beam plus the moves) against the allowable. Never lowers a pier: the target is the highest survey point
unless one is given. Inches, lb; up positive in the survey and the plan."""
import math
from dataclasses import dataclass, field

import numpy as np

from osj import house, step as st, designs as dz
from osj.data import WOOD

CD_LIFT = 1.25       # load duration factor for a lift that lasts days (seven days, construction load) [NDS-CD]
BEAM_GROWTH = 1.10   # a pass may raise the beam's largest bending stress to 1.10 x its value before the lift, where that is above the allowable
BETAS = (1 / 500, 1 / 750, 1 / 1000, 1 / 1500, 1 / 2000, 1 / 3000)   # tried in turn by best_plan until every pass passes
BETA = 1 / 500       # angular distortion (difference of two piers' moves over their spacing) a session may add; limit for buildings where cracking is not acceptable (recalled*)
STEP_IN = 0.25       # in, the most a jack moves in one pass (two turns of a 1"-8 screw)


@dataclass
class Survey:
    elev_in: list                 # readings at the piers, in, higher = higher
    spacing_ft: float = 8.0
    beam: str = "4x6"
    w_plf: float = 380.0          # line load on the beam while lifting
    jack: str = "X1"
    limit_lb: float = 4560.0      # the most any jack may carry in a pass
    target_in: float = None       # elevation to lift to; default the highest reading
    beta: float = BETA
    step_in: float = STEP_IN
    name: str = "example"


def _model(sv, nel=8):
    n = len(sv.elev_in) - 1
    b, d = house.DRESSED[sv.beam]
    E = WOOD["SP No.2 6x6" if sv.beam == "6x6" else "SP No.2 2x6/4x6"]["E"]
    EI = E * b * d**3 / 12
    K, _, f = st._beam(n, sv.spacing_ft * 12.0, EI, sv.w_plf / 12.0, nel)
    sup = [2 * nel * i for i in range(n + 1)]
    return K, f, sup, EI, b * d**2 / 6, nel


def beam_state(sv, moves_in, model=None):
    """Jack loads (lb, up) and the beam's largest bending stress (psi) with the supports moved up by moves_in (cumulative,
    from the settled shape) under the line load. Supports are the jacks, held at those positions."""
    K, f, sup, EI, S, nel = model or _model(sv)
    u = np.zeros_like(f)
    for d, m in zip(sup, moves_in):
        u[d] = -m                                   # down positive in the beam model
    free = [i for i in range(len(f)) if i not in set(sup)]
    u[free] = np.linalg.solve(K[np.ix_(free, free)], f[free] - K[np.ix_(free, sup)] @ u[sup])
    R = K @ u - f                                   # force the supports put on the beam (down positive) -> loads on the jacks = -R
    loads = [-R[d] for d in sup]
    le = sv.spacing_ft * 12.0 / nel
    M = []                                          # end moments of every element from its own stiffness and load
    w = sv.w_plf / 12.0
    for e in range(len(sup[:-1]) * nel):
        ix = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        ke = EI / le**3 * np.array([[12, 6 * le, -12, 6 * le], [6 * le, 4 * le**2, -6 * le, 2 * le**2], [-12, -6 * le, 12, -6 * le], [6 * le, 2 * le**2, -6 * le, 4 * le**2]])
        fe = w * le * np.array([0.5, le / 12, 0.5, -le / 12])
        q = ke @ u[ix] - fe
        M += [abs(q[1]), abs(q[3])]
    return loads, max(M) / S


def plan(sv):
    """Passes until every pier is at the target. Returns (rows, sessions): one row per pass with each jack's move (in and
    turns), its load, the beam stress and the session number."""
    z0 = np.array(sv.elev_in, float)
    tgt = max(z0) if sv.target_in is None else sv.target_in
    need = np.maximum(tgt - z0, 0.0)
    done = np.zeros_like(need)
    s_in = sv.spacing_ft * 12.0
    j = dz.BY_KEY[sv.jack]; per_turn = 1.0 / j.screw.tpi
    model = _model(sv)
    allow = house.beam_bending(sv.beam, sv.spacing_ft, sv.w_plf, CD=CD_LIFT)[1]
    start_psi = beam_state(sv, [0.0] * len(need), model)[1]
    beam_limit = max(allow, BEAM_GROWTH * start_psi)                         # a beam already over its allowable may not be made much worse
    rows, session, sess_start, k = [], 1, done.copy(), 0
    while (need - done).max() > 1e-6 and k < 10000:
        k += 1
        mv = np.zeros_like(need)
        # move the jacks with the most left first, each limited by the step, what it has left, and how far ahead of its neighbors it may get this session
        for i in np.argsort(-(need - done)):
            rem = need[i] - done[i]
            if rem <= 1e-9:
                continue
            ahead = []
            for n_ in (i - 1, i + 1):
                if 0 <= n_ < len(need):
                    own = done[i] + mv[i] - sess_start[i]; nb = done[n_] + mv[n_] - sess_start[n_]
                    ahead.append(nb + sv.beta * s_in - own)
            m = min(sv.step_in, rem, min(ahead) if ahead else sv.step_in)
            if m < rem - 1e-9:
                m = math.floor(m / per_turn * 4 + 1e-9) / 4 * per_turn      # quarter turns, except the last move of a jack, which takes what is left
            if m > 1e-9:
                mv[i] = m
        if mv.max() <= 1e-9:                                                  # nobody can move: end the session, rest, start again from here
            session += 1; sess_start = done.copy()
            continue
        done = done + mv
        loads, sb = beam_state(sv, done - sess_start, model)                 # the beam relaxes to its new shape during the rest between sessions (old timber creeps)
        cum = beam_state(sv, done, model)[1]                                  # the same with no relaxation at all, for the page
        rows.append(dict(pass_no=len(rows) + 1, session=session, moves_in=mv.tolist(), turns=(mv / per_turn).tolist(), lifted_in=done.tolist(),
                         loads_lb=loads, max_load_lb=max(loads), beam_psi=sb, beam_psi_no_relax=cum, beam_limit_psi=beam_limit, start_psi=start_psi, beam_allow_psi=allow,
                         ok=max(loads) <= sv.limit_lb and sb <= beam_limit))
    return rows, session


def best_plan(sv):
    """The largest distortion a session may add, from BETAS, for which every pass keeps the jacks and the beam within
    their limits. Returns (beta, rows, sessions); beta None when none does (the rows are then those of the smallest)."""
    from dataclasses import replace
    for b in BETAS:
        rows, ns = plan(replace(sv, beta=b))
        if all(r["ok"] for r in rows):
            return b, rows, ns
    return None, rows, ns
