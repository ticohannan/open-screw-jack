# Site soil data: public TxDOT borings near Scott St at I-45, Houston

Inputs for `analysis/28_geotech.py`, which writes [`docs/geotech.md`](../../docs/geotech.md) and the map
[`docs/geotech/map.html`](../../docs/geotech/map.html).

## What is here

| file | what it holds | how it was made |
|---|---|---|
| `txdot/*.pdf` | the 15 public reports as posted by TxDOT (list and links in `reports.csv`) | downloaded unchanged; not licensed by this repo (see `LICENSING.md`) |
| `reports.csv` | one row per report: CSJ, year, author, pages, a location for the reports with no boring coordinates, what was read, source link | written by hand from the reports |
| `sh35_borings.csv` | the 54 Spur 5 (SH 35) borings: survey coordinates (NAD83 Texas South Central, US ft), ground elevation, fill thickness, water | `python tools/geotech_extract_sh35.py` (text layer of the PDF) |
| `sh35_samples.csv` | 760 sample lines of those logs: depth, moisture, LL, PI, wet density, triaxial lateral pressure and deviator stress (psi), pocket penetrometer (tsf), percent passing No. 200 | same script; depth from each page's depth ticks, good to about 1 ft |
| `read_from_scans/0598-01-086_macgregor_holcombe.csv` | SH 288 at MacGregor and Holcombe, logs AB-1 to AB-8 (2008-2009) | read by eye from 200 dpi page images |
| `read_from_scans/sh288_other.csv` | SH 288 at IH 610 (R2-1, R2-2, 2007), Bowling Green (1987), Airport Blvd and Orem Rd (1983) | read by eye from 200 dpi page images |
| `borings_other.csv` | locations, elevations, fill and water for the SH 288 and Almeda-Holmes borings | survey coordinates where the report gives them; NAD27 coordinates read by OCR for Almeda-Holmes; cross street otherwise |
| `reported.csv` | values the reports state in their text or summary tables (PVR, consolidation, CU triaxial, dispersion, piezometers, the 1977 summary) and three published Houston studies | written by hand with the source tag of `docs/bibliography.md` |

Not transcribed (report-level values only): the 31 plotted logs of the 1977 Almeda-Holmes study and the
1970s typed drilling reports for SH 288 at Reed, Bellfort, Airport, Orem, Almeda-Genoa, Clear Creek and
Sims Bayou. They are 5 to 10 mi from the site and readable from the page images if they are ever needed.

## More free data, nearest first

Files on `ftp.txdot.gov` could not be fetched by the scripts here; download them in a browser and add them
to `txdot/`. The others can be read directly.

| what | where | why it matters | fetch by hand? |
|---|---|---|---|
| SH 288 as-built plans, Yellowstone to MacGregor (CSJ 0598-01-022), 99 MB | https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/as_built/ , file `CSJ 0598-01-022 SH 288 Yellowstone to MacGregor.pdf` | plan sets usually carry boring-log sheets; this is the SH 288 section nearest the site (1.5-2.5 mi) | yes |
| SH 288 as-built plans at MacGregor and Holcombe, 15 MB | same folder, file `288 at macgregor and holcombe.pdf` | same, and a check on the AB borings | yes |
| SH 288 bridge layouts and pavement designs | https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/bridge-layouts/ and `.../pavement-designs/` | pavement designs often state subgrade PI and PVR along the whole line | yes |
| I-45 at Scott St to Wayside (CSJ 0500-03-580, 2016) and I-45 NHHIP Segment 3, whose limits start at Scott St (CSJ 0500-03-598, -599, -601, 0027-13-200, -201, -221, 0500-08-001) | TxDOT Houston District pre-letting responses, https://ftp.txdot.gov/pub/txdot-info/Pre-Letting%20Responses/Houston%20District/ (search the CSJ); NHHIP documents at https://www.txdot.gov/projects/projects-studies/houston/north-houston-highway-improvement.html | geotechnical reports for work at the site itself, if TxDOT posted them; not yet checked | yes |
| UH campus test site, FHWA/RD-81/005 Appendix C | https://rosap.ntl.bts.gov/view/dot/74692/dot_74692_DS1.pdf | full logs and lab data 1.1 mi from the site; only the text summary is used so far (`MAHAR-1980`) | no |
| City of Houston and Houston First project reports (example: Jones Plaza, downtown) | https://www.houstonfirst.com/media/uploads/portal/lws_geotech_report.pdf | downtown borings about 1.5 mi north-west of the site | no |
| USDA Web Soil Survey | https://websoilsurvey.nrcs.usda.gov/ | the inner city is mapped "Urban land" with no soil properties; use the nearest named series (Lake Charles, Beaumont) | no |
| USGS faults and subsidence | https://pubs.usgs.gov/sim/2005/2874/ ; https://pubs.usgs.gov/sim/3097/ ; https://hgsubsidence.org/ | fault traces and subsidence; no mapped fault was found through the site (unmapped is not the same as unfaulted) | no |
| Groundwater levels | https://waterdata.usgs.gov/ and the TWDB groundwater database https://www3.twdb.texas.gov/apps/WaterDataInteractive/GroundwaterDataViewer | deep aquifer levels; the shallow perched water in the clay is only in boring logs | no |
