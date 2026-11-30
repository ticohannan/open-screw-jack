# osj_x1_head_plate

Reproduction of open-screw-jack case F12 for design X1: bending stress in the head plate where it sits on the top of its wrench nut.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x1_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x1_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf, 3 mm from the face's edges left out: 15.61 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (16,149 elements), 3.33 mm (53,257 elements), 2.22 mm (167,304 elements)); 18.02 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf, 3 mm from the face's edges left out: 19.67 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (16,149 elements), 3.33 mm (53,257 elements), 2.22 mm (167,304 elements)); 19.83 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
