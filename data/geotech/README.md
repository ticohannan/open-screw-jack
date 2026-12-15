# Site soil data: public TxDOT borings near Scott St at I-45, Houston

Inputs for `analysis/28_geotech.py`, which writes [`docs/geotech.md`](../../docs/geotech.md) and the map
[`docs/geotech/map.html`](../../docs/geotech/map.html).

## What is here

| file | what it holds | how it was made |
|---|---|---|
| `txdot/*.pdf` | 22 public TxDOT files (list and links in `reports.csv`); all but one unchanged as posted | downloaded unchanged, except the 1977 SH 288 as-built (CSJ 0598-01-022, 301 sheets, 99 MB), kept here as its title sheet and the four sheets with test holes (1, 139, 140, 162, 163); the full set is at the link in `reports.csv`. The I-45 Segment 3 report (1,817 pages, 65 MB) is not kept either; to rerun its part of `tools/geotech_extract_nhhip.py`, download it from the link below into `txdot/` (git ignores it there). Not licensed by this repo (see `LICENSING.md`) |
| `reports.csv` | one row per report: CSJ, year, author, pages, a location for the reports with no boring coordinates, what was read, source link | written by hand from the reports |
| `sh35_borings.csv` | the 54 Spur 5 (SH 35) borings: survey coordinates (NAD83 Texas South Central, US ft), ground elevation, fill thickness, water | `python tools/geotech_extract_sh35.py` (text layer of the PDF) |
| `sh35_samples.csv` | 760 sample lines of those logs: depth, moisture, LL, PI, wet density, triaxial lateral pressure and deviator stress (psi), pocket penetrometer (tsf), percent passing No. 200 | same script; depth from each page's depth ticks, good to about 1 ft |
| `read_from_scans/0598-01-086_macgregor_holcombe.csv` | SH 288 at MacGregor and Holcombe, logs AB-1 to AB-8 (2008-2009) | read by eye from 200 dpi page images |
| `read_from_scans/sh288_other.csv` | SH 288 at IH 610 (R2-1, R2-2, 2007), Bowling Green (1987), Airport Blvd and Orem Rd (1983) | read by eye from 200 dpi page images |
| `read_from_scans/0598-01-022_1969_holcombe_ost.csv` | SH 288 test holes 55-60 (Holcombe Blvd) and 64-66 (Old Spanish Trail), October-November 1969: depth, moisture, cohesion (psi), friction angle, dry density | moisture dots located by image analysis of 200 dpi page images (about 1 % moisture, about 0.2 ft depth); the other values read by eye. Depth = (pixel row - 246) / 12.3 on the log crops |
| `read_from_scans/0598-01-037_orem_tcp.csv` | SH 288 Orem Dr test holes 1 and 2 (1983): Texas cone penetrometer blows for the first and second 6 in of each test | read by eye from the bridge layout sheets |
| `nhhip_borings.csv`, `nhhip_samples.csv` | the downtown NHHIP reports: St. Emanuel St (18 borings), I-45 Segment 3 (138), UPRR crossings of IH 10 (22); locations, fill, water; every sample line with moisture, LL, PI, density, triaxial pressure and deviator stress, pocket penetrometer, percent fines | `python tools/geotech_extract_nhhip.py` (text layers; Segment 3 samples from its laboratory summary; fill on scanned Segment 3 logs by OCR). `nhhip_checks.csv` holds its cross-check and the faults it found in the sources |
| `read_from_scans/0027-13-200_fugro_b45_b59.csv` | Fugro B-45 and B-59 (2018), reprinted in the St. Emanuel report without a text layer: samples on their first log page (0-60 ft) | read by eye from 130 dpi page images |
| `borings_other.csv` | locations, elevations, fill and water for the SH 288 and Almeda-Holmes borings | survey coordinates where the report gives them; NAD27 coordinates read by OCR for Almeda-Holmes; cross street otherwise |
| `reported.csv` | values the reports state in their text or summary tables (PVR, consolidation, CU triaxial, dispersion, piezometers, the 1977 summary) and three published Houston studies | written by hand with the source tag of `docs/bibliography.md` |

Not transcribed (report-level values only): the 31 plotted logs of the 1977 Almeda-Holmes study and the
1970s typed drilling reports for SH 288 at Reed, Bellfort, Airport, Orem, Almeda-Genoa, Clear Creek and
Sims Bayou. They are 5 to 10 mi from the site and readable from the page images if they are ever needed.

## More free data, nearest first

Files on the TxDOT FTP servers and on Box cannot be fetched by a script; download them in a browser and add
them to `txdot/`. The others can be read directly.

| what | where | why it matters | fetch by hand? |
|---|---|---|---|
| Fugro, Additional Geotechnical Study, IH 45 NHHIP Segment 3 Downtown Loop, Report 04.10180208, March 12, 2020 | not found online yet; the UPRR reports cite it and reprint its logs, and the St. Emanuel report reprints two of its 2018 borings (CSJ 0500-03-601) | the loop around downtown, including the I-45 / I-69 junction nearest the site; ask TxDOT Houston District or watch the NHHIP 3C reference documents | yes, if found |
| NHHIP 3C-2 reference documents | https://www.txdot.gov/business/road-bridge-maintenance/alternative-delivery/nhhip-3c2/rid.html (index PDFs list each file by name and date) | the page that held the Segment 3 and UPRR reports; new geotechnical files are added there | look again |
| Other pre-letting files for work at the site (I-45 at Scott St to Wayside, CSJ 0500-03-580; NHHIP CSJ 0500-03-598, -599, -601, 0027-13-201, -221) | https://ftp.dot.state.tx.us/pub/txdot-info/Pre-Letting%20Responses/Houston%20District/Construction%20Projects/<year>/<month>/<CSJ>/ ; NHHIP project page https://www.txdot.gov/projects/projects-studies/houston/north-houston-highway-improvement.html | geotechnical data reports are posted with the letting when they exist; the folder name is the letting month | yes |
| UH campus test site, FHWA/RD-81/005 Appendix C | https://rosap.ntl.bts.gov/view/dot/74692/dot_74692_DS1.pdf | full logs and lab data 1.1 mi from the site; only the text summary is used so far (`MAHAR-1980`) | no |
| City of Houston and Houston First project reports (example: Jones Plaza, downtown) | https://www.houstonfirst.com/media/uploads/portal/lws_geotech_report.pdf | downtown borings about 1.5 mi north-west of the site | no |
| USDA Web Soil Survey | https://websoilsurvey.nrcs.usda.gov/ | the inner city is mapped "Urban land" with no soil properties; use the nearest named series (Lake Charles, Beaumont) | no |
| USGS faults and subsidence | https://pubs.usgs.gov/sim/2005/2874/ ; https://pubs.usgs.gov/sim/3097/ ; https://hgsubsidence.org/ | fault traces and subsidence; no mapped fault was found through the site (unmapped is not the same as unfaulted) | no |
| Groundwater levels | https://waterdata.usgs.gov/ and the TWDB groundwater database https://www3.twdb.texas.gov/apps/WaterDataInteractive/GroundwaterDataViewer | deep aquifer levels; the shallow perched water in the clay is only in boring logs | no |

Already read from this list: the SH 288 as-built plans (CSJ 0598-01-022 and -086), the SH 288 at IH 610
pavement design (CSJ 0598-01-094, no borings), the Orem Dr bridge layouts (CSJ 0598-01-037), the St. Emanuel St
data report (CSJ 0027-13-200), the I-45 Segment 3 report (CSJ 0500-08-001) and the two UPRR crossing reports.
Other SH 288 bridge layouts and pavement designs are in
https://ftp.txdot.gov/pub/txdot-info/hou/sh288_toll_lanes/project_documents/geotechnical/bridge-layouts/
and `.../pavement-designs/`; they are 4 to 8 mi from the site.
