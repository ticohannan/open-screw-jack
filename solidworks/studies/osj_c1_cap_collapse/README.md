# osj_c1_cap_collapse

Reproduction of open-screw-jack case F2e for design C1: plastic collapse of the cap plate with the nut loose, on a 3 in pipe stub.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_c1_cap_collapse/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_c1_cap_collapse/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- plastic limit load (deflection 3 times the elastic line): 101466.6 N (SOLIDWORKS Simulation, finest of these meshes: 4 mm (19,401 elements), 2.67 mm (65,841 elements), 1.78 mm (213,971 elements)); 102398.0 N (CalculiX).

Files: `collapse_curve.png`, `collapse_curve_267mm.png`, `collapse_curve_4mm.png`, `results.json` (mesh sizes, element counts, every value read).
