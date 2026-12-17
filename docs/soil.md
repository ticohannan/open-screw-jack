# What the ground allows: every tool on five soils

Written by `analysis/29_soil.py`. Each tool's rating on its own page is for its steel and wood. On soft ground the soil under its pad can give out first, so this page checks every piece that stands on the ground against five soils and gives the load that is usable on each. Use the code rows anywhere in North America where nothing is known about the soil; use the Houston rows for the Gulf Coast clay around the University of Houston and the McIlhenny house, and for any site whose soil is known to be as soft. A boring or a pocket penetrometer at the house replaces all of them.

## The soils

| soil | where it applies | allowable pressure under a pad | basis |
|---|---|---|---|
| sand or gravelly soil (code value) | North America | 2,000 psf (96 kPa) | IRC Table R401.4.1, presumptive |
| clay or silt (code value) | North America | 1,500 psf (72 kPa) | IRC Table R401.4.1, presumptive; the value the repo's pads are sized for |
| Houston upland clay, typical | Houston | 2,409 psf (115 kPa) | borings near the McIlhenny house and UH, weighted median; Su x 5.14 / 3, weakest band of the top 6 ft |
| Houston upland clay, worst | Houston | 1,086 psf (52 kPa) | 10th percentile of the upland clay; Su x 5.14 / 3, weakest band of the top 6 ft |
| Houston bayou or gully edge | Houston | 666 psf (32 kPa) | Brays and Buffalo Bayou and Kuhlman Gully low ground, 10th percentile; Su x 5.14 / 3, weakest band of the top 6 ft |

The code values are presumptive values for permanent footings [IRC-SOIL]. The Houston values are the undrained strength of the clay (the strength it has while a lift is made, before it can drain) times 5.14, divided by a factor of safety of 3, for the weakest band in the top 6 ft (1.8 m), from [`geotech.md`](geotech.md). The worst upland value is the 10th percentile of the lab tests: expect it after a wet spell, under a downspout, or over an old filled ditch.

## Loads

The McIlhenny house (`docs/mcilhenny.md`): 3,040 lb (13.5 kN) on one pier while the house is lifted evenly, 4,560 lb (20.3 kN) on the jack leading the lift, 6,080 lb (27.0 kN) when both neighbors are unloaded, and 5,980 lb (26.6 kN) on a pier in service with live load. A **bold** value below is one that does not reach the demand it is compared with.

## Pad size for a load

Side of a square pad, in (mm), that keeps the soil at its allowable value. The McIlhenny demands first, then round loads for other houses.

| soil | lift (3.0k lb) | turn (4.6k lb) | braced (6.1k lb) | service (6.0k lb) | 2.0k lb | 4.0k lb | 6.0k lb | 8.0k lb |
|---|---|---|---|---|---|---|---|---|
| sand or gravelly soil (code value) | 15 (376) | 18 (460) | 21 (531) | 21 (527) | 12 (305) | 17 (431) | 21 (528) | 24 (610) |
| clay or silt (code value) | 17 (434) | 21 (531) | 24 (614) | 24 (609) | 14 (352) | 20 (498) | 24 (610) | 28 (704) |
| Houston upland clay, typical | 13 (342) | 17 (419) | 19 (484) | 19 (480) | 11 (278) | 15 (393) | 19 (481) | 22 (555) |
| Houston upland clay, worst | 20 (510) | 25 (625) | 28 (721) | 28 (715) | 16 (414) | 23 (585) | 28 (717) | 33 (827) |
| Houston bayou or gully edge | 26 (651) | 31 (797) | 36 (921) | 36 (913) | 21 (528) | 29 (747) | 36 (915) | 42 (1056) |

A board laid flat spreads load only so far past the piece above it (`osj/house.py`), so a bigger pad needs more layers, not just longer boards; the site kit's pads are built that way ([`site_kit.md`](site_kit.md)).

## Jack pads, crib bases and shore feet

Load the ground allows under each, in lb (k = 1,000 lb = 4.45 kN). The tool's own rating is in the second column where it has one; the usable load is the lower of the two. Compared with the braced demand, 6,080 lb (27.0 kN), or with the tool's own rating where that is lower.

| item | own rating | sand or gravelly soil (code value) | clay or silt (code value) | Houston upland clay, typical | Houston upland clay, worst | Houston bayou or gully edge |
|---|---|---|---|---|---|---|
| X1 on pad A |  | **3.3k** | **2.5k** | **3.9k** | **1.8k** | **1.1k** |
| X1 on pad B |  | 8.4k | 6.3k | 10.1k | **4.6k** | **2.8k** |
| X1 on pad C |  | 11.2k | 8.4k | 13.5k | 6.1k | **3.7k** |
| X2 on pad A |  | **3.5k** | **2.7k** | **4.3k** | **1.9k** | **1.2k** |
| X2 on pad B |  | 8.3k | 6.3k | 10.0k | **4.5k** | **2.8k** |
| X2 on pad C |  | 11.2k | 8.4k | 13.4k | **6.1k** | **3.7k** |
| short crib (base 2 x 2x12 x 18 in) | 18.5k | **5.6k** | **4.2k** | 6.8k | **3.1k** | **1.9k** |
| long crib (base 2 x 2x12 x 24 in) | 18.5k | 7.5k | **5.6k** | 9.0k | **4.1k** | **2.5k** |
| shore foot (4x4) on pad A | 4.0k | **3.2k** | **2.4k** | **3.9k** | **1.8k** | **1.1k** |
| shore foot (4x4) on pad B | 4.0k | 8.4k | 6.3k | 10.2k | 4.6k | **2.8k** |
| shore foot (4x4) on pad C | 4.0k | 11.2k | 8.4k | 13.6k | 6.1k | **3.7k** |

The shore's rating is its strongest length (`docs/tools/shores.md`); shorter shores are rated higher than the ground under pad A allows on every soil.

## Toe-jack carriage

The carriage's resultant sits under the toe, in front of the base plate's center, so the pad bears on a shortened length (Meyerhof's effective area, length less twice the offset). Three pads: the light pad of two 2x8 the use steps name for firm ground, and the site kit's pads B and C laid with their top boards along the base plate. Usable = the lower of the carriage's rating and the ground. The last three columns name the lightest pad that reaches each McIlhenny demand.

| build | soil | carriage rating | ground, 2x8 pad | ground, pad B | ground, pad C | usable on the light pad | usable on the best pad | lift | turn | braced |
|---|---|---|---|---|---|---|---|---|---|---|
| TJ4 | sand or gravelly soil (code value) | 5.7k | 3.4k | 5.8k | 9.0k | **3.4k** | 5.7k | the 2x8 pad | pad B | carriage too weak |
| TJ4 | clay or silt (code value) | 5.7k | 2.6k | 4.3k | 6.8k | **2.6k** | 5.7k | pad B | pad C | carriage too weak |
| TJ4 | Houston upland clay, typical | 5.7k | 4.1k | 7.0k | 10.9k | **4.1k** | 5.7k | the 2x8 pad | pad B | carriage too weak |
| TJ4 | Houston upland clay, worst | 5.7k | 1.9k | 3.1k | 4.9k | **1.9k** | 4.9k | pad B | pad C | carriage too weak |
| TJ4 | Houston bayou or gully edge | 5.7k | 1.1k | 1.9k | 3.0k | **1.1k** | **3.0k** | none in the kit | none in the kit | carriage too weak |
| TJ12 | sand or gravelly soil (code value) | 5.8k | 3.0k | 5.1k | 8.4k | **3.0k** | **5.8k** | pad B | pad B | carriage too weak |
| TJ12 | clay or silt (code value) | 5.8k | 2.3k | 3.8k | 6.3k | **2.3k** | **5.8k** | pad B | pad C | carriage too weak |
| TJ12 | Houston upland clay, typical | 5.8k | 3.6k | 6.1k | 10.2k | **3.6k** | **5.8k** | the 2x8 pad | pad B | carriage too weak |
| TJ12 | Houston upland clay, worst | 5.8k | 1.6k | 2.7k | 4.6k | **1.6k** | **4.6k** | pad C | pad C | carriage too weak |
| TJ12 | Houston bayou or gully edge | 5.8k | 1.0k | 1.7k | 2.8k | **1.0k** | **2.8k** | none in the kit | none in the kit | carriage too weak |

On code clay and firmer the carriage's own rating governs once it stands on pad C. On the worst Houston clay the ground or the carriage governs: TJ4 4,909 lb (21.8 kN), TJ12 4,580 lb (20.4 kN) on pad C. There, a carriage leading a lift needs a pad larger than the kit's, or the lift is shared by more jacks so each carries less.

## Raker soles

A raker pushes the wall sideways and presses its sole into the ground with the same force times the tangent of its angle. The sole (a 4x4 laid flat) spreads that along its grain. Horizontal push (lb) the ground allows under the sole, against the raker's own limit (`docs/tools/rakers.md`).

| height | angle | raker's own limit | set by | sand or gravelly soil (code value) | clay or silt (code value) | Houston upland clay, typical | Houston upland clay, worst | Houston bayou or gully edge |
|---|---|---|---|---|---|---|---|---|
| 4 ft | 60 deg | 1.0k | wall plate's nails to the stud | 1.2k | **0.9k** | 1.5k | **0.7k** | **0.4k** |
| 4 ft | 45 deg | 1.5k | bottom cleat's nails | 2.2k | 1.6k | 2.6k | **1.2k** | **0.7k** |
| 6 ft | 60 deg | 1.2k | top cleat's nails | 1.2k | **0.9k** | 1.5k | **0.7k** | **0.4k** |
| 6 ft | 45 deg | 1.5k | bottom cleat's nails | 2.2k | 1.6k | 2.6k | **1.2k** | **0.7k** |
| 8 ft | 60 deg | 1.2k | top cleat's nails | 1.2k | **0.9k** | 1.5k | **0.7k** | **0.4k** |
| 8 ft | 45 deg | 1.5k | bottom cleat's nails | 2.2k | 1.6k | 2.6k | **1.2k** | **0.7k** |

Bold: the ground holds less than the raker. A second 4x4 sole beside the first, or a 2x12 under it, doubles or triples the bearing.

## Piers on soft ground

- **Elastic give of the clay does not move the load much.** A pier taken out and replaced by a screw jack on pad C, its neighbors on pad A or B, the beam a 4x6 on piers at 8 ft carrying 3,040 lb (13.5 kN) a pier: on every clay the neighbors settle 0.0003 to 0.0041 in as the pier's load reaches them, and the jack takes 2,967 lb (13.2 kN) to 3,056 lb (13.6 kN) while holding. Turning it up 1/4 in takes it to 3,222 lb (14.3 kN) to 3,327 lb (14.8 kN), under the 4,560 lb (20.3 kN) the leading jack is sized for (a short-term, elastic figure: the clay as a spring, E = 300 x its strength, `osj/settle.py`, table `soil_neighbors.csv`).
- **A neighbor can sink under a lift when its pad is too small.** Lifting one pier unloads it onto its neighbors. On soft clay a neighbor's pad that holds its service load of 5,980 lb (26.6 kN) needs to be 28 in square on the worst Houston clay (24 in at the code value for clay). Look at the neighbors' pads before lifting. Where they are smaller than that, plan the lift on the braced demand (both neighbors unloaded) from the start, and put a jack or a crib under each neighbor before lifting.
- **A new pier needs a pad sized for the soil, not for the code.** 5,980 lb (26.6 kN) needs 28 in square on the worst Houston clay and 36 in near a bayou or gully. Pad C of the kit is 36 x 22-1/2 in.
- **The clay moves with water, whatever the load.** Near UH the measured potential vertical rise of the top 10 ft (3.0 m) is 2.8 to 4.8 in [TXDOT-SH35], and trees have pulled the ground down 7 to 8 in under shallow foundations in Houston [TAND-2008]. A level set today will not be level next season: re-check after a wet spell and after a dry one, and leave screw jacks with stroke to spare.
- **Water at a pad undoes it.** Keep roof water away from every pad and pier; some of the clay near UH is dispersive and washes out ([`geotech.md`](geotech.md)).

## Pads on clay: solid model

Case f22 (`analysis/03_solid_fea.py`) puts each kit pad under a jack's base plate on a block of clay (undrained: elastic, then plastic at the clay's shear strength), layers and ground in contact so they can part, and loads it until the plate has settled 10 % of the pad's width. The model's allowable is that load over 3; the kit's figure is the soil case's pressure on the kit's footprint. A ratio above 1 means the boards spread the load farther on this clay than the kit assumes.

At the finest finished mesh of each pad and soil the ratio is pad A 1.29 to 1.31; pad B 1.09 to 1.11; pad C 1.07 to 1.08 on every soil: the clay's strength enters the model and the kit's figure alike, so the ratio belongs to the pad. The kit figures are kept; they are on the safe side on every soil. The ratio falls as the mesh is refined (table), so the finest mesh is the one to read.

The clay's stiffness is taken as 300 times its undrained strength, the stiff end of the 100 to 300 that [EU-SU] gives for clays as plastic as Houston's. Runs beside it: pad B, hou_worst, E = 150 x strength: ultimate 0.98 and settlement at the kit figure 1.61 times the 300 run; pad B, hou_worst, E = 600 x strength: ultimate 1.00 and settlement at the kit figure 0.65 times the 300 run; pad C, hou_worst, E = 150 x strength: ultimate 0.95 and settlement at the kit figure 1.62 times the 300 run; pad C, hou_worst, E = 600 x strength: ultimate 1.00 and settlement at the kit figure 0.64 times the 300 run. The stiffness sets how far a pad sinks, not what it holds: read the settlements below as the low end; at 150 x strength they are about 1.6 times larger.

| pad | soil | E / strength | mesh, in | nodes | ultimate, lb | how | model allowable | kit figure | ratio | settlement at the kit figure, in |
|---|---|---|---|---|---|---|---|---|---|---|
| A | clay | 300 | 0.5 | 62,151 | 9,503 | settlement 10 % of width | 3,168 | 2,459 | 1.29 | 0.070 |
| A | clay | 300 | 0.75 | 21,878 | 10,010 | settlement 10 % of width | 3,337 | 2,459 | 1.36 | 0.070 |
| A | hou_bayou | 300 | 0.5 | 62,151 | 4,224 | settlement 10 % of width | 1,408 | 1,092 | 1.29 | 0.056 |
| A | hou_bayou | 300 | 0.75 | 21,878 | 4,499 | settlement 10 % of width | 1,500 | 1,092 | 1.37 | 0.056 |
| A | hou_typ | 300 | 0.5 | 62,151 | 15,257 | settlement 10 % of width | 5,086 | 3,950 | 1.29 | 0.082 |
| A | hou_typ | 300 | 0.75 | 21,878 | 15,641 | settlement 10 % of width | 5,214 | 3,950 | 1.32 | 0.082 |
| A | hou_worst | 300 | 0.5 | 62,151 | 7,007 | settlement 10 % of width | 2,336 | 1,780 | 1.31 | 0.063 |
| A | hou_worst | 300 | 0.75 | 21,878 | 7,333 | settlement 10 % of width | 2,444 | 1,780 | 1.37 | 0.064 |
| A | hou_worst | 300 | 1 | 11,118 | 7,466 | settlement 10 % of width | 2,489 | 1,780 | 1.40 | 0.063 |
| B | clay | 300 | 0.5 | 173,035 | 20,629 | settlement 10 % of width | 6,876 | 6,295 | 1.09 | 0.131 |
| B | clay | 300 | 0.75 | 54,337 | 21,785 | settlement 10 % of width | 7,262 | 6,295 | 1.15 | 0.132 |
| B | hou_bayou | 300 | 0.5 | 173,035 | 9,275 | settlement 10 % of width | 3,092 | 2,796 | 1.11 | 0.100 |
| B | hou_bayou | 300 | 0.75 | 54,337 | 9,543 | settlement 10 % of width | 3,181 | 2,796 | 1.14 | 0.101 |
| B | hou_typ | 300 | 0.5 | 173,035 | 32,928 | settlement 10 % of width | 10,976 | 10,111 | 1.09 | 0.158 |
| B | hou_typ | 300 | 0.75 | 54,337 | 34,354 | settlement 10 % of width | 11,451 | 10,111 | 1.13 | 0.160 |
| B | hou_worst | 150 | 0.75 | 54,337 | 15,469 | settlement 10 % of width | 5,156 | 4,556 | 1.13 | 0.189 |
| B | hou_worst | 300 | 0.5 | 173,035 | 14,999 | settlement 10 % of width | 5,000 | 4,556 | 1.10 | 0.117 |
| B | hou_worst | 300 | 0.75 | 54,337 | 15,766 or more (stopped at the time limit) | last converged load (lower bound) | 5,255 | 4,556 | 1.15 | 0.118 |
| B | hou_worst | 300 | 1 | 28,001 | 15,929 | settlement 10 % of width | 5,310 | 4,556 | 1.17 | 0.120 |
| B | hou_worst | 600 | 0.75 | 54,337 | 15,776 | settlement 10 % of width | 5,259 | 4,556 | 1.15 | 0.076 |
| C | clay | 300 | 0.5 | 285,140 | 27,043 | settlement 10 % of width | 9,014 | 8,405 | 1.07 | 0.162 |
| C | clay | 300 | 0.75 | 89,521 | 29,046 or more (stopped at the time limit) | last converged load (lower bound) | 9,682 | 8,405 | 1.15 | 0.163 |
| C | hou_bayou | 300 | 0.5 | 285,140 | 12,063 | settlement 10 % of width | 4,021 | 3,732 | 1.08 | 0.125 |
| C | hou_bayou | 300 | 0.75 | 89,521 | 12,658 | settlement 10 % of width | 4,219 | 3,732 | 1.13 | 0.126 |
| C | hou_typ | 300 | 0.5 | 285,140 | 43,605 | settlement 10 % of width | 14,535 | 13,499 | 1.08 | 0.193 |
| C | hou_typ | 300 | 0.75 | 89,521 | 45,830 | settlement 10 % of width | 15,277 | 13,499 | 1.13 | 0.196 |
| C | hou_worst | 150 | 0.75 | 89,521 | 20,067 | settlement 10 % of width | 6,689 | 6,083 | 1.10 | 0.237 |
| C | hou_worst | 300 | 0.5 | 285,140 | 19,750 | settlement 10 % of width | 6,583 | 6,083 | 1.08 | 0.145 |
| C | hou_worst | 300 | 0.75 | 89,521 | 21,022 or more (stopped at the time limit) | last converged load (lower bound) | 7,007 | 6,083 | 1.15 | 0.146 |
| C | hou_worst | 300 | 1 | 42,855 | 21,063 | settlement 10 % of width | 7,021 | 6,083 | 1.15 | 0.147 |
| C | hou_worst | 600 | 0.75 | 89,521 | 21,022 or more (stopped at the time limit) | last converged load (lower bound) | 7,007 | 6,083 | 1.15 | 0.094 |

Method: solid FE, CalculiX, quadratic tetrahedra, meshes as listed; compared with the kit's hand figure (the soil case's pressure on the kit's footprint) by the ratio column.

## Method and limits

- Hand checks. Pressure taken uniform over the bearing area; an off-center load over the area less twice its offset. A board spreads load along its grain as far as `osj/house.py` allows at the code clay value (more on softer soil, so the figures here are on the low side) and across its full width.
- The Houston values are short-term (undrained) with a factor of safety of 3; they are screening values from borings 1 to 3 mi away, not a test at the house.
- Not covered: frost depth (none in Houston; elsewhere a pad on frozen ground can lose its bearing at the thaw), slopes, and the long-term creep of a temporary pad left in place.
