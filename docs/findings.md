# Findings and proposed changes

Every number in this file is read from `results/tables/` by `analysis/07_findings.py`. Figures are in `results/figs/`. Method and assumptions: `docs/methods.md`. Sources: `docs/bibliography.md`.

Nothing here is a load rating. No jack was built or tested. Loads are in pounds or kip (1 kip (4.45 kN) = 1,000 lb (4.45 kN)).

## 1. Can the tools be trusted? Validation first

Each solver was made to reproduce a known answer before it was used on the jacks. Ratio = tool / reference.

| check | tool | value | reference | ratio |
|---|---|---|---|---|
| cantilever 2 in Sch 40 pipe, 36 in (914 mm): tip deflection amplification at P = 0.4 Pcr | PyNite (P-Delta) | 1.6576 | 1.6576 | 1 |
| cantilever 2 in Sch 40 pipe, 36 in (914 mm): tip deflection amplification at P = 0.4 Pcr | OpenSeesPy (corotational) | 1.6493 | 1.6576 | 0.995 |
| cantilever 2 in Sch 40 pipe, 36 in (914 mm): elastic buckling load, lb | beam eigen-solver (osj.checks) | 36,757 | 36,757 | 1 |
| cantilever 2 in Sch 40 pipe, 36 in (914 mm): elastic buckling load, lb | CalculiX C3D10 solids | 36,577 | 36,757 | 0.995 |
| cantilever 2 in Sch 40 pipe, 36 in (914 mm): tip deflection under 100 lb (445 N), in | CalculiX C3D10 solids | 0.08093 | 0.08055 | 1.005 |
| elastic pinned pipe, sideways deflection amplification at P = 0.5 Pe | OpenSeesPy stack model | 1.956 | 1.986 | 0.985 |
| rigid block on rigid no-tension seats, tip lean (deg) | OpenSeesPy stack model | 9.31 | 9.46 | 0.984 |
| rigid block on crushing seats (945 psi (6.52 MPa)), tip lean (deg) | OpenSeesPy stack model | 4.57 | 4.49 | 1.018 |
| D1-B screw: axial stress per kip, psi (0.5 in (12.7 mm) above the nut) | CalculiX C3D10 solids | 1,769 | 1,776 | 0.996 |
| D1-B screw: bending stress per 100 lb (445 N) sideways at the head, psi | CalculiX C3D10 solids | 5,862 | 5,874 | 0.998 |
| D1-B: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 61.4 | 66.1 | 0.929 |
| D1-D: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 24.9 | 24.8 | 1.004 |
| D3-B: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 55.2 | 60.9 | 0.906 |
| M1-F: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 92.8 | 104 | 0.894 |
| C1: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 74.4 | 84.2 | 0.884 |
| C1A: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 115 | 119 | 0.971 |
| S1: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 121 | 120 | 1.002 |
| J1: whole-jack elastic buckling, fixed base, free head, kip | CalculiX solids vs beam eigen-solver | 25.3 | 27.5 | 0.92 |
| 4x4 DF-L No.1 shore, 4 ft (1.22 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 17,339 | 15,000 | 1.156 |
| 4x4 DF-L No.1 shore, 6 ft (1.83 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 11,783 | 12,000 | 0.982 |
| 4x4 DF-L No.1 shore, 8 ft (2.44 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 7,479 | 7,200 | 1.039 |
| 4x4 DF-L No.1 shore, 10 ft (3.05 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 5,001 | 5,000 | 1 |
| 4x4 DF-L No.1 shore, 12 ft (3.66 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 3,545 | 3,000 | 1.182 |
| 4x4 DF-L No.1 shore, 14 ft (4.27 m): allowable load, lb | NDS column formula (osj.checks) vs Ellis published table | 2,635 | 2,600 | 1.013 |

- The stack model reproduces rigid-block rocking and the crushing-limited rocking formula within 2 %.
- PyNite matches the exact beam-column solution for second-order deflection to four figures; OpenSeesPy is within 0.5 %.
- CalculiX solids reproduce beam deflection, Euler buckling and screw bending stress within 1 %.
- Whole-jack buckling loads from the solid models are 0 to 11 % below an independent beam eigen-solver, which has no cap-plate or pipe-wall flexibility.
- The NDS column formula reproduces the Ellis published shore table within 4 % at 6, 8, 10 and 14 ft (4.27 m). At 4 ft (1.22 m) Ellis caps the load at the jack hardware rating; at 12 ft (3.66 m) the formula is 18 % above the published value.

## 2. What limits each design when it is plumb

![allowable by variant](../results/figs/L1_allowable_by_variant.png)

| variant | height, in (mm) | allowable, lb (kN) | governed by | steel-only allowable, lb (kN) | steel part that governs | turning limit, lb (kN) |
|---|---|---|---|---|---|---|
| D1-A | 17.6 (447) | 5,110 (22.7) | head plate: first yield in bending | 5,110 (22.7) | head plate: first yield in bending | 1,980 (8.81) |
| D1-B | 18.4 (467) | 8,650 (38.5) | top: bearing on wood (side grain) | 10,850 (48.3) | screw: yield/buckling (K=2.0) | 1,980 (8.81) |
| D1-C | 18.8 (478) | 1,380 (6.14) | top: bearing on wood (side grain) | 10,850 (48.3) | screw: yield/buckling (K=2.0) | 1,980 (8.81) |
| D1-D | 42.4 (1,077) | 8,650 (38.5) | top: bearing on wood (side grain) | 10,850 (48.3) | screw: yield/buckling (K=2.0) | 1,980 (8.81) |
| D2-A | 42.4 (1,077) | 5,300 (23.6) | telescope: pin double shear | 5,300 (23.6) | telescope: pin double shear | 1,980 (8.81) |
| D2-B | 42.4 (1,077) | 5,300 (23.6) | telescope: pin double shear | 5,300 (23.6) | telescope: pin double shear | 1,980 (8.81) |
| D3-A | 23 (584) | 2,320 (10.3) | top: bearing on wood (side grain) | 5,410 (24.1) | cap plate: bending under the nut (yield line, simply supported edge) | 3,570 (15.9) |
| D3-B | 22.4 (569) | 8,650 (38.5) | top: bearing on wood (side grain) | 10,970 (48.8) | head plate: first yield in bending | 3,570 (15.9) |
| D3-M | 13.8 (351) | 830 (3.69) | top: bearing on wood (side grain) | 4,470 (19.9) | body pipe: column, sway mode (K=2.1 on full height) | 1,110 (4.94) |
| D4 | 5.9 (150) | 720 (3.20) | top: bearing on wood (side grain) | 780 (3.47) | head plate: first yield in bending | 270 (1.20) |
| D5 | 71.8 (1,824) | 6,400 (28.5) | base: bearing on wood block (side grain) | 9,900 (44.0) | timber post: NDS column (Ke=1.0, CD=1.0) | 3,270 (14.5) |
| M1 | 19.8 (503) | 10,230 (45.5) | head plate: first yield in bending | 10,230 (45.5) | head plate: first yield in bending | 3,270 (14.5) |
| M1-F | 19.8 (503) | 10,630 (47.3) | top: bearing on wood (side grain) | 14,810 (65.9) | screw: yield/buckling (K=2.0) | 3,270 (14.5) |
| M1-H | 20 (508) | 14,810 (65.9) | screw: yield/buckling (K=2.0) | 14,810 (65.9) | screw: yield/buckling (K=2.0) | 3,270 (14.5) |
| M2 | 17.4 (442) | 8,650 (38.5) | top: bearing on wood (side grain) | 11,310 (50.3) | screw: yield/buckling (K=2.0) | 1,980 (8.81) |
| C1 | 18.9 (480) | 8,800 (39.1) | top: bearing on wood (side grain) | 9,180 (40.8) | head plate: first yield in bending | 6,230 (27.7) |
| C1A | 18.6 (472) | 9,200 (40.9) | top: bearing on wood (side grain) | 9,350 (41.6) | head plate: first yield in bending | 6,550 (29.1) |
| S1 | 19.5 (495) | 15,330 (68.2) | top: bearing on wood (side grain) | 16,940 (75.4) | head plate: first yield in bending | 9,400 (41.8) |
| X1 | 5.5 (140) | 7,110 (31.6) | base plate: first yield around the nut (uniform pad pressure) | 7,110 (31.6) | base plate: first yield around the nut (uniform pad pressure) | 6,230 (27.7) |
| X2 | 6.5 (165) | 14,410 (64.1) | base plate: first yield around the nut (uniform pad pressure) | 14,410 (64.1) | base plate: first yield around the nut (uniform pad pressure) | 9,400 (41.8) |
| J1 | 18 (457) | 5,080 (22.6) | top: bearing on wood (side grain) | 5,260 (23.4) | screw: yield/buckling (K=2.0) | 3,800 (16.9) |
| J1-C | 18.9 (480) | 5,080 (22.6) | top: bearing on wood (side grain) | 10,390 (46.2) | screw: yield/buckling (K=2.0) | 6,230 (27.7) |

**F1. The wood governs.** For every design with a real head plate the pine beam reaches its NDS bearing value before any steel part reaches its allowable: D1-B 8.7 kip (38.7 kN) against 10.8 kip (48.0 kN) for its steel, D3-B 8.7 kip (38.7 kN) against 11.0 kip (48.9 kN). The exceptions are the telescoping jacks, where the 1/2 in (12.7 mm) pin governs at 5.3 kip (23.6 kN).

**F2. A bare nut is not a head.** The "second nut flush with the bolt top" option (D1-C) and the welded top nut of the first threaded-rod jacks (D3-A) bear on about 2 to 3.5 square inches and are limited to 1.4 kip (6.23 kN) and 2.3 kip (10.2 kN). The mini jack D3-M is limited to 0.8 kip (3.56 kN) the same way.

**F3. Plate thickness decides how much plate is useful.** A plate spreads bearing only about 4.4 times its thickness beyond the pipe or screw it is welded to (at 565 psi (3.90 MPa)). A 1/4 in (6.3 mm) head plate on a 1 in (25.4 mm) screw works out to about 3 in (76.2 mm) square; cutting it larger adds nothing. Use 1/2 in (12.7 mm) for a 4 in (102 mm) head plate and 3/4 in (19 mm) for a 4 x 8.

![plate on pine](../results/figs/L1_plate_on_pine.png)

The solid model of a base plate on an orthotropic pine block (case F4, 5 kip (22.2 kN) through a 2 in (50.8 mm) pipe) shows the same thing. Under a 6 x 6 x 1/4 plate the wood below the pipe carries 299 psi (2.06 MPa), 2.1 times the average and about the same as under a 4 x 4 x 1/4 plate (310 psi (2.14 MPa)), while the plate edge carries 69 psi (0.476 MPa): the extra plate does nothing. A 6 x 6 x 1/2 plate brings the peak down to 179 psi (1.23 MPa). The effective size the hand method gives for the 1/4 in (6.3 mm) plate (4.08 in (104 mm)) matches the size implied by the FE peak stress (4.09 in (104 mm)).

| plate | nodes | average, psi (MPa) | under the pipe, psi (MPa) | 95th percentile, psi (MPa) | at mid-edge, psi (MPa) | under pipe / average | settlement, in (mm) | hand effective size, in (mm) |
|---|---|---|---|---|---|---|---|---|
| 4 x 4 x 0.25 | 48,165 | 312 (2.15) | 310 (2.14) | 326 (2.25) | 267 (1.84) | 0.99 | 0.0066 (0.2) | 4 (102) |
| 4 x 4 x 0.5 | 30,797 | 312 (2.15) | 221 (1.52) | 316 (2.18) | 272 (1.88) | 0.71 | 0.0054 (0.1) | 4 (102) |
| 6 x 6 x 0.25 | 63,604 | 139 (0.958) | 299 (2.06) | 304 (2.10) | 69 (0.476) | 2.15 | 0.0063 (0.2) | 4.08 (104) |
| 6 x 6 x 0.5 | 34,206 | 139 (0.958) | 179 (1.23) | 182 (1.25) | 121 (0.834) | 1.29 | 0.0043 (0.1) | 6 (152) |

![bearing profiles](../results/figs/L3_plate_on_pine_profiles.png)

## 3. The cap plate: where the solid model changed the hand calculation

The first hand check treated the cap plate as a thin plate in bending under a spread load and rated the 1/4 in (6.3 mm) plate of D1-A at 3.9 kip (17.3 kN). The solid model disagreed: the nut bears so close to the pipe wall that the plate works as a short, deep ring.

| variant | cap plate | pipe | FE first yield, lb (kN) | FE collapse, lb (kN) | FE run stopped at, lb (kN) | hand: yield line, simply supported | hand: yield line, clamped | hand: punching shear |
|---|---|---|---|---|---|---|---|---|
| D1-A | 3 x 0.25 | 2" Sch 40 | 11,040 (49.1) | 24,370 (108) | 34,810 (155) | 10,890 | 21,770 | 25,450 |
| D1-B | 4 x 0.5 | 2" Sch 40 | 23,810 (106) | - | 34,810 (155) | 43,550 | 87,100 | 50,890 |
| D3-A | 4 x 0.25 | 3" Sch 40 | 11,050 (49.2) | 27,140 (121) | 44,790 (199) | 9,040 | 18,080 | 33,930 |
| D3-B | 4 x 0.375 | 3" Sch 40 | 17,400 (77.4) | 43,320 (193) | 69,490 (309) | 20,340 | 40,680 | 50,890 |
| C1 | 4 x 0.375 | 2" Sch 40 | 15,150 (67.4) | 33,070 (147) | 34,810 (155) | 20,880 | 41,750 | 34,990 |

- FE first yield is where the 99.5th-percentile von Mises stress in the plate reaches 36 ksi (248 MPa). FE collapse is where the screw has moved three times as far as the elastic line predicts.
- For the 1/4 and 3/8 in (9.5 mm) plates the stiff-punch yield-line formula with a simply supported edge is 0.82 to 1.38 times FE first yield, and FE collapse lies above the clamped yield-line value and below or near the punching-shear value.
- Layer 1 now takes the simply supported value with a safety factor of 1.67 and punching shear with 1.50. The resulting cap-plate allowables (D1-A: 6.5 kip (28.9 kN), D3-A: 5.4 kip (24.0 kN), D3-B: 12.2 kip (54.3 kN), C1: 12.5 kip (55.6 kN)) are 0.49 to 0.83 of FE first yield and 0.20 to 0.38 of FE collapse.
- The 1/2 in (12.7 mm) plate on 2 in (50.8 mm) pipe (D1-B) is not a weak part: the model first yields locally at 23.8 kip (106 kN) and shows no plate collapse up to 34.8 kip (155 kN), where the run was stopped short of the squash load of the pipe stub.
- The two 3 in (76.2 mm) pipe runs were stopped once they began halving their load step at collapse (the script now stops such a run after 15 minutes); the converged part of each curve is what is tabulated.

![cap plate collapse](../results/figs/L3_cap_plate_collapse.png)

![cap plate stress](../results/figs/L3_cap_D1-A.png)

Result: with the corrected check no source design is limited by its cap plate when it bears on wood, but a 1/4 in (6.3 mm) cap plate on 3 in (76.2 mm) pipe (D3-A) is still the weakest steel part of that jack. Use 3/8 in (9.5 mm) on 2 in (50.8 mm) pipe and 1/2 in (12.7 mm) on 3 in (76.2 mm) pipe.

## 4. Threads: holding is easy, turning under load is not

| thread | root dia, in (mm) | root area, in2 | yield load, lb (kN) | stripping allowable, lb (kN) | turning limit, lb (kN) | lead angle, deg | torque, ft-lb per kip (greased) |
|---|---|---|---|---|---|---|---|
| 3/4"-10 UNC | 0.627 (15.9) | 0.309 | 11,127 (49.5) | 17,266 (76.8) | 1,108 (4.93) | 2.66 | 12.2 |
| 1"-8 UNC | 0.847 (21.5) | 0.563 | 20,267 (90.2) | 32,088 (143) | 1,982 (8.82) | 2.48 | 16.2 |
| 1-1/4"-7 UNC | 1.075 (27.3) | 0.907 | 32,658 (145) | 49,117 (218) | 3,121 (13.9) | 2.25 | 20.1 |
| 1-1/4"-5 Acme | 0.999 (25.4) | 0.784 | 28,218 (126) | 45,128 (201) | 3,274 (14.6) | 3.17 | 19.9 |
| 1-1/2"-4 Acme | 1.196 (30.4) | 1.123 | 40,444 (180) | 64,469 (287) | 4,698 (20.9) | 3.31 | 24 |

**F4.** Thread stripping never governs with a full-height nut. What does limit the screw is flank pressure while it is being turned: at the 1,450 psi (10.00 MPa) steel-on-steel limit, a 1 in-8 bolt should not be turned under more than about 2.0 kip (8.90 kN) and 1-1/4 in (31.8 mm) rod under more than about 3.3 kip (14.7 kN). The same screws hold several times that. Commercial practice shows the same split: Ellis lists 15,000 lb (66.7 kN) safe load and 4,000 lb (17.8 kN) lifting capacity for one 1-1/4 in (31.8 mm) Acme jack. Lift with a hydraulic bottle jack beside the screw jack, then run the nut up to follow.

![torque](../results/figs/L1_torque.png)

Greased, every thread here needs about 12 to 24 ft-lb (32.5 N-m) per kip. All are self-locking. A V-thread costs no more torque than Acme at these lead angles; the case for Acme is wear and galling, not effort. The torque model gives 436 in-lb (49.3 N-m) per ton for a 2 in (50.8 mm) screw (2 threads per inch assumed, thread friction only), which is 15 lb (67 N) on a 29 in (737 mm) bar; Simplex publishes 15 lb (6.80 kg) of handle effort per ton for its 2 in (50.8 mm) house jack.

## 5. Lean and racking

"Free-standing" means the jack is the only thing keeping the beam from moving sideways. Allowable = tip-over load / 2.5, capped by the plumb allowable.

| variant | plumb and braced | 0.5° | 1° | 2° | 3° | 4° | 5° | 7.5° | 10° |
|---|---|---|---|---|---|---|---|---|---|
| D1-A | 5,110 | 3,190 | 3,020 | 2,680 | 2,330 | 1,980 | 1,580 | 0 | 0 |
| D1-B | 8,650 | 5,460 | 4,920 | 3,670 | 2,700 | 2,130 | 1,630 | 240 | 0 |
| D1-C | 1,380 | 1,380 | 1,380 | 1,380 | 550 | 240 | 0 | 0 | 0 |
| D1-D | 8,650 | 4,740 | 3,310 | 1,830 | 820 | 0 | 0 | 0 | 0 |
| D2-A | 5,300 | 4,220 | 2,920 | 1,620 | 440 | 0 | 0 | 0 | 0 |
| D2-B | 5,300 | 3,700 | 2,620 | 1,450 | 0 | 0 | 0 | 0 | 0 |
| D3-A | 2,320 | 2,320 | 2,320 | 2,320 | 1,120 | 620 | 0 | 0 | 0 |
| D3-B | 8,650 | 8,650 | 6,000 | 4,630 | 3,880 | 3,200 | 2,390 | 0 | 0 |
| D3-M | 830 | 830 | 830 | 830 | 320 | 0 | 0 | 0 | 0 |
| D5 | 6,400 | 2,920 | 2,450 | 1,020 | 0 | 0 | 0 | 0 | 0 |
| M1 | 10,230 | 5,760 | 4,920 | 3,060 | 2,170 | 1,660 | 1,360 | 890 | 0 |
| M1-F | 10,630 | 7,590 | 6,440 | 5,090 | 3,930 | 3,120 | 2,580 | 1,730 | 1,150 |
| M1-H | 14,810 | 8,690 | 7,340 | 5,190 | 3,900 | 3,090 | 2,550 | 1,770 | 1,180 |
| M2 | 8,650 | 5,800 | 5,060 | 3,800 | 2,820 | 2,240 | 1,760 | 640 | 0 |
| C1 | 8,800 | 5,490 | 4,970 | 3,600 | 2,650 | 2,070 | 1,490 | 0 | 0 |
| C1A | 9,200 | 5,710 | 5,420 | 4,830 | 4,130 | 3,370 | 2,770 | 960 | 0 |
| S1 | 15,330 | 9,700 | 9,220 | 8,250 | 6,770 | 5,420 | 4,480 | 2,160 | 0 |
| X1 | 7,110 | 5,770 | 5,460 | 4,830 | 3,910 | 3,200 | 2,700 | 1,920 | 1,480 |
| X2 | 14,410 | 10,800 | 9,870 | 9,090 | 8,320 | 7,340 | 6,210 | 4,470 | 3,460 |
| J1 | 5,080 | 3,120 | 2,550 | 1,640 | 1,130 | 0 | 0 | 0 | 0 |
| J1-C | 5,080 | 5,000 | 3,720 | 2,650 | 2,010 | 540 | 0 | 0 | 0 |

![tip lean](../results/figs/L2_tip_lean_vs_load.png)

Sensitivity to the one wood property that was not confirmed (mean crushing stress taken as 1.67 x the NDS value): if pine crushed at the NDS value itself, the closed-form tip-over load at 2 degrees would fall to 60% to 100% of the values used (`rocking_sensitivity.csv`). The factor of 2.5 covers that range.

**F5. Lean costs capacity fast, and height makes it worse.** D1-B is allowed 8.7 kip (38.7 kN) braced but 3.7 kip (16.5 kN) free-standing at 2 degrees and 1.6 kip (7.12 kN) at 5 degrees. The 42 in (1,067 mm) versions (D1-D, D2) drop to 1.8 kip (8.01 kN) at 2 degrees and to nothing by 4 degrees. A 6 ft (1.83 m) 4x4 post jack (D5) is down to 1.0 kip (4.45 kN) at 2 degrees.

**F6. Thresholds worth remembering** (free-standing, mean wood strength, no safety factor):

| variant | tip-over lean at 2 kip (8.90 kN), deg | at 4 kip (17.8 kN) | at 6 kip (26.7 kN) | screw first yields at 4 kip (17.8 kN), deg | at 6 kip (26.7 kN) |
|---|---|---|---|---|---|
| D1-A | 6.11 | 4.97 | 2.81 | 0.71 | 0.66 |
| D1-B | 6.94 | 5.05 | 3.45 | 0.41 | 0.31 |
| D1-D | 3.02 | 2.2 | 1.5 | 0.61 | 0.46 |
| D3-B | 6.34 | 5.67 | 4.99 | 0.77 | 0.36 |
| D5 | 2.14 | 1.62 | 1.04 | 1.07 | 0.97 |
| M1 | 8.03 | 4.13 | 2.65 | 0.31 | 0.2 |
| M1-F | 12.35 | 7.94 | 5.4 | 0.46 | 0.31 |
| M1-H | 12.39 | 8.23 | 5.33 | 0.41 | 0.26 |
| M2 | 7.33 | 5.34 | 3.65 | 0.31 | 0.2 |

**F7. A head plate welded to the screw bends the screw.** The plate wants to stay flat on the beam, so any racking is taken by the screw. At 4 kip (17.8 kN) the D1-B screw reaches yield at about 0.4 degree of racking and the D3-B rod at about 0.8. The steel is ductile, so this is a bent screw, not a collapse, but a bent screw cannot be turned and no longer stands square.

![screw yield lean](../results/figs/L2_screw_yield_lean.png)

**Which parts give way first when the stack leans** (closed-form estimate; a pair of hinges is the two places that rotate):

| variant | weakest pair of hinges at 2 kip (8.90 kN) | at 4 kip (17.8 kN) | at 8 kip (35.6 kN) |
|---|---|---|---|
| C1 | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| C1A | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D1-A | nut/cap plate + head/beam | nut/cap plate + head/beam | base plate/wood pad + head/beam |
| D1-B | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D1-C | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D1-D | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D2-A | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D2-B | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D3-A | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D3-B | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| D3-M | nut/cap plate + head/beam | nut/cap plate + head/beam | base plate/wood pad + head/beam |
| D5 | base plate/wood pad + head/beam | base plate/wood pad + head/beam | base plate/wood pad + head/beam |
| J1 | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| J1-C | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| M1 | base plate/wood pad + swivel | screw root (plastic hinge) + swivel | screw root (plastic hinge) + swivel |
| M1-F | base plate/wood pad + head/beam | screw root (plastic hinge) + head/beam | screw root (plastic hinge) + head/beam |
| M1-H | base plate/wood pad + head/beam | screw root (plastic hinge) + head/beam | screw root (plastic hinge) + head/beam |
| M2 | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| S1 | nut/cap plate + head/beam | nut/cap plate + head/beam | nut/cap plate + head/beam |
| X1 | base plate/wood pad + swivel | base plate/wood pad + swivel | base plate/wood pad + swivel |
| X2 | base plate/wood pad + swivel | base plate/wood pad + swivel | base plate/wood pad + swivel |

For the unguided jacks (D1, D2, D3, M2) the screw rocking on its nut and hinging under the head is the weak pair at most loads, so a wider base alone gains little: M2 is allowed 1.04 times what D1-B is at 2 degrees. A stouter screw built into a guide moves the weak pair to the base at light loads and to the screw root at heavy ones, and M1-F is allowed 1.39 times D1-B.

The solid model confirms the bending stress the hand formula predicts when the load is off the screw axis (D1-B, 4 in (102 mm) exposed):

| quantity | solid_fe | closed_form | ratio |
|---|---|---|---|
| axial stress per kip, psi (0.5 in (12.7 mm) above the nut) | 1,769 | 1,776 | 0.996 |
| bending stress per 100 lb (445 N) sideways at the head, psi | 5,862 | 5,874 | 0.998 |
| extreme-fiber stress at 5 kip (22.2 kN), load 1 deg off the screw axis, psi | 14,694 | 14,741 | 0.997 |
| extreme-fiber stress at 5 kip (22.2 kN), load 2 deg off the screw axis, psi | 20,545 | 20,604 | 0.997 |
| extreme-fiber stress at 5 kip (22.2 kN), load 3 deg off the screw axis, psi | 26,402 | 26,474 | 0.997 |
| extreme-fiber stress at 5 kip (22.2 kN), load 5 deg off the screw axis, psi | 38,153 | 38,250 | 0.997 |

**F8. A swivel head trades screw bending for sway resistance.** M1 (swivel) keeps moment out of the screw from a beam that is not square to the jack, but free-standing it is allowed 3.1 kip (13.8 kN) at 2 degrees against 5.1 kip (22.7 kN) for the same jack with a fixed head (M1-F). A swivel head on an unguided screw would leave the screw as a link pinned at the top and rocking on its nut at the bottom; an early trial of that combination was unstable in the stack model and was dropped. A swivel head needs a guide sleeve.

![H vs lean](../results/figs/L2_H_vs_lean.png)

**F9. When the house is braced the jack cannot fall, but a leaning jack pushes the house.** `results/tables/sideways_force_vs_lean.csv` gives the sideways force as a percentage of the vertical load; negative values are thrust on the house. Several leaning jacks push the same way, which is how a house walks off its supports.

## 6. Buckling

| variant | height_in | nodes | solid_fe_pcr_kip | beam_fe_pcr_kip | ratio | screw_only_euler_kip | screw_yield_kip |
|---|---|---|---|---|---|---|---|
| D1-B | 18.4 | 33,601 | 61.4 | 66.1 | 0.93 | 75.9 | 20.3 |
| D1-D | 42.4 | 66,681 | 24.9 | 24.8 | 1 | 75.9 | 20.3 |
| D3-B | 22.4 | 47,703 | 55.2 | 60.9 | 0.905 | 54.8 | 32.7 |
| M1-F | 19.8 | 50,511 | 92.8 | 104 | 0.895 | 89.6 | 28.2 |
| C1 | 18.9 | 33,730 | 74.4 | 84.2 | 0.884 | 54.6 | 20.3 |
| C1A | 18.6 | 36,385 | 115 | 119 | 0.97 | 116 | 28.2 |
| S1 | 19.5 | 44,734 | 121 | 120 | 1.002 | 200 | 40.4 |
| J1 | 18 | 24,501 | 25.3 | 27.5 | 0.918 | 19.7 | 11.1 |

**F10. Elastic buckling does not govern short jacks.** Whole-jack elastic buckling loads (fixed base, free head) are 1.7 to 4.1 times the screw's yield load for the jacks under 2 ft (0.610 m), and 1.2 times for the 42 in (1,067 mm) D1-D. Yield of the screw, crushing of the wood and rocking come first. Column buckling of the pipe body starts to matter above about 3 ft (0.914 m) for 2 in (50.8 mm) pipe when free to sway, and for timber posts at any practical height; the AISC and NDS column curves in Layer 1 cover both.

![pipe columns](../results/figs/L1_pipe_columns.png)

![screw vs extension](../results/figs/L1_screw_vs_extension.png)

## 7. What the jack stands on, and what is above it

| site | variant | height_in | plumb_allow_lb | tip_deg_at_3kip | tip_deg_at_6kip | allow_at_2deg_lb | allow_at_5deg_lb |
|---|---|---|---|---|---|---|---|
| S0 wood pad, 4x6 beam | D1-B | 18.4 | 8,650 | 6.02 | 3.45 | 3,670 | 1,630 |
| S0 wood pad, 4x6 beam | D3-B | 22.4 | 8,650 | 6 | 4.99 | 4,630 | 2,390 |
| S0 wood pad, 4x6 beam | M1-F | 19.8 | 10,630 | 9.67 | 5.4 | 5,090 | 2,580 |
| S0 wood pad, 4x6 beam | M1 | 19.8 | 10,230 | 5.59 | 2.65 | 3,060 | 1,360 |
| S1 one 4x4 block (3.5 wide) | D1-B | 21.9 | 8,650 | 5.06 | 2.9 | 3,220 | 1,230 |
| S1 one 4x4 block (3.5 wide) | D3-B | 25.9 | 8,650 | 5.2 | 4.32 | 4,390 | 1,470 |
| S1 one 4x4 block (3.5 wide) | M1-F | 23.2 | 10,630 | 7.06 | 4.59 | 4,680 | 2,240 |
| S1 one 4x4 block (3.5 wide) | M1 | 23.2 | 10,230 | 3.56 | 2.25 | 2,670 | 0 |
| S2 three 4x4 blocks stacked in line | D1-B | 28.9 | 8,650 | 3.84 | 2.2 | 2,610 | 0 |
| S2 three 4x4 blocks stacked in line | D3-B | 32.9 | 8,650 | 4.09 | 3.4 | 3,920 | 0 |
| S2 three 4x4 blocks stacked in line | M1-F | 30.2 | 10,630 | 5.44 | 3.53 | 3,880 | 1,640 |
| S2 three 4x4 blocks stacked in line | M1 | 30.2 | 10,230 | 2.74 | 1.73 | 2,130 | 0 |
| S3 two 2x6 flat shims | D1-B | 21.4 | 8,650 | 5.18 | 2.97 | 3,280 | 1,290 |
| S3 two 2x6 flat shims | D3-B | 25.4 | 8,650 | 5.3 | 4.41 | 4,420 | 1,600 |
| S3 two 2x6 flat shims | M1-F | 22.8 | 10,630 | 8.42 | 4.69 | 4,750 | 2,280 |
| S3 two 2x6 flat shims | M1 | 22.8 | 10,230 | 4.86 | 2.3 | 2,720 | 1,160 |
| S3b two 2x4 flat shims (3.5 wide) | D1-B | 21.4 | 8,650 | 5.18 | 2.97 | 3,280 | 1,290 |
| S3b two 2x4 flat shims (3.5 wide) | D3-B | 25.4 | 8,650 | 5.3 | 4.41 | 4,420 | 1,600 |
| S3b two 2x4 flat shims (3.5 wide) | M1-F | 22.8 | 10,630 | 7.21 | 4.69 | 4,750 | 2,280 |
| S3b two 2x4 flat shims (3.5 wide) | M1 | 22.8 | 10,230 | 3.64 | 2.3 | 2,720 | 0 |
| S4 one 6x6 block | D1-B | 23.9 | 6,560 | 4.64 | 2.66 | 3,020 | 1,000 |
| S4 one 6x6 block | D3-B | 27.9 | 8,650 | 4.82 | 4.01 | 4,250 | 940 |
| S4 one 6x6 block | M1-F | 25.2 | 10,630 | 7.59 | 4.23 | 4,440 | 2,070 |
| S4 one 6x6 block | M1 | 25.2 | 10,230 | 4.38 | 2.07 | 2,490 | 980 |
| S5 crossed 4x4 crib, 3 per layer, 2 layers | D1-B | 25.4 | 8,650 | 4.37 | 2.5 | 2,880 | 820 |
| S5 crossed 4x4 crib, 3 per layer, 2 layers | D3-B | 29.4 | 8,650 | 4.58 | 3.81 | 4,150 | 540 |
| S5 crossed 4x4 crib, 3 per layer, 2 layers | M1-F | 26.8 | 10,630 | 7.17 | 3.99 | 4,260 | 1,950 |
| S5 crossed 4x4 crib, 3 per layer, 2 layers | M1 | 26.8 | 10,230 | 4.13 | 1.96 | 2,360 | 1,010 |
| S6 as S5, 4 layers | D1-B | 32.4 | 8,650 | 3.42 | 1.96 | 2,360 | 0 |
| S6 as S5, 4 layers | D3-B | 36.4 | 8,650 | 3.7 | 3.08 | 3,710 | 0 |
| S6 as S5, 4 layers | M1-F | 33.8 | 10,630 | 5.69 | 3.16 | 3,590 | 1,470 |
| S6 as S5, 4 layers | M1 | 33.8 | 10,230 | 3.28 | 1.55 | 1,920 | 0 |
| S7 wood pad + 4x6 header flat under beam | D1-B | 21.9 | 9,890 | 5.06 | 2.9 | 3,220 | 1,230 |
| S7 wood pad + 4x6 header flat under beam | D3-B | 25.9 | 9,890 | 5.74 | 4.86 | 4,900 | 2,210 |
| S7 wood pad + 4x6 header flat under beam | M1-F | 23.2 | 14,810 | 8.74 | 4.54 | 4,620 | 2,220 |
| S7 wood pad + 4x6 header flat under beam | M1 | 23.2 | 10,230 | 3.95 | 2.2 | 2,620 | 0 |
| S7b wood pad + 6x6 header under beam | D1-B | 23.9 | 6,560 | 4.64 | 2.66 | 3,020 | 1,050 |
| S7b wood pad + 6x6 header under beam | D3-B | 27.9 | 6,560 | 4.92 | 3.7 | 3,610 | 1,120 |
| S7b wood pad + 6x6 header under beam | M1-F | 25.2 | 10,080 | 7.94 | 4.16 | 4,330 | 2,040 |
| S7b wood pad + 6x6 header under beam | M1 | 25.2 | 10,080 | 3.51 | 2 | 2,400 | 0 |
| S8 wet lumber (>19 % MC), wood pad | D1-B | 18.4 | 5,800 | 5.92 | 3.45 | 3,070 | 1,630 |
| S8 wet lumber (>19 % MC), wood pad | D3-B | 22.4 | 5,800 | 5.51 | 4 | 3,770 | 1,600 |
| S8 wet lumber (>19 % MC), wood pad | M1-F | 19.8 | 7,120 | 9.23 | 4.96 | 3,940 | 2,390 |
| S8 wet lumber (>19 % MC), wood pad | M1 | 19.8 | 7,120 | 5.59 | 2.65 | 2,890 | 1,360 |

![cribbing](../results/figs/L2_cribbing_header.png)

**F11.** Every block under the jack raises it, and the lean it tolerates falls with height. For D1-B at 3 kip (13.3 kN) the tip-over lean is 6.0 degrees on a pad, 5.2 on two flat 2x6 shims, 4.4 on a two-layer crossed crib, 5.1 on a single 4x4 and 3.8 on three 4x4s stacked in line. With this jack the loss comes mostly from the added height, because the screw and not the footing is the weak pair of hinges; a narrow footing matters most at light loads and for the stouter M1 builds. A 6x6 block carries the lower timber bearing value (375 psi (2.59 MPa) against 565 psi (3.90 MPa)). Wet lumber, which includes most freshly bought treated stock, loses a third of its bearing value: D1-B drops from 8.7 to 5.8 kip (25.8 kN) plumb. A 4x6 header laid flat along the beam raises the plumb allowable (8.7 to 9.9 kip (44.0 kN) for D1-B) because the head plate no longer bears on the 3.5 in (88.9 mm) beam alone.

## 8. Tall lifts

3 in Schedule 40 body with the M1-F head and base, free-standing. A kink is the angular misfit at a mid-height joint.

| height_in | joint | loads_without_answer | tip_load_at_1deg_lb | allow_at_1deg_lb | allow_at_3deg_lb |
|---|---|---|---|---|---|
| 24 | one-piece or flanged pipe | 1 | 14,920 | 5,970 | 3,390 |
| 24 | threaded coupling, 0.5 deg kink | 0 | 13,220 | 5,290 | 2,970 |
| 24 | threaded coupling, 1 deg kink | 0 | 11,480 | 4,590 | 2,650 |
| 24 | sloppy sleeve, 2 deg kink | 0 | 8,480 | 3,390 | 2,170 |
| 36 | one-piece or flanged pipe | 0 | 13,220 | 5,290 | 2,380 |
| 36 | threaded coupling, 0.5 deg kink | 0 | 10,570 | 4,230 | 2,080 |
| 36 | threaded coupling, 1 deg kink | 0 | 8,490 | 3,400 | 1,800 |
| 36 | sloppy sleeve, 2 deg kink | 0 | 5,950 | 2,380 | 1,340 |
| 48 | one-piece or flanged pipe | 1 | 11,490 | 4,590 | 1,800 |
| 48 | threaded coupling, 0.5 deg kink | 0 | 8,490 | 3,400 | 1,480 |
| 48 | threaded coupling, 1 deg kink | 0 | 6,630 | 2,650 | 1,210 |
| 48 | sloppy sleeve, 2 deg kink | 0 | 4,500 | 1,800 | 850 |
| 60 | one-piece or flanged pipe | 1 | 9,760 | 3,910 | 1,340 |
| 60 | threaded coupling, 0.5 deg kink | 0 | 6,980 | 2,790 | 1,070 |
| 60 | threaded coupling, 1 deg kink | 0 | 5,450 | 2,180 | 850 |
| 60 | sloppy sleeve, 2 deg kink | 0 | 3,360 | 1,340 | 0 |
| 72 | one-piece or flanged pipe | 0 | 8,490 | 3,400 | 1,030 |
| 72 | threaded coupling, 0.5 deg kink | 0 | 5,950 | 2,380 | 640 |
| 72 | threaded coupling, 1 deg kink | 0 | 4,510 | 1,800 | 0 |
| 72 | sloppy sleeve, 2 deg kink | 0 | 2,570 | 1,030 | 0 |
| 96 | one-piece or flanged pipe | 0 | 6,630 | 2,650 | 0 |
| 96 | threaded coupling, 0.5 deg kink | 0 | 4,510 | 1,800 | 0 |
| 96 | threaded coupling, 1 deg kink | 0 | 3,020 | 1,210 | 0 |
| 96 | sloppy sleeve, 2 deg kink | 0 | 0 | 0 | 0 |

![tall extension](../results/figs/L2_tall_extension.png)

**F12. Pipe extensions.** Cutting pipe threads removes roughly half the wall at the thread root (an estimate, not modeled), which still leaves more squash strength than the wood allows. The real cost of a threaded joint is angular misfit: any kink at the joint acts like extra lean, and the taller the jack the more it costs. Prefer a one-piece pipe cut to length, or a flanged joint (plates welded square to both pipe ends and bolted). Malleable-iron fittings are castings without a structural rating and were not analyzed as load-bearing parts.

Timber post on a 1-1/4 in (31.8 mm) Acme post jack, Southern Pine No.2 4x4:

| shore_height_ft | plumb_allow_lb | governs | allow_at_1deg_lb | allow_at_2deg_lb | tip_deg_at_3kip |
|---|---|---|---|---|---|
| 2 | 6,400 | base: bearing on wood block (side grain) | 3,710 | 3,170 | 5.8 |
| 3 | 6,400 | base: bearing on wood block (side grain) | 3,410 | 2,640 | 3.85 |
| 4 | 6,400 | base: bearing on wood block (side grain) | 3,100 | 2,100 | 2.87 |
| 5 | 6,400 | base: bearing on wood block (side grain) | 2,790 | 1,560 | 2.28 |
| 6 | 6,400 | base: bearing on wood block (side grain) | 2,450 | 1,020 | 1.89 |
| 8 | 6,250 | timber post: NDS column (Ke=1.0, CD=1.0) | 1,730 | 0 | 1.37 |

![posts](../results/figs/L1_sp_post_columns.png)

![ellis benchmark](../results/figs/L1_benchmark_ellis_vs_nds.png)

**F13. 4x4 timber columns.** The post itself is adequate to about 6 ft (1.83 m); what limits the shore is bearing of the 4 in (102 mm) plate and of the post end on pine side grain, and above all sideways stability: a 6 ft (1.83 m) shore on a 4 in (102 mm) plate is not a free-standing support. Nail or lag both ends, or brace it.

**F14. Telescoping jacks.** The 1/2 in (12.7 mm) A307 pin in double shear sets the limit at 5.3 kip (23.6 kN). Resting the pin on the cut rim of the outer pipe gives two line contacts; pinning through both pipes removes that. The slip fit adds 0.4 degree (2 in (50.8 mm) 2-1/2 in (63.5 mm) pipe) to 0.9 degree (2-1/2 in (63.5 mm) 3 in (76.2 mm) pipe) of built-in lean at 13 in (330 mm) of overlap.

## 9. Answers to the open questions in the project note

| Question | Answer |
|---|---|
| Q1. 1 in (25.4 mm) bolt at 10 tpi | Not a standard pitch. Taken as 1 in-8 UNC. Could not be confirmed from the article. |
| Q2. Material grades | A53-B pipe 35 ksi (241 MPa), A36 plate 36 ksi (248 MPa), A307 bolt 60 ksi (414 MPa) tensile (yield taken as 36 ksi (248 MPa)), low-carbon rod 36 ksi (248 MPa). B7 rod would triple the screw's own capacity but nothing else. |
| Q3. Thread stripping and nut bearing | Stripping allowable is about 3 times the screw's column allowable with a full nut; never governs. Flank pressure limits turning under load (section 4). |
| Q4. Screw buckling vs extension | `results/figs/L1_screw_vs_extension.png`. A 1 in (25.4 mm) mild-steel bolt keeps about 10.8 kip (48.0 kN) allowable at 5 in (127 mm) exposed and about 9 kip (40.0 kN) at 8 in (203 mm); yield and bending govern before elastic buckling. |
| Q5. Whole-assembly buckling | Sections 5 to 8. Rocking on the bearing surfaces, not elastic buckling, is the stability limit for stacks under about 4 ft (1.22 m). |
| Q6. Cap and top plate bending | Section 3 (cap) and F3 (head plate). |
| Q7. Weld sizing | A 3/16 in (4.8 mm) fillet all around the pipe carries more than the wood allows in every variant, with no credit for end bearing. Weld quality is the unknown, not weld size. |
| Q8. Out-of-plumb tolerance | The lean table in section 5 and each design sheet. |
| Q9. Base bearing | On pine the base plate is checked like the head. On concrete a 4 in (102 mm) plate at 5 kip (22.2 kN) is 310 psi (2.14 MPa), far below concrete bearing strength. Pads on soil are sized in `site_kit.md` and section 5 of `mcilhenny.md` against a presumptive soil value. |
| Q10. Torque | Section 4. |
| Q11. Safety factor | AISC allowable factors for steel (1.67 and 2.00), NDS values for wood, 2.5 on the mean tip-over load for free-standing stability. A shop-built jack should also be proof-loaded. |
| Q12. Corrosion allowance | Not analyzed. Paint or galvanize anything left under the house; a jack left in place should meet the IRC minimum of 3 in Schedule 40 pipe. |
| Q13. Wood bearing values | Confirmed: 565 psi (3.90 MPa) for Southern Pine No.2 dimension lumber, 375 psi (2.59 MPa) for 5x5 and larger timbers, x 0.67 wet. The bearing-area factor Cb adds 7 to 12 % for plates 3 to 5 in (127 mm) long. |

## 10. Proposed changes

All use material from a steel yard and a fastener house: A53-B Schedule 40 and 80 pipe, A36 plate, Acme or all-thread rod with matching steel nuts. Stick (E7018 or E6011) or self-shielded flux core (E71T-11, which is covered for plate up to 1/2 in (12.7 mm)) both suit.

**The design search in `optimization.md` gives the recommended builds: C1A and C1 (cost) and S1 (strength).** They meet every demand of the worked house in `mcilhenny.md`; build sheets are in `portfolio/C1A.md`, `portfolio/C1.md` and `portfolio/S1.md`. Each can be built with a welded head or a rocker head that follows a sloping beam (`head_options.md`). The M1 designs below came first and are kept for comparison: S1 carries more sideways load than M1-H for less weight and cost, and the M1 screws may not be turned under a leading pier unless a second nut is added.

| variant | plumb and braced, lb (kN) | free-standing 1° | 2° | 3° | 5° | turn under load, lb (kN) |
|---|---|---|---|---|---|---|
| D1-B | 8,650 (38.5) | 4,920 | 3,670 | 2,700 | 1,630 | 1,980 (8.81) |
| M2 | 8,650 (38.5) | 5,060 | 3,800 | 2,820 | 1,760 | 1,980 (8.81) |
| M1 | 10,230 (45.5) | 4,920 | 3,060 | 2,170 | 1,360 | 3,270 (14.5) |
| M1-F | 10,630 (47.3) | 6,440 | 5,090 | 3,930 | 2,580 | 3,270 (14.5) |
| M1-H | 14,810 (65.9) | 7,340 | 5,190 | 3,900 | 2,550 | 3,270 (14.5) |
| C1 | 8,800 (39.1) | 4,970 | 3,600 | 2,650 | 1,490 | 6,230 (27.7) |
| S1 | 15,330 (68.2) | 9,220 | 8,250 | 6,770 | 4,480 | 9,400 (41.8) |

**C1 (cost build).** 2 in Schedule 40 pipe; base, cap and head all from one 3/8 x 4 flat bar (4 x 4, 4 x 4 and 4 x 6); 1 in-8 all-thread with a 2-3/4 in (69.8 mm) coupling nut as the jacking nut and a plain nut welded on the bottom as the stop; 3 in (76.2 mm) or less of screw exposed.

**S1 (strength build).** 2 in Schedule 40 pipe; 6 x 6 x 3/8 base with four lag holes; 4 x 4 x 3/8 cap; 1-1/2 in-4 Acme screw with two heavy nuts tack-welded together; 4 x 8 x 3/4 head along the beam with two lag holes; 3 in (76.2 mm) or less of screw exposed. The nut sits over the pipe wall, so the cap plate does not bend.

**M1-F / M1-H (earlier proposal).**
- Body: 3 in Schedule 40 pipe, the IRC minimum size for a steel column, cut square.
- Base: 6 x 6 x 1/2 plate. Drill four 3/8 in (9.5 mm) holes in the corners so it can be lagged to the pad or crib.
- Cap: 4-1/2 x 4-1/2 x 1/2 plate, hole drilled 1/16 in (1.6 mm) over the screw. Drill it; do not torch it.
- Guide: 5 in (127 mm) of 1-1/4 in Schedule 80 pipe (bore 1.278 in (32.5 mm)) welded under the cap plate, so the screw is held square instead of rocking on its nut.
- Screw: 1-1/4 in-5 Acme rod with a heavy steel nut 1-1/4 in (31.8 mm) tall, a hardened washer under the nut, grease on thread and seat.
- Stop: a half nut welded to the bottom of the screw so it cannot be run out of the guide (OSHA requires a positive stop).
- Head: 5 x 5 x 1/2 plate (M1-F) or 4 x 8 x 3/4 plate laid along the beam (M1-H), welded square to the screw end, with two drilled holes for lag screws into the beam.
- Keep 5 in (127 mm) or less of screw exposed. For more height use a longer pipe.

**M1 (swivel head).** As M1-F, but the head plate sits loose on the domed screw end inside a 1 in (25.4 mm) tall cup cut from 1-1/2 in (38.1 mm) pipe. Use it where the beam soffit is not square to the jack and the house is braced.

**M2 (retrofit of an existing D1 jack).** Weld on a 6 x 6 x 1/2 base and a 4 x 4 x 1/2 head plate; use hold-only with 3 in (76.2 mm) or less of bolt exposed.

**Details that apply to every build.**
- Head plate at least 1/2 in (12.7 mm) thick; never a bare nut against wood.
- 3/8 in (9.5 mm) cap plate on 2 in (50.8 mm) pipe, 1/2 in (12.7 mm) on 3 in (76.2 mm) pipe.
- Fillet welds 3/16 in (4.8 mm) all around both ends of the pipe; tack opposite sides first and check the plates are square to the pipe before welding out.
- Telescoping bodies: pin through both pipes with a 5/8 in (15.9 mm) pin or a Grade 8 bolt, at least 12 in (305 mm) of overlap.
- Mark each jack with its allowable load. Proof-load it in a press or against a gauged bottle jack before first use.
- Galvanized pipe gives off zinc fume when welded: grind the coating back and ventilate.

## 11. What has not been done

The full account, consideration by consideration and build by build, is [`evidence.md`](evidence.md). In short:

- No physical test. Weld quality, real material strength and thread fit are assumed.
- The solid cases named in this page's sections 3 and 6 bond every joint. Later cases have contact with lift-off, friction, yielding steel and crushing wood (cap plate under a loose nut, recessed bases, sloping beams, sideways pushes, cribs, lapped shores: `solid_cases.md`); welds and threads are in no solid model.
- Creep of wood under a long hold, outside the tall-post check.
- Out-of-plane and torsional behavior; the stack model is two-dimensional in the weak direction.
- Measured soil or pier capacity under the jack, and the beam's own bending and shear at the lift point.
- Selected cases were repeated in SolidWorks Simulation (`solidworks/comparison/`); racking, slope and contact cases were not.
