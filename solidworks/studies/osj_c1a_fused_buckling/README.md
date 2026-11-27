# osj_c1a_fused_buckling

Reproduction of open-screw-jack case F5 for design C1A: elastic buckling load of the whole jack with every joint bonded, base fixed, head free.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_c1a_fused_buckling/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_c1a_fused_buckling/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- elastic buckling load: 114.3 kip (SOLIDWORKS Simulation, finest of these meshes: 8 mm (14,694 elements), 5.33 mm (38,061 elements), 3.56 mm (135,360 elements)); 115.2 kip (CalculiX).

Files: `buck_mode1.png`, `buck_mode2.png`, `results.json` (mesh sizes, element counts, every value read).
