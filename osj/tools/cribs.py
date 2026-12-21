# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Cribs as built, the seat under a jack on a crib, and the bearing plate under a timber post.

The crib pieces and their layout are defined in `osj/kit.py` (`CRIBS`); this module adds the two steel plates, the hand
checks of a crib out of level and pushed sideways, and the cut list. Calculated, not tested."""
import math
from osj import kit, cost

MU_WOOD = 0.4                       # wood on wood, assumed*
TILT_DEG, SIDE_SHARE = 2.0, 0.02    # the crib taken 2 deg out of level with a side load of 2 % of the load
SEAT = dict(name="crib seat", size=(6.0, 6.0, 0.375), stock=("flat", 0.375, 6.0), cut=6.0,
            use="under any jack that stands on a crib, on a solid top layer of 4x4s")
POST_PLATE = dict(name="post bearing plate", size=(3.5, 7.5, 0.375), stock=("flat", 0.375, 4.0), cut=7.5,
                  use="between the end of a 4x4 post and the side grain of a header or sole; long way along the header")
STEEL_LB_IN3 = 0.2836


def plate_weight(p):
    a, b, t = p["size"]
    return a * b * t * STEEL_LB_IN3


def hardest_crossing_share(crib, layers, top_layer=False):
    """Share of the load on the hardest of the four crossings at the base: P/4 x (1 + offset / half the crossing spacing),
    the offset being (tan 2 deg + 0.02) x the height to the load."""
    H = (layers + (1 if top_layer else 0)) * crib.layer_t
    cc = (crib.usable_width - crib.layer_t) / 2
    return 0.25 * (1 + (math.tan(math.radians(TILT_DEG)) + SIDE_SHARE) * H / cc)


def needs_top_layer(crib, seat=SEAT):
    """True where the seat would not reach the two top pieces: the gap between them is wider than the seat less 1 in of bearing."""
    gap = crib.usable_width - 2 * crib.layer_t
    return gap > seat["size"][0] - 1.0


def side_share_to_tip(crib, layers, top_layer=False):
    """Side force / load that tips the crib about the edge of its base crossings."""
    H = (layers + (1 if top_layer else 0)) * crib.layer_t
    return (crib.usable_width / 2) / H


def pieces(crib, layers, top_layer=False):
    """Cut list: (count, nominal, length in, what)."""
    out = [(crib.base.n, crib.base.size, crib.base.length, "base boards"), (crib.per_layer * layers, crib.piece, crib.length, "crib pieces")]
    if top_layer:
        out.append((3, crib.piece, crib.length, "solid top layer"))
    return out


def lumber_cost(cut):
    """Sticks to buy for a cut list and their price: [(nominal, sticks, stick length in, $ each, tag)], total $.
    Pieces are cut from the listed stick that wastes least; a kerf between pieces."""
    out, total = [], 0.0
    for nom in sorted({c[1] for c in cut}):
        lens = sorted([c[2] for c in cut if c[1] == nom for _ in range(c[0])], reverse=True)
        if nom not in cost.LUMBER:
            out.append((nom, None, None, None, None)); continue
        best = None
        for L, price, _status, tag in cost.LUMBER[nom]:
            n, room = 0, []
            for x in lens:                                   # first fit
                for i, r in enumerate(room):
                    if r >= x:
                        room[i] = r - x - cost.KERF; break
                else:
                    n += 1; room.append(L - x - cost.KERF)
            if best is None or n * price < best[1] * best[3]:
                best = (nom, n, L, price, tag)
        out.append(best); total += best[1] * best[3]
    return out, total


KNEE_STIFFNESS = 0.10    # a push curve's knee: the first point where its slope is under this share of its starting slope


def push_knee(travel, force):
    """Where a sideways push stops being stiff: (travel, force) at the first point whose tangent stiffness is below
    KNEE_STIFFNESS of the starting stiffness, or None if the curve never gets there. Past the knee the crib is rocking or
    sliding; force that builds up later in a model with elastic wood is not resistance to count on."""
    import numpy as np
    x, f = np.asarray(travel, float), np.asarray(force, float)
    if len(x) < 5:
        return None
    k0 = f[3] / x[3]; k = np.gradient(f, x)
    for j in range(2, len(x)):
        if k[j] < KNEE_STIFFNESS * k0:
            return float(x[j]), float(f[j])
    return None


def push_readings(tables_dir, push_table, checks_table=None):
    """One row per push from results/tables: for each crib the longest push at the finest mesh, then every check run
    (softer holding springs, pushed across the base layer's pieces), each with its knee and its end."""
    import pandas as pd, pathlib
    rows = []
    if not len(push_table):
        return pd.DataFrame(rows)
    main = [g.sort_values(["push_in", "mesh_h_in"], ascending=[False, True]).iloc[0] for _, g in push_table.groupby(["crib", "layers"], sort=False)]
    chk = [r for _, r in checks_table.iterrows()] if checks_table is not None and len(checks_table) else []
    for r in main + chk:
        c, n = r.crib, int(r.layers)
        spr, dof = float(r.get("spring_lb_in", 5.0)), int(r.get("push_dof", 1))
        var = "" if "spring_lb_in" not in r.index else f"_k{spr:g}_d{dof}".replace(".", "p") + ("" if float(r.load_lb) == 6080.0 else f"_lb{int(r.load_lb)}")
        own = "own_weight" in r.index and r.get("own_weight") == 1
        var += "_g" if own else ""
        var += "_dyn" if r.get("solve", "") == "dynamic" else ""
        cm = r.get("crossing_mesh_in", float("nan"))
        var += f"_cr{cm:g}".replace(".", "p") if pd.notna(cm) and abs(cm - r.mesh_h_in) > 1e-9 else ""
        cp = r.get("crush_psi", float("nan"))
        var += f"_crush{int(round(cp))}" if pd.notna(cp) and cp else ""
        nm = f"crib_push_curve_{c.split()[0]}_{n}_{int(round(r.mesh_h_in * 1000))}"
        cand = ([pathlib.Path(tables_dir) / (f"{nm}_{r.push_in:g}".replace("_0.", "_0p") + var + ".csv")] if var else
                [pathlib.Path(tables_dir) / f"{nm}_{r.push_in:g}.csv".replace("_0.", "_0p"), pathlib.Path(tables_dir) / f"{nm}.csv"])
        f = next((p for p in cand if p.exists()), None)
        kn = None
        if f is not None and float(r.travel_end_in) >= MIN_PUSH_TRAVEL:   # a push that never got going has no knee: its first points are solver noise
            d = pd.read_csv(f); kn = push_knee(d.travel_in, d.side_force_lb)
        tip_h = r.hand_tip_share * r.height_to_load_in                 # half-width the hand check tips about, in
        rows.append(dict(spring_lb_in=spr, crib=c, layers=int(n), run=("along the base pieces" if dof == 1 else "across the base pieces") + (", with the pieces' own weight" if own else "") + (", dynamic solve" if "_dyn" in var else "") + (", finer crossings" if "_cr" in var.replace("_crush", "") else "") + (f", wood crushing at {cp:,.0f} psi" if "_crush" in var else "") + ("" if spr == 5.0 else f", springs {spr:g} lb/in") + ("" if float(r.load_lb) == 6080.0 else f", load {float(r.load_lb):,.0f} lb"), mesh_h_in=r.mesh_h_in, load_lb=r.load_lb, push_in=r.push_in, travel_end_in=r.travel_end_in, solver_rung=r.solver_rung,
                         hand_slide_share=r.hand_slide_share, hand_tip_share=r.hand_tip_share,
                         hand_unload_share=round((tip_h - 1.75) / r.height_to_load_in, 3),       # the windward crossings unload: lever to the crossings' centres, not their outer edge
                         knee_travel_in=None if kn is None else round(kn[0], 3), knee_share=None if kn is None else round(kn[1] / r.load_lb, 3),
                         hand_tip_at_knee_travel=None if kn is None else round((tip_h - kn[0]) / r.height_to_load_in, 3),
                         end_share=r.side_share_end, ran_to_end=bool(abs(r.travel_end_in - r.push_in) < 1e-6)))
    return pd.DataFrame(rows)


MIN_PUSH_TRAVEL = 0.02          # in, a push that stopped short of this travel is kept as a row and gives no reading
WOOD_PCF = 36.0                 # lb/ft3, treated Southern Pine in service, for the pieces' own weight in the push model (a round figure*)
HOLD_SPRING = 5.0               # lb/in, the standard stiffness of the springs that hold loose pieces in the push model (case f17)


def side_ratio(readings, crib, layers):
    """Solid knee / hand figure to rate a crib's side force with, capped at 1, and where it came from.
    A crib with its own push reading uses it. One without (the push did not reach a knee, or was not run) takes the
    reading of another crib with the same number of layers if there is one, else the lowest ratio read: the ratio
    falls as a crib gets more slender, and the short crib is the most slender for its layers."""
    if readings is None or not len(readings) or "knee_share" not in readings:
        return 1.0, "no solid reading"
    r = readings.copy()
    stalled = r.knee_share.isna() & ~r.ran_to_end.astype(bool) & (r.travel_end_in >= MIN_PUSH_TRAVEL)
    r["lift_off"] = stalled                                     # a push that stalled where the windward crossings unload: its side share there is the tipping onset, a lower bound (2026-12-17)
    r.loc[stalled, "knee_share"] = r.loc[stalled, "end_share"]
    r = r.dropna(subset=["knee_share"])
    if not len(r):
        return 1.0, "no solid reading"
    r = r[~r.run.str.contains("wood crushing")] if "run" in r else r   # pushes with crushing wood check the rigid-piece model (T14); the build table takes the lower of that model and this ratio
    if not len(r):
        return 1.0, "no solid reading"
    if "spring_lb_in" in r:                                     # a push held by stiffer springs than the standard ones is not rated on: the springs' own force grows with the push
        r = r[r.spring_lb_in <= HOLD_SPRING]
        if not len(r):
            return 1.0, "no solid reading"
    r["ratio"] = (r.knee_share / r[["hand_tip_share", "hand_slide_share"]].min(axis=1)).clip(upper=1.0)
    own = r[(r.crib == crib) & (r.layers == layers)]
    if len(own):
        w = own.sort_values("ratio").iloc[0]
        return float(own.ratio.min()), ("solid model of this crib, tipping onset (windward crossings unload; a lower bound)" if w.lift_off else "solid model of this crib") + (f", lowest of {len(own)} pushes" if len(own) > 1 else "")
    same = r[r.layers == layers]
    if len(same):
        w = same.sort_values("ratio").iloc[0]
        return float(same.ratio.min()), f"solid model of the {w.crib} with the same layers" + (", tipping onset (a lower bound)" if w.lift_off else "")
    return float(r.ratio.min()), "lowest ratio of the cribs pushed"


# ---- a crib as rigid pieces on no-tension bearing strips, pushed sideways (a second method beside solid case f17) ----
BLOCK_HARDEN = 0.02             # slope of the bearing law past crushing, as a share of its elastic slope (wood across the grain keeps climbing slowly as it crushes; assumed*)
BLOCK_POINTS = 24               # stations across each bearing strip
BLOCK_AT_ALLOWED = "crushing, at the load allowed"   # label of the rigid-piece run the build table's side force is capped by (T14_crib_blocks.py)


def block_push(crib, layers, P, travel, *, fc=None, mu=MU_WOOD, k=None, top_layer=True, hold=HOLD_SPRING, steps=200, weight=False):
    """Side force against travel for a crib seen in the plane of the push, each piece a rigid body: layers running along
    the push are one beam (the two pieces move alike), layers running across it are two (or, for a solid top layer, three)
    square blocks. Every crossing is a strip of springs that only push (two crossings deep; the base layer bears on the base
    boards over its pieces' whole length): stiffness k (psi per in of squeeze), flat at the
    crushing stress fc except for BLOCK_HARDEN (fc None: no crushing), with friction mu. The load P sits on the middle of
    the top body and is pushed sideways by `travel`; the bodies turn and slide by their true rotations, so the load's lean
    is in the answer. Each body is also held by a spring `hold` (lb/in, as in the solid model). Returns a list of
    (travel, side force / P, share of P on the windward strip of the base)."""
    import numpy as np
    from ..kit import ACTUAL
    from ..data import E_perp, WOOD, CM_WET
    t = crib.layer_t; w = ACTUAL[crib.piece][1]; cc = (crib.usable_width - w) / 2; depth = 2 * w        # two crossings deep at each strip
    k = k if k is not None else E_perp(WOOD["SP No.2 2x4/4x4"]["E"] * CM_WET["E"]) / t
    bodies = []                                                    # (x center, z center, half width) bottom up; the base boards are the ground
    for i in range(layers):
        z = (i + 0.5) * t
        bodies += [(xc, z, w / 2) for xc in (-cc, cc)] if i % 2 == 0 else [(0.0, z, crib.length / 2)]
    if top_layer:
        z = (layers + 0.5) * t
        if layers % 2 == 0:                                        # the top layer crosses a layer of beams: three blocks tied by the seat and the load, taken as one body
            bodies.append((0.0, z, cc + w / 2))
            top_strips = [(-cc - w / 2, -cc + w / 2), (-w / 2, w / 2), (cc - w / 2, cc + w / 2)]
        else:
            bodies.append((0.0, z, crib.length / 2)); top_strips = None
    else:
        top_strips = None
    nb = len(bodies); X0 = np.array([[b[0], b[1]] for b in bodies]); HW = np.array([b[2] for b in bodies])
    pairs = []                                                     # (lower index or -1 for the ground, upper index, strip x0, x1 in the reference position, z of the interface)
    for j, (xc, z, hw) in enumerate(bodies):
        zb = z - t / 2
        lows = [-1] if zb < 1e-9 else [i for i, b in enumerate(bodies) if abs(b[1] + t / 2 - zb) < 1e-9]
        for i in lows:
            lo, hi = (-1e9, 1e9) if i < 0 else (bodies[i][0] - bodies[i][2], bodies[i][0] + bodies[i][2])
            segs = top_strips if (top_strips and j == nb - 1) else [(xc - hw, xc + hw)]
            for a, b in segs:
                a, b = max(a, lo), min(b, hi)
                if b - a > 1e-9:
                    pairs.append((i, j, a, b, zb))
    xi = [np.linspace(a, b, BLOCK_POINTS + 1)[:-1] + (b - a) / BLOCK_POINTS / 2 for _, _, a, b, _ in pairs]
    depth0 = min(crib.length, crib.base.width)        # the base layer's pieces bear on the base boards over their whole length
    dA = [np.full(BLOCK_POINTS, (b - a) / BLOCK_POINTS * (depth0 if i < 0 else depth)) for i, _, a, b, _ in pairs]
    one = w * t * crib.length * WOOD_PCF / 1728.0                  # lb, one piece
    W = np.array([(one if hw < cc else 3 * one if hw < crib.length / 2 - 1e-9 else 2 * one) for _, _, hw in bodies]) if weight else np.zeros(nb)
    kt = k                                                         # stick stiffness of the friction
    KP = 1.0e6                                                     # lb/in, the spring that drives the load point sideways
    top = nb - 1; load_local = np.array([0.0, t / 2])

    npair = len(pairs); LI = np.array([nb if i < 0 else i for i, *_ in pairs]); UI = np.array([j for _, j, *_ in pairs])
    XI = np.array(xi); DA = np.array(dA); LX = XI - np.array([bodies[j][0] for j in UI])[:, None]       # points on each upper body's underside, in its own frame
    X0e = np.vstack([X0, [0.0, 0.0]]); TL = np.where(LI == nb, 0.0, t / 2)[:, None]; HWl = np.where(LI == nb, 1e9, np.append(HW, 1e9)[LI])[:, None]
    WIND = (LI == nb) & (np.array([bodies[j][0] for j in UI]) < 0)

    def forces(q, hist, ut, commit=False):
        Q = np.vstack([q.reshape(nb, 3), np.zeros(3)]); c = X0e + Q[:, :2]; th = Q[:, 2]
        cu, cl = c[UI], c[LI]; cu_, su_ = np.cos(th[UI])[:, None], np.sin(th[UI])[:, None]; cl_, sl_ = np.cos(th[LI])[:, None], np.sin(th[LI])[:, None]
        px = cu[:, :1] + cu_ * LX + su_ * t / 2; pz = cu[:, 1:] + su_ * LX - cu_ * t / 2
        dx, dz = px - cl[:, :1], pz - cl[:, 1:]
        s_loc = cl_ * dx + sl_ * dz; gap = -sl_ * dx + cl_ * dz - TL; on = np.abs(s_loc) <= HWl + 1e-9
        sq = np.where(on, np.maximum(-gap, 0.0), 0.0)
        p = k * sq if fc is None else np.where(k * sq <= fc, k * sq, fc + BLOCK_HARDEN * k * (sq - fc / k))
        tau = np.clip(hist[1] + kt * (s_loc - hist[0]), -mu * p, mu * p)
        fx = (-p * sl_ - tau * cl_) * DA; fz = (p * cl_ - tau * sl_) * DA                            # on the upper body
        Rb = np.zeros((nb + 1, 3))
        np.add.at(Rb, UI, np.stack([fx.sum(1), fz.sum(1), ((px - cu[:, :1]) * fz - (pz - cu[:, 1:]) * fx).sum(1)], 1))
        np.add.at(Rb, LI, -np.stack([fx.sum(1), fz.sum(1), ((px - cl[:, :1]) * fz - (pz - cl[:, 1:]) * fx).sum(1)], 1))
        Rb = Rb[:nb] - hold * Q[:nb]; Rb[:, 1] -= W
        ct, st = np.cos(th[top]), np.sin(th[top]); ax, az = -st * t / 2, ct * t / 2                    # the load point: the middle of the top body's top face
        H = KP * (ut - (c[top, 0] + ax - X0[top, 0]))
        Rb[top] += [H, -P, ax * (-P) - az * H]
        R = Rb.ravel()
        return (R, (s_loc.copy(), tau.copy()), H, float((p * DA)[WIND].sum())) if commit else R

    def solve(q, hist, ut):
        for it in range(60):
            R = forces(q, hist, ut)
            if np.max(np.abs(R)) < 1e-3 * max(P, 1.0) * 1e-2:
                return q, True
            J = np.empty((3 * nb, 3 * nb)); e = 1e-7
            for m in range(3 * nb):
                dq = q.copy(); dq[m] += e; J[:, m] = (forces(dq, hist, ut) - R) / e
            try:
                d = np.linalg.solve(J, -R)
            except np.linalg.LinAlgError:
                return q, False
            a = 1.0; r0 = np.linalg.norm(R)
            while a > 1e-3 and np.linalg.norm(forces(q + a * d, hist, ut)) > r0 * (1 - 1e-4 * a):
                a /= 2
            q = q + a * d
        return q, False

    q = np.zeros(3 * nb); hist = (XI - np.where(LI == nb, 0.0, np.append(X0[:, 0], 0.0)[LI])[:, None], np.zeros_like(XI))
    Pfull = P; out = []
    for i, b in enumerate(bodies):                                 # start with every strip slightly squeezed, so the first solve has a stiffness
        q[3 * i + 1] = -1e-3 * round((b[1] + t / 2) / t)
    for frac in np.linspace(0.1, 1.0, 10):                         # the load first, in ten parts
        P = Pfull * frac; q, ok = solve(q, hist, 0.0)
        R, hist, H, bw = forces(q, hist, 0.0, commit=True)
    P = Pfull; ut = 0.0; du = travel / steps
    while ut < travel - 1e-12:
        q1, ok = solve(q.copy(), hist, ut + du)
        if not ok:
            if du < travel / steps / 64:
                break
            du /= 2; continue
        ut += du; q = q1
        R, hist, H, bw = forces(q, hist, ut, commit=True)
        out.append((ut, H / Pfull, bw / Pfull))
        du = min(du * 1.5, travel / steps)
    return out
