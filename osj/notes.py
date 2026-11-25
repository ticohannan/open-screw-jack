# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Engineer-facing verdicts for each variant. Numbers quoted here are rounded from
results/tables/decision_table.csv; the design sheets print the exact table values next to them."""

NOTES = {
    "D1-A": dict(
        verdict="Light duty. The 3 in plates crush pine at about 5.7 kip and the 1/4 in head plate is at the limit of what it can spread. Fine for interior floor piers when plumb.",
        use=["Holding interior floor-beam piers up to about 2.5 kip, on a solid pad, with the house otherwise supported.",
             "Up to about 5.5 kip only where the beam cannot move sideways."],
        dont=["Perimeter or bearing-wall piers when free-standing.",
              "Turning the nut under more than about 2 kip: lift with a bottle jack first."],
        fix=["4 x 4 x 1/2 cap and head plates (this is D1-B).", "A 6 x 6 x 1/2 base (this is M2)."]),
    "D1-B": dict(
        verdict="The best of the as-published builds. About 8.6 kip against a 4x beam when the house is braced; about 3.7 kip if it has to stand on its own at 2 degrees of lean.",
        use=["Holding typical piers (up to about 3.5 kip) on a wood pad or solid block, free-standing with up to 2 degrees of lean.",
             "Holding up to about 8.6 kip only where the beam cannot move sideways."],
        dont=["Lifting by turning the nut above about 2 kip (V-thread galling).",
              "Standing on a single 4x4 block or an in-line stack of blocks when free-standing."],
        fix=["A stouter screw held in a guide (M1-F) is what raises sideways resistance: here the 1 in bolt hinging at the nut and at the head, not the base plate, is the limit above about 2 kip.",
             "A wider base alone (M2) gains only a few percent.",
             "Keep the exposed screw to 3 in or less: the welded head plate bends the screw at well under 1 degree of racking."]),
    "D1-C": dict(
        verdict="Do not use against wood. A bare nut as the head has under 2 square inches of bearing and crushes pine at about 1.4 kip allowable.",
        use=["Only against steel, or with a separate steel plate at least 4 x 4 x 1/2 between the nut and the wood (which makes it D1-B)."],
        dont=["Direct bearing on any lumber."], fix=["Weld on or insert a 4 x 4 x 1/2 head plate."]),
    "D1-D": dict(
        verdict="Same strength as D1-B when the house is braced, but at 42 in tall on a 4 in base it has little tolerance for lean when free-standing.",
        use=["Braced conditions only (top lagged to the beam, or the house held by other supports), up to about 8.6 kip plumb."],
        dont=["Free-standing use beyond 2 degrees of lean above about 1.8 kip; none at all beyond 4 degrees."],
        fix=["Base plate at least 8 x 8 x 1/2 with gussets, or stand it inside a crib tower as the Everlast builder did.",
             "Use 3 in pipe if the jack is to stay in place (the IRC minimum for a steel column)."]),
    "D2-A": dict(
        verdict="The 1/2 in A307 pin in double shear limits the jack to about 5.3 kip, and the slip joint adds about 0.4 degree of built-in lean.",
        use=["Braced conditions up to about 5 kip.", "Coarse height adjustment where a one-piece pipe cannot be cut to length."],
        dont=["Free-standing use with more than about 2 degrees of lean above 1.6 kip.",
              "Resting the pin on the cut rim of the outer pipe for anything left in place."],
        fix=["Pin through both pipes (D2-B).", "A 5/8 in pin, or a 1/2 in Grade 8 bolt with the unthreaded shank in the shear planes.",
             "Keep at least 12 in of overlap between the pipes."]),
    "D2-B": dict(
        verdict="As D2-A but pinned through both pipes, so there is no rim bearing; the pin still limits it to about 5.3 kip. The looser 2-1/2 in 3 in fit adds about 0.9 degree of built-in lean.",
        use=["Braced conditions up to about 5 kip."], dont=["Free-standing use beyond 2 degrees of lean above about 1.4 kip."],
        fix=["A 5/8 in or Grade 8 pin.", "Shim or tack the joint once the height is set to take out the slop."]),
    "D3-A": dict(
        verdict="The builder called the first ones under-engineered, and the numbers agree: a bare top nut crushes pine at about 2.3 kip, and the 1/4 in cap plate on a 3 in pipe is the weak steel part.",
        use=["Inside a crib tower as a fine-adjustment screw under about 2 kip, with a steel plate over the top nut."],
        dont=["Direct bearing of the top nut on wood.", "More than about 5 kip on the 1/4 in cap plate."],
        fix=["A 3/8 to 1/2 in cap plate, a wider base and a head plate (D3-B)."]),
    "D3-B": dict(
        verdict="With the wider base and a head plate this is a sound hold-only jack to about 8.6 kip. The 1-1/4 in rod is strong, but 8 in of it exposed starts to yield in bending near half a degree of racking at 5 kip.",
        use=["Holding piers to about 6 kip on a pad or crib when braced.", "Free-standing to about 4.6 kip at 2 degrees of lean."],
        dont=["Running the rod out 8 in when a taller pipe would do.", "Turning the rod under more than about 3.5 kip."],
        fix=["A 1/2 in cap plate.", "A guide sleeve under the cap plate so the rod cannot rock on its nut (M1)."]),
    "D3-M": dict(
        verdict="A positioning screw, not a house jack: the nut head limits it to under 1 kip against wood.",
        use=["Holding a shim gap or a light joist while a block is fitted."], dont=["Any pier load."],
        fix=["None worth making; build D3-B or M1 instead."]),
    "D4": dict(
        verdict="Light-duty positioning only, as its source says. About 0.7 kip allowable, limited by the fender washer crushing the 2x4 block.",
        use=["Fine adjustment of a stud, header or light beam while fastening."], dont=["House leveling of any kind."],
        fix=["A 3 x 3 x 1/4 steel plate in place of the fender washer raises the bearing limit; the 3/8 in rod then governs near 1.2 kip."]),
    "D5": dict(
        verdict="Benchmark for the commercial post-jack class on a Southern Pine No.2 4x4. The plate and the post end bearing on pine, not the screw, set the limit, and a 6 ft shore has almost no free-standing lean tolerance.",
        use=["Braced shores (nailed or lagged top and bottom) to about 6 kip at 6 ft."],
        dont=["Free-standing use: at 6 ft it loses equilibrium near 2 degrees even at 2 kip."],
        fix=["Nail or lag the plates to the pad and beam (commercial plates are drilled for this).",
             "A steel or hardwood cap between post end and beam to spread the bearing."]),
    "M1": dict(
        verdict="Proposed build with a swivel head. The swivel keeps the screw from being bent when beam and jack are not square, at the cost of sideways resistance. Best where the house is braced.",
        use=["Holding piers to about 10 kip plumb against a 4x beam with the house braced.", "Free-standing to about 3.6 kip at 2 degrees of lean."],
        dont=["Free-standing above about 8 kip: the screw root then hinges at about 2 degrees."],
        fix=["Use the fixed head (M1-F or M1-H) where the jack must resist sway on its own."]),
    "M1-F": dict(
        verdict="Proposed build with a fixed 5 x 5 x 1/2 head plate. About 10.6 kip plumb, and about 5.5 kip free-standing at 2 degrees of lean.",
        use=["General holding to about 10 kip plumb.", "Free-standing holds to about 5 kip with up to 2 degrees of lean."],
        dont=["Leaving it racked: the screw starts to yield near half a degree of racking at 5 kip, so re-plumb rather than force it."],
        fix=["A 4 x 8 x 3/4 head plate along the beam (M1-H) raises the wood-bearing limit to about 15 kip.",
             "A second nut run up against the first and tack-welded to it doubles the load the screw may be turned under (to about 6.5 kip).",
             "The design search (S1) shows a 1-1/2 in Acme screw without a guide carries more sideways for less money."]),
    "M1-H": dict(
        verdict="Proposed build for the heaviest piers: the 4 x 8 x 3/4 head plate spreads the load along the beam, so the allowable rises to about 15 kip and the screw becomes the next limit.",
        use=["Holding perimeter and bearing-wall piers.", "Free-standing holds to about 6 kip where a couple of degrees of lean cannot be ruled out."],
        dont=["Leaving it racked: re-plumb rather than force it."],
        fix=["A second nut tack-welded to the first doubles the load the screw may be turned under.",
             "S1 is this design with a 1-1/2 in Acme screw on a 2 in pipe: more sideways capacity, less weight."]),
    "M2": dict(
        verdict="Low-cost retrofit of an existing D1 jack: a 6 x 6 x 1/2 base and a 4 x 4 x 1/2 welded head plate, used hold-only with 3 in or less of screw exposed. It fixes the bearing and the footing; the 1 in bolt still limits sideways resistance, so the free-standing gain over D1-B is only a few percent.",
        use=["Holding to about 8.6 kip plumb and braced; about 3.8 kip free-standing at 2 degrees."],
        dont=["Turning the nut under more than about 2 kip."], fix=["None needed for hold-only duty."]),
    "C1": dict(
        verdict="Lowest-cost build that meets all three McIlhenny demands. All-thread and a coupling nut replace the bolt and nut of D1-B, and every plate is cut from one 3/8 x 4 bar. Its 1 in screw limits how much lean it tolerates on its own.",
        use=["Lifting and holding the McIlhenny piers (about 3 kip each, up to 6 kip when leading) with the house braced or cribbed.",
             "Free-standing to about 3.5 kip at 2 degrees of lean."],
        dont=["A single 2x joist on edge above about 3.9 kip: use the saddle head or a spreader.",
              "Free-standing use above about 3.5 kip, or with more than 3 in of screw exposed."],
        fix=["The strength build (S1) where a jack may have to stand alone under a heavy pier.",
             "A 6 x 6 base where it will stand on a single 2x pad."]),
    "S1": dict(
        verdict="Most free-standing capacity per dollar in the design search. The 1-1/2 in Acme screw is what carries sideways load; its wide nut sits over the pipe wall, so a 2 in pipe and 3/8 in plates are enough. Still calculated, not tested.",
        use=["Perimeter and spine piers, lifting or holding, to about 15 kip braced against a 4x beam.",
             "Free-standing to about 8 kip at 2 degrees of lean by the closed-form estimate (see the stack-model value on this sheet)."],
        dont=["More than 3 in of screw exposed.", "A single 2x on edge above about 6.4 kip."],
        fix=["Lag the base and head where the jack stays in place: it adds tipping resistance on this build.",
             "A 2-1/2 in pipe adds about 2 percent for 4 dollars; not worth it."]),
    "TC": dict(
        verdict="Lowest-cost tall build: a treated 4x4 post standing on a 1 in screw foot, with a steel cap lagged to the member above. It is a column that buckles about its 3-1/2 in dimension, so its load falls quickly with height, and it must be held at both ends.",
        use=["Lifting or holding a wall top plate, rafter plate or ceiling beam at 7 to 9 ft, to about 3.2 kip at 7 ft and 2.4 kip at 9 ft, lagged at both ends and braced in two directions.",
             "One post every 4 to 6 ft under the McIlhenny eave plate."],
        dont=["Standing free at any load.", "A post with more than about 3/8 in of bow at 8 ft, or with a large knot near mid-height.",
              "Leaving a loaded timber shore for weeks: timber creeps."],
        fix=["A 4x6 braced at mid-height in its weak direction, or TS, for more load.",
             "Buying the screw foot (an Ellis-type 4x4 jack) costs about the same as building it."]),
    "TS": dict(
        verdict="Tall build with the most margin: 2 in pipe telescoping in 2-1/2 in pipe on a 5/8 in pin, with a 1-1/4 in Acme screw for the last few inches. One unit covers about 6 to 9 ft. Heavy at about 70 lb.",
        use=["Tall lifts to about 8.3 kip at 7 ft and 5.9 kip at 9 ft, lagged at both ends and braced.",
             "Where the height must change between set-ups."],
        dont=["Standing free.", "Less than 12 in of overlap between the pipes.", "A pin smaller than 5/8 in."],
        fix=["Tack or shim the joint once the height is set to take out the slop between the pipes.",
             "Weld a tab with a 1/2 in hole at mid-height of the outer pipe for a 2x4 brace."]),
}
