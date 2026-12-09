# McIlhenny house: loads, bearing, pads, lag bracing and tall lifts

Calculated with `analysis/09_mcilhenny.py` from the description of the house: 24 ft (7.32 m) wide, single story, built 1920,
4x6 perimeter beams, a 6x6 beam down the middle, cinderblock piers at 6 or 8 ft (2.44 m), 2x4 walls and plates.
Nothing here was measured. Every unit load below is an estimate to be replaced by a measurement; the
tables scale in proportion.

## Summary

- **A pier under an eave wall or the spine carries about 2,256 to 3,040 lb (13.5 kN) while lifting** (dead load plus contents, 6 and 8 ft (2.44 m) spacing); under the gable ends about 830 to 1,107 lb (4.92 kN). Leading a lift raises that toward 4,560 lb (20.3 kN), and the bound with both neighbors unloaded is 6,080 lb (27.0 kN).
- **Jack demands used for the design search:** allowable when braced at least 6,080 lb (27.0 kN), free-standing at 2 degrees at least 3,040 lb (13.5 kN), screw turned under at least 4,560 lb (20.3 kN).
- **Against a 2x on edge a flat plate carries less than half of what it carries on a 4x.** A 4 x 4 plate is allowed 3,710 lb (16.5 kN) on a single joist against 8,650 lb (38.5 kN) on a 4x beam. An 8 in (203 mm) saddle with side lugs brings a single joist to 6,780 lb (30.2 kN).
- **Lag screws through the plate holes keep the jack from being kicked out; they do not make a short jack much harder to tip.** Two 3/8 in (9.5 mm) lags in the head hold 384 lb (1.71 kN) sideways, which covers the thrust of a 5,000 lb (22.2 kN) jack leaning 4.4 degrees. The tip-over lean of the short jacks barely changes because the screw bends first.
- **On a tall post the lags matter.** A 9 ft (2.74 m) treated 4x4 (TC) at 1,000 lb (4.45 kN) tips at 1.8 degrees loose and 4.7 degrees lagged. That is a margin against being bumped, not a substitute for bracing.
- **Tall lifts at 7 to 9 ft (2.74 m):** the treated 4x4 build (TC) is allowed 2,360 lb (10.5 kN) at 9 ft (2.74 m) and the telescoping pipe build (TS) 5,830 lb (25.9 kN), both held at both ends. Lifting the eave top plate needs 660 lb (2.94 kN) per post at 4 ft (1.22 m) spacing and up to 3,120 lb (13.9 kN) at 8 ft (2.44 m) when leading with the wall hanging.
- **Check the beams themselves.** By these load estimates a dressed No.2 4x6 spanning 8 ft (2.44 m) under the eave wall is at 1.65 times its bending allowable before any live load. The original beams are probably full-size, denser lumber and the wall above shares the load, so this is a flag to measure, not a finding.

## 1. Unit loads used

| item | value used | basis |
|---|---|---|
| floor dead load | 10 psf (0.479 kPa) | estimate (joists and plank floor) |
| roof dead load, on plan | 10 psf (0.479 kPa) | estimate (rafters, deck, one layer of shingles) |
| ceiling dead load | 5 psf (0.239 kPa) | estimate |
| exterior wall | 10 psf (0.479 kPa) of wall, 9.5 ft (2.90 m) high | estimate; wall height assumed |
| interior bearing wall on the spine | 8 psf (0.383 kPa) of wall | estimate; assumes ceiling joists bear on a center wall |
| contents left in during the lift | 10 psf (0.479 kPa) of floor | estimate |
| floor live load (in service) | 40 psf (1.92 kPa) | IRC Table R301.5, confirmed |
| attic live load (in service) | 10 psf (0.479 kPa) | IRC Table R301.5, attic without storage, confirmed |
| roof live load (in service) | 20 psf (0.958 kPa) | IRC, recalled |
| roof overhang | 1.5 ft (0.457 m) | assumed |
| soil under pads | 1,500 psf (71.8 kPa) | IRC Table R401.4.1 presumptive value for clay, recalled |

Roof framing is assumed to bear on the two eave walls; floor joists span from each eave beam to the spine.

## 2. Load on one pier

![pier reactions](../results/figs/M_pier_reactions.png)

| beam line | pier spacing, ft (m) | dead, lb/ft (kg/m) | lifting, lb/ft (kg/m) | pier reaction while lifting, lb (kN) | leading the lift (x1.5), lb (kN) | neighbors unloaded (x2), lb (kN) | in service with live load, lb (kN) |
|---|---|---|---|---|---|---|---|
| eave wall (perimeter 4x6) | 6 (1.83) | 320 (476) | 380 (566) | 2,280 (10.1) | 3,420 (15.2) | 4,560 (20.3) | 4,485 (20.0) |
| eave wall (perimeter 4x6) | 8 (2.44) | 320 (476) | 380 (566) | 3,040 (13.5) | 4,560 (20.3) | 6,080 (27.0) | 5,980 (26.6) |
| spine (6x6) | 6 (1.83) | 256 (381) | 376 (560) | 2,256 (10.0) | 3,384 (15.1) | 4,512 (20.1) | 4,416 (19.6) |
| spine (6x6) | 8 (2.44) | 256 (381) | 376 (560) | 3,008 (13.4) | 4,512 (20.1) | 6,016 (26.8) | 5,888 (26.2) |
| gable end wall (perimeter 4x6) | 6 (1.83) | 132 (196) | 138 (205) | 830 (3.69) | 1,246 (5.54) | 1,661 (7.39) | 951 (4.23) |
| gable end wall (perimeter 4x6) | 8 (2.44) | 132 (196) | 138 (205) | 1,107 (4.92) | 1,661 (7.39) | 2,214 (9.85) | 1,268 (5.64) |

"In service" is dead load plus 0.75 of floor, attic and roof live load, or dead plus full floor live load, whichever is greater. It is what a pier sees after the work, not what a jack lifts.

Raising one support ahead of its neighbors adds load through the beam's stiffness, as long as the neighbors stay in contact:

| beam | pier spacing, ft (m) | extra reaction per inch of lead, lb (kN) |
|---|---|---|
| 4x6 | 6 (1.83) | 1,092 (4.86) |
| 4x6 | 8 (2.44) | 461 (2.05) |
| 6x6 | 6 (1.83) | 1,471 (6.54) |
| 6x6 | 8 (2.44) | 621 (2.76) |

The wall on top of the beam is far stiffer than the beam, so in practice a leading jack picks up load quickly until the neighboring piers unload. That is why twice the tributary load is used as the bound.

Beam bending between piers (continuous beam, modern dressed sizes and No.2 values; 4x6 and 6x6 bending values recalled):

| beam | pier spacing, ft (m) | load | bending stress, psi (MPa) | allowable, psi (MPa) | ratio |
|---|---|---|---|---|---|
| 4x6 | 6 (1.83) | while lifting | 930 (6.41) | 1,000 (6.89) | 0.93 |
| 4x6 | 6 (1.83) | in service with live load | 1,830 (12.6) | 1,000 (6.89) | 1.83 |
| 4x6 | 8 (2.44) | while lifting | 1,654 (11.4) | 1,000 (6.89) | 1.65 |
| 4x6 | 8 (2.44) | in service with live load | 3,253 (22.4) | 1,000 (6.89) | 3.25 |
| 6x6 | 6 (1.83) | while lifting | 586 (4.04) | 850 (5.86) | 0.69 |
| 6x6 | 6 (1.83) | in service with live load | 1,147 (7.91) | 850 (5.86) | 1.35 |
| 6x6 | 8 (2.44) | while lifting | 1,041 (7.18) | 850 (5.86) | 1.23 |
| 6x6 | 8 (2.44) | in service with live load | 2,038 (14.1) | 850 (5.86) | 2.4 |

## 3. Head bearing against 2x and 4x lumber

Allowable load, lb, by head and by what it pushes against (Southern Pine No.2, dry, bearing across the grain, NDS bearing-area factor included). A plate only counts as far as it is stiff: about 4.4 times its thickness beyond the screw.

| head | 4x beam | 2x on edge | doubled 2x on edge | 2x4 plate flat |
|---|---|---|---|---|
| bare 1 in (25.4 mm) nut | 1,380 | 1,380 | 1,380 | 1,380 |
| 3 x 3 x 1/4 plate | 5,720 | 2,860 | 5,720 | 5,720 |
| 4 x 4 x 3/8 plate | 8,650 | 3,710 | 7,420 | 8,650 |
| 4 x 4 x 1/2 plate | 8,650 | 3,710 | 7,420 | 8,650 |
| 5 x 5 x 1/2 plate | 10,630 | 4,560 | 9,110 | 10,630 |
| 4 x 6 x 3/8 plate | 9,200 | 3,940 | 7,880 | 9,200 |
| 4 x 8 x 1/2 plate | 11,360 | 4,870 | 9,730 | 11,360 |
| 4 x 8 x 3/4 plate | 14,930 | 6,400 | 12,800 | 14,930 |
| 3 x 8 x 3/8 saddle with two 3/8 x 2 lugs | 13,560 | 6,780 | 13,560 | 13,560 |

- A 1920 "2x" is often 1-5/8 to 2 in (50.8 mm) thick and denser than modern lumber. The table uses 1-1/2 in (38.1 mm), which is the low side.
- The saddle is a 3 x 8 x 3/8 plate with two 3/8 x 2 flats welded on edge, 1-5/8 in (41.3 mm) apart. The lugs stiffen the plate over its whole length and keep the joist from rolling off.
- A 2x4 wall plate lying flat bears like a 4x beam, but it is only 1-1/2 in (38.1 mm) thick: put the head under a stud, or use a spreader.

## 4. Spreader boards under several joists

One jack at the center of a board that picks up 2, 3 or 4 joists (equal joist loads, 6 in (152 mm) head, 7-day load duration factor 1.25). Total load on the jack, lb:

| board | joist spacing, in (mm) | 2 joists, lb (kN) | 2: limit | 3 joists, lb (kN) | 3: limit | 4 joists, lb (kN) | 4: limit |
|---|---|---|---|---|---|---|---|
| 2x6 flat | 16 (406) | 1,130 (5.03) | bending | 650 (2.89) | bending | 440 (1.96) | bending |
| 2x6 flat | 24 (610) | 630 (2.80) | bending | 410 (1.82) | bending | 270 (1.20) | bending |
| 4x4 | 16 (406) | 3,570 (15.9) | shear | 2,270 (10.1) | bending | 1,510 (6.72) | bending |
| 4x4 | 24 (610) | 2,180 (9.70) | bending | 1,400 (6.23) | bending | 940 (4.18) | bending |
| 4x6 flat | 16 (406) | 5,610 (25.0) | bending | 3,240 (14.4) | bending | 2,160 (9.61) | bending |
| 4x6 flat | 24 (610) | 3,120 (13.9) | bending | 2,010 (8.94) | bending | 1,340 (5.96) | bending |
| 4x6 on edge | 16 (406) | 7,420 (33.0) | bearing under joist | 5,090 (22.6) | bending | 3,390 (15.1) | bending |
| 4x6 on edge | 24 (610) | 4,900 (21.8) | bending | 3,150 (14.0) | bending | 2,100 (9.34) | bending |
| 6x6 | 16 (406) | 7,730 (34.4) | bearing under joist | 6,800 (30.2) | bending | 4,530 (20.2) | bending |
| 6x6 | 24 (610) | 6,550 (29.1) | bending | 4,210 (18.7) | bending | 2,810 (12.5) | bending |

A 2x laid flat is not a spreader: it bends at a few hundred pounds. Use a 4x6 on edge or a 6x6, and keep the outer joists within about 16 in (406 mm) of the jack.

## 5. Ground pads

At the presumptive 1,500 psf (71.8 kPa) for clay (not measured for this site; soft or wet gumbo can be less):

| load, lb (kN) | pad area, sq ft | square pad side, in (mm) | side at 2,000 psf (95.8 kPa), in (mm) |
|---|---|---|---|
| 2,000.0 (8.90) | 1.33 | 13.9 (353) | 12 (305) |
| 3,000.0 (13.3) | 2 | 17 (432) | 14.7 (373) |
| 4,000.0 (17.8) | 2.67 | 19.6 (498) | 17 (432) |
| 5,000.0 (22.2) | 3.33 | 21.9 (556) | 19 (483) |
| 6,000.0 (26.7) | 4 | 24 (610) | 20.8 (528) |
| 8,000.0 (35.6) | 5.33 | 27.7 (704) | 24 (610) |

- A board laid flat spreads load only about 9 in (229 mm) past the piece above it for a 2x and 20 in (508 mm) for a 4x (bending along the grain). Across the grain a single layer splits, so build pads in two crossed layers.
- Example for 5,000 lb (22.2 kN): three 2x8 x 24 in side by side, with three more laid across them, gives 21.75 x 24 in (552 x 610 mm) under a 6 in (152 mm) base plate.
- On a cinderblock, do not stand the plate on the hollow cores. Use a solid cap block or a 2x pad that spans to the face shells.

## 6. Lag screws through the plate holes

The optimized builds have four 7/16 in (11.1 mm) holes in the base plate and two in the head plate for 3/8 x 4 lag screws
(2-1/2 in (63.5 mm) of thread in the wood, 5/16 in (7.9 mm) pilot holes). NDS reference values per screw in Southern Pine:
880 lb (3.91 kN) withdrawal and 192 lb (854 N) sideways across the grain through a 3/8 in (9.5 mm) plate (yield-limit equations, recalled).

What they are for, in order of value:

1. **Stopping kick-out and walking.** A leaning jack under a braced house pushes sideways with the load times the tangent of the lean. The lags carry it:

| jack load, lb (kN) | thrust at 1 deg lean, lb (kN) | at 2 deg, lb (kN) | at 4 deg, lb (kN) | two head lags hold, lb (kN) | four base lags hold, lb (kN) | lean the head lags can hold, deg |
|---|---|---|---|---|---|---|
| 2,000 (8.90) | 34.9 (0.155) | 69.8 (0.310) | 140 (0.623) | 384 (1.71) | 769 (3.42) | 10.9 |
| 3,000 (13.3) | 52.4 (0.233) | 105 (0.467) | 210 (0.934) | 384 (1.71) | 769 (3.42) | 7.3 |
| 4,000 (17.8) | 69.8 (0.310) | 140 (0.623) | 280 (1.25) | 384 (1.71) | 769 (3.42) | 5.49 |
| 5,000 (22.2) | 87.3 (0.388) | 175 (0.778) | 350 (1.56) | 384 (1.71) | 769 (3.42) | 4.4 |
| 6,000 (26.7) | 105 (0.467) | 210 (0.934) | 420 (1.87) | 384 (1.71) | 769 (3.42) | 3.67 |

2. **Making the end of a tall post a real connection**, so the brace force (about 4 % of the load, section 7 of `tall_lifts.md`) has somewhere to go.
3. **Some resistance to tipping.** Each lag in tension is counted at twice its NDS reference withdrawal value (mean ultimate is about 4.5 times), and the tip-over load is still divided by 2.5:

![lag effect](../results/figs/M_lag_effect.png)

| jack | load, lb (kN) | tips at, deg (loose) | tips at, deg (lagged) | free-standing allowable at 1 deg, lagged, lb (kN) | free-standing allowable at 1 deg, loose, lb (kN) |
|---|---|---|---|---|---|
| C1 | 1,000 (4.45) | 7 | 7.7 |  |  |
| C1 | 2,000 (8.90) | 6.6 | 7.3 |  |  |
| C1 | 3,000 (13.3) | 5.7 | 5.7 |  |  |
| C1 | 5,000 (22.2) | 4.1 | 4.1 | 5,200 (23.1) | 4,940 (22.0) |
| S1 | 1,000 (4.45) | 8.4 | held by the lags |  |  |
| S1 | 2,000 (8.90) | 8.2 | 16.1 |  |  |
| S1 | 3,000 (13.3) | 8 | 13.1 |  |  |
| S1 | 5,000 (22.2) | 7.6 | 9.3 | 9,870 (43.9) | 9,360 (41.6) |
| TC at 7 ft (2.13 m) | 1,000 (4.45) | 2.3 | 6.1 |  |  |
| TC at 7 ft (2.13 m) | 2,000 (8.90) | 2 | 3.2 |  |  |
| TC at 7 ft (2.13 m) | 3,000 (13.3) | 1.5 | 2.1 |  |  |
| TC at 7 ft (2.13 m) | 5,000 (22.2) | 0.9 | 1.1 | 2,110 (9.39) | 1,840 (8.18) |
| TC at 8 ft (2.44 m) | 1,000 (4.45) | 2 | 5.3 |  |  |
| TC at 8 ft (2.44 m) | 2,000 (8.90) | 1.8 | 2.8 |  |  |
| TC at 8 ft (2.44 m) | 3,000 (13.3) | 1.4 | 1.9 |  |  |
| TC at 8 ft (2.44 m) | 5,000 (22.2) | 0.8 | 1 | 1,960 (8.72) | 1,650 (7.34) |
| TC at 9 ft (2.74 m) | 1,000 (4.45) | 1.8 | 4.7 |  |  |
| TC at 9 ft (2.74 m) | 2,000 (8.90) | 1.6 | 2.5 |  |  |
| TC at 9 ft (2.74 m) | 3,000 (13.3) | 1.2 | 1.7 |  |  |
| TC at 9 ft (2.74 m) | 5,000 (22.2) | 0.7 | 0.9 | 1,820 (8.10) | 1,470 (6.54) |
| TS at 7 ft (2.13 m) | 1,000 (4.45) | 3.3 | 22.3 |  |  |
| TS at 7 ft (2.13 m) | 2,000 (8.90) | 3 | 4 |  |  |
| TS at 7 ft (2.13 m) | 3,000 (13.3) | 2.3 | 2.6 |  |  |
| TS at 7 ft (2.13 m) | 5,000 (22.2) | 1.5 | 1.5 | 2,870 (12.8) | 2,870 (12.8) |
| TS at 8 ft (2.44 m) | 1,000 (4.45) | 2.8 | 19.7 |  |  |
| TS at 8 ft (2.44 m) | 2,000 (8.90) | 2.6 | 3.5 |  |  |
| TS at 8 ft (2.44 m) | 3,000 (13.3) | 2 | 2.3 |  |  |
| TS at 8 ft (2.44 m) | 5,000 (22.2) | 1.3 | 1.3 | 2,320 (10.3) | 2,320 (10.3) |
| TS at 9 ft (2.74 m) | 1,000 (4.45) | 2.4 | 17.6 |  |  |
| TS at 9 ft (2.74 m) | 2,000 (8.90) | 2.2 | 3 |  |  |
| TS at 9 ft (2.74 m) | 3,000 (13.3) | 1.7 | 1.9 |  |  |
| TS at 9 ft (2.74 m) | 5,000 (22.2) | 1.1 | 1.1 | 1,830 (8.14) | 1,830 (8.14) |

Short jacks gain little because the hinge that forms first is the screw at its root, which the lags cannot stiffen.
The strength build gains more because its 1-1/2 in (38.1 mm) screw is strong enough for the lagged plates to matter.
A 2x on edge is too narrow for a lag from below: screw through the saddle lugs into the side of the joist instead (two 1/4 x 1-1/2 in (6.3 x 38.1 mm) screws), which locates the head but adds no tipping resistance.

Lag screws are minimal bracing. They hold the jack to the house; they do not hold the house. Diagonal braces or cribbing still have to stop the house moving sideways.

## 7. Tall lifts at 7, 8 and 9 ft (2.74 m)

Demand when the eave wall's top plate is lifted, per post:

| post spacing, ft (m) | roof and ceiling only, lb (kN) | leading (x1.5), lb (kN) | with the wall hanging from the plate, lb (kN) | with the wall, leading (x1.5), lb (kN) |
|---|---|---|---|---|
| 2 (0.610) | 330 (1.47) | 495 (2.20) | 520 (2.31) | 780 (3.47) |
| 4 (1.22) | 660 (2.94) | 990 (4.40) | 1,040 (4.63) | 1,560 (6.94) |
| 6 (1.83) | 990 (4.40) | 1,485 (6.61) | 1,560 (6.94) | 2,340 (10.4) |
| 8 (2.44) | 1,320 (5.87) | 1,980 (8.81) | 2,080 (9.25) | 3,120 (13.9) |

The two optimized tall builds (TC values use wet-service factors because treated posts are sold wet):

![tall](../results/figs/M_tall_7_8_9.png)

| design | height, ft (m) | allowable, held at both ends, lb (kN) | governed by | sideways bow at allowable, in (mm) | bow at 1,500 lb (6.67 kN), in (mm) | free-standing at 1 deg, lagged, lb (kN) | free-standing at 1 deg, loose, lb (kN) |
|---|---|---|---|---|---|---|---|
| TC | 7 (2.13) | 3,210 (14.3) | column: buckling with bow, eccentricity and the soft screw | 0.53 (13.5) | 0.43 (10.9) | 2,110 (9.39) | 1,840 (8.18) |
| TS | 7 (2.13) | 8,280 (36.8) | telescope: pin double shear | 0.38 (9.7) | 0.23 (5.8) | 2,870 (12.8) | 2,870 (12.8) |
| TC | 8 (2.44) | 2,750 (12.2) | column: buckling with bow, eccentricity and the soft screw | 0.61 (15.5) | 0.5 (12.7) | 1,960 (8.72) | 1,650 (7.34) |
| TS | 8 (2.44) | 7,100 (31.6) | column: buckling with bow, eccentricity and the soft screw | 0.5 (12.7) | 0.3 (7.6) | 2,320 (10.3) | 2,320 (10.3) |
| TC | 9 (2.74) | 2,360 (10.5) | column: buckling with bow, eccentricity and the soft screw | 0.68 (17.3) | 0.59 (15) | 1,820 (8.10) | 1,470 (6.54) |
| TS | 9 (2.74) | 5,830 (25.9) | column: buckling with bow, eccentricity and the soft screw | 0.67 (17) | 0.42 (10.7) | 1,830 (8.14) | 1,830 (8.14) |

Other columns with the 1-1/4 in (31.8 mm) Acme screw, held at both ends, lb:

| column | 7 ft (2.13 m) | 8 ft (2.44 m) | 9 ft (2.74 m) | 7 ft (2.13 m), treated (wet) | 8 ft (2.44 m), treated (wet) | 9 ft (2.74 m), treated (wet) |
|---|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 6,840 | 5,850 | 4,970 | - | - | - |
| 2-1/2 in Sch 40 pipe | 12,650 | 11,300 | 9,990 | - | - | - |
| 3 in Sch 40 pipe | 14,810 | 14,810 | 14,810 | - | - | - |
| 4x4 SP No.2 post | 3,540 | 3,010 | 2,570 | 3,310 | 2,810 | 2,400 |
| 4x6 SP No.2 post | 5,260 | 4,510 | 3,880 | 4,930 | 4,210 | 3,620 |
| 6x6 SP No.2 post | 8,330 | 7,950 | 7,500 | 8,110 | 7,710 | 7,250 |

- Lumber bow is taken as length/240 and pipe bow as length/500, with the load one-sixth of the depth off center. Sight down the actual post and reject one that is worse.
- At 9 ft (2.74 m) a treated 4x4 is good for one post every 4 to 6 ft (1.83 m) under the eave plate, not every 8 ft (2.44 m). Use TS, a 4x6 braced in its weak direction, or closer posts for more.
- None of the tall builds may stand free. Lag both ends and brace in two directions (`tall_lifts.md`).
