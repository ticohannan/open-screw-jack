# osj_j1_fused_buckling

Reproduction of open-screw-jack case F5 for design J1: elastic buckling load of the whole jack with every joint bonded, base fixed, head free.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_j1_fused_buckling/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_j1_fused_buckling/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- elastic buckling load: 25.63 kip (SOLIDWORKS Simulation, finest of these meshes: 8 mm (8,055 elements), 5.33 mm (23,139 elements)); 25.3 kip (CalculiX).

Files: `buck_mode1.png`, `buck_mode2.png`, `results.json` (mesh sizes, element counts, every value read).
