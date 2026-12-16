# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Ties that hold a house sideways while it stands on jacks and cribs: a chain from the beam to a picket holdfast in
the ground, tightened with a ratchet binder (docs/tools/ties.md). The push comes from `osj/tools/wind.py`. ft, lb."""
import math

from osj.tools import wind as wd

CHAIN = dict(name='3/8 in Grade 43 chain with grab hooks', wll=5400.0)       # working load limit; the binder below is made for this chain [HF-BINDER]
BINDER = dict(name="ratchet load binder, Harbor Freight item 58529", wll=5400.0, take_up_in=29.13 - 22.83)   # [HF-BINDER]
HOLDFASTS = {      # pull each "can stand" in undisturbed loam, pickets driven 3 ft at 15 degrees away from the pull, 3 to 6 ft apart in line [NAVY-HOLDFAST]
    "1": dict(name="one picket", pull=700.0, pickets=1),
    "1-1-1": dict(name="three pickets in line, lashed head to foot", pull=1800.0, pickets=3),
    "3-2-1": dict(name="three, two and one pickets in line, lashed", pull=4000.0, pickets=6),
}
HOLDFAST_SF = 2.0          # on the manuals' "can stand a pull of about" figures, taken as what the ground gives way at
SAND_FACTOR = 0.5          # sand holds about half of ordinary soil [PICKET-SOIL]
PICKET = dict(d=1.0, length_ft=4.0, driven_ft=3.0, lean_deg=15.0)             # 1 in round steel, 4 ft long [PICKET-SOIL]
RUN_OVER_RISE = 3.0        # the holdfast at least this many times the beam's height away, so the tie is flat
TIE_SF = wd.SLIDE_SF       # on the wind's push, as on the wind page


def tie(beam_h_ft, run_ft, holdfast="1-1-1", soil_factor=1.0):
    """One tie from a beam beam_h_ft above the ground to a holdfast run_ft away: its angle, what it may pull, and the
    sideways hold and the downward load on the beam at that pull."""
    a = math.atan2(beam_h_ft, run_ft); hf = HOLDFASTS[holdfast]
    lim = {"the holdfast": hf["pull"] * soil_factor / HOLDFAST_SF, "the chain": CHAIN["wll"], "the binder": BINDER["wll"]}
    k = min(lim, key=lim.get); T = lim[k]
    return dict(holdfast=holdfast, angle_deg=math.degrees(a), length_ft=math.hypot(beam_h_ft, run_ft), pull_lb=T, governs=k,
                hold_lb=T * math.cos(a), down_lb=T * math.sin(a), limits=lim)


def ties_needed(h, length_ft, gust_mph, exposure, per_tie_lb):
    """Ties on each side of `length_ft` of eave wall of house `h` for a gust, with TIE_SF on the push and no help from friction."""
    f = wd.house_forces(h, gust_mph, exposure)
    return math.ceil(f["push_plf"] * length_ft * TIE_SF / per_tie_lb)
