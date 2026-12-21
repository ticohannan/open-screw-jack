# osj_tj12_carriage_static

Reproduction of open-screw-jack case F20 (carriage model, supports as rated) for toe-jack carriage TJ12: the welded carriage as one solid, 1,000 lbf down on the toe's lip, the sleeve's bore held sideways over 0.5 in at each end and the seat plate's underside held vertically. Do the toe's movement and the toe and apron stresses match?

Study definition: [`handoff/solidworks/sw-parts/sim/osj_tj12_carriage_static/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_tj12_carriage_static/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 0.4855 mm (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements)); 0.4852 mm (CalculiX).
- largest von Mises stress per 1,000 lbf on toe under, 3 mm from the face's edges left out: 15.35 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements)); 15.4 MPa (CalculiX).
- largest von Mises stress per 1,000 lbf on apron front, 10 mm from the face's edges left out: 26.49 MPa (SOLIDWORKS Simulation, finest of these meshes: 7.6 mm (46,487 elements), 5.07 mm (138,462 elements)); 26.54 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
