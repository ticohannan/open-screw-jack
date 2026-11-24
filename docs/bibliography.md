# Running bibliography

Each entry: what it is, what this repo takes from it, and how far it was checked.

Status key
- **confirmed**: the stated value or wording was read from search results of the source during the 2026-11-23 session.
- **recalled**: a standard reference value written from memory and not re-read. Verify before relying on it.
- **not opened**: the page could not be opened directly in the session; only search-result excerpts were read.

Tags in square brackets are the ones used in code comments (`osj/data.py`).

## 1. Design sources

| Tag | Source | What was taken | Status |
|---|---|---|---|
| MEN | Mother Earth News, "How to Make a Screw Jack". https://www.motherearthnews.com/diy/how-to-make-a-screw-jack-zmaz83jazshe/ | Six parts (bolt, nut, pipe, cap plate, baseplate, top plate or a second nut). 2 in Schedule 40 pipe, 1/4 to 1/2 in plate cut in 3 or 4 in squares. Bolt goes in head-first so the head stops over-travel. Cap-plate hole slightly larger than the bolt. Editor: Acme thread preferred for high loads. Telescoping variant uses two lengths of pipe. | confirmed from excerpts; page not opened. Bolt size, 6 in pin spacing and pipe sizes of the telescoping variant come from the project note `claude/screw-jack-findings.md`. |
| EVL | Everlast forum, "Structural home repair screw jack build". https://www.everlastgenerators.com/forums/showthread.php?p=56396 | 20 jacks from 1.25 in threaded rod; 3 in Schedule 40 pipe; top nuts welded to the rod; a wider base plate added to the first "under-engineered" ones; mini version with 3/4 in rod and 3/4 in black pipe; used inside a cribbing tower and in a single-post setup. | confirmed from excerpts; page not opened. Thread pitch, plate sizes and lengths are not stated and are assumed here. |
| FHB | Fine Homebuilding, "Light-duty site-built screw jack". https://finehomebuilding.com/2001/09/01/light-duty-site-built-screw-jack | 3/8 in fully threaded hanger bolt in the end of a 4x4, a nut, washer and fender washer, 2x4 blocks. "Not meant as a replacement for a house jack." Reader tip: use oak or a bored steel plate above the nut because the load is on side grain. | confirmed from excerpts; page not opened. |
| FHB-F | Fine Homebuilding forum, "Jackposts vs peace of mind". https://finehomebuilding.com/forum/jackposts-vs-peace-of-mind | Practice note: the screw of a jack post adjusts the length, it is not for jacking up the house. | confirmed from excerpt. |
| ENG-T | Eng-Tips thread on shop-built adjustable posts. https://eng-tips.com/posts/9052495 | Practice note: weld a nut to the top plate, let the rod slide through a drilled (not torched) hole, use weldable components. | confirmed from excerpt. |

## 2. Commercial benchmarks

| Tag | Source | What was taken | Status |
|---|---|---|---|
| ELLIS | Ellis Manufacturing 4x4 screw jack SJ-4. Shop drawing: https://cdn.shopify.com/s/files/1/0841/3315/files/SJ-4-Shop-Drawing.pdf ; listings: https://www.southern-tool.com/store/ellis-screw-jacks.php , https://www.lncurtis.com/Ellis-Screw-Jack , https://www.walmart.com/ip/395211744 | 15,000 lb safe load; 6 in adjustment; 4 x 4 in plates, 1/4 and 3/8 in thick; 12 lb. Safe load by shore height (4 ft 15,000; 6 ft 12,000; 8 ft 7,200; 10 ft 5,000; 12 ft 3,000; 14 ft 2,600 lb) from load tests on Douglas Fir No.1 4x4 with a 2.5:1 safety factor. Lifts 1,800 lb by hand or 4,000 lb with a lever. The screw separates from the nut if run past 6 in. | confirmed |
| ELLIS-TJ | Ellis Timber Jack TJ-4 / TJ-6 retail listings. | TJ-4: 1-1/4 in Acme screw, 5 in base plate, 5-1/2 in top plate, 5 in adjustment, 15,000 lb capacity, 4,000 lb lifting capacity. TJ-6: 1-1/2 in Acme, 30,000 lb. | confirmed from listing excerpts |
| JET | JET SJ-20T 20-ton screw jack. https://jettools.com/sj-20t-20-ton-screw-jack , https://toolup.com/products/jet-jt9-441320-sj-20t-20-ton-screw-jack | 2 x 12 in screw, 6-7/8 in base, 4-1/8 in head, 16 in closed, 25 in extended, 33 lb; sold as complying with ASME B30.1. | confirmed |
| SIMPLEX | Simplex SJ208 screw jack. https://equipment.metrohydraulic.com/printitem/mechanical-jacks-simplex/screw-jacks/sj208 | 20 tons, 11-3/4 in closed, 5 in stroke, 6 in base, 3.13 in cap, handle effort 15 lb per ton. Used to check the torque model. | confirmed |
| TIGER | Tiger Brand jack posts. ICC-ES ESR-1766: https://www.icc-es.org/wp-content/uploads/report-directory/ESR-1766.pdf ; retail listing: https://www.lowes.com/pd/Tiger-Brand-Jack-Post-Super-Maximum-13GA-Adjustable-34-55-in/8928558 | Columns of ASTM A500 Gr B (42 ksi). "Super S" 34-55 in post: 2.5 in tube, 1 in x 7 in screw at 5 threads per inch, 4 x 5 in 13-gauge plates, 18,000 lb at minimum and 14,000 lb at maximum extension. | confirmed |
| ESR-2452 | ICC-ES ESR-2452, "Zip" adjustable columns. https://icc-es.org/wp-content/uploads/report-directory/ESR-2452.pdf | Code-evaluated column using a 1-1/4 in screw, 6.25 in long, 7 threads per inch (i.e. 1-1/4-7 UNC) in a 3/4 in thick threaded collar. Shows a V-thread is accepted for hold-only duty. | confirmed |
| ESR-5007 | ICC-ES ESR-5007, IntelliJack. https://icc-es.org/wp-content/uploads/report-directory/ESR-5007.pdf | 3-1/2 in OD x 0.165 in tube (50 ksi), 3-1/2 x 3-1/2 x 1/2 A36 plate, 1-1/4 x 10 in ASTM F1554 Gr 55 threaded rod. Evaluated under ICC-ES AC335 (adjustable steel columns). | confirmed |
| ESR-4615 | ICC-ES ESR-4615. https://icc-es.org/wp-content/uploads/report-directory/ESR-4615.pdf | 3 in Schedule 40 option; 3/8 x 14 x 14 in base plate for a post-and-pad column. | confirmed |
| MCM | McMaster-Carr bell-base screw jacks. https://www.mcmaster.com/bell-base-jacks | 20-ton iron jacks, 13-3/4 to 24-3/4 in, 6-1/2 in base, 3-1/8 in flat saddle. | confirmed |

## 3. Codes, standards and reference data

| Tag | Source | What was taken | Status |
|---|---|---|---|
| IRC-R407.3 | International Residential Code R407.3 (text as adopted in California). https://gocodebook.com/library/us/ca/ca-residential-code/chapter-4-foundations/section-r407-columns | Columns restrained against lateral displacement at the bottom. Wood columns at least 4x4 nominal. Steel columns at least 3 in diameter Schedule 40 pipe, ASTM A53 Grade B, or approved equivalent. | confirmed |
| INSP | Home-inspection articles on adjustable columns. https://structuretech.com/?p=1305710 , https://www.homeinspector.org/?p=10198 | Telescoping columns under 3 in diameter are treated as temporary supports only. | confirmed |
| OSHA | 29 CFR 1926.305, Jacks. https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.305 | Rated capacity marked and not exceeded; positive stop against over-travel; block or crib the base on soft footing; wood block between a metal cap and the load where it can slip; crib or block the load at once after raising. | confirmed |
| CRIB | Rescue cribbing guidance derived from FEMA US&R. https://www.montgomerycountymd.gov/mcfrs-psta/Resources/Files/Driver/Rescue%20Squad/Module%206%20-%20Shoring%20and%20Stabilization%20Equipment%20(Nov2014).pdf , https://www.firehouse.com/rescue/article/10495612/lifting-heavy-loads-part-1 | 500 psi bearing; 6,000 lb per 4x4 contact point and 15,000 lb per 6x6 contact point; crib height no more than 3 x its width (2 x when the load can move); 4x4 cribs to 4 ft, 6x6 cribs to 6 ft. | confirmed |
| SP-DV | Southern Pine reference design values (SPIB / SFPA, effective 2013-06-01). https://www.southernpine.com/wp-content/uploads/2023/09/TABLE01_L1.pdf , https://www.southernpine.com/wp-content/uploads/2024/01/TABLES_3-4_USE.pdf | No.2, 2-4 in wide: Fc-perp 565, Fc 1450, E 1.4e6, Emin 510,000 psi. No.2, 5-6 in wide: Fc 1400. Timbers 5x5 and larger No.2: Fc-perp 375, Fc 525, E 1.2e6, Emin 440,000 psi (dry or wet). Wet service factors: Fc-perp 0.67, Fc 0.8, E 0.9. | confirmed |
| NDS | AWC National Design Specification 2018. https://awc.org/wp-content/uploads/2021/10/AWC_NDS2018-withCommentary_20200827_AWCWebsite_Chapter03.pdf ; worked statements of the column formula: https://engineersedge.com/calculators/wood_column_stability_factor_16070.htm , https://web.mst.edu/jthomas/classes/5260/problem/07/011/index.html | Column stability factor Cp with FcE = 0.822 Emin' / (le/d)^2 and c = 0.8 for sawn lumber; le/d limit 50. | confirmed |
| NDS-Cb | NDS 3.10.4 bearing area factor Cb = (lb + 0.375) / lb for bearing shorter than 6 in and at least 3 in from the member end. | Table 3.10.4 exists in the confirmed chapter listing; the formula itself is recalled. | recalled |
| WH | USDA Forest Products Laboratory, Wood Handbook (FPL-GTR-190), chapter 5. https://www.cedengineering.com/userfiles/S04-019%20-%20Wood%20as%20An%20Engineering%20Material%20-%20Mechanical%20Properties%20of%20Wood%20-%20US.pdf | Loblolly pine elastic ratios ET/EL 0.078, ER/EL 0.113, GLR/EL 0.082, GLT/EL 0.081, GRT/EL 0.013 (confirmed). Poisson ratios 0.328 / 0.292 / 0.382 and the 28 % coefficient of variation for compression perpendicular to grain (recalled). | mixed |
| D245 | ASTM D245 / D2555 derivation of Fc-perp. | Design Fc-perp taken as the mean stress at 0.04 in deformation divided by 1.67. Used only to estimate when crushing becomes likely (945 psi for 565 psi lumber). | recalled; a search this session did not confirm the 1.67 factor |
| AISC360 | ANSI/AISC 360-16 Specification for Structural Steel Buildings. | E3 column curve, J2.4 fillet welds (0.60 FEXX, safety factor 2.00), J3 bolt shear and bearing, J7 bearing, B4.2 design wall = 0.93 nominal for ERW pipe, ASD factors 1.67 / 2.00. A53-B Fy 35 ksi, A36 Fy 36 ksi. | recalled (A53-B and the 3 in Schedule 40 size are confirmed via IRC-R407.3) |
| B36.10 | ASME B36.10 pipe dimensions (Schedule 40 and 80). | OD and wall table in `osj/data.py`. | recalled |
| B1 | ASME B1.1 (Unified) and B1.5 (Acme) thread profiles; ASME B18.2.2 nut proportions. | Pitch, minor and stress-area formulas; nut width 1.5 D (heavy 1.5 D + 1/8), height 7/8 D (heavy 1.0 D). | recalled |
| INV-PS | Autodesk Inventor help, "Allowable power screw thread pressure". https://help.autodesk.com/cloudhelp/2016/ENU/Inventor-Help/files/GUID-97CD15CC-FB1F-4692-A0AD-9FE85051A158.htm | Steel on steel 1100-1450 psi; steel on bronze 700-2200 psi; steel on cast iron 700-1000 psi. The upper steel-on-steel value sets the "turning under load" limit. | confirmed |
| LEAD | Wikipedia, "Leadscrew" friction table. https://www.wikipedia.org/wiki/Leadscrew | Steel on steel: 0.15-0.25 dry, 0.11-0.17 with machine oil. | confirmed |
| FCAW | AWS B2.1-1-027 standard welding procedure for E71T-11: https://webstore.ansi.org/standards/aws/awsb20272018r2022 ; ESAB Coreshield 11 listing: https://www.airgas.com/product/Welding-Products/Filler-Metal/Tubular-Wires-%28FCAW%29/Tubular-Wires---Carbon-Steel-Self-Shielded/p/ESA242201408 ; Hobart: https://www.hobartbrothers.com/?p=3134 | Self-shielded E71T-11 is covered for carbon steel 1/8 to 1/2 in thick; multipass limits above 1/2 in; forgiving wire, not used for critical or seismic work. | confirmed |
| NDS-15.4 | NDS 15.4 columns with side loads and eccentricity (Eq. 15.4-1); Southern Pine No.2 bending values 1,000 psi (5-6 in wide) and 850 psi (timbers); creep factor 1.5 for seasoned lumber; the 2 % bracing rule of thumb. | Used in `osj/tall.py` and `docs/tall_lifts.md`. | recalled |
| IRC-LOADS | IRC Table R301.5 / R301.6 minimum live loads (40 psf floors, 30 psf sleeping rooms, 20 psf roof). | Used only for the illustrative pier loads in `docs/methods.md`. | recalled |

## 4. Software

| Tool | Role here | Link | Notes |
|---|---|---|---|
| CadQuery 2.8 | Parametric parts, STEP assemblies | https://github.com/CadQuery/cadquery | |
| OpenSeesPy 3.x | Nonlinear stack model (Layer 2) | https://openseespydoc.readthedocs.io | Windows wheels install with `pip install openseespy` |
| PyNite 3.2 | Independent P-Delta cross-check | https://www.github.com/JWock82/PyNite | No eigen-buckling; used for second-order deflection only |
| Gmsh 4.15 | Geometry and tetrahedral meshing for Layer 3 | https://gmsh.info | |
| CalculiX ccx 2.21 | Static, elastic-plastic and buckling solves | https://www.calculix.de ; FreeCAD's use of it: https://wiki.freecad.org/FEM_CalculiX | Forum reports of skipped first buckling modes: https://prepomax.discourse.group/t/issues-with-linear-buckling-analysis-following-asme-ptb-2022-example-problem/3080 . Every buckling result here is checked against a beam eigen-solver. |
| PyVista, Matplotlib | Figures | | |

## 5. Not used, and why

- US patent US10233610B1 (pier-and-beam leveling system with plates and threaded rods): listed in the project note as a reference point. Not modelled, not proposed; its legal status was not checked.
- `pygccx`: the CalculiX deck writer in `osj/fea.py` is about 150 lines and avoids the dependency.

## 6. Refetch of the three design pages, 2026-11-24

The MEN, EVL and FHB pages were opened directly on 2026-11-24. What that confirmed or changed:

- **MEN**: every dimension used here is as written, including "10 threads per inch" for the 1 in bolt (still not a standard pitch; 1 in-8 UNC remains the assumption). The article allows the cap-plate hole to be torch-cut or drilled. The telescoping pin is "a sturdy bolt about 6 in long" through 1/2 in holes; its diameter is not given, so the 1/2 in pin is the largest that fits. Plate sizes for the telescoping variant are not given.
- **EVL**: the page text states only the 1.25 in threaded rod, the welded top nuts and the wider base plate added to the first few. It gives no pipe size, rod length, plate size, thread or weld details. The 3 in Schedule 40 pipe and the 3/4 in mini version came from search excerpts on 2026-11-23 and were **not** found in the page text on refetch; treat D3 geometry as assumed. The jacks were used on 4x6 posts about 10.5 to 12 ft long and inside cribbing towers to lift a roof truss off a bearing wall, not as short crawl-space jacks.
- **FHB**: the hanger bolt is described as fine-threaded; D4 assumes 3/8-16. With 3/8-24 the screw allowable rises from about 1,230 to 1,490 lb and the governing limit (fender washer on pine, about 720 lb) does not change. The article also says to always install redundant supports.

No allowable load in `results/tables/` changes as a result.
