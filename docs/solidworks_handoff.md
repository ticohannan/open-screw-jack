# Repeating selected cases in SolidWorks

This stage has not been done. The notes below set it up so the SolidWorks results can be laid beside the
open-source ones case by case.

## Geometry

- Import `cad/step/<variant>_jack_only.step` (jack alone) or `cad/step/<variant>.step` (with the pad and beam).
  Units are inches. Each part comes in as a named body: `base_plate`, `body_pipe`, `cap_plate`, `jacking_nut`,
  `jack_bolt` or `jack_screw`, `head_plate`, and so on.
- Threads are plain cylinders at the major diameter. For stress work on the screw, cut it down to the root
  diameter listed in `results/tables/threads.csv` (0.847 in for 1 in-8 UNC, 1.050 in for 1-1/4 in-5 Acme),
  which is what the solid models here use.
- The parametric source is `osj/cad.py`; dimensions for every variant are in `osj/designs.py`. Native,
  feature-based SolidWorks parts are better rebuilt from those dimensions than converted from STEP.

## Materials

| Material | E | Poisson | Yield | Use |
|---|---|---|---|---|
| A36 plate | 29,000 ksi | 0.30 | 36 ksi | plates |
| A53 Gr B pipe | 29,000 ksi | 0.30 | 35 ksi | pipe |
| A307 / low-carbon rod | 29,000 ksi | 0.30 | 36 ksi (assumed) | screws |
| Southern Pine No.2, orthotropic | EL 1,400 ksi, ER 158 ksi, ET 109 ksi; GLR 115, GLT 113, GRT 18 ksi; Poisson LR 0.328, LT 0.292, RT 0.382 | | | blocks and beams, grain along the member |

## Cases to repeat, with the numbers to compare against

| Case here | SolidWorks study | Set-up | Compare with |
|---|---|---|---|
| V1 | Static, then Buckling | 2 in Schedule 40 pipe, 36 in, base fixed; 100 lb sideways at the top; then 1,000 lb axial | 0.0809 in tip deflection; 36.6 kip buckling load (`validation_solid_fe.csv`) |
| F2 | Static | Pipe stub fixed at the bottom, cap plate, nut bonded to the plate, 1,000 lb on the screw end | von Mises per kip and first-yield load per cap plate (`fea_cap_plate.csv`) |
| F2 plastic | Nonlinear static, von Mises plasticity (36 ksi yield, 58 ksi at 20 % strain) | Same model, load ramped | load-deflection curves (`cap_plastic_curve_<variant>.csv`) |
| F3 | Static | D1-B head with 4 in of screw exposed, 1,000 lb axial and 100 lb sideways as two load cases | 1,769 psi per kip axial; 5,862 psi per 100 lb sideways (`fea_screw_offaxis.csv`) |
| F4 | Static | Base plate bonded to an orthotropic pine block 12 x 12 x 3.5 in, 5,000 lb on the pipe | bearing stress under the pipe and at the plate edge (`fea_plate_on_pine.csv`) |
| F5 | Buckling | Whole jack, base plate fixed, 1,000 lb on the head plate, all contacts bonded | buckling loads in `fea_whole_jack_buckling.csv` |

Worth adding in SolidWorks because the open-source layer does not have it yet:

- F4 with no-penetration contact between plate and wood, to see the plate edges lift.
- A whole jack with no-penetration contact at the nut seat and at both wood faces, pushed sideways at the head,
  to compare with the stack model's sideways-resistance curves (`racking_curves.json`).

## Fixtures and loads that match the open-source runs

- "Fixed" here means all three translations held on the whole bottom face.
- Loads are uniform tractions on the top face with the stated resultant.
- Meshes here are second-order tetrahedra of 0.12 to 0.35 in; SolidWorks "curvature-based, high quality" at a
  similar size is the equivalent.
