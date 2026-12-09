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
KEYS = ["C1", "C1A", "S1", "X1", "X2", "J1", "J1-C", "TC", "TS"]

rows = []
for k in KEYS:
    asm = json.loads((D / "specs" / f"osj_{k.lower().replace('-', '')}_asm.asm.json").read_text(encoding="utf-8"))
    parts = {c["part"]: json.loads((D / "drafts" / c["part"] / "metrics.json").read_text(encoding="utf-8"))["volume_mm3"] for c in asm["components"]}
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
    "C1": "Agree. Both now follow the cut list at the screw end: a hex stop nut on all-thread (until 2026-11-27 the spec had a round collar, +0.5 %).",
    "C1A": "Agree. Both now have a round stop collar on the Acme screw (until 2026-11-27 CadQuery had a hex nut, +2.2 %). The two loose Acme nuts are two solids in CadQuery and one 2-1/2 in hex in the spec.",
    "S1": "Agree, as C1A (was +2.5 %).",
    "X1": "Agree. The plate's round hole is filled with weld metal around the nut: the spec fuses the nut into a hex hole, CadQuery has the hole plus a weld-fill solid (until 2026-11-27 its gap was empty, -0.6 %). Neither model has the fillet beads top and bottom.",
    "X2": "As X1 (was -0.9 %).",
    "J1": "Agree, as C1. The channel head, lugs and coupling nut agree.",
    "J1-C": "Agree, as J1.",
    "TC": "The post, the foot with its screw and the nut agree part by part. CadQuery's socket and cap (each a plate and a length of square tube) are 4.8 % and 3.6 % lighter than the spec's; "
          "which of the two draws the tube differently has not been traced. Neither part is in a solid model.",
    "TS": "The screw with its plates agrees to 1 mm3 and the nuts to 0.7 %. CadQuery has the 5/8 in pin as a solid (24,509 mm3), which the spec assembly leaves out; "
          "that is 0.62 of the 0.74 %. The rest is in the two pipes.",
}
L = ["# The two open models of each jack", "",
     "Each design is drawn twice with open tools: the CadQuery model in `cad/` (used for the drawings and the solid finite-element models) "
     "and the parametric part specs in `handoff/solidworks/sw-parts/specs/` (built with build123d; these are the parts SOLIDWORKS builds). "
     "The table compares total steel volume, all parts of the jack together. Regenerate with `python analysis/18_cad_crosscheck.py`.", "",
     "| " + " | ".join(tab.columns) + " | What differs |", "|" + "---|" * (len(tab.columns) + 1)]
for _, r in tab.iterrows():
    L.append("| " + " | ".join(f"{v:,}" if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v) for v in r.values) + f" | {NOTES[r.design]} |")
L += ["", "## Not modeled", "",
      "- **Fillet beads around the recessed nut (X1, X2).** The plate's hole is drilled around the nut's corners, the nut is set through it and the gap is "
      "welded full and finished with a fillet top and bottom. Both models fill the gap; neither has the beads, which add a little steel and stiffen the "
      "corner where the plate's stress peaks, so the base-plate stresses here are a little high. The weld itself is checked by hand (`docs/low_clearance.md`).", ""]
(ROOT / "docs/cad_crosscheck.md").write_text("\n".join(L), encoding="utf-8")
print("wrote docs/cad_crosscheck.md")
