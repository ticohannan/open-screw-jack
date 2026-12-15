# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Soil cases every tool is checked on: what the ground under a pad, a crib, a carriage or a raker's sole allows, and
what a pier next to a lift can hold.

Two kinds of case:
- North America: the building code's presumptive values, used where nothing is known about the soil [IRC-SOIL].
- Houston: allowable pad pressure from the borings near the McIlhenny house and the University of Houston
  (`analysis/28_geotech.py`, undrained strength, Nc = 5.14, factor of safety 3), the weakest band in the top 6 ft
  where pads and their pressure bulbs sit: typical (weighted median), worst (10th percentile of the upland clay) and
  bayou or gully edge.

A soil case is a pressure limit for a pad sized by load. Expansive clay moves with water whatever the load; that
movement is set out on `docs/geotech.md` and is a reason to re-check a lift over days, not a bearing limit.
"""
import math
import pathlib
from dataclasses import dataclass

import pandas as pd

from osj import house, geotech as gt

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROFILE = ROOT / "results/tables/geotech_expected_profile.csv"
PAD_BANDS = ("0-3", "3-6")             # depth bands a pad and its pressure bulb sit in

# Presumptive values, IRC Table R401.4.1 [IRC-SOIL]
IRC_SAND = 2000.0                      # psf, sand, silty sand, clayey sand, silty gravel, clayey gravel
IRC_CLAY = house.SOIL_PSF              # psf, clay, sandy clay, silty clay, clayey silt, silt, sandy silt


@dataclass(frozen=True)
class Soil:
    key: str
    name: str
    q_psf: float          # allowable pressure under a pad
    region: str           # "North America" or "Houston"
    basis: str


def _houston():
    if not PROFILE.exists():
        raise FileNotFoundError(f"{PROFILE.relative_to(ROOT)} is written by analysis/28_geotech.py; run it first")
    d = pd.read_csv(PROFILE)
    d = d[d.depth.astype(str).isin(PAD_BANDS)]
    return float(d.q_allow_typ_psf.min()), float(d.q_allow_worst_psf.min()), float(d.q_allow_bayou_psf.min())


def soils():
    """The soil cases, firmest first."""
    typ, worst, bay = _houston()
    fs = f"Su x {gt.NC_SURFACE:g} / {gt.FS_BEARING:g}, weakest band of the top 6 ft"
    return [Soil("sand", "sand or gravelly soil (code value)", IRC_SAND, "North America", "IRC Table R401.4.1, presumptive"),
            Soil("clay", "clay or silt (code value)", IRC_CLAY, "North America", "IRC Table R401.4.1, presumptive; the value the repo's pads are sized for"),
            Soil("hou_typ", "Houston upland clay, typical", typ, "Houston", f"borings near the McIlhenny house and UH, weighted median; {fs}"),
            Soil("hou_worst", "Houston upland clay, worst", worst, "Houston", f"10th percentile of the upland clay; {fs}"),
            Soil("hou_bayou", "Houston bayou or gully edge", bay, "Houston", f"Brays and Buffalo Bayou and Kuhlman Gully low ground, 10th percentile; {fs}")]


def by_key():
    return {s.key: s for s in soils()}


def strip_limit(q_psf, width_in, length_in, ecc_in=0.0):
    """lb a rectangular bearing area can carry when its resultant is ecc_in off center along its length:
    the pressure taken uniform over the length less twice the offset (Meyerhof's effective area)."""
    return q_psf * width_in * max(length_in - 2 * abs(ecc_in), 0.0) / 144.0


def square_side_in(P, q_psf):
    """in, side of a square pad that holds P at q_psf."""
    return math.sqrt(P / q_psf) * 12.0
