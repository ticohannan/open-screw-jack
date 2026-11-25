# SolidWorks hand-off

How the designs and analyses in this repo reach the SolidWorks + Claude project
([`sw-claude-kit`](https://github.com/ticohannan/sw-claude-kit), parts workspace
[`sw-parts`](https://github.com/ticohannan/sw-parts)), what that project can already do with them, and what
has to be built there first. Nothing has been run in SolidWorks yet.

## Summary

- **Ready now:** 25 part specs, 5 assemblies and 7 analysis studies, written in the kit's own formats and
  checked with the kit's offline tools (kit 0.17.3 at commit `bab722e`): every part previews as a valid single
  solid, every assembly passes placement and interference in all configurations, every study spec loads.
- **The kit check already found one design error.** The tall cost build's screw bottomed in the post before it
  was fully run down. The post bore is now 9 in deep instead of 6-1/2 in.
- **What SolidWorks can reproduce as soon as the kit's simulation runner exists** (kit plan phases P1 and P2):
  the pipe cantilever benchmark, the cap-plate stress, and the whole-jack buckling loads of six designs.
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
| `designs.json` | every design (all 19): parameters, cut list, welds, limit states and allowables, in inches and pounds. |
| `manifest.json` | which parts make which assembly; the list of studies. |
| `kit_check.json` | result of the last offline check. |
| `check_with_kit.py`, `make_requests.py` | regenerate the check and the requests. |
| [`KIT_GAPS.md`](KIT_GAPS.md) | tools missing from the kit, in the order to build them, with a proof test each. |
| [`TEST_MATRIX.md`](TEST_MATRIX.md) | every analysis in this repo against the SolidWorks study that repeats it. |

Designs covered by native parts so far: C1, S1, M1-F, TC and TS. The generator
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

This follows `sw-parts/requests/_FROM_OTHER_PROJECTS.md`, Route A.

1. **Working copy here.** This folder is the working copy. Change a design in `osj/designs.py`, rerun the three
   commands above, commit here.
2. **Build copy in sw-parts.** When SolidWorks time is available, copy `sw-parts/requests/`, `specs/`, `drafts/`
   and `sim/` from here into the root of `ticohannan/sw-parts` in one commit that contains nothing else. Each
   request already carries its `Source:` line.
3. **Local build.** The session on the SolidWorks workstation runs `sync_requests.py`, `request_check.py`, then
   builds parts (`partspec_build_native`), assemblies (`partspec_build_assembly`) and writes
   `results/<part>/report.md`.
4. **Results back.** Copy each `reports/<part>.md` and `reports/sim/<study>.md` into `handoff/solidworks/results/`
   here, with the sw-parts commit hash, and add the SolidWorks numbers to `TEST_MATRIX.md`.

The SolidWorks project chat should be pointed at this README, `KIT_GAPS.md` and `TEST_MATRIX.md` first.

## Order of work in the SolidWorks project

| Step | Work | Depends on | Done when |
|---|---|---|---|
| 1 | Build the C1 parts and assembly from the specs as written | kit as it is (0.19 assemblies) | step volumes match `drafts/`, no interference, mass within 3 % of 12.9 lb |
| 2 | Build S1, M1-F, TC, TS the same way | step 1 | same checks |
| 3 | Add the three thread sizes (gap G3) | none | the Acme screws carry their callouts |
| 4 | Simulation runner, static (gaps G1) | kit plan P1 | `osj_v1_pipe_cantilever` static within 3 % |
| 5 | Buckling (G2) | kit plan P2 | V1 buckling within 3 %; six whole-jack studies within 10 % |
| 6 | Contact between parts (G4) | step 4 | nut-on-seat lift-off and plate-on-wood cases in `TEST_MATRIX.md` |
| 7 | Plastic collapse (G5), orthotropic wood (G6) | step 6 | cap-plate collapse curves; bearing-stress profiles |
| 8 | Prismatic drawings with weld symbols, cut-list properties (G8, G9) | none | drawings of `osj_c1_body` pass `drawing_check` |

Steps 1 to 3 need SolidWorks but no new kit code beyond the thread rows. Steps 4 and 5 are already planned in the kit.
Steps 6 and 7 are what SolidWorks adds over the open-source tools here, which bond every joint.

## Conventions used in the specs

- **Units:** specs in mm (the kit's rule); parts display in inches. Studies in mm, N and MPa.
- **Frame:** origin on the jack axis at the underside of the base plate, +Z up, +Y along the beam, +X across it; `base_plane: top`.
- **Weldments are one solid.** The kit builds single-body parts, and a welded body is one piece of steel. Weld beads are not modelled.
- **Nut seat:** a 0.5 mm raised ring under the nut, so a load can be applied to a face of the right size.
- **Threads:** cosmetic where the kit's table has the size (1-8 UNC); otherwise a plain cylinder at the major diameter.
  For stress work cut the screw to its root diameter (0.847 in for 1-8 UNC, 1.050 in for 1-1/4-5 Acme, 1.250 in for 1-1/2-4 Acme), as the `*_fused` parts do.
- **Analysis-only parts** (`*_fused`) repeat the CalculiX models exactly: every joint bonded, nut as a cylinder across flats.
- **Materials for studies** are custom, with their source, because the kit supplies no engineering defaults: E 29,000 ksi, yield 36 ksi.
