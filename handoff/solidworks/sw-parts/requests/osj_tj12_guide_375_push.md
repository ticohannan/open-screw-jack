Status: open
Kind: analysis
Study: osj_tj12_guide_375_push
Part: sw-parts:osj_tj12_guide_375 rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_tj12_guide_375_push.md

# osj_tj12_guide_375_push

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F23 for toe-jack carriage TJ12: one swing guide (2 x 2 x 0.375 angle standing on its wing) pushed sideways by the apron's edge at full lift. It is a second, independent analysis of the same case.

## Load cases
- `push`: the wing's edge that is welded to the base plate, fixed. 1,000 lbf from the apron's edge, on the top 1 in of the leg, the apron's thickness wide (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | disp_mm at top | 0.4999 | 10 % | CalculiX C3D10, elastic, 1,000 lbf: largest movement of the guide's top face (results/tables/fea_toe_guides_faces.csv, case f23, mesh 0.04 in, 251,888 nodes) |
| static | von_mises_mpa at back | 132.3 | 15 % | CalculiX, same run: largest von Mises on the outer face of the pushed leg, nodes within 3 mm of the face's edges left out (128.7 MPa at the next coarser mesh). Hand value for scale: 1,000 lbf x 5 in over the angle's section modulus = 98 MPa at the foot |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
