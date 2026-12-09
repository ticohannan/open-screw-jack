# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Timber shores: a single 4x4 post and two 4x4 posts lapped and clamped, as a plane frame with second-order
(P-delta) forces. Units: in, lb, psi."""
import math
import numpy as np
from osj.data import WOOD, CM_WET
from osj import checks as ck

POST = dict(b=3.5, d=3.5, grade="SP No.2 2x4/4x4", Fb=1100.0)
SLIP_PTS = ((2000.0, 0.005), (9000.0, 0.319))      # lb on the clamp pair, in of slip: published test of a lapped clamp shore [ELLIS-CLAMP]
CLAMP_SIDE_K = 1.0e5                               # lb/in, a clamp across the posts (bolt and wood bearing)*
BOW = 1 / 240.0                                    # optional initial bow; off in the rating, where Cp already covers crookedness


def slip(P):
    """Slip of the clamp pair (in) under a load P passing from one post to the other: a power law through SLIP_PTS."""
    (P1, s1), (P2, s2) = SLIP_PTS
    b = math.log(s2 / s1) / math.log(P2 / P1)
    return s1 * (max(P, 0.0) / P1) ** b


def slip_load(s):
    """Load at which the clamp pair has slipped s (in)."""
    (P1, s1), (P2, s2) = SLIP_PTS
    b = math.log(s2 / s1) / math.log(P2 / P1)
    return P1 * (s / s1) ** (1 / b)


def _post_limits(H, wet=True):
    g = WOOD[POST["grade"]]; b, d = POST["b"], POST["d"]
    cmf, cme = (CM_WET["Fc"] if wet else 1.0), (CM_WET["E"] if wet else 1.0)
    Pa, Cp, sl = ck.nds_column(b, d, H, g["Fc"], g["Emin"], CM_fc=cmf, CM_E=cme)
    return Pa / (b * d), POST["Fb"], g["Emin"] * cme


def shore(H, lap=None, with_slip=True, wet=True, nseg=24, bow_sign=1.0, bow=0.0):
    """Allowable load of a shore H in tall, held sideways at both ends: one post (lap None) or two posts lapped by
    `lap` in and joined by two clamps 3 in from the ends of the lap. Second-order frame (OpenSeesPy), Emin, no initial bow by
    default (`bow` as a fraction of H, e.g. BOW, in the direction `bow_sign`): the interaction below is that of NDS 3.9.2 with Fc* = Fc Cp,
    where Cp already covers crookedness, and the P-delta moments come from the frame instead of the 1/(1 - fc/FcE) factor; allowable where (fc/Fc*)^2 + fb/Fb reaches 1.0 for either post (Fc* for the whole height).
    Returns dict(allowable, clamp_side_force at the allowable, slip at the allowable)."""
    import openseespy.opensees as ops
    Fc_, Fb, E = _post_limits(H, wet)
    A, I, S = POST["b"] * POST["d"], POST["b"] * POST["d"]**3 / 12, POST["b"] * POST["d"]**2 / 6

    def run(P):
        ops.wipe(); ops.model("basic", "-ndm", 2, "-ndf", 3)
        ops.geomTransf("PDelta", 1)
        posts = [(0.0, 0.0, H)] if lap is None else [(0.0, 0.0, (H + lap) / 2), (POST["d"], (H - lap) / 2, H)]
        tags, ys = [], []
        nid = 0; eid = 0
        for pi, (x0, y0, y1) in enumerate(posts):
            n = max(nseg, int((y1 - y0) / 3))
            yy = np.linspace(y0, y1, n + 1); tg = []
            for y in yy:
                nid += 1; bw = bow_sign * bow * H * math.sin(math.pi * y / H)
                ops.node(nid, x0 + bw, float(y)); tg.append(nid)
            for a, b_ in zip(tg[:-1], tg[1:]):
                eid += 1; ops.element("elasticBeamColumn", eid, a, b_, A, E, I, 1)
            tags.append(tg); ys.append(yy)
        ops.fix(tags[0][0], 1, 1, 0)                          # foot: pinned
        ops.fix(tags[-1][-1], 1, 0, 0)                        # head: held sideways
        clamps = []
        if lap is not None:
            yl0, yl1 = (H - lap) / 2, (H + lap) / 2
            Ps = np.linspace(1.0, 12000.0, 40); ss = [slip(p) for p in Ps]
            if with_slip:
                ops.uniaxialMaterial("ElasticMultiLinear", 2, 0.0, "-strain", *([-s for s in ss[::-1]] + [0.0] + ss),
                                     "-stress", *([-p / 2 for p in Ps[::-1]] + [0.0] + [p / 2 for p in Ps]))
            else:
                ops.uniaxialMaterial("Elastic", 2, 1.0e8)
            ops.uniaxialMaterial("Elastic", 3, CLAMP_SIDE_K)
            for yc in (yl0 + 3.0, yl1 - 3.0):
                i0 = int(np.argmin(abs(ys[0] - yc))); i1 = int(np.argmin(abs(ys[1] - yc)))
                eid += 1; ops.element("twoNodeLink", eid, tags[0][i0], tags[1][i1], "-mat", 3, 2, "-dir", 1, 2)
                clamps.append(eid)
        ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1); ops.load(tags[-1][-1], 0.0, -P, 0.0)
        ops.system("BandGeneral"); ops.numberer("RCM"); ops.constraints("Plain")
        ops.test("NormDispIncr", 1e-9, 50); ops.algorithm("Newton"); ops.integrator("LoadControl", 0.05); ops.analysis("Static")
        if ops.analyze(20) != 0:
            return None
        worst = 0.0
        for e in range(1, eid + 1 - len(clamps)):
            f = ops.eleResponse(e, "localForce")
            N, M = abs(f[0]), max(abs(f[2]), abs(f[5]))
            worst = max(worst, (N / A / Fc_)**2 + (M / S) / Fb)
        side = max((abs(ops.eleResponse(c, "basicForce")[0]) for c in clamps), default=0.0)
        sl = max((abs(ops.eleResponse(c, "basicDeformation")[1]) for c in clamps), default=0.0)
        return worst, side, sl

    lo, hi = 0.0, 20000.0
    for _ in range(30):
        mid = 0.5 * (lo + hi); r = run(mid)
        lo, hi = (mid, hi) if (r is not None and r[0] <= 1.0) else (lo, mid)
    r = run(lo) or (float("nan"),) * 3
    return dict(allowable=lo, clamp_side_force=r[1], slip=r[2])


# ---- the shore as built (docs/tools/shores.md): the maker's way of fixing the clamps [ELLIS-CAT]
CLAMP_TOP_IN = 2.0          # top clamp below the top of the lower post
CLAMP_SPACING_IN = 12.0     # second clamp below the first, center to center
CLAMP_END_IN = 3.0          # the model's clamps sit this far from each end of the lap
MAKER_LAP_IN = CLAMP_SPACING_IN + 2 * CLAMP_END_IN      # the lap that puts the model's clamps 12 in apart
CLAMP_PRICE = (14.32, "OCM-CLAMP")                      # $ each, 4x4 shore clamp, online
BUILDS = {  # shore height ft -> (lower post ft, upper post ft): the lower lengths of the maker's table, the upper to reach with 18 in of lap to spare
    6: (4, 4), 8: (6, 4), 10: (8, 4)}
