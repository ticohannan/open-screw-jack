# Tall jack extensions: pipe and timber posts, 6 to 14 ft

Written by `analysis/08_tall_lifts.py`; every number is read from `results/tables/tall_*.csv`. Calculated, not tested.

Scope: a 1-1/4 in-5 Acme screw jack (the M1 head, 5 in of screw exposed) on the end of a Schedule 40 pipe or a Southern Pine No.2 post, used to lift or hold a roof truss, a ceiling beam or an upper-floor beam from the floor below. Short crawl-space jacks are covered in `findings.md`.

## The short version

- **A tall jack must be held sideways at the top and the bottom.** Standing on its own, a 10 ft 4x6 post on a 6 in plate tips at 1.6 degrees under 3 kip and a 10 ft 3 in pipe at 1.8 degrees (1 degree is 2.1 in of lean in 10 ft). Lag or nail the head to the member being lifted, fix the base, and brace anything over about 6 ft in two directions.
- **With both ends held, buckling sets the load, and timber runs out fast.** At 10 ft: 4x4 2.2 kip, 4x6 3.4 kip, 6x6 7.0 kip, 2 in pipe 4.2 kip, 3 in pipe 14.4 kip, 4 in pipe 16.6 kip.
- **A 4x6 is no better than a 4x4 in its weak direction** unless it is braced that way: both buckle about the 3.5 in dimension. The 4x6 only carries more in proportion to its area (2,580 against 1,700 lb at 12 ft).
- **Watch the bow.** At its allowable load a 10 ft 4x6 already bows 0.77 in at mid-height and a 12 ft one 0.93 in; the bow grows without limit as the load approaches the elastic buckling load (12,980 lb at 12 ft, short-term). A bow that keeps growing as you lift is the warning: stop and add a brace or a second post.
- **Timber creeps.** Left under load, a post's bow keeps growing; treat a tall timber shore as a short-term lift and replace it with framing or a steel column.

## 1. Both ends held sideways: allowable load, lb

Assumptions: pin ends; an initial bow of length/500 for pipe (allowing for one joint) and length/240 for lumber; the load one-sixth of the depth off centre at the ends (a head plate bearing on one edge); the soft screw at one end included in the buckling length; AISC 360 H1 for pipe (A53-B, 35 ksi), NDS 15.4 for posts, normal load duration, dry. Capped at 16,566 lb, the allowable of the 1-1/4 in screw itself.

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 7,910 | 5,850 | 4,220 | 3,140 | 2,430 |
| 2-1/2 in Sch 40 pipe | 13,960 | 11,300 | 8,770 | 6,690 | 5,230 |
| 3 in Sch 40 pipe | 16,570 | 16,570 | 14,410 | 11,780 | 9,460 |
| 3-1/2 in Sch 40 pipe | 16,570 | 16,570 | 16,570 | 16,490 | 13,840 |
| 4 in Sch 40 pipe | 16,570 | 16,570 | 16,570 | 16,570 | 16,570 |
| 4x4 SP No.2 post | 4,190 | 3,010 | 2,220 | 1,700 | 1,330 |
| 4x6 SP No.2 post | 6,160 | 4,510 | 3,360 | 2,580 | 2,040 |
| 6x6 SP No.2 post | 8,640 | 7,950 | 7,000 | 5,990 | 5,060 |

![allowable vs height](../results/figs/T_allowable_vs_height.png)

How much the imperfections cost (lb): a perfectly straight, centred column, then with the bow, then with bow and eccentricity.

| column | height, ft | slenderness KL/r | elastic buckling | straight and centred | with bow | with bow and eccentricity |
|---|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 8 | 123 | 19,120 | 9,900 | 7,510 | 5,850 |
| 2 in Sch 40 pipe | 12 | 183 | 8,620 | 4,550 | 3,650 | 3,140 |
| 2-1/2 in Sch 40 pipe | 8 | 104 | 42,220 | 19,840 | 15,140 | 11,300 |
| 2-1/2 in Sch 40 pipe | 12 | 152 | 19,640 | 10,470 | 8,110 | 6,690 |
| 3 in Sch 40 pipe | 8 | 90 | 73,480 | 30,890 | 23,610 | 17,060 |
| 3 in Sch 40 pipe | 12 | 125 | 37,860 | 20,060 | 15,020 | 11,780 |
| 3-1/2 in Sch 40 pipe | 8 | 88 | 92,850 | 40,360 | 29,590 | 21,160 |
| 3-1/2 in Sch 40 pipe | 12 | 111 | 57,730 | 29,090 | 21,690 | 16,490 |
| 4 in Sch 40 pipe | 8 | 91 | 102,670 | 50,570 | 34,550 | 24,620 |
| 4 in Sch 40 pipe | 12 | 103 | 79,420 | 39,110 | 28,610 | 21,320 |
| 4x4 SP No.2 post | 8 | 96 | 18,400 | 6,170 | 3,980 | 3,010 |
| 4x4 SP No.2 post | 12 | 143 | 8,290 | 2,920 | 2,000 | 1,700 |
| 4x6 SP No.2 post | 8 | 97 | 28,490 | 9,650 | 6,040 | 4,510 |
| 4x6 SP No.2 post | 12 | 143 | 12,980 | 4,580 | 3,070 | 2,580 |
| 6x6 SP No.2 post | 8 | 68 | 78,500 | 14,070 | 11,040 | 7,950 |
| 6x6 SP No.2 post | 12 | 93 | 41,770 | 11,000 | 7,890 | 5,990 |

Wet lumber (above 19 % moisture, which includes most freshly bought treated posts), lb:

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
|---|---|---|---|---|---|
| 4x4 SP No.2 post | 3,920 | 2,810 | 2,060 | 1,570 | 1,230 |
| 4x6 SP No.2 post | 5,770 | 4,210 | 3,130 | 2,390 | 1,880 |
| 6x6 SP No.2 post | 8,430 | 7,710 | 6,730 | 5,700 | 4,780 |

The post or pipe is not the only limit. A post end bearing on a pine beam is limited by side-grain crushing to about 7.7 kip for a 4x4 and 11.6 kip for a 4x6 on a 3.5 in wide member; use a steel plate or a hardwood cap to spread it. NDS does not allow a column more slender than length/depth = 50, which is 14 ft 7 in for a 3.5 in post.

## 2. Sideways bow at mid-height, in

Offset of the middle of the column from a straight line between its ends, including the initial bow, with the load one-sixth of the depth off centre. Short-term stiffness.

Under 2 kip:

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.18 | 0.27 | 0.38 | 0.52 | 0.72 |
| 2-1/2 in Sch 40 pipe | 0.17 | 0.23 | 0.3 | 0.39 | 0.48 |
| 3 in Sch 40 pipe | 0.16 | 0.22 | 0.28 | 0.34 | 0.42 |
| 3-1/2 in Sch 40 pipe | 0.16 | 0.21 | 0.27 | 0.33 | 0.39 |
| 4 in Sch 40 pipe | 0.16 | 0.21 | 0.27 | 0.32 | 0.38 |
| 4x4 SP No.2 post | 0.37 | 0.54 | 0.75 | 1.02 | 1.4 |
| 4x6 SP No.2 post | 0.34 | 0.48 | 0.65 | 0.84 | 1.08 |
| 6x6 SP No.2 post | 0.33 | 0.44 | 0.56 | 0.69 | 0.83 |

Under 4 kip (`no limit` means the load is at or above the elastic buckling load):

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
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

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
|---|---|---|---|---|---|
| 2 in Sch 40 pipe | 0.35 | 0.49 | 0.62 | 0.74 | 0.85 |
| 2-1/2 in Sch 40 pipe | 0.34 | 0.48 | 0.62 | 0.75 | 0.86 |
| 3 in Sch 40 pipe | 0.33 | 0.46 | 0.6 | 0.75 | 0.87 |
| 3-1/2 in Sch 40 pipe | 0.33 | 0.41 | 0.54 | 0.73 | 0.87 |
| 4 in Sch 40 pipe | 0.34 | 0.41 | 0.49 | 0.61 | 0.78 |
| 4x4 SP No.2 post | 0.46 | 0.62 | 0.78 | 0.94 | 1.1 |
| 4x6 SP No.2 post | 0.45 | 0.61 | 0.77 | 0.93 | 1.09 |
| 6x6 SP No.2 post | 0.44 | 0.57 | 0.73 | 0.89 | 1.06 |

![sideways deflection](../results/figs/T_sideways_deflection.png)

Axial shortening of the column and screw under 4 kip (the lift you lose to squeeze, not counting crushing at the wood faces), in:

| column | 6 ft | 8 ft | 10 ft | 12 ft | 14 ft |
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

| column | height, ft | tip-over lean at 1 kip, deg | at 3 kip, deg | allowable at 0.5 deg, lb | at 1 deg, lb | at 2 deg, lb |
|---|---|---|---|---|---|---|
| 3 in Sch 40 pipe | 6 | 4.01 | 2.96 | 5,720 | 3,980 | 2,070 |
| 3 in Sch 40 pipe | 8 | 2.99 | 2.22 | 5,160 | 3,130 | 1,420 |
| 3 in Sch 40 pipe | 10 | 2.38 | 1.78 | 4,580 | 2,580 | 1,030 |
| 3 in Sch 40 pipe | 12 | 1.97 | 1.48 | 3,980 | 2,070 | 250 |
| 4 in Sch 40 pipe | 6 | 4.39 | 2.96 | 5,720 | 3,980 | 2,070 |
| 4 in Sch 40 pipe | 8 | 3.29 | 2.22 | 5,160 | 3,130 | 1,420 |
| 4 in Sch 40 pipe | 10 | 2.62 | 1.78 | 4,580 | 2,580 | 1,050 |
| 4 in Sch 40 pipe | 12 | 2.17 | 1.48 | 3,980 | 2,070 | 780 |
| 4x4 SP No.2 post | 6 | 3.3 | 2.77 | 3,410 | 2,830 | 1,750 |
| 4x4 SP No.2 post | 8 | 2.46 | 1.94 | 2,690 | 2,120 | 1,140 |
| 4x4 SP No.2 post | 10 | 1.95 | 1.35 | 1,790 | 1,550 | 220 |
| 4x4 SP No.2 post | 12 | 1.61 | 0.89 | 1,370 | 1,110 | 0 |
| 4x6 SP No.2 post | 6 | 3.34 | 2.93 | 4,880 | 3,850 | 2,000 |
| 4x6 SP No.2 post | 8 | 2.49 | 2.09 | 3,490 | 2,750 | 1,290 |
| 4x6 SP No.2 post | 10 | 1.97 | 1.55 | 2,590 | 1,920 | 280 |
| 4x6 SP No.2 post | 12 | 1.63 | 1.11 | 1,750 | 1,340 | 0 |
| 6x6 SP No.2 post | 6 | 3.34 | 2.94 | 5,140 | 3,890 | 2,020 |
| 6x6 SP No.2 post | 8 | 2.49 | 2.12 | 4,110 | 2,870 | 1,320 |
| 6x6 SP No.2 post | 10 | 1.98 | 1.61 | 3,270 | 2,040 | 290 |
| 6x6 SP No.2 post | 12 | 1.63 | 1.23 | 2,480 | 1,500 | 0 |

![free-standing](../results/figs/T_freestanding_tip.png)

Half a degree is 1 in of lean in 10 ft, which is about what a careful set-up with a level achieves. At 2 degrees nothing 10 ft or taller keeps more than about 1 kip.

## 4. Bracing and set-up

- **Brace force.** A brace that holds a leaning column plumb must resist the load times the tangent of the lean, plus a stability allowance. With 1 degree of lean and the customary 2 % allowance (recalled rule of thumb, not re-read), design each brace and its fasteners for about 4 % of the load: 160 lb for a 4 kip lift. Braces go in two directions at the top, or the top is fastened to framing that cannot move.
- **Mid-height brace.** Bracing a 4x4 or the weak direction of a 4x6 at mid-height halves the buckling length. A 12 ft 4x6 braced at 6 ft in its weak direction is then governed by the 6 ft value (6,160 lb) or by its strong direction, whichever is less.
- **Screw at the bottom, short.** Keep 5 in or less of screw exposed and put the jack where it can be reached and watched. The screw is the softest part of the column: on a 6 ft 4 in pipe it lengthens the buckling length by 85%, on a 12 ft one by 9%.
- **Pipe joints.** One-piece pipe, or flanged joints with plates welded square. A threaded coupling adds a kink that acts as extra bow; the tables assume length/500, which is 0.24 in at 10 ft. Check a jointed pipe with a string line before loading it.
- **Lift in small steps** and re-check plumb and bow at each one. Follow the lift with cribbing or temporary studs so the jack never carries the load alone for long.
- **Illustrative demand.** One roof truss end on a 24 ft span at 2 ft spacing and 35 psf is about 0.85 kip; a post under a header picking up 8 ft of that wall carries about 3.4 kip. Measure the real spans.

## 5. Checks

| check | opensees | formula | ratio |
|---|---|---|---|
| 3 in pipe, 10 ft: mid-height offset at 0.5 Pe, in | 0.477 | 0.48 | 0.993 |
| 4x6 post, 10 ft: mid-height offset at 0.5 Pe, in | 0.994 | 1 | 0.994 |
| 3 in pipe, 6 ft: peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 64,671 | 60,003 | 1.08 |
| 3 in pipe, 10 ft: peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 44,481 | 42,477 | 1.05 |
| 3 in pipe, 14 ft: peak load with an L/1000 bow, lb (fibre model vs AISC nominal) | 25,738 | 25,286 | 1.02 |

The elastic beam-column formula used for the bow matches OpenSeesPy. The fibre-model peak loads sit above the AISC nominal strength, as expected: the AISC curve also allows for residual stress, which the model leaves out.

Solid model (CalculiX, 69,365 nodes): 3 in pipe jack, 6 ft, fixed base, free head: elastic buckling, lb 39,411 against 39,640 from the beam eigen-solver (ratio 0.994).

## 6. What is assumed or not done

- Initial bow (length/500 and length/240) and end eccentricity (depth/6) are assumptions, not measurements. Sight down the actual post.
- NDS 15.4 interaction, the 2 % brace rule, the creep factor of 1.5 and the bending values for 4x6 (1,000 psi) and 6x6 (850 psi) are recalled, not re-read this session.
- Knots, splits and grade below No.2 are not covered. Spliced posts are not covered.
- CAD for three representative assemblies is in `cad/step/T-*.step`.
