# osj_s1_head_plate

Reproduction of open-screw-jack case F12 for design S1: bending stress in the head plate where it sits on the end of the screw.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_s1_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_s1_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 13.03 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (28,815 elements), 3.33 mm (92,952 elements), 2.22 mm (303,467 elements)); 15.34 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 11.76 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (28,815 elements), 3.33 mm (92,952 elements), 2.22 mm (303,467 elements)); 11.75 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
