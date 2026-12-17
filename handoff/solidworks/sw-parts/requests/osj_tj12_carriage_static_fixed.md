Status: open
Kind: analysis
Study: osj_tj12_carriage_static_fixed
Part: sw-parts:osj_tj12_carriage rev 1
Requested: 2026-12-17 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_tj12_carriage_static_fixed.md

# osj_tj12_carriage_static_fixed

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F20 (carriage model, fixed-support variant) for toe-jack carriage TJ12: the welded carriage as one solid, 1,000 lbf down on the toe's lip, the sleeve's bore fixed over 0.5 in at each end and the seat plate's underside fixed. Do the toe's movement and the toe and apron stresses match? It is a second, independent analysis of the same case.

## Load cases
- `toe_load`: the sleeve's two end bands, where it bears on the mast, fixed (the published model holds them sideways only; the runner applies fixed supports only); the seat plate's underside, where the ram bears, fixed (published model: held vertically only). 1,000 lbf from the beam on the toe's lip, on the footprint pad (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | disp_mm at toe_end | 0.468 | 10 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004 and OSJ_F20_FIXALL=1, mesh 0.15 in, 347,391 nodes): largest movement of the toe plate's end face |
| static | von_mises_mpa at toe_under | 15.62 | 15 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004 and OSJ_F20_FIXALL=1, mesh 0.15 in, 347,391 nodes): largest von Mises on the toe plate's underside, nodes within 3 mm of its edges left out; 15.40 MPa at 0.2 in) |
| static | von_mises_mpa at apron_front | 26.6 | 15 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004 and OSJ_F20_FIXALL=1, mesh 0.15 in, 347,391 nodes): largest von Mises on the apron's front face, nodes within 10 mm of its edges left out (the corner with the toe plate is a re-entrant corner); 26.53 MPa at 0.2 in) |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` The runner applies fixed supports only (sw-claude-kit KNOWN_ISSUES 2026-12-17): this study uses `fixed` and the CalculiX numbers are for the same fixed model.

## Revisions
- 2026-12-17: first version.
