# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Site soil near the McIlhenny house: constants and conversions used by analysis/28_geotech.py.

The house is near Scott Street at I-45 (Gulf Freeway), Houston. The point below is the Scott Street exit of I-45
(OpenStreetMap, 1933 Scott Street), good to about 0.1 mi; it stands for the neighborhood, not one lot.
"""
import math

SITE_NAME = "Scott St at I-45 (McIlhenny house area)"
SITE_LAT, SITE_LON = 29.7365, -95.3460         # [OSM-NOM]
SITE_GROUND_ELEV_FT = 39.7                    # ground at the reference point, ft (NAVD88) [USGS-3DEP]
WATER_MI = 3.0            # upland water readings within this distance enter the water-table estimate
WATER_SINCE = 2000        # readings before this year are left out of it (old datums; Houston has subsided since)

# Texas State Plane, South Central zone (4204): NAD83 US survey feet for logs after about 1990, NAD27 for the 1977 study.
EPSG_NAD83_SC_FT = 2278
EPSG_NAD27_SC_FT = 32040

DEPTH_BINS_FT = [(0, 3), (3, 6), (6, 10), (10, 15), (15, 20), (20, 30)]
NEAR_MI = 1.5             # borings within this distance of the site form the "nearest" group
IDW_POWER = 2.0           # inverse-distance weighting power for the interpolated profile
FILL_MAX_FT = 2.0         # a boring with more fill than this is "fill", not natural ground
BAYOU_ELEV_FT = 33.0      # SH 35 natural ground is about El 36 ft; borings lower than this sit in the Brays Bayou / Kuhlman Gully low ground
FS_BEARING = 3.0          # factor of safety on the undrained bearing capacity of a small pad
NC_SURFACE = 5.14         # undrained bearing factor of a strip or pad at the surface (Prandtl); a square pad is 1.2 times that [SKEMPTON-1951]
PP_CAP_TSF = 4.5          # pocket penetrometer reads to 4.5 tsf; "4.5+" is a lower bound


def miles(lat1, lon1, lat2=SITE_LAT, lon2=SITE_LON):
    """Great-circle distance in miles."""
    p = math.radians
    a = math.sin(p(lat2 - lat1) / 2) ** 2 + math.cos(p(lat1)) * math.cos(p(lat2)) * math.sin(p(lon2 - lon1) / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(a)) / 1.609344


def su_from_deviator_psf(dev_psi):
    """Undrained shear strength from a UC/UU deviator stress at failure: half of it, psi to psf."""
    return dev_psi / 2.0 * 144.0


def su_from_pp_psf(pp_tsf):
    """Pocket penetrometer reads unconfined strength in tsf; Su is half of it."""
    return pp_tsf / 2.0 * 2000.0


def pad_allowable_psf(su_psf, nc=NC_SURFACE, fs=FS_BEARING):
    """Undrained allowable bearing of a pad on clay at the surface: Nc Su / FS (no embedment, no overburden)."""
    return nc * su_psf / fs


def ft(x, nd=1):
    return f"{x:.{nd}f} ft ({x * 0.3048:.{max(nd, 1)}f} m)"


def mi(x):
    return f"{x:.1f} mi ({x * 1.609344:.1f} km)"
