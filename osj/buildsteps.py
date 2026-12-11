# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Build steps of a jack, in order: one list read by the portfolio pages and the fabrication sheets."""
import math
from . import designs as dz, cutlist as cl, drawings as dr, tall
from .drawings import frac


def build_steps(j):
    th = j.screw; S = []
    nk = cl.nut_kind(j) if j.key != "D4" else "hex"
    hole = th.D + j.hole_clear
    if j.key == "D4":
        return ["Square-cut the end of the 4x4 and mark its center.", "Drill a 1/4 in pilot hole 3 in deep and run the hanger bolt in until 2 in stands out.",
                "Run the nut down, add the washer and fender washer, and set the drilled 2x4 block over the bolt.",
                "Turn the nut with a wrench to lift. Stop at 700 lb or when the washer starts to sink into the block."]
    S.append("**Cut** every piece in the cut list. Square the pipe ends: a 1/16 in gap under a square is the limit. Break all sharp edges.")
    d = []
    if j.recess:
        d.append(f"one {dr.frac(dz.plate_hole_d(j))} in hole in the center of the base plate (hole saw or annular cutter; a torch-cut hole ground clean also works, the weld fills a 1/16 in gap)")
    if j.lugs:
        d.append("one 5/16 in hole in the center of each lug")
    if j.body:
        d.append(f"one {dr.frac(hole)} in hole in the center of the cap plate" + (" and of the guide plate" if j.guide_plate else ""))
    if (j.lag or {}).get("base_n"):
        d.append("four 7/16 in holes in the base plate, 3/4 in in from each edge")
    if j.rocker:
        d.append("two 7/16 in holes in the loose top plate on its long center line, 3/4 in from each end")
    elif (j.lag or {}).get("head_n"):
        d.append("two 7/16 in holes in the head or cap plate on its long center line, 3/4 in from each end")
    if j.tele:
        d.append(f"{dr.frac(j.tele['pin_d'] + 0.0625)} in cross holes through the inner pipe every {j.tele.get('pitch', 6.0):g} in" +
                 (", and one through the outer pipe 2 in below its top" if j.tele["through_outer"] else ""))
    if j.post:
        d.append(f"a {dr.frac(th.D + 0.125)} in hole {cl.post_bore(j):g} in deep in the center of the post's lower end (so the screw can be run right down), and the same hole through the socket plate")
    if d:
        S.append("**Drill** (do not torch): " + "; ".join(d) + ".")
    if j.recess:
        two = nk == "double"
        S.append("**Nut:** " + ("run both nuts onto the screw until they touch, snug them together, and weld them to each other all around. " if two else "") +
                 f"Set the {'pair of nuts' if two else 'coupling nut'} in the base plate hole with 1/4 in standing above the top face. Thread the screw in to hold it square, "
                 "check with a square both ways, tack at three flats, then weld all around on the top face and all around underneath. These two welds carry the whole load: "
                 "bright metal, full size, no undercut.")
        S.append(f"**Wrench nut:** run the {'Acme ' if th.form != 'UN' else ''}hex nut onto the top of the screw until the screw end is level with the top of the nut, and weld it to the screw all around, top and bottom. "
                 "Grind the top flat, nut and screw end together, so the head plate bears on the whole nut.")
        S.append(f"**Screw:** thread the screw down through the nut from the top until the wrench nut touches. Mark the screw with paint where it leaves the bottom of the nut "
                 f"at {dr.frac(j.travel)} in of lift, then lay a weld bead across its bottom end as the over-travel stop.")
        cp = dz.head_collar(j); leg, Lt, n = dz.COLLAR_TACK
        S.append(f"**Collar:** cut a {dr.frac(dz.COLLAR_H)} in slice from {cp.label} black pipe ({cp.OD:.3f} in OD, {cp.ID:.3f} in bore), square, and file off the burrs. "
                 "It can come from an cutoff of the pipe another jack uses, or from the plain middle of a black pipe nipple (`docs/supplies.md`). "
                 f"Clean the black coating off one face and off the plate where it will sit. Scribe a {dr.frac(cp.OD)} in circle on the center of the head plate's underside, "
                 f"set the slice on it, and tack it with {n} tacks {dr.frac(Lt)} in long, {dr.frac(leg)} in fillet, equally spaced around the outside. Check that the wrench nut turns freely inside it.")
        S.append("**Head plate:** leave it loose. It is solid, with no hole: it sits on the wrench nut with the collar around the nut, long side along the beam, and stays still while the screw turns under it.")
        S.append(f"**Pad:** bore a {dr.frac(dz.pad_hole_d(j))} in hole through the middle of pad A or pad B (`docs/site_kit.md`), grain of the top board across the beam.")
    elif j.body:
        S.append("**Base:** stand the pipe on the center of the base plate, tack at four points, check it is square both ways, then weld all around.")
        if j.guide_plate:
            S.append(f"**Guide plate:** clip its corners until it slides into the pipe, set it {j.guide_len:g} in below the top with the screw through it to line it up, and tack it in four places.")
        elif j.guide_len:
            gp = j.guide_pipe or dz.Pipe("1-1/4", 80)
            S.append(f"**Guide:** center the {gp.label} sleeve on the underside of the cap plate around the hole (use the screw as an arbor) and weld all around.")
        if th.form == "UN" and j.screw_mat == "A307" and not j.guide_len:
            S.append("**Screw:** pass the bolt up through the cap plate from below so its head stays inside the pipe as the over-travel stop, then thread the nut on.")
        else:
            S.append("**Screw:** weld the stop nut or collar on the bottom end of the screw, pass the screw up through the cap plate from below" +
                     (" and the guide" if j.guide_len else "") + ", then thread the jacking nut on from the top" +
                     (" (two nuts run together and tack-welded to each other in three places)" if nk == "double" else "") + ".")
        if j.tele:
            S.append("**Telescope:** slide the inner pipe into the outer, pin it, and fit the cap plate to the inner pipe.")
        kind = j.top[0]
        if kind == "nut":
            S.append("**Head:** run the second nut flush with the top of the screw and weld it all around.")
        elif kind == "swivel" and j.head_nut:
            cp = dz.head_collar(j); leg, Lt, n = dz.COLLAR_TACK
            S.append(f"**Head nut:** run the {th.label} hex nut onto the top of the screw until the screw end is level with its top face and weld it to the screw all around on its underside, "
                     "keeping the weld clear of the flats. Grind the top flat, nut and screw end together, to bright metal. Do not paint or grease it.")
            S.append(f"**Head:** the head plate has no hole for the screw. Cut a {frac(dz.COLLAR_H)} in slice of {cp.label} pipe, square, scribe its outside circle on the center of the plate's underside "
                     f"and tack it there with {n} tacks {frac(Lt)} in long, {frac(leg)} in fillet, equally spaced. The head sits loose on the nut, the nut inside the collar.")
        elif j.rocker:
            r_ = j.rocker
            S.append("**Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around. Keep spatter off the threads.")
            S.append(f"**Half pipe:** cut the plain middle {frac(r_['len'])} in of a {r_['pipe'].label} x 6 in black nipple and split it lengthwise through its axis (cut-off wheel or band saw). Grind the cut edges flat. "
                     "Lay one half on the head plate's center line across the beam (the plate's short way), open side up, centered on the screw, and weld it with a flare-bevel weld along both sides.")
            S.append(f"**Bar:** cut the {frac(r_['bar_d'])} in round bar {frac(r_['len'])} in long, ends square. Lay it on the top plate's center line across its short way, centered, and weld it with a flare-bevel weld along both sides.")
            S.append(f"**End stops:** set the bar in the half pipe and weld the two tabs under the top plate, one at each end of the bar, each {frac(dz.ROCKER_STOP_GAP)} in clear of the half pipe's end, so the top plate cannot slide off across the beam.")
            S.append("**Seat:** clean scale and spatter off the bar and the inside of the half pipe so the bar turns freely. Leave them dry: no paint, no grease.")
        elif kind == "swivel":
            S.append("**Head:** weld the pipe cup to the center of the underside of the head plate; round the top of the screw with a grinder; the plate sits loose on it.")
        else:
            S.append("**Head:** center the head plate on the screw end, long side along the beam, tack, check square, weld all around." +
                     (f" Weld the two lugs on edge along the plate, {dr.frac(j.lugs[2])} in clear between them and square to it: a 2x cutoff with a shim each side makes the spacer." if j.lugs else "") + " Keep spatter off the threads with a wet rag or anti-spatter.")
        S.append("**Cap:** lower the screw into the pipe, seat the cap plate square on the pipe and weld all around.")
    elif j.post:
        S.append("**Foot:** stand the screw on the center of the base plate, check it is square both ways and weld all around.")
        S.append("**Socket:** weld four 1/4 x 4 flats into a box 3-5/8 in square inside, weld the box to the socket plate, and set it on the jacking nut over the screw.")
        if j.lag:
            S.append("**Top cap:** weld four 1/4 x 4 x 4 flats into the same size box under the 4 x 8 cap plate; fix it to the post top with one screw through each strap.")
        S.append("**Post:** cut the post to length (overall height less the foot), square both ends, and stand it in the socket over the screw.")
    S.append(f"**Welds:** {j.weld[1] if j.body else 'E7018'} 1/8 in stick in one pass, or E71T-11 flux core in two passes, to the sizes in the weld schedule. "
             "Clean mill scale to bright metal at every joint. Buy the rod and every welded nut in plain (black) finish. Do not weld galvanized or zinc-plated parts: "
             "if a plated part must be used, grind the plating off 1 in back from the joint and weld outdoors.")
    S.append("**Finish:** wire-brush, paint everything except the threads and the nut seat, and grease those with a moly EP grease (`docs/supplies.md`).")
    S.append("**Check before first use:** the screw turns freely through its travel; the head is square to the screw within 1/16 in across the plate; "
             "no weld has undercut or cracks. Then proof-load it once to 1.5 times the load it will carry, with cribbing beside it, and look again.")
    return S
