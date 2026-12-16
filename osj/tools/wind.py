# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Wind on a house while it stands on jacks and cribs, and what holds it sideways (docs/tools/wind.md).

Wind force by the directional method of ASCE 7 on the projected area of a low box with a gable roof [ASCE7-WIND],
at a gust speed the crew reads from the forecast. Resistance: friction where the beams sit, a support that rocks
before it slides, and rakers. ft, lb, psf, mph."""
import math

KD = 0.85                    # wind directionality factor, buildings [ASCE7-WIND]
G = 0.85                     # gust-effect factor, rigid building [ASCE7-WIND]
EXPOSURE = {"B": (7.0, 1200.0), "C": (9.5, 900.0)}   # alpha, zg (ft): B = town and suburb, C = open ground [ASCE7-WIND]
CP_WIND, CP_LEE = 0.8, 0.5   # windward wall; leeward wall (suction) for a building no longer along the wind than across it, the largest value [ASCE7-CP]
CP_ROOF_UP = 0.5             # mean uplift over the roof's plan, wind across the ridge: windward slope about 0.35 (25 deg, height/depth 0.5 to 1), leeward 0.6 [ASCE7-CP]
SHORT_FACTOR = 0.75          # on the basic wind speed for work lasting under six weeks [ASCE37]
ROOF_RISE_PER_FT = 0.5       # a 6-in-12 roof, assumed; measure
FLOOR_DEPTH_FT = 1.0         # joists and beam under the wall, which the wind also pushes on
BASIC_MPH = {"inland, at the edge of the hurricane-prone region": 115.0, "Houston": 139.0}   # basic wind speed, ordinary buildings [HOU-WIND]; read the site's own from the ASCE hazard tool
SLIDE_SF = 1.5               # wanted between what holds and the wind's push


def kz(exposure, z_ft=15.0):
    """Velocity pressure exposure coefficient at height z (not less than 15 ft) [ASCE7-WIND] Table 26.10-1 formula."""
    a, zg = EXPOSURE[exposure]
    return 2.01 * (max(z_ft, 15.0) / zg) ** (2.0 / a)


def q_psf(V_mph, exposure="B"):
    """Velocity pressure, psf, for a 3-second gust V at 33 ft: 0.00256 Kz Kd V^2 (flat ground, sea level)."""
    return 0.00256 * kz(exposure) * KD * V_mph**2


def house_forces(h, V_mph, exposure="B"):
    """Wind on house `h` (osj.house.House). Returns per foot of length for wind on the eave wall: push, the height
    it acts at above the beams, uplift; and the whole push on a gable end."""
    q = q_psf(V_mph, exposure); rise = ROOF_RISE_PER_FT * h.width_ft / 2
    tall = FLOOR_DEPTH_FT + h.wall_height_ft + rise
    p = q * G * (CP_WIND + CP_LEE)
    push = p * tall
    up = q * G * CP_ROOF_UP * (h.width_ft + 2 * h.overhang_ft)
    gable_area = h.width_ft * (FLOOR_DEPTH_FT + h.wall_height_ft) + 0.5 * h.width_ft * rise
    return dict(q=q, p=p, push_plf=push, arm_ft=tall / 2, uplift_plf=up, gable_lb=p * gable_area, tall_ft=tall)


def dead_plf(h):
    """Dead weight of the house per foot of its length (two eave lines and the spine)."""
    L = h.lines()
    return sum(v["dead"] * (2 if "eave" in k else 1) for k, v in L.items() if "gable" not in k)


def speed_for_share(h, share, exposure="B"):
    """Gust speed (mph) at which the push on the eave wall equals `share` of the weight left after uplift."""
    f1 = house_forces(h, 1.0, exposure)          # forces scale with V^2
    return math.sqrt(share * dead_plf(h) / (f1["push_plf"] + share * f1["uplift_plf"]))


def overturn_speed(h, exposure="B"):
    """Gust speed at which the windward beam line of the house unloads: push x its height and the uplift at mid width
    against the dead weight at mid width, about the leeward line."""
    f1 = house_forces(h, 1.0, exposure); half = h.width_ft / 2
    return math.sqrt(dead_plf(h) * half / (f1["push_plf"] * f1["arm_ft"] + f1["uplift_plf"] * half))


def rock_share(base_in, height_in):
    """Side force / load at which a free support (a jack on its plate, a crib) starts to rock about the edge of its base."""
    return (base_in / 2.0) / height_in
