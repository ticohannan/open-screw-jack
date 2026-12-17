# SolidWorks hand-off

How the designs and analyses in this repo reach the SolidWorks + Claude project
([`sw-claude-kit`](https://github.com/ticohannan/sw-claude-kit), parts workspace
[`sw-parts`](https://github.com/ticohannan/sw-parts)), what that project can already do with them, and what
has to be built there first. Parts, assemblies and studies built from these specs, and their results beside this repo's, are in [`solidworks/`](../../solidworks/README.md).

## Summary

- **To hand a design over, follow [`HANDOVER.md`](HANDOVER.md).** It is the step-by-step runbook: what to copy, the exact commands, the prompts for the workstation session, and what to expect back.
- **Ready now:** 37 part specs, 9 assemblies and 10 analysis studies, written in the kit's own formats and
  checked with the kit's offline tools (first at kit 0.17.3, commit `bab722e`): every part previews as a valid single
  solid, every assembly passes placement and interference in all configurations, every study spec loads.
- **Added on 2026-11-25:** the low-clearance jacks X1 and X2, the joist jacks J1 and J1-C, and a study of the
  base plate round the recessed nut.
- **The kit checks have found two things so far.** The tall cost build's screw bottomed in the post (the bore is
  now 9 in deep). The request checker now reads assembly and analysis requests (G13 done).
- **Parts, assemblies and static, buckling and plastic-collapse studies run in SolidWorks** (kit gaps G1, G2, G5, G10 and G13 are done). The runner applies fixed supports only (G15), so a study whose open-solver case holds a face in one direction is written with a fixed-support twin of that case.
- **What needs new kit tools:** contact between parts, plastic collapse, wood as an orthotropic material, and
  three thread sizes. These are listed with a proof test each in [`KIT_GAPS.md`](KIT_GAPS.md).
- **What stays in Python:** the code checks (AISC, NDS), the rocking estimate and the cost model. SolidWorks
  has no equivalent; the hand-off carries their results as reference numbers in [`designs.json`](designs.json).

## What is in this folder

| Path | What it is |
|---|---|
| `sw-parts/specs/*.json` | partspec part specs in mm, displayed in inches (IPS). One welded body per weldment, fused into one solid. |
| `sw-parts/specs/*.asm.json` | assembly specs: components on the jack axis, screw travel as a parameter, configurations. |
| `sw-parts/requests/*.md` | one request per assembly and one per study, in the sw-parts request format. |
| `sw-parts/drafts/<part>/` | the kit's offline preview image and metrics (volumes per step) for each part. |
| `sw-parts/sim/<study>/study.json` | simulation study specs in the kit's `simspec` format, with the expected values and tolerances in `_benchmark`. |
| [`HANDOVER.md`](HANDOVER.md) | the runbook: who does what, commands, prompts, expected results, what can go wrong. |
| `copy_to_sw_parts.sh` | copies the specs, previews and requests of one or more designs into a clone of `sw-parts` (Git Bash). It does not commit. |
| `designs.json` | every design (all 23): parameters, cut list, welds, limit states and allowables, in inches and pounds. |
| `manifest.json` | which parts make which assembly; the list of studies. |
| `kit_check.json` | result of the last offline check. |
| `check_with_kit.py`, `make_requests.py` | regenerate the check and the requests. |
| [`KIT_GAPS.md`](KIT_GAPS.md) | tools missing from the kit, in the order to build them, with a proof test each. |
| [`TEST_MATRIX.md`](TEST_MATRIX.md) | every analysis in this repo against the SolidWorks study that repeats it. |

Designs covered by native parts so far: C1, S1, M1-F, TC, TS, X1, X2, J1 and J1-C. The generator
(`analysis/14_solidworks_handoff.py`) takes any design in `osj/designs.py`; add its key to `KEYS`.

## How to reproduce the check

```
git clone https://github.com/ticohannan/sw-claude-kit
pip install build123d numpy pillow
python analysis/14_solidworks_handoff.py
python handoff/solidworks/check_with_kit.py ../sw-claude-kit
python handoff/solidworks/make_requests.py
```

## How the two projects exchange work

Full steps are in [`HANDOVER.md`](HANDOVER.md). In short, following `sw-parts/requests/_FROM_OTHER_PROJECTS.md`, Route A:

1. **Working copy here.** Change a design in `osj/designs.py`, rerun the three commands above, commit here.
2. **Build copy in sw-parts.** `bash handoff/solidworks/copy_to_sw_parts.sh <sw-parts> parts <design>` copies that design's
   request, specs and previews; commit them in `sw-parts` in a commit that contains nothing else, and push. Each request carries its `Source:` line.
3. **Local build.** The session on the SolidWorks workstation syncs, checks the request, builds the parts and the assembly, and writes `results/<part>/report.md`.
4. **Results back.** The reports are copied into `handoff/solidworks/results/` here with the `sw-parts` commit hash, and the SolidWorks numbers go into `TEST_MATRIX.md`.

## Order of work in the SolidWorks project

| Step | Work | Depends on | Done when |
|---|---|---|---|
| 1 | Build the C1 parts and assembly from the specs as written | kit as it is (0.19 assemblies) | step volumes match `drafts/`, no interference, mass within 3 % of 12.9 lb |
| 2 | Build X1, J1, S1, X2, TC, TS, M1-F, J1-C the same way, one per session | step 1 | same checks |
| 2a | Fix the request checker for assembly and analysis requests (gap G13) | none | `request_check` prints "ready" for `osj_c1_asm` and `osj_v1_pipe_cantilever` |
| 3 | Add the three thread sizes (gap G3) | none | the Acme screws carry their callouts |
| 4 | Simulation runner, static (gaps G1) | kit plan P1 | `osj_v1_pipe_cantilever` static within 3 % |
| 4a | Base plate round the recessed nut | step 4 | `osj_x1_base_plate`, `osj_x2_base_plate` within 20 % |
| 5 | Buckling (G2) | kit plan P2 | V1 buckling within 3 %; six whole-jack studies within 10 % |
| 6 | Contact between parts (G4) | step 4 | nut-on-seat lift-off and plate-on-wood cases in `TEST_MATRIX.md` |
| 7 | Plastic collapse (G5), orthotropic wood (G6) | step 6 | cap-plate collapse curves; bearing-stress profiles |
| 8 | Prismatic drawings with weld symbols, cut-list properties (G8, G9) | none | drawings of `osj_c1_body` pass `drawing_check` |

Steps 1 to 3 need SolidWorks but no new kit code beyond the thread rows. Steps 4 and 5 are already planned in the kit.
Steps 6 and 7 are what SolidWorks adds over the open-source tools here, which bond every joint.

## Conventions used in the specs

- **Units:** specs in mm (the kit's rule); parts display in inches. Studies in mm, N and MPa.
- **Frame:** origin on the jack axis at the underside of the base plate, +Z up, +Y along the beam, +X across it; `base_plane: top`.
  The recessed bases (`osj_x1_base`, `osj_x2_base`) have their origin at the bottom of the nut instead, so nothing is below z = 0.
- **Recessed nut:** plate and nut are one solid, bonded through the plate thickness. The two fillet welds are not modelled.
- **Weldments are one solid.** The kit builds single-body parts, and a welded body is one piece of steel. Weld beads are not modelled.
- **Nut seat:** a 0.5 mm raised ring under the nut, so a load can be applied to a face of the right size.
- **Threads:** cosmetic where the kit's table has the size (1-8 UNC, 3/4-10 UNC); otherwise a plain cylinder at the major diameter.
  For stress work cut the screw to its root diameter (0.847 in for 1-8 UNC, 0.627 in for 3/4-10 UNC, 0.999 in for 1-1/4-5 Acme and 1.196 in for 1-1/2-4 Acme, the last two from the maker's pages), as the `*_fused` parts do.
- **Analysis-only parts** (`*_fused`) repeat the CalculiX models exactly: every joint bonded, nut as a cylinder across flats.
- **Materials for studies** are custom, with their source, because the kit supplies no engineering defaults: E 29,000 ksi, yield 36 ksi.
