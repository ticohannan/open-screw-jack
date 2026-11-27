# The two open models of each jack

Each design is drawn twice with open tools: the CadQuery model in `cad/` (used for the drawings and the solid finite-element models) and the parametric part specs in `handoff/solidworks/sw-parts/specs/` (built with build123d; these are the parts SOLIDWORKS builds). The table compares total steel volume, all parts of the jack together. Regenerate with `python analysis/18_cad_crosscheck.py`.

| design | spec parts | CadQuery solids | spec, mm3 | CadQuery, mm3 | difference, % | What differs |
|---|---|---|---|---|---|---|
| C1 | 3 | 7 | 723,447 | 723,818 | 0.05 | Agree. Both now follow the cut list at the screw end: a hex stop nut on all-thread (until 2026-11-27 the spec had a round collar, +0.5 %). |
| C1A | 3 | 8 | 840,258 | 840,321 | 0.01 | Agree. Both now have a round stop collar on the Acme screw (until 2026-11-27 CadQuery had a hex nut, +2.2 %). The two loose Acme nuts are two solids in CadQuery and one 2-1/2 in hex in the spec. |
| S1 | 3 | 8 | 1,363,157 | 1,363,266 | 0.01 | Agree, as C1A (was +2.5 %). |
| X1 | 3 | 5 | 379,725 | 377,602 | -0.56 | CadQuery cuts the base plate with a clearance hole round the nut (the weld gap); the spec fuses the nut into a hex hole, so the gap is steel. |
| X2 | 3 | 6 | 1,092,567 | 1,082,604 | -0.91 | As X1. |
| J1 | 3 | 9 | 514,542 | 514,800 | 0.05 | Agree, as C1. The channel head, lugs and coupling nut agree. |

## What to change

- **Weld gap round the recessed nut (X1, X2).** The real plate has a clearance hole and a fillet weld; both open models bond the nut to the plate, the spec with no gap and CadQuery with an empty one. The finite-element base-plate checks use the bonded, no-gap form. A model of the weld itself would settle which is closer; until then the weld is checked by hand (`docs/low_clearance.md`).
