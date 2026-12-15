# Guide: which jack, which tools beside it, and how they work together

> **Read this first.** Tico Hannan is an engineer, but he is not your engineer and you are not his client. These pages are calculations shared for study: not a design for your house and not professional advice. Nothing here has been load-tested. Before you build any of it or put it under a real structure, hire a licensed engineer under contract for your job, and test and validate what you build.

This page is the way in. It walks through one lift at one pier, names the piece used at each point, gives the
figure that limits it and links the page where that figure is worked out. Every number is read from a table in
`results/` and every load is a first-yield allowable for code-minimum material; where a collapse load is shown on
a linked page it is margin, never a load to use.

![One pier during a lift](../results/figs/GUIDE_setup.png)

|  | piece | what it is for | page |
|---|---|---|---|
| 1 | the old pier | stays in place while the beam is lifted beside it | [worked house](mcilhenny.md) |
| 2 | pad | spreads the jack's load on the ground | [pads, packers and cribs](site_kit.md) |
| 3 | jack | lifts by its screw, then holds | [design portfolio](portfolio/README.md) |
| 4 | packer, or a rocker head | wood between the head plate and the beam; the rocker head follows a sloping beam | [site kit](site_kit.md), [head options](head_options.md) |
| 5 | crib | stands beside the jack and takes the beam if anything lets go | [cribs](tools/cribs.md) |
| 6 | the gap above the crib | kept under one layer by adding a layer as the beam rises | [cribs](tools/cribs.md) |
| 7 | the beam | its weight, depth, wetness and the slope of its underside set most limits | [worked house](mcilhenny.md) |

## 1. Know the load before choosing anything

The worked house is 24 ft (7.32 m) wide with piers at 6 or 8 ft (2.44 m) ([`mcilhenny.md`](mcilhenny.md) section 2). Its three demands
on a jack are used on every page:

| demand | load | when |
|---|---|---|
| holding | 3,040 lb (13.5 kN) | one pier's share while the house is lifted evenly |
| turning | 4,560 lb (20.3 kN) | the jack that leads the lift carries half as much again and its screw is turned under that |
| braced | 6,080 lb (27.0 kN) | both neighbors unloaded: the most one jack can see, with the beam held sideways |

A different house needs its own three numbers; the method on that page is a tributary-area sum and takes a tape measure.

## 2. Pick the jack by the gap and the load

|  |  |  |
|:-:|:-:|:-:|
| <img src="portfolio/img/X1_views.png" width="250"><br>[X1](portfolio/X1.md): Low-clearance cost build | <img src="portfolio/img/X2_views.png" width="250"><br>[X2](portfolio/X2.md): Low-clearance strength build | <img src="portfolio/img/C1A_views.png" width="250"><br>[C1A](portfolio/C1A.md): Cost build, Acme |
| <img src="portfolio/img/C1_views.png" width="250"><br>[C1](portfolio/C1.md): Cost build | <img src="portfolio/img/S1_views.png" width="250"><br>[S1](portfolio/S1.md): Strength build | <img src="portfolio/img/J1_views.png" width="250"><br>[J1](portfolio/J1.md): Joist jack, sized to the joist |
| <img src="portfolio/img/J1-C_views.png" width="250"><br>[J1-C](portfolio/J1-C.md): Joist jack from C1 stock | <img src="portfolio/img/TC_views.png" width="250"><br>[TC](portfolio/TC.md): Tall cost build | <img src="portfolio/img/TS_views.png" width="250"><br>[TS](portfolio/TS.md): Tall strength build |

![Allowable load of each build against the three demands](../results/figs/GUIDE_pick.png)

| build | for | plumb, top held sideways | standing free at 2 deg lean | turn the screw under no more than | weight | each, batch of 10 |
|---|---|---|---|---|---|---|
| [X1](portfolio/X1.md) | gap under the beam too small for a pier jack | 7,110 lb (31.6 kN) | 4,830 lb (21.5 kN) | 6,230 lb (27.7 kN) | 7.8 lb (3.5 kg) | $42.79 |
| [X2](portfolio/X2.md) | the same gap, more load | 14,410 lb (64.1 kN) | 9,090 lb (40.4 kN) | 9,400 lb (41.8 kN) | 19.5 lb (8.8 kg) | $118.12 |
| [C1A](portfolio/C1A.md) | pier, ordinary crawl space | 9,200 lb (40.9 kN) | 4,830 lb (21.5 kN) | 6,550 lb (29.1 kN) | 14.6 lb (6.6 kg) | $55.94 |
| [C1](portfolio/C1.md) | pier, ordinary crawl space, hardware-store thread | 8,800 lb (39.1 kN) | 3,600 lb (16.0 kN) | 6,230 lb (27.7 kN) | 12.9 lb (5.9 kg) | $57.72 |
| [S1](portfolio/S1.md) | pier, heavy or free-standing | 15,330 lb (68.2 kN) | 8,250 lb (36.7 kN) | 9,400 lb (41.8 kN) | 24.1 lb (10.9 kg) | $114.07 |
| [J1](portfolio/J1.md) | one sagging joist | 5,080 lb (22.6 kN) | 1,640 lb (7.30 kN) | 3,800 lb (16.9 kN) | 9.8 lb (4.4 kg) | $37.46 |
| [J1-C](portfolio/J1-C.md) | one joist, made from C1 stock | 5,080 lb (22.6 kN) | 2,650 lb (11.8 kN) | 6,230 lb (27.7 kN) | 14.6 lb (6.6 kg) | $60.91 |
| [TC](portfolio/TC.md) | wall plate or upper beam, 8 ft (2.44 m) up | 2,750 lb (12.2 kN) | none: hold both ends | see its page | 46.9 lb (21.3 kg) | $96.39 |
| [TS](portfolio/TS.md) | the same height, more load | 7,100 lb (31.6 kN) | none: hold both ends | see its page | 70.7 lb (32.1 kg) | $200.64 |

- **Gap under about 10 in (254 mm):** [X1](portfolio/X1.md) starts from a 3.5 in (88.9 mm) gap and [X2](portfolio/X2.md) from 4.5 in (114 mm), each on a 2x12 pad with a
  hole in the ground under it for the screw ([`low_clearance.md`](low_clearance.md); the hole is made with the [coring press](coring_press.md)).
  Lift in stages: X jack, crib, then a pier jack once it fits.
- **Ordinary crawl space:** [C1A](portfolio/C1A.md), [C1](portfolio/C1.md) or [S1](portfolio/S1.md). These three meet all three demands of the worked house
  ([`ranking.md`](ranking.md)); the earlier as-published builds do not, and their pages say why ([`findings.md`](findings.md)).
- **One joist:** [J1](portfolio/J1.md) or [J1-C](portfolio/J1-C.md), with a channel head that holds a single 2x. Each can be built with the head welded or loose
  (J1L, J1-CL): loose where the joist slopes at the jack, welded where the jack must stand without a brace ([`head_options.md`](head_options.md#loose-channel-head-for-the-joist-jacks-j1l-j1-cl)).
- **Above about 4 ft (1.22 m):** [TC](portfolio/TC.md) (a 4x4 post on a screw foot) or [TS](portfolio/TS.md) (telescoping pipe). A tall jack does not stand on its own
  at any load: both ends are held sideways ([`tall_lifts.md`](tall_lifts.md) sections 3 and 4).

"Standing free" means the jack is the only thing keeping the beam from moving sideways. With the house still on its other
piers or on cribs the first column applies; [`site_kit.md`](site_kit.md) says what counts as held.

## 3. Look at the underside of the beam: welded head or rocker head

An old beam is rarely level. A head plate welded to the screw has to follow the beam's slope by bending the screw.

![Welded head and rocker head](../results/figs/ROCKER_head.png)

| head | slope it follows before the screw first yields | at |
|---|---|---|
| welded, C1 / C1A / S1 | 0.20 to 0.24 deg | 6,080 lb (27.0 kN) |
| welded, C1 / C1A / S1 | 0.27 to 0.39 deg | 3,040 lb (13.5 kN) |
| rocker, bar left dry | no yield up to 1.5 deg, the end of the runs | both loads |
| loose head, [X1](portfolio/X1.md) | 1.44 deg | 3,040 lb (13.5 kN) |
| loose head, [X1](portfolio/X1.md) | 0.21 deg | 6,080 lb (27.0 kN) |
| loose head, [X2](portfolio/X2.md) | no yield up to 1.5 deg | 3,040 lb (13.5 kN) |
| loose head, [X2](portfolio/X2.md) | no yield up to 1.5 deg | 6,080 lb (27.0 kN) |
| channel head, [J1](portfolio/J1.md) | 0.28 deg | 1,300 lb (5.78 kN) |
| channel head, [J1](portfolio/J1.md) | 0.15 deg | 5,080 lb (22.6 kN) |
| channel head, [J1-C](portfolio/J1-C.md) | 0.46 deg | 1,300 lb (5.78 kN) |
| channel head, [J1-C](portfolio/J1-C.md) | 0.20 deg | 5,080 lb (22.6 kN) |

A quarter of a degree is 1/16 in (1.6 mm) over 12 in (305 mm) (1.3 mm over 305 mm): a welded head wants a level beam or a tapered packer.
The low-gap jacks have a loose head plate that rocks on a nut; the joist jacks' channel head is welded and behaves like the welded plate, unless it is built loose (J1L, J1-CL): then the screw
does not yield under a joist's ordinary load in the slopes that were run, and at the full rating its limit is close to the welded one's.
The rocker head is a top plate lagged to the beam that turns on a 1 in (25.4 mm) bar; pieces, build steps, use steps and checks are in
[`head_options.md`](head_options.md). For the tall builds the same question is answered as a lower allowable:

| tall build, 8 ft (2.44 m) | on its page | level beam | 0.5 deg | 1 deg | 2 deg |
|---|---|---|---|---|---|
| [TC](portfolio/TC.md) | 2,750 lb (12.2 kN) | 3,550 lb (15.8 kN) | 2,250 lb (10.0 kN) | 2,050 lb (9.12 kN) | 2,000 lb (8.90 kN) |
| [TS](portfolio/TS.md) | 7,100 lb (31.6 kN) | 9,200 lb (40.9 kN) | 6,750 lb (30.0 kN) | 4,900 lb (21.8 kN) | 4,350 lb (19.3 kN) |

## 4. Under the jack: pads. On top: a packer

- A single 2x12 pad under an X jack puts up to 1,854 psf (88.8 kPa) on the ground at 3,040 lb (13.5 kN); the double pad keeps it to
  1,458 psf (69.8 kPa) at 6,080 lb (27.0 kN), under the 1,500 psf (71.8 kPa) that page takes for the soil. Sizes and cut lists: [`site_kit.md`](site_kit.md).
  On softer ground, Houston's clay among it, the ground can give out before any tool: the load each pad, crib, carriage, shore and raker can be used at on
  five soils, and the pad each McIlhenny load needs, are on [`soil.md`](soil.md).
- The packer is a 2x6 flat between the head plate and the beam. No more than 3 loose 1/4 in (6 mm) shims; past that, a 2x flat.
- Wet lumber crushes sooner than dry. The wet rows are on [`low_clearance.md`](low_clearance.md) and [`solid_cases.md`](solid_cases.md).

## 5. Beside the jack: a crib

A jack lifts; a crib holds. The crib goes up before the lift starts and gains a layer for each 3.5 in (88.9 mm) of rise, so the
beam never has more than one layer to fall. It is no taller than 3 times its usable width.

![Crib and seat](../results/figs/T04_crib.png)

| crib | height | allowable | side force that starts to move it | 4x4 lumber |
|---|---|---|---|---|
| short crib, 4 layers | 15.5 in (394 mm) | 15,000 lb (66.7 kN) | 35 % of the load | $21.56 plus two 2x12 |
| short crib, 8 layers | 29.5 in (749 mm) | 12,591 lb (56.0 kN) | 14 % of the load | $43.12 plus two 2x12 |
| long crib, 8 layers | 33 in (838 mm) | 14,528 lb (64.6 kN) | 25 % of the load | $75.46 plus two 2x12 |
| long crib, 12 layers | 47 in (1,194 mm) | 13,251 lb (58.9 kN) | 14 % of the load | $97.02 plus two 2x12 |

When a jack has to stand on a crib it stands on a 6 x 6 x 3/8 steel seat over the crossings, never between them.
Keep every jack snug and the crib within a shim of the beam: what a jack sees when load arrives suddenly, and what each build has in hand for it, is in
[`step_load.md`](step_load.md).
Cut list, build and use steps, and the solid-model checks: [`tools/cribs.md`](tools/cribs.md).

## 6. Holding something higher: timber shores

To hold a ledger, a wall plate or a beam for days, a 4x4 post is cheaper than a jack. Two posts lapped and clamped
adjust in length but carry less than one post, because the load steps sideways at the lap:

![Lapped shore](../results/figs/T03_shore.png)

| shore | reach | allowable, lapped and clamped | one 4x4 of the same length | lumber and clamps |
|---|---|---|---|---|
| 6 ft (1.83 m) | 50 to 78 in (1,981 mm) | 4,000 lb (17.8 kN) | 8,446 lb (37.6 kN) | $39.42 |
| 8 ft (2.44 m) | 74 to 102 in (2,591 mm) | 3,169 lb (14.1 kN) | 5,462 lb (24.3 kN) | $45.42 |
| 10 ft (3.05 m) | 98 to 126 in (3,200 mm) | 2,505 lb (11.1 kN) | 3,675 lb (16.3 kN) | $50.20 |

Cut list, clamp spacing, build and use steps: [`tools/shores.md`](tools/shores.md). A post that bears on the side grain of a
header or sole plate gets a post bearing plate ([`tools/cribs.md`](tools/cribs.md)).

## 7. What holds the rest together

| question | page |
|---|---|
| how much a nail or a lag holds, a nailed ledger, a brace's lag group | [`tools/fasteners.md`](tools/fasteners.md) |
| whether wedges back out, a post foot slides, a beam slides on its pier | [`tools/sliding.md`](tools/sliding.md) |
| lag screws through the jack's plate holes as bracing | [`mcilhenny.md`](mcilhenny.md) section 6 |
| which wrench, which grease, how hard the screw turns | [`supplies.md`](supplies.md), [`low_clearance.md`](low_clearance.md) section 3 |

## 8. One lift, start to finish

1. Work out the pier's three loads (section 1). Measure the gap and the slope of the beam's underside over 12 in (305 mm).
2. Choose the jack from section 2 and the head from section 3. Check the row for your lumber: wet or dry, 2x or 4x.
3. Build the crib beside the pier first, on its 2x12 base, to within one layer of the beam ([`tools/cribs.md`](tools/cribs.md)).
4. Set the pad level, the jack plumb on it, the packer or rocker plate on the head. Check plumb with a level: the standing-free column of section 2 is for 2 deg of lean and falls quickly past it ([`decision_table.md`](decision_table.md)).
5. Lift a little at each pier in turn. The jack that leads carries the turning load of section 1; above the
   "turn the screw" figure of section 2, lift with a bottle jack beside it and run the nut up by hand.
6. Add a crib layer each 3.5 in (88.9 mm). When the beam is at height, set it down on the crib or the new pier at once [OSHA].
7. Anything held high or for days goes on shores or tall jacks held at both ends (sections 2 and 6).

## 9. What stands behind the numbers

| layer | what it does | page |
|---|---|---|
| hand checks | closed-form limit states for every part: bearing, plate bending, threads, welds, buckling | [`methods.md`](methods.md), [`decision_table.md`](decision_table.md) |
| stability sweeps | lean, racking and tip-over of the jack on its base as a nonlinear stack model | [`findings.md`](findings.md) section 5 |
| solid finite elements | plates on wood, the screw in its nut, sloping beams, cribs and lapped shores with contact and yield | [`solid_cases.md`](solid_cases.md) |
| cross-checks | the same cases repeated in a second solver and in SolidWorks | [`cad_crosscheck.md`](cad_crosscheck.md), [`solidworks/`](../solidworks/README.md) |
| cost | every part priced at a named seller on a stated date | [`cost.md`](cost.md), [`supplies.md`](supplies.md) |

What was checked for each build, by which method, and what was not: [`evidence.md`](evidence.md).

Not done: no jack, crib or shore on these pages has been load-tested. What is assumed or left out is listed at the end of
[`findings.md`](findings.md), [`tall_lifts.md`](tall_lifts.md) and [`low_clearance.md`](low_clearance.md). Sources are in [`bibliography.md`](bibliography.md).
