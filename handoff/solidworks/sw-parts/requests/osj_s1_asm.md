Status: open
Part: osj_s1_asm
Requested: 2026-11-25 by ticohannan
Source: ticohannan/open-screw-jack:handoff/solidworks/sw-parts/requests/osj_s1_asm.md

# open-screw-jack S1: Strength build: 2" pipe, 1-1/2"-4 Acme, double nut, 6 x 3/8 base, 4 x 8 x 3/4 head

## Purpose
Native SolidWorks parts and assembly of shop-built screw jack design S1 from `ticohannan/open-screw-jack`, so the open-source analyses there can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly (the shop works from `docs/portfolio/S1.md` in that repo).

Parts: `osj_s1_body`, `osj_s1_nut`, `osj_s1_screw`. Build every part, then the assembly `osj_s1_asm`.

## Measured
No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.
| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |
|---|---|---|---|
| osj_s1_body: pipe outside diameter | 60.325 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_s1_body: pipe inside diameter | 52.502 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_s1_nut: nut across flats | 60.325 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_s1_nut: nut length | 76.2 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |
| osj_s1_screw: screw major diameter | 38.1 | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | 2026-11-25 |

## Frame
Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. Every part and the assembly use `"base_plane": "top"`.

## Must-have requirements
Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview.

### A. `osj_s1_body`
1. Welded body: base plate, pipe, cap plate and (where fitted) guide sleeve, modelled as one solid because it is one weldment. A 0.5 mm raised ring under the nut gives analyses a seat face.

   Expected volume **516,175.893 mm³** (steps: base 221,225.364, lag_holes 217,530.493, pipe 428,826.463, cap 515,365.375, nut_pad 516,175.893).

| Param | mm | in |
|---|---|---|
| `pipe_od` | 60.325 | 2.375 |
| `pipe_id` | 52.502 | 2.067 |
| `pipe_len` | 304.8 | 12 |
| `base_w` | 152.4 | 6 |
| `base_t` | 9.525 | 0.375 |
| `lag_d` | 11.112 | 0.4375 |
| `lag_x` | 57.15 | 2.25 |
| `cap_w` | 101.6 | 4 |
| `cap_t` | 9.525 | 0.375 |
| `cap_hole` | 39.688 | 1.563 |
| `pad_d` | 60.325 | 2.375 |
| `pad_h` | 0.5 | 0.01969 |

### B. `osj_s1_nut`
2. Jacking nut, a stand-in hex with a plain bore 0.2 mm over the screw (threads are not modelled).

   Expected volume **152,359.249 mm³** (steps: hex 152,359.249).

| Param | mm | in |
|---|---|---|
| `af` | 60.325 | 2.375 |
| `bore` | 38.3 | 1.508 |
| `nut_h` | 76.2 | 3 |

### C. `osj_s1_screw`
3. Screw with what is welded to it: stop collar at the bottom, head plate on top.

   Expected volume **694,622.173 mm³** (steps: collar 11,824.392, rod 305,027.508, thr 305,027.508, head 698,317.044, head_lag_holes 694,622.173).

| Param | mm | in |
|---|---|---|
| `rod_d` | 38.1 | 1.5 |
| `rod_len` | 263.525 | 10.38 |
| `collar_d` | 48.692 | 1.917 |
| `collar_t` | 6.35 | 0.25 |
| `head_w` | 101.6 | 4 |
| `head_l` | 203.2 | 8 |
| `head_t` | 19.05 | 0.75 |
| `lag_d` | 11.112 | 0.4375 |
| `head_lag_y` | 82.55 | 3.25 |

### Assembly `osj_s1_asm`
4. 3 components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/osj_s1_asm.asm.json`; 2 configurations: `Extended`, `Retracted`.
5. No interference in any configuration (kit offline check passed on 2026-11-25).
6. Assembly mass within 1 % of **10.728 kg** (23.65 lb): the modelled volumes times the SolidWorks library densities, osj_s1_body 4.052 kg (ASTM A36 Steel, 7850 kg/m³); osj_s1_nut 1.188 kg (Plain Carbon Steel, 7800 kg/m³); osj_s1_screw 5.488 kg (AISI 1020, 7900 kg/m³). The open-screw-jack cut-list weight (24.1 lb) is higher and is not the target: it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.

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
Every param in the specs; in the assembly `EXT` (screw travel).

## Open questions
- `non-blocking` SolidWorks library names for the materials: `ASTM A36 Steel` and `AISI 1020` are proposed; the pipe is given A36 because the library has no A53. Say if another entry should be used.
- `non-blocking` `after_build.leave_open` is set to `none`.

## Revisions
- 2026-11-24: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.
- 2026-11-25: regenerated, nothing built yet. Coupling nuts are 1-3/8 in across flats (sellers' listings); Acme root diameters are the maker's (0.999 and 1.196 in).
