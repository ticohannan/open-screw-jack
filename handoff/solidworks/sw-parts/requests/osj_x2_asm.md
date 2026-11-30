Status: open
Part: osj_x2_asm
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_x2_asm.md

# open-screw-jack X2: Low-clearance strength build: 1-1/2"-4 Acme in two nuts recessed through a 6 x 1/2 base, loose 4 x 8 x 3/4 head

## Purpose
Native SolidWorks parts and assembly of shop-built screw jack design X2 from `ticohannan/open-screw-jack`, so the open-source analyses there can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly (the shop works from `docs/portfolio/X2.md` in that repo).

Parts: `osj_x2_base`, `osj_x2_screw`, `osj_x2_head`. Build every part, then the assembly `osj_x2_asm`.

## Measured
No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.
| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |
|---|---|---|---|
| osj_x2_base: nut across flats | 60.325 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_x2_base: nut length | 76.2 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_x2_screw: screw major diameter | 38.1 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_x2_screw: wrench nut across flats | 60.325 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |

## Frame
Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. Every part and the assembly use `"base_plane": "top"`.

## Must-have requirements
Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview.

### A. `osj_x2_base`
1. Base plate with the jacking nut welded through it and hanging below, one solid. Origin at the bottom of the nut.

   Expected volume **407,301.615 mm³** (steps: nut 152,359.249, plate 407,301.615).

| Param | mm | in |
|---|---|---|
| `af` | 60.325 | 2.375 |
| `bore` | 38.3 | 1.508 |
| `nut_h` | 76.2 | 3 |
| `base_w` | 152.4 | 6 |
| `base_t` | 12.7 | 0.5 |
| `proud` | 6.35 | 0.25 |

### B. `osj_x2_screw`
2. Screw with what is welded to it: stop collar at the bottom, head plate on top.

   Expected volume **308,303.518 mm³** (steps: rod 231,666.659, wrench_nut 308,303.518, thr 308,303.518).

| Param | mm | in |
|---|---|---|
| `rod_d` | 38.1 | 1.5 |
| `rod_len` | 203.2 | 8 |
| `wr_af` | 60.325 | 2.375 |
| `wr_h` | 38.1 | 1.5 |

### C. `osj_x2_head`
3. Loose head plate with a centre hole for the screw end; it is not welded to anything.

   Expected volume **402,419.211 mm³** (steps: head 393,289.536, collar 402,419.211).

| Param | mm | in |
|---|---|---|
| `head_w` | 101.6 | 4 |
| `head_l` | 203.2 | 8 |
| `head_t` | 19.05 | 0.75 |
| `col_od` | 88.9 | 3.5 |
| `col_id` | 77.927 | 3.068 |
| `col_h` | 6.35 | 0.25 |

### Assembly `osj_x2_asm`
4. 3 components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/osj_x2_asm.asm.json`; 2 configurations: `Raised`, `Collapsed`.
5. No interference in any configuration (kit offline check passed on 2026-11-25).
6. Assembly mass within 1 % of **8.792 kg** (19.38 lb): the modelled volumes times the SolidWorks library densities, osj_x2_base 3.197 kg (ASTM A36 Steel, 7850 kg/m³); osj_x2_screw 2.436 kg (AISI 1020, 7900 kg/m³); osj_x2_head 3.159 kg (ASTM A36 Steel, 7850 kg/m³). The open-screw-jack cut-list weight (19.5 lb) is higher and is not the target: it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.

## Nice-to-have
- An exploded view per the `explode` block.
- A STEP export per configuration.

## Mating parts and clearances
The screw passes through the nut bore (0.2 mm over, stand-in) and its top end sits in the head plate hole (1/16 in over). The wrench nut on the screw rests on the fixed nut when collapsed. No screws in the model.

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
Every param in the specs; in the assembly `LIFT` (screw travel).

## Open questions
- `non-blocking` SolidWorks library names for the materials: `ASTM A36 Steel` and `AISI 1020` are proposed; the pipe is given A36 because the library has no A53. Say if another entry should be used.
- `non-blocking` `after_build.leave_open` is set to `none`.

## Revisions
- 2026-11-25: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.
