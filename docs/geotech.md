# Site soil near the McIlhenny house (Scott St at I-45, Houston)

Written by `analysis/28_geotech.py` from the public TxDOT borings in `data/geotech/`. Screening level: no boring was drilled at the house. The numbers are what nearby logs show, set out so a pier-and-beam repair can be planned for the bad case, not the average one. Old houses on undisturbed ground are assumed, so logs from 1969 to 2023 are all treated as describing the same ground.

![Map of borings](../results/figs/geotech_map.png)

Interactive map: [`docs/geotech/map.html`](geotech/map.html) (open in a browser; tiles from OpenStreetMap). Reference point: Scott St at I-45 (McIlhenny house area), 29.7365, -95.3460 [OSM-NOM].

## What the data are

| report | tag | year | borings or pages | distance from the site | how it was read |
|---|---|---|---|---|---|
| [Spur 5 (SH 35) Phase 1, Griggs Rd to IH 45/Spur 5](https://ftp.dot.state.tx.us/pub/txdot-info/pbqna/prod/A00077869/FM00000019399/G157-19%20Final%20R1%20SH35%20Geotechnical%20Report.pdf) | [TXDOT-SH35] | 2022 | 54 borings | 1.0 mi (1.6 km) to 3.0 mi (4.9 km) | all 54 logs from the text layer (tools/geotech_extract_sh35.py); text sections read |
| [SH 288 Ramp A and frontage road at MacGregor, Ramp B at Holcombe](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-086-macgregor-holcombe.pdf) | [TXDOT-086] | 2008 | 8 borings | 2.3 mi (3.6 km) to 2.6 mi (4.2 km) | all 8 logs read from the scans |
| [SH 288 at IH 610 South Loop (Ramp 2 retaining walls)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-085-i-610.pdf) | [TXDOT-085] | 2007 | 2 borings | 4.3 mi (6.8 km) | both logs read from the scans |
| [SH 288 at Bowling Green (pumphouse)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/geotechnical-analyses/geotech-csj-0598-01-046-bowling-green.pdf) | [TXDOT-046] | 1987 | 7 pages | not located | the log read from the scan |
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
| [SH 288 Yellowstone to South MacGregor as-built plans (title sheet and the two bridge layouts with their test-hole sheets)](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/as_built/CSJ%200598-01-022%20SH%20288%20Yellowstone%20to%20MacGregor.pdf) | [TXDOT-022] | 1977 (borings 1969) | 9 borings | 2.9 mi (4.7 km) to 3.0 mi (4.9 km) | all 301 sheets looked through; 9 laboratory logs read from the scans (dots digitized); sheets 1, 139, 140, 162, 163 kept here, full 99 MB set at the link |
| [SH 288 at MacGregor and Holcombe as-built plans](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/as_built/288%20at%20macgregor%20and%20holcombe.pdf) | [TXDOT-086] | 2008 | 8 borings | 2.3 mi (3.6 km) to 2.6 mi (4.2 km) | index read; sheet 275 (boring hole data) holds AB-1 and AB-2, which match the logs already transcribed |
| [SH 288 at IH 610 direct connector, pavement design](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/pavement-designs/pavement-design-csj-0598-01-094-i-610.pdf) | [TXDOT-094] | 2011 | 22 pages | 4.4 mi (7.2 km) | all pages read; no boring data (soil from the general soil map) |
| [SH 288 Orem Drive overpass bridge layouts with test holes 1 and 2](https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/bridge-layouts/geotech-plans-csj-0598-01-037-orem.pdf) | [TXDOT-037] | 1987 plans (holes 1983) | 3 pages | 7.9 mi (12.8 km) | all 3 sheets read; Texas cone blow counts in read_from_scans/0598-01-037_orem_tcp.csv; hole 1 is OREM-1 of the 1983 printout |
| [NHHIP Segment 3B, St. Emanuel St outfall tunnels (Chartres, McIlhenny and St. Emanuel St), geotechnical data report](https://ftp.dot.state.tx.us/pub/txdot-info/Pre-Letting%20Responses/Houston%20District/Construction%20Projects/2024/09%20September%202024/0027-13-200/G139-22E%20St%20Emanuel%20GDR%20Final%20R1.pdf) | [TXDOT-3B] | 2024 (borings 2018-2023) | 18 borings | 1.0 mi (1.7 km) to 1.2 mi (1.9 km) | all 84 pages; 13 Aviles and 3 Gorrondona logs from the text layer, 2 Fugro logs read by eye; summary plates decoded as a check |
| [NHHIP I-45 Segment 3 preliminary geotechnical investigation (I-10 Waco to Elysian St, I-69 Canal to Lorraine St)](https://txdot.box.com/s/o3ohjsshwwfy6w94qlgpbg2besx0op6x) | [TXDOT-SEG3] | 2018 | 140 borings | 1.7 mi (2.8 km) to 3.1 mi (5.0 km) | text, Tables 2-1 to 2-3, the laboratory summary (Appendix C-1) and the first page of every log (61 text, 77 scanned and read by OCR); capacity, settlement and stability appendices not read |
| [NHHIP 3C, UPRR Houston Subdivision 2 crossing of IH 10 at Elysian St, draft geotechnical report](https://txdot.box.com/s/o3ohjsshwwfy6w94qlgpbg2besx0op6x) | [TXDOT-UPRR2] | 2024 (borings 2019-2022) | 7 borings | 2.2 mi (3.5 km) to 2.4 mi (3.9 km) | text and all 7 logs from the text layer; design appendices not read |
| [NHHIP 3C, UPRR West Belt Subdivision crossing of IH 10 at Jensen Dr, draft geotechnical report](https://txdot.box.com/s/o3ohjsshwwfy6w94qlgpbg2besx0op6x) | [TXDOT-UPRRWB] | 2024 (borings 2019-2023) | 15 borings | 1.7 mi (2.7 km) to 2.6 mi (4.1 km) | text and all 15 logs from the text layer; design appendices not read |

In all, 213 borings with 4038 sample lines are in `results/tables/geotech_samples.csv` (1462 from log text layers, 2315 from the Segment 3 laboratory summary, 261 read from scans). Every boring with a location is in `results/tables/geotech_borings.csv`.

## Which logs stand for the house

- **Nearest and most like the site:** two lines of borings 1.0 mi (1.6 km) to 1.5 mi (2.4 km) away, on either side of it. South-east, the north end of the Spur 5 (SH 35) line beside the University of Houston: 10 borings on natural ground at El 36-38 ft (11.0-11.5 m) [TXDOT-SH35]. North-west, St. Emanuel St from McIlhenny St to Polk St in East Downtown: 16 borings at El 41-44 ft (12.6-13.4 m), drilled through the street pavement in 2018-2023 [TXDOT-3B]. All have 2 ft (0.6 m) of fill or less: the same Beaumont clay and the same flat upland between Buffalo and Brays Bayous.
- **Upland farther away:** the rest of the SH 35 line (2-3 mi), the I-45 Segment 3 borings around the north and east sides of downtown (1.7 mi (2.8 km) to 3.1 mi (5.0 km), 140 borings) [TXDOT-SEG3], the two UPRR crossings of IH 10 north of Buffalo Bayou (1.7 mi (2.7 km) to 2.6 mi (4.1 km)) [TXDOT-UPRR2] [TXDOT-UPRRWB], SH 288 at MacGregor and Holcombe off the bayou banks, and SH 288 from IH 610 south (4-10 mi). Weighted by 1/d^2 so the far ones count little.
- **The oldest logs:** 9 Shelby-tube holes drilled in October and November 1969 for the SH 288 bridges at Holcombe Blvd and Old Spanish Trail, 2.9 mi (4.7 km) to 3.0 mi (4.9 km) away on ground at El 52.1-53.6 ft (15.9-16.3 m), before the freeway was built [TXDOT-022]. They give moisture, dry density, cohesion and friction angle but no Atterberg limits; their cohesion is used as Su (the small friction angle is ignored, a lower bound).
- **Bayou banks and low ground (worst setting):** the riprap-slope borings on Brays Bayou at SH 288, the SH 35 borings in the Brays Bayou and Kuhlman Gully low ground, and the Segment 3 and UPRR borings on the Buffalo Bayou flood plain north of downtown (below El 33 ft (10.1 m)). A house on a gully edge, a filled ditch or an old channel should be read against these.
- **Fill:** highway embankments and the made ground of old downtown. Inner-city lots carry old fill too: the SH 35 logs show 0-2 ft (0-0.6 m) of fat clay fill with roots, gravel, shell and asphalt at the surface, and 18 of the 140 Segment 3 borings around downtown show fill, 2.2 to 15 ft (0.7-4.6 m) thick, with concrete, rock fragments, ash and gravel in it [TXDOT-SEG3].

## Expected soil under an old pier-and-beam house at Scott St / I-45

Typical = weighted median of upland samples. Worst = the worse of the nearest group and the weighted upland group: 90th percentile for PI and LL, 10th percentile for strength, 10th and 90th percentiles for moisture. Samples inside fill are left out. Strength is half the UC or UU deviator stress (lab tests only). The pocket penetrometer (half its reading, in the last column) read 1.8 times the lab strength on the same samples near the site (median of 66), so it is not used for the worst case.

| depth | LL typical / worst (%) | PI typical / worst (%) | moisture dry / typical / wet (%) | Su typical | Su worst | Su, pocket penetrometer | samples near / upland |
|---|---|---|---|---|---|---|---|
| 0-3 ft (0.0-0.9 m) | 70 / 98 | 49 / 74 | 17 / 26 / 36 | 1,406 psf (67 kPa) | 979 psf (47 kPa) | 2,250 psf (108 kPa) | 38 / 128 |
| 3-6 ft (0.9-1.8 m) | 62 / 82 | 43 / 62 | 17 / 24 / 35 | 1,548 psf (74 kPa) | 634 psf (30 kPa) | 2,501 psf (120 kPa) | 28 / 180 |
| 6-10 ft (1.8-3.0 m) | 62 / 81 | 39 / 57 | 16 / 24 / 37 | 1,720 psf (82 kPa) | 975 psf (47 kPa) | 3,000 psf (144 kPa) | 29 / 179 |
| 10-15 ft (3.0-4.6 m) | 54 / 80 | 34 / 50 | 13 / 21 / 32 | 1,720 psf (82 kPa) | 587 psf (28 kPa) | 4,000 psf (192 kPa) | 31 / 183 |
| 15-20 ft (4.6-6.1 m) | 45 / 70 | 25 / 50 | 12 / 18 / 27 | 1,942 psf (93 kPa) | 774 psf (37 kPa) | 3,473 psf (166 kPa) | 31 / 202 |
| 20-30 ft (6.1-9.1 m) | 40 / 62 | 25 / 40 | 14 / 18 / 27 | 2,884 psf (138 kPa) | 1,091 psf (52 kPa) | 4,500 psf (215 kPa) | 50 / 300 |

Table: `results/tables/geotech_expected_profile.csv`; every group and band: `results/tables/geotech_profile_groups.csv`.

![Depth profiles](../results/figs/geotech_profiles.png)

### What it means for piers and pads

- **The clay is fat and very expansive at pier depth.** Near the site the top 10 ft (3.0 m) is fat clay (CH) with PI 49 to 62 [TXDOT-SH35]. Block piers on pads a foot or two down sit wholly in the active zone: about 10 ft (3.0 m) in Greater Houston by the SH 35 report, deeper next to trees [TXDOT-SH35]; 8 to 12 ft (2.4-3.7 m) at four Houston sites, the deeper value after the 2011 drought [TAND-2012]; 15 to 20 ft (4.6-6.1 m) under large trees [TAND-2008].
- **Heave measured beside the UH campus:** a PVR of 2.8 to 4.8 in (71-122 mm) for the top 10 ft (3.0 m) at in-situ moisture (Tex-124-E), where the clay was wet and a frontage road had heaved and cracked [TXDOT-SH35]. The report says the soils under the neighboring UH East Parking Garage are very similar but drier. Drier clay has more swell left in it, so this range is not an upper bound for a dry yard. North of downtown the UPRR crossings of IH 10 estimate 2 in and 1 to 2.5 in for an active depth of 7 to 8 ft (2.1-2.4 m) [TXDOT-UPRR2] [TXDOT-UPRRWB].
- **Shrinkage is the other half.** Moisture in the near-surface clay runs from 17% dry to 36% wet in the top 3 ft (0.9 m). Trees took 7 to 8 in (178-203 mm) of ground settlement under shallow foundations at two Houston sites [TAND-2008] (reached 25 to 40 ft beyond the drip line).
- **Pad bearing, worst case.** The weakest upland clay in the top 6 ft (1.8 m), where pads and their pressure bulbs sit, has Su = 634 psf (30 kPa) (10th percentile of lab tests; the weakest are B-2, B-3, B-33 at about 4 ft (1.2 m), 1.2 mi (1.9 km) from the site). With Nc = 5.14 and a factor of safety of 3, a pad on it is allowed 1,086 psf (52 kPa); typical clay there gives 2,409 psf (115 kPa). The repo's pads are sized for the presumptive 1,500 psf (72 kPa) (`osj/house.py`, `docs/site_kit.md`). That is above the worst-case allowable here: a pad sized to it can bed into wet clay. Size pads for the worst value, or measure the soil at the house.
- **Bayou banks are much worse.** On the Brays Bayou riprap slopes and in the bayou low ground the 10th-percentile Su in the top 3 ft (0.9 m) is 389 psf (19 kPa) (allowable 666 psf (32 kPa)); moisture reaches 52% and PI 69 above 30 ft (9.1 m), with Su as low as 144 psf (7 kPa) [TXDOT-086] [TXDOT-SEG3] [TXDOT-SH35] [TXDOT-UPRRWB]. A pier near a bayou, gully or filled ditch needs a site test.
- **Dispersive clay near the surface.** B-48 at 4-6 ft (1.2-1.8 m), fat clay tested 51.82% dispersion (dispersive) and B-10, B-47, B-49, B-50 37.95 to 47.31% (intermediately dispersive) [TXDOT-SH35]: roof water dumped at a pier can wash it out from under the pad.
- **Settlement under a house load is small.** The clay is overconsolidated by drying (OCR 3.4 to 11.4, preconsolidation 2 to 5.8 tsf (192-555 kPa)) [TXDOT-SH35], far above what a single-story house puts on it. Movement comes from water, not from load.
- **Slickensides.** Most fat clay strata in the logs are slickensided. Expect the clay to break along polished planes in a hole and in a cut; underreams over 8 ft (2.4 m) may slough and cave in the slickensided clay [MCC-1977].

### Expected water table at the site

Ground at the reference point is about El 39.7 ft (12.1 m) [USGS-3DEP]. From the 108 upland readings within 3 mi (4.8 km) taken since 2000 after the water had time to settle (piezometers, and readings 10-15 minutes after drilling), weighted 1/d^2:

| basis | readings | water level, weighted | depth at the site from that level | depth, weighted directly | range of depths | nearest |
|---|---|---|---|---|---|---|
| piezometers | 14 | El 22 ft (6.6 m) | 18 ft (5.5 m) | 21 ft (6.3 m) | 11.5-36.5 ft (3.5-11.1 m) | AST-62 19.2 ft at 1.0 mi, AST-67 17.8 ft at 1.1 mi, AST-55 15.8 ft at 1.1 mi |
| 10-15 min after drilling | 94 | El 17 ft (5.3 m) | 22 ft (6.8 m) | 23 ft (7.0 m) | 7.5-35.5 ft (2.3-10.8 m) | AST-60 22.2 ft at 1.1 mi, AST-58 23 ft at 1.1 mi, AST-66 19.3 ft at 1.1 mi |
| both | 108 | El 18 ft (5.6 m) | 21 ft (6.5 m) | 23 ft (6.9 m) | 7.5-36.5 ft (2.3-11.1 m) | AST-62 19.2 ft at 1.0 mi, AST-60 22.2 ft at 1.1 mi, AST-58 23 ft at 1.1 mi |

So the water table under the house is most likely about **18-23 ft (5.5-7.0 m) down**. The nearest long-term readings, the St. Emanuel St piezometers 1.0 mi (1.7 km) away, stood at 15.8-19.2 ft (4.8-5.9 m) in March 2024, after the winter rains [TXDOT-3B]: likely near the high side of the year. Expect it deeper in a dry summer and shallower in a wet year: at two Houston sites the table was 15 to 25 ft (4.6-7.6 m) down in 2008 against 5 to 15 ft (1.5-4.6 m) in the late 1970s [TAND-2008]. Datums differ between surveys by a foot or two (0.3-0.6 m), so the level is good to a few feet. Table: `results/tables/geotech_water_estimate.csv`.

For pier-and-beam work the table itself sits well below pier and pad depth. The water that matters is perched: rain held in sand and silt seams and in old fill near the surface, which the deep readings do not show. The shallowest upland readings within 3 mi were 7.5 ft (2.3 m) in B-138 [TXDOT-SEG3], 7.5 ft (2.3 m) in B-54 [TXDOT-SEG3], 9.6 ft (2.9 m) in TH-65 [TXDOT-022], 11.5 ft (3.5 m) in B-34 [TXDOT-SEG3]. After heavy rain, expect water in a pier hole or under a pad in the top few feet even when the table is 18 ft (5.5 m) down.

### Groundwater

Near the site the water table was deep when these holes were drilled (upland borings, reading 10-15 minutes after drilling): AST-62 19.2 ft (5.9 m); AST-60 22.2 ft (6.8 m); B-45 21.9 ft (6.7 m); ACP-54 35.0 ft (10.7 m); AST-58 23.0 ft (7.0 m); AST-66 19.3 ft (5.9 m); AST-67 17.8 ft (5.4 m); AST-56 30.0 ft (9.1 m); ACP-53 35.0 ft (10.7 m); AST-55 15.8 ft (4.8 m); RW-072 32.2 ft (9.8 m); RW-071 20.5 ft (6.2 m); RW-070 28.5 ft (8.7 m); B-2 20.8 ft (6.3 m); B-3 21.1 ft (6.4 m); B-7 21.2 ft (6.5 m) [TXDOT-SH35]. B-1 dry to 25 ft (7.6 m); B-56, B-55, B-54, B-53, B-52, B-51 dry to 10 ft (3.0 m). Piezometers on the SH 35 line read 17-24.7 ft (5.2-7.5 m) (4/2020 and 1/2022; both dry on 4/4/2022) [TXDOT-SH35]; North-west of the site the St. Emanuel St piezometers read 19.2 ft (5.9 m), 17.8 ft (5.4 m), 15.8 ft (4.8 m) in March 2024 [TXDOT-3B]; AB-1 at North MacGregor read 27.25 ft (8.3 m) [TXDOT-086]. Other readings were shallower: about 7 ft (2.1 m) on the UH campus (February 1979 (rainy season)) [MAHAR-1980], 9 ft (2.7 m) in the clay at Almeda-Holmes in 1977 [MCC-1977], 11.8 ft (3.6 m) at IH 610 in December 2007 [TXDOT-085]. In the 1969 holes at Holcombe and Old Spanish Trail, 300 ft (91 m) apart, the water stood at 9.3 to 57 ft (2.8-17.4 m) [TXDOT-022]: perched water in sand and silt seams, not one table. Plan for perched water in the clay in a wet season even where the table is deep. All readings: `results/tables/geotech_groundwater.csv`.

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
| [TXDOT-094] | SH 288 at IH 610 | soil unit on the Harris County general soil map |  |  |  | Lake Charles: deep clayey upland prairie soils, somewhat poorly drained; subgrade sandy or clayey, to be lime or cement treated |
| [TXDOT-094] | SH 288 at IH 610 | design modulus of subgrade reaction k (on treated subgrade) | 300 | pci | 81.4 MN/m³ | a pavement design value chosen for the treated layer; not a measurement of the natural clay |
| [TXDOT-022] | SH 288 at Holcombe Blvd and Old Spanish Trail, 9 holes, 1969 | water in the open holes | 9.3 to 57 | ft | 2.8-17.4 m | read from the plotted symbols: three holes at 9-12 ft (2.8-3.7 m), two near 28 ft (8.5 m), four at 43-57 ft (13-17 m) |
| [TXDOT-3B] | St. Emanuel St, AST-55 (17-19 ft, 5.2-5.8 m) and AST-66 (25-27 ft, 7.6-8.2 m) | effective cohesion c' (CU triaxial) | 280 to 560 | psf | 13-27 kPa | lean clay; effective friction angle 28.5 and 22.6 degrees (report Table 4) |
| [TXDOT-3B] | St. Emanuel St borings, all depths | liquid limit range | 21 to 104 | % |  | PI 5 to 85; slickensides in fat clay and in some lean clay with LL about 40 (report section 4.1) |
| [TXDOT-SEG3] | I-45 Segment 3, 138 borings, all depths | liquid limit (Table 4-2) | 17 to 91 | % |  | average 50, 964 tests |
| [TXDOT-SEG3] | I-45 Segment 3, 138 borings, all depths | plasticity index (Table 4-2) | 1 to 69 | % |  | average 29, 964 tests |
| [TXDOT-SEG3] | I-45 Segment 3, 138 borings, all depths | moisture content (Table 4-2) | 4 to 63 | % |  | average 23, 2,310 tests |
| [TXDOT-SEG3] | I-45 Segment 3, ten samples at 2-12 ft (0.6-3.7 m) | effective cohesion c' (CU triaxial) | 230 to 557 | psf | 11-27 kPa | effective friction angle 18 to 30 degrees (Table 4-5) |
| [TXDOT-SEG3] | I-45 Segment 3, 110 of 138 borings | water during drilling | 9.5 to 40 | ft | 2.9-12.2 m | report section 2.3; 28 borings had none before wet rotary |
| [TXDOT-UPRR2] | UPRR Houston Subdivision 2 at IH 10, Elysian St | PVR (Tex-124-E) | 2 | in | 51 mm | active depth 7 to 8 ft (2.1-2.4 m) (report, expansive soil section) |
| [TXDOT-UPRR2] | UPRR Houston Subdivision 2, ANB-2 (8-10 ft, 2.4-3.0 m) | overconsolidation ratio (consolidation test) | 13.6 |  |  | fat clay, LL 57, PI 38; preconsolidation 6.8 tsf (651 kPa) (report Table 2-5) |
| [TXDOT-UPRR2] | UPRR Houston Subdivision 2, TB-8 (4-6 ft, 1.2-1.8 m) | swell (one-dimensional test) | 0.8 | % |  | fat clay at 21 % moisture under a 600 psf (29 kPa) seating load (report Table 2-7) |
| [TXDOT-UPRRWB] | UPRR West Belt at IH 10, Jensen Dr | PVR (Tex-124-E) | 1 to 2.5 | in | 25-64 mm | active depth 7 to 8 ft (2.1-2.4 m) (report, expansive soil section) |
| [TAND-2008] | Houston (two sites) | water table depth now | 15 to 25 | ft | 4.6-7.6 m | 5 to 15 ft (1.5-4.6 m) in the late 1970s |

## Method and limits

- Method level: transcription and statistics; no model. SH 35 sample depths come from the log's depth ticks and are good to about 1 ft (0.3 m). Values read from scans were read by eye from 150-200 dpi images; a misread digit is possible. The 1969 moisture values were read from the plotted dots by image analysis against the chart's grid lines, to about 1 % moisture; their depths to about 1 ft (0.3 m). Pocket penetrometer readings of 4.5+ tsf (431+ kPa) are lower bounds.
- The downtown reports (St. Emanuel St, Segment 3, UPRR) were read by `tools/geotech_extract_nhhip.py` from their text layers, with each log's columns placed from its own header words. Check: 66 of the 66 Atterberg-limit rows on the St. Emanuel summary plates match the values read from its logs. The Segment 3 samples come from its laboratory summary: 2309 moisture and 964 PI values, against 2,310 tests and 964 tests in the report's Table 4-2. Its fill is read from the first page of each log: 61 from the text layer, 76 by OCR of scanned pages, 3 not found. Faults in the sources: uprr-houston-sub2: the report table gives 19 ft (5.8 m) for the water in ANB-2 where its log says 37 ft (11.3 m) during drilling; the table is used; Segment 3 laboratory summary, B-45 at 89 ft (27.1 m): a moisture of 241 % is printed; dropped as a misprint; Segment 3 Table 2-1 gives B-33A at N 13832204, E 3119774, about 2.5 mi (4 km) from the ramp its station puts it on; the coordinates in its own log (N 13844343, E 3126257) are used; 14 rows of the Segment 3 summary (B-90, B-91, B-121, B-122) print a deviator stress of 0.0, read as no test.
- Locations: SH 35 and SH 288 (2007-2009) borings from their survey coordinates; Almeda-Holmes from NAD27 coordinates read by OCR; the 1983 SH 288 holes and the 1970s reports from the cross street only (to about 0.2-0.5 mi (0.3-0.8 km)); the 1969 holes from their NAD27 coordinates; the Bowling Green hole from its station on the 1977 plans (about 0.1 mi (0.2 km)); the St. Emanuel, Segment 3 and UPRR borings from their coordinates, and the reprinted Gorrondona and Fugro borings on St. Emanuel St from their stations (about 0.05 mi (0.08 km)).
- Not transcribed: the 31 plotted logs of the 1977 Almeda-Holmes study and the 1970s typed drilling reports (Reed, Bellfort, Airport, Orem, Almeda-Genoa, Clear Creek, Sims Bayou). They are 5 to 10 mi (8-16 km) from the site; their report-level values are in the table above.
- The interpolation weights distance only. Bayous, old channels and fills change the soil over a few hundred feet; a boring on the lot is the only way to know.
- Strength is undrained. The clay's long-term (drained) strength is lower: c' 70 to 630 psf (3-30 kPa), phi' 10.9 to 34.6 degrees [TXDOT-SH35].

Where more free data is, and which files to fetch: [`data/geotech/README.md`](../data/geotech/README.md).
