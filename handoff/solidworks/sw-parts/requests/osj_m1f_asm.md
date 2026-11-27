Status: open
Part: osj_m1f_asm
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_m1f_asm.md

# open-screw-jack M1-F: Proposed: as M1 but with a fixed (welded) 5 x 1/2 head plate

## Purpose
Native SolidWorks parts and assembly of shop-built screw jack design M1-F from `ticohannan/open-screw-jack`, so the open-source analyses there can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly (the shop works from `docs/portfolio/M1-F.md` in that repo).

Parts: `osj_m1f_body`, `osj_m1f_nut`, `osj_m1f_screw`. Build every part, then the assembly `osj_m1f_asm`.

## Measured
No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.
| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |
|---|---|---|---|
| osj_m1f_body: pipe outside diameter | 88.9 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_m1f_body: pipe inside diameter | 77.927 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_m1f_nut: nut across flats | 50.8 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_m1f_nut: nut length | 31.75 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_m1f_screw: screw major diameter | 31.75 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |

## Frame
Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. Every part and the assembly use `"base_plane": "top"`.

## Must-have requirements
Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview.

### A. `osj_m1f_body`
1. Welded body: base plate, pipe, cap plate and (where fitted) guide sleeve, modelled as one solid because it is one weldment. A 0.5 mm raised ring under the nut gives analyses a seat face.

   Expected volume **960,826.697 mm³** (steps: base 294,967.152, pipe 733,191.560, cap 888,025.304, guide 960,249.710, nut_pad 960,826.697).

| Param | mm | in |
|---|---|---|
| `pipe_od` | 88.9 | 3.5 |
| `pipe_id` | 77.927 | 3.068 |
| `pipe_len` | 304.8 | 12 |
| `base_w` | 152.4 | 6 |
| `base_t` | 12.7 | 0.5 |
| `cap_w` | 114.3 | 4.5 |
| `cap_t` | 12.7 | 0.5 |
| `cap_hole` | 33.337 | 1.312 |
| `pad_d` | 50.8 | 2 |
| `pad_h` | 0.5 | 0.01969 |
| `guide_od` | 42.164 | 1.66 |
| `guide_id` | 32.461 | 1.278 |
| `guide_len` | 127 | 5 |

### B. `osj_m1f_nut`
2. Jacking nut, a stand-in hex with a plain bore 0.2 mm over the screw (threads are not modelled).

   Expected volume **45,502.938 mm³** (steps: hex 45,502.938).

| Param | mm | in |
|---|---|---|
| `af` | 50.8 | 2 |
| `bore` | 31.95 | 1.258 |
| `nut_h` | 31.75 | 1.25 |

### C. `osj_m1f_screw`
3. Screw with what is welded to it: stop collar at the bottom, head plate on top.

   Expected volume **466,066.590 mm³** (steps: collar 9,853.877, rod 261,228.291, thr 261,228.291, head 466,066.590).

| Param | mm | in |
|---|---|---|
| `rod_d` | 31.75 | 1.25 |
| `rod_len` | 323.85 | 12.75 |
| `collar_d` | 44.45 | 1.75 |
| `collar_t` | 6.35 | 0.25 |
| `head_w` | 127 | 5 |
| `head_l` | 127 | 5 |
| `head_t` | 12.7 | 0.5 |

### Assembly `osj_m1f_asm`
4. 3 components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/osj_m1f_asm.asm.json`; 2 configurations: `Extended`, `Retracted`.
5. No interference in any configuration (kit offline check passed on 2026-11-25).
6. Assembly mass within 1 % of **11.579 kg** (25.53 lb): the modelled volumes times the SolidWorks library densities, osj_m1f_body 7.542 kg (ASTM A36 Steel, 7850 kg/m³); osj_m1f_nut 0.355 kg (Plain Carbon Steel, 7800 kg/m³); osj_m1f_screw 3.682 kg (AISI 1020, 7900 kg/m³). The open-screw-jack cut-list weight (25.2 lb) is higher and is not the target: it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.

## Nice-to-have
- An exploded view per the `explode` block.
- A STEP export per configuration.

## Mating parts and clearances
The screw passes through the cap plate hole (1/16 in over the screw) and the nut bore (0.2 mm over, stand-in). No screws in the model.

Fasteners (one row per screw; sizes from the workspace's `fab/hardware.json`):
| Use | Size × length | Head | Into (nut / insert / tapped / through) | Grip (Σ parts + washer) | Engagement | On hand? |
|---|---|---|---|---|---|---|
| None | - | - | - | - | - | - |

## Material and process
Welded mild steel: ASTM A36 plate and flat bar, ASTM A53 Grade B Schedule 40 pipe, low-carbon threaded rod (AISI 1018 / 1020 class). Stick welded (E7018) or self-shielded flux core (E71T-11). Fused solids in the model stand for welded joints.

## Fabrication
Model only. The shop drawings are in open-screw-jack `docs/portfolio/`.

## Release
```json
{
 "units": {
  "part": "IPS",
  "drawing": [
   {
    "system": "IPS",
    "decimals": 3
   }
  ],
  "primary": "IPS"
 },
 "after_build": {
  "leave_open": "none"
 },
 "material": "ASTM A36 Steel"
}
```

## Features the kit can't build natively
- Acme threads above 1 in are not in the kit's thread table (`partspec/data/threads/acme.json` stops at 1-5): the 1-1/4-5 and 1-1/2-4 Acme screws have no cosmetic thread. See `KIT_GAPS.md` G3.
- Weld beads and weld symbols are not modelled; joints are fused solids.
- Drawings of these prismatic parts (kit gap d01).

## Parameters to keep editable
Every param in the specs; in the assembly `EXT` (screw travel).

## Open questions
- `non-blocking` SolidWorks library names for the materials: `ASTM A36 Steel` and `AISI 1020` are proposed; the pipe is given A36 because the library has no A53. Say if another entry should be used.
- `non-blocking` `after_build.leave_open` is set to `none`.

## Revisions
- 2026-11-24: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.
- 2026-11-25: regenerated, nothing built yet. Coupling nuts are 1-3/8 in across flats (sellers' listings); Acme root diameters are the maker's (0.999 and 1.196 in).
