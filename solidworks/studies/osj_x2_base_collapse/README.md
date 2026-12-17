# osj_x2_base_collapse

Reproduction of open-screw-jack case F6e for design X2: plastic collapse of the base plate round the recessed nut when the pad pushes up on the plate.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_x2_base_collapse/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_x2_base_collapse/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- plastic limit load (deflection 3 times the elastic line): 176328.7 N (SOLIDWORKS Simulation, finest of these meshes: 5 mm (27,953 elements), 3.33 mm (86,921 elements), 2.22 mm (283,940 elements)); 171701.0 N (CalculiX).

Files: `collapse_curve.png`, `results.json` (mesh sizes, element counts, every value read).
