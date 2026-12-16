Status: open
Kind: analysis
Study: osj_j1c_head_plate
Part: sw-parts:osj_j1c_head_stub rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_j1c_head_plate.md

# osj_j1c_head_plate

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F12 for design J1-C: bending stress in the head plate where it sits on the end of the screw. It is a second, independent analysis of the same case.

## Load cases
- `bearing`: lower end of the stub (screw, or the nut for a loose head) fixed. 1,000 lbf spread over the 0.5 mm bearing pad (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | von_mises_mpa at under | 11.12 | 15 % | CalculiX C3D10, elastic, 1,000 lbf: largest von Mises on the plate's underside, nodes within 3 mm of the face's edges left out (results/tables/fea_head_plate.csv, case f12, plate mesh 0.0625 in). Hand strip value for scale: 40.3 MPa (an average across the plate's width) |
| static | von_mises_mpa at top | 14.73 | 15 % | CalculiX C3D10, elastic, 1,000 lbf: largest von Mises on the pad's top, nodes within 3 mm of the face's edges left out (results/tables/fea_head_plate.csv, case f12, plate mesh 0.0625 in). Hand strip value for scale: 40.3 MPa (an average across the plate's width) |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
