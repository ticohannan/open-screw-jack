# The two open models of each jack

Each design is drawn twice with open tools: the CadQuery model in `cad/` (used for the drawings and the solid finite-element models) and the parametric part specs in `handoff/solidworks/sw-parts/specs/` (built with build123d; these are the parts SOLIDWORKS builds). The table compares total steel volume, all parts of the jack together. Regenerate with `python analysis/18_cad_crosscheck.py`.

| design | spec parts | CadQuery solids | spec, mm3 | CadQuery, mm3 | difference, % | What differs |
|---|---|---|---|---|---|---|
| C1 | 3 | 7 | 723,447 | 723,818 | 0.05 | Agree. Both now follow the cut list at the screw end: a hex stop nut on all-thread (until 2026-11-27 the spec had a round collar, +0.5 %). |
| C1A | 3 | 8 | 840,258 | 840,321 | 0.01 | Agree. Both now have a round stop collar on the Acme screw (until 2026-11-27 CadQuery had a hex nut, +2.2 %). The two loose Acme nuts are two solids in CadQuery and one 2-1/2 in hex in the spec. |
| S1 | 3 | 8 | 1,363,157 | 1,363,266 | 0.01 | Agree, as C1A (was +2.5 %). |
| X1 | 3 | 7 | 435,519 | 436,079 | 0.13 | Agree. The plate's round hole is filled with weld metal around the nut: the spec fuses the nut into a hex hole, CadQuery has the hole plus a weld-fill solid (until 2026-11-27 its gap was empty, -0.6 %). Neither model has the fillet beads top and bottom. |
| X2 | 3 | 8 | 1,118,024 | 1,118,939 | 0.08 | As X1 (was -0.9 %). |
| J1 | 3 | 9 | 514,542 | 514,800 | 0.05 | Agree, as C1. The channel head, lugs and coupling nut agree. |
| J1-C | 3 | 9 | 822,988 | 823,359 | 0.05 | Agree, as J1. |
| TC | 5 | 8 | 19,111,947 | 19,073,029 | -0.2 | The post, the foot with its screw and the nut agree part by part. CadQuery's socket and cap (each a plate and a length of square tube) are 4.8 % and 3.6 % lighter than the spec's; which of the two draws the tube differently has not been traced. Neither part is in a solid model. |
| TS | 4 | 11 | 3,985,002 | 4,014,535 | 0.74 | The screw with its plates agrees to 1 mm3 and the nuts to 0.7 %. CadQuery has the 5/8 in pin as a solid (24,509 mm3), which the spec assembly leaves out; that is 0.62 of the 0.74 %. The rest is in the two pipes. |

## Not modeled

- **Fillet beads around the recessed nut (X1, X2).** The plate's hole is drilled around the nut's corners, the nut is set through it and the gap is welded full and finished with a fillet top and bottom. Both models fill the gap; neither has the beads, which add a little steel and stiffen the corner where the plate's stress peaks, so the base-plate stresses here are a little high. The weld itself is checked by hand (`docs/low_clearance.md`).
