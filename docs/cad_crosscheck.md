# The two open models of each jack

Each design is drawn twice with open tools: the CadQuery model in `cad/` (used for the drawings and the solid finite-element models) and the parametric part specs in `handoff/solidworks/sw-parts/specs/` (built with build123d; these are the parts SOLIDWORKS builds). The table compares total steel volume, all parts of the jack together. Regenerate with `python analysis/18_cad_crosscheck.py`.

| design | spec parts | CadQuery solids | spec, mm3 | CadQuery, mm3 | difference, % | What differs |
|---|---|---|---|---|---|---|
| C1 | 3 | 7 | 720,488 | 723,818 | 0.46 | CadQuery has a welded stop nut on the screw's lower end; the spec has a 1/4 in round collar. Head plate lag holes are in the spec, not in CadQuery. |
| C1A | 3 | 8 | 840,258 | 858,405 | 2.16 | CadQuery has a hex stop nut on the screw end; the spec and the cut list have a round stop collar (there is no cheap Acme jam nut). Head lag holes as C1. The two loose Acme nuts are two solids in CadQuery and one 2-1/2 in hex in the spec; their volumes agree. |
| S1 | 3 | 8 | 1,363,157 | 1,397,000 | 2.48 | As C1A. |
| X1 | 3 | 5 | 379,725 | 377,602 | -0.56 | CadQuery cuts the base plate with a clearance hole round the nut (the weld gap); the spec fuses the nut into a hex hole, so it has the gap filled with steel. |
| X2 | 3 | 6 | 1,092,567 | 1,082,604 | -0.91 | As X1. |
| J1 | 3 | 9 | 514,993 | 514,800 | -0.04 | Close overall, but as C1: CadQuery and the cut list have a hex stop nut on the screw end, the spec a collar. The channel head, lugs and coupling nut agree. |

## What to change

- **Screw end: stop nut or collar.** The cut list (`osj/cutlist.py`) welds a hex nut on the lower end of an all-thread screw (C1, J1) and a round collar on an Acme screw (C1A, S1). The specs use a collar on every screw, and the CadQuery models a hex nut on every screw. Both should follow the cut list: the C1 and J1 specs get a nut, the C1A and S1 CadQuery models a collar. Nothing in the strength checks depends on it.
- **Head plate lag holes.** The specs have them and the cut list calls for them; the CadQuery models should add them.
- **Weld gap round the recessed nut (X1, X2).** The real plate has a clearance hole and a fillet weld; both open models bond the nut to the plate, the spec with no gap and CadQuery with an empty one. The finite-element base-plate checks use the bonded, no-gap form. A model of the weld itself would settle which is closer; until then the weld is checked by hand (`docs/low_clearance.md`).
