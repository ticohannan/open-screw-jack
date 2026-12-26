# Methods, load cases and assumptions

Units are inch, pound-force and psi. 1 kip (4.45 kN) = 1,000 lb (4.45 kN).
Source tags such as [SP-DV] refer to `docs/bibliography.md`.

## 1. What is being analyzed

A shop-built screw jack under a wood beam of a single-story, stick-framed, pier-and-beam house, with whatever
wood blocks are under it and over it. Each variant in `osj/designs.py` is a data record; every analysis layer
reads the same record, so the CAD, the hand checks and the simulations cannot drift apart.

Materials assumed available in Houston: ASTM A53 Grade B Schedule 40 black pipe, A36 plate and flat bar,
A307 hex bolts, low-carbon all-thread and Acme rod with matching steel nuts, Southern Pine No.2 lumber.
Welding by stick (E6011 / E7018) or self-shielded flux core (E71T-11).

## 2. Three layers

| Layer | Tool | Question it answers | Script |
|---|---|---|---|
| 0 | CadQuery | What exactly is the geometry? STEP assemblies, renders, cut list and weights | `analysis/00_cad.py` |
| 1 | closed-form checks (`osj/checks.py`) | Which part fails first when the jack is plumb and loaded on its axis? | `analysis/01_hand_checks.py` |
| 2 | OpenSeesPy nonlinear stack model (`osj/stack.py`) | What happens when the jack leans, the house racks, or it is overloaded? | `analysis/02_stack_stability.py` |
| 3 | Gmsh + CalculiX solids (`osj/fea.py`) | Are the local stresses and the hand formulas right? | `analysis/03_solid_fea.py` |
| check | PyNite, beam eigen-solver, published tables | Does each tool reproduce a known answer? | `analysis/04_cross_checks.py` |
| output | Markdown and one HTML page | Design sheets, decision table, browser explorer, findings | `analysis/05` to `07` |

### Layer 1 limit states

| Limit state | Basis | Safety factor |
|---|---|---|
| Screw yield / buckling | AISC 360 E3 on the thread root section, cantilever K = 2.0 over the exposed length plus the nut | 1.67 |
| Thread stripping | 0.6 Fu on the thread shear area of screw and nut | 2.00 |
| Turning under load | flank pressure limit 1,450 psi (10.00 MPa) steel-on-steel [INV-PS]; an operating limit, not a strength | - |
| Nut seat bearing | AISC 360 J7, 1.8 Fy on the seat annulus | 2.00 |
| Cap plate bending | yield line for a stiff punch (the nut) on a plate simply supported at the pipe wall; checked against solid FE (findings, section 3) | 1.67 |
| Cap plate punching shear | 0.6 Fy on the cylinder under the nut | 1.50 |
| Pipe body | AISC 360 E3, K = 2.1 on the full jack height (free to sway) and K = 1.0 (top held) | 1.67 |
| Welds | fillet all around, 0.60 FEXX on the throat, no credit for end bearing | 2.00 |
| Telescoping pin | bolt shear 0.45 Fu per plane, hole bearing 2.4 d t Fu, rim bearing 1.8 Fy | 2.00 |
| Timber post | NDS column stability factor Cp, Ke = 1.0, CD = 1.0 | in NDS values |
| Wood bearing, side grain | NDS Fc-perp x Cb on the *effective* plate footprint | in NDS values |

Effective plate footprint: a plate only spreads load as far as its own bending strength allows. Using the AISC
base-plate method, the usable overhang beyond the pipe or screw is about 4.4 x the plate thickness at 565 psi (3.90 MPa)
(`checks.plate_effective_overhang`). A 1/4 in (6.3 mm) plate on a 1 in (25.4 mm) screw is therefore worth about 3 in (76.2 mm) square no matter
how large it is cut. Layer 3 case F4 checks this against a solid model with orthotropic pine.

Two numbers are reported for wood bearing. The *allowable* is the NDS value (565 psi (3.90 MPa) for Southern Pine No.2
dimension lumber, 375 psi (2.59 MPa) for 6x6 timbers [SP-DV]); NDS sets it at 0.04 in (1 mm) of crushing, so it is a deformation
limit. The *expected onset* is an estimate of the mean stress at which that crushing happens, 1.67 x the
allowable ([D245], recalled). The onset value is used only inside the stability model.

### Layer 2 stack model

The stack is a chain of two kinds of element:

- beam-columns for the pipe, the screw and a timber post, with yielding fiber sections (Fy from the material
  table, 0.5 % strain hardening) and corotational geometry, so plastic hinges and P-delta are captured;
- bearing interfaces wherever two bodies simply rest on each other: 48 compression-only springs across the
  contact width that lift off on one side and crush on the other. Wood-to-anything interfaces use the
  across-grain stiffness of the adjacent lumber (E-perp = 9.5 % of E [WH]) and a crushing plateau at the mean
  crushing stress. The nut on the cap plate is a steel-on-steel interface of the nut's width, so an unguided
  screw can rock on its nut exactly as a real one does. A guided screw (sleeve under the cap) is built in.

The head of the stack stays level, because it is pressed against the house, and carries the vertical load P.
One run applies P, then pushes the head sideways under displacement control and records the sideways force H
the stack returns. From that single curve:

- **tip-over lean**: the lean at which H falls to zero. Beyond it the stack falls unless something else holds
  the house. Quoted as the lower of the model value and the closed-form rocking estimate
  (`designs.sway_tip_angle`). The closed form ignores strain hardening of the screw, so it is the lower of the
  two wherever the screw hinges; the model can exceed it only by straining the screw toward its ultimate
  strength. Where the solver stops before the stack tips, the closed form alone is used.
- **peak sideways resistance** H/P: what the jack can resist from wind, people or a neighboring jack being run up.
- **lean at first screw yield**: where the screw starts to take a permanent bend.
- **sideways force on the house** at a given lean, for the braced case.

"Lean" is the head offset divided by the stack height, in degrees. A jack set on a seat that is not level, a
beam that has moved sideways and a jack kicked out of plumb all produce the same picture, so one sweep covers
the off-plumb cases in half-degree to multi-degree steps (0.5, 1, 2, 3, 4, 5, 7.5, 10 degrees are tabulated).

Free-standing allowable load at a given lean = tip-over load at that lean / 2.5, capped by the Layer 1
allowable. The 2.5 is the ratio Ellis applies to its tested shores [ELLIS]; it is applied here to a
mean-strength calculation, not to tests.

What the stack model leaves out: friction is assumed sufficient at every interface (the required coefficient
is H/P, tabulated in `results/tables/sideways_force_vs_lean.csv`; compare with roughly 0.2 to 0.5 for steel on
wood, an assumed range); thread slop in the nut; the bolt head touching the pipe wall as a secondary stop;
creep of wood under sustained load; out-of-plane behavior (the model is 2D and uses the weak direction).

### Layer 3 solid models

Second-order tetrahedra (C3D10), parts that touch are meshed as one conforming body. Where a mesh comes out with inverted elements (a Jacobian that is not positive at one of the four integration points the solver uses, from curved mid-side nodes on a small fillet or hole), its mid-side nodes are put on straight edges instead; meshes without inverted elements are unchanged (`Solid.mesh`, `straightened`). A model with contact surfaces is not run on such a mesh: the run stops and another mesh size is used, because faceted contact surfaces gave a wrong joint stiffness (four-bolt saddle, 0.3 in, 2026-12-17). Cases:

- V1 cantilever pipe: tip deflection and Euler buckling against closed form.
- F2 cap plate under the nut: elastic stress per kip and an elastic-plastic run to collapse, for four cap plates.
- F3 screw with the load off its axis: extreme-fiber stress against P/A + M/S.
- F4 steel base plate on an orthotropic Southern Pine block: bearing stress under 1/4 and 1/2 in (12.7 mm) plates.
- F5 whole-jack elastic buckling against an independent beam eigen-solver.

Known limits of these first cases: bonded interfaces cannot lift off (so F4 slightly flatters thin plates at their edges; the later cases in the table below have contact where it matters); threads
are not modeled; welds are not modeled as separate bodies; CalculiX linear buckling is known to misbehave on
some models [see bibliography, Software], so every buckling factor is paired with a beam-theory value.

## 3. Load cases

### Illustrative pier loads for a single-story stick-framed house

Dead load: floor 10 psf (0.479 kPa), roof plus ceiling 15 psf (0.718 kPa), walls 10 psf (0.479 kPa) of wall area. Live load: 40 psf (1.92 kPa) floor,
20 psf (0.958 kPa) roof ([IRC-LOADS], recalled). These are generic; measure the actual spans.

| Location | Tributary area | Load on one pier |
|---|---|---|
| interior floor pier, 6 x 6 ft (1.83 m) grid | 36 sq ft of floor | about 1.8 kip (8.01 kN) |
| interior floor pier, 8 x 8 ft (2.44 m) grid | 64 sq ft of floor | about 3.2 kip (14.2 kN) |
| interior pier under a bearing wall, 6 ft (1.83 m) spacing | floor plus 12 ft (3.66 m) of roof and ceiling | about 4.8 kip (21.4 kN) |
| perimeter pier, 6 ft (1.83 m) spacing, 28 ft (8.53 m) wide house | 3 ft (0.914 m) of floor, 9 ft (2.74 m) wall, 16 ft (4.88 m) of roof | about 4.8 kip (21.4 kN) |
| perimeter pier, 8 ft (2.44 m) spacing | same per foot | about 6.4 kip (28.5 kN) |

Lifting effect: a jack that raises its point above the neighbors picks up their share. Allow 1.5 to 2 times
the resting load while lifting, so 3 to 13 kip (57.8 kN) can appear at one jack.

### Cases run

| Case | What is varied | Where |
|---|---|---|
| LC1 hold, plumb | P up to the first limit state | Layer 1 tables |
| LC2 overload | P from 0.5 to 20 kip (89.0 kN) until the stack cannot stand | Layer 2 `stack_racking.csv` (status column) |
| LC3 lean / racking | head pushed to 14 degrees at each load | Layer 2 |
| LC4 off-axis load on the screw | 1, 2, 3, 5 degrees | Layer 3 F3 |
| LC5 what the jack stands on | pad, single 4x4, in-line stack, 2x6 shims, 6x6, crossed cribs, header, wet lumber | Layer 2 `cribbing_header_study.csv` |
| LC6 tall lifts | 2 to 8 ft (2.44 m) pipe bodies with 0 to 2 degree kinks at a mid-height joint; 2 to 8 ft (2.44 m) timber posts | Layer 2 |
| LC7 plate stiffness | 4 and 6 in (152 mm) plates, 1/4 and 1/2 in (12.7 mm) thick, on pine | Layer 3 F4 |

## 4. Reproducing the results

```bash
# Linux (Ubuntu 24.04 shown)
sudo apt-get install calculix-ccx libglu1-mesa libgl1 libosmesa6
pip install -r requirements.txt
python analysis/00_cad.py             # ~15 s   STEP files, renders, cut list
python analysis/01_hand_checks.py     # ~5 s    Layer 1 tables and figures
python analysis/02_stack_stability.py # ~5 min  Layer 2 sweeps
python analysis/03_solid_fea.py       # ~25 min Layer 3 (pass case names to run a subset: v1 f2 f3 f4 f5)
python analysis/04_cross_checks.py    # ~5 s    validation table
python analysis/05_design_sheets.py   # ~2 s    docs/design_sheets, decision table
python analysis/06_explorer.py        # ~1 s    docs/explorer/index.html
python analysis/07_findings.py        # ~1 s    docs/findings.md
```

Windows: use Python 3.11 to 3.13 and the same `pip install -r requirements.txt`. CalculiX is the one piece
not on PyPI; FreeCAD and PrePoMax both ship a Windows `ccx` executable. Set the environment variable `CCX`
to its full path before running `03_solid_fea.py`. The STEP files in `cad/step/` open directly in SolidWorks.
Each CalculiX deck is a plain text `.inp` in `results/fea/<case>/` and can be re-run alone with `ccx -i <case>`
or opened in PrePoMax or CalculiX CGX.
`OSJ_THREADS` sets the CalculiX thread count (default 2) and `OSJ_CCX_TIMEOUT` the run limit in seconds. The `.frd`,
`.12d`, `.cvg` and log files are not tracked; for a light copy of this repository,
`git sparse-checkout set --no-cone '/*' '!/results/fea/'` leaves out `results/fea/`.

The scripts are in Jupytext "percent" format: `jupytext --to ipynb analysis/*.py` turns each into a notebook
(copies are in `notebooks/`).

## Methods added for the McIlhenny house, cost and optimized builds

- **Load take-down** (`osj/house.py`, `analysis/09_mcilhenny.py`): line loads on the eave beams and the spine from unit loads, pier reaction = line load x spacing.
  Jack demands: 2 x the lifting reaction when braced (both neighbors unloaded), 1 x free-standing at 2 degrees, 1.5 x for turning the screw (the leading jack).
- **Lag screws** (`osj/checks.py`): NDS reference withdrawal W = 1800 G^1.5 D^0.75 per inch of thread, and the NDS yield-limit equations for a lag through a steel side plate, wood loaded across the grain.
  In the tip-over estimate a lag in tension is counted at twice its reference withdrawal value (mean ultimate is about 4.5 times), and the tip-over load is still divided by 2.5.
- **Guide clearance**: a screw in a guide can tilt by clearance / guide length before the guide acts. That angle is subtracted from the lean the jack tolerates (`guide_slop`).
  The M1 designs now carry 0.32 degree of it, which lowered their free-standing values by 2 to 4 %.
- **Head length along the beam** (`head_len`): a plate bears over 0.8 x the screw diameter plus 4.4 plate thicknesses each way, or over its whole length if stiffened by saddle lugs.
- **Tall designs** (`osj/tall.py`): a telescoping column is stepped (outer pipe, inner pipe, screw) in the beam eigen-solve, checked on the inner pipe, with the slip-joint slop added to the initial bow.
- **Spreader boards and pads** (`osj/house.py`): a header board is a double cantilever from the jack head, checked in bending, shear and bearing at 1.25 load duration; a pad board spreads load along its grain until bending governs under the soil pressure.
- **Cost** (`osj/cost.py`): whole sticks at listed cut lengths, first-fit packing of the cut list, for batches of 4, 10 and 16; a surplus-steel alternative by weight.
- **Design search** (`analysis/10_optimize.py`): full grid, Layer-1 limit states and the closed-form rocking estimate; the picks are then run through the stack model with every other design.
- **Ranking** (`analysis/11_cost_ranking.py`): scores and weights are stated in `docs/ranking.md`.

## Methods added for the low-clearance and joist jacks

- **Recessed nut** (`recess=True` in `osj/designs.py`): the jacking nut is welded through the base plate and hangs below it; the screw turns and carries a welded wrench nut; the head plate is loose.
  The screw is built in at the nut and the loose head is a hinge in the rocking model. Extra limit states: one fillet weld around the nut (a second is made but not counted), the wrench nut bearing on the head plate, plate shear around the nut,
  and first yield of the base plate around the nut.
- **Base plate around the nut**: the plate is a strip cantilevering from the nut under uniform pad pressure, stress 3 m^2 / (A t^2) per pound, times 2.0.
  The factor comes from two CalculiX models (`analysis/03_solid_fea.py f6`: 1.88 and 1.92). The allowable is first yield, with no further factor, because plastic collapse of the plate is about 2.5 times higher.
- **Pad hole**: the hole through the pad for the nut is taken off the base plate's bearing area.
- **Joist jacks** are rated under one 2x on edge (`design_site`), not under a 4x beam, in every table.
- **Joist demand** (`osj/house.py`): a prop at mid-span that brings a simply supported joist level carries 5/8 of the load on it; each inch past level adds 48 E I / L^3.
  The push at which that force alone brings the joist to its allowable bending stress is reported, and sets the most a joist jack should see.
- **Turning effort** (`analysis/15_low_clearance.py`): the power-screw formula with thread and collar friction equal. Sourced friction for dry and oiled steel; an estimate for grease, stated as one.
- **Measured dimensions replace nominal ones** where a seller's or maker's page gave them: coupling nut widths, Acme root diameters (`docs/bibliography.md`, section 9).

## 5. Solid cases added after the first release

Current numbers for every case below are in [`docs/solid_cases.md`](solid_cases.md), written from the tables by
`analysis/20_solid_cases.py`. This section says what each case models and what was learned about modeling it.
Options (environment variables) are listed in each case's header in `analysis/03_solid_fea.py`.

**How stress is read.** Plates meet nuts, pipes and welds at sharp corners, where the computed stress grows without
limit as the mesh is refined. Stress is therefore read as the largest von Mises value on a named face with nodes
within 3 mm (0.12 in (3 mm)) of that face's edges left out. A percentile over all nodes is not used: it lands on the corners
and moves with the mesh.

**How a collapse load is read.** Steel is A36 with a bilinear curve: 36 ksi (248 MPa) yield, 58 ksi (400 MPa) at
20 % strain. The load is raised in steps; collapse is the load at which the deflection of a named point reaches
three times the elastic line, read between load steps. A collapse load is margin, never a rating (section 6).

| case | what it models |
|---|---|
| f2d | C1 cap plate with the load on a 0.5 mm seat the nut's size and no nut: a lower bound on the plate's first yield, because the whole load arrives on a thin ring |
| f10 | C1 cap plate with the nut as a separate body in contact (friction 0.2), elastic: the estimate of first yield under a real loose nut |
| f2e | plastic collapse of the cap plate on its pipe stub, load on the seat; the seat yields like the plate (`OSJ_F2E_SEAT=plastic`), because an elastic seat bonded to a yielding plate holds its top face in and overstates collapse |
| f6c, f6e | X1 and X2 base plate around the recessed nut: elastic stress on the top face with the keep-out (f6c), plastic collapse (f6e) |
| f12 | head plate in bending (J1's channel head has its two lugs bonded on the plate and the 2x bearing between them): a stub of whatever the plate sits on, fixed below; the beam's pressure on a 0.5 mm pad the size of the bearing patch; elastic. Welded heads: screw end with the fillet weld. Loose heads (X1, X2): the top of the wrench nut, and one edge of it with the pressure rising linearly so that its resultant is over that edge (a beam out of square). Lag holes are not modeled |
| f5, f5t | elastic buckling of the whole jack with every joint bonded, against a stepped-beam eigenvalue |
| f11 | rocking of the screw between the nut seat and the beam under a sideways push: stub and cap plate fixed below; nut, screw at root diameter and head plate as one elastic-plastic body; a rigid level platen for the beam; steel contact at the nut seat and a wood layer at the head (friction 0.3). The wood is 1 in (25.4 mm) tall separate square columns at 0.5 in (12.7 mm) pitch whose stiffness and crushing stress, per unit of plan area, are the bearing stiffness and crushing pressure of the formula. Step 1 loads the platen, step 2 moves it sideways with large displacements on; the stack tips where the side force falls to zero. `OSJ_F11_MAP=1` instead maps where the steel yields under vertical load alone |
| f13 | the pin joint of the telescoping jack TS: a quarter model of both pipe stubs and the 5/8 in (15.9 mm) pin, all elastic-plastic, the pin in contact with its holes (no clearance, friction 0.2), the pipes' annular gap modeled; read as stiffness and the 3-times load |
| f14 | two loose plates of the shoring tools, elastic, read as f12. Rocker top plate: 4 x 6 x 1/2, 4 x 6 x 5/8 and 4 x 8 x 3/4 in (102 x 152 x 12.7, 102 x 152 x 15.9, 102 x 203 x 19.1 mm) on a 1 in (25.4 mm) round bar welded under its center line, the bar and its welds taken as a bonded strip 1 in wide, a 3-1/2 in (89 mm) beam pressing evenly on top. Toe plate: 3/4 x 4 and 1 x 3 in (19.1 x 102, 25.4 x 76 mm) flat bar standing 3 in (76 mm) out of a heel that holds it on both faces, load centered 1-1/2 in (38 mm) from the heel. Each is compared with its strip formula |
| f15 | wood crushing across the grain (cribs and pads: [`docs/site_kit.md`](site_kit.md)), quarter models, joints bonded, lower timber on a full support: one crossing of two 4x4s (dry and wet); a 4x4 post end on the edge of a 4x6 header, bare and through a 3-1/2 x 7-1/2 x 3/8 in (89 x 191 x 9.5 mm) plate; C1's base on a solid layer of 4x4s, bare and on a 6 x 6 x 3/8 in (152 x 152 x 9.5 mm) plate. Wood across the grain is isotropic at `data.E_perp`, flat from the mean crushing stress (`data.FC_PERP_MEAN_FACTOR` times Fc_perp) to 1.2 times it at 50 % strain; this leaves out the grain's stiffness along the piece, and where the load is on part of a face (the jack on a crib) an isotropic plastic material carries about three times its crushing stress, which wood is not known to do; those rows do not raise the hand allowable. The layer under the jack is a closed layer of loose pieces with a joint under the jack's center. Read: the load where the squeeze is 1.25 times the elastic line (the bend of the curve), the 3-times load (margin only), and the load where the steel plate first yields |
| f16 | the rocker's pin in its seat: a 1 in (25.4 mm) round bar in a lengthwise half of 1 in Sch 40 pipe (inside diameter 1.049 in (26.6 mm), and 1.082 in (27.5 mm) for a wall 12.5 % thin), a slice across the pin held in plane strain, steel elastic, frictionless contact, the pipe bonded to a 3/8 in (9.5 mm) plate along a strip 0.23 in (6 mm) wide. Read: the load on a 3-1/2 in (89 mm) pin at which the largest von Mises stress within 0.2 in (5 mm) of the contact, leaving out 3 mm around the edge of the pipe-to-plate joint (a notch that the welds fill), reaches 36 ksi (248 MPa). Compared with Hertz line contact, yield taken at a peak pressure of 1.67 Fy |
| f11 with `OSJ_F11_SLOPE` | the f11 model with the stack held upright and the beam tilted along its length instead of pushed sideways, steel elastic. Read: the stress in the screw between the nut and the head against the beam's slope, and the slope at which it reaches 36 ksi (248 MPa): what a welded head can follow. The screw is one piece with its nut and head, so it meets them at sharp corners whose peak stress grows with the mesh; the stress used is the nominal one of beam theory, fitted across seven slices of the free screw and carried to the nut's top face and the head. With a rocker build (C1R, C1AR, S1R) the half pipe, the bar and the loose top plate are modeled, the bar in contact with the pipe with the pin's friction (`OSJ_F11_PIN_MU`) |
| f8, f9 | benchmarks for the plastic set-up: the plastic hinge of a pipe cantilever against beam theory, and a clamped disc under pressure against plate theory |

**What the cases showed about modeling.**
- A nut meshed as one solid with its plate stiffens the plate and understates its stress; a load on a thin seat overstates it. The contact model sits between them.
- A reference model must have the part's geometry, material and probe point before two analyses are compared: a round nut for a hex one, an elastic seat on a yielding plate, or a different probe each moved a collapse load by 10 % or more.
- The underside of a thick plate next to its support still moves with the mesh after the keep-out; the smooth face opposite does not. Where the two differ, the larger is used and the mesh series is shown.
- CalculiX 2.21 and 2.22 did not converge with a tabular pressure-overclosure law in surface-to-surface contact; crushing wood is modeled with yielding columns instead.
- The loose head plates were first modeled on the bare screw end, which is not the design; those rows are kept in the table and labeled.

## 6. What is reported as a rating

Ratings are first yield. Where a solid model shows the peak stress that a strip formula misses, the design check is
the strip formula times the factor the solid models show, with no further factor: the X base plates (`RECESS_SCF`)
and the head plates (`HEAD_SCF_WELDED`, `HEAD_SCF_EDGE` in `osj/designs.py`). A plastic collapse load is worked out
to show how far a part is from failing once it has started to yield; it is never the load to put on a jack.
Free-standing ratings use the closed-form rocking estimate, which tips earlier than the solid model in every case
that has finished.

## 7. Reproducing on another machine

A fresh clone was run through the README's whole Reproduce list on a second machine (Windows, CalculiX 2.22;
the published tables are made on Linux with 2.21) and compared table by table with `tools/repro_compare.py` at a
2 % tolerance. Every script ran. What differed, and why:

- Gmsh does not give the same mesh on both machines (node counts differ by a fraction of a percent). At the coarsest
  meshes this moves a stress read next to a corner by up to 3 % (`fea_recess_base_keepout.csv`, `fea_cap_plate.csv`)
  and a plastic curve by about 2 %. The finer rows agree. Expect the same when you rerun: compare with the spread
  over meshes shown in `docs/solid_cases.md`, not with the last digit.
- One of the 24 rows of `tall_pipe_extension.csv` (24 in (610 mm), one-piece pipe) differed by 10 %: that sweep
  counted an OpenSees step that fails to converge as tipping, and the step at which that happens is not the same on
  both machines. Since 2026-11-30 the sweep takes the lower of the stack model and the closed-form rocking estimate
  at every load, as the short-jack sweeps do, and the closed form alone where the solver stops.
- The rocking curves (`rocking_curve_*`) differ after the tipping point, where the side force is near zero and the
  runs stop at different increments. The tip offsets agree.

## Changelog

- 2026-12-26: case f20 writes a moving mean beside each zone's highest value: the highest mean of the stress over all nodes within 1/2 in of one node in plates and bars ("moving 1 in mean"), and within 1/4 in on pipe walls ("moving 1/2 in mean"). A single node's value next to a line support or a contact line changes with the mesh; the mean over a patch of stated size does not sharpen that way. With the side push on TJ12's trial build the apron's highest node read 3,631 to 6,414 psi per 1,000 lb over five meshes and its moving mean 2,006 to 1,928. The moving means are check rows; ratings still read the highest value, and for the apron with the side push the section row above the stop. `OSJ_REUSE=1` rereads a kept result with the new rows.
- 2026-12-25: case f23's root reading (`OSJ_F23_ROOT=pjp`) gains a moving inch: the same 1 in window slid along the root in 0.1 in steps, beside the fixed 1 in bands. The fixed bands split a peak that sits on a band's edge (wings an odd number of inches long) and read low there; the toe-carriage page uses the moving inch. Rows written before this change have the fixed bands only.
- 2026-12-24: a case whose name is over 96 characters gets a short solver file name (its first 40 characters and 8 of the name's SHA-1; `Solid.job_name`); the case folder keeps the full name. On Windows the solver stopped at once, without a message, when folder and file name together passed 260 characters. Cases already solved under their long names are read as before.
- 2026-12-24: case f20 gains the trial value `OSJ_F20_ARM=t,h` (the two arms' flat bar), labeled in its rows like the other trial values.
- 2026-12-23: case f20 gains `OSJ_F20_PIPE_H` (with `OSJ_F20_PLAY=real`): a finer element size on the sleeve, its collars and the leaning mast alone, the rest of the carriage at `OSJ_F20_H`; rows are labeled "pipes <size>" and are not rated on until read against the uniform meshes.
- 2026-12-21: the toe-jack carriage is also rated on the groove-weld runs (`OSJ_F20_GROOVE=pjp`) and on the runs with the sleeve's real play (`OSJ_F20_PLAY=real`): both are in `toe.RATED_CASES`, and the de-rated figures for a beam on the tip or edge take the lower of the fused-joint and the groove-weld runs. Trial values for case f20, each with its own rows: `OSJ_F20_FRONT=t,w` (front bar), `OSJ_F20_COVER` and `OSJ_F20_PJP_LOSS` (the groove weld's cover fillet and unfused root; the hand figure beside the row uses the same value). Case f23: `OSJ_F23_WING=l,w` with `OSJ_F23_ROOT=pjp`. Case f17 (crib push): `OSJ_F17_CRUSH=<psi>` makes the wood plastic at that stress (the mean crushing stress across the grain, a margin value), rising 20 % over the next 100 % of strain; such pushes are check rows (`fea_crib_push_checks.csv`) shown beside the rigid-piece model and are not read into the side-force ratio.
- 2026-12-21: case f20 (toe-jack carriage) gains three options, each with its own rows: `OSJ_F20_GROOVE=pjp` models the toe-to-apron joint as the partial-penetration groove of the build (the root left unfused over 1/8 in each side of the apron's mid-plane, a 1/4 in cover fillet on the lip, the beam bearing beyond the fillet) and reads the joint by the inch of its length: the apron's force and moment on a slab just above the joint, put through the hand check's own formula (`results/tables/fea_toe_carriage_groove.csv`). `OSJ_F20_SIDE=<share>` adds a side force on the toe with the sleeve's end bands held along the radius only (free to turn on the mast) and the apron's edge held on a line where a swing guide stands at full lift; the stop's reaction is checked against statics (`fea_toe_carriage_side.csv`). `OSJ_F20_PLAY=real`, with the sleeve contact model, puts the mast at its own diameter, leaning in the sleeve until it bears at both ends. Case f23 (swing guide) gains `OSJ_F23_ROOT=pjp`: the wing held by its groove weld's two fused strips, the root's reactions read by the inch (`fea_toe_guides_root.csv`).
- 2026-12-21: cribs pushed sideways by a second method (`cribs.block_push`, `analysis/tools/T14_crib_blocks.py`): every piece a rigid body in the plane of the push, every crossing a strip of springs that only push, elastic or crushing at the mean crushing stress of wet lumber, with friction and the pieces' true rotations. It runs through the unloading of the windward crossings, where the solid pushes of the long cribs stop, to its peak (`results/tools/crib_block_push.csv`).
- 2026-12-17: a mesh rebuilt with straight-edged mid-side nodes is refused for models with contact (`Solid.write`); the four-bolt saddle row it gave at 0.3 in with 1/8 in holes is removed.
- 2026-12-16: a mesh with inverted quadratic elements is rebuilt with straight-edged mid-side nodes instead of failing in the solver (`Solid.mesh`). Two solver options for long collapse runs: `OSJ_LADDER_FIRST=1` starts on the first retry rung, `OSJ_STALL_MIN` stops a run whose increments have stopped coming so the next rung gets the time (native solver only).
- 2026-12-09: slope limits are rated at the lowest of the wood bed as modeled and 2 and 4 times stiffer (`designs.SLOPE_BEDS`; runs labeled `bed2`, `bed4` in `fea_slope.csv`), for the welded pier heads (`head_slope_limits.csv`: `slope_at_first_yield_deg` is now the rated value, `spring_bed_deg` the earlier one) and for the low-gap and joist builds (lowest of every base and bed run). The loose joist builds' rows are the as-built hex-nut runs. X1's button is closed with its seat-friction runs (0.05, 0.16).
- 2026-12-08: loose-head joist builds J1L and J1-CL (`designs.loose_jack`, `LOOSE_VARIANTS`; field `Jack.head_nut`, property `loose_head`): the hand checks treat the head as a hinge on the head nut, the collar's tack check now applies to any loose head, `designs.head_collar` may pick 1-1/4 in pipe, and `designs.loose_head_turning` compares the thread's torque on the screw with the friction on the head nut's top. Their section of `head_options.md` is written by `analysis/21_head_options.py` (`head_loose_compare.csv`, `head_loose_pieces.csv`, `head_loose_checks.csv`, `LOOSE_head.png`); case f11 run with the key J1L or J1-CL uses the build's own head nut; until those rows exist the page shows the earlier `loose` trial runs (a narrower nut) and marks them (`head_loose_slope.csv`). `cutlist` and `welds` list the head nut and collar of a loose head, so `cost.batch_cost` prices the whole build. The 3/4"-10 hex nut is priced singly at [USCC].
- 2026-12-08: case f19 (the wood over a tall build's head: a solid orthotropic beam against a turning square face, compared with the spring bed of `tall.head_ecc`); `tall.bed_ratio` reads its table and scales the bed, so `tall_slope.csv` and section 3a of `tall_lifts.md` change. Case f11: `OSJ_F11_BASE=pad` also for the pier jacks (whole body on its base plate on the pad), `OSJ_F11_SEAT_MU` (friction where a loose head sits), `OSJ_F11_BED` (wood bed that many times stiffer); the slope curve gains the side force per increment.
- 2026-12-08: X1 and X2 slope limits are the lower of the base held and the base on its pad (`head_slope_low_gap_joist.csv`); variants tried are in `head_slope_variants.csv` and a table on `head_options.md`. J1-C channel head in bending on three meshes (case f12).
- 2026-12-08: options of case f11 for trying head variants: `OSJ_F11_BUTTON` (a round button of that diameter, 1/8 in high, on the nut under a loose head plate), `OSJ_F11_HEAD=loose` (a pier or joist jack's head loose on a nut welded to the screw's top, not welded), `OSJ_F11_PAD_LAYERS` (one or two 2x under a low-gap base). The crib push's per-piece table skips output written from an increment that did not converge.
- 2026-12-07: the two open CAD models are compared for J1-C, TC and TS as well. Case f11 option `OSJ_F11_BASE=pad` sets a low-gap build's base plate on its wood pad (a slab with the layout's bearing stiffness, contact that can open) instead of holding it. A crib push writes where each piece is at its last increment (`crib_push_layers_*.csv`: travel, lift, tilt, slip on the layer below).
- 2026-12-07: slope limits for X1, X2, J1 and J1-C from case f11 (`results/tables/head_slope_low_gap_joist.csv`, a new section of `head_options.md`, rows in the guide).
- 2026-12-07: crib pushes repeated with the holding springs ten times softer and across the base pieces: the knee does not move with the springs, and across it is the same or up to 9 % lower. The build table rates each crib at the lowest ratio of its pushes; the 8-layer long crib has its own reading. `Solid.run` removes an earlier run's retry record before it starts.
- 2026-12-07: the crib build table's side force is the hand figure times the solid model's ratio at the knee (`cribs.side_ratio`); a crib without a reading takes the short crib's ratio for the same layers. Case f11 in slope mode takes the low-gap builds (X1, X2: nut through a base plate held at its underside, wrench nut on the screw, head plate loose on it with contact) and the joist builds (J1, J1-C: channel head with its lugs, under one 2x on edge from `designs.design_site`). A crib push that solves no increment now stops with exit code 3 and writes no row.
- 2026-12-07: crib pushes (case f17, push mode) are read at the knee of the push curve, the first point whose slope is under 10 % of the starting slope (`cribs.push_knee`, `results/tools/crib_push_readings.csv`), not at the largest force reached: the force keeps creeping up after the crib starts to rock, from the elastic wood and the springs that hold loose pieces. Two options for checking that reading: `OSJ_F17_SPRING` (lb/in on each loose piece, default 5) and `OSJ_F17_PUSH_DOF` (1 along the base layer's pieces, 2 across); such runs write `fea_crib_push_checks.csv`. Lapped shore rows repeated on finer meshes with no change.
- 2026-12-06: each portfolio page ends with what was checked for that build and what was not (`evidence.build_table`). Tall-lift tables carry metric values in every cell. `tools/build_site.py` builds the web site from the Markdown pages (`.github/workflows/pages.yml` publishes it); `CONTRIBUTING.md` added. Pages corrected where later work had overtaken them: findings sections 9 to 11, the first solid cases' known limits, the README's findings 4 and 13.
- 2026-12-06: `docs/evidence.md` (`analysis/23_evidence.py`, `osj/evidence.py`): each consideration with its method, assumptions and gaps; a build-by-consideration coverage table read from the result tables; how the designs changed and why; what was not done. `tools/doc_check.py` gains E5.
- 2026-12-06: `docs/guide.md` (`analysis/22_guide.py`): one lift at one pier, the builds, the tools beside them and the pages behind each figure; it reads existing tables and adds no analysis. The notice at the top of the guide and the README is `notes.DISCLAIMER`.
- 2026-12-03: f11 slope can turn the beam about any height above its underside (`OSJ_F11_PIVOT=<in>`), to bracket how far the underside slides over the head; the side push it causes sets most of the moment in a rocker build's screw.
- 2026-12-03: f11 rocker diagnostics (`OSJ_F11_PIVOT=bar`, `OSJ_F11_HEAD_MU`) and their readings (side force on the beam, the bar's shift in its pipe). The head options page takes the rocker's screw stress from the solid model in place of the friction estimate.
- 2026-12-02: f11 slope reads the screw's nominal stress (beam theory across the free screw) beside the peak stress, which sat on the screw's bonded corners and did not converge; `OSJ_F11_REREAD` reads results on disk again; rocker builds can be run in f11 with the bar in frictional contact with its half pipe.
- 2026-12-02: rocker-head builds C1R, C1AR and S1R (`designs.ROCKER_VARIANTS`, `docs/head_options.md`): the welded build with a half pipe on its head plate and a loose top plate on a 1 in bar. Checks: top plate strip, bar-in-pipe Hertz contact with the thin wall, friction moment into the screw from the solid model, free-standing with the rocking line as a hinge along the beam and as a 3 in steel bearing across it.
- 2026-12-02: f16 leaves the edge of the pipe-to-plate joint out of its reading and lists that stress beside it; the joint is a sharp notch in the model whose stress grew with the mesh. f15 ends the jack-on-a-crib case with the plate at 3 times the hand allowable. f14 adds the 1 x 4 in toe plate.
- 2026-12-01: checks for the shoring and repair tools start in their own tree (`osj/tools/`, `analysis/tools/`, `docs/tools/`, `results/tools/`): nails by the yield-limit equations, fastener groups by the elastic method, a ledger on studs, wedges, post feet and a beam sliding on its pier.
- 2026-12-01: solid case f16 (the rocker's pin in a half pipe) and the slope option of f11 (a welded head under a beam sloped along its length) added. f15: the layer of 4x4s under a jack is now separate pieces with a joint under the center (it was one slab), and the steel plate's readings are matched to the load by the step time stored with each result (they were matched by position, which was wrong whenever the solver skipped a requested output time). `fea.Solid.read_frd` returns the step time of each block.
- 2026-12-01: solid cases f14 (rocker top plate and toe plate of the shoring tools) and f15 (wood crushing under a crib crossing, a post end and a jack on a crib) added. `tools/repro_compare.py` reports a table in which no row finds its partner, and no longer compares node counts and other columns that describe the run.
- 2026-11-30: tall-pipe sweep (`tall_pipe_extension.csv`) takes the lower of the stack model and the closed form, as the short-jack sweeps do, and no longer counts a solver stop as tipping. Its free-standing figures fall by 20 to 60 %: for example the 36 in (914 mm) one-piece pipe at 1 degree of lean from 7,490 to 5,290 lb (23.5 kN). Case f13 (TS pin joint) added.
- 2026-11-30: X1 and X2 head plates made solid, centered by a tack-welded pipe-slice collar, screw end flush with the wrench nut; channel head of J1 added to case f12; section 7 added.
- 2026-11-29: head-plate bending check added to the design checks; X1's loose head plate changed from 3/8 to 1/2 in (12.7 mm) with a centering collar; pads, packers and cribs defined in `osj/kit.py`; pad hole and ground hole sizes unified; this page reorganised (results moved to `docs/solid_cases.md`).
- 2026-11-29: cases f12 (head plates) and the f11 yield map; f11 wood columns scaled for their gaps (earlier runs had them about 15 % weak).
- 2026-11-28: cases f6e, f5t, f10, f11; collapse of the X base plates worked out as margin, ratings left on first yield.
- 2026-11-28: case f9 (clamped disc); f2e seat made to yield with the plate.
- 2026-11-27: cases f2e (cap plate collapse, nut loose) and f8 (pipe hinge).
- 2026-11-25: cases f2c, f2d (cap plate under a loose nut); the 3 mm keep-out adopted for reading plate stress.
- 2026-12-04: Slope limits of both heads are rated with the beam turning about its mid-depth (`designs.SLOPE_PIVOT_IN`, 2.75 in for a 5.5 in deep beam), with the underside and the top as a bracket (`SLOPE_PIVOT_BRACKET`); the welded-head limits gain the slope at which the beam's edge crushes. The rocker's bar is left dry (`designs.ROCKER_BAR`): the solid model gives it no more screw stress than greased. The friction estimate table (`head_rocker_friction.csv`) is retired. f11 sideways push with elastic steel and elastic wood columns (`OSJ_F11_MAT=elastic`, `OSJ_F11_WOOD=columns_elastic`) gives the lean at which a jack tips over.
- 2026-12-04: New solid cases for the shoring tools: f17, a crib of 4x4s with contact at the crossings (layers can lift), 2 deg out of level with a 2 % side load, against the hand check of the hardest crossing; f18, two 4x4s lapped and clamped, against the frame model of `osj/tools/shores.py` (the slices next to a clamp are reported apart).
- 2026-12-06: `Solid.run` can retry a run that ends without converging down a ladder of changed decks (`OSJ_LADDER`, off unless named: smaller increments, softer contact, and only when named, elastic materials); the rung used is recorded in the row (`solver_rung`) and each attempt in `<job>_ladder.json`. f17: where the 6 x 6 seat would not reach the top pieces (the long crib) a solid top layer of three 4x4s carries it; push mode (`OSJ_F17_PUSH`) moves the seat sideways under load and writes `fea_crib_push.csv`.
- 2026-12-06: Retry ladder keeps the first attempt's `.sta`, `.cvg` and `.log` as `<job>_r0.*` when a later rung's result replaces them. f17 push mode: first increment 0.002 in of travel and at most 0.04 in a step for any travel; the row says whether the side force `peaked` (fell 2 % after its largest value) and the page prints "at least" where it did not; rows are kept per travel.
- 2026-12-06: Tool pages as built: `docs/tools/shores.md` gains the shore fixed the maker's way (both clamps on the lower post, 12 in apart), its cut list, cost, drawing, build and use steps, with the allowable at that clamp spacing; new `docs/tools/cribs.md` (T04) for cribs, the crib seat and the post bearing plate, with cut lists, cost, drawing, steps and the hand checks beside the solid models (f15, f17).
- 2026-12-06: Tall lifts: the 4x6 and 6x6 bending values are confirmed against the grading bureau's tables [SPIB-DV]; the creep factor is a named constant (`tall.CREEP`: 1.5 seasoned, 2.0 wet) and the sideways-deflection plot uses 2.0 for the treated posts (it used 1.5); the 2 % brace allowance is cited as a rule of thumb [BRACE-2PCT]. Only the NDS 15.4 equation itself stays marked as not re-read.
- 2026-12-06: Tall lifts under a sloped beam (`tall.head_ecc`, `tall.allowable_on_slope`, section 3a of `docs/tall_lifts.md`, `tall_slope.csv`): the head eccentricity from the beam as a bed of springs and the post's own bending, in place of the fixed depth/6 where the slope is known. f18 can place its clamp blocks at the frame model's positions (`OSJ_F18_CLAMP_C=3.0`), so a lap of 18 in gives the maker's 12 in between clamps.
