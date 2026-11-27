# osj_s1_fused_buckling

Reproduction of open-screw-jack case F5 for design S1: elastic buckling load of the whole jack with every joint bonded, base fixed, head free.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_s1_fused_buckling/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_s1_fused_buckling/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- elastic buckling load: 120.1 kip (SOLIDWORKS Simulation, finest of these meshes: 8 mm (20,422 elements), 5.33 mm (54,418 elements), 3.56 mm (190,649 elements)); 120.6 kip (CalculiX).

Files: `buck_mode1.png`, `buck_mode2.png`, `results.json` (mesh sizes, element counts, every value read).
