# TS: Tall strength build: 2" pipe telescoping in 2-1/2" pipe, 5/8 pin, 1-1/4"-5 Acme, 8 x 1/2 base

Tall build at 96 in (2,438 mm) (8.0 ft (2.44 m)) under the beam. The whole study of tall lifts, with other heights, bracing and what limits each build, is in [`docs/tall_lifts.md`](../tall_lifts.md); how to build this one is in [`docs/portfolio/TS.md`](../portfolio/TS.md). Pads, packers and cribs: [`docs/site_kit.md`](../site_kit.md).

## Allowable load

**2,322 lb (10.3 kN)**, plumb and held sideways at the top, set by: telescope: inner pipe column (K=2.1 on full height). A tall jack is never used free-standing: the tall-lifts page gives the bracing each one needs.

## Checks

| limit state | nominal, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| telescope: inner pipe column (K=2.1 on full height) | 3,877 (17.2) | 1.67 | 2,322 (10.3) | 2" Sch 40 |
| body pipe: column, sway mode (K=2.1 on full height) | 8,919 (39.7) | 1.67 | 5,341 (23.8) | 2-1/2" Sch 40, KL = 202 in (5,131 mm) |
| threads: turning under load (wear/galling) | 6,548 (29.1) | 1 | 6,548 (29.1) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| telescope: pin double shear | 16,567 (73.7) | 2 | 8,283 (36.8) | 0.625 in (15.9 mm) A307 pin |
| top: bearing on wood (side grain) | 17,726 (78.8) | in the wood value | 11,356 (50.5) | effective footprint 3.50 x 5.37 in (88.9 x 136 mm) (plate 4 x 0.5) |
| head plate: first yield in bending | 11,739 (52.2) | 1 | 11,739 (52.2) | welded on the screw end, strip formula x 1.15, the factor the solid models show (results/tables/fea_head_plate.csv); t = 0.5 in (12.7 mm), overhang 2.18 in (55.4 mm) |
| telescope: pin bearing in inner pipe holes | 25,780 (115) | 2 | 12,890 (57.3) |  |
| screw: yield/buckling (K=2.0) | 24,467 (109) | 1.67 | 14,651 (65.2) | root dia 0.999 in (25.4 mm), free length 6.50 in (165 mm) |
| telescope: inner pipe net section at holes | 28,253 (126) | 1.67 | 16,918 (75.3) |  |
| telescope: pin bearing in outer pipe holes | 33,982 (151) | 2 | 16,991 (75.6) |  |
| body pipe: column, top held (K=1.0) | 33,139 (147) | 1.67 | 19,843 (88.3) | KL = 96 in (2,438 mm) |
| base: bearing on wood block (side grain) | 41,949 (187) | in the wood value | 25,119 (112) | effective footprint 6.67 x 6.67 in (169 x 169 mm) (plate 8 x 0.5) |
| weld: pipe to plates (fillet all round, no end bearing assumed) | 50,287 (224) | 2 | 25,144 (112) | 0.188 in (4.8 mm) effective leg, E7018 |
| nut seat: bearing on cap plate | 115,903 (516) | 2 | 57,951 (258) | seat area 1.79 in (45.5 mm)^2 |
| threads: stripping | 180,513 (803) | 2 | 90,257 (401) | engaged length 2.50 in (63.5 mm), nut Fu 60 ksi (414 MPa) assumed |

Ratings are first yield or the code's allowable; none is a collapse load. Solid-model results for this build (whole-jack buckling, the pin joint) are in [`docs/solid_cases.md`](../solid_cases.md).
