Status: open
Kind: analysis
Study: osj_x1_base_plate
Part: sw-parts:osj_x1_base rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_x1_base_plate.md

# osj_x1_base_plate

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F6 for design X1: stress in the base plate round the recessed jacking nut when the pad pushes up on the plate. The answer tells us whether SOLIDWORKS Simulation reproduces the open-source result before it is trusted for the cases the open-source tools cannot do.

## Load cases
- `pad`: nut held along its bore (the screw). 1,000 lbf spread over the underside of the plate (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi).

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | von_mises_mpa at plate | 28.19 | 15 % | CalculiX largest von Mises on the plate's top face per kip, nodes within 3 mm of the face's edges (plate edges, nut weld line) left out, finest mesh (results/tables/fea_recess_base_keepout.csv, case f6c; two meshes: [28.61, 28.19] MPa). For scale: 99.5th percentile over all plate nodes 32.9 MPa (f6), strip-cantilever hand value 2532 psi per kip. The reference model has a round nut across flats; this part has a hex. |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-25: first version.
