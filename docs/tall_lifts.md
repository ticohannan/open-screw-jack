# Tall jack extensions: pipe and timber posts, 6 to 14 ft (4.27 m)

Written by `analysis/08_tall_lifts.py`; every number is read from `results/tables/tall_*.csv`. Calculated, not tested.

Scope: a 1-1/4 in-5 Acme screw jack (the M1 head, 5 in (127 mm) of screw exposed) on the end of a Schedule 40 pipe or a Southern Pine No.2 post, used to lift or hold a roof truss, a ceiling beam or an upper-floor beam from the floor below. Short crawl-space jacks are covered in `findings.md`.

## The short version

- **A tall jack must be held sideways at the top and the bottom.** Standing on its own, a 10 ft (3.05 m) 4x6 post on a 6 in (152 mm) plate tips at 1.4 degrees under 3 kip (13.3 kN) and a 10 ft (3.05 m) 3 in (76.2 mm) pipe at 1.6 degrees (1 degree is 2.1 in (53.3 mm) of lean in 10 ft (3.05 m)). Lag or nail the head to the member being lifted, fix the base, and brace anything over about 6 ft (1.83 m) in two directions.
- **With both ends held, buckling sets the load, and timber runs out fast.** At 10 ft (3.05 m): 4x4 2.2 kip (9.79 kN), 4x6 3.4 kip (15.1 kN), 6x6 7.0 kip (31.1 kN), 2 in (50.8 mm) pipe 4.2 kip (18.7 kN), 3 in (76.2 mm) pipe 14.4 kip (64.1 kN), 4 in (102 mm) pipe 14.8 kip (65.8 kN).
- **A 4x6 is no better than a 4x4 in its weak direction** unless it is braced that way: both buckle about the 3.5 in (88.9 mm) dimension. The 4x6 only carries more in proportion to its area (2,580 against 1,700 lb (7.56 kN) at 12 ft (3.66 m)).
- **Watch the bow.** At its allowable load a 10 ft (3.05 m) 4x6 already bows 0.77 in (19.6 mm) at mid-height and a 12 ft (3.66 m) one 0.93 in (23.6 mm); the bow grows without limit as the load approaches the elastic buckling load (12,980 lb (57.7 kN) at 12 ft (3.66 m), short-term). A bow that keeps growing as you lift is the warning: stop and add a brace or a second post.
- **Timber creeps.** Left under load, a post's bow keeps growing; treat a tall timber shore as a short-term lift and replace it with framing or a steel column.

## 1. Both ends held sideways: allowable load, lb

Assumptions: pin ends; an initial bow of length/500 for pipe (allowing for one joint) and length/240 for lumber; the load one-sixth of the depth off centre at the ends (a head plate bearing on one edge); the soft screw at one end included in the buckling length; AISC 360 H1 for pipe (A53-B, 35 ksi (241 MPa)), NDS 15.4 for posts, normal load duration, dry. Capped at 14,809 lb (65.9 kN), the allowable of the 1-1/4 in (31.8 mm) screw itself.

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 7,910 | 5,850 | 4,220 | 3,140 | 2,430 |
| 2-1/2 in Sch 40 pipe | 13,960 | 11,300 | 8,770 | 6,690 | 5,230 |
| 3 in Sch 40 pipe | 14,810 | 14,810 | 14,410 | 11,780 | 9,460 |
| 3-1/2 in Sch 40 pipe | 14,810 | 14,810 | 14,810 | 14,810 | 13,840 |
| 4 in Sch 40 pipe | 14,810 | 14,810 | 14,810 | 14,810 | 14,810 |
| 4x4 SP No.2 post | 4,190 | 3,010 | 2,220 | 1,700 | 1,330 |
| 4x6 SP No.2 post | 6,160 | 4,510 | 3,360 | 2,580 | 2,040 |
| 6x6 SP No.2 post | 8,640 | 7,950 | 7,000 | 5,990 | 5,060 |

![allowable vs height](../results/figs/T_allowable_vs_height.png)

How much the imperfections cost (lb): a perfectly straight, centred column, then with the bow, then with bow and eccentricity.

| column | height, ft (m) | slenderness KL/r | elastic buckling | straight and centred | with bow | with bow and eccentricity |
|---|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 8 (2.44) | 123 | 19,120 | 9,900 | 7,510 | 5,850 |
| 2 in Sch 40 pipe | 12 (3.66) | 183 | 8,620 | 4,550 | 3,650 | 3,140 |
| 2-1/2 in Sch 40 pipe | 8 (2.44) | 104 | 42,220 | 19,840 | 15,140 | 11,300 |
| 2-1/2 in Sch 40 pipe | 12 (3.66) | 152 | 19,640 | 10,470 | 8,110 | 6,690 |
| 3 in Sch 40 pipe | 8 (2.44) | 90 | 73,480 | 30,890 | 23,610 | 17,060 |
| 3 in Sch 40 pipe | 12 (3.66) | 125 | 37,860 | 20,060 | 15,020 | 11,780 |
| 3-1/2 in Sch 40 pipe | 8 (2.44) | 88 | 92,850 | 40,360 | 29,590 | 21,160 |
| 3-1/2 in Sch 40 pipe | 12 (3.66) | 111 | 57,730 | 29,090 | 21,690 | 16,490 |
| 4 in Sch 40 pipe | 8 (2.44) | 91 | 102,670 | 50,570 | 34,550 | 24,620 |
| 4 in Sch 40 pipe | 12 (3.66) | 103 | 79,420 | 39,110 | 28,610 | 21,320 |
| 4x4 SP No.2 post | 8 (2.44) | 96 | 18,400 | 6,170 | 3,980 | 3,010 |
| 4x4 SP No.2 post | 12 (3.66) | 143 | 8,290 | 2,920 | 2,000 | 1,700 |
| 4x6 SP No.2 post | 8 (2.44) | 97 | 28,490 | 9,650 | 6,040 | 4,510 |
| 4x6 SP No.2 post | 12 (3.66) | 143 | 12,980 | 4,580 | 3,070 | 2,580 |
| 6x6 SP No.2 post | 8 (2.44) | 68 | 78,500 | 14,070 | 11,040 | 7,950 |
| 6x6 SP No.2 post | 12 (3.66) | 93 | 41,770 | 11,000 | 7,890 | 5,990 |

Wet lumber (above 19 % moisture, which includes most freshly bought treated posts), lb:

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 4x4 SP No.2 post | 3,920 | 2,810 | 2,060 | 1,570 | 1,230 |
| 4x6 SP No.2 post | 5,770 | 4,210 | 3,130 | 2,390 | 1,880 |
| 6x6 SP No.2 post | 8,430 | 7,710 | 6,730 | 5,700 | 4,780 |

The post or pipe is not the only limit. A post end bearing on a pine beam is limited by side-grain crushing to about 7.7 kip (34.3 kN) for a 4x4 and 11.6 kip (51.6 kN) for a 4x6 on a 3.5 in (88.9 mm) wide member; use a steel plate or a hardwood cap to spread it. NDS does not allow a column more slender than length/depth = 50, which is 14 ft (4.27 m) 7 in (178 mm) for a 3.5 in (88.9 mm) post.

## 2. Sideways bow at mid-height, in

Offset of the middle of the column from a straight line between its ends, including the initial bow, with the load one-sixth of the depth off centre. Short-term stiffness.

Under 2 kip (8.90 kN):

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.18 | 0.27 | 0.38 | 0.52 | 0.72 |
| 2-1/2 in Sch 40 pipe | 0.17 | 0.23 | 0.3 | 0.39 | 0.48 |
| 3 in Sch 40 pipe | 0.16 | 0.22 | 0.28 | 0.34 | 0.42 |
| 3-1/2 in Sch 40 pipe | 0.16 | 0.21 | 0.27 | 0.33 | 0.39 |
| 4 in Sch 40 pipe | 0.16 | 0.21 | 0.27 | 0.32 | 0.38 |
| 4x4 SP No.2 post | 0.37 | 0.54 | 0.75 | 1.02 | 1.4 |
| 4x6 SP No.2 post | 0.34 | 0.48 | 0.65 | 0.84 | 1.08 |
| 6x6 SP No.2 post | 0.33 | 0.44 | 0.56 | 0.69 | 0.83 |

Under 4 kip (17.8 kN) (`no limit` means the load is at or above the elastic buckling load):

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.23 | 0.37 | 0.59 | 0.97 | 1.76 |
| 2-1/2 in Sch 40 pipe | 0.19 | 0.27 | 0.38 | 0.51 | 0.69 |
| 3 in Sch 40 pipe | 0.18 | 0.24 | 0.32 | 0.41 | 0.51 |
| 3-1/2 in Sch 40 pipe | 0.18 | 0.24 | 0.3 | 0.37 | 0.45 |
| 4 in Sch 40 pipe | 0.18 | 0.24 | 0.29 | 0.35 | 0.42 |
| 4x4 SP No.2 post | 0.45 | 0.71 | 1.12 | 1.84 | 3.43 |
| 4x6 SP No.2 post | 0.39 | 0.58 | 0.84 | 1.19 | 1.73 |
| 6x6 SP No.2 post | 0.36 | 0.48 | 0.62 | 0.78 | 0.97 |

At the allowable load:

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.35 | 0.49 | 0.62 | 0.74 | 0.85 |
| 2-1/2 in Sch 40 pipe | 0.34 | 0.48 | 0.62 | 0.75 | 0.86 |
| 3 in Sch 40 pipe | 0.31 | 0.42 | 0.6 | 0.75 | 0.87 |
| 3-1/2 in Sch 40 pipe | 0.3 | 0.39 | 0.5 | 0.67 | 0.87 |
| 4 in Sch 40 pipe | 0.31 | 0.38 | 0.46 | 0.57 | 0.72 |
| 4x4 SP No.2 post | 0.46 | 0.62 | 0.78 | 0.94 | 1.1 |
| 4x6 SP No.2 post | 0.45 | 0.61 | 0.77 | 0.93 | 1.09 |
| 6x6 SP No.2 post | 0.44 | 0.57 | 0.73 | 0.89 | 1.06 |

![sideways deflection](../results/figs/T_sideways_deflection.png)

Axial shortening of the column and screw under 4 kip (17.8 kN) (the lift you lose to squeeze, not counting crushing at the wood faces), in:

| column | 6 ft (1.83 m) | 8 ft (2.44 m) | 10 ft (3.05 m) | 12 ft (3.66 m) | 14 ft (4.27 m) |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.01 | 0.013 | 0.017 | 0.02 | 0.023 |
| 2-1/2 in Sch 40 pipe | 0.007 | 0.009 | 0.011 | 0.013 | 0.015 |
| 3 in Sch 40 pipe | 0.005 | 0.007 | 0.009 | 0.01 | 0.012 |
| 3-1/2 in Sch 40 pipe | 0.005 | 0.006 | 0.007 | 0.009 | 0.01 |
| 4 in Sch 40 pipe | 0.004 | 0.005 | 0.006 | 0.007 | 0.009 |
| 4x4 SP No.2 post | 0.016 | 0.022 | 0.028 | 0.033 | 0.039 |
| 4x6 SP No.2 post | 0.011 | 0.014 | 0.018 | 0.021 | 0.025 |
| 6x6 SP No.2 post | 0.008 | 0.011 | 0.014 | 0.016 | 0.019 |

## 3. Standing on its own: do not

Stack model and closed-form rocking estimate as in `methods.md`, 6 x 6 x 1/2 base plate, head against a 4x beam. Allowable = tip-over load / 2.5, capped by the braced value.

| column | height, ft (m) | tip-over lean at 1 kip (4.45 kN), deg | at 3 kip (13.3 kN), deg | allowable at 0.5 deg, lb (kN) | at 1 deg, lb (kN) | at 2 deg, lb (kN) |
|---|---|---|---|---|---|---|
| 3 in Sch 40 pipe | 6 (1.83) | 4 | 2.68 | 5,270 (23.4) | 3,400 (15.1) | 1,800 (8.01) |
| 3 in Sch 40 pipe | 8 (2.44) | 2.99 | 2.01 | 4,590 (20.4) | 2,690 (12.0) | 1,210 (5.38) |
| 3 in Sch 40 pipe | 10 (3.05) | 2.38 | 1.61 | 3,910 (17.4) | 2,180 (9.70) | 900 (4.00) |
| 3 in Sch 40 pipe | 12 (3.66) | 1.97 | 1.34 | 3,400 (15.1) | 1,800 (8.01) | 240 (1.07) |
| 4 in Sch 40 pipe | 6 (1.83) | 4.39 | 2.68 | 5,270 (23.4) | 3,400 (15.1) | 1,800 (8.01) |
| 4 in Sch 40 pipe | 8 (2.44) | 3.29 | 2.01 | 4,590 (20.4) | 2,690 (12.0) | 1,210 (5.38) |
| 4 in Sch 40 pipe | 10 (3.05) | 2.62 | 1.61 | 3,910 (17.4) | 2,180 (9.70) | 900 (4.00) |
| 4 in Sch 40 pipe | 12 (3.66) | 2.17 | 1.34 | 3,400 (15.1) | 1,800 (8.01) | 680 (3.02) |
| 4x4 SP No.2 post | 6 (1.83) | 3.3 | 2.51 | 3,280 (14.6) | 2,660 (11.8) | 1,570 (6.98) |
| 4x4 SP No.2 post | 8 (2.44) | 2.46 | 1.75 | 2,200 (9.79) | 1,980 (8.81) | 1,020 (4.54) |
| 4x4 SP No.2 post | 10 (3.05) | 1.95 | 1.2 | 1,750 (7.78) | 1,410 (6.27) | 220 (0.979) |
| 4x4 SP No.2 post | 12 (3.66) | 1.6 | 0.75 | 1,340 (5.96) | 1,010 (4.49) | 0 (0) |
| 4x6 SP No.2 post | 6 (1.83) | 3.34 | 2.67 | 4,330 (19.3) | 3,630 (16.1) | 1,800 (8.01) |
| 4x6 SP No.2 post | 8 (2.44) | 2.49 | 1.9 | 2,820 (12.5) | 2,440 (10.9) | 1,110 (4.94) |
| 4x6 SP No.2 post | 10 (3.05) | 1.97 | 1.38 | 2,160 (9.61) | 1,710 (7.61) | 280 (1.25) |
| 4x6 SP No.2 post | 12 (3.66) | 1.62 | 0.97 | 1,700 (7.56) | 1,180 (5.25) | 0 (0) |
| 6x6 SP No.2 post | 6 (1.83) | 3.34 | 2.68 | 5,000 (22.2) | 3,680 (16.4) | 1,820 (8.10) |
| 6x6 SP No.2 post | 8 (2.44) | 2.49 | 1.92 | 4,020 (17.9) | 2,620 (11.7) | 1,130 (5.03) |
| 6x6 SP No.2 post | 10 (3.05) | 1.97 | 1.44 | 3,050 (13.6) | 1,830 (8.14) | 280 (1.25) |
| 6x6 SP No.2 post | 12 (3.66) | 1.63 | 1.07 | 2,320 (10.3) | 1,310 (5.83) | 0 (0) |

![free-standing](../results/figs/T_freestanding_tip.png)

Half a degree is 1 in (25.4 mm) of lean in 10 ft (3.05 m), which is about what a careful set-up with a level achieves. At 2 degrees nothing 10 ft (3.05 m) or taller keeps more than about 1 kip (4.45 kN).

## 3a. Under a beam whose underside slopes

The head of a tall build is square to its post, so under a sloping beam the load moves toward the high edge of the head. Beam-column allowable with both ends held, wet lumber, the beam taken as a bed of springs under the head (across-grain modulus over a 5.5 in (140 mm) beam, no tension) and the post or pipe free to turn its head toward the slope as it bends (`tall.head_ecc`):

| build | height, ft (m) | head face, in (mm) | allowable on this page (eccentricity depth/6), lb (kN) | level beam, lb (kN) | 0.25 deg, lb (kN) | 0.5 deg, lb (kN) | 1 deg, lb (kN) | 2 deg, lb (kN) | slope the page's allowable covers, deg |
|---|---|---|---|---|---|---|---|---|---|
| TC | 8 (2.44) | 3.5 (88.9) | 2,750 (12.2) | 3,550 (15.8) | 3,150 (14.0) | 2,800 (12.5) | 2,350 (10.5) | 2,200 (9.79) | 0.5 |
| TS | 8 (2.44) | 4 (102) | 7,100 (31.6) | 9,200 (40.9) | 8,400 (37.4) | 7,700 (34.3) | 6,300 (28.0) | 5,000 (22.2) | 0.7 |

- The allowables in section 1 assume the load one-sixth of the depth off centre. That covers a slope of about 0.5 deg (0.10 in (2.5 mm) per ft); measure the beam's underside with a digital level over 2 ft (0.610 m) before setting a tall build.
- Steeper than that, use the table's figure, or cut a wedge-shaped packer (hardwood or treated pine, grain along the beam) so the head sits flat.
- Other limits (the screw, the base, bearing) cap these figures as they do in section 1. Calculated with a beam model; no solid model of a tall build under a slope has been run.

## 4. Bracing and set-up

- **Brace force.** A brace that holds a leaning column plumb must resist the load times the tangent of the lean, plus a stability allowance. With 1 degree of lean and the customary 2 % allowance (a long-standing rule of thumb that covers the brace's strength, not its stiffness [BRACE-2PCT]), design each brace and its fasteners for about 4 % of the load: 160 lb (712 N) for a 4 kip (17.8 kN) lift. Braces go in two directions at the top, or the top is fastened to framing that cannot move.
- **Mid-height brace.** Bracing a 4x4 or the weak direction of a 4x6 at mid-height halves the buckling length. A 12 ft (3.66 m) 4x6 braced at 6 ft (1.83 m) in its weak direction is then governed by the 6 ft (1.83 m) value (6,160 lb (27.4 kN)) or by its strong direction, whichever is less.
- **Screw at the bottom, short.** Keep 5 in (127 mm) or less of screw exposed and put the jack where it can be reached and watched. The screw is the softest part of the column: on a 6 ft (1.83 m) 4 in (102 mm) pipe it lengthens the buckling length by 85%, on a 12 ft (3.66 m) one by 9%.
- **Pipe joints.** One-piece pipe, or flanged joints with plates welded square. A threaded coupling adds a kink that acts as extra bow; the tables assume length/500, which is 0.24 in (6.1 mm) at 10 ft (3.05 m). Check a jointed pipe with a string line before loading it.
- **Lift in small steps** and re-check plumb and bow at each one. Follow the lift with cribbing or temporary studs so the jack never carries the load alone for long.
- **Illustrative demand.** One roof truss end on a 24 ft (7.32 m) span at 2 ft (0.610 m) spacing and 35 psf (1.68 kPa) is about 0.85 kip (3.78 kN); a post under a header picking up 8 ft (2.44 m) of that wall carries about 3.4 kip (15.1 kN). Measure the real spans.

## 5. Checks

| check | opensees | formula | ratio |
|---|---|---|---|
| 3 in (76.2 mm) pipe, 10 ft (3.05 m): mid-height offset at 0.5 Pe, in | 0.477 | 0.48 | 0.993 |
| 4x6 post, 10 ft (3.05 m): mid-height offset at 0.5 Pe, in | 0.994 | 1 | 0.994 |
| 3 in (76.2 mm) pipe, 6 ft (1.83 m): peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 64,671 | 60,003 | 1.08 |
| 3 in (76.2 mm) pipe, 10 ft (3.05 m): peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 44,481 | 42,477 | 1.05 |
| 3 in (76.2 mm) pipe, 14 ft (4.27 m): peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 25,738 | 25,286 | 1.02 |

The elastic beam-column formula used for the bow matches OpenSeesPy. The fibre-model peak loads sit above the AISC nominal strength, as expected: the AISC curve also allows for residual stress, which the model leaves out.

Solid model (CalculiX, 69,365 nodes): 3 in (76.2 mm) pipe jack, 6 ft (1.83 m), fixed base, free head: elastic buckling, lb 39,411 against 39,640 from the beam eigen-solver (ratio 0.994).

## 6. What is assumed or not done

- Initial bow (length/500 and length/240) and end eccentricity (depth/6) are assumptions, not measurements. Sight down the actual post.
- The bending values for 4x6 (1,000 psi (6.89 MPa)) and 6x6 (850 psi (5.86 MPa)) are confirmed [SPIB-DV]. The creep factor is 2.0 for wet lumber and 1.5 for seasoned lumber [NDS-CREEP]; the plot uses 2.0. The 2 % brace allowance is a rule of thumb [BRACE-2PCT]. The eccentric-load interaction is that of NDS 15.4; the section is confirmed to exist, its equation was not re-read (`*`).
- Knots, splits and grade below No.2 are not covered. Spliced posts are not covered.
- CAD for three representative assemblies is in `cad/step/T-*.step`.
