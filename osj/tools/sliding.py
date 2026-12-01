# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Things that hold by friction: a wedge pair, the foot of a leaning post, a beam pushed along its pier."""
import math


def wedge_friction_needed(taper, side=0.0):
    """Friction a pair of folding wedges needs on its sloping joint so the load does not drive it apart. taper is
    rise over run (1:6 = 1/6); side is a sideways force along the joint's run as a share of the load."""
    return (taper + side) / (1 - side * taper)


def foot_friction_needed(angle_deg):
    """Friction needed under the foot of a post leaning at angle_deg from the ground and carrying load along its
    axis, with nothing else holding the foot: horizontal over vertical."""
    return 1.0 / math.tan(math.radians(angle_deg))


def post_forces(lift, angle_deg):
    """(force along the post, horizontal push) for a post at angle_deg from the ground that carries `lift` vertically."""
    a = math.radians(angle_deg)
    return lift / math.sin(a), lift / math.tan(a)


def slide_force(normal, mu):
    """Force to slide a piece carrying `normal` on a seat with friction mu."""
    return mu * normal
