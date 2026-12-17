# osj_tj12_guide_250_push

Reproduction of open-screw-jack case F23 for toe-jack carriage TJ12: one swing guide (2 x 2 x 0.25 angle standing on its wing) pushed sideways by the apron's edge at full lift.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_tj12_guide_250_push/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_tj12_guide_250_push/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 1.14 mm (SOLIDWORKS Simulation, finest of these meshes: 2.5 mm (121,099 elements), 1.67 mm (370,760 elements)); 1.1369 mm (CalculiX).
- largest von Mises stress per 1,000 lbf on leg back, 3 mm from the face's edges left out: 236.4 MPa (SOLIDWORKS Simulation, finest of these meshes: 2.5 mm (121,099 elements), 1.67 mm (370,760 elements)); 227.9 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
