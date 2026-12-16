# Wind on a house standing on jacks and cribs

Written by `analysis/tools/T10_wind.py`. Formulas: `osj/tools/wind.py`. Hand calculation, not tested.

While the beams sit on jack heads and cribs, nothing ties the house to the ground: it stays put by friction and by its own weight. This page puts the wind's push at a gust speed read from the forecast beside what holds, for the worked house ([`mcilhenny.md`](../mcilhenny.md): 24 ft wide, walls 9.5 ft, a 6-in-12 roof assumed, 896 lb/ft (13.07 kN/m) of dead weight along its length).

![wind](../../results/figs/T10_wind.png)

## The push

Method: velocity pressure 0.00256 Kz Kd V^2 at 15 ft (Kz 0.57 in a town, exposure B; 0.85 on open ground, exposure C; Kd 0.85) [ASCE7-WIND], times the gust factor 0.85 and the windward and leeward wall coefficients 0.8 + 0.5 [ASCE7-CP], on the wall, the floor's depth and the roof's rise seen from the side. Roof uplift (0.5 of the pressure over the roof's plan [ASCE7-CP]) is taken off the weight. Level ground at sea level.

| gust | pressure on the wall, town | push on the eave wall, town | push / weight left, town | push / weight left, open ground | push on a gable end, town |
|---|---|---|---|---|---|
| 30 mph (48 km/h) | 1.2 psf (60 Pa) | 21 lb/ft (0.30 kN/m) | 0.023 | 0.035 | 403 lb (1.8 kN) |
| 40 mph (64 km/h) | 2.2 psf (106 Pa) | 36 lb/ft (0.53 kN/m) | 0.042 | 0.063 | 716 lb (3.2 kN) |
| 50 mph (80 km/h) | 3.5 psf (165 Pa) | 57 lb/ft (0.83 kN/m) | 0.066 | 0.100 | 1,119 lb (5.0 kN) |
| 60 mph (97 km/h) | 5.0 psf (238 Pa) | 82 lb/ft (1.20 kN/m) | 0.097 | 0.148 | 1,612 lb (7.2 kN) |
| 70 mph (113 km/h) | 6.8 psf (324 Pa) | 112 lb/ft (1.63 kN/m) | 0.135 | 0.208 | 2,194 lb (9.8 kN) |
| 80 mph (129 km/h) | 8.8 psf (423 Pa) | 146 lb/ft (2.13 kN/m) | 0.181 | 0.283 | 2,866 lb (12.7 kN) |
| 90 mph (145 km/h) | 11.2 psf (536 Pa) | 185 lb/ft (2.69 kN/m) | 0.237 | 0.377 | 3,627 lb (16.1 kN) |

The windward beam line would lift off its supports at about 173 mph (278 km/h) in a town and 142 mph (229 km/h) on open ground: sliding and rocking come long before the house overturns.

A design wind for the weeks of the work: the basic wind speed of the site times 0.75 for work under six weeks [ASCE37]: inland, at the edge of the hurricane-prone region, 115 mph (185 km/h) basic, 86 mph (139 km/h) for the work; Houston, 139 mph (224 km/h) basic, 104 mph (168 km/h) for the work [HOU-WIND]. Supports below with a working gust that high, of 12: at 86 mph (139 km/h), 4 in a town and 1 on open ground; at 104 mph (168 km/h), 1 in a town and 0 on open ground. A house that stays up through a storm season is braced or let down, not left on friction.

## What holds, and the gust at which it lets go

Each support lets go when the push reaches a share of the weight on it: its friction, or half its base over its height if it rocks first. The working gust keeps 1.5 between the two.

| support | lets go at push / weight | lets go at, town | work up to, town | work up to, open ground |
|---|---|---|---|---|
| jack C1A standing free on its 4 in plate, 24 in tall (rocks) | 0.08 | 56 mph (90 km/h) | 46 mph (74 km/h) | 38 mph (61 km/h) |
| jack S1 standing free on its 6 in plate, 24 in tall (rocks) | 0.12 | 67 mph (109 km/h) | 56 mph (90 km/h) | 46 mph (74 km/h) |
| jack C1A standing free on its 4 in plate, 12 in tall (rocks) | 0.17 | 77 mph (124 km/h) | 64 mph (103 km/h) | 53 mph (85 km/h) |
| short crib, 8 layers (rocks) | 0.18 | 79 mph (128 km/h) | 66 mph (106 km/h) | 54 mph (87 km/h) |
| friction 0.2: beam on a steel jack head, wet, or wood on wood with water standing on it [FRIC-WOOD-METAL] [WH-FRIC] (slides) | 0.20 | 84 mph (134 km/h) | 70 mph (112 km/h) | 57 mph (92 km/h) |
| jack S1 standing free on its 6 in plate, 12 in tall (rocks) | 0.25 | 92 mph (148 km/h) | 77 mph (124 km/h) | 63 mph (102 km/h) |
| long crib, 8 layers (rocks) | 0.29 | 98 mph (157 km/h) | 82 mph (132 km/h) | 67 mph (108 km/h) |
| friction 0.3: wood on wood, dry and smooth, low [WH-FRIC] (slides) | 0.30 | 100 mph (160 km/h) | 84 mph (134 km/h) | 69 mph (111 km/h) |
| short crib, 4 layers (rocks) | 0.36 | 107 mph (172 km/h) | 90 mph (145 km/h) | 74 mph (119 km/h) |
| friction 0.4: wood on wood, middle; beam on a masonry pier, low [FRIC-MAS]* (slides) | 0.40 | 112 mph (180 km/h) | 95 mph (152 km/h) | 78 mph (125 km/h) |
| friction 0.5: wood on wood, dry and smooth, high [WH-FRIC] (slides) | 0.50 | 122 mph (197 km/h) | 104 mph (167 km/h) | 86 mph (138 km/h) |
| long crib, 4 layers (rocks) | 0.57 | 129 mph (207 km/h) | 110 mph (177 km/h) | 90 mph (145 km/h) |

- The weakest thing listed is the jack C1A standing free on its 4 in plate: tall, free-standing jacks rock before anything slides. A house on tall jacks alone is the case to avoid; cribs beside the jacks ([`cribs.md`](cribs.md)) carry the sideways load because they are wide.
- With cribs snug under the beams and jacks only lifting, the limit is friction: at a friction of 0.2, work up to 70 mph (112 km/h) in a town, 57 mph (92 km/h) on open ground.
- The whole house shares the push only if it moves as one: a beam line that is cut, or a wall lifted off its sill, has its own weight and its own share.

## Rakers for the push

Rakers on the side the wind blows toward, 4x4 at 45 degrees to a point 6 ft up ([`rakers.md`](rakers.md)), each holding the lesser of its rating and what its sole can take on the soil ([`soil.md`](../soil.md)). Count for 40 ft of eave wall with 1.5 on the push and no help from friction; the wind can come from either side, so the same count goes on both.

| soil | one raker holds | 30 mph | 40 mph | 50 mph | 60 mph | 70 mph | 80 mph | 90 mph |
|---|---|---|---|---|---|---|---|---|
| sand or gravelly soil (code value) | 1,505 lb (6.7 kN) | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
| clay or silt (code value) | 1,505 lb (6.7 kN) | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
| Houston upland clay, typical | 1,505 lb (6.7 kN) | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
| Houston upland clay, worst | 1,194 lb (5.3 kN) | 2 | 2 | 3 | 5 | 6 | 8 | 10 |
| Houston bayou or gully edge | 732 lb (3.3 kN) | 2 | 3 | 5 | 7 | 10 | 12 | 16 |

Gable ends on the worst Houston clay at 60 mph: 3 rakers an end.

## Use steps

1. Read the forecast gust, not the mean wind, each morning and before leaving the house on jacks overnight.
2. Keep cribs snug under every beam line within a shim of the beam at all times, so the house rests on wide supports if a jack rocks. Lift in small steps ([`lift_plan.md`](lift_plan.md)) and follow with the cribs.
3. Forecast gusts above the working figure for the supports in use (table above): stop lifting, bring the house down onto the cribs, wedge them tight.
4. Forecast gusts above the friction figure (70 mph (112 km/h) in a town): set rakers both sides and both ends in the count above before the wind arrives, or let the house down onto its piers.
5. A named storm or a severe thunderstorm watch: the house goes down onto piers or full cribbing with rakers; nobody works under it.
6. After any strong wind, check every crib and jack for having walked before lifting again.

## Checks

- Velocity pressure at 100 mph in a town by the formula: 12.5 psf (599 Pa); Kz from the formula 0.575 and 0.849 against the tabulated 0.57 and 0.85.
- Sum of the eave-wall push over 40 ft at 60 mph, 3,283 lb (14.6 kN), against the weight on that length, 35,840 lb (159.4 kN).

## Limits

- A static push from a code method meant for finished buildings; gust buffeting of a house that can rock, and wind under the raised floor, are not modeled.
- The roof pitch and the unit weights of the house are assumptions to be measured; the leeward coefficient is the largest in the table, so the gable-end push is a little high.
- Friction values are ranges from handbooks, not measured on these seats. Earthquake is not covered.
- Chain ties to pickets in the ground are on [`ties.md`](ties.md); pipe struts and deadmen are not covered.
