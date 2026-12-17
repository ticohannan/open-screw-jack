# osj_j1_head_plate

Reproduction of open-screw-jack case F12 for design J1: bending stress in the head plate where it sits on the end of the screw.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_j1_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_j1_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 28.60 MPa (SOLIDWORKS Simulation, finest of these meshes: 2.6 mm (102,024 elements), 1.73 mm (320,332 elements)); 30.48 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 41.53 MPa (SOLIDWORKS Simulation, finest of these meshes: 2.6 mm (102,024 elements), 1.73 mm (320,332 elements)); 41.73 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
