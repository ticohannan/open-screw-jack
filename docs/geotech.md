# Site soil near the McIlhenny house (Scott St at I-45, Houston)

Written by `analysis/28_geotech.py` from the public TxDOT borings in `data/geotech/`. Screening level: no boring was drilled at the house. The numbers are what nearby logs show, set out so a pier-and-beam repair can be planned for the bad case, not the average one. Old houses on undisturbed ground are assumed, so logs from 1977 to 2022 are all treated as describing the same ground.

![Map of borings](../results/figs/geotech_map.png)

Interactive map: [`docs/geotech/map.html`](geotech/map.html) (open in a browser; tiles from OpenStreetMap). Reference point: Scott St at I-45 (McIlhenny house area), 29.7365, -95.3460 [OSM-NOM].

## What the data are

| report | tag | year | borings or pages | distance from the site | how it was read |
|---|---|---|---|---|---|
| [Spur 5 (SH 35) Phase 1, Griggs Rd to IH 45/Spur 5](https://ftp.dot.state.tx.us/pub/txdot-info/pbqna/prod/A00077869/FM00000019399/G157-19%20Final%20R1%20SH35%20Geotechnical%20Report.pdf) | [TXDOT-SH35] | 2022 | 54 borings | 1.0 mi (1.6 km) to 3.0 mi (4.9 km) | all 54 logs from the text layer (tools/geotech_extract_sh35.py); text sections read |
| [SH 288 Ramp A and frontage road at MacGregor, Ramp B at Holcombe](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-086-macgregor-holcombe.pdf) | [TXDOT-086] | 2008 | 8 borings | 2.3 mi (3.6 km) to 2.6 mi (4.2 km) | all 8 logs read from the scans |
| [SH 288 at IH 610 South Loop (Ramp 2 retaining walls)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-085-i-610.pdf) | [TXDOT-085] | 2007 | 2 borings | 4.3 mi (6.8 km) | both logs read from the scans |
| [SH 288 at Bowling Green (pumphouse)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-046-bowling-green.pdf) | [TXDOT-046] | 1987 | 7 pages | not located | the log read from the scan; not on the map |
| [SH 288 Airport Blvd overpass](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-027-airport.pdf) | [TXDOT-027] | 1983 | 27 pages | 6.9 mi (11.1 km) | both FAST printouts read from the scans; plotted logs not transcribed |
| [SH 288 Orem Rd overpass](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-027-orem.pdf) | [TXDOT-027] | 1983 | 28 pages | 7.9 mi (12.8 km) | one FAST printout read from the scan; plotted logs not transcribed |
| [Almeda-Holmes grade separation (McClelland report HO77-150)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-studies/geotech-study-csj-0598-01-036-almeda-holmes.pdf) | [MCC-1977] | 1977 | 65 pages | 5.4 mi (8.7 km) | report text read; 31 plotted logs not transcribed |
| [Almeda-Holmes and Bellfort (same study)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-studies/geotech-study-csj-0598-01-036-almeda-holmes-bellfort.pdf) | [MCC-1977] | 1977 | 35 pages | same site | report text read; plotted logs not transcribed |
| [SH 288 bridge at Sims Bayou (1995 memo with older drilling reports)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-012-sims-bayou.pdf) | [TXDOT-012] | 1995 | 20 pages | 5.6 mi (9.1 km) | scanned typed forms; not transcribed |
| [SH 288 Reed Rd overpass drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-reed.pdf) | [THD-1970] | 1970 | 17 pages | 5.9 mi (9.5 km) | typed forms; one page sampled; not transcribed |
| [SH 288 Bellfort drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-bellfort.pdf) | [THD-1970] | about 1970 (date not read) | 18 pages | 5.3 mi (8.6 km) | typed forms; not transcribed |
| [SH 288 Airport Blvd drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-airport.pdf) | [THD-1970] | about 1970 (date not read) | 18 pages | 6.9 mi (11.1 km) | typed forms; not transcribed |
| [SH 288 Orem drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-orem.pdf) | [THD-1970] | about 1970 (date not read) | 16 pages | 7.9 mi (12.8 km) | typed forms; not transcribed |
| [SH 288 Almeda-Genoa drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-almeda-genoa.pdf) | [THD-1970] | 1970 | 14 pages | 8.8 mi (14.2 km) | typed forms; not transcribed |
| [SH 288 Clear Creek drilling reports](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/drilling-reports/drilling-report-csj-0598-01-clear-creek.pdf) | [THD-1970] | about 1970 (date not read) | 10 pages | 10.6 mi (17.0 km) | typed forms; not transcribed |

In all, 68 borings with 927 sample lines are in `results/tables/geotech_samples.csv` (760 from the SH 35 text layer, 167 read from scans). Every boring with a location is in `results/tables/geotech_borings.csv`.

## Which logs stand for the house

- **Nearest and most like the site:** the north end of the Spur 5 (SH 35) borings, beside the University of Houston, 1.0 mi (1.6 km) to 1.5 mi (2.4 km) south-east of Scott St at I-45: 10 borings on natural ground about El 36-38 ft (11-12 m), 2 ft (0.6 m) of fill or less. Same Beaumont clay, same flat upland between Buffalo and Brays Bayous.
- **Upland farther away:** the rest of the SH 35 line (2-3 mi), SH 288 at MacGregor and Holcombe off the bayou banks, and SH 288 from IH 610 south (4-10 mi). Weighted by 1/d^2 so the far ones count little.
- **Bayou banks and low ground (worst setting):** the riprap-slope borings on Brays Bayou at SH 288 and the SH 35 borings in the Brays Bayou and Kuhlman Gully low ground (below El 33 ft (10.1 m)). A house on a gully edge, a filled ditch or an old channel should be read against these.
- **Fill:** highway embankments. Not like an old house lot, except that inner-city lots also carry old fill (the SH 35 logs show 0-2 ft (0-0.6 m) of fat clay fill with roots, gravel, shell and asphalt at the surface).

## Expected soil under an old pier-and-beam house at Scott St / I-45

Typical = weighted median of upland samples. Worst = the worse of the nearest group and the weighted upland group: 90th percentile for PI and LL, 10th percentile for strength, 10th and 90th percentiles for moisture. Samples inside fill are left out. Strength is half the UC or UU deviator stress (lab tests only). The pocket penetrometer (half its reading in the last column) read about twice the lab strength on the same samples near the site, so it is not used for the worst case.

| depth | LL typical / worst (%) | PI typical / worst (%) | moisture dry / typical / wet (%) | Su typical | Su worst | Su, pocket penetrometer | samples near / upland |
|---|---|---|---|---|---|---|---|
| 0-3 ft (0.0-0.9 m) | 76 / 87 | 54 / 63 | 19 / 29 / 37 | 2,691 psf (129 kPa) | 1,728 psf (83 kPa) | 2,500 psf (120 kPa) | 10 / 47 |
| 3-6 ft (0.9-1.8 m) | 72 / 88 | 52 / 60 | 22 / 30 / 36 | 1,332 psf (64 kPa) | 634 psf (30 kPa) | 2,472 psf (118 kPa) | 10 / 40 |
| 6-10 ft (1.8-3.0 m) | 53 / 74 | 36 / 51 | 18 / 31 / 38 | 2,010 psf (96 kPa) | 995 psf (48 kPa) | 2,880 psf (138 kPa) | 10 / 48 |
| 10-15 ft (3.0-4.6 m) | 70 / 83 | 45 / 50 | 15 / 21 / 33 | 1,550 psf (74 kPa) | 619 psf (30 kPa) | 4,000 psf (192 kPa) | 4 / 47 |
| 15-20 ft (4.6-6.1 m) | 67 / 79 | 42 / 56 | 16 / 26 / 28 | 1,613 psf (77 kPa) | 1,373 psf (66 kPa) | 4,135 psf (198 kPa) | 4 / 50 |
| 20-30 ft (6.1-9.1 m) | 31 / 76 | 18 / 50 | 15 / 22 / 27 | 1,832 psf (88 kPa) | 994 psf (48 kPa) | 4,000 psf (192 kPa) | 7 / 71 |

Table: `results/tables/geotech_expected_profile.csv`; every group and band: `results/tables/geotech_profile_groups.csv`.

![Depth profiles](../results/figs/geotech_profiles.png)

### What it means for piers and pads

- **The clay is fat and very expansive at pier depth.** Near the site the top 10 ft (3.0 m) is fat clay (CH) with PI 49 to 62 [TXDOT-SH35]. Block piers on pads a foot or two down sit wholly in the active zone: about 10 ft (3.0 m) in Greater Houston by the SH 35 report, deeper next to trees [TXDOT-SH35]; 8 to 12 ft (2.4-3.7 m) at four Houston sites, the deeper value after the 2011 drought [TAND-2012]; 15 to 20 ft (4.6-6.1 m) under large trees [TAND-2008].
- **Heave measured beside the UH campus:** a PVR of 2.8 to 4.8 in (71-122 mm) for the top 10 ft (3.0 m) at in-situ moisture (Tex-124-E), where the clay was wet and a frontage road had heaved and cracked [TXDOT-SH35]. The report says the soils under the neighboring UH East Parking Garage are very similar but drier. Drier clay has more swell left in it, so this range is not an upper bound for a dry yard.
- **Shrinkage is the other half.** Moisture in the near-surface clay runs from 19% dry to 37% wet in the top 3 ft (0.9 m). Trees took 7 to 8 in (178-203 mm) of ground settlement under shallow foundations at two Houston sites [TAND-2008] (reached 25 to 40 ft beyond the drip line).
- **Pad bearing, worst case.** The weakest upland clay in the top 6 ft (1.8 m), where pads and their pressure bulbs sit, has Su = 634 psf (30 kPa) (10th percentile of lab tests; the weakest are B-2, B-3 at about 6 ft (1.8 m), 1.2 mi (1.9 km) from the site). With Nc = 5.14 and a factor of safety of 3, a pad on it is allowed 1,086 psf (52 kPa); typical clay there gives 2,282 psf (109 kPa). The repo's pads are sized for the presumptive 1,500 psf (72 kPa) (`osj/house.py`, `docs/site_kit.md`). That is above the worst-case allowable here: a pad sized to it can bed into wet clay. Size pads for the worst value, or measure the soil at the house.
- **Bayou banks are much worse.** On the Brays Bayou riprap slopes and in the bayou low ground the 10th-percentile Su in the top 3 ft (0.9 m) is 360 psf (17 kPa) (allowable 617 psf (30 kPa)); moisture reaches 52% and PI 69 above 30 ft (9.1 m), with Su as low as 144 psf (7 kPa) [TXDOT-086] [TXDOT-SH35]. A pier near a bayou, gully or filled ditch needs a site test.
- **Dispersive clay near the surface.** B-48 at 4-6 ft (1.2-1.8 m), fat clay tested 51.82% dispersion (dispersive) and B-10, B-47, B-49, B-50 37.95 to 47.31% (intermediately dispersive) [TXDOT-SH35]: roof water dumped at a pier can wash it out from under the pad.
- **Settlement under a house load is small.** The clay is overconsolidated by drying (OCR 3.4 to 11.4, preconsolidation 2 to 5.8 tsf (192-555 kPa)) [TXDOT-SH35], far above what a single-story house puts on it. Movement comes from water, not from load.
- **Slickensides.** Most fat clay strata in the logs are slickensided. Expect the clay to break along polished planes in a hole and in a cut; underreams over 8 ft (2.4 m) may slough and cave in the slickensided clay [MCC-1977].

### Groundwater

Near the site the water table was deep when these holes were drilled (upland borings, reading 10-15 minutes after drilling): B-2 20.8 ft (6.3 m); B-3 21.1 ft (6.4 m); B-7 21.2 ft (6.5 m) [TXDOT-SH35]. B-1 dry to 25 ft (7.6 m); B-56, B-55, B-54, B-53, B-52, B-51 dry to 10 ft (3.0 m). Piezometers on the SH 35 line read 17-24.7 ft (5.2-7.5 m) (4/2020 and 1/2022; both dry on 4/4/2022) [TXDOT-SH35]; AB-1 at North MacGregor read 27.25 ft (8.3 m) [TXDOT-086]. Other readings were shallower: about 7 ft (2.1 m) on the UH campus (February 1979 (rainy season)) [MAHAR-1980], 9 ft (2.7 m) in the clay at Almeda-Holmes in 1977 [MCC-1977], 11.8 ft (3.6 m) at IH 610 in December 2007 [TXDOT-085]. Plan for perched water in the clay in a wet season even where the table is deep. All readings: `results/tables/geotech_groundwater.csv`.

## Reported values used on this page

| source | where | item | range | unit | metric | note |
|---|---|---|---|---|---|---|
| [TXDOT-SH35] | SH 35 SB frontage road north of University Dr, beside the UH East Parking Garage (B-51 to B-56) | PI of the top 10 ft (3.0 m) | 49 to 62 | % |  | fat clay (CH); very high expansive potential |
| [TXDOT-SH35] | same | moisture content of the top 10 ft (3.0 m) | 29 to 39 | % |  | wet of the plastic limit, a swelled state |
| [TXDOT-SH35] | same | PVR, top 10 ft (3.0 m), in-situ moisture (Tex-124-E) | 2.8 to 4.8 | in | 71-122 mm | frontage road pavement heaved and cracked |
| [TXDOT-SH35] | same | excavate and replace to bring PVR to 2.0 in (51 mm) | 2.5 to 5 | ft | 0.8-1.5 m | select fill or lime-stabilized clay |
| [TXDOT-SH35] | Greater Houston (the report's statement) | seasonal moisture active zone | 10 | ft | 3.0 m | deeper next to trees with deep roots |
| [TXDOT-SH35] | all 54 borings | liquid limit | 20 to 90 | % |  |  |
| [TXDOT-SH35] | all 54 borings | plasticity index | 4 to 63 | % |  |  |
| [TXDOT-SH35] | 10 consolidation tests 7-30 ft (2.1-9.1 m) | overconsolidation ratio | 3.4 to 11.4 | - |  | overconsolidated by desiccation |
| [TXDOT-SH35] | 10 consolidation tests 7-30 ft (2.1-9.1 m) | preconsolidation pressure | 2 to 5.8 | tsf | 192-555 kPa |  |
| [TXDOT-SH35] | 12 CU triaxial tests 7-20 ft (2.1-6.1 m) | effective cohesion c' | 70 to 630 | psf | 3-30 kPa |  |
| [TXDOT-SH35] | 12 CU triaxial tests 7-20 ft (2.1-6.1 m) | effective friction angle | 10.9 to 34.6 | deg |  | fat clays 10.9 to 23.7 |
| [TXDOT-SH35] | B-48 at 4-6 ft (1.2-1.8 m), fat clay | double hydrometer dispersion | 51.82 | % |  | dispersive (over 50) |
| [TXDOT-SH35] | B-10, B-47, B-49, B-50 | double hydrometer dispersion | 37.95 to 47.31 | % |  | intermediately dispersive |
| [TXDOT-SH35] | PZ-1 (B-7) and PZ-3 (B-24) | piezometer water depth | 23.4 to 24.7 | ft | 7.1-7.5 m | 4/2020 and 1/2022; both dry on 4/4/2022 |
| [TXDOT-SH35] | PZ-2 (B-50) | piezometer water depth | 17 to 18.6 | ft | 5.2-5.7 m | 2/2022 and 3/2022 |
| [TXDOT-086] | AB-1 piezometer | water depth | 27.25 | ft | 8.3 m | 5/9/2008 and 7/31/2008 |
| [MCC-1977] | Almeda-Holmes | liquid limit | 48 to 95 | % |  | stiff to very stiff, randomly slickensided clays |
| [MCC-1977] | Almeda-Holmes | plastic limit | 15 to 36 | % |  | moisture contents generally near the plastic limit |
| [MCC-1977] | Almeda-Holmes | cohesive shear strength (lower bound) | 1000 | psf | 48 kPa | "in excess of 1000 psf" |
| [MCC-1977] | Almeda-Holmes | groundwater in the upper clays | 9 | ft | 2.7 m | average of open boreholes; piezometer 1 on 9/2/1977 |
| [MCC-1977] | Almeda-Holmes | groundwater in the buried sand | 18 | ft | 5.5 m | piezometer 2 on 9/2/1977 |
| [MCC-1977] | Almeda-Holmes | allowable net bearing of footings and underreams | 2500 to 6300 | psf | 120-302 kPa | underreams over 8 ft (2.4 m) may slough and cave in the slickensided clay |
| [MAHAR-1980] | UH main campus test site | stabilized water depth | 7 | ft | 2.1 m | February 1979 (rainy season) |
| [MAHAR-1980] | UH main campus, 0-8 ft (0-2.4 m) | plasticity index | 20 to 44 | % |  | stiff to hard clay, roots to 3-6 ft |
| [MAHAR-1980] | UH main campus, 12-26 ft (3.7-7.9 m) | plasticity index | 40 to 55 | % |  | slickensided red and gray clay |
| [MAHAR-1980] | UH main campus, 0-8 ft (0-2.4 m) | lab cohesion | 0.8 to 1.4 | tsf | 77-134 kPa |  |
| [TAND-2012] | 4 Houston sites | active zone depth before and after the 2011 drought | 8 to 12 | ft | 2.4-3.7 m | about 2 ft deeper after the drought |
| [TAND-2012] | SW Houston, worst of 4 sites | volumetric swell in the top 10 ft (3.0 m) | 10 to 15 | % |  | LL 51-95, PI 36-74 |
| [TAND-2008] | two Houston sites (one on Loop 610 South near the Astrodome) | ground settlement under shallow foundations from tree moisture demand | 7 to 8 | in | 178-203 mm | reached 25 to 40 ft beyond the drip line |
| [TAND-2008] | Houston | depth of moisture change near large trees | 15 to 20 | ft | 4.6-6.1 m | water table 15-25 ft (was 5-15 ft in the late 1970s) |

## Method and limits

- Method level: transcription and statistics; no model. SH 35 sample depths come from the log's depth ticks and are good to about 1 ft (0.3 m). Values read from scans were read by eye from 200 dpi images; a misread digit is possible. Pocket penetrometer readings of 4.5+ tsf (431+ kPa) are lower bounds.
- Locations: SH 35 and SH 288 (2007-2009) borings from their survey coordinates; Almeda-Holmes from NAD27 coordinates read by OCR; the 1983 SH 288 holes and the 1970s reports from the cross street only (to about 0.2-0.5 mi (0.3-0.8 km)). The Bowling Green log is not located and is not on the map.
- Not transcribed: the 31 plotted logs of the 1977 Almeda-Holmes study and the 1970s typed drilling reports (Reed, Bellfort, Airport, Orem, Almeda-Genoa, Clear Creek, Sims Bayou). They are 5 to 10 mi (8-16 km) from the site; their report-level values are in the table above.
- The interpolation weights distance only. Bayous, old channels and fills change the soil over a few hundred feet; a boring on the lot is the only way to know.
- Strength is undrained. The clay's long-term (drained) strength is lower: c' 70 to 630 psf (3-30 kPa), phi' 10.9 to 34.6 degrees [TXDOT-SH35].

Where more free data is, and which files to fetch: [`data/geotech/README.md`](../data/geotech/README.md).
