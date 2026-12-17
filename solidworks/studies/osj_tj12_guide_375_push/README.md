# osj_tj12_guide_375_push

Reproduction of open-screw-jack case F23 for toe-jack carriage TJ12: one swing guide (2 x 2 x 0.375 angle standing on its wing) pushed sideways by the apron's edge at full lift.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_tj12_guide_375_push/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_tj12_guide_375_push/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 0.5008 mm (SOLIDWORKS Simulation, finest of these meshes: 3.8 mm (41,777 elements), 2.53 mm (129,486 elements)); 0.4999 mm (CalculiX).
- largest von Mises stress per 1,000 lbf on leg back, 3 mm from the face's edges left out: 135.9 MPa (SOLIDWORKS Simulation, finest of these meshes: 3.8 mm (41,777 elements), 2.53 mm (129,486 elements)); 132.3 MPa (CalculiX).

Files: `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
