# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Layer 3: 3D solid finite elements. Gmsh builds and meshes, CalculiX (ccx) solves,
this module writes the input deck, runs the solver and reads results back.

Parts that touch are meshed as one conforming body (bonded).  Units: in, lbf, psi.
"""
import math, os, re, shutil, subprocess, pathlib, time, json, functools
import numpy as np
import gmsh
from .data import E_STEEL, NU_STEEL, WOOD_ORTHO


def _timed(kind):
    """Time a Solid method and, when the environment variable OSJ_TIMING names a file, append one JSON line to it
    (kind, case tag, seconds, threads, nodes, the label in OSJ_HOST, and for a solve: return code, solver,
    increments)."""
    def deco(f):
        @functools.wraps(f)
        def g(self, *a, **k):
            t0 = time.perf_counter(); out = f(self, *a, **k); dt = time.perf_counter() - t0
            path = os.environ.get("OSJ_TIMING")
            if path:
                rec = dict(kind=kind, tag=self.dir.name, s=round(dt, 2), threads=os.environ.get("OSJ_THREADS", "2"),
                           nodes=int(len(getattr(self, "nid", ()))), host=os.environ.get("OSJ_HOST", ""), at=time.strftime("%Y-%m-%dT%H:%M:%S"))
                if kind == "solve":
                    job = a[0] if a else k.get("job")
                    inp = (self.dir / f"{job}.inp"); sta = (self.dir / f"{job}.sta")
                    rec.update(rc=out, solver="iterative" if inp.exists() and "SOLVER=ITERATIVE" in inp.read_text(errors="ignore") else "direct",
                               increments=sum(1 for ln in sta.read_text(errors="ignore").splitlines()[2:] if ln.strip()[:1].isdigit()) if sta.exists() else None,
                               reused=bool(os.environ.get("OSJ_REUSE")))
                if kind == "read":
                    rec.update(mb=round((self.dir / f"{a[0]}.frd").stat().st_size / 1e6, 1))
                with open(path, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")
            return out
        return g
    return deco

CCX = os.environ.get("CCX", "ccx")
STEEL_EL = f"*MATERIAL, NAME=STEEL\n*ELASTIC\n{E_STEEL:.6g}, {NU_STEEL}\n"
STEEL_PL = STEEL_EL + "*PLASTIC\n36000., 0.\n58000., 0.20\n"       # A36: yield 36 ksi, 58 ksi at 20 % strain


def pine(EL=1.4e6, name="PINE"):
    """Orthotropic Southern Pine (Wood Handbook elastic ratios). Local 1 = grain."""
    o = WOOD_ORTHO
    ER, ET = o["ER_EL"] * EL, o["ET_EL"] * EL
    return (f"*MATERIAL, NAME={name}\n*ELASTIC, TYPE=ENGINEERING CONSTANTS\n"
            f"{EL:.6g}, {ER:.6g}, {ET:.6g}, {o['nuLR']}, {o['nuLT']}, {o['nuRT']}, {o['GLR_EL'] * EL:.6g}, {o['GLT_EL'] * EL:.6g},\n"
            f"{o['GRT_EL'] * EL:.6g}\n")



def _inverted_tet10():
    """Quadratic tets of the current gmsh mesh whose Jacobian is not positive at one of the 4 integration points
    ccx uses for C3D10 (the test behind its "nonpositive jacobian" error; gmsh's own quality measures are stricter)."""
    a, b = 0.5854101966249685, 0.1381966011250105
    gp = np.array([[b, b, b], [a, b, b], [b, a, b], [b, b, a]])                    # (xi, eta, zeta)
    dL = np.array([[-1, -1, -1], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float)       # barycentric L1..L4 by xi, eta, zeta
    edges = [(0, 1), (1, 2), (2, 0), (3, 0), (3, 2), (3, 1)]                     # gmsh tet10 nodes 4..9
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    pos = np.zeros(int(tags.max()) + 1, dtype=np.int64); pos[tags.astype(np.int64)] = np.arange(len(tags))
    X = np.asarray(xyz).reshape(-1, 3)
    et, _, en = gmsh.model.mesh.getElements(3)
    conn = np.vstack([np.asarray(n, dtype=np.int64).reshape(-1, 10) for t, n in zip(et, en) if t == 11])
    P = X[pos[conn]]                                                                # (elements, 10, 3)
    bad = np.zeros(len(conn), bool); dets = []
    for g in gp:
        L = np.array([1 - g.sum(), g[0], g[1], g[2]])
        dN = np.zeros((10, 3))
        for i in range(4):
            dN[i] = (4 * L[i] - 1) * dL[i]
        for k, (i, j) in enumerate(edges):
            dN[4 + k] = 4 * (L[j] * dL[i] + L[i] * dL[j])
        dets.append(np.linalg.det(np.einsum("eai,aj->eij", P, dN)))
    D = np.array(dets)
    sign = 1.0 if np.median(D) > 0 else -1.0
    return int((sign * D <= 0).any(axis=0).sum())

JOB_MAX = 96        # characters: a longer case name gets a short solver file name (Solid.job_name)


class Solid:
    def __init__(self, name, workdir):
        self.name, self.dir = name, pathlib.Path(workdir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.ladder = dict(used="base", attempts=[])                                         # set by run()
        if gmsh.isInitialized():
            gmsh.finalize()
        gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add(name)
        self.occ = gmsh.model.occ
        self.vols = []           # (tag, material, mesh size)

    # ---- geometry ----
    def cyl(self, z0, L, r, mat, h, x=0.0, y=0.0, r_in=0.0):
        t = self.occ.addCylinder(x, y, z0, 0, 0, L, r)
        if r_in > 0:
            c = self.occ.addCylinder(x, y, z0 - 1, 0, 0, L + 2, r_in)
            t = self.occ.cut([(3, t)], [(3, c)])[0][0][1]
        self.vols.append((t, mat, h)); return t

    def _hex(self, z0, L, af, x=0.0, y=0.0):
        """Hexagonal prism about (x, y), flats parallel to the x axis (one pair at y = +/- af/2), as the
        SolidWorks specs' default hex. Returns the volume tag (not added to the model's material list)."""
        R = af / math.sqrt(3)
        pts = [self.occ.addPoint(x + R * math.cos(math.radians(60 * k)), y + R * math.sin(math.radians(60 * k)), z0) for k in range(6)]
        lines = [self.occ.addLine(pts[k], pts[(k + 1) % 6]) for k in range(6)]
        surf = self.occ.addPlaneSurface([self.occ.addCurveLoop(lines)])
        return [e for e in self.occ.extrude([(2, surf)], 0, 0, L) if e[0] == 3][0][1]

    def hexprism(self, z0, L, af, mat, h, x=0.0, y=0.0, r_in=0.0):
        t = self._hex(z0, L, af, x, y)
        if r_in > 0:
            c = self.occ.addCylinder(x, y, z0 - 1, 0, 0, L + 2, r_in)
            t = self.occ.cut([(3, t)], [(3, c)])[0][0][1]
        self.vols.append((t, mat, h)); return t

    def box(self, x0, y0, z0, dx, dy, dz, mat, h, hole_r=0.0, hole_hex_af=0.0):
        t = self.occ.addBox(x0, y0, z0, dx, dy, dz)
        if hole_r > 0 or hole_hex_af > 0:
            xc, yc = x0 + dx / 2, y0 + dy / 2
            c = self._hex(z0 - 1, dz + 2, hole_hex_af, xc, yc) if hole_hex_af > 0 else self.occ.addCylinder(xc, yc, z0 - 1, 0, 0, dz + 2, hole_r)
            t = self.occ.cut([(3, t)], [(3, c)])[0][0][1]
        self.vols.append((t, mat, h)); return t

    # ---- mesh ----
    @_timed("mesh")
    def mesh(self, hmax=0.4, order=2):
        ents = [(3, v[0]) for v in self.vols]
        out, omap = self.occ.fragment(ents, []) if len(ents) > 1 else (ents, [[e] for e in ents])
        self.occ.synchronize()
        self.mat_vols = {}
        for (tag, mat, h), children in zip(self.vols, omap):
            for d, c in children:
                self.mat_vols.setdefault(mat, []).append(c)
                pts = gmsh.model.getBoundary([(3, c)], recursive=True)
                gmsh.model.mesh.setSize(pts, h)
        for pred, hs in getattr(self, "refine", []):                     # smaller elements at points that pass a test (e.g. around holes), after the volumes' own sizes
            pts = [(0, t) for d, t in gmsh.model.getEntities(0) if pred(*gmsh.model.getValue(0, t, []))]
            if pts:
                gmsh.model.mesh.setSize(pts, hs)
        gmsh.option.setNumber("Mesh.MeshSizeMax", hmax)
        gmsh.option.setNumber("Mesh.ElementOrder", order)
        gmsh.option.setNumber("Mesh.HighOrderOptimize", 0)
        gmsh.option.setNumber("Mesh.Algorithm3D", 1)
        gmsh.model.mesh.generate(3)
        self.bad_jacobian = self.straightened = 0
        if order == 2:                                                   # curved quadratic tets at small fillets can come out inverted, which ccx refuses ("nonpositive jacobian")
            try:
                self.bad_jacobian = _inverted_tet10()
            except Exception as e:                                       # the check must never stop a run that would have solved without it
                print(f"mesh: element check skipped ({e})", flush=True)
            if self.bad_jacobian:                                        # then only: rebuild the quadratic nodes on straight edges (no curved boundaries); meshes without inverted elements are unchanged
                gmsh.model.mesh.setOrder(1)
                gmsh.option.setNumber("Mesh.SecondOrderLinear", 1)
                gmsh.model.mesh.setOrder(2)
                gmsh.option.setNumber("Mesh.SecondOrderLinear", 0)
                self.straightened = 1
                print(f"mesh: {self.bad_jacobian} inverted quadratic elements; midside nodes placed on straight edges", flush=True)
        tags, xyz, _ = gmsh.model.mesh.getNodes()
        self.nid = np.asarray(tags, dtype=np.int64)
        self.xyz = np.asarray(xyz).reshape(-1, 3)
        self.idx = {int(t): i for i, t in enumerate(self.nid)}
        self.elems = {}
        eid = 0
        for mat, vs in self.mat_vols.items():
            conn = []
            for v in set(vs):
                et, _, en = gmsh.model.mesh.getElements(3, v)
                for t, n in zip(et, en):
                    if t == 11:
                        conn.append(np.asarray(n, dtype=np.int64).reshape(-1, 10))
            c = np.vstack(conn)[:, [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]]       # gmsh -> Abaqus/ccx tet10 ordering
            self.elems[mat] = (np.arange(eid + 1, eid + 1 + len(c)), c); eid += len(c)
        return len(self.nid), eid

    def surfaces(self, pred):
        """Surface tags whose center of mass satisfies pred(x, y, z)."""
        return [t for d, t in gmsh.model.getEntities(2) if pred(*self.occ.getCenterOfMass(2, t))]

    def surf_nodes(self, pred):
        s = set()
        for t in self.surfaces(pred):
            s.update(int(n) for n in gmsh.model.mesh.getNodes(2, t, includeBoundary=True)[0])
        return sorted(s)

    def traction(self, pred, total_force):
        """Consistent nodal loads for a uniform traction whose resultant is total_force (3-vector)."""
        tris = []
        for t in self.surfaces(pred):
            et, _, en = gmsh.model.mesh.getElements(2, t)
            for ty, n in zip(et, en):
                if ty == 9:
                    tris.append(np.asarray(n, dtype=np.int64).reshape(-1, 6))
        tris = np.vstack(tris)
        p = self.xyz[[self.idx[int(n)] for n in tris[:, :3].ravel()]].reshape(-1, 3, 3)
        area = 0.5 * np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1)
        loads = {}
        f = np.asarray(total_force, float) / area.sum()
        for tri, a in zip(tris, area):
            for n in tri[3:]:                       # quadratic triangle: mid-side nodes carry A/3 each
                loads[int(n)] = loads.get(int(n), 0) + f * a / 3
        return loads, float(area.sum())

    # ---- deck ----
    def split(self, surf_tags, upper_mats):
        """Unbond an interface: the nodes on the given surfaces are duplicated and the elements of the materials in
        upper_mats are rewired to the copies, so the two sides can part. Returns (master_faces, slave_faces): lists of
        (element id, ccx face number) on the lower and upper side, for a CalculiX contact pair."""
        FACES = ((0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0))          # S1..S4 of a C3D10, corner positions
        tris = set(); nodes = set()
        for t in surf_tags:
            et, _, en = gmsh.model.mesh.getElements(2, t)
            for ty, n in zip(et, en):
                if ty == 9:
                    for row in np.asarray(n, dtype=np.int64).reshape(-1, 6):
                        tris.add(frozenset(int(v) for v in row[:3])); nodes.update(int(v) for v in row)
        lower, upper = {}, {}                          # triangle -> (element, face) on each side
        for mat, (ids, conn) in self.elems.items():
            out = upper if mat in upper_mats else lower
            for f, loc in enumerate(FACES):
                cc = conn[:, loc]
                for e, row in zip(ids, cc):
                    key = frozenset(int(v) for v in row)
                    if key in tris:
                        out.setdefault(key, []).append((int(e), f + 1))
        # a true interface triangle has exactly one element below and one above; anything else (a plane that
        # only cuts through one body) is left bonded
        keep = [k for k in tris if len(lower.get(k, [])) == 1 and len(upper.get(k, [])) == 1]
        master = [lower[k][0] for k in keep]; slave = [upper[k][0] for k in keep]
        keepset = set(keep)
        nodes6 = set()
        for t in surf_tags:
            et, _, en = gmsh.model.mesh.getElements(2, t)
            for ty, n in zip(et, en):
                if ty == 9:
                    for row in np.asarray(n, dtype=np.int64).reshape(-1, 6):
                        if frozenset(int(v) for v in row[:3]) in keepset:
                            nodes6.update(int(v) for v in row)
        nodes = nodes6
        nxt = int(self.nid.max()) + 1
        dup = {n: nxt + i for i, n in enumerate(sorted(nodes))}
        self.xyz = np.vstack([self.xyz, np.array([self.xyz[self.idx[n]] for n in sorted(nodes)])])
        self.nid = np.concatenate([self.nid, np.array([dup[n] for n in sorted(nodes)], dtype=np.int64)])
        self.idx = {int(t): i for i, t in enumerate(self.nid)}
        for mat in upper_mats:
            ids, conn = self.elems[mat]
            self.elems[mat] = (ids, np.vectorize(lambda v: dup.get(int(v), int(v)))(conn))
        self.dup = dup
        return master, slave

    def faces(self, surf_tags):
        """(element id, ccx face number) of the element faces lying on the given surfaces: a contact surface on
        a body that is not bonded to its partner (no split needed)."""
        FACES = ((0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0))
        tris = set()
        for t in surf_tags:
            et, _, en = gmsh.model.mesh.getElements(2, t)
            for ty, n in zip(et, en):
                if ty == 9:
                    tris.update(frozenset(int(v) for v in row[:3]) for row in np.asarray(n, dtype=np.int64).reshape(-1, 6))
        out = []
        for mat, (ids, conn) in self.elems.items():
            for f, loc in enumerate(FACES):
                out += [(int(e), f + 1) for e, row in zip(ids, conn[:, loc]) if frozenset(int(v) for v in row) in tris]
        return out

    @staticmethod
    def contact_cards(master, slave, k=1.0e8, mu=0.0, name="C1", stick=None):
        """Deck text for a surface-to-surface contact pair with linear pressure-overclosure (k in psi per in)."""
        L = [f"*SURFACE, NAME=M{name}, TYPE=ELEMENT"] + [f"{e}, S{f}" for e, f in master]
        L += [f"*SURFACE, NAME=S{name}, TYPE=ELEMENT"] + [f"{e}, S{f}" for e, f in slave]
        L += [f"*SURFACE INTERACTION, NAME=I{name}", "*SURFACE BEHAVIOR, PRESSURE-OVERCLOSURE=LINEAR", f"{k:.6g}, 0., 1.e-4"]
        if mu > 0:
            L += ["*FRICTION", f"{mu:g}, {(k / 10 if stick is None else stick):.6g}"]
        L += [f"*CONTACT PAIR, INTERACTION=I{name}, TYPE=SURFACE TO SURFACE", f"S{name}, M{name}"]
        return "\n".join(L)

    @staticmethod
    def contact_cards_tab(master, slave, ks, fu, mu=0.0, name="C2"):
        """Contact pair with a tabular pressure-overclosure law: stiffness ks (psi per in) up to the crushing
        pressure fu, then flat (a no-tension bearing interface on wood)."""
        L = [f"*SURFACE, NAME=M{name}, TYPE=ELEMENT"] + [f"{e}, S{f}" for e, f in master]
        L += [f"*SURFACE, NAME=S{name}, TYPE=ELEMENT"] + [f"{e}, S{f}" for e, f in slave]
        L += [f"*SURFACE INTERACTION, NAME=I{name}", "*SURFACE BEHAVIOR, PRESSURE-OVERCLOSURE=TABULAR",
              "0., 0.", f"{fu:.6g}, {fu / ks:.6g}", f"{1.02 * fu:.6g}, {fu / ks + 5.0:.6g}"]
        if mu > 0:
            L += ["*FRICTION", f"{mu:g}, {ks:.6g}"]
        L += [f"*CONTACT PAIR, INTERACTION=I{name}, TYPE=SURFACE TO SURFACE", f"S{name}, M{name}"]
        return "\n".join(L)

    def nearest(self, x, y, z):
        return int(self.nid[np.argmin(((self.xyz - np.array([x, y, z]))**2).sum(1))])

    @_timed("write")
    def job_name(self):
        """The solver's file name for this case: the case name, unless that is over JOB_MAX characters and no files
        of that name are in the folder yet. Then the first 40 characters and 8 of the name's SHA-1. On Windows ccx
        stops at once, with no message, when folder + job + its longest suffix pass 260 characters; the folder keeps
        the full name, so results stay findable."""
        n = self.name
        if len(n) <= JOB_MAX or (self.dir / f"{n}.inp").exists() or (self.dir / f"{n}.dat").exists():
            return n
        import hashlib
        return n[:40] + "_" + hashlib.sha1(n.encode()).hexdigest()[:8]

    def write(self, materials, fix_pred, steps, orient=None, job=None, monitor=None, extra=""):
        """steps: list of dict(kind='static'|'buckle'|'plastic', loads={node: fvec}, nmodes=3)."""
        job = job or self.job_name()
        if getattr(self, "straightened", 0) and "*CONTACT PAIR" in extra:       # straight-edged quadratic nodes facet every curved face, contact faces too: a wrong answer, not a failed run
            raise ValueError(f"{job}: the mesh had {self.bad_jacobian} inverted elements and contact surfaces; a straightened mesh is not used for contact. Choose another mesh size.")
        L = ["*NODE, NSET=NALL"]
        L += [f"{int(t)}, {x:.8g}, {y:.8g}, {z:.8g}" for t, (x, y, z) in zip(self.nid, self.xyz)]
        for mat, (ids, conn) in self.elems.items():
            L.append(f"*ELEMENT, TYPE=C3D10, ELSET=E_{mat}")
            L += [f"{i}, " + ", ".join(str(int(n)) for n in c) for i, c in zip(ids, conn)]
        L.append("".join(materials).rstrip("\n"))
        if orient:
            for nm, vec in orient.items():
                L.append(f"*ORIENTATION, NAME={nm}\n" + ", ".join(f"{v:g}" for v in vec))
        for mat in self.elems:
            o = f", ORIENTATION=O_{mat}" if orient and f"O_{mat}" in orient else ""
            L.append(f"*SOLID SECTION, ELSET=E_{mat}, MATERIAL={mat}{o}")
        fx = self.surf_nodes(fix_pred) if fix_pred else []      # fix_pred None: every support comes from `extra`
        if fx:
            L.append("*NSET, NSET=FIX")
            L += [", ".join(str(n) for n in fx[i:i + 12]) for i in range(0, len(fx), 12)]
            L.append("*BOUNDARY\nFIX, 1, 3")
        if monitor:
            L.append(f"*NSET, NSET=MON\n{monitor}")
        if extra:                                    # contact pairs, springs, extra boundary conditions
            L.append(extra.rstrip("\n"))
        for st in steps:
            if st["kind"] == "raw":                  # a complete step written by the caller
                L.append(st["text"].rstrip("\n")); continue
            if st["kind"] == "buckle":
                L.append(f"*STEP\n*BUCKLE\n{st.get('nmodes', 3)}")
            elif st["kind"] == "plastic":
                L.append("*STEP, INC=200\n*STATIC\n0.05, 1.0, 1e-4, 0.05")
            elif st["kind"] == "nl":                  # nonlinear static (contact): header from the caller
                L.append(st.get("head", "*STEP, INC=100\n*STATIC\n0.25, 1.0, 1e-5, 0.5"))
            else:
                L.append("*STEP\n*STATIC" + (", SOLVER=ITERATIVE CHOLESKY" if st.get("iterative") else ""))   # iterative: less memory on big meshes
            L.append("*CLOAD")
            for n, fvec in st["loads"].items():
                for k in range(3):
                    if abs(fvec[k]) > 1e-12:
                        L.append(f"{n}, {k + 1}, {fvec[k]:.8g}")
            if monitor and st["kind"] == "plastic":
                L.append("*NODE PRINT, NSET=MON\nU\n*END STEP")
            else:
                L.append("*NODE FILE\nU\n*EL FILE\nS\n*END STEP")
        (self.dir / f"{job}.inp").write_text("\n".join(L) + "\n")
        return job

    @_timed("solve")
    def run(self, job, timeout=1500):
        """Run ccx. With the environment variable OSJ_REUSE=1 an existing result is kept and only re-read
        (Gmsh meshes the same geometry identically, so node numbers match); OSJ_REUSE=sta does the same and returns
        non-zero when the kept run did not reach the end of its last step.

        If the run ends without converging (a non-zero exit that is not the time limit), it is tried again down a
        ladder of changed decks when OSJ_LADDER names one (e.g. "small_step,soft_contact"; unset: no retry, since
        collapse and tip runs end without converging by design), each rung keeping the changes of the one before
        ("elastic" changes the physics):
          small_step    first increment x 0.1, smallest increment x 0.01, ten times the increments allowed
          soft_contact  linear contact stiffness and the friction stick slope x 0.2
          elastic       *PLASTIC blocks removed
        The first rung that converges replaces the job's result files; if none does, the attempt that got furthest
        is kept (the first attempt's .sta, .cvg and .log are then saved as <job>_r0.*). `self.ladder` and, for a run that did not converge at first, <job>_ladder.json record every attempt (exit code, last step, increment and step
        time from the .sta file, minutes, the solver's error lines) and the rung used ("base" if none was needed)."""
        if os.environ.get("OSJ_REUSE") and (self.dir / f"{job}.dat").exists() and (self.dir / f"{job}.frd").exists():
            lj = self.dir / f"{job}_ladder.json"
            self.ladder = json.loads(lj.read_text()) if lj.exists() else dict(used="base", attempts=[])
            if os.environ["OSJ_REUSE"] == "sta":            # say whether the kept run reached the end of its last step, from its .sta file
                sta, inp = self.dir / f"{job}.sta", self.dir / f"{job}.inp"
                rows = [ln.split() for ln in sta.read_text().splitlines() if ln.split() and ln.split()[0].isdigit()] if sta.exists() else []
                steps = inp.read_text().upper().count("*STEP") if inp.exists() else 0
                return 0 if rows and int(rows[-1][0]) == steps and abs(float(rows[-1][5]) - 1.0) < 1e-6 else 1
            return 0
        timeout = int(os.environ.get("OSJ_CCX_TIMEOUT", timeout))                               # seconds; long plastic runs
        t_end = time.time() + timeout
        (self.dir / f"{job}_ladder.json").unlink(missing_ok=True)                               # an earlier attempt's record must not sit beside a new result
        rungs = [r for r in os.environ.get("OSJ_LADDER", "").split(",") if r]
        first = "base"
        if rungs and os.environ.get("OSJ_LADDER_FIRST") == "1":                                 # start on the first rung (a model family whose base rung is known to stall)
            first = rungs.pop(0)
            (self.dir / f"{job}.inp").write_text(ladder_deck((self.dir / f"{job}.inp").read_text(), first))
        rc, att = self._ccx(job, timeout)
        attempts = [dict(att, rung=first)]
        used = first if rc == 0 else None
        if rc not in (0, -9) and rungs:
            deck = (self.dir / f"{job}.inp").read_text()
            best = (attempts[0]["progress"], job)
            for i, rung in enumerate(rungs, 1):
                left = t_end - time.time()
                if left < 120:
                    break
                deck = ladder_deck(deck, rung)
                jr = f"{job}_r{i}"
                (self.dir / f"{jr}.inp").write_text(deck)
                rc_r, att = self._ccx(jr, int(left))
                attempts.append(dict(att, rung=rung))
                if att["progress"] > best[0]:
                    best = (att["progress"], jr)
                if rc_r == 0:
                    used, rc, best = rung, 0, (att["progress"], jr)
                    break
            if best[1] != job:                                                                # the result the case reads
                for ext in (".sta", ".cvg", ".log"):                                          # keep the first attempt's history
                    src = self.dir / f"{job}{ext}"
                    if src.exists():
                        shutil.copyfile(src, self.dir / f"{job}_r0{ext}")
                for ext in (".frd", ".dat", ".sta", ".cvg", ".log"):
                    src = self.dir / f"{best[1]}{ext}"
                    if src.exists():
                        shutil.copyfile(src, self.dir / f"{job}{ext}")
            for i in range(1, len(attempts)):                                                 # keep the rung decks, drop their bulk
                for ext in (".frd", ".12d", ".rout", ".eig"):
                    (self.dir / f"{job}_r{i}{ext}").unlink(missing_ok=True)
        self.ladder = dict(used=used or ("none" if rc != -9 else "time limit"), attempts=attempts)
        if rc != 0 or len(attempts) > 1:                                                      # where it ended, for the next person
            (self.dir / f"{job}_ladder.json").write_text(json.dumps(self.ladder, indent=1))
        return rc

    def _ccx(self, job, timeout):
        """One ccx run; returns (exit code, what the .sta file and the solver's output say about where it ended)."""
        env = dict(os.environ, OMP_NUM_THREADS=os.environ.get("OSJ_THREADS", "2"))            # OSJ_THREADS=8 on a bigger machine
        t0 = time.time(); out = ""
        stall = 60 * float(os.environ.get("OSJ_STALL_MIN", "0"))                               # minutes with no change to the .sta/.cvg files before the run is stopped as stalled (0: never)
        if str(CCX).lower().endswith((".cmd", ".bat")):                                        # a wrapper that starts ccx in another system: stopping the wrapper may leave the solver running there
            stall = 0
        if not stall:
            try:
                r = subprocess.run([CCX, "-i", job], cwd=self.dir, env=env, capture_output=True, text=True, timeout=timeout)
                rc, out = r.returncode, r.stdout
                (self.dir / f"{job}.log").write_text(out[-20000:])
            except subprocess.TimeoutExpired as e:  # a collapse run that keeps cutting its increment back: keep what converged
                rc = -9; out = e.stdout.decode(errors="ignore") if isinstance(e.stdout, bytes) else (e.stdout or "")
        else:
            logf = self.dir / f"{job}.log"
            with open(logf, "w") as lf:
                pr = subprocess.Popen([CCX, "-i", job], cwd=self.dir, env=env, stdout=lf, stderr=subprocess.STDOUT, text=True)
                last = time.time(); seen = None; rc = None
                while rc is None:
                    time.sleep(20)
                    rc = pr.poll()
                    if rc is not None:
                        break
                    marks = tuple((self.dir / f"{job}{e}").stat().st_mtime if (self.dir / f"{job}{e}").exists() else 0 for e in (".sta", ".cvg"))
                    if marks != seen:
                        seen, last = marks, time.time()
                    if time.time() - t0 > timeout:
                        pr.kill(); pr.wait(); rc = -9
                    elif seen and any(seen) and time.time() - last > stall:                      # increments stopped coming: a stalled iterative solve; the ladder's next rung gets the time left
                        pr.kill(); pr.wait(); rc = -8
                        lf.write(f"\n*ERROR stalled: no new increment for {stall / 60:g} min, stopped\n")
            out = logf.read_text(errors="ignore")
        st = sta_last(self.dir / f"{job}.sta")
        errs = [l.strip() for l in out.splitlines() if "*ERROR" in l or "too many cutbacks" in l or "best solution" in l][-4:]
        return rc, dict(exit=rc, minutes=round((time.time() - t0) / 60, 1), errors=errs, **st)

    # ---- results ----
    @_timed("read")
    def read_frd(self, job):
        """Return list of result blocks: dict(name, time, data{node: values}); time is the step time of the block."""
        blocks, cur, tm = [], None, None
        for line in open(self.dir / f"{job}.frd", errors="ignore"):
            if line.startswith("  100CL"):
                try: tm = float(line[12:24])
                except ValueError: tm = None
            elif line.startswith(" -4"):
                cur = dict(name=line.split()[1], data={}, time=tm); blocks.append(cur)
            elif line.startswith(" -1") and cur is not None:
                n = int(line[3:13]); vals = [float(line[13 + 12 * k:25 + 12 * k]) for k in range((len(line.rstrip()) - 13) // 12)]
                cur["data"][n] = vals
            elif line.startswith(" -3"):
                cur = None
        return blocks

    def field(self, block, ncomp):
        a = np.full((len(self.nid), ncomp), np.nan)
        for n, v in block["data"].items():
            if n in self.idx:
                a[self.idx[n]] = v[:ncomp]
        return a

    @staticmethod
    def mises(s):
        sx, sy, sz, sxy, syz, szx = s.T
        return np.sqrt(0.5 * ((sx - sy)**2 + (sy - sz)**2 + (sz - sx)**2) + 3 * (sxy**2 + syz**2 + szx**2))

    def buckling_factors(self, job):
        txt = (self.dir / f"{job}.dat").read_text()
        i = txt.find("B U C K L I N G")
        return [float(m) for m in re.findall(r"^\s+\d+\s+([-0-9.E+]+)\s*$", txt[i:], flags=re.M)] if i >= 0 else []

    def monitor_curve(self, job):
        """(load fraction, |U3|) pairs written by *NODE PRINT for the monitor node."""
        txt = (self.dir / f"{job}.dat").read_text()
        out = []
        for m in re.finditer(r"displacements.*?time\s+([-0-9.E+]+)\s*\n\s*\n\s*\d+\s+([-0-9.E+]+)\s+([-0-9.E+]+)\s+([-0-9.E+]+)", txt):
            out.append((float(m.group(1)), abs(float(m.group(4)))))
        return out

    def last_increment(self, job):
        """Fraction of the applied load reached by a nonlinear step (from the .sta file)."""
        f = 0.0
        p = self.dir / f"{job}.sta"
        if p.exists():
            for line in p.read_text().splitlines():
                s = line.split()
                if len(s) >= 6 and s[0].isdigit():
                    try: f = max(f, float(s[-2]))
                    except ValueError: pass
        return f

    def grid(self, mats=None):
        import pyvista as pv
        cells, mid = [], []
        for k, (mat, (ids, conn)) in enumerate(self.elems.items()):
            if mats and mat not in mats:
                continue
            c = np.vectorize(self.idx.get)(conn[:, :4])
            cells.append(np.hstack([np.full((len(c), 1), 4), c])); mid += [k] * len(c)
        cells = np.vstack(cells)
        g = pv.UnstructuredGrid(cells.ravel(), np.full(len(cells), 10, dtype=np.uint8), self.xyz.copy())
        g.cell_data["mat"] = np.array(mid)
        return g

    def plot(self, path, scalars, title, clim=None, disp=None, scale=1.0, clip_normal=(0, -1, 0), units="psi", mats=None, cmap="viridis"):
        import pyvista as pv
        pv.OFF_SCREEN = True
        g = self.grid(mats); g.point_data[title] = scalars
        if disp is not None:
            g.points = g.points + scale * np.nan_to_num(disp)
        pl = pv.Plotter(off_screen=True, window_size=(1300, 1000))
        m = g.clip(normal=clip_normal, origin=(0, 0.001, 0)) if clip_normal else g
        pl.add_mesh(m, scalars=title, clim=clim, cmap=cmap, show_edges=False,
                    scalar_bar_args=dict(title=units, color="#0b0b0b", vertical=True, fmt="%.2f" if units == "normalized" else "%.0f",
                                         position_x=0.86, position_y=0.25, height=0.5, width=0.06, title_font_size=18, label_font_size=16))
        pl.add_text(f"{self.name}: {title}", font_size=11, color="#0b0b0b", position="upper_left")
        pl.set_background("#fcfcfb"); pl.enable_parallel_projection(); pl.view_vector((1.0, -1.7, 0.6), viewup=(0, 0, 1))
        pl.camera.zoom(1.2)
        pl.screenshot(str(path)); pl.close()


def sta_last(path):
    """Last converged increment in a ccx .sta file: step, increment, total time; progress = step - 1 + step time
    (a number that grows as a run gets further)."""
    out = dict(last_step=0, last_inc=0, last_step_time=0.0, progress=0.0)
    try:
        for line in open(path, errors="ignore"):
            f = line.split()
            if len(f) >= 7 and f[0].isdigit() and f[1].isdigit() and not f[2].endswith("U"):
                st, inc, tt = int(f[0]), int(f[1]), float(f[5])
                out = dict(last_step=st, last_inc=inc, last_step_time=round(tt, 5), progress=round(st - 1 + min(tt, 1.0), 5))
    except OSError:
        pass
    return out


def ladder_deck(deck, rung):
    """A solver deck changed for one rung of the retry ladder (see Solid.run)."""
    L = deck.splitlines(); out = []; i = 0
    while i < len(L):
        l = L[i]; u = l.upper().replace(" ", "")
        if rung == "small_step" and u.startswith("*STEP"):
            m = re.search(r"INC\s*=\s*(\d+)", l, re.I)
            l = re.sub(r"INC\s*=\s*\d+", f"INC={10 * int(m.group(1))}", l, flags=re.I) if m else l + ", INC=1000"
            out.append(l)
        elif rung == "small_step" and (u.startswith("*STATIC") or u.startswith("*DYNAMIC")) and i + 1 < len(L) and not L[i + 1].startswith("*"):
            f = [x.strip() for x in L[i + 1].split(",")]
            ini = float(f[0]); per = float(f[1]) if len(f) > 1 and f[1] else 1.0
            mn = float(f[2]) if len(f) > 2 and f[2] else 1e-5 * per
            rest = f[3:] if len(f) > 3 else []
            out += [l, ", ".join([f"{0.1 * ini:.6g}", f"{per:.6g}", f"{0.01 * mn:.6g}"] + rest)]; i += 1
        elif rung == "soft_contact" and u.startswith("*SURFACEBEHAVIOR") and "LINEAR" in u and i + 1 < len(L):
            f = [x.strip() for x in L[i + 1].split(",")]
            out += [l, ", ".join([f"{0.2 * float(f[0]):.6g}"] + f[1:])]; i += 1
        elif rung == "soft_contact" and u.startswith("*FRICTION") and i + 1 < len(L):
            f = [x.strip() for x in L[i + 1].split(",")]
            out += [l, ", ".join([f[0]] + ([f"{0.2 * float(f[1]):.6g}"] if len(f) > 1 else []))]; i += 1
        elif rung == "elastic" and u.startswith("*PLASTIC"):
            i += 1
            while i < len(L) and not L[i].startswith("*"):
                i += 1
            continue
        else:
            out.append(l)
        i += 1
    return "\n".join(out) + "\n"
