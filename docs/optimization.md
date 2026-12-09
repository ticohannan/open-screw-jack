# Design search: cost-optimized and strength-optimized builds

Made by `analysis/10_optimize.py`. Everything here is calculated, not tested.

## Summary

- **Cost build, C1:** 2 in (50.8 mm) pipe, 1 in-8 all-thread, a coupling nut, every plate from one 3/8 x 4 flat bar. It meets all three McIlhenny demands with all-thread and a coupling nut, which fastener suppliers stock in plain finish.
- **C1A replaces C1 as the first cost build.** With the prices corrected on 2026-11-25 (plain rod, listed coupling nut), the search's lowest-cost pick is the same jack with a 1-1/4 in-5 Acme screw and two nuts: $56 against $58 each at ten, and 4,835 lb (21.5 kN) free-standing at 2 degrees against 3,565 lb (15.9 kN). It is built as C1A (`portfolio/C1A.md`). Its nut price is confirmed at Zoro (12 for $38.28, plain Grade 5); the next listings are $8.66 and $11.99 each, and with the maker's own nut at $20.30 it costs about $89, when C1 is cheaper. The nuts sit loose on the cap plate, so their medium-carbon steel is never welded.
- **Strength build, S1:** 2 in (50.8 mm) pipe, 1-1/2 in-4 Acme screw with two nuts, 6 x 3/8 base, 4 x 8 x 3/4 head. It gives the most free-standing capacity per dollar: about 8,250 lb (36.7 kN) at 2 degrees against 5,190 lb (23.1 kN) for the earlier M1-H, at less weight.
- **The screw diameter is what buys stability.** Tipping is governed by the screw bending at both ends of its exposed length. A wider base, a thicker pipe or a guide sleeve changes little.
- **A long nut is what lets the screw lift.** One standard nut limits turning under load to about 2,000 lb (1 in-8) or 3,300 lb (1-1/4 in (31.8 mm) Acme). A coupling nut or two nuts run together doubles or triples that for a few dollars.
- **For a 2x on edge, change the head, not the jack.** An 8 in (203 mm) saddle with side lugs raises the allowable on a single joist to 6,780 lb (30.2 kN) on any of these builds.
- **Tall:** a treated 4x4 on a screw foot (TC) is the cheap build; 2 in (50.8 mm) pipe telescoping in 2-1/2 in (63.5 mm) (TS) is the strong one. See `mcilhenny.md` section 7 and `ranking.md`.

## Demands

From `mcilhenny.md`: braced allowable at least 6,080 lb (27.0 kN), free-standing at 2 degrees at least 3,040 lb (13.5 kN), screw turned under at least 4,560 lb (20.3 kN).

## What was searched

16,416 combinations of: screw (1 in-8 all-thread, 1-1/4 in-7 all-thread, 1-1/4 in-5 Acme, 1-1/2 in-4 Acme); one nut or a long nut; with or without a guide;
pipe 2, 2-1/2 or 3 in Schedule 40; base 4, 5, 6 or 8 in (203 mm) square; plates 3/8 or 1/2 in (12.7 mm); head 4 in (102 mm) wide by 4, 6 or 8 in (203 mm) long, 3/8, 1/2 or 3/4 in (19 mm) thick; 3, 4 or 5 in (127 mm) of screw exposed.
Each was checked with the limit states of `osj/designs.py` against a 4x beam, priced per inch of stock, and given a closed-form free-standing allowable at 2 degrees.
8,640 meet the braced and turning demands; 8,208 also meet the free-standing demand.

A standard 1 in (25.4 mm) x 6 hex bolt has only about 2-1/4 in (57.1 mm) of thread, too little for a long nut plus travel, so the bolt of the published D1 design was not searched.

![search](../results/figs/O_pareto.png)

Cheapest passing combination for each screw:

| screw | long nut | guide | pipe | base | plate thickness | head length | head thickness | screw exposed | braced allowable, lb | turning limit, lb | free-standing at 2 deg, lb | cost, $ | weight, lb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1-1/4"-5 Acme | yes | no | 2-1/2 | 4 | 0.375 | 4 | 0.375 | 3 | 8,652 | 6,548 | 4,621 | 41.7 | 15.7 |
| 1"-8 rod | yes | no | 2-1/2 | 4 | 0.375 | 4 | 0.375 | 3 | 8,652 | 6,230 | 3,565 | 46.7 | 14 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 4 | 0.375 | 4 | 0.375 | 3 | 8,652 | 4,698 | 4,732 | 62.3 | 16.3 |

Lowest cost for each step up in free-standing capacity:

| screw | long nut | guide | pipe | base | plate thickness | head length | head thickness | screw exposed | braced allowable, lb | turning limit, lb | free-standing at 2 deg, lb | cost, $ | weight, lb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1-1/4"-5 Acme | yes | no | 2-1/2 | 4 | 0.375 | 4 | 0.375 | 3 | 8,652 | 6,548 | 4,621 | 41.7 | 15.7 |
| 1-1/4"-5 Acme | yes | no | 2-1/2 | 4 | 0.375 | 6 | 0.375 | 3 | 9,197 | 6,548 | 4,835 | 42.9 | 16.5 |
| 1-1/4"-5 Acme | yes | no | 2-1/2 | 4 | 0.375 | 6 | 0.5 | 3 | 9,888 | 6,548 | 5,167 | 43.9 | 17.4 |
| 1-1/4"-5 Acme | yes | no | 2-1/2 | 5 | 0.375 | 6 | 0.5 | 3 | 11,356 | 6,548 | 5,545 | 45.3 | 18.3 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 5 | 0.375 | 4 | 0.375 | 3 | 8,652 | 4,698 | 5,810 | 63.7 | 17.3 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 5 | 0.375 | 6 | 0.375 | 3 | 9,592 | 4,698 | 5,880 | 65 | 18.1 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 5 | 0.375 | 6 | 0.5 | 3 | 11,752 | 4,698 | 6,827 | 66 | 19 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 5 | 0.375 | 6 | 0.75 | 3 | 11,865 | 4,698 | 7,165 | 68.7 | 20.7 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 5 | 0.375 | 8 | 0.75 | 3 | 15,184 | 4,698 | 8,309 | 71.2 | 22.4 |
| 1-1/2"-4 Acme | no | no | 2-1/2 | 6 | 0.375 | 8 | 0.75 | 3 | 15,329 | 4,698 | 8,576 | 72.9 | 23.6 |

## Reading

1. **Screw diameter.** Along the front, capacity steps up with the screw: 1 in (25.4 mm), then 1-1/4 in (31.8 mm) Acme, then 1-1/2 in (38.1 mm) Acme. Within one screw size the head and base add a few hundred pounds.
2. **Exposed length.** Every combination on the front keeps 3 in (76.2 mm) of screw exposed. Use a longer pipe, not a longer screw, to gain height.
3. **Guide sleeve.** No guided combination is on the front. In this model a guide fixes the screw at its root, but the clearance it needs lets the screw tilt first, and that uses up lean. Cheapest passing guided build: $47 for 4,550 lb (20.2 kN); the same screw without a guide: $42 for 4,621 lb (20.6 kN). The guided M1 designs stay in the repo; contact analysis in SolidWorks is the way to settle this (`handoff/solidworks/KIT_GAPS.md` G4).
4. **Pipe.** A 2 in (50.8 mm) pipe is enough. The 1-1/2 in (38.1 mm) Acme nut is 2-3/8 in (60.3 mm) across flats and sits directly over the pipe wall, so the cap plate is not in bending.
5. **Lag holes.** Lagging the plates changes little on the 1 in (25.4 mm) screw and adds about 221 lb (983 N) on S1 (closed form). They are there to stop kick-out.

## The builds chosen, and what was added to the search result

- **C1** was the lowest-cost pick when the search was first run, with a 4 x 6 head instead of 4 x 4 to make room for two lag holes on the beam's center line. At today's prices its Acme twin (last row, built as C1A) is a dollar or two cheaper and carries more sideways.
- **S1** is the "most free-standing capacity per dollar" pick with a second nut (turning limit 9,400 lb (41.8 kN) instead of 4,700 lb (20.9 kN)) and lag holes in base and head.

| design | braced allowable, lb | turning limit, lb | free-standing at 2 deg, closed form, lb | free-standing at 2 deg, with the stack model, lb | lagged, closed form, lb | on a single 2x, flat head, lb | on a single 2x, saddle head, lb | cost, stock used, $ | weight, lb |
|---|---|---|---|---|---|---|---|---|---|
| D1-B | 8,652 | 1,982 | 3,630 | 3,670 | - | 3,708 | 6,780 | 33.5 | 12.2 |
| M1-F | 10,629 | 3,274 | 5,188 | 5,090 | - | 4,555 | 6,780 | 86.4 | 25.2 |
| M1-H | 14,809 | 3,274 | 5,142 | 5,190 | - | 6,400 | 6,780 | 91.2 | 28.5 |
| C1 | 8,801 | 6,230 | 3,565 | 3,600 | 3,565 | 3,772 | 6,780 | 51.1 | 12.9 |
| S1 | 15,329 | 9,395 | 8,361 | 8,250 | 8,582 | 6,569 | 6,780 | 105 | 24.1 |
| C1 with a 1-1/4 in Acme screw | 9,197 | 6,548 | 4,835 | - | 5,103 | 3,942 | - | 46.1 | 14.6 |

The stack-model column is the value used on the design sheets (the lower of the OpenSeesPy model and the closed form at every load).
Whole-jack elastic buckling by CalculiX: C1 74 kip (329 kN), S1 121 kip (538 kN) (`results/tables/fea_whole_jack_buckling.csv`), far above the allowables.

## Heads for 2x and 4x lumber

| Head | For | Allowable on a 4x beam | on a single 2x on edge |
|---|---|---|---|
| 4 x 6 x 3/8 plate (C1) | 4x beams, doubled 2x, flat wall plates | 8,801 lb (39.1 kN) | 3,772 lb (16.8 kN) |
| 4 x 8 x 3/4 plate (S1) | the same, heavier piers | 15,329 lb (68.2 kN) | 6,569 lb (29.2 kN) |
| 3 x 8 x 3/8 saddle, two 3/8 x 2 lugs 1-5/8 in (41.3 mm) apart | one joist or rafter on edge | not for 4x | 6,780 lb (30.2 kN) |

The saddle welds to the screw end in place of the flat head. Its lugs stiffen the plate along its whole length and stop the joist rolling; put one screw through each lug into the joist.
For several joists use a 4x6 on edge or a 6x6 as a spreader (`mcilhenny.md` section 4).

## What the search does not cover

- Fatigue, corrosion and weld quality.
- Wear of the screw beyond the flank-pressure limit used for turning under load.
- Anything above 3 in (76.2 mm) of pipe or 8 in (203 mm) of base.
- Prices read from one listing each (`cost.md`). The lowest-cost pick turns on the price of the 1-1/4 in (31.8 mm) Acme nut.
