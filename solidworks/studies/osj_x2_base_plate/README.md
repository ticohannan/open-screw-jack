# osj_x2_base_plate

Reproduction of open-screw-jack case F6 for design X2: stress in the base plate round the recessed jacking nut when the pad pushes up on the plate.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x2_base_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x2_base_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on top, 3 mm from the face's edges left out: 13.74 MPa (SOLIDWORKS Simulation, finest of these meshes: 3 mm (123,820 elements), 2 mm (382,942 elements), 1 mm (2,602,421 elements)); 14.38 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
