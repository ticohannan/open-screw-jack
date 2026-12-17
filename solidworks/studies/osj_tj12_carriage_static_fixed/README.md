# osj_tj12_carriage_static_fixed

Reproduction of open-screw-jack case F20 (carriage model, fixed-support variant) for toe-jack carriage TJ12: the welded carriage as one solid, 1,000 lbf down on the toe's lip, the sleeve's bore fixed over 0.5 in at each end and the seat plate's underside fixed. Do the toe's movement and the toe and apron stresses match?

Study definition: [`handoff/solidworks/sw-parts/sim/osj_tj12_carriage_static_fixed/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_tj12_carriage_static_fixed/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 0.4684 mm (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements), 3.38 mm (443,103 elements)); 0.468 mm (CalculiX).
- largest von Mises stress per 1,000 lbf on toe under, 3 mm from the face's edges left out: 15.73 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements), 3.38 mm (443,103 elements)); 15.62 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on apron front, 10 mm from the face's edges left out: 26.62 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements), 3.38 mm (443,103 elements)); 26.6 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
