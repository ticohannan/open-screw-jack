Status: open
Kind: analysis
Study: osj_c1_cap_collapse
Part: sw-parts:osj_c1_cap_stub rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_c1_cap_collapse.md

# osj_c1_cap_collapse

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F2e for design C1: plastic collapse of the cap plate with the nut loose, on a 3 in pipe stub. It is a second, independent analysis of the same case.

## Load cases
- `seat`: lower end of the pipe stub fixed. 1,000 lbf on the 0.5 mm nut seat, scaled by the load factor (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| collapse | limit_load_n at seat | 102398.0 | 10 % | CalculiX C3D10, elastic-plastic A36 plate, pipe stub and seat (the seat yields with the plate), load on the seat, collapse where the seat's deflection is 3 times the elastic line: 23,020 lbf (results/tables/fea_cap_collapse_seat.csv, case f2e). The CalculiX run follows one node near the seat's outer edge; this study takes the seat's largest deflection. Hand yield-line limits: 20,880 lbf (edge free to rotate), 41,750 lbf (edge clamped) |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
