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

## How to use it on a model that stops

1. Run the census on the input file. Fix anything held by nothing or by springs alone before solving.
2. If the solve stops at once, the cause is in the census or the contact is open everywhere at the start. If it stops later, read where and how: a swinging contact count and a shrinking increment point at a body that is rocking or sliding.
3. Read the motion at the last saved state. The body that rides is the one to look at; its row says what holds it.
4. If holding springs were needed to get an answer, read their share. Above a few per cent, the answer belongs to the springs: rerun with them ten times softer and ten times stiffer, and rate on neither unless the two agree.
5. Keep the run folder of a stopped run until it has been read; the reading costs seconds and no solve.

What it does not do: it does not say why a held body is overloaded, and it reads only the last saved state unless the run saved more. Tables: `results/tables/diagnose_runs.csv`, `diagnose_bodies.csv`.

