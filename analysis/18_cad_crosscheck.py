# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 18 - The two open models of each jack, side by side
# Run from the repo root:  `python analysis/18_cad_crosscheck.py`   (after 00 and 14)
# Writes `docs/cad_crosscheck.md` and `results/tables/cad_crosscheck.csv`.
#
# Each design is drawn twice by open tools: the CadQuery model in `cad/` (from `osj/cad.py`) and the parametric
# part specs in `handoff/solidworks/sw-parts/specs/` (built offline with build123d; their volumes are in
# `drafts/<part>/metrics.json`). The specs are what SOLIDWORKS builds, so any difference here is a difference
# between the drawings and the parts being checked.

# %%
import sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import cadquery as cq
import pandas as pd
D = ROOT / "handoff/solidworks/sw-parts"
IN3 = 16387.064
KEYS = ["C1", "C1A", "S1", "X1", "X2", "J1"]

rows = []
for k in KEYS:
    asm = json.loads((D / "specs" / f"osj_{k.lower()}_asm.asm.json").read_text())
    parts = {c["part"]: json.loads((D / "drafts" / c["part"] / "metrics.json").read_text())["volume_mm3"] for c in asm["components"]}
    shp = cq.importers.importStep(str(ROOT / f"cad/step/{k}_jack_only.step")).val()
    solids = shp.Solids() if hasattr(shp, "Solids") else [shp]
    vc = sum(s.Volume() for s in solids) * IN3
    vs = sum(parts.values())
    rows.append({"design": k, "spec parts": len(parts), "CadQuery solids": len(solids),
                 "spec, mm3": round(vs), "CadQuery, mm3": round(vc), "difference, %": round(100 * (vc - vs) / vs, 2)})
tab = pd.DataFrame(rows)
tab.to_csv(ROOT / "results/tables/cad_crosscheck.csv", index=False)
print(tab.to_string(index=False))

# %%
NOTES = {
    "C1": "CadQuery has a welded stop nut on the screw's lower end; the spec has a 1/4 in round collar. Head plate lag holes are in the spec, not in CadQuery.",
    "C1A": "CadQuery has a hex stop nut on the screw end; the spec and the cut list have a round stop collar (there is no cheap Acme jam nut). Head lag holes as C1. The two loose Acme nuts are two solids in CadQuery and one 2-1/2 in hex in the spec; their volumes agree.",
    "S1": "As C1A.",
    "X1": "CadQuery cuts the base plate with a clearance hole round the nut (the weld gap); the spec fuses the nut into a hex hole, so it has the gap filled with steel.",
    "X2": "As X1.",
    "J1": "Close overall, but as C1: CadQuery and the cut list have a hex stop nut on the screw end, the spec a collar. The channel head, lugs and coupling nut agree.",
}
L = ["# The two open models of each jack", "",
     "Each design is drawn twice with open tools: the CadQuery model in `cad/` (used for the drawings and the solid finite-element models) "
     "and the parametric part specs in `handoff/solidworks/sw-parts/specs/` (built with build123d; these are the parts SOLIDWORKS builds). "
     "The table compares total steel volume, all parts of the jack together. Regenerate with `python analysis/18_cad_crosscheck.py`.", "",
     "| " + " | ".join(tab.columns) + " | What differs |", "|" + "---|" * (len(tab.columns) + 1)]
for _, r in tab.iterrows():
    L.append("| " + " | ".join(f"{v:,}" if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v) for v in r.values) + f" | {NOTES[r.design]} |")
L += ["", "## What to change", "",
      "- **Screw end: stop nut or collar.** The cut list (`osj/cutlist.py`) welds a hex nut on the lower end of an all-thread screw (C1, J1) and a round "
      "collar on an Acme screw (C1A, S1). The specs use a collar on every screw, and the CadQuery models a hex nut on every screw. Both should follow "
      "the cut list: the C1 and J1 specs get a nut, the C1A and S1 CadQuery models a collar. Nothing in the strength checks depends on it.",
      "- **Head plate lag holes.** The specs have them and the cut list calls for them; the CadQuery models should add them.",
      "- **Weld gap round the recessed nut (X1, X2).** The real plate has a clearance hole and a fillet weld; both open models bond the nut to the plate, "
      "the spec with no gap and CadQuery with an empty one. The finite-element base-plate checks use the bonded, no-gap form. A model of the weld itself would "
      "settle which is closer; until then the weld is checked by hand (`docs/low_clearance.md`).", ""]
(ROOT / "docs/cad_crosscheck.md").write_text("\n".join(L), encoding="utf-8")
print("wrote docs/cad_crosscheck.md")
