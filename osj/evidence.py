# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""What was checked for each build, by which method, and what was not. Read by analysis/23_evidence.py.

One entry per engineering consideration. `tables` maps a method level to the result tables that hold it; the script
looks each build up in those tables, so the coverage matrix follows the results on disk. The prose says what the
check is, what it assumes and what it leaves out. Levels:
  hand   closed-form check (AISC 360, NDS, plate and contact formulas)
  model  beam, frame or stack model (OpenSeesPy, PyNite, the beam eigen-solver)
  solid  CalculiX solid finite elements
  cad    volumes of the parametric definition against the CadQuery solids
"""

LEVELS = ("hand", "model", "solid", "cad")
LEVEL_WORD = dict(hand="hand", model="model", solid="solid FE", cad="CAD check")

# table name -> (column that names the build, or None when the table is one generic case)
C = [
    dict(id="plumb", title="Strength when plumb: every part in the load path",
         page="decision_table.md",
         question="With the load straight down the screw and the beam held sideways, which part reaches its limit first, and at what load?",
         how="A closed-form check of each part in turn: the screw as a column between nut and head (yield and buckling, K = 2.0), thread stripping, "
             "thread flank pressure while turning, the nut on the cap plate, the body pipe as a column in the sway and top-held modes, the fillet welds "
             "(no end bearing counted), the head and base plates in bending, and the plates bearing on side-grain wood (NDS, Southern Pine No.2). Steel "
             "checks follow AISC 360 with its safety factors; plate bending is rated at first yield with no further factor; wood bearing uses the NDS "
             "allowable. The lowest allowable is the rating printed in the decision table.",
         assumes="Code-minimum yield for each steel (the values are in `osj/data.py` and on each design sheet), full-size sound welds, dry lumber unless a wet row is shown, load centered on the head.",
         missing="Measured material strength; weld quality; any load test.",
         tables=dict(hand=[("limit_states_all", "variant"), ("mcilhenny_tall", "design")])),
    dict(id="head", title="Head plate bending under the beam",
         page="solid_cases.md",
         question="The head plate is a small plate on a screw under a wide beam. Where does it first yield, and does the strip formula used by hand hold?",
         how="Solid model of the plate on its screw pressed against a wood patch, for several patch widths (a 2x on edge, a 4x, a 6x) and plate meshes. "
             "The stress is read outside a keep-out ring around the weld toe, where the sharp corner in the model gives a stress that grows with the mesh. "
             "The result is a stress per kip and the load at first yield, set beside the hand strip formula.",
         assumes="Elastic steel; the weld is a bonded joint without its fillet; wood as an elastic orthotropic block.",
         missing="The weld itself (throat stress, heat-affected zone). Plastic reserve past first yield is not used in any rating. "
                 "TC has no head plate in this sense: its cap plate lies on the end of the post.",
         tables=dict(solid=[("fea_head_plate", "variant")], hand=[("limit_states_all", "variant")])),
    dict(id="cap", title="Cap plate under the nut (pier jacks)",
         page="findings.md",
         question="The nut sits on a plate that spans the pipe. Does the plate dish, and how much load until it yields and until it collapses?",
         how="Three solid models of the same plate: bonded and elastic (stress per kip), with the nut in contact on its seat so it can lift at the edge, "
             "and elastic-plastic to a limit load. Yield-line and punching-shear formulas are set beside them. The collapse load is reported only as margin "
             "over the first-yield rating.",
         assumes="Bilinear steel at code-minimum yield; nut seat flat; friction on the seat as stated on the case's page.",
         missing="Builds outside C1, C1A and S1 have the hand check of the nut seat only, or an elastic model (the as-published builds).",
         tables=dict(hand=[("limit_states_all", "variant")], solid=[("fea_cap_plate", "variant"), ("fea_cap_plate_contact", "variant"), ("fea_cap_collapse_seat", "variant")])),
    dict(id="recess", title="Recessed base plate (low-gap jacks X1 and X2)",
         page="low_clearance.md",
         question="The nut hangs through a hole in the base plate and the plate bears on a wood pad. Where does the plate first yield, and what is left before collapse?",
         how="Solid model of the plate on its pad with the load entering around the hole: elastic stress per kip with a keep-out at the nut's edge, corner "
             "lift, and an elastic-plastic run to a limit load at several meshes. A strip cantilever and the mean shear at the nut are the hand comparison.",
         assumes="Uniform pad pressure in the hand check; the pad as an elastic block in the solid model.",
         missing="The fillet welds around the recessed nut are not modeled. Soil under the pad is a presumptive code value.",
         tables=dict(solid=[("fea_recess_base", "variant"), ("fea_recess_base_collapse", "variant")], hand=[("low_clearance_capacity", "design")])),
    dict(id="wood", title="Steel bearing on wood",
         page="solid_cases.md",
         question="Most ratings end at wood crushing under a plate. Is the plate stiff enough to load its whole footprint, and how does wet lumber change it?",
         how="NDS bearing across the grain with the bearing-area factor, by hand, for every plate. Solid models with crushing wood for the generic cases: "
             "a jack seat on a crib crossing, a post on a plate and bare, crossed 4x4s, each dry and wet and at four meshes; and plates of three "
             "thicknesses on pine to find the footprint that is really loaded.",
         assumes="Southern Pine No.2 design values; wet-service factor for lumber above 19 % moisture; wood as bilinear in compression across the grain.",
         missing="Species or grades other than Southern Pine No.2; decayed or split lumber; creep of the wood under a long hold (covered only for tall posts).",
         tables=dict(hand=[("limit_states_all", "variant"), ("mcilhenny_tall", "design")], solid=[("fea_wood_bearing", None), ("fea_plate_on_pine", None)])),
    dict(id="threads", title="Threads: holding, and turning under load",
         page="findings.md",
         question="Will the thread strip, and under what load can the screw still be turned without galling?",
         how="Stripping by the shear area of the engaged threads against the nut's tensile strength. Turning by a flank pressure limit of 1,450 psi "
             "for steel on steel, which gives the 'turn under' load, and the power-screw formula for the wrench torque at several friction values.",
         assumes="Nut strength as marked on its page (some are assumed); the friction values listed with the torque table.",
         missing="No torque has been measured. Thread fit and plating are as bought. Wear over repeated lifts is not estimated.",
         tables=dict(hand=[("limit_states_all", "variant"), ("mcilhenny_tall", "design")])),
    dict(id="welds", title="Welds",
         page="methods.md",
         question="Do the fillet welds carry the load if the pipe end does not bear on the plate?",
         how="Fillet all around at its effective throat with E7018 strength and a safety factor of 2, counting no end bearing. Weld sizes and lengths are on "
             "each build's weld schedule.",
         assumes="A sound, full-size weld. Low-carbon rod and nuts where they are welded.",
         missing="Not in any solid model. No procedure qualification, no inspection criteria, no fatigue check.",
         tables=dict(hand=[("limit_states_all", "variant"), ("mcilhenny_tall", "design")])),
    dict(id="lean", title="Lean, racking and tipping when the jack stands free",
         page="findings.md",
         question="If nothing else holds the beam sideways, how much load can the jack carry at 1, 2, 3 and 5 degrees of lean, and when does it tip?",
         how="A two-dimensional stack model in the weak direction: pad, base plate on crushing no-tension seats, pipe, nut with its slop, screw and head, "
             "pushed sideways under load until the screw yields or the stack tips. It is checked against rigid-block rocking and a crushing-seat formula "
             "(within 2 %). For C1, C1A, S1 and their rocker versions a solid model with contact at every joint was pushed sideways as well, with crushing "
             "and with elastic wood.",
         assumes="Lean in the weak direction only; thread slop from the nominal fit; pad on firm ground.",
         missing="Out-of-plane and torsional behavior. The solid pushes tip farther than the hand formula for all ten cases, so the formula is kept as the rating; "
                 "one rocker push past the tip did not finish.",
         tables=dict(hand=[("mcilhenny_tall", "design")], model=[("allowable_vs_lean", "variant"), ("decision_table", "variant")], solid=[("fea_rocking", "variant")])),
    dict(id="slope", title="A beam whose underside is not level",
         page="head_options.md",
         question="A welded head must follow the beam's slope by bending the screw. At what slope does the screw first yield, and does a rocker head remove the problem?",
         how="Solid model of the whole jack under a 5-1/2 in beam that is rotated to 1.5 deg under load, with contact at the head, crushing wood and yielding steel. "
             "The beam turns about its mid-depth; turning about its underside and its top bracket the answer. Read: the screw's nominal bending stress, the slope at "
             "first yield and the slope at which the beam's edge starts to crush. The rocker builds were run greased and dry. X1 and X2 have their own parts in the model (the nut through the base plate, a wrench nut on the screw, "
             "the head plate loose on it with contact) and are run twice, with the base plate held and on its wood pad, and rated at the lower; J1 and J1-C have the channel head with its lugs under one 2x on edge, welded to the screw and, for the builds J1L and J1-CL, loose on a nut welded around the screw's top with contact. For the tall builds the slope is "
             "turned into an end eccentricity through the stiffness of the wood under the head and put through the column check; that stiffness is a bed of springs "
             "scaled by a solid model of the beam under a turning square face (case f19).",
         assumes="Beam depth 5-1/2 in (a 2x8 for the joist jacks); one slope direction, along the beam; rocker bar left dry.",
         missing="The wood over the short jacks' heads is a bed of separate columns, which a solid beam is stiffer than in turning; the effect on their slope limits has not been run. The tall builds' bed check is linear with the beam's top held. One friction value at the loose head and at the pad. The button on X1's nut is a variant tried in single runs, with no drawing or build steps. The stiffer-bed runs bracket the wood (2 and 4 times the springs); a solid beam in the slope model itself has not been run, and the rocker builds have no stiffer-bed runs. The loose-head joist builds J1L and J1-CL: one mesh; J1L at its full rating only at seat friction 0.74 (the 0.3 run stopped at the first tilt step); the head plate's own stress on the nut not read, the free-standing figures a hand estimate with the head as a hinge and no solid push, and the screw-turning check a friction estimate. The joist builds are run under a 2x8 only. "
                 "One mesh for the low-gap and joist rows. S1 at the higher load was run to 0.5 deg only.",
         tables=dict(solid=[("fea_slope", "variant"), ("fea_tall_head_bed", None)], hand=[("tall_slope", "build")])),
    dict(id="buckling", title="Buckling of the whole jack and of tall posts",
         page="tall_lifts.md",
         question="Does the jack buckle as a whole before a part yields, and what can a 6 to 14 ft post carry?",
         how="Elastic buckling of the whole short jack as solids against an independent beam eigen-solver (the solids are a little lower: they have plate and pipe-wall "
             "flexibility). Tall pipe posts by the steel column check and timber posts by the NDS column formula with an initial bow, an end eccentricity of "
             "depth/6 and creep; a nonlinear beam model gives the sideways bow. The NDS formula is compared with a shore maker's published table.",
         assumes="Bow of length/500 and length/240; both ends held sideways for every tall rating; creep factor 2.0 wet, 1.5 seasoned.",
         missing="Knots, splits, spliced posts. Measured bow.",
         tables=dict(solid=[("fea_whole_jack_buckling", "variant"), ("fea_ts_buckling", "variant")], model=[("cost_tall", "design")], hand=[("limit_states_all", "variant"), ("cost_tall", "design")])),
    dict(id="pin", title="Pin through telescoping pipes (TS)",
         page="solid_cases.md",
         question="The load passes through one pin in four pipe walls. What limits it: pin shear, or the holes?",
         how="Pin in double shear by hand; solid model of pin and both pipes with contact, elastic-plastic to a limit load at four meshes, reading the drop per kip.",
         assumes="5/8 in pin of the stated grade; holes drilled to size.",
         missing="Worn or oversize holes; a pin resting on a cut rim.",
         tables=dict(solid=[("fea_ts_pin", "variant")], hand=[("limit_states_all", "variant")])),
    dict(id="geometry", title="Geometry and mass",
         page="cad_crosscheck.md",
         question="Is the part that was analyzed the part on the drawing?",
         how="Each build is one parametric definition from which the drawings, cut list, STEP files and analysis dimensions are all made. Part volumes from the definition are compared "
             "with the CadQuery solids, and the parts were rebuilt as native SolidWorks parts from the same definition.",
         assumes="-", missing="No as-built measurement of a welded jack.",
         tables=dict(cad=[("cad_crosscheck", "design")])),
    dict(id="sudden", title="Load that arrives suddenly",
         page="step_load.md",
         question="A jack is already holding its share. How much does it see for a moment when more load comes on quickly: over a rise time, when a neighboring support is lost in an instant, "
                  "or when the beam drops onto it? What does each build have in hand?",
         how="The jack as a spring by hand (steel E A / L; wood across the grain, the beam's bed with the solid-model ratio of case f19). Closed forms for one mass on a spring (instant load, ramp, drop) "
             "beside Newmark time histories of the same, which agree. For a lost support: a time history of a five-span beam of line elements with its own mass on one-way springs, over two beam lines, "
             "two pier spacings, three positions, three beam stiffnesses, three support stiffnesses and three dampings; the peak load on the neighboring jack is set against each build's first-yield rating.",
         assumes="Everything elastic. The house is a line load on a beam; a wall on the beam is a stiffness range of 10 to 100 times the bare beam. Damping 2 % of critical for the figures used. "
                 "The ground under the pad is a range of support stiffness, not a measured value.",
         missing="Any drop or shock test. Measured damping. Floors and walls sharing a lost support between beam lines. The sideways push that goes with a support being knocked out. "
                 "Joists: their neighbors share through the floor boards, which the beam model does not describe.",
         tables=dict(hand=[("step_stiffness", "build")], model=[("step_ratings", "build"), ("step_lost_support", None)])),
    dict(id="ground", title="The ground under each pad, crib, carriage, shore and raker",
         page="soil.md",
         question="On which soils does the ground under a tool give out before the tool, and which pad or base brings each McIlhenny load within what the ground allows?",
         how="Hand checks of pressure on five soils: the code's presumptive values for sand and for clay (North America), and three Houston cases from the TxDOT borings "
             "near the house and the University of Houston (undrained strength x 5.14 / 3, the weakest band of the top 6 ft: typical, worst, bayou edge). Each pad's bearing "
             "area by how far its boards spread load along their grain; an off-center load (the toe-jack carriage) over the area less twice its offset. The usable load is "
             "the lower of the tool's rating and the ground's.",
         assumes="Uniform pressure on the effective area; short-term (undrained) strength with a factor of safety of 3; borings 1 to 3 mi from the house stand for its lot.",
         missing="No test at the house (a pocket penetrometer or a boring would replace the Houston rows). Case f22 (each pad on clay to failure) has run every pad on every clay at 0.5 in or finer: the model holds 1.29 to 1.31 times the kit figure for pad A "
                 "and 1.07 to 1.11 for pads B and C on every soil, so the kit figures stand. The clay's stiffness (300 x strength, the stiff end of the source's 100 to 300) sets settlement only; runs at 150 and 600 bracket it. The neighbor-pier springs are elastic and short-term. "
                 "Seasonal heave and shrinkage are set out but not part of any rating. "
                 "Pads left under a load for weeks (creep, consolidation) are not covered.",
         tables=dict(hand=[("soil_ground_limits", None), ("soil_toe_carriage", None), ("soil_rakers", None)])),
]

TOOLS = [
    dict(id="cribs", title="Cribs and the seat under a jack", page="tools/cribs.md",
         done="Hand: the share of the load on the hardest crossing, bearing across the grain at each crossing, the side force that tips the crib, height limit of "
              "three times the usable width. Solid: cribs of 4 to 12 layers with contact at every crossing and crushing wood, loaded through the seat; the hardest "
              "crossing is below the hand share in every case, on up to three meshes. Sideways pushes of the short cribs through several inches of seat travel, "
              "read at the knee of the push curve: the taller cribs start to rock below the hand tipping figure. The knee does not move with springs ten times softer; "
              "pushed across the base pieces it is the same or a little lower, and the lower is used. "
              "A second model of the push (every piece a rigid body in the plane of the push, every crossing a strip that only pushes, elastic or crushing at the mean crushing stress of wet lumber): "
              "six cribs run through the unloading of the windward crossings to their peak, under the solid pushes' load and under each build's allowed load; a hand figure for tipping on crushed strips beside it. "
              "The side force in the build table is the lower of the solid reading and this model's peak under the allowed load. "
              "Solid pushes under the allowed load with wood that crushes at the same stress: the 4-layer short crib's knee is within 2 % of the rigid-piece peak; the 8-layer short crib's push stopped at 0.34 in, above it.",
         missing="The solid push model has elastic wood and a soft spring on each loose piece, and it was pushed under 6,080 lb only, so nothing past its knee is counted. The long cribs' solid pushes "
                 "stop early where the windward crossings unload (0.96 to 1.14 of the hand figure for that), when the stack goes from four crossings to two at once; each long crib is rated on that stop as its tipping onset. "
                 "The rigid-piece model runs past that point and gains only a few per cent before the load's lean takes the side force down, so the onset is close to the most a long crib holds. "
                 "That model is a plane model of rigid pieces: its strips' stiffness, their slope after crushing and the friction are assumed values, the pieces do not bend, a push along a diagonal is not covered, "
                 "and it has not been run with stiffer or softer strips. The long cribs have no solid push with crushing wood (the 8-layer one would not take its first push increment). Rough-sawn or mixed lumber. No test."),
    dict(id="toe_carriage", title="Toe-jack carriage for a bottle jack", page="tools/toe_carriage.md",
         done="Two builds sized by a search over stock sizes for two bought bottle jacks. Hand: toe plate, apron, arms, mast, the mast's and the arms' welds, wood bearing under the toe and under the base plate, "
              "base plate bending, the jack's force with a greased and a dry mast, and whether a dry sleeve locks. Solid: two linear models of each build on three meshes (the carriage held where the sleeve bears on "
              "the mast; the mast on its base plate on a wood pad), compared with the hand stresses; the rating is the lower of the two, the pad read as a mean over a 1 in square. Other base bars tried and listed. Truer cases run and rated on: the sleeve bearing on the mast through contact, the pad free to part from the base plate, "
              "the mast's fillet weld as a ring with an unfused root, the toe-to-apron joint as its partial-penetration groove weld read by the inch of its length (three meshes, settled within 1 %), "
              "and the mast at its own size leaning in the sleeve as its play leaves it (two meshes). A beam on the lip's tip or edge run and printed as de-rated figures, with fused joints and with the groove weld. "
              "The carriage pushed sideways by 0.3 of its load against a stop where a guide stands, the sleeve free to turn on the mast: the stop's reaction is within 0.3 % of statics on three meshes. "
              "The wing's root weld read by the inch from the root's reactions (case f23; fixed 1 in bands on up to four meshes, a moving 1 in window on one). Trial front bars, arms, sleeve lengths and collars run in the carriage model on two meshes. Hand check of tipping and sliding. Three ways to stop the swing about the round mast sized by hand (guides beside the apron, a key behind the mast, a square mast). "
              "Fabrication sheets (arrangement, cut list, build steps) and a STEP assembly of each build as built, made from the same definition; the model's steel weight agrees with the cut list.",
         missing="TJ4's doubler is modeled fused and with its perimeter weld alone on three meshes; its fillets are a hand check. TJ12's doubler (3/4 in) is modeled fused on three meshes and edge-welded on two; "
                 "The toe-to-apron groove weld limits TJ12: read by the inch the hardest inch is 1.16 times the hand figure (the hand check spreads the joint's force and moment evenly along its 6 in), 17 % under its target. "
                 "The model's unfused root (1/8 in each side of the apron's mid-plane) is an assumed value for a 70 A arc. "
                 "The guides are 3 x 3 x 3/8 in angles on 9 in wings since 2026-12-26, each with the leg that stands out flush with the apron's front face. The wing's root weld reads 0.94 to 0.96 (TJ12, four meshes) and 0.89 to 0.90 (TJ4, three meshes) of its allowable on its hardest inch with the push at the heel, and 0.88 and 0.82 with the push at the leg's middle (one mesh); the angle reads 0.66 to 0.74 of first yield. Not done for the new guides: the 1/4 in fillet around the wider foot is a hand figure only; the guide's long leg now runs beside the arms with the same 1/16 in clearance as beside the apron, and no check has been made of the arms' edges against it; no SolidWorks copy (two hand-off studies are written). The first design (2 x 2 x 3/8 in angles on 5 in wings) stays in the wing-root table: 1.23 (TJ4) and 1.31 (TJ12), and 1.00 to 1.16 with wings of 7 to 11 in. "
                 "The real play roughly doubles the readings on the mast's inside wall and the collars against the tight-fit model, and the mast-wall reading is still rising about 6 % a mesh level at 0.15 in (collars settled); it is rated on as it stands and now limits both builds. "
                 "Trials not adopted (the page's trial-builds table): a 1 x 6 in or 3/4 x 8 in front bar puts the groove weld over its target on both builds; 1/2 in arms take the arms off the bottom of TJ12's list and change nothing on TJ4; a longer sleeve (12 or 14 in on TJ12, 10 in on TJ4) lowers the mast-wall reading under the real play by about a tenth; longer or thicker collars do not. Most trial rows are on two or three meshes. With the side push the apron's highest node (beside the line the stop is modeled as) does not settle with the mesh; the apron is read on its section above the stop, which reads the same on every mesh. TJ4's mast-wall reading with only the pipes refined scatters about 6 % over five sizes with no trend. TJ4's rating is held at its published value while that reading is looked at: on the trial build with a 1 x 6 in bar the mast wall's highest node rose 6,287 / 6,853 / 7,469 psi per 1,000 lb at 0.3 / 0.2 / 0.15 in, and where a moving 1/2 in mean was written beside it (beam on the edge) the node rose 7 % while the mean fell 4 %; rereads of the kept results with that mean are not back. "
                 "The guides: a solid model of one guide (case f23) on meshes down to 0.03 in reads the 2 x 2 x 3/8 angle the builds use at 0.78 to 0.87 of first yield at the "
                 "sizing force, pushed at the leg's middle or its heel, 1.6 to 1.8 times the hand figure; the 2 x 2 x 1/4 angle first chosen read 1.3 to 1.4 and was dropped. The same guides, and each build's carriage held at the sleeve's end bands and the seat (all fixed, a stiffer support than the rated model), were modeled in a second program (`solidworks/`): the carriage's toe-end movement and the toe and apron stresses agree within 1 %. The carriages were then run there with the supports they are rated on (bands held sideways only, the seat vertically only): movement and both stresses within 0.3 % of this repo's model. "
                 "Linear models, welds as full-strength joints. The arms' reading where they meet the sleeve is above the hand figure and on TJ12 has not settled with the mesh (it does not govern). "
                 "The arms' welds to the sleeve are a fused strip, not beads; their solid reading (the arms' moment at their root over the four fillets' line group, case f20, meshes 0.2 and 0.15 in) is within 5 % of the hand figure and reaches the weld's allowable well above each build's rating. Tipping and sliding are hand checks. In the side-push model the stop is an ideal line and the sleeve turns without friction; the apron's reading beside the stop's end rises with the mesh (the line's end), while the apron above the stop and the sleeve stay far from yield. Nothing but friction and the guides stops the swing: of the three stops sized by hand, the guides are in both builds on wings butt-welded to the base plate (chosen over a wider plate and over edge welds, compared on the page); the other two are not built.   Not checked: side load on the jack's ram, the groove weld and the real play together in one model, the real play with the beam on the tip or edge, "
                 "the jacks' real dimensions (ram position and stroke are assumed). A version with no welds was screened by hand only and is not a build. Not built, no test."),
    dict(id="needles", title="Needle beams under a wall", page="tools/needles.md",
         done="Hand: a timber needle as a simple beam on two jacks with the wall between them: bending, shear, bearing across the grain under the wall's rim and on the jack's head, sag, "
              "and the outside jack's share, for six needles and two jack positions; the spacing along the gable and the eave wall of the worked house. Formulas checked against a numerical integration. "
              "Cut list, build and use steps, a drawing.",
         missing="Bending strengths of all but the 4x4 are recalled values. The wall bridging between needles, the rim's nails, the jacks standing free under a needle that can move, and the soil in a wet trench "
                 "are not checked. 2x8, 2x10 and 2x12 prices not read. No steel needle. No solid model. Not built, no test."),
    dict(id="ledger_posts", title="A ledger on leaning posts", page="tools/ledger_posts.md",
         done="Hand: a 4x4 post from a sole to a ledger at six leans: the load along it, the post as a wet-wood column, its seat under the ledger, the push on the wall and at the foot, "
              "the friction or cleat nails that push needs, and the bending it puts in the studs. The ledger's nails are the fasteners page's. Cut list, build and use steps, a drawing.",
         missing="The wall above the ledger, the ceiling and floor that take the inward push, and the soil under the soles are not checked here. "
                 "2x10 price not read. No solid model. Not built, no test.",
         ),
    dict(id="temp_wall", title="A temporary stud wall", page="tools/temp_wall.md",
         done="Hand: 2x4 studs of a temporary wall as columns each way with none, one and two rows of blocking, at two heights and two spacings, against the roof and ceiling line of the worked house "
              "with and without roof live load; the top plate under a joist between studs; the floor joists under the wall at four distances from the beam. Cut list, build and use steps, a drawing.",
         missing="The bending values of joists are recalled values. Sideways strength is by rule (braces, the ceiling), not calculated. The roof's load path is assumed to come "
                 "down at the wall plate. Longer lumber not priced. Not built, no test.",
         ),
    dict(id="lift_plan", title="Lift-sequence planner", page="tools/lift_plan.md",
         done="A planner that turns a level survey of one beam line into passes of jack turns grouped in sessions: each pass moves a jack at most 1/4 in, no jack gets ahead of a "
              "neighbor by more than a set angular distortion in a session, and each pass is solved as a continuous beam on the jacks with the moves imposed (jack loads against the "
              "leading-jack load, beam bending against its allowable or 1.10 of its stress before the lift). Checks: loads sum to the line load, a uniform lift changes nothing, "
              "one raised end matches the three-moment closed form. An example survey is worked on the page.",
         missing="One beam line only: joists and neighboring lines are not modeled. Relaxation of the beam between "
                 "sessions is assumed, not measured; the page prints the stress without it. The jacks' pads are taken as unyielding. Not used on a house yet.",
         ),
    dict(id="piers", title="Permanent piers: block, pad, cap and shims", page="tools/piers.md",
         done="Hand: a dry-stacked 8 x 8 x 16 block pier against the limits of the federal installation standard for manufactured homes (single stack under 36 in, double to 67 in); "
              "a square plain-concrete pad sized for each soil case and thick enough in bending under the block; the fill pieces and the pair of shims for eight heights. "
              "What changes when a screw jack is left in place. Cut list, build and use steps, a drawing.",
         missing="The block limits are a rule written for manufactured homes, not a design for this house. "
                 "No sideways load, no check of old piers left in place, no price for concrete mix, plates or shims; block prices are not from a Houston store. No solid model. Not built, no test.",
         ),
    dict(id="repairs", title="Joist and beam repairs", page="tools/repairs.md",
         done="Hand: how far each joist size spans alone under the floor load (bending, shear, live-load sag), which is the table for a full-length sister; a nailed scab over a mid-span crack as an elastic "
              "nail group, on one face and on both, with the shortest scab and its nail count for six joists; bearing of a beam joint on a single- and a double-stack pier; shear of a joist notched at its end. "
              "The nail-group formula checked against the fasteners module. Cut list, build and use steps, a drawing.",
         missing="Bending values of sizes over 2x4 and the deflection limit are recalled values. Uniform load only. "
                 "Splitting of old wood by the nail rows, creep of a nailed joint, and the strength left in the old joist are not checked. No bolted or steel-plate repair. Lumber not priced. No solid model. Not built, no test.",
         ),
    dict(id="ties", title="Ties: a chain from the beam to pickets in the ground", page="tools/ties.md",
         done="Hand: a chain tie from a beam to a picket holdfast, tightened by a ratchet binder: what the chain, the binder and three holdfast arrangements allow (the rigging manuals' figures for loam, halved), "
              "the sideways hold and the downward load by the tie's angle, and the number of ties for the wind's push at six gust speeds, beside the raker count. Cut list, build and use steps, a drawing.",
         missing="The holdfast figures are field-manual rules for loam, not tests in Houston clay; no figure for soft or wet clay. The beam between the tie and its supports, the choke on an old beam and racking of the "
                 "house above are not checked. No cable puller, deadman or screw anchor. Prices not read. Not built, no test.",
         ),
    dict(id="wind", title="Wind on a house standing on jacks and cribs", page="tools/wind.md",
         done="Hand: the wind's push on the worked house at gust speeds of 30 to 90 mph by the velocity-pressure method, in a town and on open ground, with roof uplift taken off the weight; "
              "the gust at which each support lets go (friction of 0.2 to 0.5, a free-standing jack or a crib rocking about its base) and a working gust 1.5 below it; the speed at which the windward line lifts; "
              "the number of rakers for the push on each soil case; use steps tied to the forecast gust.",
         missing="The roof pitch and the house's weights are assumptions. A static push only: buffeting of a house that can rock "
                 "and wind under the raised floor are not modeled. Friction values are handbook ranges. No cable, come-along or pipe-strut bracing. No earthquake. Not tested.",
         ),
    dict(id="rakers", title="Raker shores against a wall", page="tools/rakers.md",
         done="Hand: the three forces at the insertion point, and what each part of a solid-sole 4x4 raker takes with ordinary nail values in wet wood: the raker as a column, the top and bottom cleats' nails, "
              "the wall plate's nails to its stud, bearing of the raker's end; three heights, 45 and 60 degrees, against the published rating. Statics checked by a direct solution. Cut list, build and use steps, a drawing.",
         missing="The push a leaning wall puts on a raker is not worked out. Stakes in the ground, the studs and sheathing behind the wall plate, the siding as a gap under the plate's nails and the raker kicking out sideways "
                 "are not checked. The bottom cleat's nail count and the soil friction are recalled values; the 10 ft 2x6 price is an estimate. No frame model, no solid model. Not built, no test."),
    dict(id="shores", title="Timber shores, single and lapped", page="tools/shores.md",
         done="Single post by the NDS column formula, compared with a maker's table. Lapped and clamped post as a frame model with the load stepping sideways at "
              "the lap and the clamps as slipping links; solid model of the lap with contact for the cases in the table below, each on two or three meshes (the ratios do not move with the mesh). "
              "Shop-built joints that put the posts in line (a welded saddle with three or four bolts, wood scabs): bolts, seat plate and welds by hand, the column with the bolt holes' slack "
              "as a kink at the joint by a second-order frame model; the wood and steel around the bolt rows (distances, net sections, scabs between the groups, hole bearing) by hand; cut lists, build and use steps, a drawing.",
         missing="Clamp slip force is the maker's figure, not measured. No Houston counter stocks the clamps. No test. Shop-built joints: the saddle's solid check (case f21) is on two meshes (0.3 and 0.2 in, readings within 6 %) for each saddle, one tight-hole run each and one run of the two-bolt saddle with holes 1/8 in over the bolt (nothing moves more than 8 %); with holes 1/8 in over the bolt, the four-bolt saddle on 0.25 and 0.2 in (within 0.5 %), the two-bolt saddle on 0.3 and 0.2 in and the scabs on 0.3 and 0.25 in (within 1.5 %): 1/8 in holes cost a joint 11 to 15 % of its stiffness and raise the wood's peak at the bolt by about 40 %, all under the limits; a 0.3 in run of the four-bolt saddle with 1/8 in holes gave a wrong answer on a repaired mesh and is removed; the 0.15 in mesh (1.5 million equations) crashed the solver for lack of memory three times on a 64 GB machine and is not needed for a joint that reads under half of first yield; the scabs' solid check is on three meshes, one tight-hole run and one with 1/8 in holes; splitting of the scabs along the bolt row and creep "
                 "of the bolted wood not checked (row tear-out does not apply: every bolt bears away from its piece's end; the distances, net sections and the scabs as short columns are checked by hand); nut and washer prices not read. Fabrication sheets of both saddles (strap with every hole height, section, cut list, steps); the drilled straps are the template for the post; none for the scabs."),
    dict(id="fasteners", title="Nails and lags", page="tools/fasteners.md",
         done="Hand only: NDS lateral and withdrawal values for one nail and one lag, a cleat as a nail group, a nailed ledger lifted by posts, a lag group at a brace end.",
         missing="No model and no test. Old, dense or split framing lumber is not covered."),
    dict(id="sliding", title="What holds by friction", page="tools/sliding.md",
         done="Hand only: a pair of folding wedges under load, the foot of a leaning post, a beam pushed sideways on its pier, each over a range of friction values.",
         missing="Friction values are assumed ranges with no source read and no measurement."),
]

NOT_DONE = [
    ("Load test", "No jack, crib, shore or fastener group on these pages has been loaded."),
    ("Weld quality", "Every weld is assumed sound and full size. No procedure, inspection or bend test is specified."),
    ("Repeated use", "No fatigue, thread wear or corrosion allowance. The jacks are treated as temporary tools used a few times."),
    ("Long holds", "Creep of wood is in the tall-post check only. A short jack left in place for months is not assessed; the IRC minimum for a permanent steel column is 3 in pipe."),
    ("The house itself", "The beam's own bending and shear at the lift point, the old piers, and the framing above are outside the scope."),
    ("Ground", "Soil bearing is the presumptive 1,500 psf of the IRC table for clay; no soil was measured at the house. Public TxDOT borings 1 to 3 mi away put the worst-case allowable for a pad below that value ([geotech.md](geotech.md)); the pads have not been resized for it."),
    ("Direction", "Lean, slope and racking are analyzed in each jack's weak direction only; twist and combined directions are not."),
    ("Dynamics", "No impact, dropped load, wind on a lifted frame or seismic case."),
]

# Considerations that do not apply to a build (shown as n/a, not as a gap).
def _d(b):
    from osj import designs
    return designs.BY_KEY[b]


NOT_APPLICABLE = {"head": lambda b: b == "TC",        # its cap plate lies flat on the end of the post, backed over its whole area
                  "recess": lambda b: not _d(b).recess, "pin": lambda b: not _d(b).tele, "cap": lambda b: bool(_d(b).recess) or b in ("TC", "TS")}

# How the designs got here: one entry when an analysis result changes a design, a rating or a model, or shows an earlier result was wrong.
# Newest first. `was` and `now` are what a reader would have seen on the pages before and after.
HISTORY = [
    dict(date="2026-12-26", item="toe-jack carriages TJ12 and TJ4: swing guides and their wings", kind="design",
         was="Two 2 x 2 x 3/8 in angles, each centered on the apron's thickness on a 5 in long, 2-1/2 in wide wing. The wing's root weld read 1.23 (TJ4) and 1.31 (TJ12) of its allowable on its hardest inch at the sizing force, and 1.00 to 1.16 with wings of 7 to 11 in.",
         now="Two 3 x 3 x 3/8 in angles on wings 9 in long and 3-1/2 in wide, each wing centered on its guide; the guide's leg that stands out is flush with the apron's front face and the other leg runs back along the apron's side. Root weld 0.94 to 0.96 (TJ12) and 0.89 to 0.90 (TJ4) on the hardest inch; the angle at 0.66 to 0.74 of first yield. The carriages weigh about 10 lb more. Ratings unchanged.",
         why="Tico's decision of 2026-12-26 on the batch 47 results. A longer wing alone stopped helping near 9 in because the push enters the root over the guide's width; the wider angle spreads it. Placing the guide behind the apron's front face keeps it out of the beam's way and is the push \"at the heel\" that the runs model.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-26", item="toe-jack carriages: root weld of the wing under a wider guide angle (trial)", kind="result confirmed",
         was="A 9 in wing under a 3 x 3 x 3/8 in guide angle under the weld's allowable on one coarse mesh (0.95 TJ12, 0.89 TJ4), the angle itself unchecked.",
         now="The same on four meshes for TJ12 (0.946, 0.952, 0.959, 0.944 from 0.06 to 0.036 in) and three for TJ4 (0.889, 0.895, 0.895): it no longer rises with the mesh. A 7 in wing does not hold on TJ12 (1.06) and is at 0.99 on TJ4. The 3 x 3 angle reads 0.66 to 0.74 of first yield at the sizing force.",
         why="Finer runs of case f23 with its root option and of the guide alone. Still a trial: the angle's fit beside the apron and the change to the cut list are not done.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-26", item="toe-jack carriage trial builds with the side push: which reading of the apron and arms", kind="model error",
         was="The apron's and the arms' highest node read as their stress with the side push; the apron's moved 4,965 / 6,411 / 5,019 psi per 1,000 lb over three meshes (TJ12 trial build) and was listed as the lowest part.",
         now="The apron is read on its section above the stop (2,338 on every mesh from 0.35 to 0.15 in); its highest node sits beside the line the stop is modeled as. A moving mean over a 1 in ball is written beside each zone's highest node as a check: apron 1,968 / 1,928 / 1,856, arms 2,439 / 2,362 / 2,289 at 0.3 / 0.2 / 0.15 in; on TJ4 with a 1 x 6 in bar both settle within 1 % at 0.12 in.",
         why="A support modeled as a line gives a stress that grows without limit at the nodes beside it; the scatter with the mesh was the sign. The trial-builds table now names the groove weld as the lowest part with the side push.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-25", item="toe-jack carriages: root weld of the wing under a guide", kind="result corrected",
         was="Over its allowable by 5 % (TJ4) and 13 % (TJ12) on the hardest inch; a 7 in wing under the allowable with the push at the guide's middle, and a 9 in wing at 0.95 with the push at the heel (TJ12).",
         now="Read with a 1 in window moved along the root in 0.1 in steps (0.06 in mesh): 1.23 (TJ4) and 1.31 (TJ12) as built with the push at the heel; wings of 7 to 11 in read 1.00 to 1.09 (TJ4) and 1.07 to 1.16 (TJ12). No length run brings TJ12 under the allowable.",
         why="The reading cut the root into fixed 1 in bands. A peak on a band's edge is split over two bands, which happens for wings an odd number of inches long: at one mesh the 9, 10 and 11 in wings read 0.97, 1.05 and 0.95. The fixed-band figures stay in the table beside the moving inch.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-25", item="toe-jack carriages TJ12 and TJ4: trial builds", kind="design",
         was="Trials listed in prose: a thicker front bar for TJ12's groove weld, a longer sleeve for the mast wall.",
         now="A trial-builds table on the page, one row per changed front bar, arms, sleeve or collars and one column per load case (straight lift, side push, beam on the tip or edge, the sleeve's real play), each with its lowest part. Nothing adopted; ratings unchanged (TJ12 4,960 lb, TJ4 5,270 lb).",
         why="Runs at 0.3 and 0.2 in: 1/2 in arms stop being TJ12's lowest part and do nothing for TJ4, whose groove weld is; a 1 x 6 in bar lifts that weld on both; a longer sleeve lowers the mast wall's stress under the real play; longer or thicker collars do not.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-23", item="toe-jack carriages TJ12 and TJ4: rating", kind="rating",
         was="TJ12 5,050 lb (groove weld read by the inch), TJ4 5,610 lb (mast wall with the real play, 0.2 in mesh).",
         now="TJ12 4,960 lb and TJ4 5,270 lb, both on the mast's inside wall with the mast leaning in the sleeve, 0.15 in mesh. The reading is still rising about 6 % a mesh level.",
         why="The 0.15 in level of the real-play model ran. It is the lowest reading over the cases rated on; the groove weld (5,050 and 5,760 lb) is settled.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-23", item="long crib, 8 layers: side force", kind="rating",
         was="0.19 of the load, from the solid push under 6,080 lb (where it stopped as the windward crossings unloaded).",
         now="0.18 of the load: the same push under the allowed load (14,528 lb, elastic wood) stopped at 0.34 in with 0.178.",
         why="The lowest of the solid pushes is used; the rigid-piece model reads 0.20 for this crib.",
         page="tools/cribs.md"),
    dict(date="2026-12-23", item="short cribs: side force under the allowed load", kind="result confirmed",
         was="The short cribs' side force (0.29 and 0.13 of the load) rested on the rigid-piece model and a hand figure.",
         now="A solid push of the 4-layer short crib under 15,000 lb with wood crushing at 632 psi has its knee at 0.286 (rigid pieces 0.291); with elastic wood it peaks at 0.374. The 8-layer crib's crushing push stopped at 0.34 in with 0.138 (rigid pieces 0.128).",
         why="A check of the second model by the solid model with the same crushing stress and load.",
         page="tools/cribs.md"),
    dict(date="2026-12-21", item="toe-jack carriages TJ12 and TJ4: rating", kind="rating",
         was="TJ12 5,840 lb, limited by the hand check of its toe-to-apron groove weld; TJ4 5,680 lb, limited by wood bearing under the toe. The sleeve was modeled as a tight fit on the mast.",
         now="TJ12 5,050 lb: the groove weld modeled as built and read by the inch (hardest inch 4,162 psi per 1,000 lb at 0.15 in, hand 3,597). TJ4 5,610 lb: the mast's inside wall with the mast leaning in the sleeve by its real play (0.2 in mesh, still rising with the mesh). With the beam on the toe's tip or edge the groove weld gives 3,440 and 4,210 lb (TJ12), 4,140 and 4,630 lb (TJ4).",
         why="The hand check spreads a joint's force and moment evenly along it; the solid joint carries 7 % more than its mean on its middle inches, and the cover fillet moves the middle of the beam's bearing 0.1 in out on the lip. The tight-fit sleeve model spread the bearing over a band that the real play turns into two lines.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-21", item="swing guides: wing root weld", kind="result corrected",
         was="The wings' root weld was a hand check at 0.73 and 0.78 of its allowable at the sizing force, the root's force and moment spread evenly along the 5 in wing.",
         now="Read by the inch from the root's reactions (case f23, 0.06 and 0.05 in meshes) the hardest inch is 1.43 to 1.45 times that: 1.05 (TJ4) and 1.13 (TJ12) of the weld's allowable.",
         why="The guide is 2 in wide and stands toward one end of the wing, so the root is loaded mostly under it. The wing is unchanged until a longer or thicker one has been run.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-21", item="toe-jack carriages: supports as rated, second program", kind="result confirmed",
         was="A second program had run the carriages only with their bands and seat fully fixed, a stiffer support than the rated model.",
         now="With the bands held sideways only and the seat vertically only, the toe-end movement and the toe and apron stresses agree within 0.3 % (TJ4 0.3484 against 0.3481 mm). Freeing the supports moves the toe 4.2 % more in both programs.",
         why="The second program's runner gained supports that hold some directions only.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-21", item="short cribs (4 and 8 layers): side force", kind="rating",
         was="The short cribs' side force was the hand tipping figure times the knee of the solid pushes, which were run under 6,080 lb with elastic wood: 0.35 of the load for 4 layers, 0.14 for 8.",
         now="The side force is the lower of that and the peak of a second model (rigid pieces on strips that crush) under the load the build table allows: 0.29 of the load for 4 layers, 0.13 for 8. The long cribs keep their figures (0.19 and 0.13; the second model reads 0.20 and 0.14).",
         why="Under its allowed load a short crib's leeward crossings are near their crushing stress as soon as the windward ones unload, so the load's line cannot move out to their edge as the elastic solid model let it. A hand figure for tipping on crushed strips gives 0.31 for the 4-layer crib under its allowed load.",
         page="tools/cribs.md"),
    dict(date="2026-12-21", item="long cribs (8, 10 and 12 layers): past the tipping onset", kind="result confirmed",
         was="A long crib was rated on the side force where its solid push stopped (the windward crossings unloading), called a lower bound; what it holds past that point was not known.",
         now="A second model that runs through the unloading peaks 4 to 6 % above its own unloading point under 6,080 lb and not at all under the allowed load. Its unloading point is within 3 % of where the solid pushes of the 10- and 12-layer cribs stopped.",
         why="A model with a few dozen unknowns can follow the stack from four crossings to two, which the static solid solve could not. The onset is close to the most a long crib holds sideways.",
         page="tools/cribs.md"),
    dict(date="2026-12-17", item="toe-jack carriage (TJ4 and TJ12), second program", kind="result confirmed",
         was="The carriage's solid readings came from one program; the guides alone had been modeled in a second.",
         now="Both carriages, built from the same definition in a second program with the end bands and the seat fixed, read the toe-end movement, the toe underside and the apron front within 1 % of the same fixed model here (TJ4 0.334 mm, 12.8 and 22.2 MPa per 1,000 lbf; TJ12 0.468 mm, 15.7 and 26.6 MPa).",
         why="A check of the carriage model and its readings by an independent mesher and solver. The rated model's supports (sideways at the bands, vertical at the seat) are not yet available there.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-17", item="long cribs (8 and 12 layers): side force", kind="rating",
         was="The long cribs' side force was the hand figure times the knee of a push that ran through (8 layers: 0.98, 0.249 of the load) or, for a crib whose pushes all stopped early, the knee of another push (12 layers: 0.795).",
         now="A push that stops where the windward crossings unload is read as the crib's tipping onset, a lower bound, and each crib is rated on the lowest knee or onset among its pushes: 8 layers 0.19 of the load (ratio 0.75), 12 layers 0.13 (ratio 0.74).",
         why="Every long-crib push that stalled stopped at the windward crossings unloading, whatever the solver setting; the side force there is a defined, conservative limit. Past it the crib can carry more, which is not counted.",
         page="tools/cribs.md"),
    dict(date="2026-12-17", item="toe-jack carriage (TJ12)", kind="design",
         was="Open: a toe and apron rolled from one angle (a 1/2 in corner) was under study to lift TJ12 past the groove weld's 5,840 lb.",
         now="TJ12 keeps the flat toe plate and its double-bevel groove weld at 5,840 lb. The rolled-angle trial stays in the table: 7,150 lb at the corner with the beam seated, 5,370 lb on the toe's tip.",
         why="No stock angle or press-brake bend gives the trial's corner and apron length without a splice that carries the same moment; the toe must grow to keep bearing; it falls short with the beam on the tip; and TJ4 covers the worked house.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-17", item="toe-jack carriage (swing guides)", kind="design",
         was="Both builds listed two pieces of 2 x 2 x 1/4 angle as swing guides; the page called the solid reading a screening value (1.3 to 1.6 of first yield at the sizing force).",
         now="Both builds use 2 x 2 x 3/8 angle. Solid readings settled on meshes down to 0.03 in: the 3/8 in angle 0.78 to 0.87 of first yield at the sizing force, the 1/4 in angle 1.30 to 1.39.",
         why="The 1/4 in angle would bend before it stopped the side push it is sized for. A second program read both angles within 5 % of the same faces.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-17", item="shore saddle, four bolts, holes 1/8 in over", kind="result corrected",
         was="The solid table held a 0.3 in row of the four-bolt saddle with 1/8 in holes marked finished, with a negative slip and a stiffness of 6.5e12 lb/in, and three unfinished rows from failed setups.",
         now="Those four rows are removed. The four-bolt saddle with 1/8 in holes reads 658,000 and 655,000 lb/in at 0.25 and 0.2 in.",
         why="The 0.3 in mesh had one inverted element and was rebuilt with straight-edged quadratic nodes, which facets the bolt holes the joint's contact runs on. Such meshes are now refused for contact models.",
         page="tools/shores.md"),
    dict(date="2026-12-17", item="pads on clay (case f22)", kind="result confirmed",
         was="The pads' allowables on clay were the kit's hand figures, the solid check on coarse meshes for some pads and soils; the clay's stiffness (300 x its strength) was written from memory.",
         now="Every pad on every clay at 0.5 in or finer: the solid model holds 1.29 to 1.31 (pad A) and 1.07 to 1.11 (pads B, C) times the kit figure on every soil. The stiffness is the stiff end of a source range (100 to 300 for clays with PI over 50); settlement is shown as a range.",
         why="Kit figures kept: they are on the safe side everywhere. Settlement at 300 x strength is the low end.",
         page="soil.md"),
    dict(date="2026-12-15", item="toe-jack carriage (swing guides), finer meshes", kind="result corrected",
         was="Screening meshes of the solid model of one guide (0.125 to 0.065 in) read 33,000 to 42,000 psi per 1,000 lb of push for the 2 x 2 x 1/4 angle (up to 1.6 of first yield at the sizing force) and 19,000 to 26,000 for 2 x 2 x 3/8.",
         now="At 0.06 and 0.04 in the 1/4 in angle reads 34,300 to 36,500 psi (1.3 to 1.4 of first yield) and the 3/8 in angle 21,300 to 25,900 (0.8 to 0.96). The page's figure is the highest of those. With the guide set so the apron bears at the heel the readings are 30,500 and 20,200 to 23,700.",
         why="The coarse meshes had one or two elements through the leg and scattered high. The conclusion stands: the 1/4 in angle passes first yield at the sizing force, the 3/8 in angle does not.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="toe-jack carriage (swing guides)", kind="model error",
         was="The guides (2 x 2 x 1/4 angle) were sized by hand as a cantilever in simple bending: 0.67 to 0.70 of first yield at a side force of 0.3 of the rating.",
         now="A solid model of one guide (case f23, screening meshes) reads 33,000 to 42,000 psi per 1,000 lb of push near the foot, about twice the hand figure: up to 1.6 of first yield at the sizing force. "
             "A 2 x 2 x 3/8 angle reads 19,000 to 26,000 psi (up to 1.0). The page shows the solid reading; the builds still list the 1/4 in angle until finer meshes and a choice of size.",
         why="The apron pushes on one leg, off the angle's shear center, so the leg bends across its width and the angle twists; the stress follows the leg's thickness. The hand check saw neither.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="permanent piers (concrete pads)", kind="result corrected",
         was="Pad thickness counted the whole depth of the cast concrete in bending: 4 to 6 in pads for most soils, 6 in for the worked pier on the worst Houston clay; load after 3 days.",
         now="Plain concrete cast against soil is counted 2 in thinner than it is cast. Pads are 6 to 10 in: 8 in for the worked pier on every soil (30 in square x 8 in on the worst Houston clay). Load after 7 days.",
         why="The plain-concrete rule and the bagged mix's strength gain were read from their sources; both had been written from memory.",
         page="tools/piers.md"),
    dict(date="2026-12-15", item="wind on a house standing on jacks and cribs", kind="result corrected",
         was="Roof uplift taken as 0.7 of the velocity pressure over the roof's plan, a remembered figure; working gust on friction 0.2 of 68 mph in a town.",
         now="Uplift 0.5, from the code's table for a 25 degree gable roof (windward slope about 0.35, leeward 0.6). Working gusts rise 1 to 4 mph; on friction 0.2, 70 mph in a town.",
         why="The coefficient table was read from its source. The rocking and friction ranking of the supports does not change.",
         page="tools/wind.md"),
    dict(date="2026-12-15", item="toe-jack carriage (TJ4, TJ12)", kind="result corrected",
         was="The throat of the toe-to-apron groove weld with its cover fillet was taken from a root moved 1/8 in toward the face (0.354 in a side); TJ12 was rated 5,880 lb on that weld.",
         now="The throat is the shortest distance from the joint's root to the weld's face, less 1/8 in (0.326 in a side), as the welding code words it. TJ12 is rated 5,840 lb on the same weld; "
             "TJ4's weld check falls from 6,720 to 6,660 lb and its rating (toe bearing, 5,680 lb) does not change.",
         why="The rule had been written from memory; read from the source, the 1/8 in comes off the whole throat, not off the bevel's depth before the fillet is added.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="short cribs; slope limits; shore joints", kind="result confirmed",
         was="The short cribs' push knees, the slope limits at the lighter load and the shop-built shore joints had each been read from one setup.",
         now="Short cribs pushed with the pieces' own weight and with holding springs ten times softer give the same knees (4 layers 0.39 of the load, 8 layers 0.15, 12 layers 0.09), "
             "and across the base pieces the same or lower (0.35, 0.14, 0.09), the lower used. Under a solid beam the welded heads' slope at first yield at 3,040 lb is 1.05 to 1.08 of the "
             "rated slope, as at 6,080 lb. The two-bolt saddle and the scabs with holes 1/8 in over the bolt read within 8 % of the standard holes. A dynamic solve of the 12-layer "
             "short crib never got past its first push step and gives no reading; the crib page had printed its noise as a reading for a day and no longer does.",
         why="Checks queued to see whether the readings rest on the model's helpers or on one hole size; they do not.",
         page="tools/cribs.md"),
    dict(date="2026-12-15", item="toe-jack carriage (TJ12)", kind="result confirmed",
         was="TJ12's mast on its 3/4 in doubler at the 0.15 in mesh had been solved once, by the Windows build of CalculiX.",
         now="The same model solved three more times: CalculiX on Linux with the PaStiX solver, with and without the GPU, and on Windows with more threads. All four give the same first-yield loads to the printed digits.",
         why="To check that a faster solver gives the same answer before fine meshes are moved to it.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="long crib, 10 layers", kind="result confirmed",
         was="The 10-layer long crib's push stopped where its windward crossings unload, with self-weight and the standard holding springs.",
         now="Pushed again without self-weight and with springs ten times softer, it stopped at the same travel (0.216 in). No push of a 10-layer long crib passes that point; its tipping is read at the unload.",
         why="A stop that does not move with the helpers is the crossings unloading, not the model's springs.",
         page="tools/cribs.md"),
    dict(date="2026-12-15", item="toe-jack carriage (TJ12)", kind="design",
         was="TJ12's mast and jack stood on the 3/4 in base plate; the rated case gave first yield at 3,740 lb against a 6,080 lb target.",
         now="A 3/4 in doubler (cut from the same 3/4 x 6 bar as the base plate) is welded under the mast and jack. On three meshes the mast and base first yield at 6,590 lb or more; "
             "TJ12 now rates on its toe-to-apron groove weld as a small welder makes it, about 3 % under the target. Kept as the build for the 12 ton jack; TJ4 is the carriage recommended for the worked house.",
         why="A 1/2 in doubler gave 5,990 lb at its lowest. Reaching the full target needs an 8 in apron and toe, with new solid runs; on Houston clay the ground caps TJ12 well below either figure.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="toe-jack carriage (TJ4, TJ12)", kind="rating",
         was="The toe-to-apron joint was a groove welded through the apron, rated as strong as the apron. No swing guides in the builds.",
         now="Every weld is sized for a small stick or flux-cored welder (about 70 A) laid in passes: the toe-to-apron joint is a double-bevel groove counted only to its bevels "
             "less 1/8 in, plus its cover fillets. TJ4 still rates on the toe's wood bearing; TJ12's hand rating falls to that joint, below its target, and no size in the search reaches it. "
             "Both builds get swing guides on 5 in wings butt-welded to the base plate's edges by the same kind of groove.",
         why="A full-penetration joint in 3/4 in plate needs more current or back-gouging than the welder at hand gives; a joint counted only for what the bevels guarantee can be made with it.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-15", item="site kit, toe-jack carriage, shores, rakers", kind="rating",
         was="Every pad was checked at one soil value, the code's 1,500 psf for clay; the toe-jack carriage's use steps put it on two 2x8 on any firm ground, and a shore on pad A.",
         now="A new page puts every ground-bearing piece on five soils, two code values and three Houston cases from the borings near the house. The usable load is the lower of the tool and the ground. "
             "The carriage on its two 2x8 holds less than its rating on every soil; on clay it stands on pad B or the new pad C (three layers of 2x12, 36 x 22-1/2 in on the ground), "
             "chosen from the table. On the worst Houston clay the ground under pad A holds less than any shore, so shores stand on pad B or C there.",
         why="The steel and wood ratings assumed the ground would hold. Near the University of Houston the 10th-percentile clay allows about 1,100 psf, under the code value, and by a bayou about 600 psf.",
         page="soil.md"),
    dict(date="2026-12-15", item="Houston soil cases (site soil)", kind="rating",
         was="The Houston cases came from borings south and west of the site: Spur 5 beside UH, SH 288 and older logs. Typical upland clay allowed 2,227 psf, the bayou edge 617 psf.",
         now="Four downtown reports join them: St. Emanuel St (1.0-1.2 mi north-west of the site), I-45 Segment 3 and two UPRR crossings of IH 10 (1.7-3.1 mi). "
             "The worst upland case is unchanged at 1,086 psf; typical upland clay now allows 2,409 psf and the bayou edge 666 psf. The page also gives the expected water table at the site, about 18-23 ft down.",
         why="Logs on the other side of the site, and nearly as close as the UH ones, test whether the UH borings stand for the house; they agree on the worst case.",
         page="geotech.md"),
    dict(date="2026-12-15", item="toe-jack carriage (TJ4)", kind="design",
         was="TJ4's mast and jack stood on the 3/4 in base plate; the rated case (the mast held only by its fillet weld, on a pad free to part from the plate) gave first yield at 4,190 lb, under the 4,560 lb target.",
         now="A 1/2 in doubler is welded on top of the base plate under the mast and the jack, from the plate's back end to the jack's front edge. On three meshes (0.3, 0.2, 0.15 in), fused and with its perimeter weld alone, "
             "the lowest first yield of the mast, its weld, the base plate and the pad is 5,600 lb; the rating is now the toe's side-grain bearing (hand check). The toe still sits on the 3/4 in plate, so the smallest gap it goes under is unchanged.",
         why="A 1-1/4 in base plate also cleared the target but raised the toe by 1/2 in; the doubler thickens only the part under the mast.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-14", item="toe-jack carriage (TJ4)", kind="design",
         was="The sleeve a plain pipe on the mast; the mast welded straight to the 3/4 in base plate.",
         now="TJ4's sleeve has a 1-1/2 in collar of the next pipe size around each end, welded on, as the solid runs with the sleeve in contact had it; the build, cut list, drawing and cost carry them. "
             "Its rating does not change (the mast on its base plate governs). A 1/2 in doubler under the mast and jack is run on one coarse mesh: the mast's reading rises from about 4,100 to 5,900 to 6,100 lb.",
         why="The collars stiffen the sleeve's ends where the side forces bear and cost one pipe nipple. The 1-1/4 in plate that clears the target would raise the toe and the smallest gap it goes under; "
             "the doubler keeps the 3/4 in plate under the toe and thickens only the part under the mast. The swing guides were meant to go in with the collars but need a wider plate under the apron, so they wait.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-08", item="tall builds TC, TS", kind="rating",
         was="Slope allowables with the beam over the head as a bed of springs as long as the beam is deep.",
         now="The same check with the bed stiffened by the ratio a solid beam gives (about 6 to 7); the allowables at a quarter to one degree are lower, "
             "and the slope covered by the page's main figures is smaller.",
         why="A solid model of the beam, grain along it, resists a turning face far more stiffly than separate springs: the load spreads along the grain. "
             "The page had said the spring bed did not understate the moment; it did.", page="tall_lifts.md"),
    dict(date="2026-12-08", item="X1", kind="rating",
         was="Slope limit read with the base plate held: first yield at 1.15 deg at the doubled pier load.",
         now="Rated at the lower of two bases, held and on its wood pad: 0.24 deg at the doubled load, on the pad. Unchanged at the holding load and for X2.",
         why="A held base was assumed to be the harder case for the screw. Run on the pad, with contact that can open, it was not.", page="head_options.md"),
    dict(date="2026-12-09", item="J1L, J1-CL", kind="rating",
         was="At the full rating the loose heads' slope limit was read from one run each (0.19 and 0.34 deg), and the stiffer wood bed had only been tried at a joist's ordinary load, where it changed nothing.",
         now="Rated at the lowest of their runs. With the bed 4 times stiffer the limit at the full rating falls to 0.16 and 0.24 deg, still above the welded heads' 0.15 and 0.20 deg. "
             "J1L's run at seat friction 0.3, which had stopped, ran to the end with smaller steps and agrees with the 0.74 run.",
         why="The stiffer-bed runs at the full rating had not been made; they show the loose head is not free of the bed once the load holds the plate flat on its nut.",
         page="head_options.md"),
    dict(date="2026-12-09", item="J1, J1-C, J1L, J1-CL", kind="design",
         was="One lag hole in the middle of each lug, so the two 1-1/2 in lags faced each other through a 1-1/2 in joist and would have met.",
         now="Each lug's hole is 1 in from the middle of its length and one lug is turned end for end, so the lags are 2 in apart along the joist.",
         why="Found while drawing the lags and shims into the head's cross-section.",
         page="head_options.md"),
    dict(date="2026-12-09", item="C1R, C1AR, S1R", kind="result confirmed",
         was="The rocker heads' slope readings came from one bed stiffness; the welded heads had lost part of their limits on a stiffer bed.",
         now="With the bed 2 and 4 times stiffer and the bar dry, the largest screw stress moves by less than half a percent in all twelve runs. C1AR on its pad at 6,080 lb reads lower than with its base held.",
         why="Every rated row was to be rerun on the stiffer beds once one row had proved sensitive.",
         page="head_options.md"),
    dict(date="2026-12-09", item="C1, C1A, S1, J1, J1-C, J1L, J1-CL, X1", kind="result confirmed",
         was="The slope limits the ratings rest on (bed 4 times stiffer) had been run on one mesh, 0.2 in.",
         now="At 0.15 in they move by under 2 %, except the welded J1 at 5,080 lb, which rises 5 %. The loose heads stay above the welded ones.",
         why="A rating should not rest on one mesh; the loose heads' margin over the welded ones was small enough for a mesh effect to reverse it.",
         page="head_options.md"),
    dict(date="2026-12-09", item="toe-jack carriage (TJ4, TJ12)", kind="rating",
         was="Each build rated at the lowest reading on any mesh, the coarse ones included, which left both below the load sized for.",
         now="Rated on each reading's finest mesh. Finer meshes settled the arms' reading and confirmed the pad's: both builds are still below the load sized for, governed by the pad under the base plate. "
             "Wider and thicker base bars were tried and are listed as tried, not adopted; the pad's pressure will be rated on a mean over a square once the saved runs are read that way.",
         why="The pad's highest node sits under the plate's edge and rose with every mesh on the wider plate, like a corner stress.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-14", item="box cribs, sideways push", kind="result corrected",
         was="The 12-layer long crib's push stopped early in both directions, while the crib was still stiff; the cause was not known (2026-12-11: not loose pieces).",
         now="Every long-crib push that stops early stops where the windward crossings unload: side force times height equal to the load times the crossings' distance from the middle "
             "(6.25 in, against 8 in to their outer edge for tipping), 0.96 to 1.14 of that figure with the standard springs, whatever the contact stiffness or step size. "
             "There the stack goes from four crossings to two at once and the static solve cannot follow. The 8-layer crib got past it and reached near its tipping figure. No rating changes.",
         why="The stall force did not move when the contact was made five times softer (only the travel did); the hand unload figure predicts it.",
         page="tools/cribs.md"),
    dict(date="2026-12-13", item="toe-jack carriage, 1-1/4 x 6 base plate", kind="result confirmed",
         was="On a 1-1/4 x 6 plate running 2 in forward the rated case (mast on its fillet weld, pad free) read 6,220 lb (TJ12) and 5,720 lb (TJ4) at 0.2 in only.",
         now="Three meshes: TJ12 5,930 / 6,220 / 6,050 lb and TJ4 5,650 / 5,720 / 5,900 lb at 0.3 / 0.2 / 0.15 in, the mast governing. TJ4 clears its 4,560 lb by 29 %; "
             "TJ12 is 0.5 % under its 6,080 lb on the finest mesh. The 1-1/4 x 8 plate (TJ12 6,710 lb at 0.2 in) has one mesh. No plate is adopted yet.",
         why="The plate is the cheapest change that brings both builds back to their loads; TJ12 needs the longer plate or a load 30 lb lower.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-13", item="slope limits under a solid beam", kind="result confirmed",
         was="The solid-beam check of the slope limits was on 0.2 in meshes, J1 and C1 also on 0.15 in.",
         now="All eight builds on 0.15 in: within 2 % of 0.2 in (J1 7 %); C1AR again reaches 1.5 deg without first yield. Every build reads 1.04 to 1.14 of its rated slope.",
         why="Mesh check of the comparison; the ratings stand.",
         page="head_options.md"),
    dict(date="2026-12-13", item="timber shores, wood scabs", kind="result confirmed",
         was="The scab joint's bolts and stiffness were hand figures only.",
         now="Solid model of two posts end to end with a gap, all load through the bolts and the two 2x4 scabs, three meshes and tight holes: posts bear at 1.01 to 1.12 of the hand figure, scabs at 1.21 to 1.23, "
             "bolts 18 ksi against 45, joint 0.70 to 0.74 as stiff as by hand. The four-bolt saddle with tight holes reads 952 psi in the wood. Nothing near first yield at the hand limit.",
         why="First solid check of the wood-only joint; the hand bolt value stays the limit.",
         page="tools/shores.md"),
    dict(date="2026-12-11", item="box cribs, sideways push", kind="result corrected",
         was="The tall long cribs' push runs stopped early, and the entry of 2026-12-10 put it down to pieces the model holds too weakly: with their own weight on, the pieces were expected to stay put and the runs to finish.",
         now="With every piece's own weight in the model the runs still stop: the long crib of 8 layers at 0.47 in of travel with the side force at 0.254 of the load, which is its hand tipping share; "
             "the long crib of 12 layers at 0.26 in at 0.149 (hand 0.176); the short crib of 4 layers at 0.18 in at 0.390 (hand 0.357). The short crib of 8 layers finishes at 0.187 (hand 0.179). "
             "The stop is the crib reaching the side force at which it tips, not loose pieces; the solver cannot follow a crib past that point under a forced travel. No rating changes.",
         why="The own-weight runs took away the explanation and the hand tipping share fits three of the four within 10 %. The 12-layer long crib stops 15 % short of it and is still unexplained.",
         page="tools/cribs.md"),
    dict(date="2026-12-11", item="slope limits of the welded heads", kind="result confirmed",
         was="Rated slope limits came from a bed of wood columns under the head, at one and at four times the hand bearing stiffness, rated at the lower.",
         now="With one solid orthotropic piece of the beam in place of the column bed the limits are 0.214 deg (C1, 6,080 lb, 0.2 and 0.15 in meshes agree), 0.267 deg (C1A), 0.239 deg (S1) and 0.173 deg (J1, 5,080 lb): "
             "each 4 to 14 % above the rated one; J1, J1L, X1 and C1 at 3,040 lb the same, and the rocker C1AR reaches 1.5 deg without first yield. The ratings stand; the comparison is a table on the head options page.",
         why="The column bed was the one part of the slope model that was not a solid; the check says the stiffer bed is the safe side of it.",
         page="head_options.md"),
    dict(date="2026-12-11", item="timber shores, welded saddle", kind="result confirmed",
         was="The saddle's bolts, seat and stiffness were hand figures only.",
         now="Solid model of the saddle carried on its bolts through contact, at the joint's hand limit, 0.3 in mesh only: it slips 0.009 in; the wood's mean bearing on the worst hole is 838 psi (three bolts) and 868 psi (four) "
             "against 781 and 742 psi by hand and a dowel bearing strength of 6,160 psi; bolts 19 and 21 ksi against 45; the seat plate 9 and 8 ksi where the hand strip formula gives 32 and 23. "
             "Stiffness is 0.75 and 0.67 of the hand slip modulus. Confirmed at 0.2 in for both saddles (readings within 6 %, wood mean 790 and 870 psi); with tight holes the wood mean rises to 934 psi. On the shores page.",
         why="First solid check of the shop-built joint; nothing in it is near first yield at the hand limit.",
         page="tools/shores.md"),
    dict(date="2026-12-11", item="toe-jack carriage (TJ4, TJ12)", kind="rating",
         was="TJ4 rated 5,680 lb and TJ12 5,060 lb: each truer model (sleeve as contact, pad free to part, mast joined by its fillet weld) had been run one at a time.",
         now="With the mast joined only by its fillet weld and the pad free to part from the base plate in the same model, the mast reads first yield at 3,740 lb (TJ12, 0.15 in mesh; 3,880 and 3,670 lb at 0.2 and 0.3 in) "
             "and 4,190 lb (TJ4, 0.15 in mesh; 4,060 and 4,010 lb at 0.2 and 0.3 in). Both builds are rated there, below the loads they were sized for. On a 1 in base plate the same case reads 5,080 lb (TJ4, 1 x 6) and 5,490 lb (1 x 8), "
             "above TJ4's load; TJ12 reads 5,210 and 5,820 lb on 1 in plates, below its 6,080 lb, and 6,220 lb (1.25 x 6) and 6,710 lb (1.25 x 8) on 1-1/4 in plates, above it; a plate running 3 in forward in place of 2 gains nothing. With collars on the sleeve the carriage itself reads 8,860 lb or more seated. No plate or collar is adopted yet.",
         why="The two idealizations each flattered the mast's foot; together they hid most of the bending the base plate's flexing puts into the pipe wall above the weld.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-11", item="raker shores", kind="design",
         was="No page: a raker's top cleat was on the fasteners page as a nail group, its foot on the sliding page.",
         now="A page for the whole raker. With ordinary nail values in wet wood a 4x4 raker at 60 degrees holds about half its published emergency rating, set by the top cleat's nails; "
             "the uplift on the wall plate is 1.7 times the push, so the plate's fastening to its stud matters as much as the cleat.",
         why="The published rating is on a 2:1 basis with nail values raised 60 % for emergency work; a repair keeps a raker up for weeks.",
         page="tools/rakers.md"),
    dict(date="2026-12-11", item="needle beams", kind="design",
         was="No page: needles were on the list of tools to look at.",
         now="A page with six timber needles checked by hand. Bending of the needle sets nearly every case: a 4x6 with jacks 24 and 36 in from the wall carries 1,230 lb and suits the gable wall only; "
             "under the eave wall the needle has to be two 2x10 or 2x12 with the jacks close to the wall.",
         why="The reach from the wall to each jack multiplies the wall load into bending; the usual drawing of a single timber on two far jacks does not carry a roof-bearing wall.",
         page="tools/needles.md"),
    dict(date="2026-12-11", item="rocker heads (C1R, C1AR, S1R)", kind="design",
         was="The rocker builds had pieces, steps and a figure on the head options page only; their cut list, weld schedule and build steps in the code were those of a swivel cup head, and they had no CAD.",
         now="Cut list, weld schedule and build steps are the rocker's own (welded head plate, half pipe, bar, loose top plate, end stops); the builds have STEP files, renders and fabrication sheets with drill templates. "
             "The loose-head joist builds J1L and J1-CL have STEP files too.",
         why="The sheets are what a welder works from; the head options page stays the place for the reasons.",
         page="fabrication.md"),
    dict(date="2026-12-11", item="toe-jack carriage", kind="result corrected",
         was="Sliding of the toe or the base judged at a steel-on-wood friction of 0.3, a recalled figure: fully seated, the carriage slid at 0.3 of the load (16.7 deg).",
         now="Sliding judged at 0.2, the low end and wet value of a published range of 0.2 to 0.6: fully seated, it slides at 0.2 of the load (11.3 deg). The solid model's pad friction stays 0.3.",
         why="The value was looked up; one measurement of smooth steel on wood is lower still (0.1).",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-11", item="timber shores", kind="design",
         was="The two-piece shore was the lapped pair with two bought clamps: 4,000 / 3,169 / 2,505 lb at 6 / 8 / 10 ft.",
         now="Three shop-built joints that put the posts in line are on the page beside it: a welded saddle (three bolts, the cost of two clamps), "
             "the same with four bolts, and wood scabs with no welding (dearer); each carries more than the lapped pair at every height (table on the page). Tried and listed, not yet the recommended build: no solid model.",
         why="The clamps do not limit the lapped shore; the step in the load path does. Slack in the bolt holes costs the in-line shore 13 to 26 % of a continuous post.",
         page="tools/shores.md"),
    dict(date="2026-12-10", item="toe-jack carriage (TJ12)", kind="rating",
         was="TJ12 rated 6,810 lb on its hand checks, with solid models that held the sleeve on ideal supports, fused the mast to the base plate and bonded the pad to it.",
         now="TJ12 rated 5,060 lb, below the 6,080 lb sized for: with the sleeve bearing on the mast through contact, the sleeve's wall reaches first yield there (6,917 psi per 1,000 lb on two meshes). "
             "The other truer cases also read below the hand rating (mast above its modeled weld 6,640 lb, mast with the pad free to part 6,340 lb). TJ4 keeps 5,680 lb in every case. "
             "The rating is now the lowest reading over the build as modeled and these cases; a beam on the lip's tip or edge is printed beside it as a de-rated figure.",
         why="The first models' supports and joints were kinder than the build. The weld's own throat reads 0.95 of its hand check, so the hand weld check stands.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-10", item="C1, C1A, S1, J1-C, J1-CL, X1; C1R, C1AR, S1R", kind="result confirmed",
         was="Rated slope limits on two meshes (0.2 and 0.15 in); rocker heads on one (0.2 in).",
         now="Slope limits at 0.12 in are within 1 % of 0.15 in. Rocker heads at 0.15 in are within 1.6 % of 0.2 in; C1AR at 6,080 lb stays just under first yield (35.6 ksi).",
         why="A rating rests on three meshes; the rocker rows had one.",
         page="head_options.md"),
    dict(date="2026-12-10", item="long crib, 12 layers", kind="result confirmed",
         was="The push along the base pieces stopped near 0.25 in with the standard holding springs; one run with springs ten times stiffer was recorded both as stopping at 0.278 in and as running the full 1 in.",
         now="Run again: with springs at 50 lb/in the push runs the full 1 in both times; with 5 lb/in it stops near 0.22 in again. The early stop is pieces the model holds too weakly, not the crib tipping. "
             "The stiff-spring run is shown and not rated on.",
         why="The two records disagreed; the solver's own status file settled it.",
         page="tools/cribs.md"),
    dict(date="2026-12-09", item="toe-jack carriage (TJ4, TJ12)", kind="rating",
         was="Both builds below the load sized for (4,230 and 4,590 lb), governed by the pad's pressure under the base plate read at its highest node.",
         now="Both meet the load sized for, at their hand ratings (5,680 and 6,810 lb, bearing under the toe). The pad's mean over a 1 in square is 52 to 53 psi per 1,000 lb on all three meshes, "
             "1.2 to 1.3 times the hand figure; the highest node (82 to 89) is printed beside it and not used. The wider and thicker base bars lower the pad's pressure further and are not needed.",
         why="The highest node sits under the plate's edge and grew with the mesh on the wider plates; wood bearing across the grain is a limit on an area, not on a point. The saved runs were read again without solving.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-09", item="J1, J1L", kind="result confirmed",
         was="Welded J1 at 5,080 lb rose 5 % from the 0.2 to the 0.15 in mesh; the loose J1L was 5 % above it.",
         now="At 0.12 in: J1 0.155 deg, J1L 0.159 deg. Both have settled within 2 %; the loose head is ahead by 3 %, which is no more than the mesh moves either.",
         why="The one rated limit that moved more than 2 % was run on a finer mesh.",
         page="head_options.md"),
    dict(date="2026-12-09", item="toe-jack carriage (TJ4, TJ12)", kind="design",
         was="No tool for a beam sunk below the 5-1/2 in the low-gap jacks need.",
         now="A welded carriage for a bought bottle jack with a toe 7/8 in above the ground, in two sizes, as a screening design with hand checks and coarse solid models.",
         why="First sizing by hand put the limits in the wood (bearing under a 3 in lip), the toe-to-apron joint (plain fillets carry a third of the apron) and the mast's weld. The first solid models then read "
             "above the hand checks at the arms' joint to the sleeve and at the pad under the jack, and took TJ12 below its target.",
         page="tools/toe_carriage.md"),
    dict(date="2026-12-09", item="C1, C1A, S1, J1, J1-C, X1", kind="rating",
         was="Slope limits of the welded heads and of X1 rated from one run each, the beam's wood under the head a bed of springs.",
         now="Rated at the lowest of three runs: the bed as modeled and 2 and 4 times stiffer. The limits fall by 9 to 31 % (J1-C at its full rating most).",
         why="A solid beam is 2 to 3.5 times stiffer in turning than the spring bed (case f19), and a stiffer bed bends the screw sooner (first seen on C1A, then on every rated row). "
             "The earlier figures were on the unsafe side. The loose heads (X2, J1L, J1-CL at a joist's load) do not change with the bed.",
         page="head_options.md"),
    dict(date="2026-12-09", item="J1L, J1-CL", kind="result confirmed",
         was="Slope rows from a trial nut narrower than the hex nut the builds use.",
         now="Run on the as-built hex nut: no yield to 1.5 deg at a joist's load, also at dry-steel seat friction 0.74, on the pad and with the bed 4 times stiffer; at the full rating above the welded build. "
             "J1L at the full rating is from the friction 0.74 run; its run at 0.3 stopped at the first tilt step.",
         why="The wider nut was expected to cost some slope; it did not.",
         page="head_options.md"),
    dict(date="2026-12-09", item="X1", kind="design",
         was="A button on the wrench nut listed as a variant that helps at one load and hurts at the other, cause unknown.",
         now="Closed, not adopted. The cause is friction on the button: at seat friction 0.05 the screw never yields, at 0.16 (greased steel) it yields about where the dry button does.",
         why="Grease does not bring the friction low enough, and the button makes the holding load worse than the plain nut.",
         page="head_options.md"),
    dict(date="2026-12-08", item="J1, J1-C", kind="design",
         was="One head: the channel welded to the screw. The loose channel head was listed as a variant tried, not adopted.",
         now="Two builds each: welded (J1, J1-C) and loose on a standard hex nut welded around the screw's top (J1L, J1-CL), with pieces, build steps, use steps, a drawing and checks.",
         why="Each is better somewhere. Loose: no slope limit at a joist's working load, and the head can be lagged up before the jack goes under. Welded: the jack stands without a brace "
             "and the lugs stop the screw turning. The rating is the same and neither follows a slope at the full rating.",
         page="head_options.md"),
    dict(date="2026-12-08", item="X1, J1, J1-C", kind="design",
         was="No alternative to the loose plate on a nut (X1) or the welded channel head (J1, J1-C) had been tried.",
         now="A button on X1's nut and a loose channel head on the joist jacks were run and are listed as variants tried, not adopted.",
         why="The button raises X1's limit at the doubled load and lowers it at the holding load; the loose channel head removes the limit at a joist's working load and barely moves it at the rating.",
         page="head_options.md"),
    dict(date="2026-12-07", item="X1, X2, J1, J1-C", kind="rating",
         was="No slope limit: the slope case could not build these jacks.",
         now="Slope limits on the head-options page. The channel head yields its screw at a fraction of a degree, like the pier jacks' welded head; "
             "the loose head of X2 does not reach yield, and X1 is near yield at a doubled load.",
         why="The coverage table showed the gap. The case got the low-gap base and loose head, and the channel head's lugs, as branches of the existing model.", page="head_options.md"),
    dict(date="2026-12-07", item="cribs, 8 and 12 layers", kind="rating",
         was="Sideways pushes reported the largest side force reached and called it a lower bound on the tipping force; the pushes had not peaked.",
         now="Pushes are read at the knee of the curve, where the crib stops being stiff. The taller cribs start to rock below the hand tipping figure; the build table's side force is now the hand figure times that ratio.",
         why="Longer pushes showed the force still creeping up after several inches of travel, which a tipping crib cannot do: it comes from elastic wood and the springs that hold loose "
             "pieces in the model. The knee is close to block tipping once the seat's travel is taken off, and still below it.", page="tools/cribs.md"),
    dict(date="2026-12-07", item="lapped shore", kind="result confirmed",
         was="The solid model's ratio was lowest for the shortest shores, on one mesh; a mesh effect was not ruled out.",
         now="Every row repeated on finer meshes with no change; the frame model is more conservative for short shores.",
         why="A single-mesh result that differs from its comparison has to be shown not to be the mesh before it is read.", page="tools/shores.md"),
    dict(date="2026-12-06", item="lapped shore", kind="design",
         was="Clamps drawn one near each end of the lap.",
         now="Both clamps on the lower post, 12 in apart, as the maker shows; allowables on the page are for that spacing.",
         why="The frame model depends on clamp spacing; the first model did not follow the maker's instructions.", page="tools/shores.md"),
    dict(date="2026-12-06", item="tall builds TC, TS", kind="rating",
         was="One allowable per height with an end eccentricity of depth/6, slope of the beam not considered.",
         now="Allowables at 0.25 to 2 deg of beam slope beside it, and the slope the page's figure covers.",
         why="The short-jack slope runs showed that a fraction of a degree matters; the tall check had no slope input.", page="tall_lifts.md"),
    dict(date="2026-12-04", item="crib, long", kind="model error",
         was="Solid model of the long crib failed to converge.",
         now="A solid top layer of three 4x4s under the seat wherever the seat does not reach the crossings; the build table lists it.",
         why="The 6 in seat sat in the gap between the two top pieces: a mistake in the model that would also be a mistake on site.", page="tools/cribs.md"),
    dict(date="2026-12-04", item="lapped shore", kind="result corrected",
         was="Screening estimate: a lapped shore is stronger than a single post.",
         now="A lapped shore carries 41 to 71 % of a single post of the same length.",
         why="The estimate counted crookedness twice. Redone with the NDS column form and no added bow, and checked by hand statics.", page="tools/shores.md"),
    dict(date="2026-12-04", item="welded and rocker heads", kind="rating",
         was="Slope limits with the beam turning about its underside.",
         now="Slope limits with the beam turning about its mid-depth, bracketed by the underside and the top; rocker bar left dry.",
         why="Where the beam turns sets the side push on the head, which sets most of the screw's bending. Mid-depth is the neutral choice; both extremes are printed.", page="head_options.md"),
    dict(date="2026-12-02", item="C1, C1A, S1", kind="design",
         was="One head: a plate welded to the screw.",
         now="A second head option, a top plate on a 1 in bar in a half pipe (C1R, C1AR, S1R).",
         why="The slope runs put first yield of a welded head's screw at a fraction of a degree under a pier load.", page="head_options.md"),
    dict(date="2026-11-29", item="X1", kind="design",
         was="Loose head plate 3/8 in thick.",
         now="Head plate 1/2 in with a centering collar.",
         why="The head-plate bending check, added that day, put the 3/8 in plate below the demand.", page="low_clearance.md"),
    dict(date="2026-11-29", item="solid case f11", kind="model error",
         was="Wood columns under the beam about 15 % weak.",
         now="Columns scaled for the gaps between them.",
         why="The crushing area was not corrected for the gaps.", page="solid_cases.md"),
]


# ---- reading the result tables ------------------------------------------------------------------------------------
import pathlib as _pl
ROCKER = {"C1": "C1R", "C1A": "C1AR", "S1": "S1R"}
_ROOT = _pl.Path(__file__).resolve().parents[1]
_cache = {}


def _tab(name):
    import pandas as pd
    if name not in _cache:
        p = _ROOT / "results/tables" / f"{name}.csv"
        _cache[name] = pd.read_csv(p) if p.exists() else pd.DataFrame()
    return _cache[name]


def rows_for(name, col, build):
    """Rows of a table that belong to a build. A generic table (col None) belongs to every build."""
    d = _tab(name)
    if d.empty or col is None:
        return d
    first = d[col].astype(str).str.split().str[0]                       # 'C1A pivot 2.75' -> 'C1A'
    return d[first.isin([build, ROCKER.get(build, "~")])]


def describe(name, d):
    """One line on what a table holds for a build: runs, finest mesh, largest model, how many reached the end."""
    bits = [f"{len(d)} row{'s' if len(d) != 1 else ''}"]
    for c in ("mesh_h_in", "plate_h_in"):
        if c in d and d[c].notna().any():
            bits.append(f"finest mesh {d[c].min():g} in"); break
    if "nodes" in d and d.nodes.notna().any():
        bits.append(f"up to {int(d.nodes.max()):,} nodes")
    if "finished" in d:
        f = d.finished.astype(str).str.lower().isin(["true", "1", "1.0"])
        bits.append("all ran to the end" if f.all() else f"{int(f.sum())} of {len(d)} ran to the end of the load step")
    return f"`results/tables/{name}.csv`: " + ", ".join(bits)


def not_applicable(cid, build):
    return NOT_APPLICABLE.get(cid, lambda _: False)(build)


def coverage(build):
    """For one build: {consideration id: (levels found, cell text for the matrix, detail lines)}."""
    out = {}
    for c in C:
        lv, lines, own = [], [], set()
        for level in LEVELS:
            for name, col in c["tables"].get(level, []):
                d = rows_for(name, col, build)
                if len(d):
                    if level not in lv: lv.append(level)
                    if col is not None: own.add(level)
                    lines.append(f"{LEVEL_WORD[level]}{' (generic case, not this build)' if col is None else ''}: {describe(name, d)}")
        word = " + ".join(LEVEL_WORD[l] + ("" if l in own else " (generic case)") for l in lv)
        out[c["id"]] = (lv, "n/a" if not_applicable(c["id"], build) else (word or "**none**"), lines)
    return out


def solidworks_studies(build):
    """Names of the SolidWorks Simulation studies published for a build (folders under solidworks/studies)."""
    d = _ROOT / "solidworks/studies"; k = build.lower().replace("-", "")
    return sorted(p.name for p in d.glob(f"osj_{k}_*")) if d.exists() else []


def build_table(build, up=""):
    """Markdown lines: what exists for one build, consideration by consideration, and what does not. `up` is the path
    from the page that prints it to docs/ (for links)."""
    cov = coverage(build); L = ["| consideration | what exists |", "|---|---|"]; gaps = []
    for c in C:
        lv, word, lines = cov[c["id"]]
        if word == "n/a":
            L.append(f"| {c['title']} | does not apply to this build |"); continue
        L.append(f"| [{c['title']}]({up}evidence.md#{c['id']}) | " + ("<br>".join(lines) if lines else "**not analyzed**") + " |")
        if not any(x.startswith("solid") and "generic" not in x for x in lines) and c["id"] not in ("threads", "welds", "geometry", "plumb"):
            gaps.append(c["title"].split(":")[0].lower())
    k = build.replace("-", "")
    if (_ROOT / "solidworks/parts" / k).exists():
        L.append(f"| Rebuilt in SolidWorks | native part from the same definition: [`solidworks/parts/{k}/`]({up}../solidworks/parts/{k}/) |")
    st = solidworks_studies(build)
    L.append(f"| Second analysis in SolidWorks Simulation | " + (f"{len(st)} studies ({', '.join('`' + s + '`' for s in st)}); results in [`solidworks/comparison/`]({up}../solidworks/comparison/README.md)" if st else "**none**") + " |")
    L.append("| Load test | **none** |")
    L += ["", ("No solid model of this build itself for: " + "; ".join(gaps) + "." if gaps else "Every consideration that has a solid case was run for this build.")
          + " Threads and welds are hand checks only, for every build."]
    return L
