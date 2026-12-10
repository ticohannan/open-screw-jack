# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""What is holding each body of a CalculiX contact model, and which body is moving as a block (docs/diagnose.md).

Reads a run folder as CalculiX left it: the .inp (mesh, sets, supports, springs, contact pairs), the .sta and .cvg
(how the solve went) and the .frd (displacements). Nothing here needs the script that wrote the model, so it works
on any CalculiX job with solid elements.

Four readings:
  census       before or after a run: the bodies (connected pieces of mesh), and for each what holds it
               (fixed nodes, ties, contact pairs, springs). A body held by nothing, or only by friction and springs, is named.
  convergence  where the solve stopped and how: increments, cutbacks, the swing in the contact count, the residual.
  motion       per body, the rigid motion (shift and turn) fitted to its displacements, beside what is left over
               (its deformation). A body whose shift dwarfs its deformation is riding on its supports, not straining.
  springs      the force in the holding springs as a share of the applied load. A helper that carries load is not a helper.
`verdict` puts them together in words. Lengths and forces are in the model's own units."""
import pathlib, re, math
import numpy as np

SOLID = {"C3D4": 4, "C3D10": 10, "C3D8": 8, "C3D20": 20, "C3D6": 6, "C3D15": 15, "C3D8R": 8, "C3D20R": 20, "C3D8I": 8}
BLOCK_SHIFT = 10.0          # a body is "moving as a block" when its rigid shift is this many times its own deformation ...
BLOCK_SHARE = 0.25          # ... and at least this share of the largest displacement in the model ...
BLOCK_SIZE = 1.0e-3         # ... and at least this share of the body's own size (an elastic contact always lets a body settle a little)
WILD = 10.0                 # displacements larger than this many times the model's size are not an answer
SPRING_SHARE = 0.02         # holding springs carrying more than this share of the applied load are doing structural work
SWING = 0.10                # contact count moving by more than this share over the last iterations: contact is chattering


def _ints(line):
    return [int(v) for v in line.replace(",", " ").split() if v.strip()]


def parse_inp(path):
    """A CalculiX deck -> dict: xyz {node: (x, y, z)}, solids {elset: [(eid, [nodes])]}, springs [(node, elset)],
    spring_k {elset: (dof, k)}, nsets {name: [nodes]}, elsets {name: [eids]}, fixed {node: set(dofs)},
    surfaces {name: [(eid, face)]}, pairs [(slave, master)], ties [(slave, master)], cload [(node, dof, value)]."""
    d = dict(xyz={}, solids={}, springs=[], spring_k={}, nsets={}, elsets={}, fixed={}, surfaces={}, pairs=[], ties=[], cload=[], mu=None)
    key, par, pend = "", {}, []
    lines = pathlib.Path(path).read_text(errors="ignore").splitlines()
    for raw in lines:
        ln = raw.strip()
        if not ln or ln.startswith("**"):
            continue
        if ln.startswith("*"):
            parts = [p.strip() for p in ln.split(",")]
            key = parts[0].upper(); par = {}
            for p in parts[1:]:
                k, _, v = p.partition("="); par[k.strip().upper()] = v.strip()
            pend = []
            continue
        if key == "*NODE":
            v = ln.split(","); d["xyz"][int(v[0])] = tuple(float(t) for t in v[1:4])
        elif key == "*ELEMENT":
            typ = par.get("TYPE", "").upper(); es = par.get("ELSET", "")
            vals = pend + _ints(ln)
            if typ in SOLID:
                if ln.endswith(","):
                    pend = vals; continue
                pend = []
                d["solids"].setdefault(es, []).append((vals[0], vals[1:1 + SOLID[typ]])); d["elsets"].setdefault(es, []).append(vals[0])
            elif typ.startswith("SPRING1"):
                d["springs"].append((vals[1], es))
            elif typ.startswith("SPRING"):
                d["springs"].append((vals[1], es)); d["springs"].append((vals[2], es)) if len(vals) > 2 else None
        elif key == "*SPRING":
            v = [t.strip() for t in ln.split(",") if t.strip()]
            es = par.get("ELSET", "")
            if es not in d["spring_k"]:
                d["spring_k"][es] = [None, None]
            if d["spring_k"][es][0] is None and len(v) <= 2 and all(re.fullmatch(r"\d+", t) for t in v):
                d["spring_k"][es][0] = int(v[0])
            else:
                d["spring_k"][es][1] = float(v[0])
        elif key == "*NSET":
            nm = par.get("NSET", "")
            for t in ln.replace(",", " ").split():
                if re.fullmatch(r"\d+", t):
                    d["nsets"].setdefault(nm, []).append(int(t))
                elif t.upper() in d["nsets"]:
                    d["nsets"].setdefault(nm, []).extend(d["nsets"][t.upper()])
        elif key == "*ELSET":
            d["elsets"].setdefault(par.get("ELSET", ""), []).extend(int(t) for t in ln.replace(",", " ").split() if re.fullmatch(r"\d+", t))
        elif key == "*BOUNDARY":
            v = [t.strip() for t in ln.split(",")]
            if len(v) >= 2 and v[1]:
                d1 = int(v[1]); d2 = int(v[2]) if len(v) > 2 and v[2] else d1
                nodes = [int(v[0])] if re.fullmatch(r"\d+", v[0]) else d["nsets"].get(v[0], d["nsets"].get(v[0].upper(), []))
                if v[0].upper() == "NALL":
                    nodes = list(d["xyz"])
                for n in nodes:
                    d["fixed"].setdefault(n, set()).update(range(d1, d2 + 1))
        elif key == "*SURFACE":
            nm = par.get("NAME", ""); v = [t.strip() for t in ln.split(",")]
            if len(v) >= 2 and re.fullmatch(r"\d+", v[0]):
                d["surfaces"].setdefault(nm, []).append((int(v[0]), v[1]))
            elif v[0]:
                for e in d["elsets"].get(v[0], []):
                    d["surfaces"].setdefault(nm, []).append((e, v[1] if len(v) > 1 else ""))
        elif key == "*CONTACT PAIR":
            v = [t.strip() for t in ln.split(",")]; d["pairs"].append((v[0], v[1]))
        elif key == "*TIE":
            v = [t.strip() for t in ln.split(",")]; d["ties"].append((v[0], v[1]))
        elif key == "*CLOAD":
            v = [t.strip() for t in ln.split(",")]
            nodes = [int(v[0])] if re.fullmatch(r"\d+", v[0]) else d["nsets"].get(v[0], [])
            for n in nodes:
                d["cload"].append((n, int(v[1]), float(v[2])))
        elif key == "*FRICTION":
            d["mu"] = float(ln.split(",")[0])
    return d


def bodies(deck):
    """Connected pieces of the solid mesh. Returns (body_of_node {node: b}, info [dict(body, elset, nodes, elements, center, size)]),
    largest first."""
    par = {}
    def find(a):
        while par.setdefault(a, a) != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    el_of = {}
    for es, els in deck["solids"].items():
        for eid, nn in els:
            r = find(nn[0]); el_of[eid] = (es, nn[0])
            for n in nn[1:]:
                par[find(n)] = r
    roots = {}
    for n in list(par):
        roots.setdefault(find(n), []).append(n)
    order = sorted(roots, key=lambda r: -len(roots[r])); num = {r: i + 1 for i, r in enumerate(order)}
    body_of = {n: num[find(n)] for n in par}
    cnt = {}; ese = {}
    for eid, (es, n0) in el_of.items():
        b = body_of[n0]; cnt[b] = cnt.get(b, 0) + 1; ese.setdefault(b, {}); ese[b][es] = ese[b].get(es, 0) + 1
    info = []
    for r in order:
        b = num[r]; X = np.array([deck["xyz"][n] for n in roots[r]])
        info.append(dict(body=b, elset=max(ese[b], key=ese[b].get), nodes=len(roots[r]), elements=cnt.get(b, 0),
                         center=tuple(np.round(X.mean(0), 3)), size=tuple(np.round(X.max(0) - X.min(0), 3))))
    deck["_el_body"] = {eid: body_of[n0] for eid, (es, n0) in el_of.items()}
    return body_of, info


def census(deck):
    """What holds each body. Rows: body, elset, nodes, center, size, fixed_dofs (which of 1 2 3 have a fixed node),
    fixed_nodes, tied_to, contact_with (bodies it meets in a contact pair), springs (count), spring_k (sum, by dof), held (words)."""
    body_of, info = bodies(deck); eb = deck["_el_body"]
    sb = {nm: sorted({eb[e] for e, f in fs if e in eb}) for nm, fs in deck["surfaces"].items()}
    rows = []
    for inf in info:
        b = inf["body"]
        fx = {}; nf = 0
        for n, dofs in deck["fixed"].items():
            if body_of.get(n) == b:
                nf += 1
                for dd in dofs:
                    if dd <= 3:
                        fx[dd] = fx.get(dd, 0) + 1
        con = sorted({o for s, m in deck["pairs"] if b in sb.get(s, []) + sb.get(m, []) for o in sb.get(s, []) + sb.get(m, []) if o != b})
        tie = sorted({o for s, m in deck["ties"] if b in sb.get(s, []) + sb.get(m, []) for o in sb.get(s, []) + sb.get(m, []) if o != b})
        selfc = any(b in sb.get(s, []) and b in sb.get(m, []) for s, m in deck["pairs"])
        sp = {}
        for n, es in deck["springs"]:
            if body_of.get(n) == b:
                dof, k = deck["spring_k"].get(es, (None, None)); sp[dof] = sp.get(dof, 0.0) + (k or 0.0)
        nsp = sum(1 for n, es in deck["springs"] if body_of.get(n) == b)
        if len(fx) == 3 and nf >= 3:
            held = "fixed"
        elif fx:
            held = "fixed in " + ", ".join("xyz"[k - 1] for k in sorted(fx)) + " only" + ("; the rest through contact" if con else "") + (" and springs" if sp else "")
        elif tie:
            held = "tied to body " + ", ".join(str(t) for t in tie)
        elif con and sp:
            held = "contact and holding springs only"
        elif con:
            held = "contact only: friction is all that stops it sliding"
        elif sp:
            held = "holding springs only"
        else:
            held = "NOTHING: not fixed, tied, in contact or sprung"
        rows.append(dict(**{k: inf[k] for k in ("body", "elset", "nodes", "elements", "center", "size")}, fixed_dofs="".join("xyz"[k - 1] for k in sorted(fx)), fixed_nodes=nf,
                         tied_to=" ".join(str(t) for t in tie), contact_with=" ".join(str(t) for t in con) + (" (itself)" if selfc else ""), springs=nsp,
                         spring_k=" ".join(f"{'xyz'[k - 1] if k else '?'}:{v:g}" for k, v in sorted(sp.items(), key=lambda t: t[0] or 0)), held=held))
    return rows


def read_sta(path):
    """Increments from a .sta file: list of dict(step, inc, att, iters, total, step_time, inc_time)."""
    out = []
    for ln in pathlib.Path(path).read_text(errors="ignore").splitlines():
        v = ln.split()
        if len(v) >= 7 and v[0].isdigit() and v[1].isdigit():
            try:
                out.append(dict(step=int(v[0]), inc=int(v[1]), att=int(re.sub(r"\D", "", v[2]) or 1), iters=int(v[3]), total=float(v[4]), step_time=float(v[5]), inc_time=float(v[6])))
            except ValueError:
                pass
    return out


def read_cvg(path):
    """Iterations from a .cvg file: array of (step, inc, att, iter, contact elements, residual force %, correction %)."""
    out = []
    for ln in pathlib.Path(path).read_text(errors="ignore").splitlines():
        v = ln.split()
        if len(v) >= 7 and v[0].isdigit() and v[1].isdigit() and v[3].isdigit():
            try:
                out.append((int(v[0]), int(v[1]), int(re.sub(r"\D", "", v[2]) or 1), int(v[3]), int(v[4]), float(v[5]), float(v[6])))
            except ValueError:
                pass
    return np.array(out, float) if out else np.zeros((0, 7))


def convergence(folder, job=None, tail=12):
    """How the solve went. Returns a dict: increments, last step and step time, cutbacks (attempts beyond the first),
    first and last increment size, and over the last `tail` iterations the contact count's swing and the largest residual."""
    folder = pathlib.Path(folder); job = job or folder.name
    sta = read_sta(folder / f"{job}.sta") if (folder / f"{job}.sta").exists() else []
    cvg = read_cvg(folder / f"{job}.cvg") if (folder / f"{job}.cvg").exists() else np.zeros((0, 7))
    r = dict(increments=len(sta), last_step=sta[-1]["step"] if sta else 0, step_time=sta[-1]["step_time"] if sta else 0.0,
             cutbacks=sum(max(0, s["att"] - 1) for s in sta), first_inc=sta[0]["inc_time"] if sta else float("nan"), last_inc=sta[-1]["inc_time"] if sta else float("nan"),
             iterations=len(cvg), contact_last=float("nan"), contact_swing=float("nan"), residual_last_max=float("nan"), unfinished_iterations=0)
    if len(cvg):
        t = cvg[-tail:]; c = t[:, 4]
        r["contact_last"] = float(c[-1]); r["contact_swing"] = float((c.max() - c.min()) / max(1.0, c.max())); r["residual_last_max"] = float(t[:, 5].max())
        if sta:                                             # iterations after the last converged increment: the attempt that died
            ls, li = sta[-1]["step"], sta[-1]["inc"]
            r["unfinished_iterations"] = int(((cvg[:, 0] > ls) | ((cvg[:, 0] == ls) & (cvg[:, 1] > li))).sum())
        else:
            r["unfinished_iterations"] = len(cvg)
    return r


def read_disp(path, last_only=False):
    """Displacement blocks of a .frd: list of (time, {node: (ux, uy, uz)}). Only the blocks named DISP."""
    out, cur, tm, on = [], None, None, False
    with open(path, errors="ignore") as f:
        for ln in f:
            if ln.startswith("  100CL"):
                try: tm = float(ln[12:24])
                except ValueError: tm = None
            elif ln.startswith(" -4"):
                on = ln.split()[1].upper().startswith("DISP")
                if on:
                    cur = {}; out.append((tm, cur))
                    if last_only and len(out) > 1:
                        out.pop(0)
            elif on and ln.startswith(" -1"):
                cur[int(ln[3:13])] = (float(ln[13:25]), float(ln[25:37]), float(ln[37:49]))
            elif ln.startswith(" -3"):
                on = False
    return out


def rigid_fit(X, U):
    """Least-squares rigid motion of points X with displacements U: u = t + w x (x - c). Returns (t at the centroid, w in rad,
    rms of what is left over, largest |u|)."""
    c = X.mean(0); R = X - c; n = len(X)
    A = np.zeros((3 * n, 6)); b = U.reshape(-1)
    A[0::3, 0] = 1; A[1::3, 1] = 1; A[2::3, 2] = 1
    A[0::3, 4] = R[:, 2]; A[0::3, 5] = -R[:, 1]                 # w x r = (wy rz - wz ry, wz rx - wx rz, wx ry - wy rx)
    A[1::3, 3] = -R[:, 2]; A[1::3, 5] = R[:, 0]
    A[2::3, 3] = R[:, 1]; A[2::3, 4] = -R[:, 0]
    p, *_ = np.linalg.lstsq(A, b, rcond=None)
    res = b - A @ p
    return p[:3], p[3:], float(np.sqrt((res**2).reshape(-1, 3).sum(1).mean())), float(np.linalg.norm(U, axis=1).max())


def motion(deck, disp):
    """Per body, for one displacement block: shift (the rigid translation of its centroid), turn (deg), deformation (rms
    left over after the rigid fit), largest displacement, and shift / deformation."""
    body_of, info = bodies(deck); rows = []
    by = {}
    for n, b in body_of.items():
        if n in disp:
            by.setdefault(b, []).append(n)
    big = max((np.linalg.norm(v) for v in disp.values()), default=0.0)
    for inf in info:
        nn = by.get(inf["body"], [])
        if len(nn) < 4:
            continue
        X = np.array([deck["xyz"][n] for n in nn]); U = np.array([disp[n] for n in nn])
        t, w, res, um = rigid_fit(X, U); sh = float(np.linalg.norm(t)); half = float(np.linalg.norm(X.max(0) - X.min(0))) / 2
        edge = float(np.linalg.norm(w)) * half               # what the turn moves the body's far corner
        rows.append(dict(size=2 * half, body=inf["body"], elset=inf["elset"], shift=sh, shift_x=float(t[0]), shift_y=float(t[1]), shift_z=float(t[2]), turn_deg=float(np.degrees(np.linalg.norm(w))),
                         turn_travel=edge, deformation=res, largest=um, block_ratio=(sh + edge) / res if res > 0 else float("inf"), share_of_largest=(sh + edge) / big if big > 0 else 0.0))
    return rows


def springs(deck, disp):
    """Force in the holding springs (SPRING1: stiffness x displacement in its direction) against the applied point loads.
    Returns dict(force_by_dof, total, applied, share, worst_node_force)."""
    f = {}; worst = 0.0
    for n, es in deck["springs"]:
        dof, k = deck["spring_k"].get(es, (None, None))
        if dof is None or k is None or n not in disp or dof > 3:
            continue
        v = k * disp[n][dof - 1]; f[dof] = f.get(dof, 0.0) + abs(v); worst = max(worst, abs(v))
    last = {(n, dof): v for n, dof, v in deck["cload"]}       # a load given again in a later step replaces the earlier value
    ap = {}
    for (n, dof), v in last.items():
        ap[dof] = ap.get(dof, 0.0) + v
    applied = math.sqrt(sum(v**2 for v in ap.values()))
    tot = sum(f.values())
    return dict(force_by_dof=f, total=tot, applied=applied, share=tot / applied if applied > 0 else float("nan"), worst_node_force=worst)


def diagnose(folder, job=None):
    """All four readings of one run folder. Returns dict(job, census, convergence, motion (last block), history
    (block ratio of every body at every saved time), springs, verdict [lines])."""
    folder = pathlib.Path(folder); job = job or folder.name
    deck = parse_inp(folder / f"{job}.inp")
    cen = census(deck); conv = convergence(folder, job)
    frd = folder / f"{job}.frd"                                 # a very large result file is read for its last state only
    blocks = read_disp(frd, last_only=frd.stat().st_size > 400e6) if frd.exists() and frd.stat().st_size > 0 else []
    mot = motion(deck, blocks[-1][1]) if blocks else []
    hist = [dict(time=t, **{k: r[k] for k in ("body", "shift", "turn_deg", "deformation", "block_ratio")}) for t, dsp in blocks for r in motion(deck, dsp)] if len(blocks) > 1 else []
    spr = springs(deck, blocks[-1][1]) if blocks else dict(force_by_dof={}, total=float("nan"), applied=float("nan"), share=float("nan"), worst_node_force=float("nan"))
    V = []
    for r in cen:
        if r["held"].startswith("NOTHING"):
            V.append(f"Body {r['body']} ({r['elset']}, center {r['center']}) is held by nothing. The model cannot solve until it is fixed, tied, in contact or sprung.")
        elif r["held"].startswith("holding springs only"):
            V.append(f"Body {r['body']} ({r['elset']}) is held by springs alone: it touches nothing.")
    if conv["increments"] == 0:
        V.append("No increment converged: the failure is at the start, which is the sign of a body that is not held (see the census) or of contact that is open everywhere.")
    elif conv["unfinished_iterations"] > 0:
        V.append(f"Stopped after increment {conv['increments']} at step time {conv['step_time']:.4g} (step {conv['last_step']}), with {conv['cutbacks']} cutbacks; "
                 f"the last increment was {conv['last_inc']:.3g} against {conv['first_inc']:.3g} at the start.")
        if conv["contact_swing"] == conv["contact_swing"] and conv["contact_swing"] > SWING:
            V.append(f"The contact count swings by {100 * conv['contact_swing']:.0f} % over the last iterations: surfaces are opening and closing, the mark of a body that is rocking or only just held.")
        if conv["residual_last_max"] == conv["residual_last_max"] and conv["residual_last_max"] > 1000:
            V.append(f"Residual forces reach {conv['residual_last_max']:.0f} %: something is unbalanced as a whole, not locally.")
    else:
        V.append(f"Ran to the end: {conv['increments']} increments, {conv['cutbacks']} cutbacks.")
    span = float(np.linalg.norm(np.ptp(np.array(list(deck["xyz"].values())), axis=0))) if deck["xyz"] else 0.0
    wild = [r for r in mot if span > 0 and r["largest"] > WILD * span]
    if wild:
        V = [v for v in V if not v.startswith("Ran to the end")]
        V.append(f"Displacements reach {max(r['largest'] for r in wild):.2g}, {max(r['largest'] for r in wild) / span:.1g} times the model's size: this is not an answer. "
                 "Body " + ", ".join(f"{r['body']} ({r['elset']})" for r in wild if next(k for k in cen if k["body"] == r["body"])["held"] != "fixed") + " had nothing to stop it; the census says what holds it.")
    blk = [r for r in mot if r["block_ratio"] >= BLOCK_SHIFT and r["share_of_largest"] >= BLOCK_SHARE and r["shift"] + r["turn_travel"] >= BLOCK_SIZE * r["size"] and r not in wild]
    for r in sorted(blk, key=lambda r: -r["share_of_largest"])[:6]:
        c = next(k for k in cen if k["body"] == r["body"])
        V.append(f"Body {r['body']} ({r['elset']}, held by: {c['held']}) is moving as a block: shift {r['shift']:.3g} and turn {r['turn_deg']:.3g} deg against a deformation of {r['deformation']:.2g} "
                 f"({r['block_ratio']:.0f} times).")
    if spr["share"] == spr["share"] and spr["share"] > SPRING_SHARE:
        V.append(f"The holding springs carry {100 * spr['share']:.1f} % of the applied load ({spr['total']:.3g} against {spr['applied']:.3g}): they are doing structural work, and a reading taken from this run includes them.")
    elif spr["total"] == spr["total"] and deck["springs"]:
        V.append(f"The holding springs carry {100 * spr['share']:.2f} % of the applied load: negligible." if spr["share"] == spr["share"] else f"The holding springs carry {spr['total']:.3g} in all.")
    return dict(job=job, census=cen, convergence=conv, motion=mot, history=hist, springs=spr, verdict=V)
