Status: open
Kind: analysis
Study: osj_c1_cap_plate
Part: sw-parts:osj_c1_body rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_c1_cap_plate.md

# osj_c1_cap_plate

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F2 for design C1: stress in the cap plate when the nut bears on it. It is a second, independent analysis of the same case.

## Load cases
- `seat`: underside of the base plate fixed. 1,000 lbf on the raised nut seat (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | von_mises_mpa at plate | 19.44 | 15 % | CalculiX largest von Mises on the plate's underside per kip, nodes within 3 mm of the face's edges (pipe junction, screw hole) left out, load on a 0.5 mm seat the nut's size (results/tables/fea_cap_plate_seat.csv, case f2d; 19.32 and 19.44 MPa on two meshes, so converged). Without the keep-out the maximum and the 99.5th percentile keep rising with the mesh (singular corners) and are not a fair comparison. Case f2's figures fuse the nut to the plate, which stiffens it, so they are not comparable either. The reference model has a 3 in pipe stub, so expect the same stress within the tolerance, not the same deflection |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
