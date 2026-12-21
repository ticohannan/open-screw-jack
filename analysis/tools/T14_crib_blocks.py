# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T14 - Cribs pushed sideways as rigid pieces on bearing strips
# Run from the repo root:  `python analysis/tools/T14_crib_blocks.py`  (before `T04_cribs.py`, which prints its table)
# Writes `results/tools/crib_block_push.csv` and `results/tools/crib_block_curves.csv`.
#
# A second method beside the solid pushes of case f17 (`analysis/03_solid_fea.py`). The solid pushes of the long cribs
# stop where the windward crossings unload, so they say nothing past that point. Here every piece is a rigid body in the
# plane of the push and every crossing a strip of springs that only push, with friction (`osj/tools/cribs.py`,
# `block_push`). The model has a few dozen unknowns, so it runs through the unloading and on to its peak. It is run
# three times: with elastic strips (to compare with the solid pushes, whose wood is elastic), with strips that crush at the
# mean crushing stress of wet lumber, and with those strips under the load the build table allows instead of the pushes' load. Set `OSJ_T14_CRIBS=shortx4` for one crib (about a minute on a laptop).

# %%
import sys, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import numpy as np, pandas as pd
from osj import kit
from osj.data import WOOD, CM_WET, FC_PERP_MEAN_FACTOR
from osj.tools import cribs as cb
TAB = ROOT / "results/tools"
P_PUSH = 6080.0                                                      # lb, the load of the solid pushes
ONLY = [v for v in os.environ.get("OSJ_T14_STRIPS", "").split(";") if v]   # e.g. "crushing, at the load allowed": that variant only, the other rows kept
CASES = os.environ.get("OSJ_T14_CRIBS", "shortx4,shortx8,shortx12,longx8,longx10,longx12").split(",")
TRAVEL = float(os.environ.get("OSJ_T14_TRAVEL", "1.0"))              # in
FC_CRUSH = WOOD["SP No.2 2x4/4x4"]["Fc_perp"] * CM_WET["Fc_perp"] * FC_PERP_MEAN_FACTOR   # psi, where wet lumber crushes on average (never an allowable)

# %%
rows, curves = [], []
for cs in CASES:
    name, n = cs.split("x"); n = int(n); cr = kit.CRIBS[name]; top = cb.needs_top_layer(cr)
    H = (n + (1 if top else 0)) * cr.layer_t; cc = (cr.usable_width - cr.layer_t) / 2
    P_ALLOW = round(cr.capacity / 4 / cb.hardest_crossing_share(cr, n, top))                 # lb, the load the build table allows (2 deg out of level)
    for strips, fc, P in (("elastic", None, P_PUSH), ("crushing", FC_CRUSH, P_PUSH), (cb.BLOCK_AT_ALLOWED, FC_CRUSH, P_ALLOW)):
        if ONLY and strips not in ONLY:
            continue
        a = np.array(cb.block_push(cr, n, P, TRAVEL, fc=fc, top_layer=top, steps=40))
        if not len(a):
            rows.append(dict(crib=cr.name, layers=n, strips=strips, load_lb=P, ran_to_in=0.0)); continue
        off = a[a[:, 2] < 1e-4]; i = int(a[:, 1].argmax())
        rows.append(dict(crib=cr.name, layers=n, strips=strips, load_lb=P, crush_psi=round(fc) if fc else float("nan"), ran_to_in=round(float(a[-1, 0]), 3),
                         hand_unload_share=round(cc / H, 3), hand_tip_share=round((cc + cr.layer_t / 2) / H, 3),
                         onset_share=round(float(off[0, 1]), 3) if len(off) else float("nan"), onset_travel_in=round(float(off[0, 0]), 3) if len(off) else float("nan"),
                         peak_share=round(float(a[i, 1]), 3), peak_travel_in=round(float(a[i, 0]), 3), peak_at_end=bool(i == len(a) - 1),
                         gain_past_onset=round(float(a[i, 1] / off[0, 1] - 1), 3) if len(off) else float("nan")))
        print(rows[-1], flush=True)
        for t_, s_, w_ in a[:: max(1, len(a) // 60)]:
            curves.append(dict(crib=cr.name, layers=n, strips=strips, travel_in=round(float(t_), 4), side_share=round(float(s_), 4), windward_base_share=round(float(w_), 4)))
new = pd.DataFrame(rows); old = pd.read_csv(TAB / "crib_block_push.csv") if (TAB / "crib_block_push.csv").exists() else pd.DataFrame()
if len(old):                                                         # one crib rerun keeps the other cribs' rows
    k = ["crib", "layers", "strips"]; old = old[~old.set_index(k).index.isin(new.set_index(k).index)]
    new = pd.concat([old, new], ignore_index=True).sort_values(k, kind="stable")
    cv = pd.read_csv(TAB / "crib_block_curves.csv"); cn = pd.DataFrame(curves); cv = cv[~cv.set_index(k).index.isin(cn.set_index(k).index)]
    curves = pd.concat([cv, cn], ignore_index=True).sort_values(k, kind="stable")
new.to_csv(TAB / "crib_block_push.csv", index=False); pd.DataFrame(curves).to_csv(TAB / "crib_block_curves.csv", index=False)
print(new.to_string(index=False))
