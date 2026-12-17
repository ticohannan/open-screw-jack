# osj_x2_head_plate

Reproduction of open-screw-jack case F12 for design X2: bending stress in the head plate where it sits on the top of its wrench nut.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x2_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x2_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 10.02 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (36,115 elements), 3.33 mm (117,099 elements)); 9.81 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 8.84 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (36,115 elements), 3.33 mm (117,099 elements)); 8.85 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
