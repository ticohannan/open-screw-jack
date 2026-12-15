# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""The wood that goes with a jack on site: pads, packers and cribs, defined once.

Every page that tells someone to use a pad, a packer or a crib takes its sizes and its checks from here
(docs/site_kit.md is written from this module by analysis/19_site_kit.py).

Lumber is ground-contact pressure-treated Southern Pine No.2, sold over the counter in Houston [HD-PT].
Treated lumber is sold wet, so the wet-service factor is applied to bearing across the grain.
"""
from __future__ import annotations
import math
from dataclasses import dataclass, field
from .data import WOOD, CM_WET
from . import house

ACTUAL = {"2x4": (1.5, 3.5), "2x6": (1.5, 5.5), "2x8": (1.5, 7.25), "2x12": (1.5, 11.25), "4x4": (3.5, 3.5)}   # nominal -> actual t, w (in)
GRADE = "SP No.2 2x4/4x4"
FC_PERP_WET = WOOD[GRADE]["Fc_perp"] * CM_WET["Fc_perp"]       # psi, bearing across the grain, wet service
DEMAND_WORK = 3040.0      # lb, the worked example's pier load (docs/mcilhenny.md)
DEMAND_BRACED = 6080.0    # lb, twice that: the braced demand of docs/low_clearance.md
SHIM = 0.25               # in, plywood shim
MAX_LOOSE_SHIMS = 3       # project rule: more than 3/4 in of loose shims is replaced by a 2x flat
CRIB_OVERHANG = 4.0       # in, each end of each crib piece past the piece it crosses [CRIB]
CRIB_HEIGHT_RATIO = 3.0   # crib height / usable width [CRIB]


# ---- units: imperial first, metric in parentheses ----
def _frac(x):
    from .drawings import frac
    return frac(x)


def inch(x, nd=0):
    """24 -> '24 in (610 mm)'; 1.5 -> '1-1/2 in (38 mm)'."""
    return f"{_frac(x)} in ({x * 25.4:.{nd}f} mm)"


def lbf(x):
    """6080 -> '6,080 lb (27.0 kN)'."""
    return f"{x:,.0f} lb ({x * 4.448222 / 1000:.1f} kN)"


def psf(x):
    return f"{x:,.0f} psf ({x * 0.04788026:.0f} kPa)"


def psi(x):
    return f"{x:,.0f} psi ({x * 0.006894757:.2f} MPa)"


@dataclass
class Layer:
    size: str          # nominal lumber size
    length: float      # in
    n: int = 1         # pieces side by side
    grain: str = "across the beam"

    @property
    def t(self): return ACTUAL[self.size][0]
    @property
    def width(self): return self.n * ACTUAL[self.size][1]


@dataclass
class Pad:
    key: str
    name: str
    layers: list       # top first
    use: str = ""

    @property
    def t(self): return sum(l.t for l in self.layers)

    def footprint(self, plate):
        """Bearing area on the soil (in, in) under a square base plate of side `plate`: each layer spreads the load
        along its own grain by house.pad_overhang_limit past the piece above, and over its full width."""
        a, b = plate, plate                       # a: along the top layer's grain; b: across it
        for i, l in enumerate(self.layers):
            ov = house.pad_overhang_limit(l.t)
            if i % 2 == 0:                        # grain along a
                a, b = min(l.length, a + 2 * ov), l.width
            else:                                 # grain along b; its boards lie side by side along a
                assert a >= 0.9 * l.width, "the layer above does not reach every board of this layer"
                a, b = l.width, min(l.length, b + 2 * ov)
        return a, b

    def soil_psf(self, P, plate, hole_d=0.0):
        a, b = self.footprint(plate)
        return P / (a * b - math.pi / 4 * hole_d**2) * 144.0


PAD_A = Pad("A", "single pad", [Layer("2x12", 24.0)],
            use="the lowest beams: 1-1/2 in thick, so pad and X1 together stand 3-1/2 in")
PAD_B = Pad("B", "double pad", [Layer("2x12", 24.0), Layer("2x12", 27.0, n=2, grain="along the beam")],
            use="wherever it fits: 3 in thick; under a 5 in gap its lower layer is bedded 1-1/2 in into the ground")
PAD_C = Pad("C", "soft-ground pad", [Layer("2x12", 24.0), Layer("2x12", 36.0, n=2, grain="along the beam"), Layer("2x12", 36.0, n=2)],
            use="soft clay (docs/soil.md): 4-1/2 in thick, 36 x 22-1/2 in on the ground; bed the lower two layers into the ground where the gap is small")
PADS = {"A": PAD_A, "B": PAD_B, "C": PAD_C}
PACKER = Layer("2x6", 8.0)       # flat between the head plate and the beam


@dataclass
class Crib:
    key: str
    name: str
    piece: str = "4x4"
    length: float = 18.0
    per_layer: int = 2
    base: Layer = field(default_factory=lambda: Layer("2x12", 18.0, n=2))
    use: str = ""

    @property
    def layer_t(self): return ACTUAL[self.piece][0]
    @property
    def contacts(self): return self.per_layer**2
    @property
    def contact_area(self): return ACTUAL[self.piece][1]**2
    @property
    def capacity(self):
        """lb: bearing across the grain at the points where the pieces cross, wet service, no bearing-area factor."""
        return self.contacts * self.contact_area * FC_PERP_WET
    @property
    def usable_width(self): return self.length - 2 * CRIB_OVERHANG
    @property
    def max_height(self): return CRIB_HEIGHT_RATIO * self.usable_width
    def base_soil_psf(self, P):
        return P / (self.base.width * self.base.length) * 144.0
    def height(self, layers):
        return self.base.t + layers * self.layer_t


CRIB_SHORT = Crib("short", "short crib", length=18.0, base=Layer("2x12", 18.0, n=2),
                  use="beside a jack in a crawl space; the standard one")
CRIB_LONG = Crib("long", "long crib", length=24.0, base=Layer("2x12", 24.0, n=2),
                 use="taller lifts where the ground has been cleared")
CRIBS = {"short": CRIB_SHORT, "long": CRIB_LONG}
