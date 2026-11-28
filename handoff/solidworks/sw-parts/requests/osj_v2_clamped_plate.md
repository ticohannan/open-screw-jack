Status: open
Kind: analysis
Study: osj_v2_clamped_plate
Part: sw-parts:osj_v2_disk rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_v2_clamped_plate.md

# osj_v2_clamped_plate

## Why this analysis (the brief)
Purpose: explore
Benchmark from open-screw-jack: a solid steel disc 7.5 in across and 3/8 in thick, rim clamped, uniform pressure on top. Centre deflection while elastic, and the pressure at which the centre deflects 3 times the elastic line (A36, bilinear). It is a second, independent analysis of the same case.

## Load cases
- `press`: rim fixed through the thickness (clamped). 100 psi on the top face, as a force spread by area (19651.6 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | disp_mm at centre | 0.058 | 5 % | CalculiX C3D10 (results/tables/fea_plate_benchmark.csv, case f9, mesh 0.085 in); thin-plate theory p a^4 / (64 D) = 0.0560 mm (shear adds a few percent at radius / thickness 10) |
| collapse | limit_load_n at centre | 231948.0 | 10 % | CalculiX, same model, A36 bilinear, centre deflection 3 times the elastic line: 1180 psi (mesh 0.085 in). Perfectly plastic Tresca plate, clamped: 11.26 M0 / a^2 = 1013 psi (Hopkins and Prager 1953), a lower figure because it has no hardening and no 3-times rule |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
