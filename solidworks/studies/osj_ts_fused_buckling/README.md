# osj_ts_fused_buckling

Design TS (telescoping tall build) at full extension with every joint bonded and the telescope's lap filled: elastic buckling load, base fixed, head free. An upper bound for the real jack, whose telescope has clearance and a pin.

Study definition: [`handoff/solidworks/sw-parts/sim/osj_ts_fused_buckling/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_ts_fused_buckling/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- elastic buckling load: 12.03 kip (SOLIDWORKS Simulation, finest of these meshes: 10 mm (46,740 elements), 6.67 mm (117,933 elements)); 12.02 kip (CalculiX).

Files: `buck_mode1.png`, `buck_mode2.png`, `results.json` (mesh sizes, element counts, every value read).
