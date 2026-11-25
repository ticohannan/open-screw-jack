Status: open
Kind: analysis
Study: osj_v1_pipe_cantilever
Part: sw-parts:osj_v1_pipe rev 1
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_v1_pipe_cantilever.md

# osj_v1_pipe_cantilever

## Why this analysis (the brief)
Purpose: explore
Benchmark from open-screw-jack: does a 36 in length of 2 in Schedule 40 pipe, fixed at the base, deflect and buckle as the closed forms say? The answer tells us whether SOLIDWORKS Simulation reproduces the open-source result before it is trusted for the cases the open-source tools cannot do.

## Load cases
- `side`: base fixed. 100 lbf sideways on the top face (444.82 N). Source: open-screw-jack `analysis/03_solid_fea.py`.
- `axial`: base fixed. 1,000 lbf down on the top face (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi).

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | disp_mm at tip | 2.046 | 3 % | P L^3 / (3 E I) = 0.0806 in with nominal wall (beam; shear adds about 1 %). CalculiX here: validation_solid_fe.csv |
| buck | blf mode 1 | 36.76 | 3 % | Euler fixed-free pi^2 E I / (2L)^2 = 36.8 kip for a 1 kip load. CalculiX here: validation_solid_fe.csv |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities.

## Revisions
- 2026-11-24: first version.
- 2026-11-25: regenerated; expected values recomputed.
