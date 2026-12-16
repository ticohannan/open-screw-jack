# Ties: a chain from the beam to pickets in the ground

Written by `analysis/tools/T13_ties.py`. Formulas: `osj/tools/ties.py`. Hand calculation, not tested.

A tie holds a house sideways by pulling, where a raker ([`rakers.md`](rakers.md)) holds by pushing. It is a chain choked around a beam, run down and out to a holdfast of steel pickets driven into the ground, and tightened with a ratchet load binder. Ties go on the side the house would move away from, so they are set in opposing pairs: one each way along every line that is braced. The push they are counted against is the wind's ([`wind.md`](wind.md)).

![tie](../../results/figs/T13_tie.png)

## What one tie holds

The chain is 3/8 in Grade 43 chain with grab hooks (working load 5,400 lb (24.0 kN)) with a ratchet load binder, Harbor Freight item 58529 (5,400 lb (24.0 kN), 6.3 in of take-up) [HF-BINDER]. The holdfast figures are the pulls the rigging manuals say each arrangement can stand in undisturbed loam [NAVY-HOLDFAST], divided by 2 here; sand holds about half [PICKET-SOIL]. Beam 2.5 ft (0.76 m) above the ground, first picket 8 ft (2.44 m) out.

| holdfast | pickets | soil | the manuals' pull | pull used | set by | holds sideways | presses down on the beam's supports |
|---|---|---|---|---|---|---|---|
| 1: one picket | 1 | undisturbed loam (ordinary soil) | 700 lb (3.1 kN) | 350 lb (1.6 kN) | the holdfast | 334 lb (1.5 kN) | 104 lb (0.5 kN) |
| 1: one picket | 1 | sand | 350 lb (1.6 kN) | 175 lb (0.8 kN) | the holdfast | 167 lb (0.7 kN) | 52 lb (0.2 kN) |
| 1-1-1: three pickets in line, lashed head to foot | 3 | undisturbed loam (ordinary soil) | 1,800 lb (8.0 kN) | 900 lb (4.0 kN) | the holdfast | 859 lb (3.8 kN) | 268 lb (1.2 kN) |
| 1-1-1: three pickets in line, lashed head to foot | 3 | sand | 900 lb (4.0 kN) | 450 lb (2.0 kN) | the holdfast | 430 lb (1.9 kN) | 134 lb (0.6 kN) |
| 3-2-1: three, two and one pickets in line, lashed | 6 | undisturbed loam (ordinary soil) | 4,000 lb (17.8 kN) | 2,000 lb (8.9 kN) | the holdfast | 1,909 lb (8.5 kN) | 597 lb (2.7 kN) |
| 3-2-1: three, two and one pickets in line, lashed | 6 | sand | 2,000 lb (8.9 kN) | 1,000 lb (4.4 kN) | the holdfast | 954 lb (4.2 kN) | 298 lb (1.3 kN) |

- The ground governs every row: the chain and binder are 2.7 or more times stronger than the best holdfast here. Spend effort on the pickets, not on heavier chain.
- No figure is given for soft or wet clay: the manuals' soils are loam and sand, and one of them says clay and gravel mixtures hold less than ordinary soil [PICKET-SOIL]. On the clays of [`soil.md`](../soil.md) drive the full holdfast, tighten the binder hard once as a trial, and watch the first picket; one that leans or lifts means a longer line of pickets or a raker instead.

### How flat the tie should be

| holdfast distance / beam height | angle from the ground | share of the pull that holds sideways | share that presses down |
|---|---|---|---|
| 1 | 45 deg | 0.71 | 0.71 |
| 2 | 27 deg | 0.89 | 0.45 |
| 3 | 18 deg | 0.95 | 0.32 |
| 4 | 14 deg | 0.97 | 0.24 |
| 6 | 9 deg | 0.99 | 0.16 |

Set the first picket at least 3 times the beam's height out. A steep tie pulls the beam down onto its jacks more than it holds it; the downward part adds to the jack's load and must be counted against the jack's rating.

## Ties for the wind's push on 40 ft of eave wall

Number of ties on each side, with 1.5 on the push and no help from friction, in a town (exposure B), on undisturbed loam. Rakers for the same push are on [`wind.md`](wind.md).

| holdfast | holds sideways | 40 mph | 50 mph | 60 mph | 70 mph | 80 mph | 90 mph |
|---|---|---|---|---|---|---|---|
| 1 | 334 lb (1.5 kN) | 7 (7 pickets) | 11 (11 pickets) | 15 (15 pickets) | 21 (21 pickets) | 27 (27 pickets) | 34 (34 pickets) |
| 1-1-1 | 859 lb (3.8 kN) | 3 (9 pickets) | 4 (12 pickets) | 6 (18 pickets) | 8 (24 pickets) | 11 (33 pickets) | 13 (39 pickets) |
| 3-2-1 | 1,909 lb (8.5 kN) | 2 (12 pickets) | 2 (12 pickets) | 3 (18 pickets) | 4 (24 pickets) | 5 (30 pickets) | 6 (36 pickets) |

- At 60 mph: 6 ties on 1-1-1 holdfasts a side (18 pickets), or 4 rakers on code clay. A raker holds more (1,505 lb (6.7 kN)) but needs a wall to push on and room for its sole; a tie needs only a beam to wrap and ground to drive into, and it works under a house too low to shore from outside.
- Ties and rakers are not added together on one side unless both are snug: the stiffer one takes the push first.

## Cut list: one tie on a 1-1-1 holdfast

| # | piece | size | count | where bought |
|---|---|---|---|---|
| 1 | chain | 3/8 in Grade 43, 20 ft, a grab hook each end | 1 | Harbor Freight or a farm store (price not read) |
| 2 | binder | ratchet load binder, Harbor Freight item 58529, for 5/16 in Grade 70 or 3/8 in Grade 43 chain | 1 | Harbor Freight [HF-BINDER] (price not read) |
| 3 | pickets | 1 in round steel bar, 4 ft, one end ground to a blunt point | 3 | a steel yard, cut to length (price not read) |
| 4 | lashing | 3/8 in chain or 1/2 in rope, 6 ft, from the head of each picket to the foot of the one behind | 2 | the same counters |
| 5 | corner block | 2x4, 8 in, under the chain where it turns the beam's corner | 2 | Home Depot |

## Build steps

1. Pick the line: square to the beam, the first picket at least 3 times the beam's height out (7.5 ft (2.29 m) for a beam 2.5 ft (0.76 m) up), clear of buried pipes and wires (call 811 before driving anything).
2. Drive the first picket 3 ft into undisturbed ground, its head leaning 15 degrees away from the house. Drive the second and third 3 to 6 ft behind it on the same line, the same way.
3. Lash the head of the first picket to the foot of the second, and the head of the second to the foot of the third; twist each lashing tight with a bar and stake the bar.
4. Choke the chain around the beam beside a jack or crib ([`cribs.md`](cribs.md), [`site_kit.md`](../site_kit.md)), a block under it at each corner, and hook it back on itself.
5. Run the chain to the foot of the first picket, hook it around the picket at the ground, and put the binder in the run.

## Use steps

1. Set the opposing tie on the other side of the house before tightening either. Tighten the pair a few strokes at a time, turn about, until both are snug: a tie pulled hard alone drags the beam off its supports.
2. Snug is enough. The binder can pull far more than the holdfast holds; stop when the chain is straight and the first picket has not moved.
3. Slacken both ties of a pair before every lift and snug them after it: a lift stretches one and loosens the other.
4. Check pickets and lashings each morning and after rain. A picket that has leaned toward the house has let go: reset the holdfast farther out or add pickets.
5. Keep people out of the line of a tight chain.

## Checks

- The sideways and downward parts make the pull: 859 and 268 lb from 900 lb at 17 degrees.
- Count at 60 mph on 1-1-1 holdfasts by hand: push 82 lb/ft x 40 ft x 1.5 / 859 lb = 5.7, so 6.

## Limits

- The holdfast figures are field-manual rules for loam, read as the pull at which the ground gives and divided by 2; they are not tests in Houston clay. Wet ground holds less.
- The beam between the tie and its supports, the choke on an old beam, and the house racking above the beam are not checked. A cable puller in place of the binder, buried deadmen and screw anchors are not on this page.
- Prices not read.
