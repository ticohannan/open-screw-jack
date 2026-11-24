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
    weld: tuple = (0.1875, "E6011")
    hole_clear: float = 0.0625
    tele: dict = None                     # telescoping body
    post: dict = None                     # timber post column
    assumed: list = field(default_factory=list)
    notes: str = ""

    # ---- derived geometry -------------------------------------------------
    @property
    def af(self): return nut_af(self.screw.D, self.nut_heavy)
    @property
    def nut_h(self): return self.nut_len or nut_height(self.screw.D, self.nut_heavy)
    @property
    def h_screw(self): return self.nut_h + self.ext          # nut seat to underside of head
    @property
    def Fy_s(self): return STEEL[self.screw_mat]["Fy"]
    @property
    def Fu_s(self): return STEEL[self.screw_mat]["Fu"]
    @property
    def body_total(self):
        return self.body_len + (self.tele["ext"] if self.tele else 0.0)
    @property
    def height(self):
        h = self.base[1] + (self.body_total + self.cap[1] if self.body else 0) + self.h_screw
        h += self.top[2] if self.top[0] != "nut" else self.nut_h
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
    attach = j.af if kind == "swivel" else j.screw.D
    if j.post:                                   # post end bears directly
        bb, dd = j.post["b"], j.post["d"]
        return bb, dd
    be = eff_plate(b, t, attach, fp)
    return be, be


def base_footprint(j: Jack, fp):
    b, t = j.base
    attach = j.body.OD if j.body else j.screw.D
    be = eff_plate(b, t, attach, fp)
    return be, be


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
        add("weld: pipe to plates (fillet all round, no end bearing assumed)",
            ck.fillet_weld(w_eff, math.pi * j.body.OD, ELECTRODE[el]["FEXX"]), 2.00,
            f"{w_eff:.3f} in effective leg, {el}")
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
        add("base: bearing on wood block (side grain)", FC_PERP_MEAN_FACTOR * fpb * w_ * d_, None,
            f"effective footprint {w_:.2f} x {d_:.2f} in (plate {j.base[0]} x {j.base[1]})",
            allowable=fpb * ck.bearing_area_factor(max(w_, d_)) * w_ * d_, kind="wood")
    head = site.header or site.beam
    fpt = site.fc_perp(head["grade"])
    tw, td = top_footprint(j, fpt)
    w_, d_ = min(tw, head["w"]), min(td, head["d"])
    add("top: bearing on wood (side grain)", FC_PERP_MEAN_FACTOR * fpt * w_ * d_, None,
        f"effective footprint {w_:.2f} x {d_:.2f} in ({j.top[0]} {j.top[1]} x {j.top[2]})",
        allowable=fpt * ck.bearing_area_factor(max(w_, d_)) * w_ * d_, kind="wood")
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
    L.append(dict(type="rigid", name="base plate", L=j.base[1]))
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
    if j.top[0] == "swivel":
        L.append(dict(type="hinge", name="swivel"))
    if not j.post:
        L.append(dict(type="rigid", name="top plate", L=(j.top[2] if j.top[0] != "nut" else 0.01)))
    wood_iface("head/" + ("header" if site.header else "beam"), min(tw, head["w"]), min(td, head["d"]), [head])
    if site.header:
        L.append(dict(type="rigid", name="header", L=site.header["t"]))
        wood_iface("header/beam", min(site.header["w"], site.beam["w"]), min(site.header["d"], site.beam["d"]),
                   [site.header, site.beam])
    return L


def sway_tip_angle(j: Jack, site: Site, P, crush="mean"):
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
    used = kink * (Htot - z_kink)
    return max(math.degrees(math.atan((best[0] - used) / Htot)), 0.0), best[1]


# ------------------------------ registry ------------------------------------
UNC_3_8 = Thread(0.375, 16); UNC_3_4 = Thread(0.75, 10); UNC_1 = Thread(1.0, 8)
UNC_1_1_4 = Thread(1.25, 7); ACME_1 = Thread(1.0, 5, "ACME"); ACME_1_1_4 = Thread(1.25, 5, "ACME")
ACME_1_1_2 = Thread(1.5, 4, "ACME")
P2, P25, P3, P075 = Pipe("2"), Pipe("2-1/2"), Pipe("3"), Pipe("3/4")

VARIANTS = [
    Jack("D1-A", 'Welded pipe jack, minimum build: 2" pipe, 3 x 1/4 plates, 1"-8 bolt',
         "Mother Earth News", body=P2, body_len=12, base=(3, .25), cap=(3, .25), screw=UNC_1, ext=4.0,
         top=("plate", 3, .25), assumed=["1\"-8 UNC taken for the article's '10 threads per inch'",
                                        "A307 hex bolt", "12 in pipe", "3/16 fillet, E6011"]),
    Jack("D1-B", 'Welded pipe jack, heavy build: 2" pipe, 4 x 1/2 plates, 1"-8 bolt',
         "Mother Earth News", body=P2, body_len=12, base=(4, .5), cap=(4, .5), screw=UNC_1, ext=4.0,
         top=("plate", 4, .5), assumed=["1\"-8 UNC", "A307 hex bolt", "12 in pipe"]),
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
         guide_len=5.0, weld=(0.1875, "E7018"),
         notes='guide sleeve = 5 in of 1-1/4" Sch 80 pipe (ID 1.278) welded under the cap plate'),
    Jack("M1-F", 'Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate',
         "this study", body=P3, body_len=12, base=(6, .5), cap=(4.5, .5), screw=ACME_1_1_4,
         screw_mat="ACME-LC", ext=5.0, nut_heavy=True, nut_len=1.25, top=("plate", 5, .5),
         guide_len=5.0, weld=(0.1875, "E7018")),
    Jack("M1-H", 'Proposed: as M1-F with a 4 x 8 x 3/4 head plate laid along the beam',
         "this study", body=P3, body_len=12, base=(6, .5), cap=(4.5, .5), screw=ACME_1_1_4,
         screw_mat="ACME-LC", ext=5.0, nut_heavy=True, nut_len=1.25, top=("plate", 8, .75),
         guide_len=5.0, weld=(0.1875, "E7018"),
         notes="head plate 4 in across the beam, 8 in along it; the beam's 3.5 in width limits the bearing width"),
    Jack("M2", 'Proposed retrofit of an existing D1 jack: add a 6 x 1/2 base and a welded 4 x 1/2 head plate, hold-only',
         "this study", body=P2, body_len=12, base=(6, .5), cap=(4, .5), screw=UNC_1, ext=3.0,
         top=("plate", 4, .5), guide_len=0.0, weld=(0.1875, "E7018"),
         notes="hold-only screw: lift with a bottle jack, then run the nut up; keep 3 in or less of screw exposed"),
]
BY_KEY = {v.key: v for v in VARIANTS}
