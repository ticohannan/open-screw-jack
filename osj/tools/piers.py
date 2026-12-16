# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Permanent piers under a pier-and-beam house: dry-stacked concrete block on a concrete pad sized for the soil, a
solid cap, and a shim stack (docs/tools/piers.md).

The block pier's limits are those of the federal installation standard for manufactured homes [HUD-3285], used here
as a public rule for dry-stacked 8 x 8 x 16 block; a site-built house's permanent foundation is its building
department's and engineer's call. Pad area from the soil cases of `osj/soil.py`; pad thickness as plain concrete in
bending under the block. Inches, lb."""
import math

from osj import soil as sl

BLOCK = (7.625, 7.625, 15.625)     # in, actual size of a nominal 8 x 8 x 16 block (width, height, length)
CAP_T = 3.625                      # in, a nominal 4 x 8 x 16 solid block as the cap
SINGLE_LB = 8000.0                 # lb, single stack of 8 x 16 block [HUD-3285] (table notes of 3285.310 and 3285.312)
DOUBLE_LB = 16000.0                # lb, double interlocked stack 16 x 16 [HUD-3285]
SINGLE_MAX_H = 36.0                # in, a single stack must be less than this high [HUD-3285] 3285.306(a)
DOUBLE_MAX_H = 67.0                # in, double interlocked stack up to this [HUD-3285] 3285.306(b)
SHIM_MAX = 1.0                     # in, the most a pair of shims may take up [HUD-3285] 3285.304
SHIM_NOM = (4.0, 6.0, 1.0)         # in, nominal shim, used in pairs [HUD-3285] 3285.304
FILL_MAX = 2.0                     # in nominal, hardwood plate filling what is left (or 2 in / 4 in solid block) [HUD-3285] 3285.304
FC = 2500.0                        # psi, concrete strength taken for a site-cast pad (bagged mix is sold stronger)
PHI_PLAIN = 0.60                   # plain concrete strength reduction [ACI318-PLAIN]
LOAD_FACTOR = 1.6                  # on the whole pier load, as if all of it were live load (conservative) [ACI318-PLAIN]
CAST_LOSS = 2.0                    # in, taken off the thickness of plain concrete cast against soil before its strength is counted [ACI318-PLAIN]
CURE_DAYS = 7                      # days before loading: bagged mix reaches the 2,500 psi taken here at 7 days [QUIKRETE-1101]
BAG_CUFT = 0.60                    # cu ft of concrete from an 80 lb bag of mix [QUIKRETE-1101]
PAD_SIDES = (16.0, 20.0, 24.0, 30.0, 36.0, 42.0)   # in, square pads tried
PAD_T = (6.0, 8.0, 10.0, 12.0)     # in, pad thicknesses tried


def pad_thickness(P, side):
    """in, the least thickness of a square plain-concrete pad of that side under a single block (its 7-5/8 in width
    sets the longer overhang): the strip beyond the block bends as a cantilever under the soil's reaction, and the
    concrete's tension is kept to phi x 5 sqrt(f'c) under the factored load, on a thickness CAST_LOSS less than the pad's
    (cast against soil) [ACI318-PLAIN]. Returns the pad's whole thickness."""
    c = (side - BLOCK[0]) / 2.0
    q = LOAD_FACTOR * P / side**2
    fr = PHI_PLAIN * 5.0 * math.sqrt(FC)
    return c * math.sqrt(3.0 * q / fr) + CAST_LOSS


def pad_for(P, q_psf):
    """Smallest square pad (side, thickness from PAD_T) that keeps the soil at q_psf and the concrete within its limit; None if none of PAD_SIDES does."""
    for s in PAD_SIDES:
        if q_psf * s * s / 144.0 >= P:
            t = next((t for t in PAD_T if t >= pad_thickness(P, s)), None)
            if t is not None:
                return dict(side=s, t=t, t_need=pad_thickness(P, s), soil_psf=P / (s * s / 144.0), bags=math.ceil(s * s * t / 1728.0 / BAG_CUFT))
    return None


FILL_PIECES = (("4 in solid block", CAP_T, 2), ("2 in solid cap block", 1.625, 1), ("2x hardwood or treated plate", 1.5, 1), ("1x hardwood or treated plate", 0.75, 1))


def fill(gap):
    """What goes between the cap and the beam: solid blocks and at most one each of the plates [HUD-3285] 3285.304 allows
    (none thicker than 2 in nominal), then a pair of shims taking up no more than SHIM_MAX. Returns ([(piece, count)], shim
    height) with the fewest pieces, or None."""
    import itertools
    best = None
    for counts in itertools.product(*[range(n + 1) for _, _, n in FILL_PIECES]):
        r = gap - sum(c * t for c, (_, t, _) in zip(counts, FILL_PIECES))
        if -1e-9 <= r <= SHIM_MAX + 1e-9 and (best is None or sum(counts) < sum(best[0])):
            best = (counts, max(r, 0.0))
    if best is None:
        return None
    return [(nm, c) for c, (nm, _, _) in zip(best[0], FILL_PIECES) if c], best[1]


def pier(height_in, P):
    """Blocks for a pier of the given height from the pad's top to the beam's underside: stack type, courses, cap, the
    gap left for shims and fill, and its limit."""
    stack = "single" if height_in < SINGLE_MAX_H else ("double" if height_in <= DOUBLE_MAX_H else None)
    if stack is None:
        return dict(stack=None, ok=False, why=f"over {DOUBLE_MAX_H:g} in: needs a designed pier")
    courses = int((height_in - CAP_T) // BLOCK[1])
    gap = height_in - CAP_T - courses * BLOCK[1]
    limit = SINGLE_LB if stack == "single" else DOUBLE_LB
    return dict(stack=stack, courses=courses, blocks=courses * (1 if stack == "single" else 2), caps=1 if stack == "single" else 2, gap=gap, fill=fill(gap),
                limit=limit, ok=P <= limit, share=P / limit)
