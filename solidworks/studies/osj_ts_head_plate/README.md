# osj_ts_head_plate

Reproduction of open-screw-jack case F12 for design TS: bending stress in the head plate where it sits on the end of the screw.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_ts_head_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_ts_head_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- largest von Mises stress per 1,000 lbf on head under, 3 mm from the face's edges left out: 17.80 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (20,384 elements), 3.33 mm (65,693 elements), 2.22 mm (204,510 elements)); 20.26 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on pad top, 3 mm from the face's edges left out: 18.13 MPa (SOLIDWORKS Simulation, finest of these meshes: 5 mm (20,384 elements), 3.33 mm (65,693 elements), 2.22 mm (204,510 elements)); 18.18 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
