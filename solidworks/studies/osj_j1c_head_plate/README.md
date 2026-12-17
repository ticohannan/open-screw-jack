# osj_j1c_head_plate

Reproduction of open-screw-jack case F12 for design J1-C: bending stress in the head plate where it sits on the end of the screw.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_j1c_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_j1c_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 11.08 MPa (SOLIDWORKS Simulation, finest of these meshes: 4 mm (36,555 elements), 2.67 mm (117,385 elements), 1.78 mm (372,722 elements)); 11.12 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 14.68 MPa (SOLIDWORKS Simulation, finest of these meshes: 4 mm (36,555 elements), 2.67 mm (117,385 elements), 1.78 mm (372,722 elements)); 14.73 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
