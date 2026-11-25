# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Material, section and thread data used by every analysis layer.

Units: inch, pound-force, psi throughout.
Each constant carries a source tag that points at docs/bibliography.md.
Tags ending in '*' are standard-reference values that were NOT re-read from
the primary document during this work; treat them as "verify before relying".
"""
from dataclasses import dataclass
import math

E_STEEL = 29.0e6   # psi  [AISC360]*
NU_STEEL = 0.30

# --- steel grades: Fy, Fu in psi ------------------------------------------
STEEL = {
    "A53B":   dict(Fy=35e3, Fu=60e3, what="ASTM A53 Gr B pipe (Schedule 40 black pipe)", src="IRC-R407.3, AISC360*"),
    "A36":    dict(Fy=36e3, Fu=58e3, what="ASTM A36 plate / flat bar", src="AISC360*"),
    "A307":   dict(Fy=36e3, Fu=60e3, what="ASTM A307 Gr A bolt (hardware-store hex bolt); Fy assumed", src="AISC360*"),
    "LCROD":  dict(Fy=36e3, Fu=58e3, what="low-carbon all-thread rod (A36/A307 class)", src="assumed lower bound"),
    "F1554-55": dict(Fy=55e3, Fu=75e3, what="ASTM F1554 Gr 55 rod (used in ESR-5007 column)", src="ESR-5007"),
    "B7":     dict(Fy=105e3, Fu=125e3, what="ASTM A193 B7 alloy rod", src="ASTM A193*"),
    "ACME-LC": dict(Fy=36e3, Fu=58e3, what="carbon-steel Acme rod, taken at mild-steel lower bound", src="assumed lower bound"),
}

# --- Schedule 40 / 80 pipe, ASME B36.10 nominal OD and wall [B36.10]* --------
PIPE = {  # (nps, schedule): (OD, wall)
    ("3/4", 40): (1.050, 0.113), ("1", 40): (1.315, 0.133), ("1-1/4", 40): (1.660, 0.140),
    ("1-1/2", 40): (1.900, 0.145), ("2", 40): (2.375, 0.154), ("2-1/2", 40): (2.875, 0.203),
    ("3", 40): (3.500, 0.216), ("3-1/2", 40): (4.000, 0.226), ("4", 40): (4.500, 0.237),
    ("1", 80): (1.315, 0.179), ("1-1/4", 80): (1.660, 0.191), ("1-1/2", 80): (1.900, 0.200),
    ("2", 80): (2.375, 0.218),
}
DESIGN_WALL_FACTOR = 0.93  # AISC 360 B4.2 design wall for ERW pipe [AISC360]*


@dataclass(frozen=True)
class Pipe:
    nps: str
    sch: int = 40
    grade: str = "A53B"

    @property
    def OD(self): return PIPE[(self.nps, self.sch)][0]
    @property
    def t_nom(self): return PIPE[(self.nps, self.sch)][1]
    @property
    def t(self): return DESIGN_WALL_FACTOR * self.t_nom
    @property
    def ID(self): return self.OD - 2 * self.t_nom
    @property
    def A(self): return math.pi / 4 * (self.OD**2 - (self.OD - 2 * self.t)**2)
    @property
    def I(self): return math.pi / 64 * (self.OD**4 - (self.OD - 2 * self.t)**4)
    @property
    def r(self): return math.sqrt(self.I / self.A)
    @property
    def S(self): return self.I / (self.OD / 2)
    @property
    def Z(self): return (self.OD**3 - (self.OD - 2 * self.t)**3) / 6
    @property
    def Fy(self): return STEEL[self.grade]["Fy"]
    @property
    def Fu(self): return STEEL[self.grade]["Fu"]
    @property
    def label(self): return f'{self.nps}" Sch {self.sch}'


@dataclass(frozen=True)
class Thread:
    """Unified (60 deg) or General Purpose Acme (29 deg) external thread.

    UN geometry: ASME B1.1 basic profile*; Acme: ASME B1.5 basic profile*.
    """
    D: float          # major diameter, in
    tpi: float        # threads per inch
    form: str = "UN"  # "UN" or "ACME"
    minor: float = None  # measured or catalogue root diameter; None = basic profile

    @property
    def p(self): return 1.0 / self.tpi
    @property
    def d_pitch(self):
        return self.D - (0.649519 * self.p if self.form == "UN" else 0.5 * self.p)
    @property
    def d_minor(self):  # external thread root
        if self.minor:
            return self.minor
        return self.D - (1.226869 * self.p if self.form == "UN" else self.p)
    @property
    def d_minor_nut(self):  # internal thread minor diameter (shear plane of screw threads)
        return self.D - (1.082532 * self.p if self.form == "UN" else self.p)
    @property
    def A_t(self):  # tensile stress area (UN) or root area (Acme)
        if self.form == "UN":
            return math.pi / 4 * (self.D - 0.9743 * self.p)**2
        return math.pi / 4 * self.d_minor**2
    @property
    def A_root(self): return math.pi / 4 * self.d_minor**2
    @property
    def I_root(self): return math.pi / 64 * self.d_minor**4
    @property
    def r_root(self): return self.d_minor / 4
    @property
    def Z_root(self): return self.d_minor**3 / 6
    @property
    def S_root(self): return math.pi * self.d_minor**3 / 32
    @property
    def half_angle(self): return math.radians(30.0 if self.form == "UN" else 14.5)
    @property
    def h_contact(self):  # radial flank overlap
        return (0.541266 if self.form == "UN" else 0.5) * self.p
    @property
    def lead_angle(self): return math.atan(self.p / (math.pi * self.d_pitch))
    @property
    def label(self):
        from fractions import Fraction
        whole = int(self.D); frac = Fraction(self.D - whole).limit_denominator(16)
        s = (f"{whole}-{frac}" if whole and frac else (f"{whole}" if whole else f"{frac}"))
        return f'{s}"-{self.tpi:g} {"UNC" if self.form == "UN" else "Acme"}'


def nut_af(D, heavy=False):
    """Hex nut width across flats, ASME B18.2.2 proportions* (1.5 D; heavy 1.5 D + 1/8)."""
    return 1.5 * D + (0.125 if heavy else 0.0)


def nut_height(D, heavy=False):
    """Hex nut thickness, ASME B18.2.2 proportions* (~7/8 D; heavy ~1.0 D)."""
    return (1.0 if heavy else 0.875) * D


# --- Southern Pine reference design values, psi ------------------------------
# Source: SPIB/SFPA Southern Pine reference design values effective 2013-06-01
# (confirmed this session from southernpine.com Table 1) [SP-DV].
# 6x6 (timbers 5x5 and larger) from the same publication, Table 3, valid dry or wet [SP-DV].
WOOD = {
    "SP No.2 2x4/4x4": dict(Fc_perp=565., Fc=1450., E=1.4e6, Emin=510e3, src="SP-DV"),
    "SP No.2 2x6/4x6": dict(Fc_perp=565., Fc=1400., E=1.4e6, Emin=510e3, src="SP-DV"),
    "SP No.2 6x6":     dict(Fc_perp=375., Fc=525.,  E=1.2e6, Emin=440e3, src="SP-DV"),
    "DF-L No.1 4x4":   dict(Fc_perp=625., Fc=1500., E=1.7e6, Emin=620e3, CF=1.15, src="NDS-S 4A* (benchmark only)"),
}
CM_WET = dict(Fc_perp=0.67, Fc=0.80, E=0.90)   # NDS wet-service factors (MC > 19 %) [SP-DV]
# Ratio of mean clear-wood stress at 0.04 in deformation to the published design
# value (ASTM D245 adjustment as recalled*).  Used ONLY to estimate where real
# crushing becomes likely; never used to set an allowable.
FC_PERP_MEAN_FACTOR = 1.67
FC_PERP_COV = 0.28   # Wood Handbook Table 5-6 coefficient of variation* [WH]
# Elastic ratios for loblolly pine at ~12 % MC, Wood Handbook Table 5-1 [WH]
# (ET/EL, ER/EL, GLR/EL, GLT/EL, GRT/EL confirmed this session; Poisson ratios recalled*).
WOOD_ORTHO = dict(ET_EL=0.078, ER_EL=0.113, GLR_EL=0.082, GLT_EL=0.081, GRT_EL=0.013,
                  nuLR=0.328, nuLT=0.292, nuRT=0.382)
LUMBER = {  # nominal: dressed (b, d) in inches
    "2x4": (1.5, 3.5), "2x6": (1.5, 5.5), "4x4": (3.5, 3.5), "4x6": (3.5, 5.5), "6x6": (5.5, 5.5),
}


def E_perp(E_L):
    """Average across-grain modulus for unknown ring orientation."""
    return 0.5 * (WOOD_ORTHO["ET_EL"] + WOOD_ORTHO["ER_EL"]) * E_L


# --- welds --------------------------------------------------------------------
ELECTRODE = {
    "E6011": dict(FEXX=60e3, what="stick, deep penetration, all-position, tolerant of mill scale"),
    "E6013": dict(FEXX=60e3, what="stick, shallow penetration"),
    "E7018": dict(FEXX=70e3, what="stick, low hydrogen (keep dry)"),
    "E71T-11": dict(FEXX=70e3, what="self-shielded flux core, multi-pass, thickness-limited"),
}
