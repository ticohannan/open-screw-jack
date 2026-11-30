# TC: Tall cost build: 4x4 treated post on a 1"-8 screw foot, 6 x 3/8 base, lagged cap

Tall build at 96 in (2,438 mm) (8.0 ft (2.44 m)) under the beam. The whole study of tall lifts, with other heights, bracing and what limits each build, is in [`docs/tall_lifts.md`](../tall_lifts.md); how to build this one is in [`docs/portfolio/TC.md`](../portfolio/TC.md). Pads, packers and cribs: [`docs/site_kit.md`](../site_kit.md).

## Allowable load

**6,254 lb (27.8 kN)**, plumb and held sideways at the top, set by: timber post: NDS column (Ke=1.0, CD=1.0). A tall jack is never used free-standing: the tall-lifts page gives the bracing each one needs.

## Checks

| limit state | nominal, lb (kN) | safety factor | allowable, lb (kN) | note |
|---|---|---|---|---|
| threads: turning under load (wear/galling) | 6,230 (27.7) | 1 | 6,230 (27.7) | flank pressure limit 1450 psi (10.00 MPa); holding a static load is not limited by this |
| timber post: NDS column (Ke=1.0, CD=1.0) | 15,636 (69.6) | 2.5 | 6,254 (27.8) | SP No.2 2x4/4x4, le/d = 27.2, Cp = 0.35; nominal shown as 2.5 x allowable |
| top: bearing on wood (side grain) | 11,558 (51.4) | in the wood value | 7,663 (34.1) | effective footprint 3.50 x 3.50 in (88.9 x 88.9 mm) (plate 3.5 x 0.375) |
| screw: yield/buckling (K=2.0) | 17,112 (76.1) | 1.67 | 10,247 (45.6) | root dia 0.847 in (21.5 mm), free length 6.00 in (152 mm) |
| base: bearing on wood block (side grain) | 15,674 (69.7) | in the wood value | 10,249 (45.6) | effective footprint 4.08 x 4.08 in (104 x 104 mm) (plate 6 x 0.375) |
| threads: stripping | 194,976 (867) | 2 | 97,488 (434) | engaged length 2.75 in (69.8 mm), nut Fu 60 ksi (414 MPa) assumed |

Ratings are first yield or the code's allowable; none is a collapse load. Solid-model results for this build (whole-jack buckling) are in [`docs/solid_cases.md`](../solid_cases.md).
