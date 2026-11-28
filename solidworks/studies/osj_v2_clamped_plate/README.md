# osj_v2_clamped_plate

Benchmark from open-screw-jack: a solid steel disc 7.5 in across and 3/8 in thick, rim clamped, uniform pressure on top. Centre deflection while elastic, and the pressure at which the centre deflects 3 times the elastic line (A36, bilinear).

Study definition: [`handoff/solidworks/sw-parts/sim/osj_v2_clamped_plate/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_v2_clamped_plate/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- deflection under the study load (1,000 lbf; 100 psi for V2): 0.05796 mm (SOLIDWORKS Simulation, finest of these meshes: 8 mm (6,270 elements), 5.33 mm (17,580 elements), 3.56 mm (56,016 elements)); 0.058 mm (CalculiX).
- plastic limit load (deflection 3 times the elastic line): 240137.1 N (SOLIDWORKS Simulation, finest of these meshes: 8 mm (6,270 elements), 5.33 mm (17,580 elements), 3.56 mm (56,016 elements)); 231948.0 N (CalculiX).

Files: `collapse_curve.png`, `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
