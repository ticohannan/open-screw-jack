# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Timber shores: a single 4x4 post and two 4x4 posts lapped and clamped, as a plane frame with second-order
(P-delta) forces. Units: in, lb, psi."""
import math
import numpy as np
from osj.data import WOOD, CM_WET, E_STEEL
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


# ---- shop-built joints that put the two posts in line (docs/tools/shores.md, "Shop-built joints") -------------------
HOLE_SLACK = 1 / 16.0           # in, bolt hole over the bolt: the ordinary drilled hole
TIGHT_SLACK = 1 / 64.0          # in, a hole drilled at bolt size through the steel as a jig, the bolt driven in
BOLT_PRICE = {5.0: (2.89, "HD-BOLT58"), 8.0: (4.90, "HD-BOLT58")}       # $ each, 5/8 in hex bolt by length in inches
NUT_WASHERS = (1.50, "estimate")                                          # $ a bolt: one 5/8 in nut and two flat washers
WELD_PSI = 0.3 * 70000.0        # allowable on a fillet's throat, E70 electrode [AISC360]*
FY_PLATE = 36000.0              # psi, A36 flat bar
JOINTS = {
    "scab": dict(name="wood scabs", kind="scab", D=0.625, bolts=4, pitch=3.0, side_t=1.5, bolt_len=8.0, weld=False,
                 what="two 2x4 scabs, one each side, four 5/8 in bolts through each post"),
    "saddle": dict(name="welded saddle", kind="saddle", D=0.625, bolts=3, pitch=3.0, side_t=0.25, strap_w=3.0, seat_t=0.375, bolt_len=5.0, weld=True,
                   what="two 1/4 x 3 in straps with a 3/8 in seat plate welded between them, three 5/8 in bolts through the lower post"),
    "saddle4": dict(name="welded saddle, four bolts", kind="saddle", D=0.625, bolts=4, pitch=4.0, side_t=0.25, strap_w=3.0, seat_t=0.5, bolt_len=5.0, weld=True,
                    what="two 1/4 x 3 in straps with a 1/2 in seat plate welded between them, four 5/8 in bolts at 4 in through the lower post"),
}
END_D, PITCH_D, EDGE_D = 7.0, 4.0, 1.5      # bolt distances in diameters: from the post's end, between bolts in a row, from the edge [CALTRANS-D12]
STRAP_FOOT = 2.0                # in, the lowest bolt above the foot of the saddle's straps
KEEP_UP = 4.0                   # in, the saddle's straps above the seat, to hold the upper post (one keeper bolt, not counted)


def joint_parts(key):
    """Sizes and checks of one joint: bolt group, lengths, bolt value, seat and weld, cost. Returns a dict."""
    from . import fasteners as fa
    from .. import cost
    j = dict(JOINTS[key]); D, n, p = j["D"], j["bolts"], j["pitch"]
    end = math.ceil(END_D * D * 8) / 8; grp = (n - 1) * p
    steel = j["kind"] == "saddle"
    Z, mode = fa.bolt_Z(D, j["side_t"], POST["d"], steel_side=steel, double=True)
    EAm = WOOD[POST["grade"]]["E"] * CM_WET["E"] * POST["b"] * POST["d"]
    EAs = (E_STEEL * 2 * j["side_t"] * j["strap_w"]) if steel else (WOOD[POST["grade"]]["E"] * CM_WET["E"] * 2 * j["side_t"] * POST["d"])
    Cg = fa.group_action(n, p, D, EAm, EAs, steel)
    j.update(end_in=end, group_in=grp, Z_ref=Z, Z_mode=mode, Z_wet=Z * fa.CM_DOWEL, Cg=Cg, bolts_lb=n * Z * fa.CM_DOWEL * Cg,
             pitch_ok=p >= PITCH_D * D, edge_ok=POST["b"] / 2 >= EDGE_D * D, groups=1 if steel else 2,
             k_rot=2 * fa.slip_modulus(D, steel) * sum(((i - (n - 1) / 2) * p)**2 for i in range(n)) / (1 if steel else 2))
    if steel:
        t = j["seat_t"]; w = j["strap_w"]
        j["strap_len"] = math.ceil(end + grp + STRAP_FOOT + t + KEEP_UP)
        j["seat_lb"] = FY_PLATE * (w * t**2 / 6) * 8 / POST["d"]                 # the seat as a plate spanning between the straps, first yield
        j["weld_leg"] = 0.1875; j["weld_in"] = 4 * w                             # a fillet along both faces of each end of the seat
        j["weld_lb"] = 0.707 * j["weld_leg"] * WELD_PSI * j["weld_in"]
        lb = 0.2836 * (2 * j["side_t"] * w * j["strap_len"] + t * w * POST["d"])
        j["steel_lb"] = lb; j["steel_usd"] = lb * cost.RETAIL_LB; nb = n + 1    # one keeper bolt through the upper post
        j["limit_lb"] = min(j["bolts_lb"], j["seat_lb"], j["weld_lb"])
    else:
        j["scab_len"] = math.ceil(2 * (end + grp + end) + 1.0)                  # both posts' groups and a 1 in gap between the posts' ends
        j["lumber_usd"] = cost.LUMBER["2x4"][0][1] * math.ceil(2 * j["scab_len"] / 96); nb = 2 * n
        j["limit_lb"] = j["bolts_lb"]
    j["n_bolts"] = nb; j["bolts_usd"] = nb * (BOLT_PRICE[j["bolt_len"]][0] + NUT_WASHERS[0])
    j["cost_usd"] = j["bolts_usd"] + j.get("steel_usd", 0.0) + j.get("lumber_usd", 0.0)
    return j


def saddle_layout(key):
    """Heights above the foot of the straps (in) of everything on a welded saddle: bolt holes, the seat, the keeper hole, the strap's top."""
    j = joint_parts(key); n, p = j["bolts"], j["pitch"]
    holes = [STRAP_FOOT + i * p for i in range(n)]
    seat0 = STRAP_FOOT + j["group_in"] + j["end_in"]                        # the seat's underside = the lower post's top
    return dict(holes=holes, seat_under=seat0, seat_top=seat0 + j["seat_t"], keeper=seat0 + j["seat_t"] + 2.0, strap_len=j["strap_len"], strap_w=j["strap_w"], strap_t=j["side_t"],
                seat_t=j["seat_t"], D=j["D"], weld_leg=j["weld_leg"], n_bolts=j["n_bolts"], bolt_len=j["bolt_len"], name=j["name"])


def saddle_steps(key):
    """Build steps of one welded saddle; the page and the fabrication sheet both print these."""
    from ..drawings import frac
    a = saddle_layout(key); f = lambda x: frac(round(x * 16) / 16)
    return [f"Cut the two straps ({f(a['strap_t'])} x {a['strap_w']:g} x {a['strap_len']:g} in) and the seat plate ({f(a['seat_t'])} x {a['strap_w']:g} x 3-1/2 in). Clamp the straps together and drill them as a pair on the center line: "
            f"{len(a['holes'])} holes of 5/8 in at " + ", ".join(f(h) for h in a["holes"]) + f" in from the foot of the strap, and one more at {f(a['keeper'])} in for the keeper bolt.",
            f"Stand the straps 3-1/2 in apart on a 4x4 cutoff. Tack the seat plate between them, its underside {f(a['seat_under'])} in above the foot of the straps, square to both. "
            f"Weld a {f(a['weld_leg'])} in fillet along both faces of each end of the seat.",
            "Slide the saddle over the top of the lower post until the seat sits on the post's end. Drill the post through the straps' holes with a 5/8 in bit, from both sides to the middle, and drive the bolts. "
            "Washers under head and nut; tighten until the washers bite, no more.",
            "Check: the saddle does not rock on the post by hand, and the upper post drops between the straps onto the seat."]


# ---- the wood and steel around the bolts of a shop-built joint ----
END_COMP_D = 4.0                # bolt diameters from the end of a member the bolt bears away from (a member in compression), for the full bolt value [WH-BOLT-END]
FU_PLATE = 58000.0              # psi, A36


def joint_local(key, P, wet=True):
    """Checks around the bolt rows of joint `key` at an axial load P (lb): which way each bolt bears, the distances against
    their minimums, the post's net section at a bolt, the scabs between the two bolt groups as short columns, and the
    straps' holes in bearing. The posts and the side pieces are all in compression and every bolt bears away from the
    nearest end, so no plug of wood can be pushed out of an end (row tear-out is a tension-joint failure)."""
    j = joint_parts(key); D = j["D"]; g = WOOD[POST["grade"]]; b, d = POST["b"], POST["d"]
    cmf = CM_WET["Fc"] if wet else 1.0; cme = CM_WET["E"] if wet else 1.0
    hole = D + HOLE_SLACK
    out = dict(joint=key, load_lb=P, bears="away from the member's end in every piece",
               end_in=j["end_in"], end_min_in=END_COMP_D * D, pitch_in=j["pitch"], pitch_min_in=PITCH_D * D, edge_in=b / 2, edge_min_in=EDGE_D * D,
               post_net_psi=P / ((b - hole) * d), post_allow_psi=g["Fc"] * cmf)
    if j["kind"] == "scab":
        t = j["side_t"]; free = 1.0 + 2 * j["end_in"]                       # between the two groups' nearest bolts: the gap and both end distances
        Pa, Cp, sl = ck.nds_column(d, t, free, g["Fc"], g["Emin"], CM_fc=cmf, CM_E=cme)       # one 2x4 scab, buckling its thin way, held by the bolts at each end
        out.update(side="two 2x4 scabs", side_net_psi=P / (2 * (d - hole) * t), side_allow_psi=g["Fc"] * cmf, side_free_in=free, side_slender=sl, side_column_lb=2 * Pa)
    else:
        t = j["side_t"]; w = j["strap_w"]; n = j["bolts"]
        out.update(side="two steel straps", side_net_psi=P / (2 * (w - hole) * t), side_allow_psi=0.6 * FY_PLATE,
                   hole_bearing_lb=n * 2 * 1.2 * D * t * FU_PLATE, side_free_in=float("nan"), side_slender=float("nan"), side_column_lb=float("nan"))
    return out


def inline(H, key, slack=HOLE_SLACK, wet=True, at=None, nseg=40):
    """Two 4x4s in line, H tall, joined at height `at` (mid-height if not given, the worst place) by joint `key`.
    The bolt holes' slack is taken up as a kink at the joint (slack over the bolt group's length, once for a saddle,
    twice for a splice) and the bolts' slip is a rotational spring there. Second-order frame, the same interaction
    check as `shore`. Returns dict(column (the kinked column's allowable), bolts, allowable, kink_deg, governs)."""
    import openseespy.opensees as ops
    j = joint_parts(key); a = at or H / 2
    theta = j["groups"] * slack / j["group_in"]; e0 = theta * a * (H - a) / H
    Fc_, Fb, E = _post_limits(H, wet); b = d = POST["d"]; A = b * d; I = b * d**3 / 12; S = b * d**2 / 6
    def run(P):
        ops.wipe(); ops.model("basic", "-ndm", 2, "-ndf", 3); ops.geomTransf("PDelta", 1)
        n1 = max(4, int(nseg * a / H)); n2 = max(4, nseg - n1); nid = 0; lo = []; up = []
        for y in np.linspace(0, a, n1 + 1):
            nid += 1; ops.node(nid, e0 * y / a, float(y)); lo.append(nid)
        for y in np.linspace(a, H, n2 + 1):
            nid += 1; ops.node(nid, e0 * (H - y) / (H - a), float(y)); up.append(nid)
        eid = 0
        for tg in (lo, up):
            for p_, q_ in zip(tg[:-1], tg[1:]):
                eid += 1; ops.element("elasticBeamColumn", eid, p_, q_, A, E, I, 1)
        nb = eid
        ops.uniaxialMaterial("Elastic", 1, 1e9); ops.uniaxialMaterial("Elastic", 2, j["k_rot"])
        ops.element("zeroLength", eid + 1, lo[-1], up[0], "-mat", 1, 1, 2, "-dir", 1, 2, 3)
        ops.fix(lo[0], 1, 1, 0); ops.fix(up[-1], 1, 0, 0)
        ops.timeSeries("Linear", 1); ops.pattern("Plain", 1, 1); ops.load(up[-1], 0.0, -P, 0.0)
        ops.system("BandGeneral"); ops.numberer("RCM"); ops.constraints("Plain")
        ops.test("NormDispIncr", 1e-9, 50); ops.algorithm("Newton"); ops.integrator("LoadControl", 0.05); ops.analysis("Static")
        if ops.analyze(20) != 0:
            return None
        w = 0.0
        for e in range(1, nb + 1):
            f = ops.eleResponse(e, "localForce"); N = abs(f[0]); M = max(abs(f[2]), abs(f[5])); w = max(w, (N / A / Fc_)**2 + (M / S) / Fb)
        return w
    lo_, hi = 0.0, 20000.0
    for _ in range(30):
        mid = (lo_ + hi) / 2; r = run(mid); lo_, hi = (mid, hi) if (r is not None and r <= 1) else (lo_, mid)
    lims = {"the kinked column": lo_, "the bolts": j["bolts_lb"]}
    if j["kind"] == "saddle":
        lims["the seat plate"] = j["seat_lb"]; lims["the seat's welds"] = j["weld_lb"]
    g = min(lims, key=lims.get)
    return dict(column=lo_, bolts=j["bolts_lb"], allowable=lims[g], governs=g, kink_deg=math.degrees(theta), e0=e0)
