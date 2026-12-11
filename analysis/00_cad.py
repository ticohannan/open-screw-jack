# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 00 - CAD parts and assemblies for every variant
# Run from the repo root:  `python analysis/00_cad.py`
# Writes one STEP assembly per variant to `cad/step/` (opens directly in SolidWorks,
# FreeCAD, Onshape), a shaded render to `cad/img/`, and a cut list to `results/tables/bom.csv`.

# %%
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import pandas as pd
from osj import cad, designs as dz

STEP, IMG, TAB = ROOT / "cad/step", ROOT / "cad/img", ROOT / "results/tables"
for d in (STEP, IMG, TAB): d.mkdir(parents=True, exist_ok=True)
rows = []
for j in dz.VARIANTS + dz.TALL_VARIANTS + dz.LOOSE_VARIANTS + dz.ROCKER_VARIANTS:
    a = cad.assembly(j)
    a.save(str(STEP / f"{j.key}.step"))
    cad.assembly(j, context=False).save(str(STEP / f"{j.key}_jack_only.step"))
    cad.render(j, IMG / f"{j.key}.png")
    rows += cad.bom(j)
    print(j.key, "ok")
bom = pd.DataFrame(rows); bom.to_csv(TAB / "bom.csv", index=False)
print(bom.groupby("variant", sort=False).weight_lb.sum().round(1).to_string())
