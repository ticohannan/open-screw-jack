Status: open
Kind: analysis
Study: osj_c1a_fused_buckling
Part: sw-parts:osj_c1a_fused rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_c1a_fused_buckling.md

# osj_c1a_fused_buckling

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F5 for design C1A: elastic buckling load of the whole jack with every joint bonded, base fixed, head free. It is a second, independent analysis of the same case.

## Load cases
- `axial`: underside of the base plate fixed. 1,000 lbf spread over the head plate (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| buck | blf mode 1 | 115.2 | 10 % | CalculiX C3D10 solid model 115.2 kip; stepped beam model 118.7 kip (results/tables/fea_whole_jack_buckling.csv) |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
