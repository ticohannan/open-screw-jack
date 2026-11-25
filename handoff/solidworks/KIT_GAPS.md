# Tools missing from sw-claude-kit for this work

Read against kit 0.17.3 (commit `bab722e`): `docs/CAPABILITIES.md`, `docs/plans/simulation.md`, `partspec/simspec.py`,
`partspec/asm.py`, `partspec/data/threads/`. Kit code changes go in a kit worktree and follow the kit's own
`docs/DESIGN_PRINCIPLES.md`; this file only says what is needed and how to tell it works.

| # | Missing | Why this work needs it | Where it sits in the kit's plans | Proposed change | Proof test (files in `sw-parts/`) |
|---|---|---|---|---|---|
| G1 | Simulation runner, static studies (`swbridge/simulation.py`, `sim_validate`, `sim_run`, `sim_results`) | every study here | `docs/plans/simulation.md` phase P1 | as planned | `sim/osj_v1_pipe_cantilever` static: tip deflection 2.046 mm within 3 % |
| G2 | Buckling studies | whole-jack buckling, tall columns | phase P2 | as planned | V1 buckling load factor 36.76 within 3 %; `osj_*_fused_buckling` within 10 % |
| G3 | Thread table rows for 1-1/4-5 ACME, 1-1/2-4 ACME and 1-1/4-7 UNC | screws of S1, M1, TS and D3 have no callout | `partspec/data/threads/acme.json` stops at 1-5; `unified.json` has no 1-1/4 | add the rows with their sources (ASME B1.5, B1.1) | a copy of benchmark c24 at 1-1/4-5 ACME reads back the callout |
| G4 | Studies on assemblies with contact: bonded, no-penetration, friction | nut lifting off its seat, plate edges lifting off wood, the sideways-force curve of a racked jack | "Later: assemblies with contact" | `part` may be an assembly; a `contacts` list `{a, b, type, mu}`; default bonded only where stated | nut seat: reaction stays on the pressed side as sideways load grows; whole jack pushed sideways at 3,000 lb vertical reproduces `results/tables/racking_curves.json` within 15 % of peak |
| G5 | Nonlinear static with plasticity | cap-plate collapse, plastic hinge in the screw | `LATER_TYPES` has `nonlinear` | study type `nonlinear`: bilinear material (yield, tangent modulus, source required), load steps, a monitored probe | `results/tables/cap_plastic_curve_D1-A.csv`: load at three times the elastic deflection within 15 % |
| G6 | Orthotropic linear material | Southern Pine blocks and beams in bearing | `material.model` accepts `linear_isotropic` only | `model: linear_orthotropic` with E, G and Poisson by axis and a named grain direction; source required | `results/tables/fea_plate_on_pine.csv`: bearing stress under the pipe and at the plate edge within 15 % |
| G7 | `remote_force` and loads at an angle | off-axis load on the screw (lean) | marked "(later)" in the load table | implement as listed | `results/tables/fea_screw_offaxis.csv`: 5,862 psi per 100 lb sideways within 5 % |
| G8 | Drawings of prismatic parts, with weld symbols | cut and weld drawings from SolidWorks | CAPABILITIES item 1 (d01) | views, located dimensions, hole callouts; a weld-symbol annotation step | `osj_c1_body` drawing passes `drawing_check.py` and shows three fillet symbols |
| G9 | Custom properties and a cut-list BOM | material take-off from the model | CAPABILITIES item 2 (p01) | properties from the request; BOM table on the assembly drawing | BOM of `osj_c1_asm` equals the cut list in `designs.json` |
| G10 | A comparison step for reproduced results | pass or fail against numbers from another repo | the kit's own benchmarks carry `_benchmark.expected`; workspace studies do not use it yet | let `sim_results` report `_benchmark.expected` rows for any study that has them | the seven studies here report value, expected, difference, tolerance |
| G11 | Assembly mate for a cross pin, and 90 degree component rotation live | the pin of the telescoping builds | rotation is in 0.20 (unreleased) | confirm on SolidWorks | `osj_ts_asm` with a pin part through both pipes, no interference |
| G12 | A wood material for mass | post weight in TC | none; the kit asks for a `material_map` | user names a library stand-in | TC assembly mass within 5 % |

Not needed: multibody parts and weld beads. A welded body is modelled as one solid, which the kit already builds and which
is the right idealisation for the stiffness and buckling checks. Weld stress is checked by hand (`osj/checks.py`, AISC J2.4).
