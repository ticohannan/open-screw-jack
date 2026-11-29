# osj_x1_base_collapse

Reproduction of open-screw-jack case F6e for design X1: plastic collapse of the base plate round the recessed nut when the pad pushes up on the plate.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x1_base_collapse/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x1_base_collapse/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- plastic limit load (deflection 3 times the elastic line): 89019.6 N (SOLIDWORKS Simulation, finest of these meshes: 4 mm (17,783 elements), 2.67 mm (55,698 elements), 1.78 mm (177,330 elements)); 89276.0 N (CalculiX).

Files: `collapse_curve.png`, `results.json` (mesh sizes, element counts, every value read).
