# McIlhenny house: loads, bearing, pads, lag bracing and tall lifts

Calculated with `analysis/09_mcilhenny.py` from the description of the house: 24 ft wide, single storey, built 1920,
4x6 perimeter beams, a 6x6 beam down the middle, cinderblock piers at 6 or 8 ft, 2x4 walls and plates.
Nothing here was measured. Every unit load below is an estimate to be replaced by a measurement; the
tables scale in proportion.

## Summary

- **A pier under an eave wall or the spine carries about 2,256 to 3,040 lb while lifting** (dead load plus contents, 6 and 8 ft spacing); under the gable ends about 830 to 1,107 lb. Leading a lift raises that toward 4,560 lb, and the bound with both neighbours unloaded is 6,080 lb.
- **Jack demands used for the design search:** allowable when braced at least 6,080 lb, free-standing at 2 degrees at least 3,040 lb, screw turned under at least 4,560 lb.
- **Against a 2x on edge a flat plate carries less than half of what it carries on a 4x.** A 4 x 4 plate is allowed 3,710 lb on a single joist against 8,650 lb on a 4x beam. An 8 in saddle with side lugs brings a single joist to 6,780 lb.
- **Lag screws through the plate holes keep the jack from being kicked out; they do not make a short jack much harder to tip.** Two 3/8 in lags in the head hold 384 lb sideways, which covers the thrust of a 5,000 lb jack leaning 4.4 degrees. The tip-over lean of the short jacks barely changes because the screw bends first.
- **On a tall post the lags matter.** A 9 ft treated 4x4 (TC) at 1,000 lb tips at 1.8 degrees loose and 4.7 degrees lagged. That is a margin against being bumped, not a substitute for bracing.
- **Tall lifts at 7 to 9 ft:** the treated 4x4 build (TC) is allowed 2,360 lb at 9 ft and the telescoping pipe build (TS) 5,860 lb, both held at both ends. Lifting the eave top plate needs 660 lb per post at 4 ft spacing and up to 3,120 lb at 8 ft when leading with the wall hanging.
- **Check the beams themselves.** By these load estimates a dressed No.2 4x6 spanning 8 ft under the eave wall is at 1.65 times its bending allowable before any live load. The original beams are probably full-size, denser lumber and the wall above shares the load, so this is a flag to measure, not a finding.

## 1. Unit loads used

| item | value used | basis |
|---|---|---|
| floor dead load | 10 psf | estimate (joists and plank floor) |
| roof dead load, on plan | 10 psf | estimate (rafters, deck, one layer of shingles) |
| ceiling dead load | 5 psf | estimate |
| exterior wall | 10 psf of wall, 9.5 ft high | estimate; wall height assumed |
| interior bearing wall on the spine | 8 psf of wall | estimate; assumes ceiling joists bear on a centre wall |
| contents left in during the lift | 10 psf of floor | estimate |
| floor live load (in service) | 40 psf | IRC Table R301.5, confirmed |
| attic live load (in service) | 10 psf | IRC Table R301.5, attic without storage, confirmed |
| roof live load (in service) | 20 psf | IRC, recalled |
| roof overhang | 1.5 ft | assumed |
| soil under pads | 1,500 psf | IRC Table R401.4.1 presumptive value for clay, recalled |

Roof framing is assumed to bear on the two eave walls; floor joists span from each eave beam to the spine.

## 2. Load on one pier

![pier reactions](../results/figs/M_pier_reactions.png)

| beam line | pier spacing, ft | dead, lb/ft | lifting, lb/ft | pier reaction while lifting, lb | leading the lift (x1.5), lb | neighbours unloaded (x2), lb | in service with live load, lb |
|---|---|---|---|---|---|---|---|
| eave wall (perimeter 4x6) | 6 | 320 | 380 | 2,280 | 3,420 | 4,560 | 4,485 |
| eave wall (perimeter 4x6) | 8 | 320 | 380 | 3,040 | 4,560 | 6,080 | 5,980 |
| spine (6x6) | 6 | 256 | 376 | 2,256 | 3,384 | 4,512 | 4,416 |
| spine (6x6) | 8 | 256 | 376 | 3,008 | 4,512 | 6,016 | 5,888 |
| gable end wall (perimeter 4x6) | 6 | 132 | 138 | 830 | 1,246 | 1,661 | 951 |
| gable end wall (perimeter 4x6) | 8 | 132 | 138 | 1,107 | 1,661 | 2,214 | 1,268 |

"In service" is dead load plus 0.75 of floor, attic and roof live load, or dead plus full floor live load, whichever is greater. It is what a pier sees after the work, not what a jack lifts.

Raising one support ahead of its neighbours adds load through the beam's stiffness, as long as the neighbours stay in contact:

| beam | pier spacing, ft | extra reaction per inch of lead, lb |
|---|---|---|
| 4x6 | 6 | 1,092 |
| 4x6 | 8 | 461 |
| 6x6 | 6 | 1,471 |
| 6x6 | 8 | 621 |

The wall on top of the beam is far stiffer than the beam, so in practice a leading jack picks up load quickly until the neighbouring piers unload. That is why twice the tributary load is used as the bound.

Beam bending between piers (continuous beam, modern dressed sizes and No.2 values; 4x6 and 6x6 bending values recalled):

| beam | pier spacing, ft | load | bending stress, psi | allowable, psi | ratio |
|---|---|---|---|---|---|
| 4x6 | 6 | while lifting | 930 | 1,000 | 0.93 |
| 4x6 | 6 | in service with live load | 1,830 | 1,000 | 1.83 |
| 4x6 | 8 | while lifting | 1,654 | 1,000 | 1.65 |
| 4x6 | 8 | in service with live load | 3,253 | 1,000 | 3.25 |
| 6x6 | 6 | while lifting | 586 | 850 | 0.69 |
| 6x6 | 6 | in service with live load | 1,147 | 850 | 1.35 |
| 6x6 | 8 | while lifting | 1,041 | 850 | 1.23 |
| 6x6 | 8 | in service with live load | 2,038 | 850 | 2.4 |

## 3. Head bearing against 2x and 4x lumber

Allowable load, lb, by head and by what it pushes against (Southern Pine No.2, dry, bearing across the grain, NDS bearing-area factor included). A plate only counts as far as it is stiff: about 4.4 times its thickness beyond the screw.

| head | 4x beam | 2x on edge | doubled 2x on edge | 2x4 plate flat |
|---|---|---|---|---|
| bare 1 in nut | 1,380 | 1,380 | 1,380 | 1,380 |
| 3 x 3 x 1/4 plate | 5,720 | 2,860 | 5,720 | 5,720 |
| 4 x 4 x 3/8 plate | 8,650 | 3,710 | 7,420 | 8,650 |
| 4 x 4 x 1/2 plate | 8,650 | 3,710 | 7,420 | 8,650 |
| 5 x 5 x 1/2 plate | 10,630 | 4,560 | 9,110 | 10,630 |
| 4 x 6 x 3/8 plate | 9,200 | 3,940 | 7,880 | 9,200 |
| 4 x 8 x 1/2 plate | 11,360 | 4,870 | 9,730 | 11,360 |
| 4 x 8 x 3/4 plate | 14,930 | 6,400 | 12,800 | 14,930 |
| 3 x 8 x 3/8 saddle with two 3/8 x 2 lugs | 13,560 | 6,780 | 13,560 | 13,560 |

- A 1920 "2x" is often 1-5/8 to 2 in thick and denser than modern lumber. The table uses 1-1/2 in, which is the low side.
- The saddle is a 3 x 8 x 3/8 plate with two 3/8 x 2 flats welded on edge, 1-5/8 in apart. The lugs stiffen the plate over its whole length and keep the joist from rolling off.
- A 2x4 wall plate lying flat bears like a 4x beam, but it is only 1-1/2 in thick: put the head under a stud, or use a spreader.

## 4. Spreader boards under several joists

One jack at the centre of a board that picks up 2, 3 or 4 joists (equal joist loads, 6 in head, 7-day load duration factor 1.25). Total load on the jack, lb:

| board | joist spacing, in | 2 joists, lb | 2: limit | 3 joists, lb | 3: limit | 4 joists, lb | 4: limit |
|---|---|---|---|---|---|---|---|
| 2x6 flat | 16 | 1,130 | bending | 650 | bending | 440 | bending |
| 2x6 flat | 24 | 630 | bending | 410 | bending | 270 | bending |
| 4x4 | 16 | 3,570 | shear | 2,270 | bending | 1,510 | bending |
| 4x4 | 24 | 2,180 | bending | 1,400 | bending | 940 | bending |
| 4x6 flat | 16 | 5,610 | bending | 3,240 | bending | 2,160 | bending |
| 4x6 flat | 24 | 3,120 | bending | 2,010 | bending | 1,340 | bending |
| 4x6 on edge | 16 | 7,420 | bearing under joist | 5,090 | bending | 3,390 | bending |
| 4x6 on edge | 24 | 4,900 | bending | 3,150 | bending | 2,100 | bending |
| 6x6 | 16 | 7,730 | bearing under joist | 6,800 | bending | 4,530 | bending |
| 6x6 | 24 | 6,550 | bending | 4,210 | bending | 2,810 | bending |

A 2x laid flat is not a spreader: it bends at a few hundred pounds. Use a 4x6 on edge or a 6x6, and keep the outer joists within about 16 in of the jack.

## 5. Ground pads

At the presumptive 1,500 psf for clay (not measured for this site; soft or wet gumbo can be less):

| load, lb | pad area, sq ft | square pad side, in | side at 2,000 psf, in |
|---|---|---|---|
| 2,000.0 | 1.33 | 13.9 | 12 |
| 3,000.0 | 2 | 17 | 14.7 |
| 4,000.0 | 2.67 | 19.6 | 17 |
| 5,000.0 | 3.33 | 21.9 | 19 |
| 6,000.0 | 4 | 24 | 20.8 |
| 8,000.0 | 5.33 | 27.7 | 24 |

- A board laid flat spreads load only about 9 in past the piece above it for a 2x and 20 in for a 4x (bending along the grain). Across the grain a single layer splits, so build pads in two crossed layers.
- Example for 5,000 lb: three 2x8 x 24 in side by side, with three more laid across them, gives 21.75 x 24 in under a 6 in base plate.
- On a cinderblock, do not stand the plate on the hollow cores. Use a solid cap block or a 2x pad that spans to the face shells.

## 6. Lag screws through the plate holes

The optimised builds have four 7/16 in holes in the base plate and two in the head plate for 3/8 x 4 lag screws
(2-1/2 in of thread in the wood, 5/16 in pilot holes). NDS reference values per screw in Southern Pine:
880 lb withdrawal and 192 lb sideways across the grain through a 3/8 in plate (yield-limit equations, recalled).

What they are for, in order of value:

1. **Stopping kick-out and walking.** A leaning jack under a braced house pushes sideways with the load times the tangent of the lean. The lags carry it:

| jack load, lb | thrust at 1 deg lean, lb | at 2 deg, lb | at 4 deg, lb | two head lags hold, lb | four base lags hold, lb | lean the head lags can hold, deg |
|---|---|---|---|---|---|---|
| 2,000 | 34.9 | 69.8 | 140 | 384 | 769 | 10.9 |
| 3,000 | 52.4 | 105 | 210 | 384 | 769 | 7.3 |
| 4,000 | 69.8 | 140 | 280 | 384 | 769 | 5.49 |
| 5,000 | 87.3 | 175 | 350 | 384 | 769 | 4.4 |
| 6,000 | 105 | 210 | 420 | 384 | 769 | 3.67 |

2. **Making the end of a tall post a real connection**, so the brace force (about 4 % of the load, section 7 of `tall_lifts.md`) has somewhere to go.
3. **Some resistance to tipping.** Each lag in tension is counted at twice its NDS reference withdrawal value (mean ultimate is about 4.5 times), and the tip-over load is still divided by 2.5:

![lag effect](../results/figs/M_lag_effect.png)

| jack | load, lb | tips at, deg (loose) | tips at, deg (lagged) | free-standing allowable at 1 deg, lagged, lb | free-standing allowable at 1 deg, loose, lb |
|---|---|---|---|---|---|
| C1 | 1,000 | 7.2 | 7.9 |  |  |
| C1 | 2,000 | 6.8 | 7.5 |  |  |
| C1 | 3,000 | 5.9 | 5.9 |  |  |
| C1 | 5,000 | 4.1 | 4.1 | 5,200 | 4,940 |
| S1 | 1,000 | 8.4 | held by the lags |  |  |
| S1 | 2,000 | 8.2 | 16.1 |  |  |
| S1 | 3,000 | 8 | 13.1 |  |  |
| S1 | 5,000 | 7.6 | 10.2 | 10,130 | 9,360 |
| TC at 7 ft | 1,000 | 2.3 | 6.1 |  |  |
| TC at 7 ft | 2,000 | 2 | 3.2 |  |  |
| TC at 7 ft | 3,000 | 1.5 | 2.1 |  |  |
| TC at 7 ft | 5,000 | 0.9 | 1.1 | 2,110 | 1,840 |
| TC at 8 ft | 1,000 | 2 | 5.3 |  |  |
| TC at 8 ft | 2,000 | 1.8 | 2.8 |  |  |
| TC at 8 ft | 3,000 | 1.4 | 1.9 |  |  |
| TC at 8 ft | 5,000 | 0.8 | 1 | 1,960 | 1,650 |
| TC at 9 ft | 1,000 | 1.8 | 4.7 |  |  |
| TC at 9 ft | 2,000 | 1.6 | 2.5 |  |  |
| TC at 9 ft | 3,000 | 1.2 | 1.7 |  |  |
| TC at 9 ft | 5,000 | 0.7 | 0.9 | 1,820 | 1,470 |
| TS at 7 ft | 1,000 | 3.3 | 22.8 |  |  |
| TS at 7 ft | 2,000 | 3.2 | 4.6 |  |  |
| TS at 7 ft | 3,000 | 2.5 | 3.1 |  |  |
| TS at 7 ft | 5,000 | 1.7 | 1.8 | 3,030 | 3,030 |
| TS at 8 ft | 1,000 | 2.8 | 20.2 |  |  |
| TS at 8 ft | 2,000 | 2.7 | 4 |  |  |
| TS at 8 ft | 3,000 | 2.1 | 2.6 |  |  |
| TS at 8 ft | 5,000 | 1.5 | 1.5 | 2,320 | 2,320 |
| TS at 9 ft | 1,000 | 2.4 | 18 |  |  |
| TS at 9 ft | 2,000 | 2.4 | 3.5 |  |  |
| TS at 9 ft | 3,000 | 1.8 | 2.3 |  |  |
| TS at 9 ft | 5,000 | 1.2 | 1.3 | 1,830 | 1,830 |

Short jacks gain little because the hinge that forms first is the screw at its root, which the lags cannot stiffen.
The strength build gains more because its 1-1/2 in screw is strong enough for the lagged plates to matter.
A 2x on edge is too narrow for a lag from below: screw through the saddle lugs into the side of the joist instead (two 1/4 x 1-1/2 in screws), which locates the head but adds no tipping resistance.

Lag screws are minimal bracing. They hold the jack to the house; they do not hold the house. Diagonal braces or cribbing still have to stop the house moving sideways.

## 7. Tall lifts at 7, 8 and 9 ft

Demand when the eave wall's top plate is lifted, per post:

| post spacing, ft | roof and ceiling only, lb | leading (x1.5), lb | with the wall hanging from the plate, lb | leading (x1.5) , lb |
|---|---|---|---|---|
| 2 | 330 | 495 | 520 | 780 |
| 4 | 660 | 990 | 1,040 | 1,560 |
| 6 | 990 | 1,485 | 1,560 | 2,340 |
| 8 | 1,320 | 1,980 | 2,080 | 3,120 |

The two optimised tall builds (TC values use wet-service factors because treated posts are sold wet):

![tall](../results/figs/M_tall_7_8_9.png)

| design | height, ft | allowable, held at both ends, lb | governed by | sideways bow at allowable, in | bow at 1,500 lb, in | free-standing at 1 deg, lagged, lb | free-standing at 1 deg, loose, lb |
|---|---|---|---|---|---|---|---|
| TC | 7 | 3,210 | column: buckling with bow, eccentricity and the soft screw | 0.53 | 0.43 | 2,110 | 1,840 |
| TS | 7 | 8,280 | telescope: pin double shear | 0.37 | 0.23 | 3,030 | 3,030 |
| TC | 8 | 2,750 | column: buckling with bow, eccentricity and the soft screw | 0.61 | 0.5 | 1,960 | 1,650 |
| TS | 8 | 7,160 | column: buckling with bow, eccentricity and the soft screw | 0.49 | 0.3 | 2,320 | 2,320 |
| TC | 9 | 2,360 | column: buckling with bow, eccentricity and the soft screw | 0.68 | 0.59 | 1,820 | 1,470 |
| TS | 9 | 5,860 | column: buckling with bow, eccentricity and the soft screw | 0.66 | 0.42 | 1,830 | 1,830 |

Other columns with the 1-1/4 in Acme screw, held at both ends, lb:

| column | 7 ft | 8 ft | 9 ft | 7 ft, treated (wet) | 8 ft, treated (wet) | 9 ft, treated (wet) |
|---|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 6,840 | 5,850 | 4,970 | - | - | - |
| 2-1/2 in Sch 40 pipe | 12,650 | 11,300 | 9,990 | - | - | - |
| 3 in Sch 40 pipe | 16,570 | 16,570 | 15,770 | - | - | - |
| 4x4 SP No.2 post | 3,540 | 3,010 | 2,570 | 3,310 | 2,810 | 2,400 |
| 4x6 SP No.2 post | 5,260 | 4,510 | 3,880 | 4,930 | 4,210 | 3,620 |
| 6x6 SP No.2 post | 8,330 | 7,950 | 7,500 | 8,110 | 7,710 | 7,250 |

- Lumber bow is taken as length/240 and pipe bow as length/500, with the load one-sixth of the depth off centre. Sight down the actual post and reject one that is worse.
- At 9 ft a treated 4x4 is good for one post every 4 to 6 ft under the eave plate, not every 8 ft. Use TS, a 4x6 braced in its weak direction, or closer posts for more.
- None of the tall builds may stand free. Lag both ends and brace in two directions (`tall_lifts.md`).
