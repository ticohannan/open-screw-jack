Status: open
Kind: analysis
Study: osj_tj12_carriage_static
Part: sw-parts:osj_tj12_carriage rev 1
Requested: 2026-12-21 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_tj12_carriage_static.md

# osj_tj12_carriage_static

## Why this analysis (the brief)
Purpose: explore
Reproduction of open-screw-jack case F20 (carriage model, supports as rated) for toe-jack carriage TJ12: the welded carriage as one solid, 1,000 lbf down on the toe's lip, the sleeve's bore held sideways over 0.5 in at each end and the seat plate's underside held vertically. Do the toe's movement and the toe and apron stresses match? It is a second, independent analysis of the same case.

## Load cases
- `toe_load`: the sleeve's two end bands, where it bears on the mast: held sideways, free along the mast; the seat plate's underside, where the ram bears: held vertically only. 1,000 lbf from the beam on the toe's lip, on the footprint pad (4448.2 N). Source: open-screw-jack `analysis/03_solid_fea.py`.

## Material
Custom, linear isotropic: E 199,948 MPa, Poisson 0.30, density 7,850 kg/m³, yield 248.2 MPa. Source: open-screw-jack osj/data.py: E 29,000 ksi, yield 36 ksi (A36 plate; A53-B pipe is 35 ksi); plastic_point: bilinear hardening to 58 ksi (A36 minimum tensile) at 20 % strain, as osj/fea.py STEEL_PL.

## Acceptance (check / size)
None: this is a reproduction, not a design check. Compare with:

| Study | Quantity | Expected | Tolerance | Where the number comes from |
|---|---|---|---|---|
| static | disp_mm at toe_end | 0.4852 | 10 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004, mesh 0.2 in, 173,245 nodes): largest movement of the toe plate's end face |
| static | von_mises_mpa at toe_under | 15.4 | 15 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004, mesh 0.2 in, 173,245 nodes): largest von Mises on the toe plate's underside, nodes within 3 mm of its edges left out; 15.02 MPa at 0.3 in) |
| static | von_mises_mpa at apron_front | 26.54 | 15 % | CalculiX C3D10, elastic, 1,000 lbf on the footprint (results/tables/fea_toe_carriage_faces.csv, case f20 with OSJ_F20_RELIEF=0.004, mesh 0.2 in, 173,245 nodes): largest von Mises on the apron's front face, nodes within 10 mm of its edges left out; 26.46 MPa at 0.3 in) |

## Report
Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.

## Open questions
- `non-blocking` This study holds faces in some directions only (`displacement` supports). It needs a runner that applies them (sw-claude-kit `docs/plans/simulation_supports.md`); run with fixed supports it returns the numbers of the `_fixed` study, about 4 % less movement at the toe's end, and that is not a result for this study.

## Revisions
- 2026-12-21: first version.
