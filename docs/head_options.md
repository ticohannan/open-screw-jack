# Two heads for C1, C1A and S1: welded and rocker

Each of the three pier builds can be made with either head. The **welded head** is the head plate welded on the screw end, as the build is drawn ([`docs/design_sheets/`](design_sheets/C1.md)). The **rocker head** keeps that plate and adds, on top of it, a lengthwise half of 1 in Sch 40 pipe and a loose top plate with a 1 in round bar welded under it. The bar lies in the half pipe across the beam, so the top plate follows a beam that slopes along its length and the screw is not bent to follow it. Written by `analysis/21_head_options.py`; the rocker builds are `osj/designs.py` `ROCKER_VARIANTS` (C1R, C1AR, S1R). Calculated, not tested.

## Which head

| jack | head | height at full extension | rating (lowest check) | set by | free-standing at 2 deg, sway along the beam | sway across the beam |
|---|---|---|---|---|---|---|
| C1 | welded | 18.88 in (479.4 mm) | 6,230 lb (27.7 kN) | threads: turning under load (wear/galling) | 3,565 lb (15.9 kN) | 3,565 lb (15.9 kN) |
| C1 | rocker | 20.51 in (520.9 mm) | 6,230 lb (27.7 kN) | threads: turning under load (wear/galling) | 0 lb (0.0 kN) | 4,541 lb (20.2 kN) |
| C1A | welded | 18.62 in (473.1 mm) | 6,548 lb (29.1 kN) | threads: turning under load (wear/galling) | 4,835 lb (21.5 kN) | 4,835 lb (21.5 kN) |
| C1A | rocker | 20.26 in (514.6 mm) | 6,548 lb (29.1 kN) | threads: turning under load (wear/galling) | 3,123 lb (13.9 kN) | 5,048 lb (22.5 kN) |
| S1 | welded | 19.50 in (495.3 mm) | 9,395 lb (41.8 kN) | threads: turning under load (wear/galling) | 8,361 lb (37.2 kN) | 8,361 lb (37.2 kN) |
| S1 | rocker | 21.38 in (543.1 mm) | 9,395 lb (41.8 kN) | threads: turning under load (wear/galling) | 4,978 lb (22.1 kN) | 7,807 lb (34.7 kN) |

The free-standing figures are for a jack standing alone, leaning 2 degrees, with no bracing (`designs.freestanding_allowable`); the free-standing demand is 3,040 lb (13.5 kN). With a rocker the head cannot hold the jack upright along the beam, so a rocker jack that stands free needs a brace along the beam, or a build that passes that column. Across the beam the rocker does not turn and both heads give the same figure.

Use the welded head where the beam is level along its length within the limit below, or where the jack is braced. Use the rocker head where the beam slopes more than that, or where it will be lifted unevenly from one end. The low-clearance builds X1 and X2 already have loose heads ([`docs/low_clearance.md`](low_clearance.md)).

## How the slope runs are set up

![slope test setup](../results/figs/SLOPE_setup.png)

Every slope figure on this page comes from the same solid model (case f11, [`docs/solid_cases.md`](solid_cases.md)) with the head and base of the build in question. The load goes on first; the beam is then turned about a line across it, at its mid-depth for the rated figure and at its underside and its top for the bracket. Nothing has been tested.

## Welded head: how much slope it can follow

Measure the slope of the beam's underside along its length over 2 ft (610 mm) with a digital level before setting a welded-head jack. The screw first yields when the beam slopes by the figures below. They are rated with the beam turning about its mid-depth, 2.75 in (69.8 mm) above its underside (a beam that bends turns about its middle, so its underside slides over the head by the slope times half its depth); the bracket gives the same with the beam turning about its underside and about its top (5.50 in (139.7 mm) up).

| jack | load | **rated: slope at first yield of the screw** | wood bed as modeled | bed 2 times stiffer | bed 4 times stiffer | body on its pad (bed as modeled) | bracket: underside / top | beam edge crushes at | mesh |
|---|---|---|---|---|---|---|---|---|---|
| C1 | 3,040 lb (13.5 kN) | **0.27 deg (0.056 in per ft, 4.7 mm per m)** | 0.30 deg | 0.28 deg | 0.27 deg | not run | 0.42 deg / 0.24 deg | 0.95 deg | 0.20 in (5.1 mm) |
| C1 | 6,080 lb (27.0 kN) | **0.20 deg (0.042 in per ft, 3.5 mm per m)** | 0.23 deg | 0.21 deg | 0.20 deg | 0.38 deg | 0.34 deg / 0.17 deg | 0.50 deg | 0.20 in (5.1 mm) |
| C1A | 3,040 lb (13.5 kN) | **0.39 deg (0.082 in per ft, 6.8 mm per m)** | 0.43 deg | 0.40 deg | 0.39 deg | 0.51 deg | 0.53 deg / 0.42 deg | 0.50 deg | 0.20 in (5.1 mm) |
| C1A | 6,080 lb (27.0 kN) | **0.24 deg (0.051 in per ft, 4.2 mm per m)** | 0.30 deg | 0.26 deg | 0.24 deg | 0.42 deg | 0.42 deg / 0.24 deg | 0.30 deg | 0.20 in (5.1 mm) |
| S1 | 3,040 lb (13.5 kN) | **0.37 deg (0.078 in per ft, 6.5 mm per m)** | 0.41 deg | 0.38 deg | 0.37 deg | 0.42 deg | 0.43 deg / 0.41 deg | 0.63 deg | 0.20 in (5.1 mm) |
| S1 | 6,080 lb (27.0 kN) | **0.21 deg (0.044 in per ft, 3.6 mm per m)** | 0.26 deg | 0.23 deg | 0.21 deg | not run | 0.33 deg / 0.22 deg | 0.37 deg | 0.20 in (5.1 mm) |
### Check with a solid beam

The same runs with one solid orthotropic piece of the beam (grain along the beam, elastic, the platen on its top face) in place of the bed of wood columns. Method: solid FE with contact under the head; the slope at which the screw's nominal stress reaches 36 ksi. The wood cannot crush in this model, so only the steel's limit is read.

| jack | load | pivot above the underside | mesh | slope at first yield, solid beam | rated slope (lowest column-bed reading) | solid beam over rated |
|---|---|---|---|---|---|---|
| C1 | 3,040 lb (13.5 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | 0.280 deg | 0.267 deg | 1.05 |
| C1 | 3,040 lb (13.5 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.277 deg | 0.267 deg | 1.04 |
| C1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | 0.214 deg | 0.200 deg | 1.07 |
| C1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.213 deg | 0.200 deg | 1.06 |
| C1A | 3,040 lb (13.5 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.409 deg | 0.391 deg | 1.05 |
| C1A | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | 0.269 deg | 0.243 deg | 1.11 |
| C1A | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.267 deg | 0.243 deg | 1.10 |
| C1AR pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | no first yield up to 1.5 deg | none |  |
| C1AR pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | no first yield up to 1.5 deg | none |  |
| C1R pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | no first yield up to 1.5 deg | none |  |
| C1R pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | no first yield up to 1.5 deg | none |  |
| J1 | 5,080 lb (22.6 kN) | 3.625 in (92 mm) | 0.15 in (3.8 mm) | 0.173 deg | 0.155 deg | 1.12 |
| J1 | 5,080 lb (22.6 kN) | 3.625 in (92 mm) | 0.2 in (5.1 mm) | 0.162 deg | 0.155 deg | 1.05 |
| J1L | 5,080 lb (22.6 kN) | 3.625 in (92 mm) | 0.15 in (3.8 mm) | 0.183 deg | 0.159 deg | 1.15 |
| J1L | 5,080 lb (22.6 kN) | 3.625 in (92 mm) | 0.2 in (5.1 mm) | 0.181 deg | 0.159 deg | 1.14 |
| S1 | 3,040 lb (13.5 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.403 deg | 0.374 deg | 1.08 |
| S1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | 0.239 deg | 0.209 deg | 1.14 |
| S1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.239 deg | 0.209 deg | 1.14 |
| S1R pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | no first yield up to 1.5 deg | none |  |
| S1R pin 0.74 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | no first yield up to 1.5 deg | none |  |
| X1 | 3,040 lb (13.5 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | no first yield up to 1.5 deg | 1.442 deg |  |
| X1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.15 in (3.8 mm) | 0.241 deg | 0.212 deg | 1.14 |
| X1 | 6,080 lb (27.0 kN) | 2.75 in (70 mm) | 0.2 in (5.1 mm) | 0.238 deg | 0.212 deg | 1.12 |

The solid beam gives 1.04 to 1.15 of the rated slope: the rating, taken from the stiffer column bed, is on the safe side of it in every case run.


Screw stress by beam theory: axial stress and bending fitted across the free screw and carried to the nut's top face and the head (the largest stress at the screw's bonded corners grows with the mesh and is not used). From the solid model of the jack between its base and a beam tilted along its length, the stack held upright and the steel elastic (case f11 with a slope, [`docs/solid_cases.md`](solid_cases.md)). Between the two loads, take the lower slope. **The rated slope is the lowest of three runs of the wood bed.** The beam's wood under the head is modeled as a bed of springs; a solid beam spreads the load along its grain and is 2 to 3.5 times stiffer in turning than those springs (case f19), and a stiffer bed bends the screw sooner. Each rated row was therefore run again with the bed 2 and 4 times stiffer, and the rating takes the lowest: 8 to 20 % below the spring-bed figure. With the body standing on its pad in place of a held base the limit is higher, so the held base is the rated one. The bracket and the beam-edge column are from the spring-bed run. The beam's edge over the head reaches the wood's crushing pressure (column 5) at 1.2 to 3.6 times the slope at which the screw yields, so close to the limit the beam is dented as well. The stress comes from bending the screw to follow the beam: past it the screw takes a set and binds, it does not fail at once; ratings still stop at first yield.

## The low-gap and joist jacks under sloping wood

The same model with their own parts. X1 and X2: the nut through the base plate, the base plate held at its underside or set on its wood pad, a wrench nut on the screw and the head plate loose on it (steel on steel, friction 0.3). J1 and J1-C: the channel head with its lugs, welded to the screw, under one 2x8 on edge. The wood turns about its mid-depth; the bracket is the underside and the top.

| jack | head | under | load | screw when level | first yield: base held | first yield: base on its pad | lowest with the bed 2 or 4 times stiffer | rated at | bracket for the rated case: underside / top | largest screw stress, rated case | wood edge crushes at | mesh |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X1 | loose plate on a wrench nut | 4x beam | 3,040 lb (13.5 kN) | 5.4 ksi (37 MPa) | 1.44 deg | no yield up to 1.5 deg | not run | **1.44 deg** (held) | no yield up to 1.5 deg / 1.35 deg | 36.9 ksi (254 MPa) at 1.5 deg | not reached | 0.15 in (3.8 mm) |
| X1 | loose plate on a wrench nut | 4x beam | 6,080 lb (27.0 kN) | 10.8 ksi (74 MPa) | 1.15 deg | 0.24 deg | 0.21 deg | **0.21 deg** (pad, bed 4x) | 0.30 deg / 0.24 deg | 45.1 ksi (311 MPa) at 0.5 deg | 0.30 deg | 0.12 in (3.0 mm) |
| X2 | loose plate on a wrench nut | 4x beam | 3,040 lb (13.5 kN) | 2.7 ksi (19 MPa) | no yield up to 1.5 deg | no yield up to 1.5 deg | not run | **no yield up to 1.5 deg** (held) | - / - | 13.7 ksi (95 MPa) at 0.2 deg | not reached | 0.15 in (3.8 mm) |
| X2 | loose plate on a wrench nut | 4x beam | 6,080 lb (27.0 kN) | 5.4 ksi (37 MPa) | no yield up to 1.5 deg | no yield up to 1.5 deg | no yield | **no yield up to 1.5 deg** (held) | - / - | 27.2 ksi (188 MPa) at 0.4 deg | 0.68 deg | 0.15 in (3.8 mm) |
| J1 | channel, welded | one 2x8 on edge | 1,300 lb (5.8 kN) | 4.2 ksi (29 MPa) | 0.33 deg | n/a | 0.28 deg | **0.28 deg** (held, bed 4x) | 0.52 deg / 0.24 deg | 89.7 ksi (618 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| J1 | channel, welded | one 2x8 on edge | 5,080 lb (22.6 kN) | 16.5 ksi (114 MPa) | 0.18 deg | n/a | 0.15 deg | **0.15 deg** (held, bed 4x) | - / - | 167.5 ksi (1155 MPa) at 1.5 deg | 0.00 deg | 0.12 in (3.0 mm) |
| J1-C | channel, welded | one 2x8 on edge | 1,300 lb (5.8 kN) | 2.3 ksi (16 MPa) | 0.58 deg | n/a | 0.46 deg | **0.46 deg** (held, bed 4x) | - / - | 52.3 ksi (360 MPa) at 1.5 deg | 0.55 deg | 0.20 in (5.1 mm) |
| J1-C | channel, welded | one 2x8 on edge | 5,080 lb (22.6 kN) | 9.1 ksi (63 MPa) | 0.29 deg | n/a | 0.20 deg | **0.20 deg** (held, bed 4x) | - / - | 83.6 ksi (577 MPa) at 1.5 deg | 0.12 deg | 0.12 in (3.0 mm) |

First yield is at 36 ksi (248 MPa) in the screw by beam theory, as above. The rated slope is the lowest of every run of the build at that load: both bases, and the wood bed 2 and 4 times stiffer where that was run (the reason is under the welded-head table above). Reading the table:

- **Loose head (X1, X2).** The plate rocks on the wrench nut, so the screw's stress rises, then falls or levels off as the bearing moves, and may climb again late in the run. For the low-gap base two cases were run: the base plate held, and the base plate on its wood pad with contact that can open. Neither is always the harder one, so both are shown. X2 does not reach yield on either base at either load. X1 at 3,040 lb (13.5 kN) is good to 1.44 deg; at 6,080 lb (27.0 kN) its screw yields at 0.21 deg on the pad, bed 4x. On a sloping beam X1 is for the holding load only; where one pier may take a doubled load use X2, or a tapered packer that makes the bearing level.
- **Channel head (J1, J1-C).** Welded to the screw like the pier jacks' plate, and it behaves the same: the screw yields at 0.15 to 0.46 deg, the thinner screw (J1) first. A joist that sags slopes at its ends; set a joist jack near mid-span, where the joist is level, pack the head, or use the loose-head builds J1L and J1-CL ([below](#loose-channel-head-for-the-joist-jacks-j1l-j1-cl)).
- The steel is elastic in this model, so a stress above yield in the column of largest stresses is only a measure of how far past the limit the slope goes. Where the wood's edge crushes at a smaller slope than the screw yields, the wood is dented first.

### Variants tried, not adopted

Changes to these four builds that were run to see what they do to the slope limit. None is in the drawings, cut lists or ratings.

| jack | variant | load | slope at first yield of the screw | as built | largest screw stress in the run | wood edge crushes at | mesh |
|---|---|---|---|---|---|---|---|
| X1 | 3/4 in button on the wrench nut, base held | 6,080 lb (27.0 kN) | 0.47 deg | 0.21 deg | 78.4 ksi (541 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | 3/4 in button, seat greased (friction 0.16), base held | 6,080 lb (27.0 kN) | 0.49 deg | 0.21 deg | 70.2 ksi (484 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | base on two 2x | 6,080 lb (27.0 kN) | 0.23 deg | 0.21 deg | 49.3 ksi (340 MPa) at 0.6 deg | 1.37 deg | 0.20 in (5.1 mm) |
| X1 | 1/2 in button on the wrench nut, base on its pad | 6,080 lb (27.0 kN) | 0.65 deg | 0.21 deg | 64.2 ksi (443 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | 3/4 in button on the wrench nut, base on its pad | 3,040 lb (13.5 kN) | 1.02 deg | 1.44 deg | 45.9 ksi (317 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | 3/4 in button on the wrench nut, base on its pad | 6,080 lb (27.0 kN) | 0.76 deg | 0.21 deg | 62.1 ksi (428 MPa) at 1.5 deg | not reached | 0.15 in (3.8 mm) |
| X1 | 3/4 in button, seat friction 0.05, base on its pad | 3,040 lb (13.5 kN) | no yield up to 1.5 deg | 1.44 deg | 10.6 ksi (73 MPa) at 0.65 deg | not reached | 0.20 in (5.1 mm) |
| X1 | 3/4 in button, seat friction 0.05, base on its pad | 6,080 lb (27.0 kN) | no yield up to 1.5 deg | 0.21 deg | 23.6 ksi (163 MPa) at 1.5 deg | not reached | 0.15 in (3.8 mm) |
| X1 | 3/4 in button, seat greased (friction 0.16), base on its pad | 3,040 lb (13.5 kN) | 1.35 deg | 1.44 deg | 37.2 ksi (257 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | 3/4 in button, seat greased (friction 0.16), base on its pad | 6,080 lb (27.0 kN) | 0.79 deg | 0.21 deg | 59.0 ksi (407 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |
| X1 | plain nut, seat friction 0.05, base on its pad | 3,040 lb (13.5 kN) | no yield up to 1.5 deg | 1.44 deg | 32.7 ksi (226 MPa) at 1.1 deg | not reached | 0.20 in (5.1 mm) |
| X1 | plain nut, seat friction 0.05, base on its pad | 6,080 lb (27.0 kN) | 0.39 deg | 0.21 deg | 59.3 ksi (409 MPa) at 1.5 deg | not reached | 0.20 in (5.1 mm) |

Reading the table:

- **A button on X1's wrench nut** keeps the bearing near the center. At 6,080 lb (27.0 kN) it moves first yield from 0.21 deg to 0.76 deg; at 3,040 lb (13.5 kN) it goes the other way, from 1.44 deg to 1.02 deg. The cause is friction on the button, not the head's moment: with the bearing held near the center the plate drags the screw's top sideways as the beam's underside slides. With the seat's friction at 0.05 the screw does not yield at either load (23.6 ksi (163 MPa) at most); at 0.16, this project's figure for greased steel, it yields at 1.35 deg and 0.79 deg, about where the dry button does. Grease does not get the friction low enough, so the button is not adopted.
- **Two 2x under X1's base** change nothing that matters (0.23 deg against 0.21).

## Rocker head: what still reaches the screw

Solid model of the jack with the rocker head (case f11 with a slope), the bar in its half pipe with contact and friction, the beam turning about its mid-depth as above:

| jack | bar | friction* | load | screw stress, beam level | at 1 deg | largest to the end of the run | largest with the bed 2x / 4x stiffer | largest on the pad | slope at first yield, lowest run | bracket: underside / top | mesh |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1R | greased | 0.16 | 3,040 lb (13.5 kN) | 5.4 ksi (37 MPa) | 21.3 ksi (147 MPa) | 22.0 ksi (151 MPa) | not run / not run | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| C1R | dry | 0.74 | 3,040 lb (13.5 kN) | 5.4 ksi (37 MPa) | 17.2 ksi (118 MPa) | 17.8 ksi (123 MPa) | 17.9 ksi (123 MPa) / 18.1 ksi (125 MPa) | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| C1R | greased | 0.16 | 6,080 lb (27.0 kN) | 10.9 ksi (75 MPa) | 37.9 ksi (261 MPa) | 41.3 ksi (285 MPa) | not run / not run | not run | 0.85 deg (0.177 in per ft, 14.8 mm per m) | no yield up to 1.5 deg / 0.49 deg | 0.20 in (5.1 mm) |
| C1R | dry | 0.74 | 6,080 lb (27.0 kN) | 10.9 ksi (75 MPa) | 31.8 ksi (220 MPa) | 31.9 ksi (220 MPa) | 32.0 ksi (220 MPa) / 31.8 ksi (219 MPa) | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| C1AR | greased | 0.16 | 3,040 lb (13.5 kN) | 3.9 ksi (27 MPa) | 20.1 ksi (139 MPa) | 20.5 ksi (141 MPa) | not run / not run | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| C1AR | dry | 0.74 | 3,040 lb (13.5 kN) | 3.9 ksi (27 MPa) | 18.4 ksi (127 MPa) | 18.4 ksi (127 MPa) | 18.4 ksi (127 MPa) / 18.4 ksi (127 MPa) | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| C1AR | greased | 0.16 | 6,080 lb (27.0 kN) | 7.8 ksi (54 MPa) | 38.0 ksi (262 MPa) | 39.5 ksi (273 MPa) | not run / not run | not run | 0.73 deg (0.153 in per ft, 12.7 mm per m) | no yield up to 1.5 deg / 0.42 deg | 0.20 in (5.1 mm) |
| C1AR | dry | 0.74 | 6,080 lb (27.0 kN) | 7.8 ksi (54 MPa) | 35.3 ksi (243 MPa) | 35.6 ksi (246 MPa) | 35.7 ksi (246 MPa) / 35.6 ksi (245 MPa) | 15.8 ksi (109 MPa) | no yield up to 1.5 deg | no yield up to 1.5 deg / 0.61 deg | 0.20 in (5.1 mm) |
| S1R | greased | 0.16 | 3,040 lb (13.5 kN) | 2.7 ksi (19 MPa) | 13.8 ksi (95 MPa) | 14.0 ksi (97 MPa) | not run / not run | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| S1R | dry | 0.74 | 3,040 lb (13.5 kN) | 2.7 ksi (19 MPa) | 12.7 ksi (88 MPa) | 12.8 ksi (88 MPa) | 12.8 ksi (88 MPa) / 12.8 ksi (88 MPa) | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| S1R | greased | 0.16 | 6,080 lb (27.0 kN) | 5.4 ksi (38 MPa) | 26.4 ksi (182 MPa) | 27.2 ksi (188 MPa) | not run / not run | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |
| S1R | dry | 0.74 | 6,080 lb (27.0 kN) | 5.4 ksi (38 MPa) | 24.6 ksi (170 MPa) | 24.8 ksi (171 MPa) | 24.8 ksi (171 MPa) / 24.7 ksi (170 MPa) | not run | no yield up to 1.5 deg | no yield up to 1.5 deg / no yield up to 1.5 deg | 0.20 in (5.1 mm) |

A stiffer bed under the beam, which took 8 to 20 % off the welded heads' limits at 4x, moves the rocker's largest screw stress by -0.3 to +1.5 % over 12 runs: the rocker's reading does not rest on the bed's stiffness. Model level: solid FE with contact, 0.2 in mesh, one mesh.

The welded head on the same jack first yields at C1 0.20 deg (0.042 in per ft, 3.5 mm per m), C1A 0.24 deg (0.051 in per ft, 4.2 mm per m), S1 0.21 deg (0.044 in per ft, 3.6 mm per m). With the rocker and the bar dry, no run reaches first yield.
Under the rocker the beam's edge never reaches the wood's crushing pressure; the highest reading at 1 deg is 824 psi (5.68 MPa).

**The bar is left dry.** Dry, the screw stress is the same as greased where the beam turns about its underside and lower where it turns higher up: the dry bar holds, then slips, and the stress falls back (checked at half the step size). Grease would only gather grit.

Friction values [FRIC-STEEL]: mild steel on mild steel, static.

Standing free, pushed sideways across the beam (where the rocker does not turn), the solid model with the steel and the wood kept elastic gives the lean at which the jack tips over, against the formula used in the table at the top:

| build | load | tip lean, solid model | tip lean, formula |
|---|---|---|---|
| C1A | 3,040 lb (13.5 kN) | 8.8 deg (2.88 in (73.0 mm) at the head) | 7.3 deg (2.37 in (60.3 mm)) |
| C1A | 6,080 lb (27.0 kN) | 8.4 deg (2.75 in (69.9 mm) at the head) | 5.8 deg (1.88 in (47.7 mm)) |
| C1AR | 3,040 lb (13.5 kN) | 8.3 deg (2.96 in (75.3 mm) at the head) | 6.9 deg (2.44 in (61.9 mm)) |
| C1AR | 6,080 lb (27.0 kN) | 7.8 deg (2.79 in (70.7 mm) at the head) | 5.8 deg (2.06 in (52.4 mm)) |
| C1R | 3,040 lb (13.5 kN) | 7.4 deg (2.66 in (67.6 mm) at the head) | 5.9 deg (2.13 in (54.0 mm)) |
| C1R | 6,080 lb (27.0 kN) | 6.7 deg (2.41 in (61.3 mm) at the head) | 4.7 deg (1.67 in (42.5 mm)) |
| S1 | 3,040 lb (13.5 kN) | 9.0 deg (3.10 in (78.8 mm) at the head) | 8.0 deg (2.73 in (69.3 mm)) |
| S1 | 6,080 lb (27.0 kN) | 8.8 deg (3.00 in (76.2 mm) at the head) | 7.4 deg (2.52 in (64.1 mm)) |
| S1R | 3,040 lb (13.5 kN) | 8.8 deg (3.31 in (83.9 mm) at the head) | 7.2 deg (2.69 in (68.3 mm)) |
| S1R | 6,080 lb (27.0 kN) | 8.2 deg (3.07 in (78.0 mm) at the head) | 6.7 deg (2.50 in (63.5 mm)) |

This says when the jack tips over, not when its steel yields; the formula stays the rating.

## Rocker head: pieces

![rocker head](../results/figs/ROCKER_head.png)

| piece | C1 and C1A | S1 | stock | where to buy |
|---|---|---|---|---|
| loose top plate, 2 lag holes 7/16 in (11 mm) on the long center line 3/4 in (19 mm) from each end | 4 x 6 x 1/2 in | 4 x 8 x 3/4 in | A36 flat bar | Steel Supply L.P., Houston [SSLP]; the 4 x 6 x 1/2 blank is the same piece as the X1 head plate; 3/4 x 4 is not among the listed flat sizes (cut from 3/4 in plate, as for the S1 head) |
| bar | 1 in (25 mm) round x 3 in (76 mm) | same | A36 hot-rolled round | Steel Supply L.P., Houston [SSLP-RND] |
| half pipe | 1 in Sch 40, 3 in (76 mm) long, split lengthwise | same | 1 in x 6 in black steel nipple: one makes two halves | The Home Depot [HD-NIP1] |
| end stops, 2 | 3/8 x 1-1/4 x 7/8 in | same | cutoff of the 3/8 x 4 flat bar the jack's plates come from | Steel Supply L.P. [SSLP] |
| welds | flare-bevel, both sides, bar to top plate and half pipe to head plate, 3 in (76 mm) each; end stops: 1/8 in (3 mm) fillet each side | same | E7018 | as the jack |

| jack | added height | added weight | material, each* |
|---|---|---|---|
| C1 | 1.63 in (41.5 mm) | 4.5 lb (2.0 kg) | $8.35 |
| C1A | 1.63 in (41.5 mm) | 4.5 lb (2.0 kg) | $8.35 |
| S1 | 1.88 in (47.8 mm) | 7.9 lb (3.6 kg) | $13.63 |

Material: plate at the cheapest listed stick per inch [SSLP], bar by weight at the flat-bar price per pound plus 15 % (price of the round not read), half a nipple at $3.99 [HD-NIP1]. Welding not counted.

## Rocker head: build steps

1. Build the jack with its welded head as drawn.
2. Cut the middle 3 in (76 mm) of a 1 in x 6 in black nipple (clear of the threads) and split it lengthwise through its axis with a cut-off wheel or band saw. Grind the cut edges flat and break the inside corners; each half is one seat.
3. Mark the center line of the welded head plate across the beam (the plate's short way). Lay a half pipe on it, open side up, centered on the screw, and weld it with a flare-bevel weld along both sides.
4. Cut the bar 3 in (76 mm) long and grind the ends square. Mark the top plate's center line across its short way, lay the bar on it centered, and weld it with a flare-bevel weld along both sides. Drill the two lag holes.
5. Set the bar in the half pipe and weld the two end stops under the top plate, one at each end of the bar, each 1/16 in (2 mm) clear of the half pipe's end, so the top plate cannot slide off across the beam.
6. Clean the bar and the inside of the half pipe of scale and spatter so the bar turns freely. Leave them dry.

## Rocker head: use steps

1. Lag the top plate to the underside of the beam, long side along the beam, centered where the jack will stand.
2. Set the jack under it on its pad ([`docs/site_kit.md`](site_kit.md)) and run the screw up until the bar seats in the half pipe; check that the end stops straddle the half pipe.
3. Lift. If the jack stands free, brace it along the beam unless its free-standing figure above passes 3,040 lb (13.5 kN).
4. Keep grit out of the half pipe; check that the top plate turns on the bar before each lift.

## Rocker head: checks

| jack | check | first yield | how |
|---|---|---|---|
| C1 | top plate first yield in bending | 12,418 lb (55.2 kN) | each half a cantilever from the bar's edge, strip formula x 1.15; the solid model (results/tables/fea_tool_plates.csv) is higher; t = 0.5 in |
| C1 | bar in its half pipe, first yield under the contact | 14,065 lb (62.6 kN) | Hertz line contact, 1 in bar in 1" Sch 40 with the wall 12.5 % thin (ID 1.082 in), 3 in long; yield where the peak pressure reaches 1.67 Fy (results/tables/fea_pin_seat.csv) |
| C1A | top plate first yield in bending | 12,418 lb (55.2 kN) | each half a cantilever from the bar's edge, strip formula x 1.15; the solid model (results/tables/fea_tool_plates.csv) is higher; t = 0.5 in |
| C1A | bar in its half pipe, first yield under the contact | 14,065 lb (62.6 kN) | Hertz line contact, 1 in bar in 1" Sch 40 with the wall 12.5 % thin (ID 1.082 in), 3 in long; yield where the peak pressure reaches 1.67 Fy (results/tables/fea_pin_seat.csv) |
| S1 | top plate first yield in bending | 17,114 lb (76.1 kN) | each half a cantilever from the bar's edge, strip formula x 1.15; the solid model (results/tables/fea_tool_plates.csv) is higher; t = 0.75 in |
| S1 | bar in its half pipe, first yield under the contact | 14,065 lb (62.6 kN) | Hertz line contact, 1 in bar in 1" Sch 40 with the wall 12.5 % thin (ID 1.082 in), 3 in long; yield where the peak pressure reaches 1.67 Fy (results/tables/fea_pin_seat.csv) |
| all | flare-bevel welds in shear | 16,758 lb (74.5 kN) | effective throat 0.133 in (3.38 mm) (5/16 of the radius [AISC-FLARE]*, not more than the pipe wall), 0.3 FEXX; the load itself passes by bearing, the welds only hold the pieces in place |

Solid models beside the strip and Hertz checks ([`docs/solid_cases.md`](solid_cases.md)):

| piece | solid model, first yield | mesh |
|---|---|---|
| top plate 4 x 6 x 1/2 in on a 1 in bar | 13,770 lb (61.3 kN) | 0.05 in through the plate |
| top plate 4 x 6 x 5/8 in on a 1 in bar | 20,950 lb (93.2 kN) | 0.0625 in through the plate |
| top plate 4 x 8 x 3/4 in on a 1 in bar | 17,410 lb (77.4 kN) | 0.075 in through the plate |
| bar in a half pipe of 1.049 in inside diameter, scaled to 3 in | 20,837 lb (92.7 kN) | 0.007 in (0.19 mm) |
| bar in a half pipe of 1.082 in inside diameter, scaled to 3 in | 16,740 lb (74.5 kN) | 0.007 in (0.19 mm) |

## Loose channel head for the joist jacks (J1L, J1-CL)

J1L and J1-CL are J1 and J1-C with one change: the channel head is not welded to the screw. A standard hex nut of the screw's thread is welded around the screw's top, flush with its end, and the head plate with its lugs sits on that nut, kept centered by a slice of pipe tacked under the plate. Pipe, plates, screw, jacking nut and lugs are those of the welded build. Both stay in the list: each is the better one somewhere.

![loose channel head](../results/figs/LOOSE_head.png)

### Welded or loose

| build | head | height | rating (first yield) | governed by | free-standing at 1 deg lean | at 2 deg | at 3 deg |
|---|---|---|---|---|---|---|---|
| J1 | welded | 18.00 in (457.2 mm) | 3,800 lb (16.9 kN) | threads: turning under load (wear/galling) | 2,542 lb (11.3 kN) | 1,632 lb (7.3 kN) | 1,169 lb (5.2 kN) |
| J1L | loose | 18.00 in (457.2 mm) | 3,800 lb (16.9 kN) | threads: turning under load (wear/galling) | 1,632 lb (7.3 kN) | none | none |
| J1-C | welded | 18.88 in (479.4 mm) | 5,085 lb (22.6 kN) | top: bearing on wood (side grain) | 3,566 lb (15.9 kN) | 2,643 lb (11.8 kN) | 2,005 lb (8.9 kN) |
| J1-CL | loose | 18.88 in (479.4 mm) | 5,085 lb (22.6 kN) | top: bearing on wood (side grain) | 1,905 lb (8.5 kN) | 1,698 lb (7.6 kN) | none |

| build | material, each in a batch of 4 | each in a batch of 10 | share of that at estimated prices |
|---|---|---|---|
| J1 | $56.32 | $37.46 | 44 % |
| J1L | $57.14 | $38.28 | 44 % |
| J1-C | $90.80 | $60.91 | 19 % |
| J1-CL | $92.50 | $62.61 | 19 % |

Cost as on the portfolio pages ([`docs/cost.md`](cost.md)): whole sticks bought, hardware each, consumables; the loose build adds one hex nut and takes its collar from the body pipe's stick.


Method: the hand checks of [`docs/decision_table.md`](decision_table.md) for the rating; the free-standing figure is the rocking estimate with a factor of 2.5, the loose head taken as a hinge at the head nut. The rating does not change: it is set below the head in both builds. Free-standing, the loose build carries less or nothing, because the head no longer steadies the jack.

| build | load | welded, rated: slope at first yield of the screw | loose, rated (lowest of its runs): slope at first yield of the screw | loose: largest screw stress in the run | head nut in the run | mesh, loose run |
|---|---|---|---|---|---|---|
| J1-CL | 1,300 lb (5.8 kN) | 0.46 deg | no yield up to 1.5 deg | 13.2 ksi (91 MPa) at 1.5 deg | 1-1/2 hex nut (as built), seat friction 0.3 | 0.20 in (5.1 mm) |
| J1-CL | 5,080 lb (22.6 kN) | 0.20 deg | 0.24 deg | 49.8 ksi (343 MPa) at 1.464 deg | 1-1/2 hex nut (as built), seat friction 0.3 | 0.20 in (5.1 mm) |
| J1L | 1,300 lb (5.8 kN) | 0.28 deg | no yield up to 1.5 deg | 25.5 ksi (176 MPa) at 1.5 deg | 1-1/8 hex nut (as built), seat friction 0.3 | 0.20 in (5.1 mm) |
| J1L | 5,080 lb (22.6 kN) | 0.15 deg | 0.16 deg | 93.1 ksi (642 MPa) at 1.5 deg | 1-1/8 hex nut (as built), seat friction 0.3 | 0.20 in (5.1 mm) |

Method: solid model with contact (case f11, [`docs/solid_cases.md`](solid_cases.md)), one 2x8 on edge turning about its mid-depth, head plate on the nut with steel-on-steel friction 0.3; one mesh each, not repeated on a second mesh, base held. Each build was also run with the seat at dry-steel friction 0.74 (the nut's top is left dry), with the body on its pad and with the wood bed 4 times stiffer: J1-CL at 1,300 lb (5.8 kN): friction 0.74 no yield, on pad no yield, bed 4x no yield; J1-CL at 5,080 lb (22.6 kN): friction 0.74 0.34 deg, bed 4x 0.24 deg; J1L at 1,300 lb (5.8 kN): friction 0.74 no yield, on pad no yield, bed 4x no yield; J1L at 5,080 lb (22.6 kN): friction 0.74 0.19 deg, bed 4x 0.16 deg.

- **At 1,300 lb (5.8 kN), about what one joist puts on a jack,** the loose head takes the slope limit away: the screw does not reach yield in the run. The plate rocks on the nut and the screw stays nearly straight.
- **At the 5,080 lb (22.6 kN) rating** the load holds the plate flat on the nut and the screw has to bend again: J1L 0.16 deg loose against 0.15 deg welded; J1-CL 0.24 deg loose against 0.20 deg welded. These are the lowest of each build's runs: with the wood bed 4 times stiffer the loose head's limit at this load falls as the welded head's does (J1L 0.19 deg as run, 0.16 deg with the stiffer bed; J1-CL 0.34 deg as run, 0.24 deg with the stiffer bed). At that load neither head is for a sloping joist.

### Which to build

| | welded head (J1, J1-C) | loose head (J1L, J1-CL) |
|---|---|---|
| joist level where the jack stands (near mid-span) | either | either |
| joist sloping where the jack stands (near a sagging joist's end), ordinary joist load | no: the screw bends | yes |
| jack must stand without a brace while it is set | yes, within the free-standing figures | no: brace it or lag the head to the joist first |
| head lagged to the joist before the jack goes under | awkward: the whole jack hangs from the lags | yes: the head goes up alone, the jack is slid under it |
| turning the jacking nut | the lugs on the joist stop the screw turning | friction on the head nut stops it; a wrench on the head nut if it slips (the same wrench as for the build's other hex nuts of that thread) |
| pieces to make | fewer | one hex nut and one pipe slice more, three tacks in place of the head weld |

### Pieces

The cut list of the welded build ([`docs/portfolio/J1.md`](portfolio/J1.md), [`docs/portfolio/J1-C.md`](portfolio/J1-C.md)), with the weld of head plate to screw left out, plus:

| build | head nut | collar | added weight | where to buy |
|---|---|---|---|---|
| J1L | one 3/4"-10 UNC plain hex nut, 1-1/8 in (29 mm) across flats, 0.656 in (17 mm) high; 0.406 in (10 mm) of it shows below the collar for the wrench | 1/4 in (6 mm) slice of 1-1/4" Sch 40 black pipe, 1.660 in (42.16 mm) outside, 1.380 in (35.05 mm) bore, an cutoff of the body pipe; 0.08 in (2.1 mm) slack around the nut's corners (file the pipe's inside seam flush) | 0.17 lb (0.08 kg) | hex nut $0.50 [USCC] (excerpt); pipe as the body ([`docs/supplies.md`](supplies.md)) |
| J1-CL | one 1"-8 UNC plain hex nut, 1-1/2 in (38 mm) across flats, 7/8 in (22 mm) high; 5/8 in (16 mm) of it shows below the collar for the wrench | 1/4 in (6 mm) slice of 2" Sch 40 black pipe, 2.375 in (60.32 mm) outside, 2.067 in (52.50 mm) bore, an cutoff of the body pipe; 0.34 in (8.5 mm) slack around the nut's corners | 0.36 lb (0.16 kg) | hex nut $1.39 [USCC] (excerpt); pipe as the body ([`docs/supplies.md`](supplies.md)) |

### Build steps

1. Build the body, cap plate, screw and jacking nut as for the welded build. Do not weld the head plate to the screw.
2. **Head nut:** run the hex nut onto the top of the screw until the screw end is level with its top face, and weld it to the screw all around on its underside, keeping the weld clear of the flats. Grind the top flat, nut and screw end together, to bright metal. Do not paint or grease it.
3. **Head:** weld the two lugs on edge along the head plate as for the welded build, and drill the lag hole in each. The plate has no hole for the screw.
4. **Collar:** cut a 1/4 in (6 mm) slice of the pipe, square, and file the burrs. Scribe its outside circle on the center of the plate's underside, set the slice on it and tack it with 3 tacks 1/2 in (13 mm) long, 1/8 in (3 mm) fillet, equally spaced around the outside.
5. Set the head on the nut and check that it sits flat, turns freely and rocks a little each way without the collar binding on the nut.

### Use steps

1. Set the pad ([`docs/site_kit.md`](site_kit.md)) under the joist where the jack will stand.
2. Hold the head up under the joist with a lug on each side, slip the side shims between the lugs and the joist until the head is snug, and run one lag through each lug and its shim into the joist.
3. Stand the jack on the pad under the head and run the screw up until the head nut enters the collar and seats on the plate. Check that the jack is plumb.
4. Brace the jack, or have a second person steady it, until it carries load: it does not stand by itself as the welded build does.
5. Lift by turning the jacking nut. If the screw turns with it, hold the head nut with an open-end wrench below the collar.
6. Before each lift check that the head nut is still inside the collar all around.

### Checks

| build | check | result | how |
|---|---|---|---|
| J1L | collar tack welds | 26,573 lb (118.2 kN) | 3 tacks 0.125 in x 0.5 in, E70, two carrying; side push P tan 2 deg; collar sliced from 1-1/4" Sch 40 pipe |
| J1L | screw stays still while the jacking nut is turned | holds dry | friction on the head nut's dry top can hold 2.4 times the torque the thread puts into the screw at thread friction 0.25 (the highest of the torque table); greased it holds 0.52 times: leave it dry [FRIC-STEEL]; the nut's top and the screw end taken as a disc 1.125 in across under even pressure |
| J1-CL | collar tack welds | 26,573 lb (118.2 kN) | 3 tacks 0.125 in x 0.5 in, E70, two carrying; side push P tan 2 deg; collar sliced from 2" Sch 40 pipe |
| J1-CL | screw stays still while the jacking nut is turned | holds dry | friction on the head nut's dry top can hold 2.4 times the torque the thread puts into the screw at thread friction 0.25 (the highest of the torque table); greased it holds 0.52 times: leave it dry [FRIC-STEEL]; the nut's top and the screw end taken as a disc 1.5 in across under even pressure |
| both | rating | as the welded build | hand checks; nothing below the head changes |
| both | slope of the joist | table above | solid model with contact, one mesh |
| both | head plate and lugs bearing on the nut alone | none | the welded channel head was run as a solid plate case; the loose one's plate stress was not read from the slope runs |

