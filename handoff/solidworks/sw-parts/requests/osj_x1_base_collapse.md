Status: open
Kind: analysis
Study: osj_x1_base_collapse
Part: sw-parts:osj_x1_base_sim rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_x1_base_collapse.md

# osj_x1_base_collapse

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F6e for design X1: plastic collapse of the base plate round the recessed nut when the pad pushes up on the plate. It is a second, independent analysis of the same case.

## Load cases
- `pad`: nut held along its bore (the screw). 1,000 lbf on the plate's underside, scaled by the load factor (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| collapse | limit_load_n at corner | 84294.0 | 10 % | CalculiX C3D10, plate and nut elastic-plastic A36 (one body), a top corner's deflection 3 times the elastic line: 18,950 lbf at mesh factor 2.5 (results/tables/fea_recess_base_collapse.csv, case f6e; all meshes: [20070, 19360, 19050, 18950] lbf). First local yield by the elastic run: 36 ksi over the keep-out stress, about 9,960 lbf |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-25: first version.
