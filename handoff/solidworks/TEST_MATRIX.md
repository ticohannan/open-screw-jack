# Test matrix: each analysis here and the SolidWorks study that repeats it

Reference numbers are in `results/tables/` of this repo. "Ready" means the spec exists in `sw-parts/` and passes the
kit's offline checks; it still waits for the kit feature named. The last column stays empty in this repo: results of the SolidWorks studies are published under
[`solidworks/`](../../solidworks/README.md) (`studies/`, `comparison/`), stated for each jack; see [`LICENSING.md`](../../LICENSING.md).

This table is the plan as first written. The studies run since are listed with their results in [`solidworks/comparison/README.md`](../../solidworks/comparison/README.md); a row whose spec says "to write" and has no study there has not been run.

| Case here | What it shows | SolidWorks study | Spec | Waits for | Compare with | Tolerance | SolidWorks result |
|---|---|---|---|---|---|---|---|
| V1 | solver check: pipe cantilever | static + buckling | `sim/osj_v1_pipe_cantilever` | G1, G2 | tip 0.0806 in; buckling 36.76 kip (closed form), CalculiX within 0.5 % | 3 % | |
| F2 | cap plate stress under the nut | static | `sim/osj_c1_cap_plate` (after the C1 CalculiX run), same pattern for D1-A, D1-B, D3-A, D3-B | G1 | `fea_cap_plate.csv` | 20 % (different stub length; stress only) | |
| F6 | base plate round a recessed jacking nut (X1, X2) | static | `sim/osj_{x1,x2}_base_plate` | G1 | `fea_recess_base.csv` | 20 % (the reference nut is round; stress only) | |
| F6 welds | the two fillets round the recessed nut | static with the fillets modelled, or contact between nut and plate | to write | G1, G4 | hand value in `limit_states_all.csv` (one fillet counted) | 25 % | |
| F2 plastic | cap plate collapse load | nonlinear static | to write | G5 | `cap_plastic_curve_<design>.csv` | 15 % | |
| F3 | screw bending under off-axis load | static, two load cases | to write (D1-B head) | G1, G7 | 1,769 psi per kip axial; 5,862 psi per 100 lb sideways | 5 % | |
| F4 | plate bearing on pine | static, orthotropic wood | to write | G1, G6 (bonded); G4 (edges lifting) | `fea_plate_on_pine.csv` | 15 % | |
| F5 | whole-jack elastic buckling | buckling | `sim/osj_{d1b,d1d,d3b,m1f,c1,s1}_fused_buckling`; J1 to write | G2 | `fea_whole_jack_buckling.csv` | 10 % | |
| T1 | tall pipe jack buckling | buckling | to write (6 ft, 3 in pipe; same pattern as F5) | G2 | `tall_solid_check.csv` | 3 % | |
| L2 racking | sideways force against lean, tip-over | static with contact, large displacement | to write | G4, G5 | `racking_curves.json`, `stack_racking.csv` | 15 % of peak force; 1 degree on tip lean | |
| Tall with bow | column with initial bow and soft screw | nonlinear static or buckling with an imperfect shape | to write | G2, G5 | `mcilhenny_tall.csv`, `tall_braced.csv` (bow at load) | 10 % | |
| Geometry | parts and assemblies match the cut lists | mass properties, interference | `specs/*.json`, `*.asm.json` | nothing | `drafts/<part>/metrics.json`; weights in `designs.json` | 0.1 % volume; 3 % mass | |
| Hand checks | AISC and NDS limit states | none: no SolidWorks equivalent | | | `limit_states_all.csv` | | not applicable |
| Lag screws | withdrawal and yield-limit values | none | | | `docs/mcilhenny.md` section 6 | | not applicable |

## What only SolidWorks can add

- A second solver on the contact cases. The open-source solid models now have contact at the nut seat, the wood faces, cribs and lapped shores (`docs/solid_cases.md`); none of those has been repeated in SolidWorks.
- A second opinion on the cap-plate collapse load with a different solver and mesher.
- Drawings with weld symbols and a bill of materials tied to the native parts.
