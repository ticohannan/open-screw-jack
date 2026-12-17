# What was checked, how, and what is missing

> **Read this first.** Tico Hannan is an engineer, but he is not your engineer and you are not his client. These pages are calculations shared for study: not a design for your house and not professional advice. Nothing here has been load-tested. Before you build any of it or put it under a real structure, hire a licensed engineer under contract for your job, and test and validate what you build.

This page is for an engineer deciding how far to trust these designs. It lists every consideration that was analyzed, the method and its assumptions, which builds it was run for, and what was left out. Nothing here was measured or load-tested: every entry is a calculation.

Three levels of method are named throughout:

- **hand**: a closed-form check (AISC 360, NDS, plate and contact formulas), coded in `osj/checks.py` and run for every build.
- **model**: a beam, frame or stack model (OpenSeesPy, PyNite, a beam eigen-solver).
- **solid FE**: CalculiX solid elements, with contact, yielding steel and crushing wood where the case needs them. Every solid case reports its mesh, its node count and whether the run reached the end of its load step. A run that stopped early is kept and counted here; it still gives a result up to where it stopped (a push to tipping is meant to stop), and the page of the case says how it is read.

Each solver was first made to reproduce a known answer (beam deflection, Euler buckling, rigid-block rocking, a clamped plate, a pipe hinge); those ratios are in [`findings.md`](findings.md) section 1 and [`solid_cases.md`](solid_cases.md).

## Coverage at a glance

**none** means the consideration applies to the build and was not analyzed. n/a means the build has no such part.

| consideration | [X1](portfolio/X1.md) | [X2](portfolio/X2.md) | [C1A](portfolio/C1A.md) | [C1](portfolio/C1.md) | [S1](portfolio/S1.md) | [J1](portfolio/J1.md) | [J1-C](portfolio/J1-C.md) | [TC](portfolio/TC.md) | [TS](portfolio/TS.md) | load test |
|---|---|---|---|---|---|---|---|---|---|---|
| [Strength when plumb: every part in the load path](#plumb) | hand | hand | hand | hand | hand | hand | hand | hand | hand | none |
| [Head plate bending under the beam](#head) | hand + solid FE | hand + solid FE | hand + solid FE | hand + solid FE | hand + solid FE | hand + solid FE | hand + solid FE | n/a | solid FE | none |
| [Cap plate under the nut (pier jacks)](#cap) | n/a | n/a | hand + solid FE | hand + solid FE | hand + solid FE | hand | hand | n/a | n/a | none |
| [Recessed base plate (low-gap jacks X1 and X2)](#recess) | hand + solid FE | hand + solid FE | n/a | n/a | n/a | n/a | n/a | n/a | n/a | none |
| [Steel bearing on wood](#wood) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | hand + solid FE (generic case) | none |
| [Threads: holding, and turning under load](#threads) | hand | hand | hand | hand | hand | hand | hand | hand | hand | none |
| [Welds](#welds) | hand | hand | hand | hand | hand | hand | hand | hand | hand | none |
| [Lean, racking and tipping when the jack stands free](#lean) | model | model | model + solid FE | model + solid FE | model + solid FE | model | model | hand | hand | none |
| [A beam whose underside is not level](#slope) | solid FE | solid FE | solid FE | solid FE | solid FE | solid FE | solid FE | hand + solid FE (generic case) | hand + solid FE (generic case) | none |
| [Buckling of the whole jack and of tall posts](#buckling) | hand | hand | hand + solid FE | hand + solid FE | hand + solid FE | hand + solid FE | hand | hand + model | hand + model + solid FE | none |
| [Pin through telescoping pipes (TS)](#pin) | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | solid FE | none |
| [Geometry and mass](#geometry) | CAD check | CAD check | CAD check | CAD check | CAD check | CAD check | CAD check | CAD check | CAD check | none |
| [Load that arrives suddenly](#sudden) | hand + model | hand + model | hand + model | hand + model | hand + model | hand + model | hand + model | model (generic case) | model (generic case) | none |
| [The ground under each pad, crib, carriage, shore and raker](#ground) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | hand (generic case) | none |
| [Second analysis in SolidWorks Simulation](../solidworks/comparison/README.md) | 3 studies | 3 studies | 2 studies | 4 studies | 2 studies | 2 studies | 1 studies | **none** | 2 studies | none |

## Each consideration

<a id="plumb"></a>
### Strength when plumb: every part in the load path

**Question.** With the load straight down the screw and the beam held sideways, which part reaches its limit first, and at what load?

**How it was checked.** A closed-form check of each part in turn: the screw as a column between nut and head (yield and buckling, K = 2.0), thread stripping, thread flank pressure while turning, the nut on the cap plate, the body pipe as a column in the sway and top-held modes, the fillet welds (no end bearing counted), the head and base plates in bending, and the plates bearing on side-grain wood (NDS, Southern Pine No.2). Steel checks follow AISC 360 with its safety factors; plate bending is rated at first yield with no further factor; wood bearing uses the NDS allowable. The lowest allowable is the rating printed in the decision table.

**Assumes.** Code-minimum yield for each steel (the values are in `osj/data.py` and on each design sheet), full-size sound welds, dry lumber unless a wet row is shown, load centered on the head.

**Not covered.** Measured material strength; weld quality; any load test.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`decision_table.md`](decision_table.md).

<a id="head"></a>
### Head plate bending under the beam

**Question.** The head plate is a small plate on a screw under a wide beam. Where does it first yield, and does the strip formula used by hand hold?

**How it was checked.** Solid model of the plate on its screw pressed against a wood patch, for several patch widths (a 2x on edge, a 4x, a 6x) and plate meshes. The stress is read outside a keep-out ring around the weld toe, where the sharp corner in the model gives a stress that grows with the mesh. The result is a stress per kip and the load at first yield, set beside the hand strip formula.

**Assumes.** Elastic steel; the weld is a bonded joint without its fillet; wood as an elastic orthotropic block.

**Not covered.** The weld itself (throat stress, heat-affected zone). Plastic reserve past first yield is not used in any rating. TC has no head plate in this sense: its cap plate lies on the end of the post.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TS. Solid model of the build itself: X1, X2, C1A, C1, S1, J1, J1-C, TS.

Worked out on [`solid_cases.md`](solid_cases.md).

<a id="cap"></a>
### Cap plate under the nut (pier jacks)

**Question.** The nut sits on a plate that spans the pipe. Does the plate dish, and how much load until it yields and until it collapses?

**How it was checked.** Three solid models of the same plate: bonded and elastic (stress per kip), with the nut in contact on its seat so it can lift at the edge, and elastic-plastic to a limit load. Yield-line and punching-shear formulas are set beside them. The collapse load is reported only as margin over the first-yield rating.

**Assumes.** Bilinear steel at code-minimum yield; nut seat flat; friction on the seat as stated on the case's page.

**Not covered.** Builds outside C1, C1A and S1 have the hand check of the nut seat only, or an elastic model (the as-published builds).

**Run for.** C1A, C1, S1, J1, J1-C. Solid model of the build itself: C1A, C1, S1.

Worked out on [`findings.md`](findings.md).

<a id="recess"></a>
### Recessed base plate (low-gap jacks X1 and X2)

**Question.** The nut hangs through a hole in the base plate and the plate bears on a wood pad. Where does the plate first yield, and what is left before collapse?

**How it was checked.** Solid model of the plate on its pad with the load entering around the hole: elastic stress per kip with a keep-out at the nut's edge, corner lift, and an elastic-plastic run to a limit load at several meshes. A strip cantilever and the mean shear at the nut are the hand comparison.

**Assumes.** Uniform pad pressure in the hand check; the pad as an elastic block in the solid model.

**Not covered.** The fillet welds around the recessed nut are not modeled. Soil under the pad is a presumptive code value.

**Run for.** X1, X2. Solid model of the build itself: X1, X2.

Worked out on [`low_clearance.md`](low_clearance.md).

<a id="wood"></a>
### Steel bearing on wood

**Question.** Most ratings end at wood crushing under a plate. Is the plate stiff enough to load its whole footprint, and how does wet lumber change it?

**How it was checked.** NDS bearing across the grain with the bearing-area factor, by hand, for every plate. Solid models with crushing wood for the generic cases: a jack seat on a crib crossing, a post on a plate and bare, crossed 4x4s, each dry and wet and at four meshes; and plates of three thicknesses on pine to find the footprint that is really loaded.

**Assumes.** Southern Pine No.2 design values; wet-service factor for lumber above 19 % moisture; wood as bilinear in compression across the grain.

**Not covered.** Species or grades other than Southern Pine No.2; decayed or split lumber; creep of the wood under a long hold (covered only for tall posts).

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`solid_cases.md`](solid_cases.md).

<a id="threads"></a>
### Threads: holding, and turning under load

**Question.** Will the thread strip, and under what load can the screw still be turned without galling?

**How it was checked.** Stripping by the shear area of the engaged threads against the nut's tensile strength. Turning by a flank pressure limit of 1,450 psi (10.00 MPa) for steel on steel, which gives the 'turn under' load, and the power-screw formula for the wrench torque at several friction values.

**Assumes.** Nut strength as marked on its page (some are assumed); the friction values listed with the torque table.

**Not covered.** No torque has been measured. Thread fit and plating are as bought. Wear over repeated lifts is not estimated.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`findings.md`](findings.md).

<a id="welds"></a>
### Welds

**Question.** Do the fillet welds carry the load if the pipe end does not bear on the plate?

**How it was checked.** Fillet all around at its effective throat with E7018 strength and a safety factor of 2, counting no end bearing. Weld sizes and lengths are on each build's weld schedule.

**Assumes.** A sound, full-size weld. Low-carbon rod and nuts where they are welded.

**Not covered.** Not in any solid model. No procedure qualification, no inspection criteria, no fatigue check.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`methods.md`](methods.md).

<a id="lean"></a>
### Lean, racking and tipping when the jack stands free

**Question.** If nothing else holds the beam sideways, how much load can the jack carry at 1, 2, 3 and 5 degrees of lean, and when does it tip?

**How it was checked.** A two-dimensional stack model in the weak direction: pad, base plate on crushing no-tension seats, pipe, nut with its slop, screw and head, pushed sideways under load until the screw yields or the stack tips. It is checked against rigid-block rocking and a crushing-seat formula (within 2 %). For C1, C1A, S1 and their rocker versions a solid model with contact at every joint was pushed sideways as well, with crushing and with elastic wood.

**Assumes.** Lean in the weak direction only; thread slop from the nominal fit; pad on firm ground.

**Not covered.** Out-of-plane and torsional behavior. The solid pushes tip farther than the hand formula for all ten cases, so the formula is kept as the rating; one rocker push past the tip did not finish.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS. Solid model of the build itself: C1A, C1, S1.

Worked out on [`findings.md`](findings.md).

<a id="slope"></a>
### A beam whose underside is not level

**Question.** A welded head must follow the beam's slope by bending the screw. At what slope does the screw first yield, and does a rocker head remove the problem?

**How it was checked.** Solid model of the whole jack under a 5-1/2 in (140 mm) beam that is rotated to 1.5 deg under load, with contact at the head, crushing wood and yielding steel. The beam turns about its mid-depth; turning about its underside and its top bracket the answer. Read: the screw's nominal bending stress, the slope at first yield and the slope at which the beam's edge starts to crush. The rocker builds were run greased and dry. X1 and X2 have their own parts in the model (the nut through the base plate, a wrench nut on the screw, the head plate loose on it with contact) and are run twice, with the base plate held and on its wood pad, and rated at the lower; J1 and J1-C have the channel head with its lugs under one 2x on edge, welded to the screw and, for the builds J1L and J1-CL, loose on a nut welded around the screw's top with contact. For the tall builds the slope is turned into an end eccentricity through the stiffness of the wood under the head and put through the column check; that stiffness is a bed of springs scaled by a solid model of the beam under a turning square face (case f19).

**Assumes.** Beam depth 5-1/2 in (140 mm) (a 2x8 for the joist jacks); one slope direction, along the beam; rocker bar left dry.

**Not covered.** The wood over the short jacks' heads is a bed of separate columns, which a solid beam is stiffer than in turning; the effect on their slope limits has not been run. The tall builds' bed check is linear with the beam's top held. One friction value at the loose head and at the pad. The button on X1's nut is a variant tried in single runs, with no drawing or build steps. The stiffer-bed runs bracket the wood (2 and 4 times the springs); a solid beam in the slope model itself has not been run, and the rocker builds have no stiffer-bed runs. The loose-head joist builds J1L and J1-CL: one mesh; J1L at its full rating only at seat friction 0.74 (the 0.3 run stopped at the first tilt step); the head plate's own stress on the nut not read, the free-standing figures a hand estimate with the head as a hinge and no solid push, and the screw-turning check a friction estimate. The joist builds are run under a 2x8 only. One mesh for the low-gap and joist rows. S1 at the higher load was run to 0.5 deg only.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS. Solid model of the build itself: X1, X2, C1A, C1, S1, J1, J1-C.

Worked out on [`head_options.md`](head_options.md).

<a id="buckling"></a>
### Buckling of the whole jack and of tall posts

**Question.** Does the jack buckle as a whole before a part yields, and what can a 6 to 14 ft (4.27 m) post carry?

**How it was checked.** Elastic buckling of the whole short jack as solids against an independent beam eigen-solver (the solids are a little lower: they have plate and pipe-wall flexibility). Tall pipe posts by the steel column check and timber posts by the NDS column formula with an initial bow, an end eccentricity of depth/6 and creep; a nonlinear beam model gives the sideways bow. The NDS formula is compared with a shore maker's published table.

**Assumes.** Bow of length/500 and length/240; both ends held sideways for every tall rating; creep factor 2.0 wet, 1.5 seasoned.

**Not covered.** Knots, splits, spliced posts. Measured bow.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS. Solid model of the build itself: C1A, C1, S1, J1, TS.

Worked out on [`tall_lifts.md`](tall_lifts.md).

<a id="pin"></a>
### Pin through telescoping pipes (TS)

**Question.** The load passes through one pin in four pipe walls. What limits it: pin shear, or the holes?

**How it was checked.** Pin in double shear by hand; solid model of pin and both pipes with contact, elastic-plastic to a limit load at four meshes, reading the drop per kip.

**Assumes.** 5/8 in (15.9 mm) pin of the stated grade; holes drilled to size.

**Not covered.** Worn or oversize holes; a pin resting on a cut rim.

**Run for.** TS. Solid model of the build itself: TS.

Worked out on [`solid_cases.md`](solid_cases.md).

<a id="geometry"></a>
### Geometry and mass

**Question.** Is the part that was analyzed the part on the drawing?

**How it was checked.** Each build is one parametric definition from which the drawings, cut list, STEP files and analysis dimensions are all made. Part volumes from the definition are compared with the CadQuery solids, and the parts were rebuilt as native SolidWorks parts from the same definition.

**Assumes.** -

**Not covered.** No as-built measurement of a welded jack.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`cad_crosscheck.md`](cad_crosscheck.md).

<a id="sudden"></a>
### Load that arrives suddenly

**Question.** A jack is already holding its share. How much does it see for a moment when more load comes on quickly: over a rise time, when a neighboring support is lost in an instant, or when the beam drops onto it? What does each build have in hand?

**How it was checked.** The jack as a spring by hand (steel E A / L; wood across the grain, the beam's bed with the solid-model ratio of case f19). Closed forms for one mass on a spring (instant load, ramp, drop) beside Newmark time histories of the same, which agree. For a lost support: a time history of a five-span beam of line elements with its own mass on one-way springs, over two beam lines, two pier spacings, three positions, three beam stiffnesses, three support stiffnesses and three dampings; the peak load on the neighboring jack is set against each build's first-yield rating.

**Assumes.** Everything elastic. The house is a line load on a beam; a wall on the beam is a stiffness range of 10 to 100 times the bare beam. Damping 2 % of critical for the figures used. The ground under the pad is a range of support stiffness, not a measured value.

**Not covered.** Any drop or shock test. Measured damping. Floors and walls sharing a lost support between beam lines. The sideways push that goes with a support being knocked out. Joists: their neighbors share through the floor boards, which the beam model does not describe.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`step_load.md`](step_load.md).

<a id="ground"></a>
### The ground under each pad, crib, carriage, shore and raker

**Question.** On which soils does the ground under a tool give out before the tool, and which pad or base brings each McIlhenny load within what the ground allows?

**How it was checked.** Hand checks of pressure on five soils: the code's presumptive values for sand and for clay (North America), and three Houston cases from the TxDOT borings near the house and the University of Houston (undrained strength x 5.14 / 3, the weakest band of the top 6 ft (1.83 m): typical, worst, bayou edge). Each pad's bearing area by how far its boards spread load along their grain; an off-center load (the toe-jack carriage) over the area less twice its offset. The usable load is the lower of the tool's rating and the ground's.

**Assumes.** Uniform pressure on the effective area; short-term (undrained) strength with a factor of safety of 3; borings 1 to 3 mi from the house stand for its lot.

**Not covered.** No test at the house (a pocket penetrometer or a boring would replace the Houston rows). Case f22 (each pad on clay to failure) has run every pad on every clay at 0.5 in (12.7 mm) or finer: the model holds 1.29 to 1.31 times the kit figure for pad A and 1.07 to 1.11 for pads B and C on every soil, so the kit figures stand. The clay's stiffness (300 x strength, the stiff end of the source's 100 to 300) sets settlement only; runs at 150 and 600 bracket it. The neighbor-pier springs are elastic and short-term. Seasonal heave and shrinkage are set out but not part of any rating. Pads left under a load for weeks (creep, consolidation) are not covered.

**Run for.** X1, X2, C1A, C1, S1, J1, J1-C, TC, TS.

Worked out on [`soil.md`](soil.md).

## Each build

### X1: Low-clearance cost build: 1"-8 all-thread in a coupling nut recessed through a 4 x 3/8 base, loose 4 x 6 head

Hand checks: 10 strength limit states plus the turning limit. Lowest allowable 7,109 lb (31.6 kN), base plate: first yield around the nut (uniform pad pressure); next 7,878 lb (35 kN), head plate: first yield in bending. Full list on its [portfolio page](portfolio/X1.md) and [design sheet](design_sheets/X1.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 36 rows, finest mesh 0.05 in (1.3 mm), up to 744,185 nodes |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| [Recessed base plate (low-gap jacks X1 and X2)](evidence.md#recess) | hand: `results/tables/low_clearance_capacity.csv`: 2 rows<br>solid FE: `results/tables/fea_recess_base.csv`: 1 row, up to 26,038 nodes<br>solid FE: `results/tables/fea_recess_base_collapse.csv`: 4 rows, finest mesh 0.056 in (1.4 mm), up to 330,667 nodes, 0 of 4 ran to the end of the load step |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 35 rows, finest mesh 0.12 in (3 mm), up to 151,812 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/X1/`](../solidworks/parts/X1/) |
| Second analysis in SolidWorks Simulation | 3 studies (`osj_x1_base_collapse`, `osj_x1_base_plate`, `osj_x1_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; buckling of the whole jack and of tall posts; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### X2: Low-clearance strength build: 1-1/2"-4 Acme in two nuts recessed through a 6 x 1/2 base, loose 4 x 8 x 3/4 head

Hand checks: 10 strength limit states plus the turning limit. Lowest allowable 14,415 lb (64.1 kN), base plate: first yield around the nut (uniform pad pressure); next 15,142 lb (67.4 kN), head plate: first yield in bending. Full list on its [portfolio page](portfolio/X2.md) and [design sheet](design_sheets/X2.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 35 rows, finest mesh 0.075 in (1.9 mm), up to 461,270 nodes |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| [Recessed base plate (low-gap jacks X1 and X2)](evidence.md#recess) | hand: `results/tables/low_clearance_capacity.csv`: 2 rows<br>solid FE: `results/tables/fea_recess_base.csv`: 1 row, up to 73,329 nodes<br>solid FE: `results/tables/fea_recess_base_collapse.csv`: 3 rows, finest mesh 0.07 in (1.8 mm), up to 504,805 nodes, 0 of 3 ran to the end of the load step |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 9 rows, finest mesh 0.12 in (3 mm), up to 277,867 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/X2/`](../solidworks/parts/X2/) |
| Second analysis in SolidWorks Simulation | 3 studies (`osj_x2_base_collapse`, `osj_x2_base_plate`, `osj_x2_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; buckling of the whole jack and of tall posts; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### C1A: Cost build, Acme: as C1 with a 1-1/4"-5 Acme screw in two heavy hex nuts

Hand checks: 8 strength limit states plus the turning limit. Lowest allowable 9,197 lb (40.9 kN), top: bearing on wood (side grain); next 9,349 lb (41.6 kN), head plate: first yield in bending. Full list on its [portfolio page](portfolio/C1A.md) and [design sheet](design_sheets/C1A.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 4 rows, finest mesh 0.0625 in (1.6 mm), up to 461,220 nodes |
| [Cap plate under the nut (pier jacks)](evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_cap_collapse_seat.csv`: 2 rows, finest mesh 0.085 in (2.2 mm), up to 123,225 nodes, all ran to the end |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row<br>solid FE: `results/tables/fea_rocking.csv`: 12 rows, finest mesh 0.2 in (5.1 mm), up to 110,885 nodes, 0 of 12 ran to the end of the load step |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 54 rows, finest mesh 0.1 in (2.5 mm), up to 206,623 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 36,385 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/C1A/`](../solidworks/parts/C1A/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_c1a_fused_buckling`, `osj_c1a_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### C1: Cost build: 2" pipe, 1"-8 all-thread, coupling nut, 4 x 3/8 plates, 4 x 6 head

Hand checks: 10 strength limit states plus the turning limit. Lowest allowable 8,801 lb (39.2 kN), top: bearing on wood (side grain); next 9,177 lb (40.8 kN), head plate: first yield in bending. Full list on its [portfolio page](portfolio/C1.md) and [design sheet](design_sheets/C1.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 4 rows, finest mesh 0.0625 in (1.6 mm), up to 398,156 nodes |
| [Cap plate under the nut (pier jacks)](evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_cap_plate.csv`: 1 row, up to 46,495 nodes<br>solid FE: `results/tables/fea_cap_plate_contact.csv`: 5 rows, finest mesh 0.05 in (1.3 mm), up to 488,073 nodes, all ran to the end<br>solid FE: `results/tables/fea_cap_collapse_seat.csv`: 3 rows, finest mesh 0.085 in (2.2 mm), up to 119,299 nodes, all ran to the end |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 12 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row<br>solid FE: `results/tables/fea_rocking.csv`: 17 rows, finest mesh 0.15 in (3.8 mm), up to 105,342 nodes, 5 of 17 ran to the end of the load step |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 68 rows, finest mesh 0.1 in (2.5 mm), up to 185,444 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 12 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 33,730 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/C1/`](../solidworks/parts/C1/) |
| Second analysis in SolidWorks Simulation | 4 studies (`osj_c1_cap_collapse`, `osj_c1_cap_plate`, `osj_c1_fused_buckling`, `osj_c1_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### S1: Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head

Hand checks: 8 strength limit states plus the turning limit. Lowest allowable 15,329 lb (68.2 kN), top: bearing on wood (side grain); next 16,232 lb (72.2 kN), base: bearing on wood block (side grain). Full list on its [portfolio page](portfolio/S1.md) and [design sheet](design_sheets/S1.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 6 rows, finest mesh 0.075 in (1.9 mm), up to 587,195 nodes |
| [Cap plate under the nut (pier jacks)](evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_cap_collapse_seat.csv`: 2 rows, finest mesh 0.085 in (2.2 mm), up to 124,850 nodes, all ran to the end |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 10 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row<br>solid FE: `results/tables/fea_rocking.csv`: 10 rows, finest mesh 0.2 in (5.1 mm), up to 140,401 nodes, 0 of 10 ran to the end of the load step |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 51 rows, finest mesh 0.1 in (2.5 mm), up to 272,292 nodes, 48 of 51 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 10 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 44,734 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/S1/`](../solidworks/parts/S1/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_s1_fused_buckling`, `osj_s1_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### J1: Joist jack, sized to the joist: 1-1/4" pipe, 3/4"-10 all-thread, coupling nut, channel head for one 2x, lag hole each side

Hand checks: 9 strength limit states plus the turning limit. Lowest allowable 5,085 lb (22.6 kN), top: bearing on wood (side grain); next 5,262 lb (23.4 kN), screw: yield/buckling (K=2.0). Full list on its [portfolio page](portfolio/J1.md) and [design sheet](design_sheets/J1.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 5 rows, finest mesh 0.05 in (1.3 mm), up to 810,145 nodes |
| [Cap plate under the nut (pier jacks)](evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 19 rows, finest mesh 0.12 in (3 mm), up to 74,662 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_whole_jack_buckling.csv`: 1 row, up to 24,501 nodes |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/J1/`](../solidworks/parts/J1/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_j1_fused_buckling`, `osj_j1_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### J1-C: Joist jack from C1 stock: 2" pipe, 1"-8 all-thread, coupling nut, channel head for one 2x, lag hole each side

Hand checks: 9 strength limit states plus the turning limit. Lowest allowable 5,085 lb (22.6 kN), top: bearing on wood (side grain); next 9,888 lb (44 kN), base: bearing on wood block (side grain). Full list on its [portfolio page](portfolio/J1-C.md) and [design sheet](design_sheets/J1-C.md).

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Head plate bending under the beam](evidence.md#head) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE: `results/tables/fea_head_plate.csv`: 3 rows, finest mesh 0.0625 in (1.6 mm), up to 570,397 nodes |
| [Cap plate under the nut (pier jacks)](evidence.md#cap) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/limit_states_all.csv`: 11 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | model: `results/tables/allowable_vs_lean.csv`: 1 row<br>model: `results/tables/decision_table.csv`: 1 row |
| [A beam whose underside is not level](evidence.md#slope) | solid FE: `results/tables/fea_slope.csv`: 13 rows, finest mesh 0.12 in (3 mm), up to 112,570 nodes, all ran to the end<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/limit_states_all.csv`: 11 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | hand: `results/tables/step_stiffness.csv`: 1 row<br>model: `results/tables/step_ratings.csv`: 1 row<br>model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/J1C/`](../solidworks/parts/J1C/) |
| Second analysis in SolidWorks Simulation | 1 studies (`osj_j1c_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: cap plate under the nut (pier jacks); steel bearing on wood; lean, racking and tipping when the jack stands free; buckling of the whole jack and of tall posts; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| Head plate bending under the beam | does not apply to this build |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [A beam whose underside is not level](evidence.md#slope) | hand: `results/tables/tall_slope.csv`: 1 row<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/cost_tall.csv`: 3 rows<br>model: `results/tables/cost_tall.csv`: 3 rows |
| Pin through telescoping pipes (TS) | does not apply to this build |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/TC/`](../solidworks/parts/TC/) |
| Second analysis in SolidWorks Simulation | **none** |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; buckling of the whole jack and of tall posts; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

### TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

| consideration | what exists |
|---|---|
| [Strength when plumb: every part in the load path](evidence.md#plumb) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Head plate bending under the beam](evidence.md#head) | solid FE: `results/tables/fea_head_plate.csv`: 4 rows, finest mesh 0.0833 in (2.1 mm), up to 303,540 nodes |
| Cap plate under the nut (pier jacks) | does not apply to this build |
| Recessed base plate (low-gap jacks X1 and X2) | does not apply to this build |
| [Steel bearing on wood](evidence.md#wood) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows<br>solid FE (generic case, not this build): `results/tables/fea_wood_bearing.csv`: 24 rows, finest mesh 0.125 in (3.2 mm), up to 272,220 nodes, 16 of 24 ran to the end of the load step<br>solid FE (generic case, not this build): `results/tables/fea_plate_on_pine.csv`: 4 rows, up to 63,604 nodes |
| [Threads: holding, and turning under load](evidence.md#threads) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Welds](evidence.md#welds) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [Lean, racking and tipping when the jack stands free](evidence.md#lean) | hand: `results/tables/mcilhenny_tall.csv`: 3 rows |
| [A beam whose underside is not level](evidence.md#slope) | hand: `results/tables/tall_slope.csv`: 1 row<br>solid FE (generic case, not this build): `results/tables/fea_tall_head_bed.csv`: 14 rows, finest mesh 0.25 in (6.3 mm), up to 230,263 nodes, all ran to the end |
| [Buckling of the whole jack and of tall posts](evidence.md#buckling) | hand: `results/tables/cost_tall.csv`: 3 rows<br>model: `results/tables/cost_tall.csv`: 3 rows<br>solid FE: `results/tables/fea_ts_buckling.csv`: 2 rows, finest mesh 0.25 in (6.3 mm), up to 193,633 nodes, all ran to the end |
| [Pin through telescoping pipes (TS)](evidence.md#pin) | solid FE: `results/tables/fea_ts_pin.csv`: 4 rows, finest mesh 0.045 in (1.1 mm), up to 292,000 nodes, 0 of 4 ran to the end of the load step |
| [Geometry and mass](evidence.md#geometry) | CAD check: `results/tables/cad_crosscheck.csv`: 1 row |
| [Load that arrives suddenly](evidence.md#sudden) | model (generic case, not this build): `results/tables/step_lost_support.csv`: 326 rows |
| [The ground under each pad, crib, carriage, shore and raker](evidence.md#ground) | hand (generic case, not this build): `results/tables/soil_ground_limits.csv`: 11 rows<br>hand (generic case, not this build): `results/tables/soil_toe_carriage.csv`: 10 rows<br>hand (generic case, not this build): `results/tables/soil_rakers.csv`: 6 rows |
| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/TS/`](../solidworks/parts/TS/) |
| Second analysis in SolidWorks Simulation | 2 studies (`osj_ts_fused_buckling`, `osj_ts_head_plate`); results in [`solidworks/comparison/`](../solidworks/comparison/README.md) |
| Load test | **none** |

No solid model of this build itself for: steel bearing on wood; lean, racking and tipping when the jack stands free; a beam whose underside is not level; load that arrives suddenly; the ground under each pad, crib, carriage, shore and raker. Threads and welds are hand checks only, for every build.

## The tools that go with the jacks

Pads, packers and cribs are defined on [`site_kit.md`](site_kit.md); the tools below have a page each.

| tool | what was done | what is missing | page |
|---|---|---|---|
| Cribs and the seat under a jack | Hand: the share of the load on the hardest crossing, bearing across the grain at each crossing, the side force that tips the crib, height limit of three times the usable width. Solid: cribs of 4 to 12 layers with contact at every crossing and crushing wood, loaded through the seat; the hardest crossing is below the hand share in every case, on up to three meshes. Sideways pushes of the short cribs through several inches of seat travel, read at the knee of the push curve: the taller cribs start to rock below the hand tipping figure. The knee does not move with springs ten times softer; pushed across the base pieces it is the same or a little lower, and the lower is used. | The push model has elastic wood and a soft spring on each loose piece, so nothing past the knee is counted and no collapse side force is known. The long cribs' pushes stop early where the windward crossings unload (0.96 to 1.14 of the hand figure for that), when the stack goes from four crossings to two at once; each long crib is rated on that stop as its tipping onset (a lower bound; 2026-12-17), so what it holds sideways past the onset is not counted. Rough-sawn or mixed lumber. No test. | [`tools/cribs.md`](tools/cribs.md) |
| Toe-jack carriage for a bottle jack | Two builds sized by a search over stock sizes for two bought bottle jacks. Hand: toe plate, apron, arms, mast, the mast's and the arms' welds, wood bearing under the toe and under the base plate, base plate bending, the jack's force with a greased and a dry mast, and whether a dry sleeve locks. Solid: two linear models of each build on three meshes (the carriage held where the sleeve bears on the mast; the mast on its base plate on a wood pad), compared with the hand stresses; the rating is the lower of the two, the pad read as a mean over a 1 in (25.4 mm) square. Other base bars tried and listed. Truer cases run and rated on: the sleeve bearing on the mast through contact, the pad free to part from the base plate, the mast's fillet weld as a ring with an unfused root. A beam on the lip's tip or edge run and printed as de-rated figures. Hand check of tipping and sliding. Three ways to stop the swing about the round mast sized by hand (guides beside the apron, a key behind the mast, a square mast). Fabrication sheets (arrangement, cut list, build steps) and a STEP assembly of each build as built, made from the same definition; the model's steel weight agrees with the cut list. | TJ4's doubler is modeled fused and with its perimeter weld alone on three meshes; its fillets are a hand check. TJ12's doubler (3/4 in (19 mm)) is modeled fused on three meshes and edge-welded on two; with welds a 70 A welder can make, its toe-to-apron groove holds it about 3 % under its target. The groove joints (toe to apron, wings to base plate) are hand checks, partial penetration, not modeled. The guides: a solid model of one guide (case f23) on meshes down to 0.03 in (0.8 mm) reads the 2 x 2 x 3/8 angle the builds use at 0.78 to 0.87 of first yield at the sizing force, pushed at the leg's middle or its heel, 1.6 to 1.8 times the hand figure; the 2 x 2 x 1/4 angle first chosen read 1.3 to 1.4 and was dropped. The same guides, and each build's carriage held at the sleeve's end bands and the seat (all fixed, a stiffer support than the rated model), were modeled in a second program (`solidworks/`): the carriage's toe-end movement and the toe and apron stresses agree within 1 %. The rated support (bands held sideways only, the seat vertically only) has not been run there. The wings' root is a hand check (its force is fixed by statics). Linear models, welds as full-strength joints. The arms' reading where they meet the sleeve is above the hand figure and on TJ12 has not settled with the mesh (it does not govern). The arms' welds to the sleeve are a fused strip, not beads; their solid reading (the arms' moment at their root over the four fillets' line group, case f20, meshes 0.2 and 0.15 in (3.8 mm)) is within 5 % of the hand figure and reaches the weld's allowable well above each build's rating. Tipping, sliding and the carriage swinging about its round mast are hand checks; no solid model has pushed the carriage sideways, and nothing but friction stops the swing: of the three stops sized by hand, the guides are in both builds on wings butt-welded to the base plate (chosen over a wider plate and over edge welds, compared on the page); the other two are not built.   Not checked: the sleeve's line contact on the mast and its play, side load on the jack's ram, the beam lifted on its edge, sideways stability, the jacks' real dimensions (ram position and stroke are assumed). A version with no welds was screened by hand only and is not a build. Not built, no test. | [`tools/toe_carriage.md`](tools/toe_carriage.md) |
| Needle beams under a wall | Hand: a timber needle as a simple beam on two jacks with the wall between them: bending, shear, bearing across the grain under the wall's rim and on the jack's head, sag, and the outside jack's share, for six needles and two jack positions; the spacing along the gable and the eave wall of the worked house. Formulas checked against a numerical integration. Cut list, build and use steps, a drawing. | Bending strengths of all but the 4x4 are recalled values. The wall bridging between needles, the rim's nails, the jacks standing free under a needle that can move, and the soil in a wet trench are not checked. 2x8, 2x10 and 2x12 prices not read. No steel needle. No solid model. Not built, no test. | [`tools/needles.md`](tools/needles.md) |
| A ledger on leaning posts | Hand: a 4x4 post from a sole to a ledger at six leans: the load along it, the post as a wet-wood column, its seat under the ledger, the push on the wall and at the foot, the friction or cleat nails that push needs, and the bending it puts in the studs. The ledger's nails are the fasteners page's. Cut list, build and use steps, a drawing. | The wall above the ledger, the ceiling and floor that take the inward push, and the soil under the soles are not checked here. 2x10 price not read. No solid model. Not built, no test. | [`tools/ledger_posts.md`](tools/ledger_posts.md) |
| A temporary stud wall | Hand: 2x4 studs of a temporary wall as columns each way with none, one and two rows of blocking, at two heights and two spacings, against the roof and ceiling line of the worked house with and without roof live load; the top plate under a joist between studs; the floor joists under the wall at four distances from the beam. Cut list, build and use steps, a drawing. | The bending values of joists are recalled values. Sideways strength is by rule (braces, the ceiling), not calculated. The roof's load path is assumed to come down at the wall plate. Longer lumber not priced. Not built, no test. | [`tools/temp_wall.md`](tools/temp_wall.md) |
| Lift-sequence planner | A planner that turns a level survey of one beam line into passes of jack turns grouped in sessions: each pass moves a jack at most 1/4 in (6.3 mm), no jack gets ahead of a neighbor by more than a set angular distortion in a session, and each pass is solved as a continuous beam on the jacks with the moves imposed (jack loads against the leading-jack load, beam bending against its allowable or 1.10 of its stress before the lift). Checks: loads sum to the line load, a uniform lift changes nothing, one raised end matches the three-moment closed form. An example survey is worked on the page. | One beam line only: joists and neighboring lines are not modeled. Relaxation of the beam between sessions is assumed, not measured; the page prints the stress without it. The jacks' pads are taken as unyielding. Not used on a house yet. | [`tools/lift_plan.md`](tools/lift_plan.md) |
| Permanent piers: block, pad, cap and shims | Hand: a dry-stacked 8 x 8 x 16 block pier against the limits of the federal installation standard for manufactured homes (single stack under 36 in (914 mm), double to 67 in (1,702 mm)); a square plain-concrete pad sized for each soil case and thick enough in bending under the block; the fill pieces and the pair of shims for eight heights. What changes when a screw jack is left in place. Cut list, build and use steps, a drawing. | The block limits are a rule written for manufactured homes, not a design for this house. No sideways load, no check of old piers left in place, no price for concrete mix, plates or shims; block prices are not from a Houston store. No solid model. Not built, no test. | [`tools/piers.md`](tools/piers.md) |
| Joist and beam repairs | Hand: how far each joist size spans alone under the floor load (bending, shear, live-load sag), which is the table for a full-length sister; a nailed scab over a mid-span crack as an elastic nail group, on one face and on both, with the shortest scab and its nail count for six joists; bearing of a beam joint on a single- and a double-stack pier; shear of a joist notched at its end. The nail-group formula checked against the fasteners module. Cut list, build and use steps, a drawing. | Bending values of sizes over 2x4 and the deflection limit are recalled values. Uniform load only. Splitting of old wood by the nail rows, creep of a nailed joint, and the strength left in the old joist are not checked. No bolted or steel-plate repair. Lumber not priced. No solid model. Not built, no test. | [`tools/repairs.md`](tools/repairs.md) |
| Ties: a chain from the beam to pickets in the ground | Hand: a chain tie from a beam to a picket holdfast, tightened by a ratchet binder: what the chain, the binder and three holdfast arrangements allow (the rigging manuals' figures for loam, halved), the sideways hold and the downward load by the tie's angle, and the number of ties for the wind's push at six gust speeds, beside the raker count. Cut list, build and use steps, a drawing. | The holdfast figures are field-manual rules for loam, not tests in Houston clay; no figure for soft or wet clay. The beam between the tie and its supports, the choke on an old beam and racking of the house above are not checked. No cable puller, deadman or screw anchor. Prices not read. Not built, no test. | [`tools/ties.md`](tools/ties.md) |
| Wind on a house standing on jacks and cribs | Hand: the wind's push on the worked house at gust speeds of 30 to 90 mph by the velocity-pressure method, in a town and on open ground, with roof uplift taken off the weight; the gust at which each support lets go (friction of 0.2 to 0.5, a free-standing jack or a crib rocking about its base) and a working gust 1.5 below it; the speed at which the windward line lifts; the number of rakers for the push on each soil case; use steps tied to the forecast gust. | The roof pitch and the house's weights are assumptions. A static push only: buffeting of a house that can rock and wind under the raised floor are not modeled. Friction values are handbook ranges. No cable, come-along or pipe-strut bracing. No earthquake. Not tested. | [`tools/wind.md`](tools/wind.md) |
| Raker shores against a wall | Hand: the three forces at the insertion point, and what each part of a solid-sole 4x4 raker takes with ordinary nail values in wet wood: the raker as a column, the top and bottom cleats' nails, the wall plate's nails to its stud, bearing of the raker's end; three heights, 45 and 60 degrees, against the published rating. Statics checked by a direct solution. Cut list, build and use steps, a drawing. | The push a leaning wall puts on a raker is not worked out. Stakes in the ground, the studs and sheathing behind the wall plate, the siding as a gap under the plate's nails and the raker kicking out sideways are not checked. The bottom cleat's nail count and the soil friction are recalled values; the 10 ft (3.05 m) 2x6 price is an estimate. No frame model, no solid model. Not built, no test. | [`tools/rakers.md`](tools/rakers.md) |
| Timber shores, single and lapped | Single post by the NDS column formula, compared with a maker's table. Lapped and clamped post as a frame model with the load stepping sideways at the lap and the clamps as slipping links; solid model of the lap with contact for the cases in the table below, each on two or three meshes (the ratios do not move with the mesh). Shop-built joints that put the posts in line (a welded saddle with three or four bolts, wood scabs): bolts, seat plate and welds by hand, the column with the bolt holes' slack as a kink at the joint by a second-order frame model; the wood and steel around the bolt rows (distances, net sections, scabs between the groups, hole bearing) by hand; cut lists, build and use steps, a drawing. | Clamp slip force is the maker's figure, not measured. No Houston counter stocks the clamps. No test. Shop-built joints: the saddle's solid check (case f21) is on two meshes (0.3 and 0.2 in (5.1 mm), readings within 6 %) for each saddle, one tight-hole run each and one run of the two-bolt saddle with holes 1/8 in (3.2 mm) over the bolt (nothing moves more than 8 %); with holes 1/8 in (3.2 mm) over the bolt, the four-bolt saddle on 0.25 and 0.2 in (5.1 mm) (within 0.5 %), the two-bolt saddle on 0.3 and 0.2 in (5.1 mm) and the scabs on 0.3 and 0.25 in (6.3 mm) (within 1.5 %): 1/8 in (3.2 mm) holes cost a joint 11 to 15 % of its stiffness and raise the wood's peak at the bolt by about 40 %, all under the limits; a 0.3 in (7.6 mm) run of the four-bolt saddle with 1/8 in (3.2 mm) holes gave a wrong answer on a repaired mesh and is removed; the 0.15 in (3.8 mm) mesh (1.5 million equations) crashed the solver for lack of memory three times on a 64 GB machine and is not needed for a joint that reads under half of first yield; the scabs' solid check is on three meshes, one tight-hole run and one with 1/8 in (3.2 mm) holes; splitting of the scabs along the bolt row and creep of the bolted wood not checked (row tear-out does not apply: every bolt bears away from its piece's end; the distances, net sections and the scabs as short columns are checked by hand); nut and washer prices not read. Fabrication sheets of both saddles (strap with every hole height, section, cut list, steps); the drilled straps are the template for the post; none for the scabs. | [`tools/shores.md`](tools/shores.md) |
| Nails and lags | Hand only: NDS lateral and withdrawal values for one nail and one lag, a cleat as a nail group, a nailed ledger lifted by posts, a lag group at a brace end. | No model and no test. Old, dense or split framing lumber is not covered. | [`tools/fasteners.md`](tools/fasteners.md) |
| What holds by friction | Hand only: a pair of folding wedges under load, the foot of a leaning post, a beam pushed sideways on its pier, each over a range of friction values. | Friction values are assumed ranges with no source read and no measurement. | [`tools/sliding.md`](tools/sliding.md) |

Lapped shore: 27 solid runs loaded to the frame model's allowable; largest combined stress ratio in a post 0.80 to 1.01 where the frame model has 1.00 (`results/tables/fea_lapped_shore.csv`).

Crib, solid model against hand check (`results/tools/crib_checks.csv`):

| check | case | hand | solid | solid / hand | note |
|---|---|---|---|---|---|
| hardest crossing, share of the load | long crib, 8 layers | 0.319 | 0.3081 | 0.966 | mesh 1 in (25.4 mm) |
| hardest crossing, share of the load | long crib, 12 layers | 0.35 | 0.3381 | 0.966 | mesh 1 in (25.4 mm) |
| hardest crossing, share of the load | short crib, 4 layers | 0.309 | 0.2846 | 0.921 | mesh 0.5 in (12.7 mm) |
| hardest crossing, share of the load | short crib, 8 layers | 0.368 | 0.3396 | 0.923 | mesh 1 in (25.4 mm) |
| hardest crossing, share of the load | short crib, 12 layers | 0.427 | 0.3979 | 0.932 | mesh 0.7 in (17.8 mm) |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces | 0.254 | 0.249 | 0.98 | hand: tips. Knee of the push curve at 0.31 in (7.9 mm) of travel; pushed 1 in (25.4 mm), side share 0.255 at the end |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in (5.6 mm) of 1 in (25.4 mm), still stiff (side share 0.173): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.25 in (6.3 mm) of 1 in (25.4 mm), still stiff (side share 0.146): no reading |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces | 0.357 | 0.389 | 1.09 | hand: tips. Knee of the push curve at 0.17 in (4.3 mm) of travel; pushed 1 in (25.4 mm), side share 0.366 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces | 0.179 | 0.151 | 0.844 | hand: tips. Knee of the push curve at 0.18 in (4.6 mm) of travel; pushed 3 in (76.2 mm), side share 0.283 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces | 0.119 | 0.091 | 0.765 | hand: tips. Knee of the push curve at 0.34 in (8.6 mm) of travel; pushed 3 in (76.2 mm), side share 0.163 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.16 in (4.1 mm) of 1 in (25.4 mm), still stiff (side share 0.194): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.254 | 0.252 | 0.992 | hand: tips. Knee of the push curve at 0.31 in (7.9 mm) of travel; pushed 0.4718 in (12 mm), side share 0.254 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.14 in (3.6 mm) of 1 in (25.4 mm), still stiff (side share 0.190): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 15 lb/in | 0.254 | 0.251 | 0.988 | hand: tips. Knee of the push curve at 0.31 in (7.9 mm) of travel; pushed 1 in (25.4 mm), side share 0.263 at the end |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.254 | not reached | not reached | hand: tips. The push stopped at 0.20 in (5.1 mm) of 1 in (25.4 mm), still stiff (side share 0.224): no reading |
| side force at which the crib starts to move, share of the load | long crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.254 | 0.282 | 1.11 | hand: tips. Knee of the push curve at 0.31 in (7.9 mm) of travel; pushed 1 in (25.4 mm), side share 0.371 at the end |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 0.5 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in (5.6 mm) of 1 in (25.4 mm), still stiff (side share 0.173): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, with the pieces' own weight | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.22 in (5.6 mm) of 1 in (25.4 mm), still stiff (side share 0.175): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed across the base pieces | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.27 in (6.9 mm) of 1 in (25.4 mm), still stiff (side share 0.186): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 15 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.20 in (5.1 mm) of 1 in (25.4 mm), still stiff (side share 0.167): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 50 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.20 in (5.1 mm) of 1 in (25.4 mm), still stiff (side share 0.174): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed across the base pieces, springs 50 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 0.24 in (6.1 mm) of 1 in (25.4 mm), still stiff (side share 0.192): no reading |
| side force at which the crib starts to move, share of the load | long crib, 10 layers, pushed along the base pieces, springs 150 lb/in | 0.208 | not reached | not reached | hand: tips. The push stopped at 1.00 in (25.4 mm) of 1 in (25.4 mm), still stiff (side share 0.342): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, finer crossings | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in (6.6 mm) of 0.8 in (20.3 mm), still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.176 | 0.14 | 0.795 | hand: tips. Knee of the push curve at 0.24 in (6.1 mm) of travel; pushed 1 in (25.4 mm), side share 0.160 at the end |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.24 in (6.1 mm) of 1 in (25.4 mm), still stiff (side share 0.143): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.36 in (9.1 mm) of 1 in (25.4 mm), still stiff (side share 0.130): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 1.5 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in (6.6 mm) of 1 in (25.4 mm), still stiff (side share 0.146): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, load 3,040 lb (13.5 kN) | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.13 in (3.3 mm) of 1 in (25.4 mm), still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.26 in (6.6 mm) of 1 in (25.4 mm), still stiff (side share 0.149): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in (7.1 mm) of 1 in (25.4 mm), still stiff (side share 0.155): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in (7.1 mm) of 1 in (25.4 mm), still stiff (side share 0.152): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.24 in (6.1 mm) of 1 in (25.4 mm), still stiff (side share 0.145): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.176 | 0.177 | 1.006 | hand: tips. Knee of the push curve at 0.34 in (8.6 mm) of travel; pushed 1 in (25.4 mm), side share 0.218 at the end |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, springs 50 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 0.28 in (7.1 mm) of 1 in (25.4 mm), still stiff (side share 0.166): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 1.00 in (25.4 mm) of 1 in (25.4 mm), still stiff (side share 0.328): no reading |
| side force at which the crib starts to move, share of the load | long crib, 12 layers, pushed across the base pieces, springs 150 lb/in | 0.176 | not reached | not reached | hand: tips. The push stopped at 1.00 in (25.4 mm) of 1 in (25.4 mm), still stiff (side share 0.327): no reading |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.357 | 0.387 | 1.084 | hand: tips. Knee of the push curve at 0.14 in (3.6 mm) of travel; pushed 0.1766 in (4.5 mm), side share 0.390 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight | 0.357 | 0.388 | 1.087 | hand: tips. Knee of the push curve at 0.14 in (3.6 mm) of travel; pushed 0.1766 in (4.5 mm), side share 0.390 at the end |
| side force at which the crib starts to move, share of the load | short crib, 4 layers, pushed across the base pieces, with the pieces' own weight | 0.357 | 0.35 | 0.98 | hand: tips. Knee of the push curve at 0.14 in (3.6 mm) of travel; pushed 1 in (25.4 mm), side share 0.363 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.179 | 0.152 | 0.849 | hand: tips. Knee of the push curve at 0.19 in (4.8 mm) of travel; pushed 1 in (25.4 mm), side share 0.183 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.179 | 0.151 | 0.844 | hand: tips. Knee of the push curve at 0.18 in (4.6 mm) of travel; pushed 0.2373 in (6 mm), side share 0.155 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.179 | 0.152 | 0.849 | hand: tips. Knee of the push curve at 0.18 in (4.6 mm) of travel; pushed 1 in (25.4 mm), side share 0.187 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.179 | 0.139 | 0.777 | hand: tips. Knee of the push curve at 0.16 in (4.1 mm) of travel; pushed 1 in (25.4 mm), side share 0.182 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed across the base pieces | 0.179 | 0.137 | 0.765 | hand: tips. Knee of the push curve at 0.16 in (4.1 mm) of travel; pushed 1 in (25.4 mm), side share 0.180 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.179 | 0.163 | 0.911 | hand: tips. Knee of the push curve at 0.24 in (6.1 mm) of travel; pushed 0.4366 in (11.1 mm), side share 0.179 at the end |
| side force at which the crib starts to move, share of the load | short crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.179 | 0.179 | 1 | hand: tips. Knee of the push curve at 0.24 in (6.1 mm) of travel; pushed 0.3366 in (8.5 mm), side share 0.195 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, dynamic solve | 0.119 | not reached | not reached | hand: tips. The push stopped at 0.00 in (0 mm) of 0.8 in (20.3 mm), still stiff (side share 0.518): no reading |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.119 | 0.092 | 0.773 | hand: tips. Knee of the push curve at 0.36 in (9.1 mm) of travel; pushed 1 in (25.4 mm), side share 0.101 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.119 | 0.09 | 0.756 | hand: tips. Knee of the push curve at 0.34 in (8.6 mm) of travel; pushed 1 in (25.4 mm), side share 0.100 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.119 | 0.093 | 0.782 | hand: tips. Knee of the push curve at 0.36 in (9.1 mm) of travel; pushed 1 in (25.4 mm), side share 0.106 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.119 | 0.095 | 0.798 | hand: tips. Knee of the push curve at 0.48 in (12.2 mm) of travel; pushed 0.5566 in (14.1 mm), side share 0.097 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed across the base pieces | 0.119 | 0.093 | 0.782 | hand: tips. Knee of the push curve at 0.48 in (12.2 mm) of travel; pushed 1 in (25.4 mm), side share 0.102 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.119 | 0.102 | 0.857 | hand: tips. Knee of the push curve at 0.50 in (12.7 mm) of travel; pushed 1 in (25.4 mm), side share 0.116 at the end |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.119 | not reached | not reached | hand: tips. The push stopped at 1.00 in (25.4 mm) of 1 in (25.4 mm), still stiff (side share 0.155): no reading |
| side force at which the crib starts to move, share of the load | short crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.119 | not reached | not reached | hand: tips. The push stopped at 1.00 in (25.4 mm) of 1 in (25.4 mm), still stiff (side share 0.258): no reading |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces | 0.198 | 0.249 | 1.258 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces | 0.163 | 0.173 | 1.061 | solid: where the push stopped (0.22 in (5.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces | 0.138 | 0.146 | 1.058 | solid: where the push stopped (0.25 in (6.3 mm)) |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces | 0.232 | 0.389 | 1.677 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces | 0.116 | 0.151 | 1.302 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces | 0.077 | 0.091 | 1.182 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.198 | 0.194 | 0.98 | solid: where the push stopped (0.16 in (4.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.198 | 0.252 | 1.273 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.198 | 0.19 | 0.96 | solid: where the push stopped (0.14 in (3.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 15 lb/in | 0.198 | 0.251 | 1.268 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.198 | 0.224 | 1.131 | solid: where the push stopped (0.20 in (5.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.198 | 0.282 | 1.424 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 0.5 lb/in | 0.163 | 0.173 | 1.061 | solid: where the push stopped (0.22 in (5.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, with the pieces' own weight | 0.163 | 0.175 | 1.074 | solid: where the push stopped (0.22 in (5.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed across the base pieces | 0.163 | 0.186 | 1.141 | solid: where the push stopped (0.27 in (6.9 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 15 lb/in | 0.163 | 0.167 | 1.025 | solid: where the push stopped (0.20 in (5.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 50 lb/in | 0.163 | 0.174 | 1.067 | solid: where the push stopped (0.20 in (5.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed across the base pieces, springs 50 lb/in | 0.163 | 0.192 | 1.178 | solid: where the push stopped (0.24 in (6.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 10 layers, pushed along the base pieces, springs 150 lb/in | 0.163 | 0.342 | 2.098 | solid: where the push stopped (1.00 in (25.4 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, finer crossings | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.26 in (6.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.138 | 0.14 | 1.014 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.138 | 0.143 | 1.036 | solid: where the push stopped (0.24 in (6.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.138 | 0.13 | 0.942 | solid: where the push stopped (0.36 in (9.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 1.5 lb/in | 0.138 | 0.146 | 1.058 | solid: where the push stopped (0.26 in (6.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, load 3,040 lb (13.5 kN) | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.13 in (3.3 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.138 | 0.149 | 1.08 | solid: where the push stopped (0.26 in (6.6 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.138 | 0.155 | 1.123 | solid: where the push stopped (0.28 in (7.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces | 0.138 | 0.152 | 1.101 | solid: where the push stopped (0.28 in (7.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.138 | 0.145 | 1.051 | solid: where the push stopped (0.24 in (6.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.138 | 0.177 | 1.283 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, springs 50 lb/in | 0.138 | 0.166 | 1.203 | solid: where the push stopped (0.28 in (7.1 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.138 | 0.328 | 2.377 | solid: where the push stopped (1.00 in (25.4 mm)) |
| side force at which the windward crossings unload, share of the load | long crib, 12 layers, pushed across the base pieces, springs 150 lb/in | 0.138 | 0.327 | 2.37 | solid: where the push stopped (1.00 in (25.4 mm)) |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.232 | 0.387 | 1.668 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed along the base pieces, with the pieces' own weight | 0.232 | 0.388 | 1.672 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 4 layers, pushed across the base pieces, with the pieces' own weight | 0.232 | 0.35 | 1.509 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.116 | 0.152 | 1.31 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 0.5 lb/in | 0.116 | 0.151 | 1.302 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, with the pieces' own weight | 0.116 | 0.152 | 1.31 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed across the base pieces, with the pieces' own weight | 0.116 | 0.139 | 1.198 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed across the base pieces | 0.116 | 0.137 | 1.181 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 50 lb/in | 0.116 | 0.163 | 1.405 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 8 layers, pushed along the base pieces, springs 150 lb/in | 0.116 | 0.179 | 1.543 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight, springs 0.5 lb/in | 0.077 | 0.092 | 1.195 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 0.5 lb/in | 0.077 | 0.09 | 1.169 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, with the pieces' own weight | 0.077 | 0.093 | 1.208 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed across the base pieces, with the pieces' own weight | 0.077 | 0.095 | 1.234 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed across the base pieces | 0.077 | 0.093 | 1.208 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 15 lb/in | 0.077 | 0.102 | 1.325 | solid: knee of the push curve |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 50 lb/in | 0.077 | 0.155 | 2.013 | solid: where the push stopped (1.00 in (25.4 mm)) |
| side force at which the windward crossings unload, share of the load | short crib, 12 layers, pushed along the base pieces, springs 150 lb/in | 0.077 | 0.258 | 3.351 | solid: where the push stopped (1.00 in (25.4 mm)) |

## How the designs got here

Each row is a point where an analysis result changed a design, a rating or a model, or showed that an earlier result was wrong. Newest first.

| date | item | kind | before | after | why |
|---|---|---|---|---|---|
| 2026-12-17 | toe-jack carriage (TJ4 and TJ12), second program | result confirmed | The carriage's solid readings came from one program; the guides alone had been modeled in a second. | Both carriages, built from the same definition in a second program with the end bands and the seat fixed, read the toe-end movement, the toe underside and the apron front within 1 % of the same fixed model here (TJ4 0.334 mm, 12.8 and 22.2 MPa per 1,000 lbf; TJ12 0.468 mm, 15.7 and 26.6 MPa). | A check of the carriage model and its readings by an independent mesher and solver. The rated model's supports (sideways at the bands, vertical at the seat) are not yet available there. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-17 | long cribs (8 and 12 layers): side force | rating | The long cribs' side force was the hand figure times the knee of a push that ran through (8 layers: 0.98, 0.249 of the load) or, for a crib whose pushes all stopped early, the knee of another push (12 layers: 0.795). | A push that stops where the windward crossings unload is read as the crib's tipping onset, a lower bound, and each crib is rated on the lowest knee or onset among its pushes: 8 layers 0.19 of the load (ratio 0.75), 12 layers 0.13 (ratio 0.74). | Every long-crib push that stalled stopped at the windward crossings unloading, whatever the solver setting; the side force there is a defined, conservative limit. Past it the crib can carry more, which is not counted. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-17 | toe-jack carriage (TJ12) | design | Open: a toe and apron rolled from one angle (a 1/2 in (12.7 mm) corner) was under study to lift TJ12 past the groove weld's 5,840 lb (26.0 kN). | TJ12 keeps the flat toe plate and its double-bevel groove weld at 5,840 lb (26.0 kN). The rolled-angle trial stays in the table: 7,150 lb (31.8 kN) at the corner with the beam seated, 5,370 lb (23.9 kN) on the toe's tip. | No stock angle or press-brake bend gives the trial's corner and apron length without a splice that carries the same moment; the toe must grow to keep bearing; it falls short with the beam on the tip; and TJ4 covers the worked house. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-17 | toe-jack carriage (swing guides) | design | Both builds listed two pieces of 2 x 2 x 1/4 angle as swing guides; the page called the solid reading a screening value (1.3 to 1.6 of first yield at the sizing force). | Both builds use 2 x 2 x 3/8 angle. Solid readings settled on meshes down to 0.03 in (0.8 mm): the 3/8 in (9.5 mm) angle 0.78 to 0.87 of first yield at the sizing force, the 1/4 in (6.3 mm) angle 1.30 to 1.39. | The 1/4 in (6.3 mm) angle would bend before it stopped the side push it is sized for. A second program read both angles within 5 % of the same faces. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-17 | shore saddle, four bolts, holes 1/8 in (3.2 mm) over | result corrected | The solid table held a 0.3 in (7.6 mm) row of the four-bolt saddle with 1/8 in (3.2 mm) holes marked finished, with a negative slip and a stiffness of 6.5e12 lb/in, and three unfinished rows from failed setups. | Those four rows are removed. The four-bolt saddle with 1/8 in (3.2 mm) holes reads 658,000 and 655,000 lb/in at 0.25 and 0.2 in (5.1 mm). | The 0.3 in (7.6 mm) mesh had one inverted element and was rebuilt with straight-edged quadratic nodes, which facets the bolt holes the joint's contact runs on. Such meshes are now refused for contact models. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-17 | pads on clay (case f22) | result confirmed | The pads' allowables on clay were the kit's hand figures, the solid check on coarse meshes for some pads and soils; the clay's stiffness (300 x its strength) was written from memory. | Every pad on every clay at 0.5 in (12.7 mm) or finer: the solid model holds 1.29 to 1.31 (pad A) and 1.07 to 1.11 (pads B, C) times the kit figure on every soil. The stiffness is the stiff end of a source range (100 to 300 for clays with PI over 50); settlement is shown as a range. | Kit figures kept: they are on the safe side everywhere. Settlement at 300 x strength is the low end. See [`soil.md`](soil.md). |
| 2026-12-15 | toe-jack carriage (swing guides), finer meshes | result corrected | Screening meshes of the solid model of one guide (0.125 to 0.065 in (1.7 mm)) read 33,000 to 42,000 psi (290 MPa) per 1,000 lb (454 kg) of push for the 2 x 2 x 1/4 angle (up to 1.6 of first yield at the sizing force) and 19,000 to 26,000 for 2 x 2 x 3/8. | At 0.06 and 0.04 in (1 mm) the 1/4 in (6.3 mm) angle reads 34,300 to 36,500 psi (252 MPa) (1.3 to 1.4 of first yield) and the 3/8 in (9.5 mm) angle 21,300 to 25,900 (0.8 to 0.96). The page's figure is the highest of those. With the guide set so the apron bears at the heel the readings are 30,500 and 20,200 to 23,700. | The coarse meshes had one or two elements through the leg and scattered high. The conclusion stands: the 1/4 in (6.3 mm) angle passes first yield at the sizing force, the 3/8 in (9.5 mm) angle does not. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | toe-jack carriage (swing guides) | model error | The guides (2 x 2 x 1/4 angle) were sized by hand as a cantilever in simple bending: 0.67 to 0.70 of first yield at a side force of 0.3 of the rating. | A solid model of one guide (case f23, screening meshes) reads 33,000 to 42,000 psi (290 MPa) per 1,000 lb (454 kg) of push near the foot, about twice the hand figure: up to 1.6 of first yield at the sizing force. A 2 x 2 x 3/8 angle reads 19,000 to 26,000 psi (179 MPa) (up to 1.0). The page shows the solid reading; the builds still list the 1/4 in (6.3 mm) angle until finer meshes and a choice of size. | The apron pushes on one leg, off the angle's shear center, so the leg bends across its width and the angle twists; the stress follows the leg's thickness. The hand check saw neither. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | permanent piers (concrete pads) | result corrected | Pad thickness counted the whole depth of the cast concrete in bending: 4 to 6 in (152 mm) pads for most soils, 6 in (152 mm) for the worked pier on the worst Houston clay; load after 3 days. | Plain concrete cast against soil is counted 2 in (50.8 mm) thinner than it is cast. Pads are 6 to 10 in (254 mm): 8 in (203 mm) for the worked pier on every soil (30 in (762 mm) square x 8 in on the worst Houston clay). Load after 7 days. | The plain-concrete rule and the bagged mix's strength gain were read from their sources; both had been written from memory. See [`tools/piers.md`](tools/piers.md). |
| 2026-12-15 | wind on a house standing on jacks and cribs | result corrected | Roof uplift taken as 0.7 of the velocity pressure over the roof's plan, a remembered figure; working gust on friction 0.2 of 68 mph in a town. | Uplift 0.5, from the code's table for a 25 degree gable roof (windward slope about 0.35, leeward 0.6). Working gusts rise 1 to 4 mph; on friction 0.2, 70 mph in a town. | The coefficient table was read from its source. The rocking and friction ranking of the supports does not change. See [`tools/wind.md`](tools/wind.md). |
| 2026-12-15 | toe-jack carriage (TJ4, TJ12) | result corrected | The throat of the toe-to-apron groove weld with its cover fillet was taken from a root moved 1/8 in (3.2 mm) toward the face (0.354 in (9 mm) a side); TJ12 was rated 5,880 lb (26.2 kN) on that weld. | The throat is the shortest distance from the joint's root to the weld's face, less 1/8 in (3.2 mm) (0.326 in (8.3 mm) a side), as the welding code words it. TJ12 is rated 5,840 lb (26.0 kN) on the same weld; TJ4's weld check falls from 6,720 to 6,660 lb (29.6 kN) and its rating (toe bearing, 5,680 lb (25.3 kN)) does not change. | The rule had been written from memory; read from the source, the 1/8 in (3.2 mm) comes off the whole throat, not off the bevel's depth before the fillet is added. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | short cribs; slope limits; shore joints | result confirmed | The short cribs' push knees, the slope limits at the lighter load and the shop-built shore joints had each been read from one setup. | Short cribs pushed with the pieces' own weight and with holding springs ten times softer give the same knees (4 layers 0.39 of the load, 8 layers 0.15, 12 layers 0.09), and across the base pieces the same or lower (0.35, 0.14, 0.09), the lower used. Under a solid beam the welded heads' slope at first yield at 3,040 lb (13.5 kN) is 1.05 to 1.08 of the rated slope, as at 6,080 lb (27.0 kN). The two-bolt saddle and the scabs with holes 1/8 in (3.2 mm) over the bolt read within 8 % of the standard holes. A dynamic solve of the 12-layer short crib never got past its first push step and gives no reading; the crib page had printed its noise as a reading for a day and no longer does. | Checks queued to see whether the readings rest on the model's helpers or on one hole size; they do not. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-15 | toe-jack carriage (TJ12) | result confirmed | TJ12's mast on its 3/4 in (19 mm) doubler at the 0.15 in (3.8 mm) mesh had been solved once, by the Windows build of CalculiX. | The same model solved three more times: CalculiX on Linux with the PaStiX solver, with and without the GPU, and on Windows with more threads. All four give the same first-yield loads to the printed digits. | To check that a faster solver gives the same answer before fine meshes are moved to it. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | long crib, 10 layers | result confirmed | The 10-layer long crib's push stopped where its windward crossings unload, with self-weight and the standard holding springs. | Pushed again without self-weight and with springs ten times softer, it stopped at the same travel (0.216 in (5.5 mm)). No push of a 10-layer long crib passes that point; its tipping is read at the unload. | A stop that does not move with the helpers is the crossings unloading, not the model's springs. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-15 | toe-jack carriage (TJ12) | design | TJ12's mast and jack stood on the 3/4 in (19 mm) base plate; the rated case gave first yield at 3,740 lb (16.6 kN) against a 6,080 lb (27.0 kN) target. | A 3/4 in (19 mm) doubler (cut from the same 3/4 x 6 bar as the base plate) is welded under the mast and jack. On three meshes the mast and base first yield at 6,590 lb (29.3 kN) or more; TJ12 now rates on its toe-to-apron groove weld as a small welder makes it, about 3 % under the target. Kept as the build for the 12 ton jack; TJ4 is the carriage recommended for the worked house. | A 1/2 in (12.7 mm) doubler gave 5,990 lb (26.6 kN) at its lowest. Reaching the full target needs an 8 in (203 mm) apron and toe, with new solid runs; on Houston clay the ground caps TJ12 well below either figure. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | toe-jack carriage (TJ4, TJ12) | rating | The toe-to-apron joint was a groove welded through the apron, rated as strong as the apron. No swing guides in the builds. | Every weld is sized for a small stick or flux-cored welder (about 70 A) laid in passes: the toe-to-apron joint is a double-bevel groove counted only to its bevels less 1/8 in (3.2 mm), plus its cover fillets. TJ4 still rates on the toe's wood bearing; TJ12's hand rating falls to that joint, below its target, and no size in the search reaches it. Both builds get swing guides on 5 in (127 mm) wings butt-welded to the base plate's edges by the same kind of groove. | A full-penetration joint in 3/4 in (19 mm) plate needs more current or back-gouging than the welder at hand gives; a joint counted only for what the bevels guarantee can be made with it. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-15 | site kit, toe-jack carriage, shores, rakers | rating | Every pad was checked at one soil value, the code's 1,500 psf (71.8 kPa) for clay; the toe-jack carriage's use steps put it on two 2x8 on any firm ground, and a shore on pad A. | A new page puts every ground-bearing piece on five soils, two code values and three Houston cases from the borings near the house. The usable load is the lower of the tool and the ground. The carriage on its two 2x8 holds less than its rating on every soil; on clay it stands on pad B or the new pad C (three layers of 2x12, 36 x 22-1/2 in (914 x 572 mm) on the ground), chosen from the table. On the worst Houston clay the ground under pad A holds less than any shore, so shores stand on pad B or C there. | The steel and wood ratings assumed the ground would hold. Near the University of Houston the 10th-percentile clay allows about 1,100 psf (52.7 kPa), under the code value, and by a bayou about 600 psf (28.7 kPa). See [`soil.md`](soil.md). |
| 2026-12-15 | Houston soil cases (site soil) | rating | The Houston cases came from borings south and west of the site: Spur 5 beside UH, SH 288 and older logs. Typical upland clay allowed 2,227 psf (107 kPa), the bayou edge 617 psf (29.5 kPa). | Four downtown reports join them: St. Emanuel St (1.0-1.2 mi north-west of the site), I-45 Segment 3 and two UPRR crossings of IH 10 (1.7-3.1 mi). The worst upland case is unchanged at 1,086 psf (52.0 kPa); typical upland clay now allows 2,409 psf (115 kPa) and the bayou edge 666 psf (31.9 kPa). The page also gives the expected water table at the site, about 18-23 ft down. | Logs on the other side of the site, and nearly as close as the UH ones, test whether the UH borings stand for the house; they agree on the worst case. See [`geotech.md`](geotech.md). |
| 2026-12-15 | toe-jack carriage (TJ4) | design | TJ4's mast and jack stood on the 3/4 in (19 mm) base plate; the rated case (the mast held only by its fillet weld, on a pad free to part from the plate) gave first yield at 4,190 lb (18.6 kN), under the 4,560 lb (20.3 kN) target. | A 1/2 in (12.7 mm) doubler is welded on top of the base plate under the mast and the jack, from the plate's back end to the jack's front edge. On three meshes (0.3, 0.2, 0.15 in (3.8 mm)), fused and with its perimeter weld alone, the lowest first yield of the mast, its weld, the base plate and the pad is 5,600 lb (24.9 kN); the rating is now the toe's side-grain bearing (hand check). The toe still sits on the 3/4 in (19 mm) plate, so the smallest gap it goes under is unchanged. | A 1-1/4 in (31.8 mm) base plate also cleared the target but raised the toe by 1/2 in (12.7 mm); the doubler thickens only the part under the mast. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-14 | toe-jack carriage (TJ4) | design | The sleeve a plain pipe on the mast; the mast welded straight to the 3/4 in (19 mm) base plate. | TJ4's sleeve has a 1-1/2 in (38.1 mm) collar of the next pipe size around each end, welded on, as the solid runs with the sleeve in contact had it; the build, cut list, drawing and cost carry them. Its rating does not change (the mast on its base plate governs). A 1/2 in (12.7 mm) doubler under the mast and jack is run on one coarse mesh: the mast's reading rises from about 4,100 to 5,900 to 6,100 lb (27.1 kN). | The collars stiffen the sleeve's ends where the side forces bear and cost one pipe nipple. The 1-1/4 in (31.8 mm) plate that clears the target would raise the toe and the smallest gap it goes under; the doubler keeps the 3/4 in (19 mm) plate under the toe and thickens only the part under the mast. The swing guides were meant to go in with the collars but need a wider plate under the apron, so they wait. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-08 | tall builds TC, TS | rating | Slope allowables with the beam over the head as a bed of springs as long as the beam is deep. | The same check with the bed stiffened by the ratio a solid beam gives (about 6 to 7); the allowables at a quarter to one degree are lower, and the slope covered by the page's main figures is smaller. | A solid model of the beam, grain along it, resists a turning face far more stiffly than separate springs: the load spreads along the grain. The page had said the spring bed did not understate the moment; it did. See [`tall_lifts.md`](tall_lifts.md). |
| 2026-12-08 | X1 | rating | Slope limit read with the base plate held: first yield at 1.15 deg at the doubled pier load. | Rated at the lower of two bases, held and on its wood pad: 0.24 deg at the doubled load, on the pad. Unchanged at the holding load and for X2. | A held base was assumed to be the harder case for the screw. Run on the pad, with contact that can open, it was not. See [`head_options.md`](head_options.md). |
| 2026-12-09 | J1L, J1-CL | rating | At the full rating the loose heads' slope limit was read from one run each (0.19 and 0.34 deg), and the stiffer wood bed had only been tried at a joist's ordinary load, where it changed nothing. | Rated at the lowest of their runs. With the bed 4 times stiffer the limit at the full rating falls to 0.16 and 0.24 deg, still above the welded heads' 0.15 and 0.20 deg. J1L's run at seat friction 0.3, which had stopped, ran to the end with smaller steps and agrees with the 0.74 run. | The stiffer-bed runs at the full rating had not been made; they show the loose head is not free of the bed once the load holds the plate flat on its nut. See [`head_options.md`](head_options.md). |
| 2026-12-09 | J1, J1-C, J1L, J1-CL | design | One lag hole in the middle of each lug, so the two 1-1/2 in (38.1 mm) lags faced each other through a 1-1/2 in (38.1 mm) joist and would have met. | Each lug's hole is 1 in (25.4 mm) from the middle of its length and one lug is turned end for end, so the lags are 2 in (50.8 mm) apart along the joist. | Found while drawing the lags and shims into the head's cross-section. See [`head_options.md`](head_options.md). |
| 2026-12-09 | C1R, C1AR, S1R | result confirmed | The rocker heads' slope readings came from one bed stiffness; the welded heads had lost part of their limits on a stiffer bed. | With the bed 2 and 4 times stiffer and the bar dry, the largest screw stress moves by less than half a percent in all twelve runs. C1AR on its pad at 6,080 lb (27.0 kN) reads lower than with its base held. | Every rated row was to be rerun on the stiffer beds once one row had proved sensitive. See [`head_options.md`](head_options.md). |
| 2026-12-09 | C1, C1A, S1, J1, J1-C, J1L, J1-CL, X1 | result confirmed | The slope limits the ratings rest on (bed 4 times stiffer) had been run on one mesh, 0.2 in (5.1 mm). | At 0.15 in (3.8 mm) they move by under 2 %, except the welded J1 at 5,080 lb (22.6 kN), which rises 5 %. The loose heads stay above the welded ones. | A rating should not rest on one mesh; the loose heads' margin over the welded ones was small enough for a mesh effect to reverse it. See [`head_options.md`](head_options.md). |
| 2026-12-09 | toe-jack carriage (TJ4, TJ12) | rating | Each build rated at the lowest reading on any mesh, the coarse ones included, which left both below the load sized for. | Rated on each reading's finest mesh. Finer meshes settled the arms' reading and confirmed the pad's: both builds are still below the load sized for, governed by the pad under the base plate. Wider and thicker base bars were tried and are listed as tried, not adopted; the pad's pressure will be rated on a mean over a square once the saved runs are read that way. | The pad's highest node sits under the plate's edge and rose with every mesh on the wider plate, like a corner stress. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-14 | box cribs, sideways push | result corrected | The 12-layer long crib's push stopped early in both directions, while the crib was still stiff; the cause was not known (2026-12-11: not loose pieces). | Every long-crib push that stops early stops where the windward crossings unload: side force times height equal to the load times the crossings' distance from the middle (6.25 in (159 mm), against 8 in (203 mm) to their outer edge for tipping), 0.96 to 1.14 of that figure with the standard springs, whatever the contact stiffness or step size. There the stack goes from four crossings to two at once and the static solve cannot follow. The 8-layer crib got past it and reached near its tipping figure. No rating changes. | The stall force did not move when the contact was made five times softer (only the travel did); the hand unload figure predicts it. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-13 | toe-jack carriage, 1-1/4 x 6 base plate | result confirmed | On a 1-1/4 x 6 plate running 2 in (50.8 mm) forward the rated case (mast on its fillet weld, pad free) read 6,220 lb (TJ12) and 5,720 lb (TJ4) at 0.2 in (5.1 mm) only. | Three meshes: TJ12 5,930 / 6,220 / 6,050 lb (26.4 / 27.7 / 26.9 kN) and TJ4 5,650 / 5,720 / 5,900 lb (25.1 / 25.4 / 26.2 kN) at 0.3 / 0.2 / 0.15 in (7.6 / 5.1 / 3.8 mm), the mast governing. TJ4 clears its 4,560 lb (20.3 kN) by 29 %; TJ12 is 0.5 % under its 6,080 lb (27.0 kN) on the finest mesh. The 1-1/4 x 8 plate (TJ12 6,710 lb (29.8 kN) at 0.2 in (5.1 mm)) has one mesh. No plate is adopted yet. | The plate is the cheapest change that brings both builds back to their loads; TJ12 needs the longer plate or a load 30 lb (133 N) lower. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-13 | slope limits under a solid beam | result confirmed | The solid-beam check of the slope limits was on 0.2 in (5.1 mm) meshes, J1 and C1 also on 0.15 in (3.8 mm). | All eight builds on 0.15 in (3.8 mm): within 2 % of 0.2 in (5.1 mm) (J1 7 %); C1AR again reaches 1.5 deg without first yield. Every build reads 1.04 to 1.14 of its rated slope. | Mesh check of the comparison; the ratings stand. See [`head_options.md`](head_options.md). |
| 2026-12-13 | timber shores, wood scabs | result confirmed | The scab joint's bolts and stiffness were hand figures only. | Solid model of two posts end to end with a gap, all load through the bolts and the two 2x4 scabs, three meshes and tight holes: posts bear at 1.01 to 1.12 of the hand figure, scabs at 1.21 to 1.23, bolts 18 ksi (124 MPa) against 45, joint 0.70 to 0.74 as stiff as by hand. The four-bolt saddle with tight holes reads 952 psi (6.56 MPa) in the wood. Nothing near first yield at the hand limit. | First solid check of the wood-only joint; the hand bolt value stays the limit. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-11 | box cribs, sideways push | result corrected | The tall long cribs' push runs stopped early, and the entry of 2026-12-10 put it down to pieces the model holds too weakly: with their own weight on, the pieces were expected to stay put and the runs to finish. | With every piece's own weight in the model the runs still stop: the long crib of 8 layers at 0.47 in (11.9 mm) of travel with the side force at 0.254 of the load, which is its hand tipping share; the long crib of 12 layers at 0.26 in (6.6 mm) at 0.149 (hand 0.176); the short crib of 4 layers at 0.18 in (4.6 mm) at 0.390 (hand 0.357). The short crib of 8 layers finishes at 0.187 (hand 0.179). The stop is the crib reaching the side force at which it tips, not loose pieces; the solver cannot follow a crib past that point under a forced travel. No rating changes. | The own-weight runs took away the explanation and the hand tipping share fits three of the four within 10 %. The 12-layer long crib stops 15 % short of it and is still unexplained. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-11 | slope limits of the welded heads | result confirmed | Rated slope limits came from a bed of wood columns under the head, at one and at four times the hand bearing stiffness, rated at the lower. | With one solid orthotropic piece of the beam in place of the column bed the limits are 0.214 deg (C1, 6,080 lb (27.0 kN), 0.2 and 0.15 in (3.8 mm) meshes agree), 0.267 deg (C1A), 0.239 deg (S1) and 0.173 deg (J1, 5,080 lb (22.6 kN)): each 4 to 14 % above the rated one; J1, J1L, X1 and C1 at 3,040 lb (13.5 kN) the same, and the rocker C1AR reaches 1.5 deg without first yield. The ratings stand; the comparison is a table on the head options page. | The column bed was the one part of the slope model that was not a solid; the check says the stiffer bed is the safe side of it. See [`head_options.md`](head_options.md). |
| 2026-12-11 | timber shores, welded saddle | result confirmed | The saddle's bolts, seat and stiffness were hand figures only. | Solid model of the saddle carried on its bolts through contact, at the joint's hand limit, 0.3 in (7.6 mm) mesh only: it slips 0.009 in (0.2 mm); the wood's mean bearing on the worst hole is 838 psi (5.78 MPa) (three bolts) and 868 psi (5.98 MPa) (four) against 781 and 742 psi (5.12 MPa) by hand and a dowel bearing strength of 6,160 psi (42.5 MPa); bolts 19 and 21 ksi (145 MPa) against 45; the seat plate 9 and 8 ksi (55.2 MPa) where the hand strip formula gives 32 and 23. Stiffness is 0.75 and 0.67 of the hand slip modulus. Confirmed at 0.2 in (5.1 mm) for both saddles (readings within 6 %, wood mean 790 and 870 psi (6.00 MPa)); with tight holes the wood mean rises to 934 psi (6.44 MPa). On the shores page. | First solid check of the shop-built joint; nothing in it is near first yield at the hand limit. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-11 | toe-jack carriage (TJ4, TJ12) | rating | TJ4 rated 5,680 lb (25.3 kN) and TJ12 5,060 lb (22.5 kN): each truer model (sleeve as contact, pad free to part, mast joined by its fillet weld) had been run one at a time. | With the mast joined only by its fillet weld and the pad free to part from the base plate in the same model, the mast reads first yield at 3,740 lb (TJ12, 0.15 in (3.8 mm) mesh; 3,880 and 3,670 lb (16.3 kN) at 0.2 and 0.3 in (7.6 mm)) and 4,190 lb (TJ4, 0.15 in (3.8 mm) mesh; 4,060 and 4,010 lb (17.8 kN) at 0.2 and 0.3 in (7.6 mm)). Both builds are rated there, below the loads they were sized for. On a 1 in (25.4 mm) base plate the same case reads 5,080 lb (TJ4, 1 x 6) and 5,490 lb (1 x 8), above TJ4's load; TJ12 reads 5,210 and 5,820 lb (25.9 kN) on 1 in (25.4 mm) plates, below its 6,080 lb (27.0 kN), and 6,220 lb (1.25 x 6) and 6,710 lb (1.25 x 8) on 1-1/4 in (31.8 mm) plates, above it; a plate running 3 in (76.2 mm) forward in place of 2 gains nothing. With collars on the sleeve the carriage itself reads 8,860 lb (39.4 kN) or more seated. No plate or collar is adopted yet. | The two idealizations each flattered the mast's foot; together they hid most of the bending the base plate's flexing puts into the pipe wall above the weld. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-11 | raker shores | design | No page: a raker's top cleat was on the fasteners page as a nail group, its foot on the sliding page. | A page for the whole raker. With ordinary nail values in wet wood a 4x4 raker at 60 degrees holds about half its published emergency rating, set by the top cleat's nails; the uplift on the wall plate is 1.7 times the push, so the plate's fastening to its stud matters as much as the cleat. | The published rating is on a 2:1 basis with nail values raised 60 % for emergency work; a repair keeps a raker up for weeks. See [`tools/rakers.md`](tools/rakers.md). |
| 2026-12-11 | needle beams | design | No page: needles were on the list of tools to look at. | A page with six timber needles checked by hand. Bending of the needle sets nearly every case: a 4x6 with jacks 24 and 36 in (914 mm) from the wall carries 1,230 lb (5.47 kN) and suits the gable wall only; under the eave wall the needle has to be two 2x10 or 2x12 with the jacks close to the wall. | The reach from the wall to each jack multiplies the wall load into bending; the usual drawing of a single timber on two far jacks does not carry a roof-bearing wall. See [`tools/needles.md`](tools/needles.md). |
| 2026-12-11 | rocker heads (C1R, C1AR, S1R) | design | The rocker builds had pieces, steps and a figure on the head options page only; their cut list, weld schedule and build steps in the code were those of a swivel cup head, and they had no CAD. | Cut list, weld schedule and build steps are the rocker's own (welded head plate, half pipe, bar, loose top plate, end stops); the builds have STEP files, renders and fabrication sheets with drill templates. The loose-head joist builds J1L and J1-CL have STEP files too. | The sheets are what a welder works from; the head options page stays the place for the reasons. See [`fabrication.md`](fabrication.md). |
| 2026-12-11 | toe-jack carriage | result corrected | Sliding of the toe or the base judged at a steel-on-wood friction of 0.3, a recalled figure: fully seated, the carriage slid at 0.3 of the load (16.7 deg). | Sliding judged at 0.2, the low end and wet value of a published range of 0.2 to 0.6: fully seated, it slides at 0.2 of the load (11.3 deg). The solid model's pad friction stays 0.3. | The value was looked up; one measurement of smooth steel on wood is lower still (0.1). See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-11 | timber shores | design | The two-piece shore was the lapped pair with two bought clamps: 4,000 / 3,169 / 2,505 lb (17.8 / 14.1 / 11.1 kN) at 6 / 8 / 10 ft (3.05 m). | Three shop-built joints that put the posts in line are on the page beside it: a welded saddle (three bolts, the cost of two clamps), the same with four bolts, and wood scabs with no welding (dearer); each carries more than the lapped pair at every height (table on the page). Tried and listed, not yet the recommended build: no solid model. | The clamps do not limit the lapped shore; the step in the load path does. Slack in the bolt holes costs the in-line shore 13 to 26 % of a continuous post. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-10 | toe-jack carriage (TJ12) | rating | TJ12 rated 6,810 lb (30.3 kN) on its hand checks, with solid models that held the sleeve on ideal supports, fused the mast to the base plate and bonded the pad to it. | TJ12 rated 5,060 lb (22.5 kN), below the 6,080 lb (27.0 kN) sized for: with the sleeve bearing on the mast through contact, the sleeve's wall reaches first yield there (6,917 psi (47.7 MPa) per 1,000 lb (4.45 kN) on two meshes). The other truer cases also read below the hand rating (mast above its modeled weld 6,640 lb (29.5 kN), mast with the pad free to part 6,340 lb (28.2 kN)). TJ4 keeps 5,680 lb (25.3 kN) in every case. The rating is now the lowest reading over the build as modeled and these cases; a beam on the lip's tip or edge is printed beside it as a de-rated figure. | The first models' supports and joints were kinder than the build. The weld's own throat reads 0.95 of its hand check, so the hand weld check stands. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-10 | C1, C1A, S1, J1-C, J1-CL, X1; C1R, C1AR, S1R | result confirmed | Rated slope limits on two meshes (0.2 and 0.15 in (3.8 mm)); rocker heads on one (0.2 in (5.1 mm)). | Slope limits at 0.12 in (3 mm) are within 1 % of 0.15 in (3.8 mm). Rocker heads at 0.15 in (3.8 mm) are within 1.6 % of 0.2 in (5.1 mm); C1AR at 6,080 lb (27.0 kN) stays just under first yield (35.6 ksi (245 MPa)). | A rating rests on three meshes; the rocker rows had one. See [`head_options.md`](head_options.md). |
| 2026-12-10 | long crib, 12 layers | result confirmed | The push along the base pieces stopped near 0.25 in (6.3 mm) with the standard holding springs; one run with springs ten times stiffer was recorded both as stopping at 0.278 in (7.1 mm) and as running the full 1 in (25.4 mm). | Run again: with springs at 50 lb/in the push runs the full 1 in (25.4 mm) both times; with 5 lb/in it stops near 0.22 in (5.6 mm) again. The early stop is pieces the model holds too weakly, not the crib tipping. The stiff-spring run is shown and not rated on. | The two records disagreed; the solver's own status file settled it. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-09 | toe-jack carriage (TJ4, TJ12) | rating | Both builds below the load sized for (4,230 and 4,590 lb (20.4 kN)), governed by the pad's pressure under the base plate read at its highest node. | Both meet the load sized for, at their hand ratings (5,680 and 6,810 lb (30.3 kN), bearing under the toe). The pad's mean over a 1 in (25.4 mm) square is 52 to 53 psi (0.365 MPa) per 1,000 lb (4.45 kN) on all three meshes, 1.2 to 1.3 times the hand figure; the highest node (82 to 89) is printed beside it and not used. The wider and thicker base bars lower the pad's pressure further and are not needed. | The highest node sits under the plate's edge and grew with the mesh on the wider plates; wood bearing across the grain is a limit on an area, not on a point. The saved runs were read again without solving. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-09 | J1, J1L | result confirmed | Welded J1 at 5,080 lb (22.6 kN) rose 5 % from the 0.2 to the 0.15 in (3.8 mm) mesh; the loose J1L was 5 % above it. | At 0.12 in (3 mm): J1 0.155 deg, J1L 0.159 deg. Both have settled within 2 %; the loose head is ahead by 3 %, which is no more than the mesh moves either. | The one rated limit that moved more than 2 % was run on a finer mesh. See [`head_options.md`](head_options.md). |
| 2026-12-09 | toe-jack carriage (TJ4, TJ12) | design | No tool for a beam sunk below the 5-1/2 in (140 mm) the low-gap jacks need. | A welded carriage for a bought bottle jack with a toe 7/8 in (22.2 mm) above the ground, in two sizes, as a screening design with hand checks and coarse solid models. | First sizing by hand put the limits in the wood (bearing under a 3 in (76.2 mm) lip), the toe-to-apron joint (plain fillets carry a third of the apron) and the mast's weld. The first solid models then read above the hand checks at the arms' joint to the sleeve and at the pad under the jack, and took TJ12 below its target. See [`tools/toe_carriage.md`](tools/toe_carriage.md). |
| 2026-12-09 | C1, C1A, S1, J1, J1-C, X1 | rating | Slope limits of the welded heads and of X1 rated from one run each, the beam's wood under the head a bed of springs. | Rated at the lowest of three runs: the bed as modeled and 2 and 4 times stiffer. The limits fall by 9 to 31 % (J1-C at its full rating most). | A solid beam is 2 to 3.5 times stiffer in turning than the spring bed (case f19), and a stiffer bed bends the screw sooner (first seen on C1A, then on every rated row). The earlier figures were on the unsafe side. The loose heads (X2, J1L, J1-CL at a joist's load) do not change with the bed. See [`head_options.md`](head_options.md). |
| 2026-12-09 | J1L, J1-CL | result confirmed | Slope rows from a trial nut narrower than the hex nut the builds use. | Run on the as-built hex nut: no yield to 1.5 deg at a joist's load, also at dry-steel seat friction 0.74, on the pad and with the bed 4 times stiffer; at the full rating above the welded build. J1L at the full rating is from the friction 0.74 run; its run at 0.3 stopped at the first tilt step. | The wider nut was expected to cost some slope; it did not. See [`head_options.md`](head_options.md). |
| 2026-12-09 | X1 | design | A button on the wrench nut listed as a variant that helps at one load and hurts at the other, cause unknown. | Closed, not adopted. The cause is friction on the button: at seat friction 0.05 the screw never yields, at 0.16 (greased steel) it yields about where the dry button does. | Grease does not bring the friction low enough, and the button makes the holding load worse than the plain nut. See [`head_options.md`](head_options.md). |
| 2026-12-08 | J1, J1-C | design | One head: the channel welded to the screw. The loose channel head was listed as a variant tried, not adopted. | Two builds each: welded (J1, J1-C) and loose on a standard hex nut welded around the screw's top (J1L, J1-CL), with pieces, build steps, use steps, a drawing and checks. | Each is better somewhere. Loose: no slope limit at a joist's working load, and the head can be lagged up before the jack goes under. Welded: the jack stands without a brace and the lugs stop the screw turning. The rating is the same and neither follows a slope at the full rating. See [`head_options.md`](head_options.md). |
| 2026-12-08 | X1, J1, J1-C | design | No alternative to the loose plate on a nut (X1) or the welded channel head (J1, J1-C) had been tried. | A button on X1's nut and a loose channel head on the joist jacks were run and are listed as variants tried, not adopted. | The button raises X1's limit at the doubled load and lowers it at the holding load; the loose channel head removes the limit at a joist's working load and barely moves it at the rating. See [`head_options.md`](head_options.md). |
| 2026-12-07 | X1, X2, J1, J1-C | rating | No slope limit: the slope case could not build these jacks. | Slope limits on the head-options page. The channel head yields its screw at a fraction of a degree, like the pier jacks' welded head; the loose head of X2 does not reach yield, and X1 is near yield at a doubled load. | The coverage table showed the gap. The case got the low-gap base and loose head, and the channel head's lugs, as branches of the existing model. See [`head_options.md`](head_options.md). |
| 2026-12-07 | cribs, 8 and 12 layers | rating | Sideways pushes reported the largest side force reached and called it a lower bound on the tipping force; the pushes had not peaked. | Pushes are read at the knee of the curve, where the crib stops being stiff. The taller cribs start to rock below the hand tipping figure; the build table's side force is now the hand figure times that ratio. | Longer pushes showed the force still creeping up after several inches of travel, which a tipping crib cannot do: it comes from elastic wood and the springs that hold loose pieces in the model. The knee is close to block tipping once the seat's travel is taken off, and still below it. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-07 | lapped shore | result confirmed | The solid model's ratio was lowest for the shortest shores, on one mesh; a mesh effect was not ruled out. | Every row repeated on finer meshes with no change; the frame model is more conservative for short shores. | A single-mesh result that differs from its comparison has to be shown not to be the mesh before it is read. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-06 | lapped shore | design | Clamps drawn one near each end of the lap. | Both clamps on the lower post, 12 in (305 mm) apart, as the maker shows; allowables on the page are for that spacing. | The frame model depends on clamp spacing; the first model did not follow the maker's instructions. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-06 | tall builds TC, TS | rating | One allowable per height with an end eccentricity of depth/6, slope of the beam not considered. | Allowables at 0.25 to 2 deg of beam slope beside it, and the slope the page's figure covers. | The short-jack slope runs showed that a fraction of a degree matters; the tall check had no slope input. See [`tall_lifts.md`](tall_lifts.md). |
| 2026-12-04 | crib, long | model error | Solid model of the long crib failed to converge. | A solid top layer of three 4x4s under the seat wherever the seat does not reach the crossings; the build table lists it. | The 6 in (152 mm) seat sat in the gap between the two top pieces: a mistake in the model that would also be a mistake on site. See [`tools/cribs.md`](tools/cribs.md). |
| 2026-12-04 | lapped shore | result corrected | Screening estimate: a lapped shore is stronger than a single post. | A lapped shore carries 41 to 71 % of a single post of the same length. | The estimate counted crookedness twice. Redone with the NDS column form and no added bow, and checked by hand statics. See [`tools/shores.md`](tools/shores.md). |
| 2026-12-04 | welded and rocker heads | rating | Slope limits with the beam turning about its underside. | Slope limits with the beam turning about its mid-depth, bracketed by the underside and the top; rocker bar left dry. | Where the beam turns sets the side push on the head, which sets most of the screw's bending. Mid-depth is the neutral choice; both extremes are printed. See [`head_options.md`](head_options.md). |
| 2026-12-02 | C1, C1A, S1 | design | One head: a plate welded to the screw. | A second head option, a top plate on a 1 in (25.4 mm) bar in a half pipe (C1R, C1AR, S1R). | The slope runs put first yield of a welded head's screw at a fraction of a degree under a pier load. See [`head_options.md`](head_options.md). |
| 2026-11-29 | X1 | design | Loose head plate 3/8 in (9.5 mm) thick. | Head plate 1/2 in (12.7 mm) with a centering collar. | The head-plate bending check, added that day, put the 3/8 in (9.5 mm) plate below the demand. See [`low_clearance.md`](low_clearance.md). |
| 2026-11-29 | solid case f11 | model error | Wood columns under the beam about 15 % weak. | Columns scaled for the gaps between them. | The crushing area was not corrected for the gaps. See [`solid_cases.md`](solid_cases.md). |

## Not done for anything on these pages

|  |  |
|---|---|
| **Load test** | No jack, crib, shore or fastener group on these pages has been loaded. |
| **Weld quality** | Every weld is assumed sound and full size. No procedure, inspection or bend test is specified. |
| **Repeated use** | No fatigue, thread wear or corrosion allowance. The jacks are treated as temporary tools used a few times. |
| **Long holds** | Creep of wood is in the tall-post check only. A short jack left in place for months is not assessed; the IRC minimum for a permanent steel column is 3 in (76.2 mm) pipe. |
| **The house itself** | The beam's own bending and shear at the lift point, the old piers, and the framing above are outside the scope. |
| **Ground** | Soil bearing is the presumptive 1,500 psf (71.8 kPa) of the IRC table for clay; no soil was measured at the house. Public TxDOT borings 1 to 3 mi away put the worst-case allowable for a pad below that value ([geotech.md](geotech.md)); the pads have not been resized for it. |
| **Direction** | Lean, slope and racking are analyzed in each jack's weak direction only; twist and combined directions are not. |
| **Dynamics** | No impact, dropped load, wind on a lifted frame or seismic case. |

Sources and their status (read, recalled, assumed) are in [`bibliography.md`](bibliography.md). A value written from memory is marked `*` on the page that uses it.
