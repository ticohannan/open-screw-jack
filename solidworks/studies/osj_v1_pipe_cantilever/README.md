# osj_v1_pipe_cantilever

Benchmark from open-screw-jack: does a 36 in length of 2 in Schedule 40 pipe, fixed at the base, deflect and buckle as the closed forms say?

Study definition: [`handoff/solidworks/sw-parts/sim/osj_v1_pipe_cantilever/study.json`](../../../handoff/solidworks/sw-parts/sim/osj_v1_pipe_cantilever/study.json). Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.

Results for the jack:

- tip deflection under 1,000 lbf: 2.06 mm (SOLIDWORKS Simulation, finest of these meshes: 6 mm (30,979 elements), 4 mm (106,790 elements), 2.67 mm (314,698 elements)); 2.046 mm (closed form).
- elastic buckling load: 36.57 kip (SOLIDWORKS Simulation, finest of these meshes: 6 mm (30,979 elements), 4 mm (106,790 elements), 2.67 mm (314,698 elements)); 36.76 kip (closed form).

Files: `buck_mode1.png`, `buck_mode2.png`, `hinge_curve.png`, `static_displaced.png`, `results.json` (mesh sizes, element counts, every value read).
