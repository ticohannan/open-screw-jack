# Load that arrives suddenly

A jack under a lifted house already carries its share. If more load comes onto it quickly, the jack sees more than the added load for a moment, because the house above it is moving when the load arrives. This page works out how much more, three ways the load can arrive, and what each recommended build has in hand. Ratings are first yield, as everywhere else.

![three ways a load arrives suddenly](../results/figs/STEP_cases.png)

## Short answers

- **Lowering or raising a neighboring jack by hand is not a sudden load.** A loaded jack's natural period is 19 ms on a stiff footing and up to 115 ms on soft ground. Load that takes longer than 3.2 periods to arrive, 0.4 s at the most, adds less than 10 % over its own weight.
- **A neighboring support lost in an instant** puts 1.7 to 3.4 times its holding load on the jack next to it for a moment (1.9 to 2.4 times the load it ends up gaining), at 2 % damping. The largest peak found is 9,950 lb (44.3 kN), when the support next to the end goes, on the eave wall line (4x6) with piers at 8 ft (2.44 m).
- Against that peak: S1 has 1.54 times it, X2 has 1.45 times it and would stay below first yield; C1 has 0.88, C1A has 0.92, X1 has 0.71 and would not. What is passed first: C1, bearing on wood (side grain); C1A, bearing on wood (side grain); X1, first yield around the nut (uniform pad pressure). The doubled pier load the builds are sized for (6,080 lb (27.0 kN)) covers a neighbor lost slowly, not one lost in an instant.
- **Never let a beam drop onto a jack.** On a stiff footing a fall of 0.05 in (1.3 mm) or less at the holding load is enough to reach the braced rating of every build; on soft ground 0.04 in (1 mm) for the build with the least in hand and 0.81 in (20.6 mm) for the one with the most. Bring every jack up snug before anything beside it is let down, and keep cribbing within a shim of the beam.

## What each build has in hand

| build | holds | braced rating | load that may arrive at once, braced | free-standing at 2 deg | load that may arrive at once, free-standing | peak after a lost neighbor | braced rating / peak | free-standing / peak | fall that reaches the braced rating, stiff footing / soft ground |
|---|---|---|---|---|---|---|---|---|---|
| [C1](portfolio/C1.md) | 3,040 lb (13.5 kN) | 8,800 lb (39.1 kN) | 2,880 lb (12.8 kN) | 3,600 lb (16.0 kN) | 280 lb (1.25 kN) | 9,950 lb (44.3 kN) | 0.88 | 0.36 | 0.010 in (0.3 mm) / 0.17 in (4.3 mm) |
| [C1A](portfolio/C1A.md) | 3,040 lb (13.5 kN) | 9,200 lb (40.9 kN) | 3,080 lb (13.7 kN) | 4,830 lb (21.5 kN) | 900 lb (4.00 kN) | 9,950 lb (44.3 kN) | 0.92 | 0.49 | 0.012 in (0.3 mm) / 0.20 in (5.1 mm) |
| [S1](portfolio/S1.md) | 3,040 lb (13.5 kN) | 15,330 lb (68.2 kN) | 6,140 lb (27.3 kN) | 8,250 lb (36.7 kN) | 2,600 lb (11.6 kN) | 9,950 lb (44.3 kN) | 1.54 | 0.83 | 0.050 in (1.3 mm) / 0.81 in (20.6 mm) |
| [X1](portfolio/X1.md) | 3,040 lb (13.5 kN) | 7,110 lb (31.6 kN) | 2,040 lb (9.07 kN) | 4,830 lb (21.5 kN) | 900 lb (4.00 kN) | 9,950 lb (44.3 kN) | 0.71 | 0.49 | 0.003 in (0.1 mm) / 0.04 in (1 mm) |
| [X2](portfolio/X2.md) | 3,040 lb (13.5 kN) | 14,410 lb (64.1 kN) | 5,680 lb (25.3 kN) | 9,090 lb (40.4 kN) | 3,020 lb (13.4 kN) | 9,950 lb (44.3 kN) | 1.45 | 0.91 | 0.036 in (0.9 mm) / 0.57 in (14.5 mm) |
| [J1](portfolio/J1.md) | 1,300 lb (5.78 kN) | 5,080 lb (22.6 kN) | 1,890 lb (8.41 kN) | 1,640 lb (7.30 kN) | 170 lb (756 N) | none | none | none | 0.015 in (0.4 mm) / 0.24 in (6.1 mm) |
| [J1-C](portfolio/J1-C.md) | 1,300 lb (5.78 kN) | 5,080 lb (22.6 kN) | 1,890 lb (8.41 kN) | 2,650 lb (11.8 kN) | 680 lb (3.02 kN) | none | none | none | 0.013 in (0.3 mm) / 0.21 in (5.3 mm) |

How each column was obtained:

- *Load that may arrive at once*: (rating - holding load) / 2. Hand formula: a load put in an instant on one mass on a spring peaks at twice its weight. The time history of one mass gives the same 2.000 with no damping and 1.85 at 5 % damping. This is the figure for a load of known size from any source.
- *Peak after a lost neighbor*: the largest load on a neighboring jack in the beam time histories below, at 2 % damping, over both beam lines, both pier spacings, three positions of the lost support, three beam stiffnesses and three support stiffnesses. Model level: a beam of line elements on one-way springs. It is the same figure for every pier build because the jack's own stiffness hardly changes it. The joist jacks show **none**: a joist's neighbors share load through the floor boards, which this beam model does not describe.
- *Fall that reaches the braced rating*: hand formula for a weight dropped on a spring, the weight being the holding load, with the jack's stiffness from the table below (stiff footing) and 0.0625 of it (soft ground). The time history of a mass falling onto a one-way spring agrees within 0.01 %.

The free-standing columns use the allowable at 2 deg of lean. A jack that is not braced has less in hand for the same event; that is one more reason to brace.

## The jack as a spring

Hand formulas, parts in series between the beam and the top of the ground: the bare screw between nut and head on its root area, the body pipe, the beam's side grain under the head plate (across-grain modulus over the beam's depth, times the ratio a solid beam model gives in [case f19](tall_lifts.md)), and the wood pad under the base plate. The ground itself is not in the table; it is covered by running every case again with the support at 0.25 and 0.0625 of this stiffness.

| build | screw | body | beam's side grain | pad | all in series | settles under its holding load | natural period, holding load |
|---|---|---|---|---|---|---|---|
| C1 | 5,442 kip/in | 2,427 kip/in | 742 kip/in | 1,426 kip/in | 378 kip/in | 0.0080 in (0.2 mm) | 28.7 ms |
| C1A | 7,577 kip/in | 2,427 kip/in | 742 kip/in | 1,426 kip/in | 386 kip/in | 0.0079 in (0.2 mm) | 28.4 ms |
| S1 | 10,860 kip/in | 2,427 kip/in | 742 kip/in | 3,209 kip/in | 462 kip/in | 0.0066 in (0.2 mm) | 25.9 ms |
| X1 | 3,732 kip/in | none | 742 kip/in | 1,426 kip/in | 432 kip/in | 0.0070 in (0.2 mm) | 26.8 ms |
| X2 | 6,516 kip/in | none | 742 kip/in | 3,209 kip/in | 552 kip/in | 0.0055 in (0.1 mm) | 23.7 ms |
| J1 | 2,988 kip/in | 1,512 kip/in | 742 kip/in | 1,426 kip/in | 328 kip/in | 0.0040 in (0.1 mm) | 20.1 ms |
| J1-C | 5,442 kip/in | 2,427 kip/in | 742 kip/in | 1,426 kip/in | 378 kip/in | 0.0034 in (0.1 mm) | 18.7 ms |

The wood is the soft part in every build. The steel differs between builds by a factor of three and the total by less than two.

## Load that comes on over a rise time

One mass (the holding load plus the added load) on the jack's spring; the added load rises evenly over the rise time and stays. Closed form: 1 + |sin(pi tr / T)| / (pi tr / T), tr the rise time and T the natural period. Time history: Newmark's average-acceleration method, 200 steps a period. The two agree to 0.01 % over every row.

![factor against rise time, and a time history of a lost support](../results/figs/STEP_history.png)

| support stiffness | natural period | rise time | peak added force / added load, no damping | 2 % damping | 5 % damping |
|---|---|---|---|---|---|
| the jack alone | 40 ms | 0 s | 2.00 | 1.94 | 1.85 |
| the jack alone | 40 ms | 0.005 s | 1.97 | 1.92 | 1.83 |
| the jack alone | 40 ms | 0.02 s | 1.64 | 1.60 | 1.55 |
| the jack alone | 40 ms | 0.1 s | 1.13 | 1.11 | 1.09 |
| the jack alone | 40 ms | 1 s | 1.00 | 1.01 | 1.01 |
| 0.25 of the jack | 80 ms | 0 s | 2.00 | 1.94 | 1.85 |
| 0.25 of the jack | 80 ms | 0.005 s | 1.99 | 1.93 | 1.85 |
| 0.25 of the jack | 80 ms | 0.02 s | 1.90 | 1.85 | 1.77 |
| 0.25 of the jack | 80 ms | 0.1 s | 1.18 | 1.16 | 1.14 |
| 0.25 of the jack | 80 ms | 1 s | 1.03 | 1.01 | 1.01 |
| 0.0625 of the jack | 161 ms | 0 s | 2.00 | 1.94 | 1.85 |
| 0.0625 of the jack | 161 ms | 0.005 s | 2.00 | 1.94 | 1.85 |
| 0.0625 of the jack | 161 ms | 0.02 s | 1.97 | 1.92 | 1.83 |
| 0.0625 of the jack | 161 ms | 0.1 s | 1.47 | 1.44 | 1.41 |
| 0.0625 of the jack | 161 ms | 1 s | 1.03 | 1.03 | 1.02 |

A load that arrives in a few periods or more is a static load. Turning a screw, pumping a bottle jack or easing a neighbor down takes seconds.

## A neighboring support lost in an instant

A beam of five equal spans stands on jacks and carries the lift load of its line. At t = 0 one support is gone: a jack kicked out, a pad that punches through, a crib that rolls. The beam is line elements with their own mass; the supports are springs that push and cannot pull, so a beam that rebounds lifts off and comes back down. Before the loss the model's reactions match the textbook figures for five spans (0.395, 1.132, 0.974 of the load on one span, at the end, next to it and inside). The governing case run again at half the time step gives 1.000 of the same peak.

Three things are varied because they are not known: the beam's stiffness (the bare beam, and 10 and 100 times it for a wall standing on the beam and bending with it), the support stiffness (as above) and damping (none; 2 % and 5 % of critical, a low and an ordinary figure for a timber floor*).

| line | spacing | support lost | beam stiffness | load on the neighbor before | at rest after | peak, no damping | peak, 2 % | peak, 5 % | peak / at-rest gain, 2 % | sag under the lost support at rest | bare beam's bending stress at rest / allowable |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eave wall, 4x6 | 6 ft (1.83 m) | end | x 1 | 2,580 lb (11.5 kN) | 4,620 lb (20.6 kN) | 13,720 lb (61.0 kN) | 6,920 lb (30.8 kN) | 6,730 lb (29.9 kN) | 2.13 | 3.10 in (78.7 mm) | 4.6 |
| eave wall, 4x6 | 6 ft (1.83 m) | end | x 10 | 2,550 lb (11.3 kN) | 4,580 lb (20.4 kN) | 8,320 lb (37.0 kN) | 7,320 lb (32.6 kN) | 6,890 lb (30.6 kN) | 2.35 | 0.33 in (8.4 mm) | 0.5 |
| eave wall, 4x6 | 6 ft (1.83 m) | end | x 100 | 2,360 lb (10.5 kN) | 4,340 lb (19.3 kN) | 6,990 lb (31.1 kN) | 6,600 lb (29.4 kN) | 6,380 lb (28.4 kN) | 2.14 | 0.05 in (1.3 mm) | 0.0 |
| eave wall, 4x6 | 6 ft (1.83 m) | next to the end | x 1 | 2,220 lb (9.88 kN) | 4,690 lb (20.9 kN) | 9,680 lb (43.1 kN) | 7,450 lb (33.1 kN) | 6,970 lb (31.0 kN) | 2.12 | 1.45 in (36.8 mm) | 3.5 |
| eave wall, 4x6 | 6 ft (1.83 m) | next to the end | x 10 | 2,240 lb (9.96 kN) | 4,610 lb (20.5 kN) | 8,100 lb (36.0 kN) | 7,440 lb (33.1 kN) | 6,970 lb (31.0 kN) | 2.20 | 0.16 in (4.1 mm) | 0.3 |
| eave wall, 4x6 | 6 ft (1.83 m) | next to the end | x 100 | 2,340 lb (10.4 kN) | 4,150 lb (18.5 kN) | 6,530 lb (29.0 kN) | 6,310 lb (28.1 kN) | 6,100 lb (27.1 kN) | 2.19 | 0.02 in (0.5 mm) | 0.0 |
| eave wall, 4x6 | 6 ft (1.83 m) | inner | x 1 | 2,580 lb (11.5 kN) | 4,080 lb (18.1 kN) | 7,490 lb (33.3 kN) | 6,170 lb (27.4 kN) | 5,730 lb (25.5 kN) | 2.38 | 0.88 in (22.4 mm) | 2.6 |
| eave wall, 4x6 | 6 ft (1.83 m) | inner | x 10 | 2,550 lb (11.3 kN) | 4,060 lb (18.1 kN) | 6,570 lb (29.2 kN) | 5,920 lb (26.3 kN) | 5,640 lb (25.1 kN) | 2.22 | 0.10 in (2.5 mm) | 0.3 |
| eave wall, 4x6 | 6 ft (1.83 m) | inner | x 100 | 2,360 lb (10.5 kN) | 3,900 lb (17.3 kN) | 6,080 lb (27.0 kN) | 5,890 lb (26.2 kN) | 5,680 lb (25.3 kN) | 2.29 | 0.02 in (0.5 mm) | 0.0 |
| eave wall, 4x6 | 8 ft (2.44 m) | end | x 1 | 3,440 lb (15.3 kN) | 6,160 lb (27.4 kN) | 20,570 lb (91.5 kN) | 9,250 lb (41.1 kN) | 9,000 lb (40.0 kN) | 2.14 | 9.76 in (248 mm) | 8.2 |
| eave wall, 4x6 | 8 ft (2.44 m) | end | x 10 | 3,420 lb (15.2 kN) | 6,140 lb (27.3 kN) | 14,780 lb (65.7 kN) | 9,040 lb (40.2 kN) | 8,870 lb (39.5 kN) | 2.07 | 1.01 in (25.7 mm) | 0.8 |
| eave wall, 4x6 | 8 ft (2.44 m) | end | x 100 | 3,280 lb (14.6 kN) | 5,960 lb (26.5 kN) | 9,800 lb (43.6 kN) | 9,400 lb (41.8 kN) | 8,950 lb (39.8 kN) | 2.28 | 0.13 in (3.3 mm) | 0.1 |
| eave wall, 4x6 | 8 ft (2.44 m) | next to the end | x 1 | 2,960 lb (13.2 kN) | 6,260 lb (27.8 kN) | 13,610 lb (60.5 kN) | 9,950 lb (44.3 kN) | 9,330 lb (41.5 kN) | 2.12 | 4.55 in (116 mm) | 6.2 |
| eave wall, 4x6 | 8 ft (2.44 m) | next to the end | x 10 | 2,970 lb (13.2 kN) | 6,210 lb (27.6 kN) | 11,370 lb (50.6 kN) | 9,770 lb (43.5 kN) | 9,150 lb (40.7 kN) | 2.10 | 0.47 in (11.9 mm) | 0.6 |
| eave wall, 4x6 | 8 ft (2.44 m) | next to the end | x 100 | 3,050 lb (13.6 kN) | 5,850 lb (26.0 kN) | 9,110 lb (40.5 kN) | 8,750 lb (38.9 kN) | 8,500 lb (37.8 kN) | 2.04 | 0.06 in (1.5 mm) | 0.1 |
| eave wall, 4x6 | 8 ft (2.44 m) | inner | x 1 | 3,440 lb (15.3 kN) | 5,450 lb (24.2 kN) | 12,810 lb (57.0 kN) | 8,150 lb (36.3 kN) | 7,600 lb (33.8 kN) | 2.35 | 2.77 in (70.4 mm) | 4.7 |
| eave wall, 4x6 | 8 ft (2.44 m) | inner | x 10 | 3,420 lb (15.2 kN) | 5,440 lb (24.2 kN) | 9,540 lb (42.4 kN) | 8,340 lb (37.1 kN) | 7,730 lb (34.4 kN) | 2.44 | 0.29 in (7.4 mm) | 0.5 |
| eave wall, 4x6 | 8 ft (2.44 m) | inner | x 100 | 3,280 lb (14.6 kN) | 5,330 lb (23.7 kN) | 8,240 lb (36.7 kN) | 7,910 lb (35.2 kN) | 7,630 lb (33.9 kN) | 2.25 | 0.04 in (1 mm) | 0.0 |
| spine, 6x6 | 6 ft (1.83 m) | end | x 1 | 2,550 lb (11.3 kN) | 4,570 lb (20.3 kN) | 11,570 lb (51.5 kN) | 6,850 lb (30.5 kN) | 6,650 lb (29.6 kN) | 2.13 | 1.96 in (49.8 mm) | 3.4 |
| spine, 6x6 | 6 ft (1.83 m) | end | x 10 | 2,500 lb (11.1 kN) | 4,510 lb (20.1 kN) | 8,010 lb (35.6 kN) | 7,250 lb (32.2 kN) | 6,830 lb (30.4 kN) | 2.37 | 0.22 in (5.6 mm) | 0.3 |
| spine, 6x6 | 6 ft (1.83 m) | end | x 100 | 2,270 lb (10.1 kN) | 4,200 lb (18.7 kN) | 6,660 lb (29.6 kN) | 6,470 lb (28.8 kN) | 6,240 lb (27.8 kN) | 2.17 | 0.04 in (1 mm) | 0.0 |
| spine, 6x6 | 6 ft (1.83 m) | next to the end | x 1 | 2,200 lb (9.79 kN) | 4,640 lb (20.6 kN) | 8,600 lb (38.3 kN) | 7,340 lb (32.6 kN) | 6,860 lb (30.5 kN) | 2.11 | 0.92 in (23.4 mm) | 2.6 |
| spine, 6x6 | 6 ft (1.83 m) | next to the end | x 10 | 2,230 lb (9.92 kN) | 4,510 lb (20.1 kN) | 7,640 lb (34.0 kN) | 7,240 lb (32.2 kN) | 6,830 lb (30.4 kN) | 2.19 | 0.10 in (2.5 mm) | 0.2 |
| spine, 6x6 | 6 ft (1.83 m) | next to the end | x 100 | 2,350 lb (10.5 kN) | 3,960 lb (17.6 kN) | 6,100 lb (27.1 kN) | 5,920 lb (26.3 kN) | 5,740 lb (25.5 kN) | 2.21 | 0.02 in (0.5 mm) | 0.0 |
| spine, 6x6 | 6 ft (1.83 m) | inner | x 1 | 2,550 lb (11.3 kN) | 4,040 lb (18.0 kN) | 7,500 lb (33.4 kN) | 6,110 lb (27.2 kN) | 5,690 lb (25.3 kN) | 2.39 | 0.56 in (14.2 mm) | 1.9 |
| spine, 6x6 | 6 ft (1.83 m) | inner | x 10 | 2,230 lb (9.92 kN) | 3,840 lb (17.1 kN) | 6,270 lb (27.9 kN) | 5,770 lb (25.7 kN) | 5,470 lb (24.3 kN) | 2.20 | 0.07 in (1.8 mm) | 0.2 |
| spine, 6x6 | 6 ft (1.83 m) | inner | x 100 | 2,270 lb (10.1 kN) | 3,770 lb (16.8 kN) | 5,800 lb (25.8 kN) | 5,640 lb (25.1 kN) | 5,450 lb (24.2 kN) | 2.25 | 0.02 in (0.5 mm) | 0.0 |
| spine, 6x6 | 8 ft (2.44 m) | end | x 1 | 3,400 lb (15.1 kN) | 6,090 lb (27.1 kN) | 19,740 lb (87.8 kN) | 9,140 lb (40.7 kN) | 8,890 lb (39.5 kN) | 2.13 | 6.16 in (156 mm) | 6.1 |
| spine, 6x6 | 8 ft (2.44 m) | end | x 10 | 3,370 lb (15.0 kN) | 6,060 lb (27.0 kN) | 12,370 lb (55.0 kN) | 9,350 lb (41.6 kN) | 8,890 lb (39.5 kN) | 2.23 | 0.65 in (16.5 mm) | 0.6 |
| spine, 6x6 | 8 ft (2.44 m) | end | x 100 | 3,180 lb (14.1 kN) | 5,810 lb (25.8 kN) | 9,430 lb (41.9 kN) | 8,920 lb (39.7 kN) | 8,580 lb (38.2 kN) | 2.18 | 0.09 in (2.3 mm) | 0.1 |
| spine, 6x6 | 8 ft (2.44 m) | next to the end | x 1 | 2,930 lb (13.0 kN) | 6,190 lb (27.5 kN) | 13,100 lb (58.3 kN) | 9,840 lb (43.8 kN) | 9,210 lb (41.0 kN) | 2.12 | 2.87 in (72.9 mm) | 4.6 |
| spine, 6x6 | 8 ft (2.44 m) | next to the end | x 10 | 2,950 lb (13.1 kN) | 6,120 lb (27.2 kN) | 11,140 lb (49.6 kN) | 9,740 lb (43.3 kN) | 9,130 lb (40.6 kN) | 2.14 | 0.30 in (7.6 mm) | 0.4 |
| spine, 6x6 | 8 ft (2.44 m) | next to the end | x 100 | 3,050 lb (13.6 kN) | 5,640 lb (25.1 kN) | 8,880 lb (39.5 kN) | 8,570 lb (38.1 kN) | 8,290 lb (36.9 kN) | 2.14 | 0.04 in (1 mm) | 0.0 |
| spine, 6x6 | 8 ft (2.44 m) | inner | x 1 | 3,400 lb (15.1 kN) | 5,390 lb (24.0 kN) | 11,920 lb (53.0 kN) | 8,100 lb (36.0 kN) | 7,540 lb (33.5 kN) | 2.37 | 1.75 in (44.4 mm) | 3.5 |
| spine, 6x6 | 8 ft (2.44 m) | inner | x 10 | 3,370 lb (15.0 kN) | 5,370 lb (23.9 kN) | 8,800 lb (39.1 kN) | 8,110 lb (36.1 kN) | 7,590 lb (33.8 kN) | 2.37 | 0.19 in (4.8 mm) | 0.3 |
| spine, 6x6 | 8 ft (2.44 m) | inner | x 100 | 3,180 lb (14.1 kN) | 5,220 lb (23.2 kN) | 8,090 lb (36.0 kN) | 7,870 lb (35.0 kN) | 7,580 lb (33.7 kN) | 2.30 | 0.03 in (0.8 mm) | 0.0 |

Reading it:

- The peak is 1.9 to 2.4 times the gain the jack ends up with at 2 % damping, and 1.8 to 2.2 at 5 %. The figure of 2 for one mass is not a ceiling for a beam: several of its modes add up. With no damping at all the model gives 2.0 to 6.3, and in 24 of 108 undamped runs the beam leaves more than two supports and lands again; those runs are shown and not used.
- Softer supports do not raise the peak: over all cases at 2 % the peak with the support at 0.0625 of the jack's stiffness is 0.66 to 1.06 of the peak on the jack alone. The beam and the weight on it set the pace, not the jack.
- The bare beam could not carry the doubled span: its bending stress at rest would be 2 to 8 times the allowable. Those rows say what the neighbors would see if it did. In a house the wall above carries with the beam, which is the x 10 and x 100 rows.
- Fewer or more spans, one case (support next to the end, x 10, 2 %): 3 spans, peak 9,660 lb (43.0 kN); 7 spans, peak 9,770 lb (43.5 kN); five spans, 9,770 lb (43.5 kN).

## The beam dropping onto the head

A weight W falling a height h onto a spring it would compress by d at rest: peak force = W (1 + sqrt(1 + 2 h / d)). With no fall at all that is 2 W, the instant load again. A jack on wood settles only a few thousandths of an inch under its load, so a small fall is a large blow.

| support stiffness | settles under the holding load | fall | peak force / weight, formula | time history |
|---|---|---|---|---|
| the jack alone | 0.0079 in (0.2 mm) | 0.000 in (0 mm) | 2.00 | 2.00 |
| the jack alone | 0.0079 in (0.2 mm) | 0.031 in (0.8 mm) | 3.99 | 3.99 |
| the jack alone | 0.0079 in (0.2 mm) | 0.062 in (1.6 mm) | 5.11 | 5.11 |
| the jack alone | 0.0079 in (0.2 mm) | 0.125 in (3.2 mm) | 6.72 | 6.72 |
| the jack alone | 0.0079 in (0.2 mm) | 0.250 in (6.3 mm) | 9.03 | 9.03 |
| the jack alone | 0.0079 in (0.2 mm) | 0.500 in (12.7 mm) | 12.31 | 12.31 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.000 in (0 mm) | 2.00 | 2.00 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.031 in (0.8 mm) | 2.73 | 2.73 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.062 in (1.6 mm) | 3.23 | 3.23 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.125 in (3.2 mm) | 3.99 | 3.99 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.250 in (6.3 mm) | 5.11 | 5.11 |
| 0.25 of the jack | 0.0315 in (0.8 mm) | 0.500 in (12.7 mm) | 6.72 | 6.72 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.000 in (0 mm) | 2.00 | 2.00 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.031 in (0.8 mm) | 2.22 | 2.22 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.062 in (1.6 mm) | 2.41 | 2.41 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.125 in (3.2 mm) | 2.73 | 2.73 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.250 in (6.3 mm) | 3.23 | 3.23 |
| 0.0625 of the jack | 0.1261 in (3.2 mm) | 0.500 in (12.7 mm) | 3.99 | 3.99 |

The beam itself bends and softens the blow, and that is not counted here, so these figures are on the high side for a fall in the middle of a span and about right for a fall directly over a jack.

## What this leaves out

- Everything is elastic. Wood that crushes under the head and steel that yields both take energy out and lower the peak; none of that is used, in keeping with first-yield ratings.
- The house above is a line load on a beam. Floors, walls and roof tie the lines together and share a lost support sideways; the wall-on-beam stiffness is a range, not a measurement.
- Sideways motion. A support that is knocked out usually goes with a sideways push on the beam; the bracing and sliding checks are on [their own pages](tools/README.md).
- Damping is assumed, not measured.
- No test. Jacks are proof-tested by a slow load (120 % of rating in the practice read for this page [NASA-JACKS]); no shock or drop test for jacks was found.

## Sources

The factor of 2 on loads over a support removed in an instant is the one building codes for progressive collapse use for a static analysis [UFC-PC]. The formulas for a ramp and for a dropped weight are the standard ones for one mass on a spring*. Timber floor damping of 2 to 5 % is a remembered range*. Tags are in the [bibliography](bibliography.md).

Tables: `results/tables/step_stiffness.csv`, `step_ramp.csv`, `step_lost_support.csv`, `step_drop.csv`, `step_ratings.csv`. Code: `osj/step.py`, `analysis/26_step_load.py`.

