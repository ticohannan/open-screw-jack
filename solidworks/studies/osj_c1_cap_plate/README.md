# osj_c1_cap_plate

Reproduction of open-screw-jack case F2 for design C1: stress in the cap plate when the nut bears on it.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_c1_cap_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_c1_cap_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on cap under, 3 mm from the face's edges left out: 19.00 MPa (SOLIDWORKS Simulation, finest of these meshes: 4 mm (57,841 elements), 2.67 mm (186,724 elements), 1.78 mm (604,235 elements)); 19.44 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
