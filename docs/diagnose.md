# Finding the body that is not held

A contact model stops with "too many cutbacks" for several unlike reasons, and the message is the same for all of them. This page is the tool that tells them apart. It reads the files CalculiX leaves in a run folder and nothing else, so it works on any CalculiX model with solid elements, finished or stopped: `osj/diagnose.py`, run through `analysis/27_diagnose.py <run folder>`.

## What it reads and what it says

| reading | from | what it gives | what it flags |
|---|---|---|---|
| census | `.inp` | the bodies (connected pieces of mesh) and what holds each: fixed nodes, ties, contact pairs, springs | a body held by nothing; a body held by springs alone; a body that only friction stops from sliding |
| convergence | `.sta`, `.cvg` | increments, cutbacks, first and last increment size, the contact count and residual over the last iterations | no increment at all (a failure at the start); a contact count swinging by more than 10 % as it dies; residuals above 1,000 % |
| motion | `.frd` | for each body, the rigid shift and turn fitted to its displacements by least squares, and the deformation left over | a body whose rigid motion is at least 10 times its own deformation, at least 25 % of the largest displacement in the model and at least 0.001 of its own size: it is riding, not straining. Displacements beyond 10 times the model's size are called what they are: not an answer |
| springs | `.inp`, `.frd` | the force in the holding springs against the applied load | springs carrying more than 2 % of the load: the helper is doing structural work |

The census can be run before solving: it needs only the input file. The other three need a run, and work on one that stopped, read at its last saved state.

## Three small models with a known answer

A 2 in (50.8 mm) steel block stands on a fixed block, held by contact with a friction of 0.3 and pressed down by 100 lb (445 N), so friction can carry 30 lb (133 N) sideways. `diag_held` pushes it sideways with 20 lb (89 N). `diag_springs` pushes with 60 lb (267 N) and adds weak springs so the solver finds an answer. `diag_loose` pushes with 60 lb (267 N) and no springs.

| run | increments | ended at step, step time | cutbacks | springs' share of the load | what the tool says |
|---|---|---|---|---|---|
| `diag_held` | 6 | 2, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. |
| `diag_springs` | 6 | 2, 1 | 0 | 25.7 % | Ran to the end: 6 increments, 0 cutbacks. Body 2 (E_STEEL, held by: contact and holding springs only) is moving as a block: shift 0.375 and turn 0.0003 deg against a deformation of 1.1e-06 (329897 times). The holding springs carry 25.7 % of the applied load (30 against 117): they are doing structural work, and a reading taken from this run includes them. |
| `diag_loose` | 10 | 2, 0.5 | 15 | 0.0 % | Displacements reach 1e+17, 2e+16 times the model's size: this is not an answer. Body 2 (E_STEEL) had nothing to stop it; the census says what holds it. |

| run | body | held by | shift | turn | deformation | rigid motion / deformation |
|---|---|---|---|---|---|---|
| `diag_held` | 1 (E_BASE) | fixed | 9.43e-08 | 1.43e-06 deg | 1.75e-07 | 0.951 |
| `diag_held` | 2 (E_STEEL) | contact only: friction is all that stops it sliding | 7.54e-06 | 0.000119 deg | 4.42e-07 | 24.1 |
| `diag_springs` | 1 (E_BASE) | fixed | 1.15e-07 | 2.62e-06 deg | 2.17e-07 | 1.14 |
| `diag_springs` | 2 (E_STEEL) | contact and holding springs only | 0.375 | 0.0003 deg | 1.14e-06 | 3.3e+05 |
| `diag_loose` | 1 (E_BASE) | fixed | 2.72e+05 | 8.43e+06 deg | 1.48e+07 | 0.047 |
| `diag_loose` | 2 (E_STEEL) | contact only: friction is all that stops it sliding | 1.03e+17 | 1.85e+13 deg | 2.85e+11 | 3.63e+05 |

Read together: the held block strains and does not ride. The sprung block rides on its springs, which carry a large share of the side load: the run finishes, and a reading taken from it would be a reading of the springs. The loose block has no answer and the solve dies; the census had already said that only friction holds it.

## Runs of this project read with it

| run | bodies | increments | ended at step, step time | cutbacks | springs' share of the load | what the tool says |
|---|---|---|---|---|---|---|
| `f17_crib_long_10_1000_push1` | 21 | 32 | 2, 0.216 | 21 | 16126.5 % | Displacements reach 9e+04, 2e+03 times the model's size: this is not an answer. Body 1 (E_L10), 2 (E_L8), 3 (E_L4), 4 (E_L7), 5 (E_L9), 6 (E_L6), 7 (E_L9), 8 (E_L6), 9 (E_L5), 10 (E_L5), 11 (E_L2), 12 (E_L3), 13 (E_L3), 14 (E_L1), 15 (E_L2), 16 (E_L7), 17 (E_L4), 18 (E_L8), 19 (E_L1) had nothing to stop it; the census says what holds it. The holding springs carry 16126.5 % of the applied load (9.8e+05 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_10_1000_push1_k5_d2` | 21 | 30 | 2, 0.272 | 18 | 5.3 % | Ran to the end: 30 increments, 18 cutbacks. Body 11 (E_L2, held by: contact and holding springs only) is moving as a block: shift 54.7 and turn 0.434 deg against a deformation of 0.0053 (10294 times). The holding springs carry 5.3 % of the applied load (322 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_12_1000` | 25 | 6 | 1, 1 | 0 | 0.1 % | Ran to the end: 6 increments, 0 cutbacks. Body 1 (E_L12, held by: contact and holding springs only) is moving as a block: shift 0.105 and turn 0.093 deg against a deformation of 0.011 (11 times). Body 6 (E_L11, held by: contact and holding springs only) is moving as a block: shift 0.0716 and turn 0.174 deg against a deformation of 0.01 (10 times). Body 19 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.0683 and turn 0.141 deg against a deformation of 0.0028 (35 times). Body 11 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.0717 and turn 0.0966 deg against a deformation of 0.0037 (25 times). Body 9 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.0717 and turn 0.0964 deg against a deformation of 0.0037 (25 times). Body 13 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.0577 and turn 0.122 deg against a deformation of 0.0023 (37 times). The holding springs carry 0.11 % of the applied load: negligible. |
| `f17_crib_long_12_1000_push` | 25 | 36 | 2, 0.343 | 15 | 259.6 % | Ran to the end: 36 increments, 15 cutbacks. Body 1 (E_L12, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 305 and turn 5.23 deg against a deformation of 0.048 (6405 times). Body 14 (E_L11, held by: contact and holding springs only) is moving as a block: shift 258 and turn 61.3 deg against a deformation of 3 (89 times). Body 18 (E_L1, held by: contact and holding springs only) is moving as a block: shift 226 and turn 57.8 deg against a deformation of 1.6 (148 times). Body 8 (E_L5, held by: contact and holding springs only) is moving as a block: shift 197 and turn 47.2 deg against a deformation of 2.7 (76 times). Body 17 (E_L4, held by: contact and holding springs only) is moving as a block: shift 179 and turn 31 deg against a deformation of 1 (183 times). Body 21 (E_L3, held by: contact and holding springs only) is moving as a block: shift 142 and turn 40.4 deg against a deformation of 0.76 (197 times). The holding springs carry 259.6 % of the applied load (1.58e+04 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_12_1000_push1` | 25 | 29 | 2, 0.251 | 18 | 7991590.3 % | Displacements reach 2e+07, 4e+05 times the model's size: this is not an answer. Body 1 (E_L12), 2 (E_L8), 3 (E_L4), 4 (E_L8), 5 (E_L6), 6 (E_L11), 7 (E_L2), 8 (E_L5), 9 (E_L10), 10 (E_L2), 11 (E_L10), 12 (E_L5), 13 (E_L9), 14 (E_L11), 15 (E_L1), 16 (E_L6), 17 (E_L4), 18 (E_L1), 19 (E_L9), 20 (E_L7), 21 (E_L3), 22 (E_L3), 23 (E_L7) had nothing to stop it; the census says what holds it. The holding springs carry 7991590.3 % of the applied load (4.86e+08 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_12_1000_push1_k50_d1` | 25 | 43 | 2, 1 | 3 | 10.4 % | Ran to the end: 43 increments, 3 cutbacks. Body 1 (E_L12, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 0.982 and turn 1.25 deg against a deformation of 0.011 (112 times). Body 6 (E_L11, held by: contact and holding springs only) is moving as a block: shift 0.882 and turn 1.47 deg against a deformation of 0.01 (115 times). Body 14 (E_L11, held by: contact and holding springs only) is moving as a block: shift 0.872 and turn 1.35 deg against a deformation of 0.016 (74 times). Body 11 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.779 and turn 1.26 deg against a deformation of 0.0061 (173 times). Body 9 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.779 and turn 1.26 deg against a deformation of 0.0061 (173 times). Body 18 (E_L1, held by: contact and holding springs only) is moving as a block: shift 0.00143 and turn 4.8 deg against a deformation of 0.026 (39 times). The holding springs carry 10.4 % of the applied load (630 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 25 | 37 | 2, 0.127 | 21 | 432184.6 % | Displacements reach 4.4e+05, 8e+03 times the model's size: this is not an answer. Body 1 (E_L12), 2 (E_L8), 3 (E_L4), 4 (E_L8), 5 (E_L6), 6 (E_L11), 7 (E_L2), 8 (E_L5), 10 (E_L2), 11 (E_L10), 12 (E_L5), 13 (E_L9), 14 (E_L11), 15 (E_L1), 16 (E_L6), 17 (E_L4), 18 (E_L1), 19 (E_L9), 20 (E_L7), 21 (E_L3), 22 (E_L3), 23 (E_L7) had nothing to stop it; the census says what holds it. The holding springs carry 432184.6 % of the applied load (1.31e+07 against 3.04e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_12_1000_push1_k5_d2` | 25 | 30 | 2, 0.278 | 18 | 2250.6 % | Displacements reach 1.9e+04, 3e+02 times the model's size: this is not an answer. Body 4 (E_L8), 7 (E_L2), 16 (E_L6) had nothing to stop it; the census says what holds it. The holding springs carry 2250.6 % of the applied load (1.37e+05 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_long_8_1000` | 17 | 6 | 1, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. Body 15 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.0306 and turn 0.0935 deg against a deformation of 0.0028 (18 times). Body 14 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.0344 and turn 0.0525 deg against a deformation of 0.0037 (12 times). Body 10 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.0343 and turn 0.0524 deg against a deformation of 0.0037 (12 times). Body 13 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.0246 and turn 0.0752 deg against a deformation of 0.0023 (18 times). Body 8 (E_L3, held by: contact and holding springs only) is moving as a block: shift 0.0176 and turn 0.0729 deg against a deformation of 0.0013 (27 times). Body 4 (E_L4, held by: contact and holding springs only) is moving as a block: shift 0.0212 and turn 0.0409 deg against a deformation of 0.0018 (17 times). The holding springs carry 0.05 % of the applied load: negligible. |
| `f17_crib_long_8_1000_push1` | 17 | 43 | 2, 1 | 3 | 0.8 % | Ran to the end: 43 increments, 3 cutbacks. The holding springs carry 0.77 % of the applied load: negligible. |
| `f17_crib_short_12_1000` | 23 | 6 | 1, 1 | 0 | 0.1 % | Ran to the end: 6 increments, 0 cutbacks. Body 1 (E_STEEL, held by: contact and holding springs only) is moving as a block: shift 0.15 and turn 0.261 deg against a deformation of 0.0052 (38 times). Body 5 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.123 and turn 0.267 deg against a deformation of 0.0019 (87 times). Body 13 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.123 and turn 0.267 deg against a deformation of 0.0019 (87 times). Body 2 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.112 and turn 0.281 deg against a deformation of 0.0017 (93 times). Body 4 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.101 and turn 0.275 deg against a deformation of 0.0013 (112 times). Body 17 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.0887 and turn 0.247 deg against a deformation of 0.0013 (100 times). The holding springs carry 0.15 % of the applied load: negligible. |
| `f17_crib_short_12_1000_push` | 23 | 36 | 2, 1 | 0 | 0.9 % | Ran to the end: 36 increments, 0 cutbacks. Body 1 (E_STEEL, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 0.98 and turn 1.56 deg against a deformation of 0.0045 (284 times). Body 5 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.839 and turn 1.59 deg against a deformation of 0.0021 (520 times). Body 13 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.839 and turn 1.59 deg against a deformation of 0.0021 (522 times). Body 4 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.748 and turn 1.62 deg against a deformation of 0.0015 (660 times). Body 2 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.741 and turn 1.62 deg against a deformation of 0.002 (491 times). Body 14 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.641 and turn 1.56 deg against a deformation of 0.0021 (430 times). The holding springs carry 0.94 % of the applied load: negligible. |
| `f17_crib_short_12_1000_push1` | 23 | 39 | 2, 1 | 1 | 0.9 % | Ran to the end: 39 increments, 1 cutbacks. Body 1 (E_STEEL, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 0.98 and turn 1.56 deg against a deformation of 0.0045 (284 times). Body 5 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.839 and turn 1.59 deg against a deformation of 0.0021 (520 times). Body 13 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.839 and turn 1.59 deg against a deformation of 0.0021 (522 times). Body 4 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.748 and turn 1.62 deg against a deformation of 0.0015 (660 times). Body 2 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.741 and turn 1.62 deg against a deformation of 0.002 (491 times). Body 14 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.641 and turn 1.56 deg against a deformation of 0.0021 (430 times). The holding springs carry 0.94 % of the applied load: negligible. |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 23 | 38 | 2, 1 | 0 | 0.1 % | Ran to the end: 38 increments, 0 cutbacks. Body 1 (E_STEEL, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 0.98 and turn 1.56 deg against a deformation of 0.0044 (286 times). Body 5 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.84 and turn 1.59 deg against a deformation of 0.0021 (526 times). Body 13 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.839 and turn 1.59 deg against a deformation of 0.0021 (528 times). Body 4 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.749 and turn 1.62 deg against a deformation of 0.0015 (657 times). Body 2 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.742 and turn 1.62 deg against a deformation of 0.002 (494 times). Body 14 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.642 and turn 1.55 deg against a deformation of 0.0021 (433 times). The holding springs carry 0.09 % of the applied load: negligible. |
| `f17_crib_short_12_1000_push1_k5_d2` | 23 | 49 | 2, 1 | 0 | 0.9 % | Ran to the end: 49 increments, 0 cutbacks. Body 1 (E_STEEL, held by: fixed in y only; the rest through contact and springs) is moving as a block: shift 0.981 and turn 1.57 deg against a deformation of 0.0053 (241 times). Body 13 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.848 and turn 1.63 deg against a deformation of 0.0019 (580 times). Body 5 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.846 and turn 1.61 deg against a deformation of 0.0022 (498 times). Body 4 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.743 and turn 1.57 deg against a deformation of 0.002 (506 times). Body 2 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.743 and turn 1.57 deg against a deformation of 0.002 (507 times). Body 14 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.655 and turn 1.59 deg against a deformation of 0.0012 (776 times). The holding springs carry 0.94 % of the applied load: negligible. |
| `f17_crib_short_12_1000_push3` | 23 | 88 | 2, 1 | 0 | 3.1 % | Ran to the end: 88 increments, 0 cutbacks. Body 1 (E_STEEL, held by: fixed in x only; the rest through contact and springs) is moving as a block: shift 2.95 and turn 3.9 deg against a deformation of 0.016 (226 times). The holding springs carry 3.1 % of the applied load (186 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_short_12_700` | 23 | 6 | 1, 1 | 0 | 0.2 % | Ran to the end: 6 increments, 0 cutbacks. Body 1 (E_L11, held by: contact and holding springs only) is moving as a block: shift 0.149 and turn 0.265 deg against a deformation of 0.0058 (34 times). Body 12 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.124 and turn 0.268 deg against a deformation of 0.0019 (90 times). Body 19 (E_L10, held by: contact and holding springs only) is moving as a block: shift 0.124 and turn 0.268 deg against a deformation of 0.0019 (90 times). Body 14 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.112 and turn 0.283 deg against a deformation of 0.0017 (96 times). Body 8 (E_L9, held by: contact and holding springs only) is moving as a block: shift 0.102 and turn 0.276 deg against a deformation of 0.0013 (116 times). Body 10 (E_L8, held by: contact and holding springs only) is moving as a block: shift 0.089 and turn 0.248 deg against a deformation of 0.0012 (104 times). The holding springs carry 0.15 % of the applied load: negligible. |
| `f17_crib_short_4_1000` | 7 | 6 | 1, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. The holding springs carry 0.01 % of the applied load: negligible. |
| `f17_crib_short_4_1000_push` | 7 | 56 | 2, 1 | 9 | 0.3 % | Ran to the end: 56 increments, 9 cutbacks. The holding springs carry 0.32 % of the applied load: negligible. |
| `f17_crib_short_4_500` | 7 | 6 | 1, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. The holding springs carry 0.01 % of the applied load: negligible. |
| `f17_crib_short_4_750` | 7 | 6 | 1, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. The holding springs carry 0.01 % of the applied load: negligible. |
| `f17_crib_short_4_750_push0p6` | 7 | 37 | 2, 1 | 0 | 0.2 % | Ran to the end: 37 increments, 0 cutbacks. The holding springs carry 0.19 % of the applied load: negligible. |
| `f17_crib_short_8_1000` | 15 | 6 | 1, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. Body 1 (E_STEEL, held by: contact and holding springs only) is moving as a block: shift 0.0568 and turn 0.109 deg against a deformation of 0.0052 (15 times). Body 12 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.0416 and turn 0.115 deg against a deformation of 0.0019 (31 times). Body 4 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.0416 and turn 0.115 deg against a deformation of 0.0019 (31 times). Body 3 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.0368 and turn 0.129 deg against a deformation of 0.0017 (34 times). Body 5 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.0291 and turn 0.123 deg against a deformation of 0.0013 (38 times). Body 2 (E_L4, held by: contact and holding springs only) is moving as a block: shift 0.0244 and turn 0.0955 deg against a deformation of 0.0013 (31 times). The holding springs carry 0.04 % of the applied load: negligible. |
| `f17_crib_short_8_1000_push` | 15 | 59 | 2, 1 | 6 | 0.7 % | Ran to the end: 59 increments, 6 cutbacks. The holding springs carry 0.67 % of the applied load: negligible. |
| `f17_crib_short_8_1000_push1_k0p5_d1` | 15 | 51 | 2, 0.237 | 24 | 4.1 % | Displacements reach 3.9e+02, 1e+01 times the model's size: this is not an answer. Body 13 (E_L1) had nothing to stop it; the census says what holds it. The holding springs carry 4.1 % of the applied load (250 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |
| `f17_crib_short_8_1000_push1_k5_d2` | 15 | 43 | 2, 1 | 3 | 0.7 % | Ran to the end: 43 increments, 3 cutbacks. Body 1 (E_STEEL, held by: fixed in y only; the rest through contact and springs) is moving as a block: shift 0.976 and turn 2.18 deg against a deformation of 0.0062 (222 times). Body 4 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.807 and turn 2.28 deg against a deformation of 0.0023 (517 times). Body 12 (E_L6, held by: contact and holding springs only) is moving as a block: shift 0.779 and turn 2.27 deg against a deformation of 0.0026 (434 times). Body 3 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.646 and turn 2.19 deg against a deformation of 0.0043 (234 times). Body 5 (E_L5, held by: contact and holding springs only) is moving as a block: shift 0.646 and turn 2.19 deg against a deformation of 0.0043 (234 times). Body 8 (E_L4, held by: contact and holding springs only) is moving as a block: shift 0.545 and turn 2.19 deg against a deformation of 0.0016 (553 times). The holding springs carry 0.70 % of the applied load: negligible. |
| `f17_crib_short_8_1000_push3` | 15 | 103 | 2, 1 | 10 | 2.1 % | Ran to the end: 103 increments, 10 cutbacks. The holding springs carry 2.1 % of the applied load (125 against 6.08e+03): they are doing structural work, and a reading taken from this run includes them. |

Bodies moving as a block in those runs:

| run | body | center | held by | shift | turn | deformation | rigid motion / deformation |
|---|---|---|---|---|---|---|---|
| `f17_crib_long_10_1000_push1` | 13 (E_L3) | -6.257 0.071 12.241 | contact and holding springs only | 8.97e+04 | 18.9 deg | 3.11 | 2.88e+04 |
| `f17_crib_long_10_1000_push1_k5_d2` | 11 (E_L2) | 0.061 -6.241 8.746 | contact and holding springs only | 54.7 | 0.434 deg | 0.00533 | 1.03e+04 |
| `f17_crib_long_12_1000` | 20 (E_L7) | -6.244 0.036 26.243 | contact and holding springs only | 0.041 | 0.123 deg | 0.000862 | 77.9 |
| `f17_crib_long_12_1000` | 23 (E_L7) | 6.266 0.002 26.254 | contact and holding springs only | 0.0507 | 0.123 deg | 0.00125 | 61.8 |
| `f17_crib_long_12_1000` | 8 (E_L5) | -6.246 0.108 19.244 | contact and holding springs only | 0.0257 | 0.108 deg | 0.000809 | 60.4 |
| `f17_crib_long_12_1000` | 12 (E_L5) | 6.254 -0.048 19.243 | contact and holding springs only | 0.0344 | 0.108 deg | 0.00129 | 44.4 |
| `f17_crib_long_12_1000` | 4 (E_L8) | 0.054 -6.24 29.731 | contact and holding springs only | 0.0539 | 0.0871 deg | 0.0018 | 40.3 |
| `f17_crib_long_12_1000` | 2 (E_L8) | 0.045 6.25 29.736 | contact and holding springs only | 0.0539 | 0.087 deg | 0.0018 | 40.2 |
| `f17_crib_long_12_1000` | 21 (E_L3) | -6.246 -0.025 12.247 | contact and holding springs only | 0.0128 | 0.0854 deg | 0.000773 | 40.2 |
| `f17_crib_long_12_1000` | 13 (E_L9) | -6.261 0.13 33.246 | contact and holding springs only | 0.0577 | 0.122 deg | 0.00228 | 36.8 |
| `f17_crib_long_12_1000` | 19 (E_L9) | 6.26 0.052 33.254 | contact and holding springs only | 0.0683 | 0.141 deg | 0.00281 | 35 |
| `f17_crib_long_12_1000` | 16 (E_L6) | 0.008 -6.24 22.74 | contact and holding springs only | 0.0375 | 0.0747 deg | 0.00179 | 29.9 |
| `f17_crib_long_12_1000` | 5 (E_L6) | -0.002 6.253 22.736 | contact and holding springs only | 0.0375 | 0.0746 deg | 0.00179 | 29.8 |
| `f17_crib_long_12_1000` | 22 (E_L3) | 6.25 0.051 12.257 | contact and holding springs only | 0.0196 | 0.0867 deg | 0.00139 | 27.5 |
| `f17_crib_long_12_1000` | 11 (E_L10) | -0.008 6.245 36.746 | contact and holding springs only | 0.0717 | 0.0966 deg | 0.00367 | 25.2 |
| `f17_crib_long_12_1000` | 9 (E_L10) | 0.001 -6.235 36.75 | contact and holding springs only | 0.0717 | 0.0964 deg | 0.00368 | 25.1 |
| `f17_crib_long_12_1000` | 3 (E_L4) | 0.04 -6.244 15.735 | contact and holding springs only | 0.0227 | 0.0581 deg | 0.00177 | 19.9 |
| `f17_crib_long_12_1000` | 17 (E_L4) | -0.047 6.243 15.742 | contact and holding springs only | 0.0227 | 0.0582 deg | 0.00177 | 19.8 |
| `f17_crib_long_12_1000` | 1 (E_L12) | -0.023 -0.007 45.028 | contact and holding springs only | 0.105 | 0.093 deg | 0.0111 | 11.4 |
| `f17_crib_long_12_1000` | 6 (E_L11) | -6.266 0.089 40.26 | contact and holding springs only | 0.0716 | 0.174 deg | 0.0105 | 10.4 |
| `f17_crib_long_12_1000_push` | 1 (E_L12) | -0.023 -0.007 45.028 | fixed in x only; the rest through contact and springs | 305 | 5.23 deg | 0.0478 | 6.4e+03 |
| `f17_crib_long_12_1000_push` | 10 (E_L2) | -0.061 6.247 8.739 | contact and holding springs only | 85.7 | 9.16 deg | 0.095 | 923 |
| `f17_crib_long_12_1000_push` | 21 (E_L3) | -6.246 -0.025 12.247 | contact and holding springs only | 142 | 40.4 deg | 0.763 | 197 |
| `f17_crib_long_12_1000_push` | 17 (E_L4) | -0.047 6.243 15.742 | contact and holding springs only | 179 | 31 deg | 1.01 | 183 |
| `f17_crib_long_12_1000_push` | 18 (E_L1) | -6.257 -0.006 5.257 | contact and holding springs only | 226 | 57.8 deg | 1.61 | 148 |
| `f17_crib_long_12_1000_push` | 3 (E_L4) | 0.04 -6.244 15.735 | contact and holding springs only | 94.5 | 27.8 deg | 0.9 | 112 |
| `f17_crib_long_12_1000_push` | 14 (E_L11) | 6.247 0.012 40.26 | contact and holding springs only | 258 | 61.3 deg | 3.03 | 89.5 |
| `f17_crib_long_12_1000_push` | 9 (E_L10) | 0.001 -6.235 36.75 | contact and holding springs only | 94.8 | 32.4 deg | 1.17 | 86.7 |
| `f17_crib_long_12_1000_push` | 8 (E_L5) | -6.246 0.108 19.244 | contact and holding springs only | 197 | 47.2 deg | 2.74 | 75.7 |
| `f17_crib_long_12_1000_push` | 6 (E_L11) | -6.266 0.089 40.26 | contact and holding springs only | 81.2 | 41.4 deg | 1.45 | 62.1 |
| `f17_crib_long_12_1000_push` | 5 (E_L6) | -0.002 6.253 22.736 | contact and holding springs only | 119 | 40 deg | 2.12 | 60.3 |
| `f17_crib_long_12_1000_push` | 19 (E_L9) | 6.26 0.052 33.254 | contact and holding springs only | 119 | 55.6 deg | 2.36 | 55.5 |
| `f17_crib_long_12_1000_push` | 23 (E_L7) | 6.266 0.002 26.254 | contact and holding springs only | 79.6 | 57.8 deg | 1.75 | 52.5 |
| `f17_crib_long_12_1000_push` | 4 (E_L8) | 0.054 -6.24 29.731 | contact and holding springs only | 95.9 | 46.8 deg | 3.08 | 34.3 |
| `f17_crib_long_12_1000_push1` | 21 (E_L3) | -6.246 -0.025 12.247 | contact and holding springs only | 2.05e+07 | 521 deg | 20.7 | 9.92e+05 |
| `f17_crib_long_12_1000_push1` | 17 (E_L4) | -0.047 6.243 15.742 | contact and holding springs only | 6.13e+06 | 225 deg | 15.2 | 4.04e+05 |
| `f17_crib_long_12_1000_push1` | 22 (E_L3) | 6.25 0.051 12.257 | contact and holding springs only | 9.56e+06 | 344 deg | 27.1 | 3.53e+05 |
| `f17_crib_long_12_1000_push1` | 3 (E_L4) | 0.04 -6.244 15.735 | contact and holding springs only | 1.29e+07 | 298 deg | 37.4 | 3.46e+05 |
| `f17_crib_long_12_1000_push1` | 15 (E_L1) | 6.244 0.073 5.251 | contact and holding springs only | 9.22e+06 | 174 deg | 27.3 | 3.38e+05 |
| `f17_crib_long_12_1000_push1_k50_d1` | 21 (E_L3) | -6.246 -0.025 12.247 | contact and holding springs only | 0.262 | 1 deg | 0.000304 | 1.57e+03 |
| `f17_crib_long_12_1000_push1_k50_d1` | 8 (E_L5) | -6.246 0.108 19.244 | contact and holding springs only | 0.388 | 1.14 deg | 0.000522 | 1.21e+03 |
| `f17_crib_long_12_1000_push1_k50_d1` | 20 (E_L7) | -6.244 0.036 26.243 | contact and holding springs only | 0.549 | 1.28 deg | 0.000785 | 1.05e+03 |
| `f17_crib_long_12_1000_push1_k50_d1` | 13 (E_L9) | -6.261 0.13 33.246 | contact and holding springs only | 0.715 | 1.36 deg | 0.0014 | 720 |
| `f17_crib_long_12_1000_push1_k50_d1` | 23 (E_L7) | 6.266 0.002 26.254 | contact and holding springs only | 0.519 | 1.43 deg | 0.00191 | 431 |
| `f17_crib_long_12_1000_push1_k50_d1` | 12 (E_L5) | 6.254 -0.048 19.243 | contact and holding springs only | 0.344 | 1.43 deg | 0.00209 | 310 |
| `f17_crib_long_12_1000_push1_k50_d1` | 19 (E_L9) | 6.26 0.052 33.254 | contact and holding springs only | 0.693 | 1.42 deg | 0.00331 | 301 |
| `f17_crib_long_12_1000_push1_k50_d1` | 22 (E_L3) | 6.25 0.051 12.257 | contact and holding springs only | 0.174 | 1.31 deg | 0.00253 | 180 |
| `f17_crib_long_12_1000_push1_k50_d1` | 11 (E_L10) | -0.008 6.245 36.746 | contact and holding springs only | 0.779 | 1.26 deg | 0.00605 | 173 |
| `f17_crib_long_12_1000_push1_k50_d1` | 9 (E_L10) | 0.001 -6.235 36.75 | contact and holding springs only | 0.779 | 1.26 deg | 0.00607 | 173 |
| `f17_crib_long_12_1000_push1_k50_d1` | 4 (E_L8) | 0.054 -6.24 29.731 | contact and holding springs only | 0.608 | 1.23 deg | 0.00586 | 149 |
| `f17_crib_long_12_1000_push1_k50_d1` | 2 (E_L8) | 0.045 6.25 29.736 | contact and holding springs only | 0.608 | 1.23 deg | 0.00588 | 148 |
| `f17_crib_long_12_1000_push1_k50_d1` | 6 (E_L11) | -6.266 0.089 40.26 | contact and holding springs only | 0.882 | 1.47 deg | 0.0104 | 115 |
| `f17_crib_long_12_1000_push1_k50_d1` | 1 (E_L12) | -0.023 -0.007 45.028 | fixed in x only; the rest through contact and springs | 0.982 | 1.25 deg | 0.0113 | 112 |
| `f17_crib_long_12_1000_push1_k50_d1` | 16 (E_L6) | 0.008 -6.24 22.74 | contact and holding springs only | 0.438 | 1.18 deg | 0.00787 | 87.6 |
| `f17_crib_long_12_1000_push1_k50_d1` | 5 (E_L6) | -0.002 6.253 22.736 | contact and holding springs only | 0.438 | 1.18 deg | 0.00791 | 87.2 |
| `f17_crib_long_12_1000_push1_k50_d1` | 14 (E_L11) | 6.247 0.012 40.26 | contact and holding springs only | 0.872 | 1.35 deg | 0.0158 | 73.5 |
| `f17_crib_long_12_1000_push1_k50_d1` | 10 (E_L2) | -0.061 6.247 8.739 | contact and holding springs only | 0.137 | 1.02 deg | 0.00536 | 66.5 |
| `f17_crib_long_12_1000_push1_k50_d1` | 7 (E_L2) | -0.005 -6.246 8.751 | contact and holding springs only | 0.137 | 1.02 deg | 0.00535 | 66.5 |
| `f17_crib_long_12_1000_push1_k50_d1` | 17 (E_L4) | -0.047 6.243 15.742 | contact and holding springs only | 0.272 | 1.11 deg | 0.0102 | 49.7 |
| `f17_crib_long_12_1000_push1_k50_d1` | 3 (E_L4) | 0.04 -6.244 15.735 | contact and holding springs only | 0.271 | 1.11 deg | 0.0102 | 49.7 |
| `f17_crib_long_12_1000_push1_k50_d1` | 18 (E_L1) | -6.257 -0.006 5.257 | contact and holding springs only | 0.00143 | 4.8 deg | 0.0264 | 38.9 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 3 (E_L4) | 0.04 -6.244 15.735 | contact and holding springs only | 3.04e+05 | 49.2 deg | 2.33 | 1.3e+05 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 21 (E_L3) | -6.246 -0.025 12.247 | contact and holding springs only | 4.37e+05 | 178 deg | 4.61 | 9.49e+04 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 22 (E_L3) | 6.25 0.051 12.257 | contact and holding springs only | 3.2e+05 | 80.2 deg | 3.45 | 9.28e+04 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 12 (E_L5) | 6.254 -0.048 19.243 | contact and holding springs only | 1.77e+05 | 90.6 deg | 4.84 | 3.65e+04 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 8 (E_L5) | -6.246 0.108 19.244 | contact and holding springs only | 1.16e+05 | 37.1 deg | 4.08 | 2.86e+04 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 17 (E_L4) | -0.047 6.243 15.742 | contact and holding springs only | 3.32e+05 | 177 deg | 11.9 | 2.79e+04 |
| `f17_crib_long_12_1000_push1_k5_d1_lb3040` | 10 (E_L2) | -0.061 6.247 8.739 | contact and holding springs only | 1.56e+05 | 89.8 deg | 6.41 | 2.43e+04 |
| `f17_crib_long_12_1000_push1_k5_d2` | 7 (E_L2) | -0.005 -6.246 8.751 | contact and holding springs only | 1.86e+04 | 26.6 deg | 1.01 | 1.85e+04 |
| `f17_crib_long_12_1000_push1_k5_d2` | 4 (E_L8) | 0.054 -6.24 29.731 | contact and holding springs only | 4.77e+03 | 49.5 deg | 3.67 | 1.3e+03 |
| `f17_crib_long_8_1000` | 5 (E_L3) | -6.252 0.106 12.244 | contact and holding springs only | 0.013 | 0.0714 deg | 0.000876 | 32.3 |
| `f17_crib_long_8_1000` | 8 (E_L3) | 6.257 -0.004 12.257 | contact and holding springs only | 0.0176 | 0.0729 deg | 0.00125 | 26.6 |
| `f17_crib_long_8_1000` | 15 (E_L5) | 6.253 0.045 19.246 | contact and holding springs only | 0.0306 | 0.0935 deg | 0.0028 | 18.1 |
| `f17_crib_long_8_1000` | 13 (E_L5) | -6.252 0.164 19.247 | contact and holding springs only | 0.0246 | 0.0752 deg | 0.00229 | 17.8 |
| `f17_crib_long_8_1000` | 3 (E_L4) | -0.038 -6.243 15.727 | contact and holding springs only | 0.0211 | 0.0409 deg | 0.00176 | 16.9 |
| `f17_crib_long_8_1000` | 4 (E_L4) | 0.014 6.243 15.729 | contact and holding springs only | 0.0212 | 0.0409 deg | 0.00177 | 16.9 |
| `f17_crib_long_8_1000` | 10 (E_L6) | -0.05 6.245 22.728 | contact and holding springs only | 0.0343 | 0.0524 deg | 0.00366 | 12.4 |
| `f17_crib_long_8_1000` | 14 (E_L6) | 0.069 -6.247 22.731 | contact and holding springs only | 0.0344 | 0.0525 deg | 0.00368 | 12.4 |
| `f17_crib_short_12_1000` | 20 (E_L7) | -3.252 -0.008 26.239 | contact and holding springs only | 0.0679 | 0.25 deg | 0.000894 | 122 |
| `f17_crib_short_12_1000` | 4 (E_L9) | -3.249 0.01 33.252 | contact and holding springs only | 0.101 | 0.275 deg | 0.00131 | 112 |
| `f17_crib_short_12_1000` | 17 (E_L8) | 0.064 3.261 29.74 | contact and holding springs only | 0.0887 | 0.247 deg | 0.00129 | 99.5 |
| `f17_crib_short_12_1000` | 14 (E_L8) | 0.006 -3.239 29.746 | contact and holding springs only | 0.0886 | 0.246 deg | 0.0013 | 99.1 |
| `f17_crib_short_12_1000` | 2 (E_L9) | 3.262 0.12 33.245 | contact and holding springs only | 0.112 | 0.281 deg | 0.0017 | 92.6 |
| `f17_crib_short_12_1000` | 12 (E_L5) | -3.229 -0.063 19.243 | contact and holding springs only | 0.0392 | 0.207 deg | 0.000819 | 89.1 |
| `f17_crib_short_12_1000` | 13 (E_L10) | -0.036 -3.247 36.748 | contact and holding springs only | 0.123 | 0.267 deg | 0.00192 | 87 |
| `f17_crib_short_12_1000` | 5 (E_L10) | -0.031 3.248 36.763 | contact and holding springs only | 0.123 | 0.267 deg | 0.00193 | 86.6 |
| `f17_crib_short_12_1000` | 18 (E_L7) | 3.277 0.11 26.234 | contact and holding springs only | 0.0782 | 0.25 deg | 0.0015 | 79.1 |
| `f17_crib_short_12_1000` | 9 (E_L6) | 0.052 3.25 22.762 | contact and holding springs only | 0.0575 | 0.211 deg | 0.0013 | 70.7 |
| `f17_crib_short_12_1000` | 19 (E_L6) | -0.096 -3.246 22.754 | contact and holding springs only | 0.0572 | 0.211 deg | 0.00131 | 70.1 |
| `f17_crib_short_12_1000` | 3 (E_L3) | -3.256 0.057 12.246 | contact and holding springs only | 0.0166 | 0.148 deg | 0.000778 | 52.4 |
| `f17_crib_short_12_1000` | 7 (E_L5) | 3.256 -0.009 19.244 | contact and holding springs only | 0.0491 | 0.207 deg | 0.00165 | 50.1 |
| `f17_crib_short_12_1000` | 10 (E_L4) | -0.033 3.254 15.745 | contact and holding springs only | 0.0312 | 0.161 deg | 0.00134 | 42.8 |
| `f17_crib_short_12_1000` | 8 (E_L4) | -0.013 -3.251 15.751 | contact and holding springs only | 0.0313 | 0.161 deg | 0.00134 | 42.8 |
| `f17_crib_short_12_1000` | 1 (E_STEEL) | 0.009 0.023 41.672 | contact and holding springs only | 0.15 | 0.261 deg | 0.00521 | 38 |
| `f17_crib_short_12_1000` | 16 (E_L3) | 3.239 0.059 12.243 | contact and holding springs only | 0.0253 | 0.149 deg | 0.00181 | 27.4 |
| `f17_crib_short_12_1000_push` | 3 (E_L3) | -3.256 0.057 12.246 | contact and holding springs only | 0.218 | 1.35 deg | 0.000488 | 898 |
| `f17_crib_short_12_1000_push` | 20 (E_L7) | -3.252 -0.008 26.239 | contact and holding springs only | 0.556 | 1.57 deg | 0.0011 | 741 |
| `f17_crib_short_12_1000_push` | 12 (E_L5) | -3.229 -0.063 19.243 | contact and holding springs only | 0.377 | 1.5 deg | 0.000893 | 695 |
| `f17_crib_short_12_1000_push` | 4 (E_L9) | -3.249 0.01 33.252 | contact and holding springs only | 0.748 | 1.62 deg | 0.00153 | 660 |
| `f17_crib_short_12_1000_push` | 13 (E_L10) | -0.036 -3.247 36.748 | contact and holding springs only | 0.839 | 1.59 deg | 0.0021 | 522 |
| `f17_crib_short_12_1000_push` | 5 (E_L10) | -0.031 3.248 36.763 | contact and holding springs only | 0.839 | 1.59 deg | 0.00211 | 520 |
| `f17_crib_short_12_1000_push` | 2 (E_L9) | 3.262 0.12 33.245 | contact and holding springs only | 0.741 | 1.62 deg | 0.00205 | 491 |
| `f17_crib_short_12_1000_push` | 14 (E_L8) | 0.006 -3.239 29.746 | contact and holding springs only | 0.641 | 1.56 deg | 0.00208 | 430 |
| `f17_crib_short_12_1000_push` | 17 (E_L8) | 0.064 3.261 29.74 | contact and holding springs only | 0.641 | 1.56 deg | 0.00208 | 429 |
| `f17_crib_short_12_1000_push` | 18 (E_L7) | 3.277 0.11 26.234 | contact and holding springs only | 0.544 | 1.57 deg | 0.00204 | 392 |
| `f17_crib_short_12_1000_push` | 9 (E_L6) | 0.052 3.25 22.762 | contact and holding springs only | 0.45 | 1.49 deg | 0.00208 | 333 |
| `f17_crib_short_12_1000_push` | 19 (E_L6) | -0.096 -3.246 22.754 | contact and holding springs only | 0.45 | 1.49 deg | 0.00209 | 332 |
| `f17_crib_short_12_1000_push` | 1 (E_STEEL) | 0.009 0.023 41.672 | fixed in x only; the rest through contact and springs | 0.98 | 1.56 deg | 0.00446 | 284 |
| `f17_crib_short_12_1000_push` | 7 (E_L5) | 3.256 -0.009 19.244 | contact and holding springs only | 0.355 | 1.51 deg | 0.00236 | 255 |
| `f17_crib_short_12_1000_push` | 11 (E_L2) | -0.023 3.237 8.754 | contact and holding springs only | 0.112 | 1.2 deg | 0.00158 | 194 |
| `f17_crib_short_12_1000_push` | 6 (E_L2) | -0.011 -3.236 8.745 | contact and holding springs only | 0.111 | 1.2 deg | 0.00159 | 192 |
| `f17_crib_short_12_1000_push` | 8 (E_L4) | -0.013 -3.251 15.751 | contact and holding springs only | 0.269 | 1.38 deg | 0.00267 | 185 |
| `f17_crib_short_12_1000_push` | 10 (E_L4) | -0.033 3.254 15.745 | contact and holding springs only | 0.269 | 1.38 deg | 0.00267 | 184 |
| `f17_crib_short_12_1000_push` | 16 (E_L3) | 3.239 0.059 12.243 | contact and holding springs only | 0.176 | 1.37 deg | 0.003 | 133 |
| `f17_crib_short_12_1000_push1` | 3 (E_L3) | -3.256 0.057 12.246 | contact and holding springs only | 0.218 | 1.35 deg | 0.000488 | 898 |
| `f17_crib_short_12_1000_push1` | 20 (E_L7) | -3.252 -0.008 26.239 | contact and holding springs only | 0.556 | 1.57 deg | 0.0011 | 741 |
| `f17_crib_short_12_1000_push1` | 12 (E_L5) | -3.229 -0.063 19.243 | contact and holding springs only | 0.377 | 1.5 deg | 0.000893 | 695 |
| `f17_crib_short_12_1000_push1` | 4 (E_L9) | -3.249 0.01 33.252 | contact and holding springs only | 0.748 | 1.62 deg | 0.00153 | 660 |
| `f17_crib_short_12_1000_push1` | 13 (E_L10) | -0.036 -3.247 36.748 | contact and holding springs only | 0.839 | 1.59 deg | 0.0021 | 522 |
| `f17_crib_short_12_1000_push1` | 5 (E_L10) | -0.031 3.248 36.763 | contact and holding springs only | 0.839 | 1.59 deg | 0.00211 | 520 |
| `f17_crib_short_12_1000_push1` | 2 (E_L9) | 3.262 0.12 33.245 | contact and holding springs only | 0.741 | 1.62 deg | 0.00205 | 491 |
| `f17_crib_short_12_1000_push1` | 14 (E_L8) | 0.006 -3.239 29.746 | contact and holding springs only | 0.641 | 1.56 deg | 0.00208 | 430 |
| `f17_crib_short_12_1000_push1` | 17 (E_L8) | 0.064 3.261 29.74 | contact and holding springs only | 0.641 | 1.56 deg | 0.00208 | 429 |
| `f17_crib_short_12_1000_push1` | 18 (E_L7) | 3.277 0.11 26.234 | contact and holding springs only | 0.544 | 1.57 deg | 0.00204 | 392 |
| `f17_crib_short_12_1000_push1` | 9 (E_L6) | 0.052 3.25 22.762 | contact and holding springs only | 0.45 | 1.49 deg | 0.00208 | 333 |
| `f17_crib_short_12_1000_push1` | 19 (E_L6) | -0.096 -3.246 22.754 | contact and holding springs only | 0.45 | 1.49 deg | 0.00209 | 332 |
| `f17_crib_short_12_1000_push1` | 1 (E_STEEL) | 0.009 0.023 41.672 | fixed in x only; the rest through contact and springs | 0.98 | 1.56 deg | 0.00446 | 284 |
| `f17_crib_short_12_1000_push1` | 7 (E_L5) | 3.256 -0.009 19.244 | contact and holding springs only | 0.355 | 1.51 deg | 0.00236 | 255 |
| `f17_crib_short_12_1000_push1` | 11 (E_L2) | -0.023 3.237 8.754 | contact and holding springs only | 0.112 | 1.2 deg | 0.00158 | 194 |
| `f17_crib_short_12_1000_push1` | 6 (E_L2) | -0.011 -3.236 8.745 | contact and holding springs only | 0.111 | 1.2 deg | 0.00159 | 192 |
| `f17_crib_short_12_1000_push1` | 8 (E_L4) | -0.013 -3.251 15.751 | contact and holding springs only | 0.269 | 1.38 deg | 0.00267 | 185 |
| `f17_crib_short_12_1000_push1` | 10 (E_L4) | -0.033 3.254 15.745 | contact and holding springs only | 0.269 | 1.38 deg | 0.00267 | 184 |
| `f17_crib_short_12_1000_push1` | 16 (E_L3) | 3.239 0.059 12.243 | contact and holding springs only | 0.176 | 1.37 deg | 0.003 | 133 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 3 (E_L3) | -3.256 0.057 12.246 | contact and holding springs only | 0.221 | 1.35 deg | 0.000493 | 895 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 20 (E_L7) | -3.252 -0.008 26.239 | contact and holding springs only | 0.557 | 1.57 deg | 0.0011 | 738 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 12 (E_L5) | -3.229 -0.063 19.243 | contact and holding springs only | 0.378 | 1.49 deg | 0.000908 | 684 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 4 (E_L9) | -3.249 0.01 33.252 | contact and holding springs only | 0.749 | 1.62 deg | 0.00154 | 657 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 13 (E_L10) | -0.036 -3.247 36.748 | contact and holding springs only | 0.839 | 1.59 deg | 0.00208 | 528 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 5 (E_L10) | -0.031 3.248 36.763 | contact and holding springs only | 0.84 | 1.59 deg | 0.00209 | 526 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 2 (E_L9) | 3.262 0.12 33.245 | contact and holding springs only | 0.742 | 1.62 deg | 0.00204 | 494 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 14 (E_L8) | 0.006 -3.239 29.746 | contact and holding springs only | 0.642 | 1.55 deg | 0.00207 | 433 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 17 (E_L8) | 0.064 3.261 29.74 | contact and holding springs only | 0.642 | 1.55 deg | 0.00207 | 432 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 18 (E_L7) | 3.277 0.11 26.234 | contact and holding springs only | 0.546 | 1.57 deg | 0.00203 | 395 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 9 (E_L6) | 0.052 3.25 22.762 | contact and holding springs only | 0.451 | 1.49 deg | 0.00208 | 334 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 19 (E_L6) | -0.096 -3.246 22.754 | contact and holding springs only | 0.452 | 1.49 deg | 0.00209 | 333 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 1 (E_STEEL) | 0.009 0.023 41.672 | fixed in x only; the rest through contact and springs | 0.98 | 1.56 deg | 0.00443 | 286 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 7 (E_L5) | 3.256 -0.009 19.244 | contact and holding springs only | 0.357 | 1.51 deg | 0.00235 | 257 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 11 (E_L2) | -0.023 3.237 8.754 | contact and holding springs only | 0.113 | 1.2 deg | 0.00159 | 194 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 6 (E_L2) | -0.011 -3.236 8.745 | contact and holding springs only | 0.112 | 1.2 deg | 0.0016 | 192 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 8 (E_L4) | -0.013 -3.251 15.751 | contact and holding springs only | 0.27 | 1.38 deg | 0.00265 | 186 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 10 (E_L4) | -0.033 3.254 15.745 | contact and holding springs only | 0.27 | 1.38 deg | 0.00266 | 186 |
| `f17_crib_short_12_1000_push1_k0p5_d1` | 16 (E_L3) | 3.239 0.059 12.243 | contact and holding springs only | 0.177 | 1.37 deg | 0.003 | 134 |
| `f17_crib_short_12_1000_push1_k5_d2` | 14 (E_L8) | 0.006 -3.239 29.746 | contact and holding springs only | 0.655 | 1.59 deg | 0.00118 | 776 |
| `f17_crib_short_12_1000_push1_k5_d2` | 8 (E_L4) | -0.013 -3.251 15.751 | contact and holding springs only | 0.3 | 1.43 deg | 0.000688 | 774 |
| `f17_crib_short_12_1000_push1_k5_d2` | 19 (E_L6) | -0.096 -3.246 22.754 | contact and holding springs only | 0.47 | 1.53 deg | 0.00103 | 699 |
| `f17_crib_short_12_1000_push1_k5_d2` | 13 (E_L10) | -0.036 -3.247 36.748 | contact and holding springs only | 0.848 | 1.63 deg | 0.00192 | 580 |
| `f17_crib_short_12_1000_push1_k5_d2` | 2 (E_L9) | 3.262 0.12 33.245 | contact and holding springs only | 0.743 | 1.57 deg | 0.00197 | 507 |
| `f17_crib_short_12_1000_push1_k5_d2` | 4 (E_L9) | -3.249 0.01 33.252 | contact and holding springs only | 0.743 | 1.57 deg | 0.00197 | 506 |
| `f17_crib_short_12_1000_push1_k5_d2` | 5 (E_L10) | -0.031 3.248 36.763 | contact and holding springs only | 0.846 | 1.61 deg | 0.00223 | 498 |
| `f17_crib_short_12_1000_push1_k5_d2` | 17 (E_L8) | 0.064 3.261 29.74 | contact and holding springs only | 0.647 | 1.59 deg | 0.00192 | 473 |
| `f17_crib_short_12_1000_push1_k5_d2` | 20 (E_L7) | -3.252 -0.008 26.239 | contact and holding springs only | 0.549 | 1.52 deg | 0.00203 | 392 |
| `f17_crib_short_12_1000_push1_k5_d2` | 18 (E_L7) | 3.277 0.11 26.234 | contact and holding springs only | 0.549 | 1.52 deg | 0.00203 | 392 |
| `f17_crib_short_12_1000_push1_k5_d2` | 9 (E_L6) | 0.052 3.25 22.762 | contact and holding springs only | 0.455 | 1.53 deg | 0.00217 | 325 |
| `f17_crib_short_12_1000_push1_k5_d2` | 7 (E_L5) | 3.256 -0.009 19.244 | contact and holding springs only | 0.364 | 1.44 deg | 0.00208 | 287 |
| `f17_crib_short_12_1000_push1_k5_d2` | 12 (E_L5) | -3.229 -0.063 19.243 | contact and holding springs only | 0.364 | 1.44 deg | 0.0021 | 285 |
| `f17_crib_short_12_1000_push1_k5_d2` | 1 (E_STEEL) | 0.009 0.023 41.672 | fixed in y only; the rest through contact and springs | 0.981 | 1.57 deg | 0.00526 | 241 |
| `f17_crib_short_12_1000_push1_k5_d2` | 3 (E_L3) | -3.256 0.057 12.246 | contact and holding springs only | 0.192 | 1.29 deg | 0.00207 | 195 |
| `f17_crib_short_12_1000_push1_k5_d2` | 16 (E_L3) | 3.239 0.059 12.243 | contact and holding springs only | 0.192 | 1.29 deg | 0.00207 | 194 |
| `f17_crib_short_12_1000_push1_k5_d2` | 10 (E_L4) | -0.033 3.254 15.745 | contact and holding springs only | 0.271 | 1.44 deg | 0.00261 | 194 |
| `f17_crib_short_12_1000_push1_k5_d2` | 11 (E_L2) | -0.023 3.237 8.754 | contact and holding springs only | 0.106 | 1.16 deg | 0.00366 | 80.5 |
| `f17_crib_short_12_1000_push3` | 1 (E_STEEL) | 0.009 0.023 41.672 | fixed in x only; the rest through contact and springs | 2.95 | 3.9 deg | 0.0162 | 226 |
| `f17_crib_short_12_700` | 2 (E_L7) | -3.261 -0.022 26.25 | contact and holding springs only | 0.0683 | 0.251 deg | 0.000857 | 127 |
| `f17_crib_short_12_700` | 8 (E_L9) | -3.232 -0.077 33.251 | contact and holding springs only | 0.102 | 0.276 deg | 0.00127 | 116 |
| `f17_crib_short_12_700` | 17 (E_L8) | -0.11 3.252 29.748 | contact and holding springs only | 0.0889 | 0.247 deg | 0.00123 | 105 |
| `f17_crib_short_12_700` | 10 (E_L8) | -0.007 -3.26 29.743 | contact and holding springs only | 0.089 | 0.248 deg | 0.00124 | 104 |
| `f17_crib_short_12_700` | 14 (E_L9) | 3.244 -0.117 33.257 | contact and holding springs only | 0.112 | 0.283 deg | 0.00165 | 95.6 |
| `f17_crib_short_12_700` | 15 (E_L5) | -3.228 -0.031 19.25 | contact and holding springs only | 0.0394 | 0.208 deg | 0.000786 | 93.3 |
| `f17_crib_short_12_700` | 19 (E_L10) | -0.113 3.247 36.744 | contact and holding springs only | 0.124 | 0.268 deg | 0.00186 | 90 |
| `f17_crib_short_12_700` | 12 (E_L10) | -0.015 -3.248 36.749 | contact and holding springs only | 0.124 | 0.268 deg | 0.00187 | 89.6 |
| `f17_crib_short_12_700` | 3 (E_L7) | 3.255 -0.077 26.246 | contact and holding springs only | 0.0786 | 0.252 deg | 0.00143 | 83.3 |
| `f17_crib_short_12_700` | 13 (E_L6) | -0.097 3.253 22.747 | contact and holding springs only | 0.0575 | 0.212 deg | 0.00125 | 73.9 |
| `f17_crib_short_12_700` | 9 (E_L6) | -0.021 -3.251 22.747 | contact and holding springs only | 0.0576 | 0.212 deg | 0.00125 | 73.8 |
| `f17_crib_short_12_700` | 5 (E_L3) | -3.258 0 12.241 | contact and holding springs only | 0.0167 | 0.149 deg | 0.000743 | 55.2 |
| `f17_crib_short_12_700` | 4 (E_L5) | 3.241 -0.043 19.258 | contact and holding springs only | 0.0493 | 0.208 deg | 0.00159 | 52.5 |
| `f17_crib_short_12_700` | 11 (E_L4) | -0.045 3.253 15.749 | contact and holding springs only | 0.0314 | 0.162 deg | 0.00129 | 44.8 |
| `f17_crib_short_12_700` | 18 (E_L4) | -0.023 -3.252 15.746 | contact and holding springs only | 0.0314 | 0.162 deg | 0.0013 | 44.5 |
| `f17_crib_short_12_700` | 1 (E_L11) | 0.003 0.024 41.426 | contact and holding springs only | 0.149 | 0.265 deg | 0.00578 | 34.2 |
| `f17_crib_short_12_700` | 6 (E_L3) | 3.247 -0.04 12.253 | contact and holding springs only | 0.0255 | 0.15 deg | 0.00173 | 28.9 |
| `f17_crib_short_8_1000` | 5 (E_L5) | -3.266 0.094 19.247 | contact and holding springs only | 0.0291 | 0.123 deg | 0.00131 | 37.6 |
| `f17_crib_short_8_1000` | 3 (E_L5) | 3.244 -0.025 19.25 | contact and holding springs only | 0.0368 | 0.129 deg | 0.00169 | 34.3 |
| `f17_crib_short_8_1000` | 9 (E_L3) | -3.256 0.068 12.245 | contact and holding springs only | 0.0139 | 0.0981 deg | 0.000908 | 32.9 |
| `f17_crib_short_8_1000` | 4 (E_L6) | -0.05 -3.252 22.744 | contact and holding springs only | 0.0416 | 0.115 deg | 0.00194 | 31.2 |
| `f17_crib_short_8_1000` | 12 (E_L6) | -0.037 3.271 22.752 | contact and holding springs only | 0.0416 | 0.115 deg | 0.00195 | 31 |
| `f17_crib_short_8_1000` | 2 (E_L4) | -0.06 3.254 15.752 | contact and holding springs only | 0.0244 | 0.0955 deg | 0.0013 | 30.7 |
| `f17_crib_short_8_1000` | 8 (E_L4) | -0.085 -3.23 15.745 | contact and holding springs only | 0.0244 | 0.0955 deg | 0.00131 | 30.6 |
| `f17_crib_short_8_1000` | 10 (E_L3) | 3.258 0.074 12.247 | contact and holding springs only | 0.0202 | 0.099 deg | 0.00148 | 24.5 |
| `f17_crib_short_8_1000` | 6 (E_L2) | -0.002 -3.256 8.738 | contact and holding springs only | 0.0106 | 0.0613 deg | 0.00128 | 16.2 |
| `f17_crib_short_8_1000` | 11 (E_L2) | -0.079 3.249 8.758 | contact and holding springs only | 0.0106 | 0.0613 deg | 0.00128 | 16.1 |
| `f17_crib_short_8_1000` | 1 (E_STEEL) | -0.004 -0.009 27.667 | contact and holding springs only | 0.0568 | 0.109 deg | 0.00518 | 14.8 |
| `f17_crib_short_8_1000_push1_k0p5_d1` | 13 (E_L1) | -3.233 0.037 5.251 | contact and holding springs only | 381 | 47.1 deg | 2.38 | 163 |
| `f17_crib_short_8_1000_push1_k5_d2` | 6 (E_L2) | -0.002 -3.256 8.738 | contact and holding springs only | 0.316 | 2.04 deg | 0.0011 | 590 |
| `f17_crib_short_8_1000_push1_k5_d2` | 8 (E_L4) | -0.085 -3.23 15.745 | contact and holding springs only | 0.545 | 2.19 deg | 0.00163 | 553 |
| `f17_crib_short_8_1000_push1_k5_d2` | 4 (E_L6) | -0.05 -3.252 22.744 | contact and holding springs only | 0.807 | 2.28 deg | 0.00228 | 517 |
| `f17_crib_short_8_1000_push1_k5_d2` | 12 (E_L6) | -0.037 3.271 22.752 | contact and holding springs only | 0.779 | 2.27 deg | 0.00265 | 434 |
| `f17_crib_short_8_1000_push1_k5_d2` | 2 (E_L4) | -0.06 3.254 15.752 | contact and holding springs only | 0.497 | 2.29 deg | 0.00259 | 336 |
| `f17_crib_short_8_1000_push1_k5_d2` | 3 (E_L5) | 3.244 -0.025 19.25 | contact and holding springs only | 0.646 | 2.19 deg | 0.00428 | 234 |
| `f17_crib_short_8_1000_push1_k5_d2` | 5 (E_L5) | -3.266 0.094 19.247 | contact and holding springs only | 0.646 | 2.19 deg | 0.00428 | 234 |
| `f17_crib_short_8_1000_push1_k5_d2` | 1 (E_STEEL) | -0.004 -0.009 27.667 | fixed in y only; the rest through contact and springs | 0.976 | 2.18 deg | 0.00619 | 222 |
| `f17_crib_short_8_1000_push1_k5_d2` | 11 (E_L2) | -0.079 3.249 8.758 | contact and holding springs only | 0.22 | 2.16 deg | 0.00339 | 169 |
| `f17_crib_short_8_1000_push1_k5_d2` | 7 (E_L1) | 3.241 0.088 5.258 | contact and holding springs only | 0.15 | 1.92 deg | 0.00319 | 145 |
| `f17_crib_short_8_1000_push1_k5_d2` | 13 (E_L1) | -3.233 0.037 5.251 | contact and holding springs only | 0.151 | 1.92 deg | 0.0032 | 145 |
| `f17_crib_short_8_1000_push1_k5_d2` | 9 (E_L3) | -3.256 0.068 12.245 | contact and holding springs only | 0.374 | 2.1 deg | 0.00558 | 128 |
| `f17_crib_short_8_1000_push1_k5_d2` | 10 (E_L3) | 3.258 0.074 12.247 | contact and holding springs only | 0.374 | 2.1 deg | 0.00563 | 127 |

## How to use it on a model that stops

1. Run the census on the input file. Fix anything held by nothing or by springs alone before solving.
2. If the solve stops at once, the cause is in the census or the contact is open everywhere at the start. If it stops later, read where and how: a swinging contact count and a shrinking increment point at a body that is rocking or sliding.
3. Read the motion at the last saved state. The body that rides is the one to look at; its row says what holds it.
4. If holding springs were needed to get an answer, read their share. Above a few per cent, the answer belongs to the springs: rerun with them ten times softer and ten times stiffer, and rate on neither unless the two agree.
5. Keep the run folder of a stopped run until it has been read; the reading costs seconds and no solve.

What it does not do: it does not say why a held body is overloaded, and it reads only the last saved state unless the run saved more. Tables: `results/tables/diagnose_runs.csv`, `diagnose_bodies.csv`.

