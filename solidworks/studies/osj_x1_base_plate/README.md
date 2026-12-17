# osj_x1_base_plate

Reproduction of open-screw-jack case F6 for design X1: stress in the base plate round the recessed jacking nut when the pad pushes up on the plate.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x1_base_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x1_base_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on top, 3 mm from the face's edges left out: 24.87 MPa (SOLIDWORKS Simulation, finest of these meshes: 3 mm (42,488 elements), 2 mm (130,190 elements), 1.33 mm (408,811 elements), 1 mm (910,752 elements)); 24.92 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
