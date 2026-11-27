Status: open
Part: osj_ts_asm
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_ts_asm.md

# open-screw-jack TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

## Purpose
Native SolidWorks parts and assembly of shop-built screw jack design TS from `ticohannan/open-screw-jack`, so the open-source analyses there can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly (the shop works from `docs/portfolio/TS.md` in that repo).

Parts: `osj_ts_outer`, `osj_ts_inner`, `osj_ts_nut`, `osj_ts_screw`. Build every part, then the assembly `osj_ts_asm`.

## Measured
No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.
| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |
|---|---|---|---|
| osj_ts_outer: pipe outside diameter | 73.025 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_outer: pipe inside diameter | 62.713 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_inner: pipe outside diameter | 60.325 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_inner: pipe inside diameter | 52.502 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_nut: nut across flats | 50.8 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_nut: nut length | 63.5 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_ts_screw: screw major diameter | 31.75 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |

## Frame
Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. Every part and the assembly use `"base_plane": "top"`.

## Must-have requirements
Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview.

### A. `osj_ts_outer`
1. Base plate and outer pipe with one cross hole for the pin.

   Expected volume **2,192,370.905 mm³** (steps: base 524,386.048, lag_holes 519,459.553, pipe 2,194,862.205, pin_holes 2,192,370.905).

| Param | mm | in |
|---|---|---|
| `pipe_od` | 73.025 | 2.875 |
| `pipe_id` | 62.713 | 2.469 |
| `pipe_len` | 1524 | 60 |
| `base_w` | 203.2 | 8 |
| `base_t` | 12.7 | 0.5 |
| `lag_d` | 11.112 | 0.4375 |
| `lag_x` | 82.55 | 3.25 |
| `pin_hole` | 17.462 | 0.6875 |
| `pin_z` | 1485.9 | 58.5 |
| `pin_pitch` | 25.4 | 1 |

### B. `osj_ts_inner`
2. Inner pipe with cross holes, cap plate, guide sleeve and nut seat.

   Expected volume **1,175,639.679 mm³** (steps: pipe 1,021,263.857, cap 1,141,275.090, guide 1,213,499.496, nut_pad 1,214,076.483, pin_holes 1,175,639.679).

| Param | mm | in |
|---|---|---|
| `pipe_od` | 60.325 | 2.375 |
| `pipe_id` | 52.502 | 2.067 |
| `pipe_len` | 1473.2 | 58 |
| `cap_w` | 101.6 | 4 |
| `cap_t` | 12.7 | 0.5 |
| `cap_hole` | 33.337 | 1.312 |
| `pad_d` | 50.8 | 2 |
| `pad_h` | 0.5 | 0.01969 |
| `guide_od` | 42.164 | 1.66 |
| `guide_id` | 32.461 | 1.278 |
| `guide_len` | 127 | 5 |
| `pin_hole` | 17.462 | 0.6875 |
| `pin_z` | 25.4 | 1 |
| `pin_pitch` | 76.2 | 3 |

### C. `osj_ts_nut`
3. Jacking nut, a stand-in hex with a plain bore 0.2 mm over the screw (threads are not modelled).

   Expected volume **91,005.875 mm³** (steps: hex 91,005.875).

| Param | mm | in |
|---|---|---|
| `af` | 50.8 | 2 |
| `bore` | 31.95 | 1.258 |
| `nut_h` | 63.5 | 2.5 |

### D. `osj_ts_screw`
4. Screw with what is welded to it: stop collar at the bottom, head plate on top.

   Expected volume **525,985.555 mm³** (steps: collar 9,853.877, rod 266,255.779, thr 266,255.779, head 528,448.803, head_lag_holes 525,985.555).

| Param | mm | in |
|---|---|---|
| `rod_d` | 31.75 | 1.25 |
| `rod_len` | 330.2 | 13 |
| `collar_d` | 44.45 | 1.75 |
| `collar_t` | 6.35 | 0.25 |
| `head_w` | 101.6 | 4 |
| `head_l` | 203.2 | 8 |
| `head_t` | 12.7 | 0.5 |
| `lag_d` | 11.112 | 0.4375 |
| `head_lag_y` | 82.55 | 3.25 |

### Assembly `osj_ts_asm`
5. 4 components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/osj_ts_asm.asm.json`; 3 configurations: `Low`, `Mid`, `High`.
6. No interference in any configuration (kit offline check passed on 2026-11-25).
7. Assembly mass within 1 % of **31.304 kg** (69.01 lb): the modelled volumes times the SolidWorks library densities, osj_ts_outer 17.210 kg (ASTM A36 Steel, 7850 kg/m³); osj_ts_inner 9.229 kg (ASTM A36 Steel, 7850 kg/m³); osj_ts_nut 0.710 kg (Plain Carbon Steel, 7800 kg/m³); osj_ts_screw 4.155 kg (AISI 1020, 7900 kg/m³). The open-screw-jack cut-list weight (70.7 lb) is higher and is not the target: it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.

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
Every param in the specs; in the assembly `EXT` (screw travel) and `N` (which cross hole is pinned).

## Open questions
- `non-blocking` SolidWorks library names for the materials: `ASTM A36 Steel` and `AISI 1020` are proposed; the pipe is given A36 because the library has no A53. Say if another entry should be used.
- `non-blocking` `after_build.leave_open` is set to `none`.

## Revisions
- 2026-11-24: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.
- 2026-11-25: regenerated, nothing built yet. Coupling nuts are 1-3/8 in across flats (sellers' listings); Acme root diameters are the maker's (0.999 and 1.196 in).
