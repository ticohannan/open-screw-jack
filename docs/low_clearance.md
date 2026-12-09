# Low-clearance jacks and joist jacks

Made by `analysis/15_low_clearance.py`. Calculated, not tested. Loads are the estimates in `docs/mcilhenny.md`.
Portfolio pages with drawings, cut lists and build steps: [X1](portfolio/X1.md), [X2](portfolio/X2.md), [J1](portfolio/J1.md), [J1-C](portfolio/J1-C.md).

## Summary

- **X1 stands 2 in (50.8 mm) above its pad and lifts 3-1/2 in (88.9 mm).** Its coupling nut is welded through the base plate and hangs below it, so only the base plate, a wrench nut and a loose head plate are above the pad. X2 is the same layout with the 1-1/2 in (38.1 mm) Acme screw: 3 in (76.2 mm) and 3-1/2 in (88.9 mm).
- **Both need a hole in the ground.** The nut and the screw tail pass through the pad: about 2 in (50.8 mm) across and 5 in (127 mm) deep for X1, 3 in (76.2 mm) and 5 in (127 mm) for X2. Without the hole the travel is under 1 in (25.4 mm). `docs/coring_press.md` describes a tool that cuts it under a low beam.
- **From a 5 in (127 mm) gap, one stroke of X1 reaches 8.50 in (216 mm)** (pad, jack, a 1-1/2 in (38.1 mm) packer, full travel). A short bottle jack on a pad needs 7.5 to 9.0 in (229 mm), so it fits next; a C1 with its shortest pipe needs 10.4 in (264 mm).
- **X1 meets all three McIlhenny pier demands:** 7,109 lb (31.6 kN) braced, 4,830 lb (21.5 kN) free-standing at 2 degrees, screw turned under 6,230 lb (27.7 kN). X2: 14,415 / 9,090 / 9,395 lb (64.1 / 40.4 / 41.8 kN).
- **The welds around the recessed nut carry the whole load.** One fillet is counted (13,260 lb (59.0 kN) allowable on X1); a second is made on the other face.
- **Cost each in a batch of 4 / 10 / 16:** X1 $71 / $43 / $37; X2 $150 / $118 / $115.
- **J1 is sized to the joist.** Six inches of a 2x edge takes 5,085 lb (22.6 kN); J1's weakest steel part is at 5,262 lb (23.4 kN) and its screw may be turned under 3,800 lb (16.9 kN). J1-C is the same head on C1 stock.
- **A joist needs far less than a pier:** 200 to 750 lb (3.34 kN) to hold it level, and no more than about 1,297 lb (5.77 kN) before the joist itself reaches its allowable bending stress.
- **A set sag cannot be jacked out.** Pushing a 12 ft (3.66 m) 2x10 only 0.25 in (6.3 mm) past level puts it at its allowable bending stress. Hold the joist where it is sound and fit the sister to it.
- **Cost each in a batch of 4 / 10 / 16:** J1 $56 / $37 / $35; J1-C $91 / $61 / $54.

## 1. The 5 in (127 mm) gap

A pier that has sunk takes the beam down with it. With 5 in (127 mm) between soil and beam, a 1-1/2 in (38.1 mm) pad leaves 3-1/2 in (88.9 mm) for a jack.
A screw that stands above its nut cannot do much in that height: the travel is the height less the plates and one screw diameter of thread, about 1-3/4 in (44.4 mm) from a 4-3/8 in (111 mm) jack.
X1 and X2 put the nut and the screw tail below the base plate instead, in a hole through the pad and into the ground.

![X1](../cad/img/X1.png)

| tool | closed height, in (mm) | gap it needs, in (mm) | lift, in (mm) | gap it can reach, in (mm) | note |
|---|---|---|---|---|---|
| X1 on a 2x12 pad | 2 (50.8) | 3.5 (88.9) | 3.5 (88.9) | 7 (178) | needs a 1.9 in (48.3 mm) hole 5 in (127 mm) deep in the ground under the pad; with a packer on the head it reaches 8.50 in (216 mm) from a 5 in (127 mm) gap |
| X2 on a 2x12 pad | 3 (76.2) | 4.5 (114) | 3.5 (88.9) | 8 (203) | needs a 2.875 in (73 mm) hole 5 in (127 mm) deep in the ground under the pad; with a packer on the head it reaches 8.50 in (216 mm) from a 5 in (127 mm) gap |
| Pro-Lift B-S12D 12 ton shorty on a 2x12 pad | 6 (152) | 7.5 (190) | 4.5 (114) | 12 (305) | seller's heights [ZORO-BJ]; ram and screw together |
| JET JHJ-12-1/2L 12-1/2 ton low profile on a 2x12 pad | 6.75 (171) | 8.25 (210) | 6.62 (168) | 14.9 (378) | seller's heights [JET-BJ]; ram and screw together |
| Sunex 4412S 12 ton short on a 2x12 pad | 7.5 (190) | 9 (229) | 6.88 (175) | 15.9 (404) | seller's heights [ZORO-BJ]; ram and screw together |
| C1 with its shortest pipe (5 in (127 mm)) | 8.88 (226) | 10.4 (264) | 3 (76.2) | 13.4 (340) | the pipe must swallow the screw |
| C1 as drawn (12 in (305 mm) pipe) | 15.9 (404) | 17.4 (442) | 3 (76.2) | 20.4 (518) |  |

### A staged lift

![stages](../results/figs/LC_stages.png)

| step | X1: gap, in (mm) | X2: gap, in (mm) |
|---|---|---|
| start | 5.00 (127) | 5.00 (127) |
| pad, jack, 1-1/2 in (38.1 mm) packer, full stroke | 8.50 (216) | 8.50 (216) |
| crib and shim beside it; let down 1/8 in (3.2 mm) onto the crib | 8.38 (213) | 8.38 (213) |
| short bottle jack on the pad, full stroke | 12.00 (305) | 12.00 (305) |
| crib and shim; let down 1/8 in (3.2 mm) | 11.88 (302) | 11.88 (302) |
| C1 with a 5 in (127 mm) pipe fits (needs 10.4 in (264 mm)) | 11.88 (302) | 11.88 (302) |

X2 uses a 1/2 in (12.7 mm) packer in step 1. Rules for every step:

1. Make the hole first, then bed the pad level over it. Under a beam with a 5 in (127 mm) gap there is no room to dig straight down: the coring press (`docs/coring_press.md`) cuts X1's hole using the beam as its reaction. Grain of the pad across the beam.
2. Put the packer between the head plate and the beam, not under the jack.
3. Build a crib beside the jack before lifting and follow the beam up with shims, never more than 1/2 in (12.7 mm) behind. The pad, the packer and the crib are each one defined piece: `docs/site_kit.md` (pad A is the 1-1/2 in (38.1 mm) pad these heights assume; pad B is the 3 in (76.2 mm) pad that keeps the soil within its presumptive value).
4. Lift one pier at most 1/4 in (6.3 mm) ahead of its neighbors unless the neighbors are free to follow (`docs/mcilhenny.md`).
5. Let the beam down onto the crib before moving the jack. Nobody reaches under a beam that is held by a jack alone.

If the hole cannot be made (rock, a footing, a pipe), stack two pads with the hole through both: the stack is 5.00 in (127 mm), and the screw has about 0.9 in (22.9 mm) of travel before its tail reaches the ground. Lift, shim, add a third pad, repeat.

## 2. Capacity of X1 and X2

| design | lumber | braced allowable, lb (kN) | governed by | free-standing at 2 deg, lb (kN) | turning limit, lb (kN) | tips at, deg, under 3,040 lb (13.5 kN) | meets all three |
|---|---|---|---|---|---|---|---|
| X1 | dry | 7,109 (31.6) | base plate: first yield around the nut | 4,830 (21.5) | 6,230 (27.7) | 12 | yes |
| X1 | wet pad and beam | 5,324 (23.7) | base: bearing on wood block | 3,657 (16.3) | 6,230 (27.7) | 12 | no |
| X2 | dry | 14,415 (64.1) | base plate: first yield around the nut | 9,090 (40.4) | 9,395 (41.8) | 22.8 | yes |
| X2 | wet pad and beam | 10,599 (47.1) | top: bearing on wood | 6,162 (27.4) | 9,395 (41.8) | 21.8 | yes |

Demands: 6,080 lb (27.0 kN) braced, 3,040 lb (13.5 kN) free-standing at 2 degrees, 4,560 lb (20.3 kN) while turning. Free-standing values with dry lumber are the lower of the stack model and the closed form (`analysis/02`); wet values are closed form only.

### X1 limit states, plumb, dry

| mode | allowable | note |
|---|---|---|
| threads: turning under load (wear/galling) | 6,230 | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| base plate: first yield around the nut (uniform pad pressure) | 7,109 | strip formula x 2, the factor the solid model shows (results/tables/fea_recess_base.csv); plastic collapse is about 2.5 times higher |
| head plate: first yield in bending | 7,878 | loose plate bearing on one edge of its nut, strip formula x 1.20, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in (12.7 mm), overhang 2.66 in (67.6 mm) |
| base: bearing on wood block (side grain) | 7,946 | effective footprint 4.00 x 4.00 in (102 x 102 mm) (plate 4 x 0.375), less the 2 in (50.8 mm) pad hole |
| screw: yield/buckling (K=2.0) | 11,092 | root dia 0.847 in (21.5 mm), free length 4.38 in (111 mm) |
| top: bearing on wood (side grain) | 11,752 | effective footprint 3.50 x 5.57 in (88.9 x 141 mm) (swivel 4 x 0.5) |
| weld: jacking nut to base plate (one fillet all around counted; a second is made on the other face) | 13,260 | 0.188 in (4.8 mm) leg, 4.8 in (122 mm) around the hex, E7018; this weld carries the whole load |
| base plate: shear around the nut | 23,326 | t = 0.375 in (9.5 mm) |
| head collar: tack welds | 26,573 | 3 tacks 0.125 in (3.2 mm) x 0.5 in, E70, two carrying; side push P tan 2 deg; collar sliced from 2" Sch 40 pipe |
| wrench nut: bearing on the loose head plate | 34,404 | ring area 1.06 in (26.9 mm)^2 |
| threads: stripping | 97,488 | engaged length 2.75 in (69.8 mm), nut Fu 60 ksi (414 MPa) assumed |

### X2 limit states, plumb, dry

| mode | allowable | note |
|---|---|---|
| threads: turning under load (wear/galling) | 9,395 | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| base plate: first yield around the nut (uniform pad pressure) | 14,415 | strip formula x 2, the factor the solid model shows (results/tables/fea_recess_base.csv); plastic collapse is about 2.5 times higher |
| head plate: first yield in bending | 15,142 | loose plate bearing on one edge of its nut, strip formula x 0.95, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.75 in (19 mm), overhang 3.88 in (98.6 mm) |
| top: bearing on wood (side grain) | 15,820 | effective footprint 3.50 x 8.00 in (88.9 x 203 mm) (swivel 4 x 0.75) |
| base: bearing on wood block (side grain) | 16,346 | effective footprint 6.00 x 6.00 in (152 x 152 mm) (plate 6 x 0.5), less the 3 in (76.2 mm) pad hole |
| screw: yield/buckling (K=2.0) | 22,833 | root dia 1.196 in (30.4 mm), free length 5.00 in (127 mm) |
| head collar: tack welds | 26,573 | 3 tacks 0.125 in (3.2 mm) x 0.5 in, E70, two carrying; side push P tan 2 deg; collar sliced from 3" Sch 40 pipe |
| weld: jacking nut to base plate (one fillet all around counted; a second is made on the other face) | 30,537 | 0.250 in (6.3 mm) leg, 8.2 in (208 mm) around the hex, E7018; this weld carries the whole load |
| base plate: shear around the nut | 53,721 | t = 0.5 in (12.7 mm) |
| wrench nut: bearing on the loose head plate | 96,141 | ring area 2.97 in (75.4 mm)^2 |
| threads: stripping | 128,938 | engaged length 3.00 in (76.2 mm), nut Fu 60 ksi (414 MPa) assumed |

- **The base plate governs when dry.** Its first yield around the nut sets the allowable; the wood bearing limits are next.
- **The base plate bears on less wood than it looks:** the pad hole takes 3.1 sq in (20.0 cm2) of X1's 16 and 7.1 of X2's 36. That is counted.
- **Lean matters little at this height.** At full travel X1 is 5.5 in (140 mm) tall on a 4 in (102 mm) base; under 3,040 lb (13.5 kN) the closed form tips it at about 12 degrees. The loose head plate is a hinge, so the screw is not bent by a beam that is out of square.
- **The base plate was checked in a solid model** (`analysis/03_solid_fea.py f6`): the peak stress around the nut is 1.88 (X1) and 1.92 (X2) times a simple strip value; first yield at 7,540 and 15,050 lb (66.9 kN). The allowable is held at or below that. The welds are checked by hand only.

![X1 base plate](../results/figs/L3_recess_X1.png)

### The pad

| design | 2x12 pad length, in (mm) | length that works, in (mm) | soil pressure under 3,040 lb (13.5 kN), psf (kPa) | against 1,500 psf (71.8 kPa) |
|---|---|---|---|---|
| X1 | 12 (305) | 12 (305) | 3,320 (159) | over |
| X1 | 16 (406) | 16 (406) | 2,475 (119) | over |
| X1 | 24 (610) | 21.3 (541) | 1,854 (88.8) | over |
| X2 | 12 (305) | 12 (305) | 3,422 (164) | over |
| X2 | 16 (406) | 16 (406) | 2,531 (121) | over |
| X2 | 24 (610) | 23.3 (592) | 1,719 (82.3) | over |

A 2x pad spreads load only about 9 in (229 mm) past the base plate before it bends or shears (`osj/house.py`), so a longer pad does not help.
Every case is over the 1,500 psf (71.8 kPa) presumptive value [IRC-SOIL]. That value is for permanent footings; under a jack the pad will bed in, and part of the first stroke goes into the ground.
A second 2x12 crosswise under the first (hole through both) brings X1 to about 1,621 psf (77.6 kPa).

## 3. Turning effort and lubricant

![wrench pull](../results/figs/LC_torque.png)

| design | lubricant | friction | torque, ft-lb (N-m) | pull on an 18 in (457 mm) wrench, lb (kN) | self-locking margin |
|---|---|---|---|---|---|
| X1 | dry, clean | 0.2 | 64.7 (87.7) | 43.1 (0.192) | 5.33 |
| X1 | dry, rusty or dirty | 0.3 | 94.7 (128) | 63.2 (0.281) | 8 |
| X1 | SAE 30 engine oil | 0.14 | 46.7 (63.3) | 31.2 (0.139) | 3.73 |
| X1 | moly EP grease or anti-seize | 0.095 | 33.3 (45.1) | 22.2 (0.0988) | 2.53 |
| X2 | dry, clean | 0.2 | 96.5 (131) | 64.3 (0.286) | 3.57 |
| X2 | dry, rusty or dirty | 0.3 | 140.0 (190) | 93.4 (0.415) | 5.35 |
| X2 | SAE 30 engine oil | 0.14 | 70.5 (95.6) | 47 (0.209) | 2.5 |
| X2 | moly EP grease or anti-seize | 0.095 | 51 (69.1) | 34 (0.151) | 1.7 |

Load 3,040 lb (13.5 kN). Self-locking margin is the friction divided by what the thread needs to hold without turning back; collar friction adds to it.
Lubricant choice, sources and prices are in [`docs/supplies.md`](supplies.md).

- **X1** rises 1/8 in (3.2 mm) per turn: 28 turns for the full stroke, a sixth of a turn per bite of an open-end wrench under the beam.
- **X2** rises 1/4 in (6.3 mm) per turn for about 1.5 times the torque.
- **Grease both the thread and the top of the wrench nut**, where it rubs the loose head plate. That rubbing face is about half the torque.

## 4. Joist jacks

![J1](../cad/img/J1.png)

The head is a 4 x 6 plate with two 1/4 x 2 flats welded on edge, 2-1/8 in (54 mm) apart: a channel that holds one joist loosely. Shims take up the difference, and one 1/4 x 1-1/2 lag through a 5/16 in (7.9 mm) hole in each side ties the head to the joist.
The jack stands on solid blocks or cribbing built up to within reach.

### What a joist asks of the jack (estimated)

Joists span 12 ft (3.66 m) from the eave beam to the spine. Lifting at mid-span:

| joist | spacing, in (mm) | to hold level, room nearly empty (20 psf (0.958 kPa)), lb (kN) | to hold level, full code load (50 psf (2.39 kPa)), lb (kN) | more for each inch pushed past level, lb (kN) | push past level that reaches allowable bending, in (mm) | most the jack should see, lb (kN) |
|---|---|---|---|---|---|---|
| 2x6 | 16 (406) | 200 (0.890) | 500 (2.22) | 468 (2.08) | 0.52 (13.2) | 742 (3.30) |
| 2x6 | 24 (610) | 300 (1.33) | 750 (3.34) | 468 (2.08) | 0.52 (13.2) | 992 (4.41) |
| 2x8 | 16 (406) | 200 (0.890) | 500 (2.22) | 1,072 (4.77) | 0.36 (9.1) | 888 (3.95) |
| 2x8 | 24 (610) | 300 (1.33) | 750 (3.34) | 1,072 (4.77) | 0.36 (9.1) | 1,138 (5.06) |
| 2x10 | 16 (406) | 200 (0.890) | 500 (2.22) | 2,226 (9.90) | 0.25 (6.3) | 1,047 (4.66) |
| 2x10 | 24 (610) | 300 (1.33) | 750 (3.34) | 2,226 (9.90) | 0.25 (6.3) | 1,297 (5.77) |

- **Holding a joist level takes 5/8 of the load on it.** With the room nearly empty that is a few hundred pounds.
- **Pushing past level bends the joist the other way, and it has little room for that.** The fourth column is the push at which the jack force alone brings a No.2 joist to its allowable bending stress (bending values recalled*, with the 1.15 repetitive-member factor). Deeper joists are stiffer, so they get there sooner.
- **So a sag that has set over a century stays.** Lift until the joist is carrying nothing or the floor above starts to move, then stop. A sister is scribed or planed to the old joist, or the floor is shimmed off the sister.
- **The most a joist jack should see is about 1,297 lb (5.77 kN).** Feeling much more than that at the wrench means something else is being lifted: a partition, the subfloor nailed to its neighbors, or the beam.
- **1920 joists may be full-size and denser** than the dressed No.2 sizes used here. Measure them.

### Capacity

|  | J1 | J1-C |
|---|---|---|
| allowable under one 2x, lb | 5,085 | 5,085 |
| governed by | top: bearing on wood | top: bearing on wood |
| weakest steel part, lb | 5,262 | 10,389 |
| turning limit, lb | 3,800 | 6,230 |
| weight, lb | 9.8 | 14.6 |
| free-standing at 2 deg on 2x12 pad on the ground, lb | 1,632 | 2,643 |
| free-standing at 2 deg on one solid 8x8x16 block, 2x8 cap, lb | 1,534 | 2,529 |
| free-standing at 2 deg on two layers of crossed 4x4 crib, lb | 1,250 | 2,153 |
| free-standing at 2 deg on one 4x4 block (3.5 wide), lb | 1,418 | 2,385 |
| each in a batch of 4, $ | 56.3 | 90.8 |
| each in a batch of 10, $ | 37.5 | 60.9 |
| each in a batch of 16, $ | 35.4 | 54 |

#### J1 limit states under one 2x

| mode | allowable |
|---|---|
| threads: turning under load (wear/galling) | 3,800 |
| top: bearing on wood (side grain) | 5,085 |
| screw: yield/buckling (K=2.0) | 5,262 |
| cap plate: bending under the nut (yield line, simply supported edge) | 6,186 |
| base: bearing on wood block (side grain) | 7,712 |
| nut seat: bearing on cap plate | 8,648 |
| weld: pipe to plates (fillet all around, no end bearing assumed) | 9,678 |
| body pipe: column, sway mode (K=2.1 on full height) | 10,232 |
| cap plate: punching shear around the nut | 11,310 |
| body pipe: column, top held (K=1.0) | 12,397 |
| threads: stripping | 59,198 |

- **The joist edge governs both:** 1-1/2 in (38.1 mm) x 6 in x 565 psi (3.90 MPa) = 5,085 lb (22.6 kN). J1's steel is sized just above that; J1-C carries steel it cannot use.
- **Free-standing values are low because a 2x edge gives the head almost nothing to rock on.** Lag the head to the joist: the floor then holds the top, and the braced value applies.
- **Two 1/4 in (6.3 mm) lags hold about 221 lb (983 N) sideways** (NDS yield-limit value, recalled equations*). They keep the head on the joist; they carry no lift load.
- **On hollow concrete block,** put a solid cap block or a 2x across the webs under the base plate. Hollow cells crack under a point load.

### Fitting the channel

| joist thickness, in (mm) | shim each side, in (mm) | make it from |
|---|---|---|
| 1-1/2 (38.1) | 5/16 (7.9) | 1/4 plywood + 1/16 sheet metal |
| 1-5/8 (41.3) | 1/4 (6.3) | 1/4 plywood |
| 1-3/4 (44.4) | 3/16 (4.8) | 1/8 hardboard + 1/16 sheet metal |
| 2 (50.8) | 1/16 (1.6) | 1/16 sheet metal |

Drive the lags after the shims are in. For a sister, set the jack 6 to 12 in (305 mm) to one side of where the new joist's end will bear, or lift on the old joist and slide the sister past the lugs: the channel is open at both ends.

## Not done

- No test of any kind. Proof-load each jack to 1.5 times its working load with cribbing beside it before trusting it.
- The fillet welds around the recessed nut are not in the solid model.
- Under a beam whose underside slopes: the screw stress of X1 and X2 with their loose heads is on [`head_options.md`](head_options.md), from a solid model with the base plate held; the same case with the base on its pad was not run.
- Soil bearing is a presumptive code value, not measured.
- A wedge-type low jack was not designed; it would need no hole but has about 1 in (25.4 mm) of lift.
