# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Design variants (data) and the Layer-1 evaluation of each.

D-series = designs transcribed from the sources in docs/bibliography.md.
Where a source is silent, the assumed value is flagged in `assumed`.
M-series = modifications proposed by this study.
"""
from dataclasses import dataclass, field
import math
from . import checks as ck
from .data import (Pipe, Thread, STEEL, WOOD, CM_WET, ELECTRODE, E_STEEL, E_perp,
                   nut_af, nut_height, FC_PERP_MEAN_FACTOR)

LAG_TIP_FACTOR = 2.0   # lag tension used in the tip-over estimate, as a multiple of the NDS reference withdrawal value
RECESS_PROUD = 0.25    # in, how far a recessed nut stands above the base plate (room for the top fillet weld)
HEAD_SCF_WELDED = 1.15  # head plate welded on the screw end: peak stress / strip value; 1.05 to 1.12 in the CalculiX models (C1, C1A, S1, TS)
HEAD_SCF_EDGE = ((0.55, 1.30), (0.95, 0.95))   # loose head plate bearing on one edge of its nut: (overhang / plate width, factor),
                        # straight line between; 1.20 and 1.18 (X1 with a 3/8 and a 1/2 in plate) and 0.94 (X2) in the CalculiX models
RECESS_SCF = 2.0       # peak plate stress around a recessed nut / strip-cantilever value: 1.88 (X1) and 1.95 (X2) in the CalculiX models
P_WEAR = 1450.0   # psi, flank pressure limit for turning a steel screw in a steel nut under load:
                  # upper end of the 1100-1450 psi steel-on-steel range [INV-PS]; bronze nuts allow up to 2200 psi


@dataclass
class Jack:
    key: str
    title: str
    source: str
    body: Pipe = None
    body_len: float = 12.0
    base: tuple = (4.0, 0.25)            # (square size, thickness)
    cap: tuple = (4.0, 0.25)
    screw: Thread = None
    screw_mat: str = "A307"
    ext: float = 4.0                      # exposed screw above the nut at maximum travel
    nut_heavy: bool = False
    nut_len: float = None                 # engaged thread length (default: nut height)
    top: tuple = ("plate", 4.0, 0.25)     # ("plate"|"nut"|"swivel", size, thickness)
    guide_len: float = 0.0                # close-fit guide sleeve below the cap (0 = none)
    guide_pipe: Pipe = None               # pipe the guide sleeve is cut from (default 1-1/4 in Sch 80)
    guide_slop: float = 0.0               # free tilt of the screw in its guide, rad (diametral clearance / guide length)
    head_len: float = None                # head plate length along the beam (default: square)
    head_stiff: bool = False              # head plate stiffened along the beam (saddle lugs): full length bears
    lag: dict = None                      # lag-screw holes: dict(D, pen, base_n, base_edge, head_n)
    guide_plate: tuple = None             # (size, thickness) of a drilled guide plate inside the pipe instead of a sleeve
    lugs: tuple = None                    # saddle lugs on the head: (height, thickness, clear gap between them)
    weld: tuple = (0.1875, "E6011")
    hole_clear: float = 0.0625
    af_nut: float = None                  # jacking nut width across flats when it is not the hex-nut proportion (coupling nuts)
    recess: bool = False                  # low-profile build: the jacking nut is welded through the base plate and hangs below it
                                          # (in a hole through the pad and into the ground); the screw turns, the head plate is loose
    wrench_h: float = 0.0                 # recess builds: height of the hex nut welded on top of the screw for the wrench
    head_af: float = None                 # recess builds: across flats of that wrench nut
    role: str = "pier"                    # "pier", "low" (low-clearance pier jack) or "joist"
    tele: dict = None                     # telescoping body
    post: dict = None                     # timber post column
    rocker: dict = None                   # rocker head on top of the welded head plate (ROCKER, `rocker_jack`)
    head_nut: float = 0.0                 # loose head on a build with a body: height of the nut welded around the screw's top, flush with
                                          # its end, that the head plate sits on (`loose_jack`); 0 = the head is welded or on a cup
    assumed: list = field(default_factory=list)
    notes: str = ""

    # ---- derived geometry -------------------------------------------------
    @property
    def af(self): return self.af_nut or nut_af(self.screw.D, self.nut_heavy)
    @property
    def nut_h(self): return self.nut_len or nut_height(self.screw.D, self.nut_heavy)
    @property
    def loose_head(self):                                    # the head plate sits loose on a nut welded to the screw, centered by a collar
        return self.recess or self.head_nut > 0
    @property
    def h_screw(self):                                       # nut seat to underside of head
        return self.ext if self.recess else self.nut_h + self.ext
    @property
    def travel(self):                                        # recess builds: lift available above the collapsed height
        return self.ext - self.wrench_h
    @property
    def collapsed(self):                                     # recess builds: height above the pad with the screw run right down
        return self.base[1] + RECESS_PROUD + self.wrench_h + self.top[2]
    @property
    def below(self):                                         # recess builds: how far the nut and the screw tail reach below the base plate
        return (self.nut_h - RECESS_PROUD - self.base[1], self.nut_h - RECESS_PROUD - self.base[1] + self.travel)
    @property
    def Fy_s(self): return STEEL[self.screw_mat]["Fy"]
    @property
    def Fu_s(self): return STEEL[self.screw_mat]["Fu"]
    @property
    def body_total(self):
        return self.body_len + (self.tele["ext"] if self.tele else 0.0)
    @property
    def height(self):
        h = self.base[1] + (self.body_total + self.cap[1] if self.body else 0) + self.h_screw + (RECESS_PROUD if self.recess else 0.0)
        h += self.top[2] if self.top[0] != "nut" else self.nut_h
        if self.rocker: h += self.rocker["seat_t"] + self.rocker["pipe"].t_nom + self.rocker["bar_d"]
        if self.post: h += self.post["length"]
        return h


@dataclass
class Site:
    """What the jack stands on and pushes against.  Blocks are listed ground-up.
    Each block: dict(w=width in the analysis plane, d=depth out of plane, t=thickness, grade=...).
    `ground_w` limits the footprint on the pad/pier (None = larger than everything)."""
    name: str = "pad + 4x6 beam"
    below: list = field(default_factory=list)
    header: dict = None
    beam: dict = field(default_factory=lambda: dict(w=3.5, d=99.0, t=5.5, grade="SP No.2 2x6/4x6"))
    wet: bool = False
    base_on_wood: bool = True      # False: base plate sits on concrete/steel (no crushing)

    def fc_perp(self, grade):
        return WOOD[grade]["Fc_perp"] * (CM_WET["Fc_perp"] if self.wet else 1.0)
    def e_perp(self, grade):
        return E_perp(WOOD[grade]["E"]) * (CM_WET["E"] if self.wet else 1.0)


def blk(lumber_w, lumber_t, length, grade="SP No.2 2x4/4x4", along_plane=False):
    """Wood block lying flat. along_plane=True puts the block length in the analysis plane."""
    return dict(w=(length if along_plane else lumber_w), d=(lumber_w if along_plane else length),
                t=lumber_t, grade=grade)


# ---------------------------------------------------------------------------
def eff_plate(b, t, attach, fp, Fy=36e3):
    """Effective bearing size of a square plate cantilevering from a round attachment."""
    return min(b, 0.8 * attach + 2 * ck.plate_effective_overhang(t, Fy, fp))


def top_footprint(j: Jack, fp):
    kind, b, t = j.top
    if kind == "nut":
        return j.af, 0.866 * j.af**2 / j.af      # width, equivalent depth (hex area / width)
    attach = j.rocker["bar_d"] if j.rocker else (j.head_af or j.af) if kind == "swivel" else j.screw.D
    if j.post:                                   # post end bears directly
        bb, dd = j.post["b"], j.post["d"]
        return bb, dd
    be = eff_plate(b, t, attach, fp)
    if j.head_len:                               # (width across the beam, length along it)
        return be, (j.head_len if j.head_stiff else eff_plate(j.head_len, t, attach, fp))
    return be, be


def lag_moments(j: Jack, site: Site, P, crush="mean"):
    """Extra hinge moment (base, head), in-lb, that lag screws through the plate holes add to a rocking
    interface.  Each lag in tension is taken at LAG_TIP_FACTOR x the NDS reference withdrawal value
    (mean ultimate is about 4.5 x, [WH-LAG]); the tip-over load is still divided by 2.5 afterward."""
    if not j.lag:
        return 0.0, 0.0
    g = j.lag
    W = LAG_TIP_FACTOR * ck.lag_withdrawal(g["D"], g["pen"], wet=site.wet)
    f = FC_PERP_MEAN_FACTOR if crush == "mean" else 1.0
    Mb = Mh = 0.0
    if site.base_on_wood and g.get("base_n"):
        b = j.base[0]
        a = P / (site.fc_perp("SP No.2 2x4/4x4") * f * b)
        Mb = (g["base_n"] / 2) * W * max(b - g["base_edge"] - a / 2, 0.0)      # the far row pulls, the near row is ignored
    head = site.header or site.beam
    if g.get("head_n") and head["w"] >= 3.0:                                   # lags on the center line of a 4x member
        d = j.head_len or j.top[1]
        a = P / (site.fc_perp(head["grade"]) * f * d)
        Mh = g["head_n"] * W * max(min(head["w"], j.top[1]) / 2 - a / 2, 0.0)
    return Mb, Mh


def base_footprint(j: Jack, fp):
    b, t = j.base
    attach = j.body.OD if j.body else (j.af if j.recess else j.screw.D)
    be = eff_plate(b, t, attach, fp)
    return be, be


def plate_hole_d(j: Jack):
    """Hole in the base plate that a recessed nut passes through: across corners plus 1/32, up to the next 1/16 in."""
    return math.ceil((j.af / math.cos(math.radians(30)) + 0.03125) * 16) / 16


def pad_hole_d(j: Jack):
    """Hole through the pad for a recessed nut: across corners plus 1/4, up to the next 1/4 in (a hole-saw size).
    X1: 2 in; X2: 3 in. The hole in the ground under it is the coring cup's size (docs/coring_press.md)."""
    return math.ceil((j.af / math.cos(math.radians(30)) + 0.25) * 4) / 4


COLLAR_H = 0.25          # in, slice of pipe under a loose head plate
COLLAR_TACK = (0.125, 0.5, 3)   # leg, length (in), number: tack welds holding the collar to the plate


def head_collar(j: Jack):
    """Pipe a loose head plate's centering collar is sliced from: the smallest Sch 40 whose bore clears the wrench
    nut's corners by 1/16 in on the diameter. X1 (1-1/2 in nut): 2 in; X2 (2-3/8 in nut): 3 in; J1L (1-1/8 in nut): 1-1/4 in;
    J1-CL (1-1/2 in nut): 2 in. The joist builds' collars are slices of their own body pipe."""
    need = (j.head_af or j.af) / math.cos(math.radians(30)) + 0.0625
    for nps in ("1-1/4", "1-1/2", "2", "2-1/2", "3", "3-1/2", "4"):
        p = Pipe(nps)
        if p.ID >= need:
            return p
    raise ValueError("no pipe clears the wrench nut")


def ground_hole_d(j: Jack):
    """Hole in the ground under the pad of a recess build: the outside diameter of the Sch 40 pipe its coring cup is
    cut from (docs/coring_press.md): the smallest that clears the nut's corners by 1/8 in."""
    need = j.af / math.cos(math.radians(30)) + 0.125
    return next(od for od in (1.660, 1.900, 2.375, 2.875, 3.500, 4.000) if od >= need)


def evaluate(j: Jack, site: Site = None):
    """Return list of limit-state rows: dict(mode, nominal, omega, allowable, note)."""
    site = site or Site()
    rows = []
    def add(mode, nominal, omega, note="", allowable=None, kind="strength"):
        rows.append(dict(mode=mode, nominal=nominal, omega=omega,
                         allowable=(allowable if allowable is not None else nominal / omega),
                         note=note, kind=kind))
    th = j.screw
    # 1 screw column (cantilever from the nut seat, K = 2.0)
    add("screw: yield/buckling (K=2.0)", ck.aisc_column(th.A_root, th.r_root, 2.0 * j.h_screw, j.Fy_s), 1.67,
        f"root dia {th.d_minor:.3f} in, free length {j.h_screw:.2f} in")
    # 2 thread stripping
    add("threads: stripping", ck.thread_strip(th, j.nut_h, j.Fu_s, 60e3), 2.00,
        f"engaged length {j.nut_h:.2f} in, nut Fu 60 ksi assumed")
    # 3 wear limit when turning under load
    add("threads: turning under load (wear/galling)", P_WEAR * ck.thread_bearing_area(th, j.nut_h), 1.0,
        f"flank pressure limit {P_WEAR:.0f} psi; holding a static load is not limited by this", kind="operation")
    if j.body:
        cb, ct = j.cap
        hole = th.D + j.hole_clear
        # 4 nut seat bearing
        A_seat = math.pi / 4 * (j.af**2 - hole**2)
        add("nut seat: bearing on cap plate", ck.plate_bearing_steel(A_seat, 36e3), 2.00, f"seat area {A_seat:.2f} in^2")
        # 5 cap plate bending
        capbody = j.tele["inner"] if j.tele else j.body
        R = (capbody.OD - capbody.t_nom) / 2
        if j.af / 2 < 0.95 * (capbody.ID / 2):      # the nut sits inside the bore: the plate spans to the pipe wall
            mp = ck.mp_plate(ct, 36e3)
            Pss = ck.punch_plate_collapse(mp, R, j.af / 2)
            add("cap plate: bending under the nut (yield line, simply supported edge)", Pss, 1.67,
                f"t = {ct} in; allowable stays below first yield in the solid FE models; clamped-edge bound {2 * Pss / 1000:.1f} kip")
            add("cap plate: punching shear around the nut", ck.punching_shear(j.af, ct, 36e3), 1.50,
                "solid FE collapse of the 1/4 in plates falls between the clamped yield-line value and this value")
        # 6 body column
        Ht = j.height
        add("body pipe: column, sway mode (K=2.1 on full height)",
            ck.aisc_column(j.body.A, j.body.r, 2.1 * Ht, j.body.Fy), 1.67, f"{j.body.label}, KL = {2.1 * Ht:.0f} in")
        add("body pipe: column, top held (K=1.0)",
            ck.aisc_column(j.body.A, j.body.r, 1.0 * Ht, j.body.Fy), 1.67, f"KL = {Ht:.0f} in", kind="info")
        # 7 welds
        w, el = j.weld
        w_eff = min(w, j.body.t_nom)
        add("weld: pipe to plates (fillet all around, no end bearing assumed)",
            ck.fillet_weld(w_eff, math.pi * j.body.OD, ELECTRODE[el]["FEXX"]), 2.00,
            f"{w_eff:.3f} in effective leg, {el}")
    if j.recess:
        w, el = j.weld
        per = 6 * j.af / math.sqrt(3)
        add("weld: jacking nut to base plate (one fillet all around counted; a second is made on the other face)",
            ck.fillet_weld(w, per, ELECTRODE[el]["FEXX"]), 2.00, f"{w:.3f} in leg, {per:.1f} in around the hex, {el}; this weld carries the whole load")
        haf = j.head_af or j.af
        A_h = 0.866 * haf**2 - math.pi / 4 * (th.D + j.hole_clear)**2
        add("wrench nut: bearing on the loose head plate", ck.plate_bearing_steel(A_h, 36e3), 2.00, f"ring area {A_h:.2f} in^2")
        add("base plate: shear around the nut", ck.punching_shear(j.af, j.base[1], 36e3), 1.50, f"t = {j.base[1]} in")
        b_, t_b = j.base
        A_ = b_ * b_ - math.pi * (j.af / 2)**2
        m_ = b_ / 2 - j.af / 2
        sig1 = 3 * m_**2 / (A_ * t_b**2)                    # psi per lb: a strip cantilevering from the nut under uniform pad pressure
        add("base plate: first yield around the nut (uniform pad pressure)", 36e3 / (RECESS_SCF * sig1), 1.00,
            f"strip formula x {RECESS_SCF:g}, the factor the solid model shows (results/tables/fea_recess_base.csv); plastic collapse is about 2.5 times higher")
    if j.tele:
        t_ = j.tele
        inner = t_["inner"]
        add("telescope: pin double shear", ck.bolt_shear(t_["pin_d"], STEEL[t_["pin_grade"]]["Fu"]), 2.00,
            f'{t_["pin_d"]} in {t_["pin_grade"]} pin')
        add("telescope: pin bearing in inner pipe holes", ck.hole_bearing(t_["pin_d"], inner.t, inner.Fu), 2.00)
        if not t_["through_outer"]:
            A_rim = t_["pin_d"] * j.body.t * 2
            add("telescope: pin bearing on outer pipe rim", ck.plate_bearing_steel(A_rim, j.body.Fy), 2.00,
                "pin rests on the cut rim (two line contacts)")
        else:
            add("telescope: pin bearing in outer pipe holes", ck.hole_bearing(t_["pin_d"], j.body.t, j.body.Fu), 2.00)
        A_net = inner.A - 2 * (t_["pin_d"] + 0.0625) * inner.t
        add("telescope: inner pipe net section at holes", inner.Fy * A_net, 1.67)
        add("telescope: inner pipe column (K=2.1 on full height)",
            ck.aisc_column(inner.A, inner.r, 2.1 * j.height, inner.Fy), 1.67, inner.label)
    if j.post:
        p_ = j.post
        g = WOOD[p_["grade"]]
        cmf = CM_WET["Fc"] if site.wet else 1.0
        cme = CM_WET["E"] if site.wet else 1.0
        Pa, Cp, sl = ck.nds_column(p_["b"], p_["d"], p_["length"] + j.h_screw, g["Fc"], g["Emin"],
                                   CD=1.0, CF=g.get("CF", 1.0), CM_fc=cmf, CM_E=cme)
        add("timber post: NDS column (Ke=1.0, CD=1.0)", Pa * 2.5, 2.5,
            f'{p_["grade"]}, le/d = {sl:.1f}, Cp = {Cp:.2f}; nominal shown as 2.5 x allowable', allowable=Pa)
    # 8/9 wood bearing
    fpb = site.fc_perp(site.below[-1]["grade"]) if site.below else site.fc_perp("SP No.2 2x4/4x4")
    if site.base_on_wood:
        bw, bd = base_footprint(j, fpb)
        sup_w = site.below[-1]["w"] if site.below else 99.0
        sup_d = site.below[-1]["d"] if site.below else 99.0
        w_, d_ = min(bw, sup_w), min(bd, sup_d)
        A_b = w_ * d_ - (math.pi / 4 * pad_hole_d(j)**2 if j.recess else 0.0)
        add("base: bearing on wood block (side grain)", FC_PERP_MEAN_FACTOR * fpb * A_b, None,
            f"effective footprint {w_:.2f} x {d_:.2f} in (plate {j.base[0]} x {j.base[1]})" + (f", less the {pad_hole_d(j):g} in pad hole" if j.recess else ""),
            allowable=fpb * ck.bearing_area_factor(max(w_, d_)) * A_b, kind="wood")
    head = site.header or site.beam
    fpt = site.fc_perp(head["grade"])
    tw, td = top_footprint(j, fpt)
    w_, d_ = min(tw, head["w"]), min(td, head["d"])
    add("top: bearing on wood (side grain)", FC_PERP_MEAN_FACTOR * fpt * w_ * d_, None,
        f"effective footprint {w_:.2f} x {d_:.2f} in ({j.top[0]} {j.top[1]} x {j.top[2]})",
        allowable=fpt * ck.bearing_area_factor(max(w_, d_)) * w_ * d_, kind="wood")
    # head plate bending: the beam's pressure on the bearing patch bends the plate over its support as a strip
    kind_, hw_, ht_ = j.top
    if j.rocker:
        r_ = j.rocker; pipe = r_["pipe"]
        arm = d_ / 2 - r_["bar_d"] / 2
        sig1 = 3 * arm**2 / (d_ * hw_ * ht_**2)
        add("rocker: top plate first yield in bending", 36e3 / (HEAD_SCF_WELDED * sig1), 1.00,
            f"each half a cantilever from the bar's edge, strip formula x {HEAD_SCF_WELDED:g}; the solid model (results/tables/fea_tool_plates.csv) is higher; t = {ht_:g} in")
        add("rocker: bar in its half pipe, first yield under the contact", rocker_contact_yield(j), 1.00,
            f"Hertz line contact, {r_['bar_d']:g} in bar in {pipe.label} with the wall {100 * (1 - ROCKER_WALL):.1f} % thin (ID {pipe.OD - 2 * ROCKER_WALL * pipe.t_nom:.3f} in), "
            f"{r_['len']:g} in long; yield where the peak pressure reaches 1.67 Fy (results/tables/fea_pin_seat.csv)")
    elif kind_ in ("plate", "swivel") and not j.head_stiff and not j.post:
        if kind_ == "plate":                         # welded on the screw end: overhang from the screw's root radius
            arm = d_ / 2 - th.d_minor / 2; scf = HEAD_SCF_WELDED
            how = f"welded on the screw end, strip formula x {scf:g}"
        else:                                        # loose on its nut: taken bearing on one edge of the nut (beam out of square)
            arm = d_ / 2 - 0.125
            (x0, f0), (x1, f1) = HEAD_SCF_EDGE
            scf = f0 + (f1 - f0) * min(1.0, max(0.0, (arm / hw_ - x0) / (x1 - x0)))
            how = f"loose plate bearing on one edge of its nut, strip formula x {scf:.2f}"
        if arm > 0:
            sig1 = 3 * arm**2 / (d_ * hw_ * ht_**2)  # psi per lb
            add("head plate: first yield in bending", 36e3 / (scf * sig1), 1.00,
                f"{how}, the factor the solid models show (results/tables/fea_head_plate.csv); t = {ht_:g} in, overhang {arm:.2f} in")
    if j.loose_head and not j.rocker and not j.post and kind_ == "swivel":   # the collar's tacks hold the plate centered against a side push of P tan 2 deg
        leg, Lt, n = COLLAR_TACK
        cap = 0.3 * 70e3 * 0.707 * leg * Lt * (n - 1) / 2.0          # E70 fillet, ASD 0.3 Fexx; one tack of three taken as lost
        add("head collar: tack welds", cap / math.tan(math.radians(2.0)), 1.00,
            f"{n} tacks {leg:g} in x {Lt:g} in, E70, two carrying; side push P tan 2 deg; collar sliced from {head_collar(j).label} pipe")
    return rows


def governing(rows, kinds=("strength", "wood")):
    rr = [r for r in rows if r["kind"] in kinds]
    return min(rr, key=lambda r: r["allowable"])


def torque_table(j: Jack, loads=(1000, 2000, 4000, 6000, 8000, 10000), fs=(0.10, 0.15, 0.25)):
    out = []
    for f in fs:
        for P in loads:
            T, Tt, lock = ck.raise_torque(j.screw, P, f, f, d_collar=(j.af + j.screw.D + j.hole_clear) / 2)
            tau = 16 * Tt / (math.pi * j.screw.d_minor**3)
            sig = P / j.screw.A_root
            out.append(dict(f=f, P=P, T_inlb=T, T_ftlb=T / 12, F_18in=T / 18, F_36in=T / 36,
                            vm_psi=math.sqrt(sig**2 + 3 * tau**2), self_locking=lock))
    return out


# ---------------------------------------------------------------------------
def layout(j: Jack, site: Site = None, crush="mean"):
    """Ordered bottom-to-top description of the stack for the rocking formula and the frame model."""
    site = site or Site()
    L = []
    def fu(grade):
        f = site.fc_perp(grade)
        return f * (FC_PERP_MEAN_FACTOR if crush == "mean" else 1.0)
    def wood_iface(name, w, d, bodies):
        comp = sum(b["t"] / 2 / site.e_perp(b["grade"]) for b in bodies)
        f = min(fu(b["grade"]) for b in bodies)
        L.append(dict(type="iface", name=name, w=w, d=d, ks=1.0 / comp, fu=f))
    prev = None
    for i, b in enumerate(site.below):
        w = min(b["w"], prev["w"]) if prev else b["w"]
        d = min(b["d"], prev["d"]) if prev else b["d"]
        wood_iface(f"block{i}/" + ("ground" if not prev else f"block{i - 1}"), w, d, [b] + ([prev] if prev else []))
        L.append(dict(type="rigid", name=f"block{i}", L=b["t"]))
        prev = b
    fpb = site.fc_perp(prev["grade"]) if prev else 565.0
    bw, bd = base_footprint(j, fpb)
    if prev:
        wood_iface("base plate/block", min(bw, prev["w"]), min(bd, prev["d"]), [prev])
    elif site.base_on_wood:
        g = dict(t=3.0, grade="SP No.2 2x4/4x4")
        wood_iface("base plate/wood pad", bw, bd, [g])
    else:
        L.append(dict(type="iface", name="base plate/concrete", w=j.base[0], d=j.base[0], ks=3.0e6, fu=None))
    L.append(dict(type="rigid", name="base plate", L=j.base[1] + (RECESS_PROUD if j.recess else 0.0)))
    scr = dict(type="beam", name="screw", L=j.h_screw, sec=("round", j.screw.d_minor, j.Fy_s))
    if j.body:
        L.append(dict(type="beam", name="body", L=j.body_len, sec=("pipe", j.body.OD, j.body.t, j.body.Fy)))
        if j.tele:
            inner = j.tele["inner"]
            lap = j.tele["lap"]
            kink = (j.body.ID - inner.OD) / lap
            L.append(dict(type="beam", name="inner pipe", L=j.tele["ext"], kink=kink,
                          sec=("pipe", inner.OD, inner.t, inner.Fy)))
        L.append(dict(type="rigid", name="cap plate", L=j.cap[1]))
        if j.guide_len <= 0:
            L.append(dict(type="iface", name="nut/cap plate", w=j.af, d=j.af, ks=E_STEEL / 1.0, fu=None,
                          hole=j.screw.D + j.hole_clear))
    L.append(scr)
    if j.post:
        p_ = j.post
        g = WOOD[p_["grade"]]
        L.append(dict(type="beam", name="timber post", L=p_["length"], sec=("rect", p_["b"], p_["d"], g["E"], g["Fc"])))
    head = site.header or site.beam
    fpt = site.fc_perp(head["grade"])
    tw, td = top_footprint(j, fpt)
    if j.rocker:                                 # welded head plate, half pipe and lower half of the bar, then the rocking line
        r_ = j.rocker
        L.append(dict(type="rigid", name="rocker seat", L=r_["seat_t"] + r_["pipe"].t_nom + r_["bar_d"] / 2))
    if j.top[0] == "swivel":
        L.append(dict(type="hinge", name="swivel" if not j.rocker else "rocker"))
    elif j.rocker:                               # sway across the beam: the bar bears along its length in the half pipe
        L.append(dict(type="iface", name="bar/half pipe", w=j.rocker["len"], d=j.rocker["bar_d"], ks=E_STEEL / 1.0, fu=None))
    if not j.post:
        L.append(dict(type="rigid", name="top plate", L=(j.top[2] if j.top[0] != "nut" else 0.01) + (j.rocker["bar_d"] / 2 if j.rocker else 0.0)))
    wood_iface("head/" + ("header" if site.header else "beam"), min(tw, head["w"]), min(td, head["d"]), [head])
    if site.header:
        L.append(dict(type="rigid", name="header", L=site.header["t"]))
        wood_iface("header/beam", min(site.header["w"], site.beam["w"]), min(site.header["d"], site.beam["d"]),
                   [site.header, site.beam])
    return L


def sway_tip_angle(j: Jack, site: Site, P, crush="mean", lagged=False):
    """Rigid-plastic rocking estimate of the lean (deg) at which a stack that is free to
    sway at the top (head stays level) loses equilibrium under vertical load P.
    Hinges can form at any no-tension interface; each hinge moment is capped by the
    plastic moment of the screw where the screw is what delivers it."""
    L = layout(j, site, crush)
    z, hinges = 0.0, []
    Mpc = ck.mpc_round(j.screw.d_minor, j.Fy_s, P)
    zs0 = zs1 = None
    kink, z_kink = 0.0, 0.0
    for it in L:
        if it.get("kink"):
            kink, z_kink = it["kink"], z
        if it["type"] == "iface":
            arm = ck.stress_block_arm(P, it["w"], it["d"], it["fu"])
            hinges.append([z, P * arm, it["name"]])
        elif it["type"] == "hinge":
            hinges.append([z, 0.0, "swivel"])
        else:
            if it["name"] == "screw":
                zs0, zs1 = z, z + it["L"]
            z += it["L"]
    if lagged:
        Mb, Mh = lag_moments(j, site, P, crush)
        for h in hinges:
            if h[2].startswith("base plate/"):
                h[1] += Mb
            elif h[2].startswith("head/"):
                h[1] += Mh
    for h in hinges:                    # an interface right next to the screw cannot deliver more than Mpc
        if zs0 is not None and (abs(h[0] - zs0) < 0.8 or abs(h[0] - zs1) < 0.8):
            h[1] = min(h[1], Mpc)
    if j.guide_len > 0 or not j.body:   # screw built-in at its lower end: a plastic hinge can form there
        hinges.append([zs0, Mpc, "screw root (plastic hinge)"])
    hinges.sort(key=lambda h: h[0])
    Htot = z
    best = (1e9, None)
    for a in range(len(hinges)):
        for b in range(a + 1, len(hinges)):
            dz_ab = hinges[b][0] - hinges[a][0]
            if dz_ab <= 1e-6:
                continue
            delta = (hinges[a][1] + hinges[b][1]) / P     # head offset at which this pair runs out of moment
            if delta >= dz_ab:                            # a link of length dz cannot offset its ends by more than dz:
                continue                                  # this pair can never tip (e.g. a thin head plate on a swivel)
            if delta < best[0]:
                best = (delta, f"{hinges[a][2]} + {hinges[b][2]}")
    # slop at a telescoping joint tilts everything above it: that head offset is lean already used up
    used = kink * (Htot - z_kink) + j.guide_slop * (Htot - (zs0 or 0.0))
    return max(math.degrees(math.atan((best[0] - used) / Htot)), 0.0), best[1]


# ------------------------------ registry ------------------------------------
UNC_3_8 = Thread(0.375, 16); UNC_3_4 = Thread(0.75, 10); UNC_1 = Thread(1.0, 8)
UNC_1_1_4 = Thread(1.25, 7); ACME_1 = Thread(1.0, 5, "ACME"); ACME_1_1_4 = Thread(1.25, 5, "ACME", minor=0.999)   # root from the maker's page [ROTON]
ACME_1_1_2 = Thread(1.5, 4, "ACME", minor=1.196)      # root diameter from the maker's page [ROTON-150]; the basic profile gives 1.250
P2, P25, P3, P075 = Pipe("2"), Pipe("2-1/2"), Pipe("3"), Pipe("3/4")
LAG38 = dict(D=0.375, pen=2.5, base_n=4, base_edge=0.75, head_n=2)     # 3/8 x 4 lags, 7/16 holes

VARIANTS = [
    Jack("D1-A", 'Welded pipe jack, minimum build: 2" pipe, 3 x 1/4 plates, 1"-8 bolt',
         "Mother Earth News", body=P2, body_len=12, base=(3, .25), cap=(3, .25), screw=UNC_1, ext=4.0,
         top=("plate", 3, .25), assumed=["1\"-8 UNC taken for the article's '10 threads per inch'",
                                        "A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in bolt has only about 2-1/4 in of thread", "12 in pipe", "3/16 fillet, E6011"]),
    Jack("D1-B", 'Welded pipe jack, heavy build: 2" pipe, 4 x 1/2 plates, 1"-8 bolt',
         "Mother Earth News", body=P2, body_len=12, base=(4, .5), cap=(4, .5), screw=UNC_1, ext=4.0,
         top=("plate", 4, .5), assumed=["1\"-8 UNC", "A307 hex bolt, threaded its full length (a tap bolt): a standard 6 in bolt has only about 2-1/4 in of thread", "12 in pipe"]),
    Jack("D1-C", 'Welded pipe jack, heavy build, second nut as the head (no top plate)',
         "Mother Earth News", body=P2, body_len=12, base=(4, .5), cap=(4, .5), screw=UNC_1, ext=4.0,
         top=("nut", 1.5, 0.875), assumed=["1\"-8 UNC", "A307 hex bolt"]),
    Jack("D1-D", 'Welded pipe jack, heavy build, 36 in pipe',
         "Mother Earth News", body=P2, body_len=36, base=(4, .5), cap=(4, .5), screw=UNC_1, ext=4.0,
         top=("plate", 4, .5), assumed=["1\"-8 UNC", "A307 hex bolt", "36 in pipe"]),
    Jack("D2-A", 'Telescoping jack: 2" in 2-1/2" pipe, 1/2 in pin resting on the outer rim',
         "Mother Earth News", body=P25, body_len=24, base=(4, .5), cap=(4, .5), screw=UNC_1, ext=4.0,
         top=("plate", 4, .5),
         tele=dict(inner=P2, ext=12.0, lap=13.0, pin_d=0.5, pin_grade="A307", through_outer=False),
         assumed=["24 in outer, 25 in inner, extended 12 in", "1/2 in A307 bolt as pin"]),
    Jack("D2-B", 'Telescoping jack: 2-1/2" in 3" pipe, pinned through both pipes',
         "Mother Earth News (editor's variant)", body=P3, body_len=24, base=(4, .5), cap=(4, .5), screw=UNC_1,
         ext=4.0, top=("plate", 4, .5),
         tele=dict(inner=P25, ext=12.0, lap=13.0, pin_d=0.5, pin_grade="A307", through_outer=True),
         assumed=["24 in outer, 25 in inner, extended 12 in", "1/2 in A307 bolt as pin"]),
    Jack("D3-A", 'Threaded-rod jack as first built: 3" pipe, 1-1/4"-7 rod, 4 x 1/4 plates',
         "Everlast forum", body=P3, body_len=12, base=(4, .25), cap=(4, .25), screw=UNC_1_1_4,
         screw_mat="LCROD", ext=8.0, nut_heavy=True, top=("nut", 2.0, 1.25),
         assumed=["3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)", "1-1/4\"-7 UNC low-carbon all-thread", "plate sizes", "12 in pipe, 8 in rod exposed",
                  "welded top nut is the head"]),
    Jack("D3-B", 'Threaded-rod jack with the wider base added: 6 x 3/8 base, 4 x 3/8 head plate',
         "Everlast forum", body=P3, body_len=12, base=(6, .375), cap=(4, .375), screw=UNC_1_1_4,
         screw_mat="LCROD", ext=8.0, nut_heavy=True, top=("plate", 4, .375),
         assumed=["3 in Schedule 40 pipe (from a search excerpt; not in the page text on refetch)", "1-1/4\"-7 UNC low-carbon all-thread", "plate sizes", "loose 4 x 3/8 plate on the welded top nut"]),
    Jack("D3-M", 'Mini threaded-rod jack: 3/4" pipe, 3/4"-10 rod',
         "Everlast forum", body=P075, body_len=8, base=(3, .25), cap=(2, .25), screw=UNC_3_4,
         screw_mat="LCROD", ext=4.0, top=("nut", 1.125, 0.66),
         assumed=["3/4 in rod and 3/4 in pipe (from a search excerpt; not in the page text on refetch)", "plate sizes", "8 in pipe, 4 in rod exposed"]),
    Jack("D4", 'Light-duty site-built jack: 3/8"-16 hanger bolt in a 4x4 post',
         "Fine Homebuilding", screw=UNC_3_8, screw_mat="A307", ext=2.0, base=(3.5, 3.5),
         top=("plate", 1.5, 0.075), post=None,
         assumed=["3/8-16 thread", "1-1/2 in fender washer, 0.075 in thick", "2 in of bolt exposed"]),
    Jack("D5", 'Commercial benchmark: 1-1/4" Acme post jack on a 4x4 Southern Pine post (6 ft shore)',
         "Ellis SJ-4 class", screw=ACME_1_1_4, screw_mat="ACME-LC", ext=6.0, nut_heavy=True, nut_len=1.25,
         base=(4, .25), top=("plate", 3.5, .25),
         post=dict(b=3.5, d=3.5, length=72.0 - 8.0, grade="SP No.2 2x4/4x4"),
         assumed=["mild-steel screw strength", "Southern Pine No.2 post instead of the maker's DF No.1"]),
    Jack("M1", 'Proposed: guided Acme jack, 3" pipe, 1-1/4"-5 Acme, 6 x 1/2 base, swivel head',
         "this study", body=P3, body_len=12, base=(6, .5), cap=(4.5, .5), screw=ACME_1_1_4,
         screw_mat="ACME-LC", ext=5.0, nut_heavy=True, nut_len=1.25, top=("swivel", 5, .5),
         guide_len=5.0, guide_slop=0.028 / 5.0, weld=(0.1875, "E7018"),
         notes='guide sleeve = 5 in of 1-1/4" Sch 80 pipe (ID 1.278) welded under the cap plate'),
    Jack("M1-F", 'Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate',
         "this study", body=P3, body_len=12, base=(6, .5), cap=(4.5, .5), screw=ACME_1_1_4,
         screw_mat="ACME-LC", ext=5.0, nut_heavy=True, nut_len=1.25, top=("plate", 5, .5),
         guide_len=5.0, guide_slop=0.028 / 5.0, weld=(0.1875, "E7018")),
    Jack("M1-H", 'Proposed: as M1-F with a 4 x 8 x 3/4 head plate laid along the beam',
         "this study", body=P3, body_len=12, base=(6, .5), cap=(4.5, .5), screw=ACME_1_1_4,
         screw_mat="ACME-LC", ext=5.0, nut_heavy=True, nut_len=1.25, top=("plate", 8, .75),
         guide_len=5.0, guide_slop=0.028 / 5.0, weld=(0.1875, "E7018"),
         notes="head plate 4 in across the beam, 8 in along it; the beam's 3.5 in width limits the bearing width"),
    Jack("M2", 'Proposed retrofit of an existing D1 jack: add a 6 x 1/2 base and a welded 4 x 1/2 head plate, hold-only',
         "this study", body=P2, body_len=12, base=(6, .5), cap=(4, .5), screw=UNC_1, ext=3.0,
         top=("plate", 4, .5), guide_len=0.0, weld=(0.1875, "E7018"),
         notes="hold-only screw: lift with a bottle jack, then run the nut up; keep 3 in or less of screw exposed"),
]

# ---- optimized builds (docs/optimization.md explains how each was chosen) ----
VARIANTS += [
    Jack("C1", 'Cost build: 2" pipe, 1"-8 all-thread, coupling nut, 4 x 3/8 plates, 4 x 6 head',
         "this study (design search)", body=P2, body_len=12, base=(4, .375), cap=(4, .375), screw=UNC_1, screw_mat="LCROD",
         ext=3.0, nut_len=2.75, af_nut=1.375, top=("plate", 4, .375), head_len=6.0, weld=(0.1875, "E7018"),
         lag=dict(D=0.375, pen=2.5, base_n=0, base_edge=0.75, head_n=2),
         assumed=["1 in-8 coupling nut 2-3/4 in long, 1-3/8 in across flats (two sellers' listings agree); some are 2-1/2 long and 1-1/4 across: check the one you buy",
                  "low-carbon all-thread at 36 ksi yield"],
         notes="every plate comes off one 3/8 x 4 flat bar; the coupling nut is what lets the screw be turned under load"),
    Jack("C1A", 'Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts',
         "this study (design search)", body=P2, body_len=12, base=(4, .375), cap=(4, .375), screw=ACME_1_1_4, screw_mat="ACME-LC",
         ext=3.0, nut_heavy=True, nut_len=2.5, top=("plate", 4, .375), head_len=6.0, weld=(0.1875, "E7018"),
         lag=dict(D=0.375, pen=2.5, base_n=0, base_edge=0.75, head_n=2),
         assumed=["two 1-1/4 in-5 Acme heavy hex nuts, 2 in across flats, 1-1/4 in thick each, plain Grade 5 (Zoro G222604021, sold in 12s)",
                  "low-carbon Acme rod at 36 ksi yield; not B7 alloy rod, which needs preheat to weld"],
         notes="same plates, pipe and head as C1; the 2 in nuts bear on the cap plate just inside the pipe wall"),
    Jack("S1", 'Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head',
         "this study (design search)", body=P2, body_len=12, base=(6, .375), cap=(4, .375), screw=ACME_1_1_2, screw_mat="ACME-LC",
         ext=3.0, nut_heavy=True, nut_len=3.0, top=("plate", 4, .75), head_len=8.0, weld=(0.1875, "E7018"), lag=LAG38,
         assumed=["1-1/2 in-4 Acme rod and heavy hex nuts priced by estimate", "mild-steel screw strength (36 ksi)"],
         notes="the 2-3/8 in nut sits directly over the pipe wall, so the cap plate is not in bending; "
               "stop collar = a 1/4 in slice of 1-1/2 in pipe welded on the bottom of the screw"),
]
# ---- low-clearance and joist builds (docs/low_clearance.md) ----
VARIANTS += [
    Jack("X1", 'Low-clearance cost build: 1"-8 all-thread in a coupling nut recessed through a 4 x 3/8 base, loose 4 x 6 head',
         "this study", screw=UNC_1, screw_mat="LCROD", recess=True, role="low", nut_len=2.75, af_nut=1.375, wrench_h=0.875, head_af=1.5,
         ext=0.875 + 3.5, base=(4, .375), top=("swivel", 4, .5), head_len=6.0, weld=(0.1875, "E7018"),
         assumed=["1 in-8 plain-finish coupling nut 2-3/4 long, 1-3/8 across flats", "low-carbon plain all-thread at 36 ksi yield",
                  "a 2 in hole about 5 in deep can be made in the ground under the pad",
                  "the loose head plate is solid (no hole for the screw end) and 1/2 in thick, so that it stays below yield when a beam out of square puts it on one edge of the wrench nut; "
                  "a 1/4 in slice of 2 in Sch 40 pipe tack-welded under it, around the wrench nut, keeps it centered"],
         notes="the nut hangs below the base plate, so only the base plate, the wrench nut and the head plate stand above the pad"),
    Jack("X2", 'Low-clearance strength build: 1-1/2"-4 Acme in two nuts recessed through a 6 x 1/2 base, loose 4 x 8 x 3/4 head',
         "this study", screw=ACME_1_1_2, screw_mat="ACME-LC", recess=True, role="low", nut_heavy=True, nut_len=3.0, wrench_h=1.5, head_af=2.375,
         ext=1.5 + 3.5, base=(6, .5), top=("swivel", 4, .75), head_len=8.0, weld=(0.25, "E7018"),
         assumed=["Acme hex nuts 2-3/8 across flats and 1-1/2 long, as the maker lists them", "mild-steel screw strength (36 ksi)",
                  "a 2-7/8 in hole about 5 in deep can be made in the ground under the pad",
                  "the loose head plate is solid and 3/4 in thick; a 1/4 in slice of 3 in Sch 40 pipe tack-welded under it, around the wrench nut, keeps it centered"],
         notes="same layout as X1 with the S1 screw: twice the lift per turn and half as much again turning capacity"),
    Jack("J1", 'Joist jack, sized to the joist: 1-1/4" pipe, 3/4"-10 all-thread, coupling nut, channel head for one 2x, lag hole each side',
         "this study", body=Pipe("1-1/4"), body_len=12, base=(4, .25), cap=(3, .25), screw=UNC_3_4, screw_mat="LCROD",
         ext=3.0, nut_len=2.25, af_nut=1.0, top=("plate", 4, .25), head_len=6.0, head_stiff=True, lugs=(2.0, 0.25, 2.125),
         weld=(0.125, "E7018"), role="joist",
         assumed=["joists 1-1/2 to 2 in thick: the 2-1/8 in channel is packed with shims",
                  "3/4 in-10 coupling nut 2-1/4 long, 1 in across flats (some are 1-1/8): check the one you buy",
                  "low-carbon plain all-thread at 36 ksi yield"],
         notes="every steel limit sits just above what 6 in of a 2x edge can take (about 5.1 kip), so nothing is carried that the joist cannot use"),
    Jack("J1-C", 'Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side',
         "this study", body=P2, body_len=12, base=(4, .375), cap=(4, .375), screw=UNC_1, screw_mat="LCROD",
         ext=3.0, nut_len=2.75, af_nut=1.375, top=("plate", 4, .375), head_len=6.0, head_stiff=True, lugs=(2.0, 0.25, 2.125),
         weld=(0.1875, "E7018"), role="joist",
         assumed=["joists 1-1/2 to 2 in thick: the 2-1/8 in channel is packed with shims", "low-carbon plain all-thread at 36 ksi yield"],
         notes="C1 with a channel head: same pipe, flat bar, rod and coupling nut, so one stock list builds both"),
]
BY_KEY = {v.key: v for v in VARIANTS}



def tall_jack(key, H_ft=8.0):
    """Tall designs at an overall height H_ft (7 to 9 ft).
    TC: cost build, a treated 4x4 post on a 1 in-8 screw foot.  TS: strength build, 2 in pipe telescoping
    in 2-1/2 in pipe with a 1-1/4 in Acme screw at the top."""
    H = H_ft * 12.0
    if key == "TC":
        j = Jack("TC", 'Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap', "this study",
                 screw=UNC_1, screw_mat="LCROD", ext=3.25, nut_len=2.75, af_nut=1.375, base=(6, .375), top=("plate", 3.5, .375),
                 post=dict(b=3.5, d=3.5, length=60.0, grade="SP No.2 2x4/4x4"), lag=LAG38,
                 assumed=["No.2 Southern Pine 4x4, pressure treated (wet-service values used)", "1 in-8 coupling nut 2-3/4 in long"])
        j.post["length"] = H - (j.height - 60.0)
        return j
    if key == "TS":
        j = Jack("TS", 'Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base', "this study",
                 body=P25, body_len=60.0, base=(8, .5), cap=(4, .5), screw=ACME_1_1_4, screw_mat="ACME-LC", ext=4.0,
                 nut_heavy=True, nut_len=2.5, top=("plate", 4, .5), head_len=8.0, guide_len=5.0, guide_slop=0.028 / 5.0,
                 weld=(0.1875, "E7018"), lag=LAG38,
                 tele=dict(inner=P2, ext=24.0, lap=18.0, pin_d=0.625, pin_grade="A307", through_outer=True, inner_len=58.0, pitch=3.0),
                 assumed=["5/8 in A307 bolt as the pin", "inner pipe 58 in long, cross holes every 3 in"])
        j.tele["ext"] = H - (j.height - 24.0)
        j.tele["lap"] = j.tele["inner_len"] - j.tele["ext"]
        if j.tele["lap"] < 12.0:
            raise ValueError("TS: less than 12 in of overlap at this height")
        return j
    raise KeyError(key)


TALL_KEYS = ("TC", "TS")
TALL_VARIANTS = [tall_jack(k, 8.0) for k in TALL_KEYS]
BY_KEY.update({v.key: v for v in TALL_VARIANTS})

# ---- rocker head (docs/head_options.md) ----
ROCKER_KEYS = ("C1", "C1A", "S1")
ROCKER_WALL = 0.875       # Sch 40 pipe wall may be 12.5 % under nominal (ASTM A53); the contact check takes the thin wall
ROCKER_FLARE = 5.0 / 16   # flare-bevel weld effective throat / radius of the round (AISC 360 Table J2.2) [AISC-FLARE]*
ROCKER_MU = dict(greased=0.16, dry=0.74)   # static friction, mild steel on mild steel [FRIC-STEEL]
ROCKER_BAR = "dry"                          # the bar is left dry: the solid model (case f11) gives it no more screw stress than greased
SLOPE_PIVOT_IN = 2.75                       # in above the beam's underside: a 5.5 in deep beam that bends turns about its mid-depth;
SLOPE_BEDS = (2, 4)                         # slope limits are rated at the lowest of the wood bed as modeled (springs) and this many times stiffer:
                                            # a solid beam is 2 to 3.5 times stiffer in turning than the springs (case f19), so 4 bounds it
SLOPE_PIVOT_BRACKET = (0.0, 5.5)            # slope limits are rated there, with the underside and the top shown beside
ROCKER_TOP = {"C1": (4.0, 6.0, 0.5), "C1A": (4.0, 6.0, 0.5), "S1": (4.0, 8.0, 0.75)}   # loose top plate: across, along the beam, thickness


def rocker_jack(key):
    """The welded-head build `key` with a rocker head added on its head plate: a lengthwise half of 1 in Sch 40 pipe
    welded across the head plate, a 1 in round bar welded under a loose top plate, the bar lying in the half pipe
    (the rocking line runs across the beam, so the top plate follows a slope along the beam)."""
    import dataclasses
    j = BY_KEY[key]
    w, L_, t_ = ROCKER_TOP[key]
    return dataclasses.replace(j, key=key + "R", title=j.title + ", with a rocker head",
                               top=("swivel", w, t_), head_len=L_,
                               rocker=dict(seat_t=j.top[2], seat_len=j.head_len, bar_d=1.0, len=3.0, pipe=Pipe("1"), end_stop=(0.375, 1.25, 0.875)),
                               assumed=list(j.assumed) + ["pin greased: dry steel on steel puts up to 4.6 times the moment into the screw"])


def rocker_weld_capacity(j: Jack):
    """Shear capacity (lb, ASD 0.3 FEXX on the throat) of the weaker pair of flare-bevel welds, bar to top plate or
    half pipe to head plate, both sides, and the effective throat used (in)."""
    r_ = j.rocker; pipe = r_["pipe"]
    thr = min(ROCKER_FLARE * r_["bar_d"] / 2, ROCKER_FLARE * pipe.OD / 2, pipe.t_nom)
    return 0.3 * ELECTRODE[j.weld[1]]["FEXX"] * thr * r_["len"] * 2, thr


def rocker_contact_yield(j: Jack):
    """First-yield load of the bar in its half pipe: Hertz line contact of a cylinder in a cylindrical seat,
    yield where the peak pressure reaches 1.67 Fy. The pipe wall is taken at ROCKER_WALL of nominal."""
    r_ = j.rocker; pipe = r_["pipe"]
    Rp, Ri = r_["bar_d"] / 2, pipe.OD / 2 - ROCKER_WALL * pipe.t_nom
    Rrel = Rp * Ri / (Ri - Rp)
    Est = E_STEEL / (2 * (1 - 0.3**2))
    return 2 * math.pi * Rrel * (1.67 * 36e3)**2 / (2 * Est) * r_["len"]


ROCKER_STOP_GAP = 1 / 16.0        # in, each end stop clear of the half pipe's end
ROCKER_VARIANTS = [rocker_jack(k) for k in ROCKER_KEYS]
BY_KEY.update({v.key: v for v in ROCKER_VARIANTS})

# ---- where each build stands (one definition; tables and the site read it) ----
STANDING = {"recommended": "recommended", "earlier": "earlier proposal, superseded", "published": "published plan, not recommended", "reference": "commercial reference"}


def standing(key):
    """(kind, words) for a build key: `recommended` (the builds of this study that the pages tell a reader to build),
    `earlier` (this study's first proposals, superseded by the cost and strength builds), `published` (plans as found:
    analyzed as the starting point, none meets all three demands of the ranking) or `reference` (a bought jack)."""
    j = BY_KEY.get(key) or next((t for t in TALL_VARIANTS if t.key == key), None)
    if j is None:
        return None
    src = j.source.lower()
    kind = ("earlier" if key.startswith("M") else "recommended") if src.startswith("this study") else ("reference" if "ellis" in src else "published")
    return kind, STANDING[kind]


LUG_LAG_OFFSET = 1.0      # in, each lug's lag hole from the middle of the lug's length, the two lugs turned end for end: 1-1/2 in lags from both sides
                          # of a 1-1/2 in joist would meet if the holes faced each other

# ---- loose channel head for the joist jacks (docs/head_options.md) ----
LOOSE_KEYS = ("J1", "J1-C")


def loose_jack(key):
    """The joist jack `key` with its channel head left loose: a standard hex nut of the screw's thread is welded round
    the screw's top, flush with its end, and the head plate with its lugs sits on that nut, kept centered by a slice of
    the body's pipe tacked under the plate. The nut is the wrench hold that stops the screw turning. The screw no longer has to bend to follow the joist; the head no longer steadies the jack."""
    import dataclasses
    j = BY_KEY[key]
    return dataclasses.replace(j, key=key + "L", title=j.title.replace("channel head", "loose channel head"),
                               top=("swivel",) + tuple(j.top[1:]), head_af=nut_af(j.screw.D, False), head_nut=nut_height(j.screw.D, False),
                               assumed=list(j.assumed) + ["the head nut's top is left dry so the screw does not turn with the jacking nut"],
                               notes="the welded build with the head left loose on a nut: see docs/head_options.md for which to use")


def loose_head_turning(j: Jack, fs=(0.10, 0.15, 0.25)):
    """Whether the screw stays still while the jacking nut is turned under load: the torque the thread puts into the
    screw per lb of load (in) at each thread friction of `torque_table`, and the torque friction on the head nut's top
    can resist per lb, dry and greased (in). The nut's top with the screw end is taken as a full disc of the
    across-flats diameter under even pressure."""
    r = (j.head_af or j.af) / 2
    thread = {f: ck.raise_torque(j.screw, 1.0, f, f, d_collar=(j.af + j.screw.D + j.hole_clear) / 2)[1] for f in fs}
    return thread, {k: 2.0 / 3.0 * mu * r for k, mu in ROCKER_MU.items()}


LOOSE_VARIANTS = [loose_jack(k) for k in LOOSE_KEYS]
BY_KEY.update({v.key: v for v in LOOSE_VARIANTS})

SITES = {
    "4x beam":            Site(name="4x beam (3.5 in wide)"),
    "2x on edge":         Site(name="2x joist or rafter on edge (1.5 in wide)",
                               beam=dict(w=1.5, d=99.0, t=7.25, grade="SP No.2 2x6/4x6")),
    "doubled 2x on edge": Site(name="doubled 2x on edge (3 in wide)",
                               beam=dict(w=3.0, d=99.0, t=7.25, grade="SP No.2 2x6/4x6")),
    "2x4 plate flat":     Site(name="2x4 wall plate, flat (3.5 in wide)",
                               beam=dict(w=3.5, d=99.0, t=1.5, grade="SP No.2 2x4/4x4")),
}


def design_site(j: Jack, **kw):
    """The support a design is rated against: one 2x on edge for the joist jacks, a 4x beam for the rest."""
    import dataclasses
    base = SITES["2x on edge"] if j.role == "joist" else Site()
    return dataclasses.replace(base, **kw)


def freestanding_allowable(j: Jack, site: Site, lean_deg, lagged=False, sf=2.5):
    """Closed-form free-standing allowable at a given lean: the load at which the rocking estimate
    tips at that lean, divided by sf, capped by the plumb allowable."""
    cap = governing(evaluate(j, site))["allowable"]
    lo, hi = 50.0, 60000.0
    if sway_tip_angle(j, site, lo, lagged=lagged)[0] < lean_deg:
        return 0.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if sway_tip_angle(j, site, mid, lagged=lagged)[0] >= lean_deg else (lo, mid)
    return min(cap, lo / sf)
