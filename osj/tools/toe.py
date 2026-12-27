# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Toe-jack carriage: a welded frame that lets a bought bottle jack lift from a toe near the ground.

Side view, x toward the beam, z up, origin on the ram's axis at the top of the base plate:

    mast (pipe welded to the base plate, behind the jack)  -  bottle jack  -  apron  -  toe under the beam

The carriage is a sleeve (the next pipe size) sliding on the mast, two arms (flat bar on edge) from the sleeve over
the ram to the apron (a flat bar hanging down in front of the jack), a seat plate under the arms that sits on the ram,
and the toe plate under the apron's foot. The ram pushes straight up on the seat; the toe's load is `e` in front of
the ram, and that moment goes into the mast as a pair of side forces through the sleeve, not into the ram.
Hand checks at first yield; calculated, not tested."""
import math, dataclasses, itertools
from osj import cost, designs as dz, kit, house, soil as sl
from osj.data import Pipe, STEEL, WOOD, CM_WET

FY = 36e3                      # psi, A36 flat bar and plate; A53-B pipe is 35 ksi, taken as its own value below
FY_PIPE = 35e3
# Welding with a small machine: about 70 A, stick (3/32 in rods) or flux-cored wire, several passes where a weld is large.
# No joint relies on the arc's penetration. Fillets are counted by their leg (as AISC does anyway). A joint through a plate
# is beveled from both faces and filled in passes, with no back-gouging, so it is a partial-joint-penetration groove:
# its effective throat is the bevel's depth less 1/8 in for a 45 deg bevel made by stick or flux-cored welding [AWS-PJP].
WELDER_AMPS = 70
PJP_LOSS = 0.125               # in, taken off the throat of a 45 deg bevel groove welded with stick in any position (flux-core: vertical and overhead) [AWS-PJP]


COVER = 0.25                   # in, the fillet laid over each filled bevel of a groove joint (toe to apron)


def pjp_throat(bevel, cover=0.0):
    """in, effective throat of one side of a 45 deg bevel groove of depth `bevel`, alone or with a reinforcing fillet of leg
    `cover` laid over it: the shortest distance from the joint's root to the weld's face, less PJP_LOSS [AWS-PJP]."""
    if cover <= 0:
        return max(bevel - PJP_LOSS, 0.0)
    d = (bevel + cover) / math.sqrt(2) if bevel <= cover else math.hypot(bevel, cover)
    return max(d - PJP_LOSS, 0.0)


def pjp_double_bevel(t, length, N, M, bevel=None, cover=0.0):
    """psi on the effective throats of a double-bevel partial-penetration groove joining a plate of thickness t over `length`,
    under a force N normal to the joint and a moment M about the joint's long axis: one throat at each face (pjp_throat),
    taken as a strip of that depth inside the face (no more than half the plate)."""
    bevel = t / 2 if bevel is None else bevel
    te = min(pjp_throat(bevel, cover), t / 2)
    A = 2 * te * length; S = length * (t**3 - max(t - 2 * te, 0.0) ** 3) / (6 * t)
    return N / A + M / S


WELD_PSI = 0.30 * 70e3         # allowable on the throat of an E70 fillet (AISC J2.4, 0.60 FEXX / 2.0)
GAP = 0.25                     # in, clear between the jack's base and the apron, and between the base and the sleeve
CLEAR = 0.125                  # in, the toe plate's underside above the base plate when the jack is down
SEAT_T = 0.375                 # in, seat plate under the arms
TOE_SCF = 1.25                 # solid model / strip formula for a toe plate out of a heel (results/tables/fea_tool_plates.csv, toe rows)
PAD_MU = 0.3                    # friction between base plate and pad in the solid model where the pad may part from the plate (inside the table's range)
MU_WOOD = dict(low=0.2, high=0.6)   # wood on metal, static: clean 0.2 to 0.6, wet 0.2 [FRIC-WOOD-METAL]; sliding is judged at the low end
STOP_SHARE = 0.3                # side force on the toe, as a share of the rating, that a swing stop is sized for
SLEEVE_MU_MODEL = 0.1           # friction between sleeve and mast in the solid contact model: low, so the sleeve's ends carry the moment and not friction
GROOVE_CASE = "groove pjp"      # label of the carriage runs with the toe-to-apron joint modeled as built (case f20, OSJ_F20_GROOVE=pjp); they are run with the sleeve held at its bands
RATED_CASES = {                 # solid cases that describe the build more truly than the first models; the rating is the lowest reading over these and the build as modeled
    "sleeve contact": "the sleeve bearing on the mast through contact",
    "pad contact": "the pad free to part from the base plate",
    "weld fillet": "the mast joined to the base plate only by its fillet weld",
    "weld fillet pad contact": "the mast joined only by its fillet weld, on a pad free to part from the base plate",
    "play real": "the mast at its own size, leaning in the sleeve as its play leaves it (2026-12-21)",
    GROOVE_CASE: "the toe-to-apron joint as its partial-penetration groove weld, read by the inch of its length (2026-12-21)",
}
DERATE_CASES = {                # the beam badly seated on the lip: not the rating, a lower figure printed beside it
    "toe tip": "beam on the outer third of the lip",
    "toe edge": "beam on one side third of the lip's width",
}
PAD_PATCH = 1.0                # in, side of the square the solid model's pad pressure is averaged over for the rating (the peak at a node is printed beside it)
PAD_PATCH_ROW = "pad under the plate, mean over 1 in square"
PAD_PEAK_ROW = "pad under the plate"
PAD_EDGE = 1.25                # allowance on the pad's pressure for the plate not being rigid; the solid model (case f20) gives more under the jack, and the page rates at the lower of the two
SLEEVE_END = 0.5               # in, the sleeve bears on the mast over about this length at each end
MU = dz.ROCKER_MU              # steel on steel, greased and dry [FRIC-STEEL]
STEEL_LB_IN3 = 0.2836
SLEEVE_OF = {"2": "2-1/2", "2-1/2": "3", "3": "3-1/2", "3-1/2": "4"}   # the last only for collars over a 3-1/2 in sleeve        # mast pipe -> sleeve pipe (Sch 40): the next size slides over it

# Bottle jacks used as examples. Heights and base sizes from the maker's manual [HF-BJ]; the ram is taken on the
# center of the base* (measure the jack in hand: on many it sits toward one side).
JACKS = {
    "HF4": dict(name="Pittsburgh 4 ton bottle jack, Harbor Freight item 56684", cap_lb=8000, hmin=7.25, hmax=14.0, base_x=3.625, base_y=4.0, lb=7.5,
                usd=29.99, status="listed", tag="HF-BJ4"),
    "HF12": dict(name="Pittsburgh 12 ton low-profile bottle jack, Harbor Freight item 56738", cap_lb=24000, hmin=7.625, hmax=15.0, base_x=5.0, base_y=5.0, lb=12.0,
                 usd=39.99, status="estimate", tag="HF-BJ12"),
}
STROKE_SHARE = 0.55            # share of (hmax - hmin) that is hydraulic stroke; the rest is the extension screw*


@dataclasses.dataclass(frozen=True)
class Carriage:
    key: str
    jack: str                   # key of JACKS
    mast: str = "2"             # mast pipe, NPS Sch 40
    sleeve_len: float = 8.0     # in
    arm: tuple = (0.375, 3.0)   # flat bar on edge: thickness, height
    front: tuple = (0.5, 4.0)   # flat bar of the apron, the toe and the seat: thickness, width
    lip: float = 2.0            # in, toe beyond the apron's front face
    base: tuple = (0.5, 6.0)    # base plate flat bar: thickness, width
    base_fwd: float = 3.0       # in, base plate beyond the toe's tip
    doubler: float = 0.0        # in, a plate welded on top of the base plate from its back end to the jack's front edge; the mast and the jack stand on it, the toe stays on the base plate
    collar: tuple = ()          # (length, wall) in: a ring around each end of the sleeve, cut from the next pipe size and welded on
    guides: str = ""            # "" or a key of GUIDE_MOUNTS: two angles on the base plate's sides, standing beside the apron's foot: they stop the carriage swinging about the round mast
    note: str = ""

    # ---- geometry ----
    @property
    def J(self): return JACKS[self.jack]
    @property
    def mast_pipe(self): return Pipe(self.mast)
    @property
    def sleeve_pipe(self): return Pipe(SLEEVE_OF[self.mast])
    @property
    def x_apron(self): return self.J["base_x"] / 2 + GAP                      # back face of the apron
    @property
    def x_toe(self): return self.x_apron + self.front[0] + self.lip / 2       # where the load is taken on the toe
    @property
    def e(self): return self.x_toe                                            # toe load to ram axis
    @property
    def x_mast(self): return -(self.J["base_x"] / 2 + GAP + self.sleeve_pipe.OD / 2)
    @property
    def arm_len(self): return self.x_apron - self.x_mast + self.sleeve_pipe.OD / 2
    @property
    def z_seat(self): return self.doubler + self.J["hmin"]                    # underside of the seat plate above the base plate's top, jack down

    @property
    def doubler_len(self): return self.J["base_x"] / 2 - self.x_base0         # from the base plate's back end to the jack's front edge

    @property
    def mast_key(self): return self.key + (f" doubler {self.doubler:g}" if self.doubler else "")        # label of this build's solid runs of the mast on its base

    @property
    def carriage_key(self): return self.key + (f" collars {self.collar[0]:g}x{self.collar[1]:g} sleeve contact" if self.collar else "")   # label of its solid runs of the carriage (collars are modeled with the sleeve in contact)

    def run_label(self, model, case=""):
        """Label of this build's solid run of one model ("carriage" or "mast and base") in one case ("" = as modeled)."""
        k = self.carriage_key if model == "carriage" else self.mast_key
        if model == "carriage" and case.endswith(GROOVE_CASE):   # the groove-weld runs: "<key> collars LxW [toe tip|toe edge] groove pjp"
            return " ".join(v for v in (self.key, f"collars {self.collar[0]:g}x{self.collar[1]:g}" if self.collar else "", case) if v)
        return f"{k} {case}" if case else k
    @property
    def apron_len(self): return self.z_seat + SEAT_T + self.arm[1] - CLEAR - self.front[0]
    @property
    def toe_len(self): return self.front[0] + self.lip                        # the toe plate runs under the apron's foot
    @property
    def base_len(self): return (self.x_toe + self.lip / 2 + self.base_fwd) - (self.x_mast - self.mast_pipe.OD / 2 - 1.0)
    @property
    def x_base0(self): return self.x_mast - self.mast_pipe.OD / 2 - 1.0
    @property
    def stroke(self): return STROKE_SHARE * (self.J["hmax"] - self.J["hmin"])
    @property
    def mast_len(self): return self.z_seat - self.doubler + SEAT_T + self.arm[1] + self.stroke + 0.5     # stands on the doubler
    @property
    def toe_low(self): return self.base[0] + CLEAR                            # toe's underside above the ground, jack down
    @property
    def pickup(self): return self.toe_low + self.front[0]                     # smallest gap the toe goes under
    @property
    def height(self): return self.base[0] + self.doubler + self.mast_len
    @property
    def slop_deg(self): return math.degrees((self.sleeve_pipe.ID - self.mast_pipe.OD) / (self.sleeve_len - SLEEVE_END))
    @property
    def lever(self): return self.sleeve_len - SLEEVE_END

    def stability(self):
        """Side force on the toe, as a share of the lifted load, at which the carriage tips about an edge of its base
        plate, with the toe down and at full lift, the beam seated and badly seated. The carriage's own weight is left
        out (it helps). Returns rows: case, toe height, direction, lever, share, lean (the slope of ground or beam that
        gives that share), and what happens first (tip, or the toe or base sliding at the low end of MU_WOOD)."""
        tf, wf = self.front; tb, wb = self.base; rows = []; SL = MU_WOOD["low"]
        for hn, h in (("toe down", self.toe_low + tf), ("full lift", self.toe_low + tf + self.stroke)):
            for seat, yo, xo in (("fully seated", 0.0, 0.0), ("on the outer third of the lip", 0.0, self.lip / 3), ("on one side third of the lip", wf / 3, 0.0)):
                for dn, lever in (("sideways", wb / 2 - yo), ("forward, away from the mast", self.base_fwd + self.lip / 2 - xo)):
                    sh = lever / h
                    rows.append(dict(build=self.key, toe=hn, toe_height_in=round(h, 2), beam=seat, direction=dn, lever_in=round(lever, 2), tip_share=round(sh, 3),
                                     tip_lean_deg=round(math.degrees(math.atan(sh)), 1), slides_first=sh > SL,
                                     limit_share=round(min(sh, SL), 3), limit_lean_deg=round(math.degrees(math.atan(min(sh, SL))), 1)))
        # the carriage turning about the round mast: a side force on the toe is resisted only by friction on the ram's seat
        # and where the sleeve bears on the mast (the two band forces H = P e / lever each, at the mast's radius)
        a_t = abs(self.x_toe - self.x_mast); a_r = abs(self.x_mast); r = self.mast_pipe.OD / 2
        for nm, mu_ram, mu_sl in (("sleeve greased, ram seat dry", MU["dry"], MU["greased"]), ("sleeve and ram seat greased", MU["greased"], MU["greased"])):
            sh = (mu_ram * a_r + mu_sl * 2 * self.e / self.lever * r) / a_t
            rows.append(dict(build=self.key, toe="any height", toe_height_in=float("nan"), beam="anywhere on the lip", direction=f"sideways, the carriage swinging about the mast ({nm})",
                             lever_in=round(a_t, 2), tip_share=round(sh, 3), tip_lean_deg=round(math.degrees(math.atan(sh)), 1), slides_first=sh > SL,
                             limit_share=round(min(sh, SL), 3), limit_lean_deg=round(math.degrees(math.atan(min(sh, SL))), 1), first="swings" if sh <= SL else f"slides at {SL:g}"))
        return rows

    def ram_force(self, P, mu):
        """Force the jack must give to lift P on the toe: the sleeve's two side forces drag on the mast."""
        return P * (1 + 2 * mu * self.e / self.lever)

    # ---- checks: (name, allowable toe load lb, how) ----
    def checks(self, site_wet=True):
        ta, ha = self.arm; tf, wf = self.front; tb, wb = self.base; m = self.mast_pipe; s = self.sleeve_pipe; e = self.e
        out = []
        add = lambda n, P, how: out.append(dict(mode=n, allowable=P, note=how))
        arm_toe = self.lip / 2
        add("toe plate: bending at the apron's face", FY * wf * tf**2 / (6 * arm_toe * TOE_SCF),
            f"strip formula, arm {arm_toe:g} in, x {TOE_SCF:g} from the solid toe-plate runs")
        m_ap = arm_toe + tf / 2
        add("apron: tension and bending through its thickness", FY / (1 / (wf * tf) + 6 * m_ap / (wf * tf**2)),
            f"P / A + 6 P x {m_ap:g} / (w t^2): the toe's moment goes up the apron to the arms")
        S_arm = 2 * ta * ha**2 / 6
        add("arms: bending over the ram", FY * S_arm / e, f"two bars on edge, S = {S_arm:.2f} in3, moment P x {e:.2f} in between the ram and the sleeve")
        add("mast: bending below the sleeve", FY_PIPE * m.S / e, f"{m.label} pipe, S = {m.S:.3f} in3, moment P x {e:.2f} in; A53-B, 35 ksi")
        leg = math.ceil(m.t * 16) / 16                       # a fillet as large as the pipe's wall, two passes
        Sw = math.pi * m.OD**2 / 4 * 0.707 * leg
        add("mast to base plate: fillet all around", WELD_PSI * Sw / e, f"{leg:g} in fillet on the {m.OD:g} in circle, weld modulus pi d^2 / 4 x throat")
        if self.doubler:
            Ld = self.doubler_len; Sd = (wb * Ld + Ld**2 / 3) * 0.707 * DOUBLER_WELD
            add("doubler to base plate: fillets all around", WELD_PSI * Sd / e,
                f"{DOUBLER_WELD:g} in fillets on the doubler's four edges ({wb:g} x {Ld:.2f} in) as a line group in bending, moment P x {e:.2f} in; the jack's thrust bears through the doubler")
        lw = 0.25; Sw2 = 4 * ha**2 / 6 * 0.707 * lw
        add("arms to sleeve: fillets", WELD_PSI * Sw2 / e, f"four {lw:g} in fillets {ha:g} in long, as a line group in bending")
        fil = WELD_PSI / math.hypot(1 / (2 * wf * 0.707 * lw), m_ap / (wf * (tf + lw)) / (0.707 * lw))
        self_fillet = fil                                    # what two plain fillets would give: the reason the joint is a groove weld
        pj = WELD_PSI / pjp_double_bevel(tf, wf, 1.0, m_ap, cover=COVER)
        add("toe to apron: double-bevel groove weld", pj,
            f"the apron's foot beveled {tf / 2:g} in from both faces at 45 deg and filled in passes, no back-gouging, with a {COVER:g} in fillet over each side: "
            f"a partial-penetration groove with effective throats of {min(pjp_throat(tf / 2, COVER), tf / 2):.3f} in, {WELD_PSI:,.0f} psi on them; two {lw:g} in fillets alone would give {fil:,.0f} lb")
        fc = WOOD["SP No.2 2x6/4x6"]["Fc_perp"] * (CM_WET["Fc_perp"] if site_wet else 1.0)
        add("toe on the beam's underside: side-grain bearing", fc * wf * self.lip, f"{wf:g} x {self.lip:g} in of the beam's edge at {fc:.0f} psi" + (" (wet)" if site_wet else ""))
        L = self.base_len; xc = self.x_base0 + L / 2; eb = self.x_toe - xc
        if abs(eb) <= L / 6:
            q1 = (1 / (wb * L)) * (1 + 6 * abs(eb) / L); how = "trapezoid of pressure"
        else:
            c = 3 * (L / 2 - abs(eb)); q1 = 2 / (wb * c) if c > 0 else float("inf"); how = f"triangle of pressure over {max(c, 0):.1f} in"
        add("base plate on its wood pad: side-grain bearing at the front edge", fc / q1 / PAD_EDGE,
            f"the load's line is {eb:.2f} in in front of the plate's center: {how}, {fc:.0f} psi, x {PAD_EDGE:g} for a plate that is not rigid")
        xj = self.J["base_x"] / 2; cant = self.x_base0 + L - xj                     # plate in front of the jack's base, loaded from below by the pad
        if abs(eb) <= L / 6:
            qf = q1; qj = (1 / (wb * L)) * (1 + 6 * eb / L * (2 * (xj - xc) / L)); mom = wb * cant**2 * (qj / 2 + (qf - qj) / 3)
        else:
            c = 3 * (L / 2 - abs(eb)); a = min(cant, c); q_at = q1 * (1 - (c - a) / c) if c > 0 else 0   # pressure at the jack's front edge
            mom = wb * (q1 * 0 + 0)                                                                      # filled below
            # triangle rising from zero at distance c behind the front edge to q1 at the front edge
            x0 = max(cant - c, 0.0); n = 200; mom = 0.0
            for i in range(n):
                x = x0 + (cant - x0) * (i + 0.5) / n; q = q1 * (x - (cant - c)) / c
                mom += wb * q * x * (cant - x0) / n
        add("base plate: bending in front of the jack", FY * wb * tb**2 / 6 / mom if mom > 0 else float("inf"),
            f"the plate {cant:.1f} in beyond the jack's base, pushed up by the pad; the jack's own base and the mast are not counted as stiffening")
        for nm, mu in MU.items():
            add(f"bottle jack: force to lift, mast {nm}", self.J["cap_lb"] / (1 + 2 * mu * e / self.lever),
                f"rated {self.J['cap_lb']:,} lb; sleeve drag at friction {mu:g} over a {self.lever:g} in lever")
        return out

    def rating(self):
        ev = [c for c in self.checks() if not c["mode"].endswith("mast dry")]
        g = min(ev, key=lambda c: c["allowable"]); return g["allowable"], g["mode"]

    def binds_dry(self):
        """True if the dry sleeve would lock on the mast (the side forces' drag reaches the lift)."""
        return 2 * MU["dry"] * self.e / self.lever >= 1.0

    # ---- pieces ----
    def pieces(self):
        ta, ha = self.arm; tf, wf = self.front; tb, wb = self.base; m, s = self.mast_pipe, self.sleeve_pipe
        W = STEEL_LB_IN3
        P = [dict(part="base plate", stock=("flat", tb, wb), length=round(self.base_len * 8) / 8, qty=1, desc=f"{wb:g} x {tb:g} flat bar", holes=""),
             dict(part="mast", stock=("pipe", self.mast, 40), length=round(self.mast_len * 8) / 8, qty=1, desc=f"{m.label} pipe, both ends square", holes=""),
             dict(part="sleeve", stock=("pipe", SLEEVE_OF[self.mast], 40), length=self.sleeve_len, qty=1, desc=f"{s.label} pipe, both ends square, bore deburred", holes=""),
             dict(part="arm", stock=("flat", ta, ha), length=round(self.arm_len * 8) / 8, qty=2, desc=f"{ha:g} x {ta:g} flat bar, on edge", holes=""),
             dict(part="apron", stock=("flat", tf, wf), length=round(self.apron_len * 8) / 8, qty=1, desc=f"{wf:g} x {tf:g} flat bar, hanging in front of the jack", holes=""),
             dict(part="toe plate", stock=("flat", tf, wf), length=round(self.toe_len * 8) / 8, qty=1, desc=f"{wf:g} x {tf:g} flat bar, under the apron's foot", holes=""),
             dict(part="seat plate", stock=("flat", SEAT_T, 4.0), length=round((s.OD + 2 * ta) * 8) / 8, qty=1, desc="4 x 3/8 flat bar across the underside of the arms; the ram bears on it", holes="")]
        if self.doubler:
            P.insert(1, dict(part="doubler", stock=("flat", self.doubler, wb), length=round(self.doubler_len * 8) / 8, qty=1,
                             desc=f"{wb:g} x {self.doubler:g} flat bar on top of the base plate, from its back end to the jack's front edge; the mast and the jack stand on it", holes=""))
        if self.collar:
            cp = SLEEVE_OF[SLEEVE_OF[self.mast]]
            P.append(dict(part="sleeve collar", stock=("pipe", cp, 40), length=self.collar[0], qty=2,
                          desc=f"{Pipe(cp).label} pipe, a ring {self.collar[0]:g} in long slid over each end of the sleeve, flush with it, welded both edges", holes=""))
        if self.guides:
            hg = math.ceil((self.toe_low + self.stroke + GUIDE_LAP - self.base[0]) * 2) / 2
            if self.guides == "edge welds":
                P.append(dict(part="guide", stock=("angle", GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"]), length=hg + tb, qty=2,
                              desc=f"{GUIDE_ANGLE['label']}, one leg against the base plate's side edge beside the apron's foot, foot flush with the plate's underside, welded along the plate's top corner and down both ends", holes=""))
            else:
                if self.guides == "wings":
                    P.append(dict(part="wing", stock=("flat", tb, WING[1]), length=WING[0], qty=2,
                                  desc=f"{WING[1]:g} x {tb:g} flat bar, butt-welded through its thickness to the base plate's side edge under the apron, flush top and bottom", holes=""))
                P.append(dict(part="guide", stock=("angle", GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"]), length=hg, qty=2,
                              desc=f"{GUIDE_ANGLE['label']}, standing on the {'wing' if self.guides == 'wings' else 'base plate'} beside the apron's foot, one leg {GUIDE_CLEAR:g} in clear of the apron, welded all around its foot", holes=""))
        for p in P:
            st = p["stock"]
            p["weight_lb"] = round(cost._lb_per_in(st) * p["length"] * p["qty"], 2)
        return P

    def weight(self):
        return sum(p["weight_lb"] for p in self.pieces())

    def cost(self, n=1):
        """Material for n carriages: whole sticks bought (`cost.buy`), each jack at its price. Returns (each, lines, share of estimated prices)."""
        by = {}
        for p in self.pieces():
            by.setdefault(p["stock"], []).extend([p["length"]] * p["qty"] * n)
        lines = []; tot = est = 0.0
        for st, cuts in by.items():
            c, what, status, tag, left = cost.buy(st, cuts)
            lines.append(dict(item=cost.stock_label(st), buy=what, cost=round(c, 2), status=status, source=tag)); tot += c; est += c if status == "estimate" else 0
        j = self.J
        lines.append(dict(item=j["name"], buy=f"{n} each", cost=round(j["usd"] * n, 2), status=j["status"], source=j["tag"])); tot += j["usd"] * n; est += j["usd"] * n if j["status"] == "estimate" else 0
        return tot / n, lines, est / tot


def search(jack, target, masts=("2", "2-1/2", "3"), top=1):
    """Cheapest carriages for a bottle jack that rate at least `target` lb on the toe and do not bind dry.
    Over stock sizes only: mast pipe, sleeve length, arm bar, front bar, lip, base bar and its reach forward."""
    out = []
    J = JACKS[jack]
    for mast, Ls, arm, front, lip, base, fwd in itertools.product(masts, (6.0, 8.0, 10.0), ((0.375, 3.0), (0.375, 4.0), (0.5, 4.0)), ((0.5, 4.0), (0.5, 6.0), (0.75, 4.0), (0.75, 6.0)),
                                                                   (1.5, 2.0, 2.5, 3.0), ((0.375, 6.0), (0.5, 6.0), (0.5, 8.0), (0.75, 6.0)), (0.0, 2.0, 4.0, 6.0)):
        c = Carriage("try", jack, mast, Ls, arm, front, lip, base, fwd)
        if Ls > c.z_seat + SEAT_T + arm[1] - 0.5 or c.sleeve_pipe.OD + 2 * arm[0] > max(front[1], J["base_y"]) + 1.0 or c.binds_dry():
            continue
        r, mode = c.rating()
        if r < target:
            continue
        out.append((c.cost(4)[0], c.weight(), r, mode, c))
    out.sort(key=lambda t: (round(t[0], 2), t[1]))
    return out[:top] if top else out


# The two builds on the page, fixed here from the search (analysis/tools/T05_toe_carriage.py prints the search again
# and fails if either is no longer the cheapest that meets its target).
# ---- stopping the swing about the round mast: options, by hand ----
def angle_S(leg, t):
    """Elastic section modulus of an equal angle (square corners) about an axis parallel to one leg, at the other leg's tip."""
    A = leg * t + (leg - t) * t; yb = (leg * t * t / 2 + (leg - t) * t * (t + (leg - t) / 2)) / A
    I = leg * t**3 / 12 + leg * t * (yb - t / 2)**2 + t * (leg - t)**3 / 12 + (leg - t) * t * (t + (leg - t) / 2 - yb)**2
    return I / (leg - yb)


GUIDE_ANGLE = dict(label="3 x 3 x 3/8 angle", leg=3.0, t=0.375, S=angle_S(3.0, 0.375), lb_ft=(3.0 * 0.375 + 2.625 * 0.375) * 12 * STEEL_LB_IN3)   # 3 x 3 from 2026-12-26: under a 2 x 2 angle the wing's root weld reads over its allowable on its hardest inch at every wing length (fea_toe_guides_root.csv); 3/8 from 2026-12-17: 1/4 in reads over first yield in the solid model (GUIDE_SOLID)
GUIDE_SOLID = {(2.0, 0.25): 37700.0, (2.0, 0.375): 22800.0, (3.0, 0.375): 20100.0}   # psi near the guide's foot per 1,000 lb of push at its top, by (leg, thickness): the highest reading of solid case f23 at its two finest meshes, both builds,
#                                pushed at the leg's middle or at the heel (`results/tables/fea_toe_guides.csv`; 1/4 in: 0.05 and 0.04 in; 3/8 in: TJ12 0.035 and 0.03 in, TJ4 0.05 and 0.04 in; within 6 % between those meshes).
#                                3 x 3 x 3/8: 0.06 and 0.05 in, both builds, both pushes (17,373 to 20,088; within 7 % between the meshes), 3.3 to 3.7 times its hand figure: the stress follows the leg's thickness, not its length.
#                                The solid reading is 1.6 to 1.8 times the hand figure (push x arm / section modulus) for 3/8 in and about 1.9 times for 1/4 in: the push is on one leg, off the angle's shear center, and the leg bends and twists.
DOUBLER_WELD = 0.25            # in, fillet all around the doubler
GUIDE_WELD = 0.25              # in, fillet all around each guide's foot, checked as a line group of the angle's outline
GUIDE_LAP = 1.0                # in, the guides stand this far above the apron's foot at full lift
KEY_BAR = (0.5, 2.5)           # in, the back key: a flat bar standing behind the mast, its wide face square to the push
KEY_OUT = 1.0                  # in, the key's centre behind the sleeve's wall
SQ_MAST = {"TJ4": dict(mast="2-1/2 x 2-1/2 x 1/4 square tube", S=1.54, sleeve="3 x 3 x 3/16 square tube", play=0.125),
           "TJ12": dict(mast="3 x 3 x 1/4 square tube", S=2.33, sleeve="3-1/2 x 3-1/2 x 3/16 square tube", play=0.125)}   # (b^4 - (b - 2t)^4) / 6b, square corners


def angle_weld_S(leg, t):
    """Section modulus (in^2, per unit throat) of a fillet all around the foot of an equal angle standing on a plate,
    for a moment that puts the tip of the outstanding leg in tension: four lines, two along each leg."""
    lines = [(leg, 0.0, 0.0), (leg - t, t, 0.0), (leg, leg / 2, leg), (leg - t, (leg + t) / 2, leg - t)]   # length, centroid y, extent in y
    Lt = sum(l[0] for l in lines); yb = sum(l[0] * l[1] for l in lines) / Lt
    I = sum(l[0] * (l[1] - yb)**2 + l[2]**3 / 12 for l in lines)
    return I / (leg - yb)


GROUND_PAD = kit.Layer("2x8", 24.0, n=2)      # the light pad: two 2x8 side by side, 24 in long, along the base plate (firm ground)
SOIL_PADS = ("B", "C")                         # site-kit pads for weaker ground; the base plate runs across the beam, along pad A's grain


def on_soil(c, s, pad=None):
    """lb the ground allows under carriage c on soil s, standing on the light 2x8 pad (pad=None) or on a site-kit pad
    ("B", "C"). The resultant sits under the toe, eb in front of the base plate's center, so the bearing length is
    taken as L - 2 eb (Meyerhof); a board spreads load along its grain by house.pad_overhang_limit."""
    eb = c.x_toe - (c.x_base0 + c.base_len / 2)
    if pad is None:
        L = min(GROUND_PAD.length, c.base_len + 2 * house.pad_overhang_limit(GROUND_PAD.t))
        return sl.strip_limit(s.q_psf, GROUND_PAD.width, L, eb)
    a, b = kit.PADS[pad].footprint(c.base[1])
    return sl.strip_limit(s.q_psf, b, max(a, c.base_len), eb)


def ground_pad_for(c, s, P):
    """The lightest pad on which the ground under carriage c holds P on soil s, or None."""
    for k in (None,) + SOIL_PADS:
        if on_soil(c, s, k) >= P:
            return "the 2x8 pad" if k is None else f"pad {k}"
    return None


def soil_rows(c, demands, rating=None):
    """For each soil case: the carriage's own rating, what the ground allows on each pad, the usable load on the
    light pad and on the best kit pad, and the lightest pad that reaches each demand (a dict name -> lb)."""
    R = rating if rating is not None else c.rating()
    R = R[0] if isinstance(R, tuple) else R                     # the page passes the rating with the solid models in it
    rows = []
    for s in sl.soils():
        g = {"2x8 pad": on_soil(c, s), **{f"pad {k}": on_soil(c, s, k) for k in SOIL_PADS}}
        rows.append(dict(build=c.key, soil=s.name, soil_key=s.key, region=s.region, q_psf=s.q_psf, rating_lb=R,
                         **{f"ground_{k.replace(' ', '_')}_lb": v for k, v in g.items()},
                         usable_light_lb=min(R, g["2x8 pad"]), usable_best_lb=min(R, max(g.values())),
                         **{f"pad_for_{n}": (ground_pad_for(c, s, P) if R >= P else "carriage too weak") or "none in the kit" for n, P in demands.items()}))
    return rows


GUIDE_CLEAR = 0.0625           # in, between the apron's side and a guide
WING = (9.0, 3.5)              # in, a side wing under each guide: length along the plate, width out from the plate's edge (3/4 x 3-1/2 flat bar, the guide's leg plus 1/2 in). 9 in long and centered on the guide since 2026-12-26: its groove weld's hardest inch reads 0.94 to 0.96 of the allowable (TJ12) under the 3 x 3 guide; 5 in long under a 2 x 2 guide read 1.31
def guide_x(c):
    """Where a guide stands along the carriage: the leg that stands out is flush with the apron's front face, so nothing stands in front of the apron beside the toe; the other leg runs back along the apron's side.
    This is the solid case's push \"at the heel\" (the apron's edge bears in line with the leg that stands out). Returns (back end, front end)."""
    x1 = c.x_apron + c.front[0]; return x1 - GUIDE_ANGLE["leg"], x1
GUIDE_MOUNTS = {
    "wide plate": "the base plate made wide enough for the guides to stand on its top face beside the apron",
    "wings": "a short flat bar butt-welded (complete penetration, both faces) to each side edge of the base plate under the apron; a guide stands on each",
    "edge welds": "each guide's leg set against the base plate's side edge and welded to it, foot on the pad",
}


def guide_mounts(c, share=STOP_SHARE):
    """Three ways to fix the two swing guides to a base plate as narrow as the apron, compared by hand: the guide's own
    stress, the joint that holds it, what it adds in weight and cost (whole sticks, by `cost.buy`), and what changes in use
    (footprint, sideways tipping at full lift, the base plate's own checks). Returns rows; nothing here changes a build."""
    P = c.rating(); P = P[0] if isinstance(P, tuple) else P
    a_t = abs(c.x_toe - c.x_mast); r = c.mast_pipe.OD / 2
    fric = (MU["greased"] * abs(c.x_mast) + MU["greased"] * 2 * c.e / c.lever * r) / a_t
    T = max(share - fric, 0.0) * P * a_t
    a_g = (c.x_apron + c.front[0] / 2) - c.x_mast; F = T / a_g                       # on the guide the apron pushes outward
    tb, wb = c.base; wf = c.front[1]; L, t = GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"]
    hg = c.toe_low + c.stroke + GUIDE_LAP - tb; arm = hg - GUIDE_LAP / 2
    s_angle = F * arm / GUIDE_ANGLE["S"] / FY
    s_solid = GUIDE_SOLID[(GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"])] * F / 1000.0 / FY        # the same guide in the solid model (case f23)
    out_y = wf / 2 + GUIDE_CLEAR + L                                                 # the guide's outer face from the centerline
    base0 = dataclasses.replace(c, guides="")
    w0, (e1, _, _), (e4, _, _) = base0.weight(), base0.cost(1), base0.cost(4)
    sh_full = lambda half: half / (c.toe_low + c.front[0] + c.stroke)              # sideways tipping share at full lift, beam fully seated
    rows = []
    for mount, how in GUIDE_MOUNTS.items():
        if mount == "wide plate":
            need = 2 * out_y + 0.25
            wn = next(w for w in (6.0, 8.0, 10.0, 12.0, 14.0) if w >= need)
            cc = dataclasses.replace(c, base=(tb, wn), guides=mount)
            joint = "fillet all around each guide's foot on the plate's face"
            js = math.hypot(F * arm / angle_weld_S(L, t), F / (4 * L - 2 * t)) / (0.707 * GUIDE_WELD * WELD_PSI)
            half = wn / 2; note = f"base plate {wn:g} in wide over its whole length (the guides need {need:g} in); the plate's own checks run again at that width"
        elif mount == "wings":
            cc = dataclasses.replace(c, guides=mount); Lw, ww = WING
            sig = pjp_double_bevel(tb, Lw, F, F * (arm + tb / 2))                    # the wing's root at the plate's edge: double-bevel groove, no back-gouging
            js_root = sig / WELD_PSI; joint = (f"the guide's foot filleted all around on the wing; the wing's root, a double-bevel groove {Lw:g} in long in the {tb:g} in plates "
                                               f"(throats {tb / 2 - PJP_LOSS:g} in at each face, axial plus bending through the thickness), at {js_root:.2f} of its allowable")
            js = max(js_root, math.hypot(F * arm / angle_weld_S(L, t), F / (4 * L - 2 * t)) / (0.707 * GUIDE_WELD * WELD_PSI))
            half = wb / 2 + ww; note = f"two {Lw:g} in pieces of {tb:g} x {ww:g} flat bar; the plate stays {wb:g} in wide"
        else:
            cc = dataclasses.replace(c, guides=mount)
            g = out_y - L - wb / 2                                                     # gap between the plate's edge and the guide's leg
            lt = L; le = tb; piv = tb                                                  # top fillet along the leg on the plate's top corner, two end fillets down the edge; the leg turns about the plate's bottom corner
            k = F * (arm + piv) / (lt * piv**2 + 2 * piv**3 / 3); qmax = k * piv
            js = math.hypot(qmax, F / (lt + 2 * le)) / (0.707 * GUIDE_WELD * WELD_PSI)
            joint = (f"{GUIDE_WELD:g} in effective fillets: {lt:g} in along the plate's top corner and {le:g} in down each end of the leg, as a line group turning about the plate's bottom corner"
                     + (f"; the leg stands {g:.3f} in off the plate's edge, so the fillets are made that much larger" if g > 1e-6 else ""))
            half = out_y; note = "no added plate; the fillets on a 3/4 in edge are short"
        w1, (c1, _, _), (c4, _, _) = cc.weight(), cc.cost(1), cc.cost(4)
        ok_rating = cc.rating()[0]
        worst = max(s_angle, s_solid, js)
        rows.append(dict(build=c.key, mount=mount, how=how, stop_force_lb=F, guide_height_in=math.ceil(hg * 2) / 2, guide_share=s_angle, guide_share_solid=s_solid, joint=joint, joint_share=js,
                         yields_at_share=fric + (share - fric) / worst if worst > 0 else float("nan"),
                         added_lb=w1 - w0, added_usd_1=c1 - e1, added_usd_4=c4 - e4, footprint_in=2 * half, tip_share_full_lift=sh_full(half), tip_share_now=sh_full(wb / 2),
                         hand_rating_lb=ok_rating, note=note))
    return rows


def swing_stops(c, share=STOP_SHARE):
    """Ways to stop the carriage swinging about its round mast, sized by hand for a side force on the toe of `share`
    of the rating with sleeve and ram seat greased (friction at its lowest). Returns rows: option, what it is, the
    force on the stop, its stress as a share of first yield, added weight and cost, and what it costs in other ways."""
    from .. import cost
    P = c.rating(); P = P[0] if isinstance(P, tuple) else P
    a_t = abs(c.x_toe - c.x_mast); r = c.mast_pipe.OD / 2
    fric = (MU["greased"] * abs(c.x_mast) + MU["greased"] * 2 * c.e / c.lever * r) / a_t
    T = max(share - fric, 0.0) * P * a_t                                  # in-lb the stop has to take
    rows = []
    # 1. two angles on the base plate, one each side of the apron's foot
    a_g = (c.x_apron + c.front[0] / 2) - c.x_mast; F = T / a_g
    hg = c.toe_low + c.stroke + GUIDE_LAP - c.base[0]; arm = hg - GUIDE_LAP / 2      # height above the plate; the apron bears near the top at full lift
    lb = 2 * GUIDE_ANGLE["lb_ft"] * math.ceil(hg * 2) / 2 / 12
    rows.append(dict(build=c.key, option="guides", what=f"two pieces of {GUIDE_ANGLE['label']}, {math.ceil(hg * 2) / 2:g} in tall, standing on the base plate one each side of the apron's foot, welded all around",
                     torque_in_lb=T, stop_force_lb=F, lever_in=a_g, stress_psi=GUIDE_SOLID[(GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"])] * F / 1000.0, share_of_yield=GUIDE_SOLID[(GUIDE_ANGLE["leg"], GUIDE_ANGLE["t"])] * F / 1000.0 / FY,
                     weld_share=math.hypot(F * arm / angle_weld_S(GUIDE_ANGLE['leg'], GUIDE_ANGLE['t']), F / (4 * GUIDE_ANGLE['leg'] - 2 * GUIDE_ANGLE['t'])) / (0.707 * GUIDE_WELD * WELD_PSI), added_lb=lb, added_usd=lb * cost.RETAIL_LB,
                     needs=f"a base plate at least {c.front[1] + 2 * GUIDE_ANGLE['leg'] + 0.25:g} in wide under the apron, or the angles welded to the plate's edges on a {c.base[1]:g} in plate",
                     costs="nothing in the load path changes; the carriage still lifts off the mast"))
    # 2. a key bar behind the mast, between the base plate and a cap on the mast's top, with two lugs on the sleeve
    t, w = KEY_BAR; r_k = c.sleeve_pipe.OD / 2 + KEY_OUT; F = T / r_k; L = c.mast_len; S = t * w**2 / 6
    lb = STEEL_LB_IN3 * (t * w * L + 2 * 0.375 * 1.5 * 2.0 + 0.375 * w * (r_k + 1.0))
    rows.append(dict(build=c.key, option="back key", what=f"a {w:g} x {t:g} flat bar standing {KEY_OUT:g} in behind the sleeve from the base plate to a cap plate on the mast's top; two lugs on the sleeve straddle it",
                     torque_in_lb=T, stop_force_lb=F, lever_in=r_k, stress_psi=F * L / 4 / S, share_of_yield=F * L / 4 / S / FY, weld_share=float("nan"), added_lb=lb, added_usd=lb * cost.RETAIL_LB,
                     needs="a longer base plate behind the mast (the bar's foot), a cap plate, two lugs",
                     costs="the cap keeps the carriage on the mast for good; the lugs must clear the bar by less than the sleeve's play or the bar does nothing until the carriage has turned"))
    # 3. square tube for mast and sleeve
    q = SQ_MAST[c.key]
    rows.append(dict(build=c.key, option="square mast", what=f"mast of {q['mast']} in a sleeve of {q['sleeve']}", torque_in_lb=T, stop_force_lb=T / (0.7 * c.mast_pipe.OD), lever_in=0.7 * c.mast_pipe.OD,
                     stress_psi=float("nan"), share_of_yield=float("nan"), weld_share=float("nan"), added_lb=0.0, added_usd=float("nan"),
                     needs=f"tube with the weld seam ground flush inside the sleeve; mast section modulus {q['S']:g} in3 against {c.mast_pipe.S:.2f} in3 for the pipe",
                     costs="every solid model of mast, sleeve and their welds is for round pipe and would be run again; the play between the tubes is about three times the pipes'"))
    for r in rows:
        r["friction_share"] = fric; r["sized_for_share"] = share
        r["yields_at_share"] = fric + (share - fric) / r["share_of_yield"] if r["share_of_yield"] == r["share_of_yield"] else float("nan")
    return rows


TARGET = {"TJ4": 4560.0, "TJ12": 6080.0}
BUILDS = {
    "TJ4": Carriage("TJ4", "HF4", mast="2-1/2", sleeve_len=8.0, arm=(0.375, 4.0), front=(0.75, 6.0), lip=2.5, base=(0.75, 6.0), base_fwd=2.0,
                    collar=(1.5, 0.237), doubler=0.5, guides="wings", note="for the 4 ton jack: lifts a leading pier of the worked house"),
    "TJ12": Carriage("TJ12", "HF12", mast="3", sleeve_len=8.0, arm=(0.375, 4.0), front=(0.75, 6.0), lip=3.0, base=(0.75, 6.0), base_fwd=2.0,
                     collar=(1.5, 0.237), doubler=0.75, guides="wings", note="for the 12 ton low-profile jack: sized for the braced load of the worked house and just short of it; TJ4 is the build to make for that house"),
}


def weld_note():
    """The sentence on the welder that heads the build steps."""
    return (f"The welds are sized for a small stick or flux-cored welder (about {WELDER_AMPS} A, 3/32 in rods or 0.030 in wire): fillets over 3/16 in and both groove joints are laid in passes, "
      "slag cleaned between passes; no weld is counted for penetration past its bevel.")


def build_steps():
    """Build steps of the carriages as built (BUILDS), in order; the page and the fabrication sheets both print these."""
    return [
"1. **Measure the jack.** Base length and width, height with the ram and screw down, where the ram sits on the base, and the hydraulic stroke. If any differs from the table above, stop: the cut list is for the jack as listed.",
      "2. **Cut** every piece. Square both ends of both pipes; deburr the sleeve's bore so it slides on the mast.",
      *([f"2a. **Doubler** (TJ4): lay the doubler on the base plate, flush with its back end and both sides, clamp it flat, and weld it all around with {DOUBLER_WELD:g} in fillets "
          "(the front edge, at the jack's front, included). The mast and the jack stand on the doubler, not on the plate."]
        if any(c_.doubler for c_ in BUILDS.values()) else []),
      *([f"2b. **Wings:** bevel one long edge of each wing 45 deg from both faces, {BUILDS['TJ4'].base[0] / 2:g} in deep each side, to a sharp edge. Butt each wing against a side edge of the base plate, "
          f"top and bottom flush, {WING[0]:g} in long along the plate and centered on where its guide will stand: from {(GUIDE_ANGLE['leg'] + WING[0]) / 2:g} in behind the line of the apron's front face to {(WING[0] - GUIDE_ANGLE['leg']) / 2:g} in ahead of it. Clamp both to a flat table and fill both bevels in passes, alternating sides. "
          "Grind the underside flush so the plate sits flat on its pad."] if any(c_.guides == "wings" for c_ in BUILDS.values()) else []),
      "3. **Mast:** stand the mast square on the base plate (on the doubler, where there is one) at its place behind the jack, tack at four points, check square both ways, then weld all around with a fillet as large as the pipe's wall, in two passes.",
      *(["3a. **Sleeve collars:** slide one collar over each end of the sleeve, flush with the sleeve's end, and weld each collar to the sleeve with a 3/16 in fillet on both edges. "
          "The collars are cut from the next pipe size up; one 6\" Sch 40 black nipple gives both (TJ4: 3-1/2\" [FERG-NIP]; TJ12: 4\", priced by weight), and a threaded end may stay on a collar's outside. Do not use galvanized pipe: zinc must not be welded. "
          f"The collar's bore is {min((Pipe(SLEEVE_OF[SLEEVE_OF[c_.mast]]).ID - c_.sleeve_pipe.OD) / 2 for c_ in BUILDS.values() if c_.collar):.3f} in bigger than the sleeve on the radius: file down any weld seam inside it until it slides on. Clean the sleeve's bore of spatter afterwards so it still slides on the mast."] if any(c_.collar for c_ in BUILDS.values()) else []),
      "4. **Arms to sleeve:** clamp the two arms on edge against the sides of the sleeve, flush with its top end, parallel and level; weld each arm to the sleeve with a 1/4 in fillet along the top and bottom edges of the arm.",
      "5. **Seat plate:** weld it across the underside of the arms, centered where the ram will be, 1/4 in fillet all around each arm. Its underside is the face the ram pushes on: keep it flat and free of spatter.",
      f"6. **Apron:** bevel the foot of the apron 45 deg on both faces, {BUILDS['TJ4'].front[0] / 2:g} in deep each side, to a sharp edge. Butt the arms' front ends against the back of the apron at its top, square, and weld each arm to it with 1/4 in fillets on both sides.",
      "7. **Toe:** set the apron's beveled foot on the back end of the toe plate, square, the toe pointing forward. Fill each bevel in passes, root first, alternating sides to keep the apron square, "
      "and finish with a 1/4 in cover fillet each side. The check counts only the bevels and the cover fillets, with 1/8 in taken off each side's throat, so the middle need not fuse. "
      "This is the joint the tool depends on: no undercut, no cold lap; grind out and reweld anything doubtful.",
      "8. **Fit:** slide the sleeve onto the mast, stand the jack on the base plate under the seat plate, and check that the toe clears the base plate by 1/8 in with the jack down and that the frame runs up the mast without binding.",
      *([f"8a. **Guides:** with the jack down and the frame on the mast, stand a guide on each wing beside the apron's foot: the leg that stands out flush with the apron's front face, the other leg running back along the apron's side with a {GUIDE_CLEAR:g} in shim between. Nothing of a guide stands in front of the apron's face, where the beam is. "
          f"Weld each guide's foot all around with {GUIDE_WELD:g} in fillets, in passes. Take out the shims and run the frame up and down: the apron must slide between the guides without binding."]
        if any(c_.guides for c_ in BUILDS.values()) else []),
      "9. **Finish:** paint everything except the mast and the sleeve's bore; grease those.",
    ]
