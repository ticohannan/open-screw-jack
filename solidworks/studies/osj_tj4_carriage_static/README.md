# osj_tj4_carriage_static

Reproduction of open-screw-jack case F20 (carriage model, supports as rated) for toe-jack carriage TJ4: the welded carriage as one solid, 1,000 lbf down on the toe's lip, the sleeve's bore held sideways over 0.5 in at each end and the seat plate's underside held vertically. Do the toe's movement and the toe and apron stresses match?

Study definition: [`handoff/solidworks/sw-parts/sim/osj_tj4_carriage_static/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_tj4_carriage_static/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 0.3484 mm (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (40,780 elements), 5.07 mm (121,988 elements)); 0.3481 mm (CalculiX).
- largest von Mises stress per 1,000 lbf on toe under, 3 mm from the face's edges left out: 12.76 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (40,780 elements), 5.07 mm (121,988 elements)); 12.8 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on apron front, 10 mm from the face's edges left out: 22.19 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (40,780 elements), 5.07 mm (121,988 elements)); 22.19 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
