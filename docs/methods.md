# Methods, load cases and assumptions

Units are inch, pound-force and psi. 1 kip = 1,000 lb.
Source tags such as [SP-DV] refer to `docs/bibliography.md`.

## 1. What is being analysed

A shop-built screw jack under a wood beam of a single-storey, stick-framed, pier-and-beam house, with whatever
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
| Turning under load | flank pressure limit 1,450 psi steel-on-steel [INV-PS]; an operating limit, not a strength | - |
| Nut seat bearing | AISC 360 J7, 1.8 Fy on the seat annulus | 2.00 |
| Cap plate bending | yield line for a stiff punch (the nut) on a plate simply supported at the pipe wall; checked against solid FE (findings, section 3) | 1.67 |
| Cap plate punching shear | 0.6 Fy on the cylinder under the nut | 1.50 |
| Pipe body | AISC 360 E3, K = 2.1 on the full jack height (free to sway) and K = 1.0 (top held) | 1.67 |
| Welds | fillet all round, 0.60 FEXX on the throat, no credit for end bearing | 2.00 |
| Telescoping pin | bolt shear 0.45 Fu per plane, hole bearing 2.4 d t Fu, rim bearing 1.8 Fy | 2.00 |
| Timber post | NDS column stability factor Cp, Ke = 1.0, CD = 1.0 | in NDS values |
| Wood bearing, side grain | NDS Fc-perp x Cb on the *effective* plate footprint | in NDS values |

Effective plate footprint: a plate only spreads load as far as its own bending strength allows. Using the AISC
base-plate method, the usable overhang beyond the pipe or screw is about 4.4 x the plate thickness at 565 psi
(`checks.plate_effective_overhang`). A 1/4 in plate on a 1 in screw is therefore worth about 3 in square no matter
how large it is cut. Layer 3 case F4 checks this against a solid model with orthotropic pine.

Two numbers are reported for wood bearing. The *allowable* is the NDS value (565 psi for Southern Pine No.2
dimension lumber, 375 psi for 6x6 timbers [SP-DV]); NDS sets it at 0.04 in of crushing, so it is a deformation
limit. The *expected onset* is an estimate of the mean stress at which that crushing happens, 1.67 x the
allowable ([D245], recalled). The onset value is used only inside the stability model.

### Layer 2 stack model

The stack is a chain of two kinds of element:

- beam-columns for the pipe, the screw and a timber post, with yielding fibre sections (Fy from the material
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
- **peak sideways resistance** H/P: what the jack can resist from wind, people or a neighbouring jack being run up.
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
creep of wood under sustained load; out-of-plane behaviour (the model is 2D and uses the weak direction).

### Layer 3 solid models

Second-order tetrahedra (C3D10), parts that touch are meshed as one conforming body. Cases:

- V1 cantilever pipe: tip deflection and Euler buckling against closed form.
- F2 cap plate under the nut: elastic stress per kip and an elastic-plastic run to collapse, for four cap plates.
- F3 screw with the load off its axis: extreme-fibre stress against P/A + M/S.
- F4 steel base plate on an orthotropic Southern Pine block: bearing stress under 1/4 and 1/2 in plates.
- F5 whole-jack elastic buckling against an independent beam eigen-solver.

Known limits: bonded interfaces cannot lift off (so F4 slightly flatters thin plates at their edges); threads
are not modelled; welds are not modelled as separate bodies; CalculiX linear buckling is known to misbehave on
some models [see bibliography, Software], so every buckling factor is paired with a beam-theory value.

## 3. Load cases

### Illustrative pier loads for a single-storey stick-framed house

Dead load: floor 10 psf, roof plus ceiling 15 psf, walls 10 psf of wall area. Live load: 40 psf floor,
20 psf roof ([IRC-LOADS], recalled). These are generic; measure the actual spans.

| Location | Tributary area | Load on one pier |
|---|---|---|
| interior floor pier, 6 x 6 ft grid | 36 sq ft of floor | about 1.8 kip |
| interior floor pier, 8 x 8 ft grid | 64 sq ft of floor | about 3.2 kip |
| interior pier under a bearing wall, 6 ft spacing | floor plus 12 ft of roof and ceiling | about 4.8 kip |
| perimeter pier, 6 ft spacing, 28 ft wide house | 3 ft of floor, 9 ft wall, 16 ft of roof | about 4.8 kip |
| perimeter pier, 8 ft spacing | same per foot | about 6.4 kip |

Lifting effect: a jack that raises its point above the neighbours picks up their share. Allow 1.5 to 2 times
the resting load while lifting, so 3 to 13 kip can appear at one jack.

### Cases run

| Case | What is varied | Where |
|---|---|---|
| LC1 hold, plumb | P up to the first limit state | Layer 1 tables |
| LC2 overload | P from 0.5 to 20 kip until the stack cannot stand | Layer 2 `stack_racking.csv` (status column) |
| LC3 lean / racking | head pushed to 14 degrees at each load | Layer 2 |
| LC4 off-axis load on the screw | 1, 2, 3, 5 degrees | Layer 3 F3 |
| LC5 what the jack stands on | pad, single 4x4, in-line stack, 2x6 shims, 6x6, crossed cribs, header, wet lumber | Layer 2 `cribbing_header_study.csv` |
| LC6 tall lifts | 2 to 8 ft pipe bodies with 0 to 2 degree kinks at a mid-height joint; 2 to 8 ft timber posts | Layer 2 |
| LC7 plate stiffness | 4 and 6 in plates, 1/4 and 1/2 in thick, on pine | Layer 3 F4 |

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

## Added for the McIlhenny house, cost and optimised builds

- **Load take-down** (`osj/house.py`, `analysis/09_mcilhenny.py`): line loads on the eave beams and the spine from unit loads, pier reaction = line load x spacing.
  Jack demands: 2 x the lifting reaction when braced (both neighbours unloaded), 1 x free-standing at 2 degrees, 1.5 x for turning the screw (the leading jack).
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

## Added for the low-clearance and joist jacks

- **Recessed nut** (`recess=True` in `osj/designs.py`): the jacking nut is welded through the base plate and hangs below it; the screw turns and carries a welded wrench nut; the head plate is loose.
  The screw is built in at the nut and the loose head is a hinge in the rocking model. Extra limit states: one fillet weld round the nut (a second is made but not counted), the wrench nut bearing on the head plate, plate shear round the nut,
  and first yield of the base plate round the nut.
- **Base plate round the nut**: the plate is a strip cantilevering from the nut under uniform pad pressure, stress 3 m^2 / (A t^2) per pound, times 2.0.
  The factor comes from two CalculiX models (`analysis/03_solid_fea.py f6`: 1.88 and 1.92). The allowable is first yield, with no further factor, because plastic collapse of the plate is about 2.5 times higher.
- **Pad hole**: the hole through the pad for the nut is taken off the base plate's bearing area.
- **Joist jacks** are rated under one 2x on edge (`design_site`), not under a 4x beam, in every table.
- **Joist demand** (`osj/house.py`): a prop at mid-span that brings a simply supported joist level carries 5/8 of the load on it; each inch past level adds 48 E I / L^3.
  The push at which that force alone brings the joist to its allowable bending stress is reported, and sets the most a joist jack should see.
- **Turning effort** (`analysis/15_low_clearance.py`): the power-screw formula with thread and collar friction equal. Sourced friction for dry and oiled steel; an estimate for grease, stated as one.
- **Measured dimensions replace nominal ones** where a seller's or maker's page gave them: coupling nut widths, Acme root diameters (`docs/bibliography.md`, section 9).



## Addendum 2026-11-25: cap plate under a loose nut (cases f2c, f2d)

Case f2 meshes the nut and screw as one solid with the cap plate. A real nut sits loose on the plate, and a fused nut
stiffens the middle of the plate. Case f2d loads the C1 plate through a 0.5 mm seat the nut's size, with no nut,
as the study `osj_c1_cap_plate` in `handoff/solidworks/` does.

| C1 cap plate, per kip | fused nut (f2/f2c) | loose nut, seat (f2d) |
|---|---|---|
| 99.5th percentile von Mises, all plate nodes | 16.0–16.4 MPa | 25.2–25.7 MPa |
| same, nodes within 3 mm of the pipe junction, hole and nut edge left out | 11.1–11.7 MPa | 17.1–17.2 MPa |
| median von Mises in the plate | 1.6–1.7 MPa | 3.5–4.6 MPa |

The fused nut, not the sampling, is what made f2's figure low. A second analysis of the seat-loaded plate is in
`solidworks/comparison/`. The 99.5th percentile over all nodes still moves with the mesh, because it lands on
the singular corners; the keep-out figure barely moves.

With the nut loose, C1's cap plate first yields locally at about 9,900 lb, not 15,150 lb. That is still above C1's
braced allowable (8,800 lb, wood bearing governs) and well below the plate's yield-line strength (12,500 lb
allowable), so no rating changes, but the margin to first local yield is 1.1 rather than 1.7. The other designs'
f2 figures (D1, D3) use the same fused nut and are high by a similar ratio; only C1 has been rerun.

## Addendum 2026-11-27: cap plate collapse with the nut loose (case f2e)

The plastic run of case f2 is repeated with the load on a 0.5 mm elastic round seat the nut's size (as f2d), on an
elastic-plastic plate and pipe stub (A36: 36 ksi, 58 ksi at 20 % strain). Collapse is read as in f2, where the
deflection reaches three times the elastic line.

| C1 cap plate | nut fused (f2) | nut loose, seat (f2e) | hand yield line, simple / clamped edge |
|---|---|---|---|
| collapse load | 33,070 lb | 25,980 lb (plate mesh 0.14 in), 25,620 lb (0.085 in) | 20,880 / 41,750 lb |

With the nut loose the plate collapses at about 25.6 kip (read between load increments; the finer mesh is 1.4 %
lower), still above the simply supported yield-line estimate and 2.9 times C1's braced allowable (8,800 lb). A second
analysis of the same stub (`solidworks/comparison/`) gives a lower collapse load; case f8 (the plastic hinge of the
36 in pipe, against beam theory) checks this repo's plasticity set-up on a case with a closed form. The rating does not
change either way.

Case f8 (2026-11-27): the 36 in pipe's plastic hinge, the same A36 bilinear material and the same 3-times rule,
gives 3,629.7 N in CalculiX against 3,628.8 N from beam theory (the run stopped on its time limit after the
crossing). The plasticity set-up used for f2e is therefore right for bending of a section; the cap plate's lower
collapse load in the second analysis comes from how the two programs treat the plate, not from the material input.

## Addendum 2026-11-28: the clamped-plate benchmark (case f9) and the seat in f2e

Case f9 is a solid A36 disc, 7.5 in across and 3/8 in thick, rim clamped, uniform pressure, with the same bilinear
material and 3-times rule as f2e. Centre deflection per 100 psi: 0.00228 in at both meshes (thin-plate theory
0.00221 in; shear adds the rest at radius / thickness 10). Limit pressure: 1,204 psi (mesh 0.12 in), 1,180 psi
(0.085 in), against 1,013 psi for a perfectly plastic Tresca plate (no hardening, no 3-times rule). A second analysis
of the same disc is in `solidworks/comparison/`.

The disc has no seat, and on it the two analyses agree. On the C1 stub they did not until the seat was looked at: in
f2e the 0.5 mm seat was an elastic ring bonded to the plate's top face. Once the plate yields, a ring that cannot
yield holds the top face in, which stiffens the plate. Run with the seat yielding like the plate (`OSJ_F2E_SEAT=plastic`,
as one body would), C1's cap plate collapses at about 23 kip instead of 26 kip. A real nut is loose and does not hold
the face at all, so the yielding-seat figure is the one to use: about 2.6 times C1's braced allowable (8,800 lb).

## Addendum 2026-11-28 (2): collapse of the X base plates, contact cases, first coarse results

New solid cases in `analysis/03_solid_fea.py`. The figures below are coarse first runs (mesh sizes given); finer
meshes replace them in the tables as they finish.

| case | question | coarse result |
|---|---|---|
| f6e | plastic collapse of the X1 and X2 base plates round the recessed nut (A36 bilinear, 3-times rule, a top corner followed) | X1 20,070 lb, X2 38,600 lb (plate mesh 0.14 in; both runs stopped on their time limit after the crossing) |
| f2e for C1A and S1 | the same cap-plate collapse as C1 | no collapse up to 34,810 lb (deflection 1.9 and 1.1 times the elastic line there); the 3 in pipe under the plate squashes at about 35,100 lb, so the plate is not the weak part |
| f10 | C1 cap plate with the nut as a separate body in contact (friction 0.2), elastic | underside stress 14.6 MPa per kip with the 3 mm keep-out (mesh 0.2 in), against 19.4 MPa per kip for load on a thin seat (f2d): a real nut spreads the load |
| f5t | TS at full extension, every joint bonded: elastic buckling | stepped-beam value 12,020 lb; solid run pending |
| f11 | rocking of the screw between the nut seat and the beam under a sideways push (the free-standing check) | C1 at 9,000 lb, mesh 0.3 in: side force peaks at 1,320 lb at 0.16 in offset and is still 810 lb at 0.60 in, where the run stopped on its time limit; the formula tips at 0.65 in |

For X1 and X2 the first-yield ratings (7.1 and 14.4 kip) are a local yield at the nut weld line; the plate carries
about 2.7 times that before it deflects three times the elastic line. Ratings are unchanged until the finer meshes
and the second analysis are in.

Case f11's model: pipe stub and cap plate fixed below; nut, screw (root diameter) and head plate as one
elastic-plastic body; a rigid level platen for the beam. Steel contact at the nut seat (friction 0.3) and the wood's
bearing stiffness at the head (linear, no tension, friction 0.3). Step 1 loads the platen, step 2 moves it sideways
with large displacements on; the stack tips where the side force falls to zero. The formula
(`designs.sway_tip_angle`) caps the wood pressure at its crushing value. The solid model does not: a capped
pressure-overclosure table did not converge in CalculiX 2.21. Where the wood would crush, the model therefore tips
later than the formula, and the formula stays the rating.

Options: `OSJ_F6E_KEYS`, `OSJ_F6E_F` (mesh factors), `OSJ_F2E_KEYS`, `OSJ_F2E_SEAT`, `OSJ_F6C_KEYS`, `OSJ_F6C_F`,
`OSJ_F5T_H`, `OSJ_F10_H`, `OSJ_F10_LB`, `OSJ_F11_KEYS`, `OSJ_F11_LB`, `OSJ_F11_H`, and for all cases `OSJ_THREADS`
and `OSJ_CCX_TIMEOUT` (seconds).

## Addendum 2026-11-29: finer meshes for the new cases; what is reported as a rating

Ratings stay on first yield. A plastic collapse load is worked out to show how far a part is from failing once it
has started to yield; it is never the number to load a jack to.

| case | result at the finest mesh run | meshes |
|---|---|---|
| f6e, X1 base-plate collapse | 19,050 lb | 20,070 / 19,360 / 19,050 lb at plate mesh 0.14 / 0.093 / 0.07 in |
| f6e, X2 base-plate collapse | 37,870 lb | 38,600 / 37,870 lb at 0.14 / 0.093 in |
| f6c, X2 elastic stress, keep-out | 14.17 MPa per kip | 15.68 / 14.38 / 14.17 at mesh factor 1 / 1.5 / 2 |
| f2e, C1A and S1 cap plate | no collapse up to 34,810 lb | the same at 0.14 and 0.085 in |
| f5t, TS bonded buckling | 12,037 lb | one mesh (0.3 in, 135k nodes); stepped beam 12,024 lb |
| f10, C1 nut in contact | 15.9 MPa per kip under the plate, first local yield about 15,600 lb | 14.6 / 15.5 / 15.9 MPa per kip at 0.2 / 0.14 / 0.09 in, still rising about 3 % a step |

X1 and X2: the plates collapse at about 2.7 and 2.6 times their first-yield figures (7.1 and 14.4 kip). The ratings
stay at first yield. A second analysis of both plates is in `solidworks/comparison/`.

C1 cap plate: with the nut modelled as a separate body in contact, the plate first yields locally at about 15.6 kip.
The thin-seat model of 2026-11-27 (9.9 kip) puts the whole load on a 0.5 mm ring and is the lower bound; the fused
nut of case f2 (15.2 kip) happens to land near the contact value. C1's braced allowable (8,800 lb) is below all
three, so nothing in the rating changes; the contact figure is the one to quote for the plate itself once the next
mesh confirms it.

Rocking (f11) with the wood modelled by a linear bearing stiffness: C1 at 9,000 lb tips at 1.14 in of offset (3.5
degrees), C1 at 6,000 lb at 1.48 in and C1A at 9,000 lb at 2.05 in, all later than the formula (0.65, 1.11 and
1.19 in), as expected for wood that cannot crush. C1 at 12,000 lb did not converge and S1 stopped after four
increments. Since 2026-11-29 the case has a wood layer that can crush (`OSJ_F11_WOOD=columns`, the default): 1 in
tall separate square columns, 0.5 in pitch, stiffness equal to the bearing stiffness, yielding at the crushing
pressure, in contact with the head (friction 0.3). `OSJ_F11_WOOD=linear` gives the earlier model. First coarse run
(C1, 9,000 lb, mesh 0.3 in): side force 1,150 lb at 0.11 in against 1,270 lb for the linear law at the same offset (mesh 0.2 in);
the run stopped on its time limit there. The free-standing ratings stay on the formula.

## Addendum 2026-11-29 (2): rocking load sweep, C1 head plate, X2 collapse

Rocking (f11, mesh 0.2 in, wood columns scaled for their gaps; the runs of the addendum above had columns about
15 % weak, which moved the 9,000 lb result by 1 %):

| C1 load | tip offset, solid | lean | formula |
|---|---|---|---|
| 6,000 lb | 1.50 in | 4.5 deg | 1.11 in |
| 9,000 lb | 1.15 in | 3.5 deg | 0.65 in |
| 10,000 lb | 1.07 in | 3.3 deg | 0.55 in |
| 11,000 and 12,000 lb | no sideways step converges | | 0.47 and 0.39 in |

With the steel kept elastic (`OSJ_F11_MAT=elastic`) the 12,000 lb case runs past 1 in of offset, so the failure
above 10,000 lb comes from yielding steel, not from the contact. C1A and S1 at 9,000 lb stop at 0.3 to 0.5 in of
offset with yielding on or off and with sideways steps a quarter the size (`OSJ_F11_INC=0.004`); those two models
are not yet usable. The formula tips earlier than the solid model in every finished case and stays the rating.
Other options: `OSJ_F11_RUN` (label), `OSJ_F11_MU` (friction), `OSJ_F11_OUT` (table name).

Where C1 yields under plain vertical load (`OSJ_F11_MAP=1`, mesh 0.3 in, load in ten steps to 12,000 lb,
`results/tables/fea_rocking_yield_map.csv`): the 3/8 in head plate is first, between 6,000 and 7,200 lb, at its
joint with the screw; the screw follows by 8,400 lb and the cap plate by 9,600 lb, all local. At 12,000 lb about
9 % of the head plate's nodes have yielded against 3 % of the cap plate's. This is one coarse mesh with a sharp
corner where the weld fillet would be, so the load is an indication, not a figure to quote. A strip estimate
agrees in size: half the load at about 1 in from the centre across a 4 in line of 3/8 in plate gives 36 ksi at
roughly 6.5 kip. The checks in `osj/designs.py` have bearing under the head plate but no bending check for it.
C1's braced allowable is 8,800 lb, so the head plate needs its own case (fillet modelled, keep-out, mesh ladder)
and a hand check before that figure is confirmed. S1's head plate is 3/4 in thick, four times as stiff in bending.

X2 base-plate collapse, CalculiX: unchanged (37,870 lb). The second analysis in `solidworks/comparison/` now has
one finer mesh.

## Addendum 2026-11-29 (3): head-plate bending (case f12), J1 buckling

Case f12 (see its header in `analysis/03_solid_fea.py`): the head plate on a stub of the screw, the beam's pressure
on the bearing patch, elastic. First coarse run, plate mesh 0.15 in (`results/tables/fea_head_plate.csv`):

| design | head plate | first yield of the head plate | strip hand value | allowable now |
|---|---|---|---|---|
| C1 | 4 x 6 x 3/8, welded | 9,760 lb | 10,550 lb | 8,800 lb |
| C1A | 4 x 6 x 3/8, welded | 10,330 lb | 10,750 lb | 9,200 lb |
| S1 | 4 x 8 x 3/4, welded | 16,180 lb | 19,480 lb | 15,330 lb |
| X1 | 4 x 6 x 3/8, loose | 6,630 lb | 9,180 lb | 7,110 lb |
| X2 | 4 x 8 x 3/4, loose | 12,960 lb | 18,790 lb | 14,410 lb |
| TS | 4 x 8 x 1/2, welded | 12,250 lb | 13,500 lb | |

The first-yield column has no safety factor; the allowables do. For X1 and X2 the head plate yields below the
present allowable, and for the others it is within 10 % above it, so the head plate will govern or nearly govern
once it is in the checks. Nothing is changed in `osj/designs.py` until the finer meshes and the second analysis are
in. The X heads are modelled as a plate resting on the screw's end with no weld; their swivel detail is not
modelled. Lag holes in the plates are not modelled.

J1 whole-jack buckling (case f5, bonded): 25.3 kip, stepped beam 27.5 kip. J1-C has the C1 stack and the same
result as C1.

## Addendum 2026-11-29 (4): head-plate check in the design checks; X1 head plate 1/2 in

Finer meshes and the second analysis (`solidworks/comparison/`) for case f12, head plate on the welded screw end:
first yield C1 9,680 lb, C1A 10,240 lb, TS 12,760 lb (within 2 to 4 % over three meshes); S1 17,460 lb, still
changing on the finest mesh. In the thin plates the largest stress is on the smooth top face.

Correction for X1 and X2: their loose head plate rests on the top of the wrench nut (1-1/2 and 2-3/8 in across
flats), not on the bare screw end, which is what the first f12 rows for them modelled (kept in the table, support
"screw end at root diameter"). With the right support, at 4 elements through the plate:

| head plate | flat on the nut | on one edge of the nut | 0.5 in contact (rounded screw end) |
|---|---|---|---|
| X1, 4 x 6 x 3/8 | 11,360 lb | 5,660 lb | 4,700 lb |
| X1, 4 x 6 x 1/2 | 14,810 lb | 8,000 lb | |
| X2, 4 x 8 x 3/4 | 25,710 lb | 15,330 lb | 11,720 lb |

"On one edge" is the worst case of a beam out of square: all the load on a 1/4 in strip at one flat of the nut,
the beam's pressure rising linearly so that its resultant is over the strip. The bearing patch grows with the
plate's thickness (the effective-footprint rule), which is why the 1/2 in plate gains less than its thickness
squared.

Changes made:
- X1's loose head plate is 1/2 in (was 3/8 in), with a 1/4 in slice of 2 in pipe welded under it round the nut to
  keep it centred. X1 stands 2 in above its pad (was 1-7/8 in). Its allowable is unchanged (7,110 lb, base plate).
- `osj/designs.py` has a new check, "head plate: first yield in bending": the strip formula times the factor the
  solid models show (1.15 for a plate welded on the screw end; 1.30 falling to 0.95 with overhang for a loose plate
  on one edge of its nut), no further factor, as for the X base plates. The effective-footprint rule already kept
  the bearing patch to what the plate can spread, which is why wood bearing still governs most designs.
- Allowables that change: D1-A 5,660 to 5,110 lb (1/4 in head plate) and M1 10,630 to 10,230 lb (loose 1/2 in
  head); both are now governed by the head plate. The steel-only figures of C1, C1A, S1, D3-B and D4 drop without
  changing what governs. Heads with stiffeners (J1, J1-C) and nut-only tops have no such check.
