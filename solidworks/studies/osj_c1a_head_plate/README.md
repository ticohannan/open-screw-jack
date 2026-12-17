# osj_c1a_head_plate

Reproduction of open-screw-jack case F12 for design C1A: bending stress in the head plate where it sits on the end of the screw.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_c1a_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_c1a_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 22.85 MPa (SOLIDWORKS Simulation, finest of these meshes: 4 mm (25,438 elements), 2.67 mm (77,838 elements)); 23.61 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 24.05 MPa (SOLIDWORKS Simulation, finest of these meshes: 4 mm (25,438 elements), 2.67 mm (77,838 elements)); 24.04 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
