# Finding the body that is not held

A contact model stops with "too many cutbacks" for several unlike reasons, and the message is the same for all of them. This page is the tool that tells them apart. It reads the files CalculiX leaves in a run folder and nothing else, so it works on any CalculiX model with solid elements, finished or stopped: `osj/diagnose.py`, run through `analysis/27_diagnose.py <run folder>`.

## What it reads and what it says

| reading | from | what it gives | what it flags |
|---|---|---|---|
| census | `.inp` | the bodies (connected pieces of mesh) and what holds each: fixed nodes, ties, contact pairs, springs | a body held by nothing; a body held by springs alone; a body that only friction stops from sliding |
| convergence | `.sta`, `.cvg` | increments, cutbacks, first and last increment size, the contact count and residual over the last iterations | no increment at all (a failure at the start); a contact count swinging by more than 10 % as it dies; residuals above 1,000 % |
| motion | `.frd`, `.sta` | at the last converged state: for each body, the rigid shift and turn fitted to its displacements by least squares and the deformation left over; for every two bodies that touch, how far one has traveled against the other | a body that has traveled against everything it touches by at least 10 times its own deformation and at least 0.001 of its own size: it is riding, not straining. What the solver wrote after its last converged increment is left out: it is an iteration that failed, not a state |
| springs | `.inp`, `.frd` | the force in the holding springs against the applied load | springs carrying more than 2 % of the load: the helper is doing structural work |

The census can be run before solving: it needs only the input file. The other three need a run, and work on one that stopped, read at its last saved state.

## Three small models with a known answer

A 2 in (50.8 mm) steel block stands on a fixed block, held by contact with a friction of 0.3 and pressed down by 100 lb (445 N), so friction can carry 30 lb (133 N) sideways. `diag_held` pushes it sideways with 20 lb (89 N). `diag_springs` pushes with 60 lb (267 N) and adds weak springs so the solver finds an answer. `diag_loose` pushes with 60 lb (267 N) and no springs.

| run | increments | ended at step, step time | cutbacks | springs' share of the load | what the tool says |
|---|---|---|---|---|---|
| `diag_held` | 6 | 2, 1 | 0 | 0.0 % | Ran to the end: 6 increments, 0 cutbacks. Largest travel between touching bodies: 1 on 2 6.52e-06. |
| `diag_springs` | 6 | 2, 1 | 0 | 25.7 % | Ran to the end: 6 increments, 0 cutbacks. Body 2 (E_STEEL, held by: contact and holding springs only) is riding: it has moved 0.375 to 0.375 against the bodies it touches, with a deformation of 1.1e-06. Largest travel between touching bodies: 1 on 2 0.375. The holding springs carry 25.7 % of the applied load (30 against 117): they are doing structural work, and a reading taken from this run includes them. |
| `diag_loose` | 10 | 2, 0.5 | 15 | 0.0 % | Stopped after increment 10 at step time 0.5 (step 2), with 15 cutbacks; the last increment was 0.000977 against 0.5 at the start. Residual forces reach 52050 %: something is unbalanced as a whole, not locally. 1 bodies are held only through contact; the ones that had traveled furthest when it stopped: 2 (E_STEEL, 0.000348). Largest travel between touching bodies: 1 on 2 0.000348. |

| run | body | held by | shift | turn | deformation | travel against what it touches | riding |
|---|---|---|---|---|---|---|---|
| `diag_held` | 1 (E_BASE) | fixed | 9.43e-08 | 1.43e-06 deg | 1.75e-07 | 6.52e-06 | no |
| `diag_held` | 2 (E_STEEL) | contact only: friction is all that stops it sliding | 7.54e-06 | 0.000119 deg | 4.42e-07 | 6.52e-06 | no |
| `diag_springs` | 1 (E_BASE) | fixed | 1.15e-07 | 2.62e-06 deg | 2.17e-07 | 0.375 | no |
| `diag_springs` | 2 (E_STEEL) | contact and holding springs only | 0.375 | 0.0003 deg | 1.14e-06 | 0.375 | yes |
| `diag_loose` | 1 (E_BASE) | fixed | 1.14e-07 | 2.15e-06 deg | 1.96e-07 | 0.000348 | no |
| `diag_loose` | 2 (E_STEEL) | contact only: friction is all that stops it sliding | 0.000349 | 0.000178 deg | 5.04e-07 | 0.000348 | no |

Read together: the held block strains and does not ride. The sprung block rides on its springs, which carry a large share of the side load: the run finishes, and a reading taken from it would be a reading of the springs. The loose block has no answer: the solve cuts its increment back until it stops, the residuals run to thousands of per cent, and the census had already said that only friction holds it.

## How to use it on a model that stops

1. Run the census on the input file. Fix anything held by nothing or by springs alone before solving.
2. If the solve stops at once, the cause is in the census or the contact is open everywhere at the start. If it stops later, read where and how: a swinging contact count and a shrinking increment point at a body that is rocking or sliding.
3. Read the motion at the last converged state. The body that rides, or the one that had traveled furthest against its neighbors when the solve stopped, is the one to look at; its row says what holds it.
4. If holding springs were needed to get an answer, read their share. Above a few per cent, the answer belongs to the springs: rerun with them ten times softer and ten times stiffer, and rate on neither unless the two agree.
5. Keep the run folder of a stopped run until it has been read; the reading costs seconds and no solve.

What it does not do: it does not say why a held body is overloaded, and it reads only the last saved state unless the run saved more. Tables: `results/tables/diagnose_runs.csv`, `diagnose_bodies.csv`.

