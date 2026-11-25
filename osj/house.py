# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Load take-down for a single-storey pier-and-beam house, and the wood pieces around a jack:
ground pads, spreader (header) boards and the beam between piers.  Units: ft and psf for the
take-down, in/lb/psi for the members.  Unit loads are estimates to be replaced by measurements."""
from dataclasses import dataclass, field
import math
from .data import WOOD, LUMBER
from . import checks as ck

FV = 175.0            # psi, Southern Pine shear parallel to grain, all grades [SP-DV]*
FB = {"2x4": 1100.0, "2x6": 1000.0, "2x8": 925.0, "2x10": 800.0, "2x12": 750.0, "4x4": 1100.0, "4x6": 1000.0, "6x6": 850.0}
#      2x4 and 4x4 confirmed [SP-DV]; the others recalled*
DRESSED = dict(LUMBER, **{"2x8": (1.5, 7.25), "2x10": (1.5, 9.25), "2x12": (1.5, 11.25)})
SOIL_PSF = 1500.0     # presumptive bearing, clay / sandy clay / silt, IRC Table R401.4.1*


@dataclass
class House:
    name: str = "McIlhenny house"
    width_ft: float = 24.0                 # eave wall to eave wall; one line of piers down the middle (the spine)
    pier_spacings_ft: tuple = (6.0, 8.0)
    perimeter_beam: str = "4x6"
    spine_beam: str = "6x6"
    wall_height_ft: float = 9.5            # assumed (1920 house); measure
    overhang_ft: float = 1.5               # assumed
    # unit loads, psf
    floor_dead: float = 10.0               # joists, plank floor  (estimate, as docs/methods.md)
    roof_dead: float = 10.0                # rafters, deck, one layer of shingles, on plan area (estimate)
    ceiling_dead: float = 5.0              # ceiling joists and board ceiling (estimate)
    wall_dead: float = 10.0                # per sq ft of wall: 2x4 studs, siding, board lining (estimate)
    partition_dead: float = 8.0            # interior bearing wall on the spine (estimate)
    contents: float = 10.0                 # furniture and stored goods left in during a lift (estimate)
    floor_live: float = 40.0               # IRC Table R301.5 [IRC-LOADS] (confirmed)
    roof_live: float = 20.0                # IRC roof live load, no snow [IRC-LOADS]*
    attic_live: float = 10.0               # IRC Table R301.5, attic without storage (confirmed)
    centre_wall: bool = True               # ceiling joists bear on a wall over the spine (assumed)

    def lines(self):
        """Line loads in lb/ft on each beam line: dict(name -> dict(dead, lift, design))."""
        half = self.width_ft / 2
        trib_floor_eave, trib_floor_spine = half / 2, half
        roof = self.roof_dead * (half + self.overhang_ft)
        ceil_e = self.ceiling_dead * (half / 2 if self.centre_wall else half)
        ceil_s = self.ceiling_dead * half if self.centre_wall else 0.0
        eave_d = roof + ceil_e + self.wall_dead * self.wall_height_ft + self.floor_dead * trib_floor_eave
        spine_d = self.floor_dead * trib_floor_spine + (self.partition_dead * self.wall_height_ft + ceil_s if self.centre_wall else 0.0)
        gable_d = self.wall_dead * (self.wall_height_ft + 3.0) + self.floor_dead * 0.67
        out = {}
        for nm, d, tf, lr, at in (("eave wall (perimeter 4x6)", eave_d, trib_floor_eave, self.roof_live * (half + self.overhang_ft),
                                   self.attic_live * (half / 2 if self.centre_wall else half)),
                                  ("spine (6x6)", spine_d, trib_floor_spine, 0.0, self.attic_live * half if self.centre_wall else 0.0),
                                  ("gable end wall (perimeter 4x6)", gable_d, 0.67, 0.0, 0.0)):
            lift = d + self.contents * tf
            design = d + 0.75 * (self.floor_live * tf + lr + at)        # ASD D + 0.75 L + 0.75 Lr
            out[nm] = dict(dead=d, lift=lift, design=max(design, d + self.floor_live * tf))
        return out

    def top_plate_line(self, with_wall=False):
        """lb/ft picked up when the eave wall's top plate is lifted (roof and ceiling; plus the wall if it is lifted too)."""
        half = self.width_ft / 2
        w = self.roof_dead * (half + self.overhang_ft) + self.ceiling_dead * (half / 2 if self.centre_wall else half)
        return w + (self.wall_dead * self.wall_height_ft if with_wall else 0.0)


def beam_lead_stiffness(size, span_ft, E):
    """Extra reaction, lb per inch, when one support of a continuous beam is raised ahead of its two
    neighbours (beam alone, neighbours staying in contact): 6 E I / s^3."""
    b, d = DRESSED[size]
    return 6 * E * b * d**3 / 12 / (span_ft * 12.0)**3


def beam_bending(size, span_ft, w_plf, continuous=True, CD=1.0):
    b, d = DRESSED[size]
    M = w_plf * span_ft**2 / (10.0 if continuous else 8.0) * 12.0
    fb = M / (b * d**2 / 6)
    return fb, FB[size] * CD


def pad_side_in(P, soil_psf=SOIL_PSF):
    return math.sqrt(P / soil_psf) * 12.0


def pad_overhang_limit(t, soil_psf=SOIL_PSF, Fb=900.0, flat=1.15):
    """Greatest distance (in) a board laid flat may run past the piece above it, along its grain,
    before bending or shear governs under uniform soil pressure."""
    q = soil_psf / 144.0
    bend = math.sqrt(2 * Fb * flat * (t**2 / 6) / q)
    shear = FV * (2.0 / 3.0) * t / q
    return min(bend, shear)


def spreader(size, flat, n_joists, spacing_in, P_total, head_len=6.0, CD=1.25, on_edge_width=1.5):
    """A header board under several joists with one jack at its centre.  size e.g. '4x6';
    flat=True lays the wide face against the joists.  Returns dict of utilisation ratios.
    Joist loads are taken equal; the board is a double cantilever from the jack head."""
    b0, d0 = DRESSED[size]
    b, d = (d0, b0) if flat else (b0, d0)             # b = width against the joists, d = depth in bending
    Pj = P_total / n_joists
    xs = [(i - (n_joists - 1) / 2) * spacing_in for i in range(n_joists)]
    M = sum(Pj * max(x - head_len / 2, 0.0) for x in xs if x > 0)
    V = sum(Pj for x in xs if x > head_len / 2 + d)                 # loads within d of the support face are not counted (NDS 3.4.3.1*)
    fb, fv = M / (b * d**2 / 6), 1.5 * V / (b * d)
    Fb = FB[size] * CD * (1.1 if flat and size.startswith("2x") else 1.0)
    grade = "SP No.2 6x6" if size == "6x6" else "SP No.2 2x4/4x4"
    fcp = WOOD[grade]["Fc_perp"]
    brg_joist = Pj / (on_edge_width * b * fcp * ck.bearing_area_factor(on_edge_width))
    brg_head = P_total / (min(b, 4.0) * head_len * fcp * ck.bearing_area_factor(head_len))
    E = WOOD[grade]["E"]
    a = max(xs) - head_len / 2
    defl = Pj * a**3 / (3 * E * b * d**3 / 12) if a > 0 else 0.0     # outer joist only, cantilever (indicative)
    return dict(bending=fb / Fb, shear=fv / (FV * CD), bearing_under_joist=brg_joist, bearing_on_head=brg_head,
                tip_deflection_in=defl, M_inlb=M)


def spreader_capacity(size, flat, n_joists, spacing_in, head_len=6.0):
    """Largest total load for which every ratio is at or below 1."""
    r = spreader(size, flat, n_joists, spacing_in, 1000.0, head_len)
    worst = max(r["bending"], r["shear"], r["bearing_under_joist"], r["bearing_on_head"])
    which = max(("bending", "shear", "bearing_under_joist", "bearing_on_head"), key=lambda k: r[k])
    return 1000.0 / worst, which


def joist_prop(size, spacing_in, span_ft, psf, sag_in=0.0, E=1.4e6):
    """Force (lb) on one jack under the middle of a simply supported joist: 5/8 of the load on the joist brings it
    back to level, plus 48 E I / L^3 for every inch it is pushed past that (taking out a set sag).  Returns (level, per_inch, total)."""
    b, d = DRESSED[size]
    L = span_ft * 12.0
    w = psf * spacing_in / 12.0 / 12.0                 # lb per inch of joist
    level = 0.625 * w * L
    per_in = 48 * E * (b * d**3 / 12) / L**3
    return level, per_in, level + per_in * sag_in


def joist_stress_at_prop(size, span_ft, P):
    """Bending stress (psi) in a joist from a point force P at midspan acting alone (pushing a set sag out)."""
    b, d = DRESSED[size]
    return P * span_ft * 12.0 / 4 / (b * d**2 / 6)
