Status: open
Part: osj_tc_asm
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_tc_asm.md

# open-screw-jack TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

## Purpose
Native SolidWorks parts and assembly of shop-built screw jack design TC from `ticohannan/open-screw-jack`, so the open-source analyses there can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly (the shop works from `docs/portfolio/TC.md` in that repo).

Parts: `osj_tc_foot`, `osj_tc_nut`, `osj_tc_socket`, `osj_tc_post`, `osj_tc_cap`. Build every part, then the assembly `osj_tc_asm`.

## Measured
No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.
| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |
|---|---|---|---|
| osj_tc_foot: screw major diameter | 25.4 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_tc_nut: nut across flats | 34.925 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_tc_nut: nut length | 69.85 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |

## Frame
Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. Every part and the assembly use `"base_plane": "top"`.

## Must-have requirements
Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview.

### A. `osj_tc_foot`
1. Base plate with the screw welded to it.

   Expected volume **371,974.932 mm³** (steps: base 221,225.364, lag_holes 217,530.493, rod 371,974.932, thr 371,974.932).

| Param | mm | in |
|---|---|---|
| `rod_d` | 25.4 | 1 |
| `rod_len` | 304.8 | 12 |
| `base_w` | 152.4 | 6 |
| `base_t` | 9.525 | 0.375 |
| `lag_d` | 11.112 | 0.4375 |
| `lag_x` | 57.15 | 2.25 |

### B. `osj_tc_nut`
2. Jacking nut, a stand-in hex with a plain bore 0.2 mm over the screw (threads are not modelled).

   Expected volume **37,832.214 mm³** (steps: hex 37,832.214).

| Param | mm | in |
|---|---|---|
| `af` | 34.925 | 1.375 |
| `bore` | 25.6 | 1.008 |
| `nut_h` | 69.85 | 2.75 |

### C. `osj_tc_socket`
3. Socket plate with a flat-bar box welded on top; the post stands in it.

   Expected volume **489,989.481 mm³** (steps: plate 118,330.869, box 489,989.481).

| Param | mm | in |
|---|---|---|
| `box_in_x` | 89.662 | 3.53 |
| `box_in_y` | 89.662 | 3.53 |
| `wall` | 6.35 | 0.25 |
| `box_h` | 152.4 | 6 |
| `plate_w` | 114.3 | 4.5 |
| `plate_l` | 114.3 | 4.5 |
| `plate_t` | 9.525 | 0.375 |
| `hole_d` | 28.575 | 1.125 |

### D. `osj_tc_post`
4. Southern Pine 4x4 post with a bore in its lower end for the screw.

   Expected volume **17,769,580.352 mm³** (steps: post 17,916,181.909, bore 17,769,580.352).

| Param | mm | in |
|---|---|---|
| `post_b` | 88.9 | 3.5 |
| `post_d` | 88.9 | 3.5 |
| `post_len` | 2266.95 | 89.25 |
| `bore_d` | 28.575 | 1.125 |
| `bore_depth` | 228.6 | 9 |

### E. `osj_tc_cap`
5. Flat-bar box under a 4 x 8 cap plate with two lag holes.

   Expected volume **442,569.740 mm³** (steps: box 247,772.408, plate 444,417.176, lag_holes 442,569.740).

| Param | mm | in |
|---|---|---|
| `box_in_x` | 89.662 | 3.53 |
| `box_in_y` | 89.662 | 3.53 |
| `wall` | 6.35 | 0.25 |
| `box_h` | 101.6 | 4 |
| `plate_w` | 101.6 | 4 |
| `plate_l` | 203.2 | 8 |
| `plate_t` | 9.525 | 0.375 |
| `lag_d` | 11.112 | 0.4375 |
| `lag_y` | 82.55 | 3.25 |

### Assembly `osj_tc_asm`
6. 5 components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/osj_tc_asm.asm.json`; 2 configurations: `Extended`, `Retracted`.
7. No interference in any configuration (kit offline check passed on 2026-11-25).
8. Assembly mass within 1 % of **20.505 kg** (45.21 lb): the modelled volumes times the SolidWorks library densities, osj_tc_foot 2.939 kg (AISI 1020, 7900 kg/m³); osj_tc_nut 0.295 kg (Plain Carbon Steel, 7800 kg/m³); osj_tc_socket 3.846 kg (ASTM A36 Steel, 7850 kg/m³); osj_tc_post 9.951 kg (Pine, 560 kg/m³); osj_tc_cap 3.474 kg (ASTM A36 Steel, 7850 kg/m³). The open-screw-jack cut-list weight (46.9 lb) is higher and is not the target: it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.

## Nice-to-have
- An exploded view per the `explode` block.
- A STEP export per configuration.

## Mating parts and clearances
The screw passes through the cap plate hole (1/16 in over the screw) and the nut bore (0.2 mm over, stand-in). No screws in the model.

Fasteners (one row per screw; sizes from the workspace's `fab/hardware.json`):
| Use | Size × length | Head | Into (nut / insert / tapped / through) | Grip (Σ parts + washer) | Engagement | On hand? |
|---|---|---|---|---|---|---|
| Lag screws through the plate holes (not modelled) | 3/8 in × 4 in | hex | Southern Pine pad and beam | plate thickness | 2-1/2 in of thread | no |

## Material and process
Welded mild steel: ASTM A36 plate and flat bar, ASTM A53 Grade B Schedule 40 pipe, low-carbon threaded rod (AISI 1018 / 1020 class). Post: Southern Pine No.2, pressure treated. Stick welded (E7018) or self-shielded flux core (E71T-11). Fused solids in the model stand for welded joints.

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
- `non-blocking` No library entry for Southern Pine: `Pine` is proposed for mass only (about 35 lb/ft³ needed).
- `non-blocking` `after_build.leave_open` is set to `none`.

## Revisions
- 2026-11-24: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.
- 2026-11-25: regenerated, nothing built yet. Coupling nuts are 1-3/8 in across flats (sellers' listings); Acme root diameters are the maker's (0.999 and 1.196 in).
