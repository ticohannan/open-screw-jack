# Toe-jack carriage for a bottle jack

Made by `analysis/tools/T05_toe_carriage.py` (`osj/tools/toe.py`). **A screening design: hand checks and coarse solid models only, not built, not tested.** Read the notice on the [guide](../guide.md) first.

A bottle jack is cheap and strong but about 7 in (178 mm) tall, so it cannot get under a beam that has sunk close to the ground. A toe-jack carriage is a welded frame that rides on the jack's ram and reaches down in front of it to a toe near the ground. The low-gap screw jacks X1 and X2 ([`low_clearance.md`](../low_clearance.md)) need about 5-1/2 in (140 mm) under the beam; the toe goes under much less. It lifts; it does not hold. Once the beam is up, a crib or a screw jack takes the load and the carriage comes out.

## How it works

![TJ4 side view](../../results/figs/T05_toe_TJ4.png)

The ram pushes straight up on the seat plate. The toe's load is `e` in front of the ram, so the frame wants to turn; the sleeve stops that by pressing sideways on the mast at its two ends. The ram therefore carries no side load, and the mast and its weld to the base plate carry the moment P x e. The base plate runs forward under the toe, because the load's line is at the toe, not at the jack.

## The two builds

|  | TJ4 | TJ12 |
|---|---|---|
| what it is for | for the 4 ton jack: lifts a leading pier of the worked house | for the 12 ton low-profile jack: sized for the braced load of the worked house and just short of it; TJ4 is the build to make for that house |
| bottle jack (example) | Pittsburgh 4 ton bottle jack, Harbor Freight item 56684, rated 8,000 lb (35.6 kN) | Pittsburgh 12 ton low-profile bottle jack, Harbor Freight item 56738, rated 24,000 lb (106.8 kN) |
| **rating on the toe (first yield)** | **5,270 lb (23.4 kN)** | **4,960 lb (22.1 kN)** |
| governed by | solid model: mast wall, inside, the mast at its own size, leaning in the sleeve as its play leaves it (2026-12-21) | solid model: mast wall, inside, the mast at its own size, leaning in the sleeve as its play leaves it (2026-12-21) |
| de-rated: beam on the outer third of the lip | 4,110 lb (18.3 kN) (below the load sized for) | 3,490 lb (15.5 kN) (below the load sized for) |
| de-rated: beam on one side third of the lip's width | 4,630 lb (20.6 kN) | 4,220 lb (18.8 kN) (below the load sized for) |
| usable on the ground, clay at the code value (best kit pad; [`soil.md`](../soil.md)) | 5,270 lb (23.4 kN); target: reached on pad C | 4,960 lb (22.1 kN); target: not reached (the carriage) |
| usable on the ground, worst Houston clay (best kit pad) | 4,910 lb (21.8 kN); target: reached on pad C | 4,580 lb (20.4 kN); target: not reached (the carriage) |
| lowest hand check | 5,680 lb (25.3 kN): toe on the beam's underside: side-grain bearing | 5,840 lb (26.0 kN): toe to apron: double-bevel groove weld |
| lowest first yield in the solid models rated on | 5,270 lb (23.4 kN) | 4,960 lb (22.1 kN) |
| target it was sized for | 4,560 lb (20.3 kN) | 6,080 lb (27.0 kN) (**not met**) |
| smallest gap the toe goes under | 1-5/8 in (41 mm) | 1-5/8 in (41 mm) |
| lift in one setting (the jack's hydraulic stroke, estimated*) | 3.7 in (94 mm) | 4.1 in (103 mm) |
| height overall, jack down | 17.1 in (434 mm) | 18.1 in (459 mm) |
| toe load to ram axis, e | 4.06 in (103 mm) | 5.00 in (127 mm) |
| carriage and base, without the jack | 85 lb (39 kg) | 102 lb (46 kg) |
| force the jack gives at the rating, mast greased / dry | 6,183 lb (27.5 kN) / 9,495 lb (42.2 kN) | 6,018 lb (26.8 kN) / 9,854 lb (43.8 kN) |
| play of the sleeve on the mast | 1.5 deg | 0.4 deg |
| material, one carriage with its jack | $736.46 | $675.24 |
| material each, four carriages | $273.20 (43 % at estimated prices) | $314.83 (82 % at estimated prices) |

\* The maker lists the lowest and highest saddle heights; the split between hydraulic stroke and extension screw is not listed and is taken as 55 % stroke. The ram is taken on the center of the jack's base. Measure the jack in hand before cutting.

![TJ12 side view](../../results/figs/T05_toe_TJ12.png)

## Against the low-gap screw jacks

|  | gap needed under the beam | rating | lifts or holds | material each | weight |
|---|---|---|---|---|---|
| [X1](../portfolio/X1.md): low-clearance cost build | 5-1/2 in (140 mm) | 6,230 lb (27.7 kN) | lifts by its screw and holds | $70.82 in a batch of 4 | 8 lb (36 N) |
| [X2](../portfolio/X2.md): low-clearance strength build | 6-1/2 in (165 mm) | 9,400 lb (41.8 kN) | lifts by its screw and holds | $149.77 in a batch of 4 | 19 lb (85 N) |
| TJ4: carriage with a Pittsburgh 4 ton bottle jack | 1-5/8 in (41 mm) | 5,270 lb (23.4 kN) | lifts only; the load goes onto a crib or a screw jack | $273.20 in a batch of 4, jack included | 93 lb (414 N) with the jack |
| TJ12: carriage with a Pittsburgh 12 ton low-profile bottle jack | 1-5/8 in (41 mm) | 4,960 lb (22.1 kN) | lifts only; the load goes onto a crib or a screw jack | $314.83 in a batch of 4, jack included | 114 lb (507 N) with the jack |

Reading it: TJ4 gets under 0.30 of the gap X1 needs, at 3.9 times X1's material cost and 12 times its weight. It bears on only the first 3 in (76.2 mm) of the beam's underside, at the beam's edge; X1 and X2 bear on the full width. Use the carriage to raise a sunken beam far enough to get X1, X2 or a crib under it.

## Checks

Hand formulas at first yield (36 ksi (248 MPa) plate, 35 ksi (241 MPa) pipe; fillets at 0.30 x 70 ksi (483 MPa) on the throat; wet side-grain bearing). The dry-mast row is shown and not rated, because the mast is greased in use. The rating at the top of the page is the lowest of these rows and of the solid models below.

### TJ4

| check | allowable load on the toe | how |
|---|---|---|
| bottle jack: force to lift, mast dry | 4,440 lb (19.8 kN) | rated 8,000 lb (35.6 kN); sleeve drag at friction 0.74 over a 7.5 in (190 mm) lever |
| toe on the beam's underside: side-grain bearing | 5,680 lb (25.3 kN) | 6 x 2.5 in (152 x 63.5 mm) of the beam's edge at 379 psi (2.61 MPa) (wet) |
| mast to base plate: fillet all around | 5,930 lb (26.4 kN) | 0.25 in (6.3 mm) fillet on the 2.875 in (73 mm) circle, weld modulus pi d^2 / 4 x throat |
| toe to apron: double-bevel groove weld | 6,660 lb (29.6 kN) | the apron's foot beveled 0.375 in (9.5 mm) from both faces at 45 deg and filled in passes, no back-gouging, with a 0.25 in (6.3 mm) fillet over each side: a partial-penetration groove with effective throats of 0.326 in (8.3 mm), 21,000 psi (145 MPa) on them; two 0.25 in (6.3 mm) fillets alone would give 13,099 lb (58.3 kN) |
| bottle jack: force to lift, mast greased | 6,820 lb (30.3 kN) | rated 8,000 lb (35.6 kN); sleeve drag at friction 0.16 over a 7.5 in (190 mm) lever |
| base plate: bending in front of the jack | 8,040 lb (35.8 kN) | the plate 5.5 in (140 mm) beyond the jack's base, pushed up by the pad; the jack's own base and the mast are not counted as stiffening |
| mast: bending below the sleeve | 8,650 lb (38.5 kN) | 2-1/2" Sch 40 pipe, S = 1.005 in3, moment P x 4.06 in; A53-B, 35 ksi (241 MPa) |
| base plate on its wood pad: side-grain bearing at the front edge | 8,860 lb (39.4 kN) | the load's line is 3.53 in (89.7 mm) in front of the plate's center: triangle of pressure over 9.8 in (249 mm), 379 psi (2.61 MPa), x 1.25 for a plate that is not rigid |
| arms to sleeve: fillets | 9,750 lb (43.4 kN) | four 0.25 in (6.3 mm) fillets 4 in (102 mm) long, as a line group in bending |
| apron: tension and bending through its thickness | 11,570 lb (51.5 kN) | P / A + 6 P x 1.625 / (w t^2): the toe's moment goes up the apron to the arms |
| toe plate: bending at the apron's face | 12,960 lb (57.6 kN) | strip formula, arm 1.25 in (31.8 mm), x 1.25 from the solid toe-plate runs |
| arms: bending over the ram | 17,720 lb (78.8 kN) | two bars on edge, S = 2.00 in3, moment P x 4.06 in between the ram and the sleeve |
| doubler to base plate: fillets all around | 64,000 lb (284.7 kN) | 0.25 in (6.3 mm) fillets on the doubler's four edges (6 x 8.06 in (152 x 205 mm)) as a line group in bending, moment P x 4.06 in; the jack's thrust bears through the doubler |

### TJ12

| check | allowable load on the toe | how |
|---|---|---|
| toe to apron: double-bevel groove weld | 5,840 lb (26.0 kN) | the apron's foot beveled 0.375 in (9.5 mm) from both faces at 45 deg and filled in passes, no back-gouging, with a 0.25 in (6.3 mm) fillet over each side: a partial-penetration groove with effective throats of 0.326 in (8.3 mm), 21,000 psi (145 MPa) on them; two 0.25 in (6.3 mm) fillets alone would give 11,477 lb (51.1 kN) |
| toe on the beam's underside: side-grain bearing | 6,810 lb (30.3 kN) | 6 x 3 in (152 x 76.2 mm) of the beam's edge at 379 psi (2.61 MPa) (wet) |
| mast to base plate: fillet all around | 7,140 lb (31.8 kN) | 0.25 in (6.3 mm) fillet on the 3.5 in (88.9 mm) circle, weld modulus pi d^2 / 4 x throat |
| base plate: bending in front of the jack | 7,300 lb (32.5 kN) | the plate 6.0 in (152 mm) beyond the jack's base, pushed up by the pad; the jack's own base and the mast are not counted as stiffening |
| arms to sleeve: fillets | 7,920 lb (35.2 kN) | four 0.25 in (6.3 mm) fillets 4 in (102 mm) long, as a line group in bending |
| base plate on its wood pad: side-grain bearing at the front edge | 9,540 lb (42.4 kN) | the load's line is 4.50 in (114 mm) in front of the plate's center: triangle of pressure over 10.5 in (267 mm), 379 psi (2.61 MPa), x 1.25 for a plate that is not rigid |
| apron: tension and bending through its thickness | 10,120 lb (45.0 kN) | P / A + 6 P x 1.875 / (w t^2): the toe's moment goes up the apron to the arms |
| toe plate: bending at the apron's face | 10,800 lb (48.0 kN) | strip formula, arm 1.5 in (38.1 mm), x 1.25 from the solid toe-plate runs |
| mast: bending below the sleeve | 11,370 lb (50.6 kN) | 3" Sch 40 pipe, S = 1.625 in3, moment P x 5.00 in; A53-B, 35 ksi (241 MPa) |
| bottle jack: force to lift, mast dry | 12,080 lb (53.7 kN) | rated 24,000 lb (107 kN); sleeve drag at friction 0.74 over a 7.5 in (190 mm) lever |
| arms: bending over the ram | 14,400 lb (64.1 kN) | two bars on edge, S = 2.00 in3, moment P x 5.00 in between the ram and the sleeve |
| bottle jack: force to lift, mast greased | 19,780 lb (88.0 kN) | rated 24,000 lb (107 kN); sleeve drag at friction 0.16 over a 7.5 in (190 mm) lever |
| doubler to base plate: fillets all around | 69,290 lb (308.2 kN) | 0.25 in (6.3 mm) fillets on the doubler's four edges (6 x 10.00 in (152 x 254 mm)) as a line group in bending, moment P x 5.00 in; the jack's thrust bears through the doubler |

### Solid models (case f20)

Two linear models of each build: the carriage alone, held sideways where the sleeve's ends bear on the mast and vertically on the seat; and the mast on its base plate on a wood pad, loaded by the sleeve's two side forces and the jack. Stress read 3 mm clear of welded corners; nominal stress by the hand formula beside it.

| build | model | mesh | nodes | where | solid, psi per 1,000 lb (4.45 kN) on the toe | hand, psi per 1,000 lb (4.45 kN) | solid / hand | first yield by the solid |
|---|---|---|---|---|---|---|---|---|
| TJ12 | carriage | 0.12 in (3 mm) | 607,921 | apron | 3,765 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 | carriage | 0.15 in (3.8 mm) | 315,704 | apron | 3,770 | 3,556 | 1.06 | 9,550 lb (42.5 kN) |
| TJ12 | carriage | 0.2 in (5.1 mm) | 154,333 | apron | 3,766 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 | carriage | 0.3 in (7.6 mm) | 61,769 | apron | 3,764 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 | carriage | 0.12 in (3 mm) | 607,921 | arms | 4,712 | 2,500 | 1.88 | 7,640 lb (34.0 kN) |
| TJ12 | carriage | 0.15 in (3.8 mm) | 315,704 | arms | 4,728 | 2,500 | 1.89 | 7,610 lb (33.9 kN) |
| TJ12 | carriage | 0.2 in (5.1 mm) | 154,333 | arms | 4,380 | 2,500 | 1.75 | 8,220 lb (36.6 kN) |
| TJ12 | carriage | 0.3 in (7.6 mm) | 61,769 | arms | 6,174 | 2,500 | 2.47 | 5,830 lb (25.9 kN) |
| TJ12 | carriage | 0.12 in (3 mm) | 607,921 | toe | 2,230 | 2,667 | 0.84 | 16,150 lb (71.8 kN) |
| TJ12 | carriage | 0.15 in (3.8 mm) | 315,704 | toe | 2,215 | 2,667 | 0.83 | 16,260 lb (72.3 kN) |
| TJ12 | carriage | 0.2 in (5.1 mm) | 154,333 | toe | 2,145 | 2,667 | 0.80 | 16,780 lb (74.6 kN) |
| TJ12 | carriage | 0.3 in (7.6 mm) | 61,769 | toe | 2,097 | 2,667 | 0.79 | 17,170 lb (76.4 kN) |
| TJ12 | mast and base | 0.15 in (3.8 mm) | 299,894 | base plate | 321 | 4,934 | 0.07 | 112,090 lb (498.6 kN) |
| TJ12 | mast and base | 0.2 in (5.1 mm) | 147,982 | base plate | 321 | 4,934 | 0.07 | 112,030 lb (498.3 kN) |
| TJ12 | mast and base | 0.3 in (7.6 mm) | 59,966 | base plate | 322 | 4,934 | 0.07 | 111,690 lb (496.8 kN) |
| TJ12 | mast and base | 0.15 in (3.8 mm) | 299,894 | mast | 3,215 | 3,078 | 1.04 | 10,890 lb (48.4 kN) |
| TJ12 | mast and base | 0.2 in (5.1 mm) | 147,982 | mast | 3,201 | 3,078 | 1.04 | 10,930 lb (48.6 kN) |
| TJ12 | mast and base | 0.3 in (7.6 mm) | 59,966 | mast | 3,202 | 3,078 | 1.04 | 10,930 lb (48.6 kN) |
| TJ12 | mast and base | 0.15 in (3.8 mm) | 299,894 | pad under the plate | 82 | 40 | 2.05 | 4,590 lb (20.4 kN) |
| TJ12 | mast and base | 0.2 in (5.1 mm) | 147,982 | pad under the plate | 78 | 40 | 1.95 | 4,840 lb (21.5 kN) |
| TJ12 | mast and base | 0.3 in (7.6 mm) | 59,966 | pad under the plate | 73 | 40 | 1.82 | 5,200 lb (23.1 kN) |
| TJ12 | mast and base | 0.15 in (3.8 mm) | 299,894 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 40 | 1.30 | 7,300 lb (32.5 kN) |
| TJ12 | mast and base | 0.2 in (5.1 mm) | 147,982 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 40 | 1.29 | 7,320 lb (32.6 kN) |
| TJ12 | mast and base | 0.3 in (7.6 mm) | 59,966 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 40 | 1.31 | 7,240 lb (32.2 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 353,600 | base plate | 298 | 3,701 | 0.08 | 120,640 lb (536.6 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 170,862 | base plate | 298 | 3,701 | 0.08 | 120,760 lb (537.2 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 68,602 | base plate | 299 | 3,701 | 0.08 | 120,310 lb (535.2 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 353,600 | mast | 3,085 | 3,078 | 1.00 | 11,350 lb (50.5 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 170,862 | mast | 3,074 | 3,078 | 1.00 | 11,390 lb (50.7 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 68,602 | mast | 3,081 | 3,078 | 1.00 | 11,360 lb (50.5 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 353,600 | pad under the plate | 58 | 30 | 1.93 | 6,520 lb (29.0 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 170,862 | pad under the plate | 57 | 30 | 1.90 | 6,680 lb (29.7 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 68,602 | pad under the plate | 75 | 30 | 2.50 | 5,060 lb (22.5 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 353,600 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 30 | 1.56 | 8,070 lb (35.9 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 170,862 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 30 | 1.52 | 8,280 lb (36.8 kN) |
| TJ12 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 68,602 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 30 | 1.63 | 7,720 lb (34.3 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 353,680 | base plate | 1,713 | 1,776 | 0.96 | 21,020 lb (93.5 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 196,755 | base plate | 1,674 | 1,776 | 0.94 | 21,500 lb (95.6 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 98,803 | base plate | 1,667 | 1,776 | 0.94 | 21,600 lb (96.1 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 353,680 | mast | 5,781 | 3,078 | 1.88 | 6,050 lb (26.9 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 196,755 | mast | 5,628 | 3,078 | 1.83 | 6,220 lb (27.7 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 98,803 | mast | 5,901 | 3,078 | 1.92 | 5,930 lb (26.4 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 353,680 | mast weld, on the throat | 3,045 | 2,940 | 1.04 | 6,900 lb (30.7 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 196,755 | mast weld, on the throat | 3,091 | 2,940 | 1.05 | 6,790 lb (30.2 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 98,803 | mast weld, on the throat | 3,127 | 2,940 | 1.06 | 6,720 lb (29.9 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 353,680 | pad under the plate | 62 | 40 | 1.55 | 6,080 lb (27.0 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 196,755 | pad under the plate | 60 | 40 | 1.50 | 6,360 lb (28.3 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 98,803 | pad under the plate | 60 | 40 | 1.50 | 6,270 lb (27.9 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 353,680 | pad under the plate, mean over 1 in (25.4 mm) square | 31 | 40 | 0.77 | 12,380 lb (55.1 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 196,755 | pad under the plate, mean over 1 in (25.4 mm) square | 30 | 40 | 0.76 | 12,500 lb (55.6 kN) |
| TJ12 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 98,803 | pad under the plate, mean over 1 in (25.4 mm) square | 31 | 40 | 0.77 | 12,300 lb (54.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 419,711 | base plate | 1,254 | 1,332 | 0.94 | 28,700 lb (127.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 223,946 | base plate | 1,199 | 1,332 | 0.90 | 30,030 lb (133.6 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 109,507 | base plate | 1,216 | 1,332 | 0.91 | 29,610 lb (131.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 419,711 | mast | 5,414 | 3,078 | 1.76 | 6,460 lb (28.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 223,946 | mast | 5,215 | 3,078 | 1.69 | 6,710 lb (29.8 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 109,507 | mast | 5,461 | 3,078 | 1.77 | 6,410 lb (28.5 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 419,711 | mast weld, on the throat | 2,546 | 2,940 | 0.87 | 8,250 lb (36.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 223,946 | mast weld, on the throat | 2,748 | 2,940 | 0.93 | 7,640 lb (34.0 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 109,507 | mast weld, on the throat | 2,843 | 2,940 | 0.97 | 7,390 lb (32.9 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 419,711 | pad under the plate | 45 | 30 | 1.50 | 8,470 lb (37.7 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 223,946 | pad under the plate | 43 | 30 | 1.43 | 8,880 lb (39.5 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 109,507 | pad under the plate | 45 | 30 | 1.50 | 8,420 lb (37.5 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 419,711 | pad under the plate, mean over 1 in (25.4 mm) square | 23 | 30 | 0.78 | 16,160 lb (71.9 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 223,946 | pad under the plate, mean over 1 in (25.4 mm) square | 23 | 30 | 0.76 | 16,540 lb (73.6 kN) |
| TJ12 base 1.25x8+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 109,507 | pad under the plate, mean over 1 in (25.4 mm) square | 24 | 30 | 0.78 | 16,100 lb (71.6 kN) |
| TJ12 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 155,267 | base plate | 160 | 2,776 | 0.06 | 225,450 lb (1002.9 kN) |
| TJ12 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 155,267 | mast | 3,145 | 3,078 | 1.02 | 11,130 lb (49.5 kN) |
| TJ12 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 155,267 | pad under the plate | 70 | 40 | 1.75 | 5,400 lb (24.0 kN) |
| TJ12 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 155,267 | pad under the plate, mean over 1 in (25.4 mm) square | 40 | 40 | 1.01 | 9,380 lb (41.7 kN) |
| TJ12 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 188,901 | base plate | 2,555 | 2,776 | 0.92 | 14,090 lb (62.7 kN) |
| TJ12 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 188,901 | mast | 6,711 | 3,078 | 2.18 | 5,210 lb (23.2 kN) |
| TJ12 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 188,901 | mast weld, on the throat | 3,591 | 2,940 | 1.22 | 5,850 lb (26.0 kN) |
| TJ12 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 188,901 | pad under the plate | 76 | 40 | 1.90 | 4,980 lb (22.2 kN) |
| TJ12 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 188,901 | pad under the plate, mean over 1 in (25.4 mm) square | 37 | 40 | 0.92 | 10,290 lb (45.8 kN) |
| TJ12 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 192,382 | base plate | 2,551 | 3,002 | 0.85 | 14,110 lb (62.8 kN) |
| TJ12 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 192,382 | mast | 6,708 | 3,078 | 2.18 | 5,220 lb (23.2 kN) |
| TJ12 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 192,382 | mast weld, on the throat | 3,410 | 2,940 | 1.16 | 6,160 lb (27.4 kN) |
| TJ12 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 192,382 | pad under the plate | 77 | 31 | 2.48 | 4,930 lb (21.9 kN) |
| TJ12 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 192,382 | pad under the plate, mean over 1 in (25.4 mm) square | 37 | 31 | 1.19 | 10,270 lb (45.7 kN) |
| TJ12 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 373,061 | base plate | 209 | 2,082 | 0.10 | 172,210 lb (766.0 kN) |
| TJ12 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 179,299 | base plate | 198 | 2,082 | 0.10 | 181,910 lb (809.2 kN) |
| TJ12 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 71,896 | base plate | 208 | 2,082 | 0.10 | 173,400 lb (771.3 kN) |
| TJ12 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 373,061 | mast | 3,065 | 3,078 | 1.00 | 11,420 lb (50.8 kN) |
| TJ12 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 179,299 | mast | 3,049 | 3,078 | 0.99 | 11,480 lb (51.1 kN) |
| TJ12 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 71,896 | mast | 3,060 | 3,078 | 0.99 | 11,440 lb (50.9 kN) |
| TJ12 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 373,061 | pad under the plate | 60 | 30 | 2.00 | 6,320 lb (28.1 kN) |
| TJ12 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 179,299 | pad under the plate | 49 | 30 | 1.63 | 7,700 lb (34.3 kN) |
| TJ12 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 71,896 | pad under the plate | 44 | 30 | 1.47 | 8,620 lb (38.3 kN) |
| TJ12 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 373,061 | pad under the plate, mean over 1 in (25.4 mm) square | 32 | 30 | 1.08 | 11,650 lb (51.8 kN) |
| TJ12 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 179,299 | pad under the plate, mean over 1 in (25.4 mm) square | 33 | 30 | 1.09 | 11,610 lb (51.6 kN) |
| TJ12 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 71,896 | pad under the plate, mean over 1 in (25.4 mm) square | 33 | 30 | 1.09 | 11,560 lb (51.4 kN) |
| TJ12 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,298 | base plate | 1,821 | 2,082 | 0.87 | 19,770 lb (87.9 kN) |
| TJ12 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,298 | mast | 6,019 | 3,078 | 1.96 | 5,820 lb (25.9 kN) |
| TJ12 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,298 | mast weld, on the throat | 3,254 | 2,940 | 1.11 | 6,450 lb (28.7 kN) |
| TJ12 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,298 | pad under the plate | 55 | 30 | 1.83 | 6,870 lb (30.6 kN) |
| TJ12 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,298 | pad under the plate, mean over 1 in (25.4 mm) square | 28 | 30 | 0.93 | 13,500 lb (60.1 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | apron | 3,759 | 3,556 | 1.06 | 9,580 lb (42.6 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | apron | 3,763 | 3,556 | 1.06 | 9,570 lb (42.6 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | arms | 2,206 | 2,500 | 0.88 | 16,320 lb (72.6 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | arms | 3,040 | 2,500 | 1.22 | 11,840 lb (52.7 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | mast wall, inside | 3,500 | no hand check | none | 10,000 lb (44.5 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | mast wall, inside | 3,173 | no hand check | none | 11,030 lb (49.1 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | sleeve collars, outside | 3,950 | no hand check | none | 8,860 lb (39.4 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | sleeve collars, outside | 3,888 | no hand check | none | 9,000 lb (40.0 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | sleeve wall, outside | 1,824 | no hand check | none | 19,190 lb (85.4 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | sleeve wall, outside | 1,890 | no hand check | none | 18,520 lb (82.4 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 201,843 | toe | 2,144 | 2,667 | 0.80 | 16,790 lb (74.7 kN) |
| TJ12 collars 1.0x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 83,066 | toe | 2,134 | 2,667 | 0.80 | 16,870 lb (75.0 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 343,546 | apron | 3,770 | 3,556 | 1.06 | 9,550 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 172,468 | apron | 3,766 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 343,546 | arms | 4,779 | 2,500 | 1.91 | 7,530 lb (33.5 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 172,468 | arms | 4,234 | 2,500 | 1.69 | 8,500 lb (37.8 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 343,546 | arms to sleeve weld, from the arms' moment at their root | 2,510 | 2,652 | 0.95 | 8,370 lb (37.2 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 172,468 | arms to sleeve weld, from the arms' moment at their root | 2,519 | 2,652 | 0.95 | 8,340 lb (37.1 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 343,546 | toe | 2,227 | 2,667 | 0.84 | 16,170 lb (71.9 kN) |
| TJ12 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 172,468 | toe | 2,170 | 2,667 | 0.81 | 16,590 lb (73.8 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | apron | 3,960 | 3,556 | 1.11 | 9,090 lb (40.4 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | apron | 3,950 | 3,556 | 1.11 | 9,110 lb (40.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | apron | 3,953 | 3,556 | 1.11 | 9,110 lb (40.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | arms | 4,859 | 2,500 | 1.94 | 7,410 lb (33.0 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | arms | 4,302 | 2,500 | 1.72 | 8,370 lb (37.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | arms | 6,488 | 2,500 | 2.60 | 5,550 lb (24.7 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | arms to sleeve weld, from the arms' moment at their root | 2,561 | 2,652 | 0.97 | 8,200 lb (36.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | arms to sleeve weld, from the arms' moment at their root | 2,570 | 2,652 | 0.97 | 8,170 lb (36.3 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | arms to sleeve weld, from the arms' moment at their root | 2,603 | 2,652 | 0.98 | 8,070 lb (35.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | toe | 2,055 | 2,667 | 0.77 | 17,520 lb (77.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | toe | 2,036 | 2,667 | 0.76 | 17,680 lb (78.6 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | toe | 1,990 | 2,667 | 0.75 | 18,090 lb (80.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | toe to apron groove weld, mean over the joint | 3,878 | 3,597 | 1.08 | 5,420 lb (24.1 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | toe to apron groove weld, mean over the joint | 3,906 | 3,597 | 1.09 | 5,380 lb (23.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | toe to apron groove weld, mean over the joint | 3,928 | 3,597 | 1.09 | 5,350 lb (23.8 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 359,099 | toe to apron groove weld, the hardest inch of the joint | 4,162 | 3,597 | 1.16 | 5,050 lb (22.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,323 | toe to apron groove weld, the hardest inch of the joint | 4,198 | 3,597 | 1.17 | 5,000 lb (22.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 89,266 | toe to apron groove weld, the hardest inch of the joint | 4,221 | 3,597 | 1.17 | 4,980 lb (22.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | apron | 9,167 | 3,556 | 2.58 | 3,930 lb (17.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | apron | 5,568 | 3,556 | 1.57 | 6,470 lb (28.8 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | apron | 5,877 | 3,556 | 1.65 | 6,130 lb (27.3 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | apron above the stop, side push | 3,872 | no hand check | none | 9,300 lb (41.4 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | apron above the stop, side push | 3,872 | no hand check | none | 9,300 lb (41.4 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | apron above the stop, side push | 3,872 | no hand check | none | 9,300 lb (41.4 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | arms | 5,727 | 2,500 | 2.29 | 6,290 lb (28.0 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | arms | 4,874 | 2,500 | 1.95 | 7,390 lb (32.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | arms | 8,388 | 2,500 | 3.36 | 4,290 lb (19.1 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | arms to sleeve weld, from the arms' moment at their root | 2,554 | 2,652 | 0.96 | 8,220 lb (36.6 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | arms to sleeve weld, from the arms' moment at their root | 2,562 | 2,652 | 0.97 | 8,200 lb (36.5 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | arms to sleeve weld, from the arms' moment at their root | 2,595 | 2,652 | 0.98 | 8,090 lb (36.0 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | sleeve between its end bands, side push | 2,313 | no hand check | none | 15,130 lb (67.3 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | sleeve between its end bands, side push | 2,251 | no hand check | none | 15,550 lb (69.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | sleeve between its end bands, side push | 2,825 | no hand check | none | 12,390 lb (55.1 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | toe | 2,234 | 2,667 | 0.84 | 16,120 lb (71.7 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | toe | 2,187 | 2,667 | 0.82 | 16,460 lb (73.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | toe | 2,113 | 2,667 | 0.79 | 17,040 lb (75.8 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | toe to apron groove weld, mean over the joint | 4,263 | 3,597 | 1.19 | 4,930 lb (21.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | toe to apron groove weld, mean over the joint | 4,069 | 3,597 | 1.13 | 5,160 lb (23.0 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | toe to apron groove weld, mean over the joint | 4,212 | 3,597 | 1.17 | 4,990 lb (22.2 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 358,894 | toe to apron groove weld, the hardest inch of the joint | 4,680 | 3,597 | 1.30 | 4,490 lb (20.0 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,799 | toe to apron groove weld, the hardest inch of the joint | 4,479 | 3,597 | 1.25 | 4,690 lb (20.9 kN) |
| TJ12 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 89,356 | toe to apron groove weld, the hardest inch of the joint | 4,613 | 3,597 | 1.28 | 4,550 lb (20.2 kN) |
| TJ12 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,930 | apron | 4,197 | 3,556 | 1.18 | 8,580 lb (38.2 kN) |
| TJ12 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,930 | arms | 4,954 | 2,500 | 1.98 | 7,270 lb (32.3 kN) |
| TJ12 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,930 | heel of the rolled angle | 5,032 | no hand check | none | 7,150 lb (31.8 kN) |
| TJ12 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,930 | toe | 2,100 | 2,667 | 0.79 | 17,140 lb (76.2 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | apron | 7,058 | 3,556 | 1.98 | 5,100 lb (22.7 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | apron | 6,776 | 3,556 | 1.91 | 5,310 lb (23.6 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | apron | 5,243 | 3,556 | 1.47 | 6,870 lb (30.6 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | apron above the stop, side push | 3,682 | no hand check | none | 9,780 lb (43.5 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | apron above the stop, side push | 3,684 | no hand check | none | 9,770 lb (43.5 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | apron above the stop, side push | 3,680 | no hand check | none | 9,780 lb (43.5 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | arms | 5,602 | 2,500 | 2.24 | 6,430 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | arms | 4,765 | 2,500 | 1.91 | 7,560 lb (33.6 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | arms | 8,188 | 2,500 | 3.28 | 4,400 lb (19.6 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | arms to sleeve weld, from the arms' moment at their root | 2,503 | 2,652 | 0.94 | 8,390 lb (37.3 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | arms to sleeve weld, from the arms' moment at their root | 2,511 | 2,652 | 0.95 | 8,360 lb (37.2 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | arms to sleeve weld, from the arms' moment at their root | 2,544 | 2,652 | 0.96 | 8,250 lb (36.7 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | sleeve between its end bands, side push | 2,242 | no hand check | none | 15,610 lb (69.4 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | sleeve between its end bands, side push | 2,183 | no hand check | none | 16,030 lb (71.3 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | sleeve between its end bands, side push | 2,740 | no hand check | none | 12,780 lb (56.8 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 344,645 | toe | 2,417 | 2,667 | 0.91 | 14,890 lb (66.2 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 172,398 | toe | 2,383 | 2,667 | 0.89 | 15,110 lb (67.2 kN) |
| TJ12 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 68,455 | toe | 2,275 | 2,667 | 0.85 | 15,820 lb (70.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | apron | 3,771 | 3,556 | 1.06 | 9,550 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | apron | 3,757 | 3,556 | 1.06 | 9,580 lb (42.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | apron | 3,760 | 3,556 | 1.06 | 9,580 lb (42.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | arms | 2,365 | 2,500 | 0.95 | 15,220 lb (67.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | arms | 2,122 | 2,500 | 0.85 | 16,960 lb (75.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | arms | 3,154 | 2,500 | 1.26 | 11,410 lb (50.8 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | mast wall, inside | 3,602 | no hand check | none | 9,720 lb (43.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | mast wall, inside | 3,560 | no hand check | none | 9,830 lb (43.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | mast wall, inside | 3,230 | no hand check | none | 10,830 lb (48.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | sleeve collars, outside | 3,686 | no hand check | none | 9,500 lb (42.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | sleeve collars, outside | 3,702 | no hand check | none | 9,450 lb (42.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | sleeve collars, outside | 3,661 | no hand check | none | 9,560 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | sleeve wall, outside | 1,844 | no hand check | none | 18,990 lb (84.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | sleeve wall, outside | 1,629 | no hand check | none | 21,480 lb (95.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | sleeve wall, outside | 1,808 | no hand check | none | 19,360 lb (86.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 403,664 | toe | 2,223 | 2,667 | 0.83 | 16,200 lb (72.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 206,436 | toe | 2,154 | 2,667 | 0.81 | 16,710 lb (74.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 85,022 | toe | 2,117 | 2,667 | 0.79 | 17,010 lb (75.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | apron | 3,768 | 3,556 | 1.06 | 9,550 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | apron | 3,764 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | apron | 3,753 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | arms | 3,857 | 2,500 | 1.54 | 9,330 lb (41.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | arms | 3,307 | 2,500 | 1.32 | 10,890 lb (48.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | arms | 5,104 | 2,500 | 2.04 | 7,050 lb (31.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | arms to sleeve weld, from the arms' moment at their root | 2,079 | 2,652 | 0.78 | 10,100 lb (44.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | arms to sleeve weld, from the arms' moment at their root | 2,089 | 2,652 | 0.79 | 10,050 lb (44.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | arms to sleeve weld, from the arms' moment at their root | 2,106 | 2,652 | 0.79 | 9,970 lb (44.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | mast wall, inside | 7,055 | no hand check | none | 4,960 lb (22.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | mast wall, inside | 6,678 | no hand check | none | 5,240 lb (23.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | mast wall, inside | 6,205 | no hand check | none | 5,640 lb (25.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | sleeve collars, outside | 6,182 | no hand check | none | 5,660 lb (25.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | sleeve collars, outside | 6,218 | no hand check | none | 5,630 lb (25.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | sleeve collars, outside | 6,172 | no hand check | none | 5,670 lb (25.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | sleeve wall, outside | 3,243 | no hand check | none | 10,790 lb (48.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | sleeve wall, outside | 3,102 | no hand check | none | 11,280 lb (50.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | sleeve wall, outside | 3,144 | no hand check | none | 11,130 lb (49.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 410,140 | toe | 2,228 | 2,667 | 0.84 | 16,160 lb (71.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 208,954 | toe | 2,143 | 2,667 | 0.80 | 16,800 lb (74.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 85,257 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | apron | 3,752 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | arms | 4,971 | 2,500 | 1.99 | 7,240 lb (32.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | arms to sleeve weld, from the arms' moment at their root | 2,039 | 2,652 | 0.77 | 10,300 lb (45.8 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | mast wall, inside | 6,889 | no hand check | none | 5,080 lb (22.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | sleeve collars, outside | 6,144 | no hand check | none | 5,700 lb (25.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | sleeve wall, outside | 3,127 | no hand check | none | 11,190 lb (49.8 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 497,432 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | apron | 3,751 | 3,556 | 1.05 | 9,600 lb (42.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | arms | 4,958 | 2,500 | 1.98 | 7,260 lb (32.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | arms to sleeve weld, from the arms' moment at their root | 2,053 | 2,652 | 0.77 | 10,230 lb (45.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | mast wall, inside | 6,952 | no hand check | none | 5,030 lb (22.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | sleeve collars, outside | 6,116 | no hand check | none | 5,720 lb (25.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | sleeve wall, outside | 2,890 | no hand check | none | 12,110 lb (53.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 355,281 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | apron | 3,753 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | arms | 5,022 | 2,500 | 2.01 | 7,170 lb (31.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | arms to sleeve weld, from the arms' moment at their root | 2,063 | 2,652 | 0.78 | 10,180 lb (45.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | mast wall, inside | 6,858 | no hand check | none | 5,100 lb (22.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | sleeve collars, outside | 6,158 | no hand check | none | 5,680 lb (25.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | sleeve wall, outside | 3,224 | no hand check | none | 10,860 lb (48.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 196,183 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | apron | 4,576 | 3,556 | 1.29 | 7,870 lb (35.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | apron | 4,585 | 3,556 | 1.29 | 7,850 lb (34.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | arms | 4,990 | 2,500 | 2.00 | 7,210 lb (32.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | arms | 5,456 | 2,500 | 2.18 | 6,600 lb (29.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | arms to sleeve weld, from the arms' moment at their root | 2,103 | 2,652 | 0.79 | 9,990 lb (44.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | arms to sleeve weld, from the arms' moment at their root | 2,120 | 2,652 | 0.80 | 9,910 lb (44.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | mast wall, inside | 6,944 | no hand check | none | 5,040 lb (22.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | mast wall, inside | 6,205 | no hand check | none | 5,640 lb (25.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | sleeve collars, outside | 6,165 | no hand check | none | 5,680 lb (25.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | sleeve collars, outside | 6,104 | no hand check | none | 5,730 lb (25.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | sleeve wall, outside | 3,105 | no hand check | none | 11,270 lb (50.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | sleeve wall, outside | 3,320 | no hand check | none | 10,540 lb (46.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 205,933 | toe | 3,123 | 2,667 | 1.17 | 11,530 lb (51.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 83,610 | toe | 3,133 | 2,667 | 1.17 | 11,490 lb (51.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | apron | 5,596 | 3,556 | 1.57 | 6,430 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | apron | 5,577 | 3,556 | 1.57 | 6,460 lb (28.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | arms | 3,911 | 2,500 | 1.56 | 9,210 lb (41.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | arms | 5,936 | 2,500 | 2.37 | 6,070 lb (27.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | arms to sleeve weld, from the arms' moment at their root | 2,518 | 2,652 | 0.95 | 8,340 lb (37.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | arms to sleeve weld, from the arms' moment at their root | 2,538 | 2,652 | 0.96 | 8,270 lb (36.8 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | mast wall, inside | 7,759 | no hand check | none | 4,510 lb (20.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | mast wall, inside | 7,214 | no hand check | none | 4,850 lb (21.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | sleeve collars, outside | 7,325 | no hand check | none | 4,780 lb (21.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | sleeve collars, outside | 7,279 | no hand check | none | 4,810 lb (21.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | sleeve wall, outside | 3,588 | no hand check | none | 9,750 lb (43.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | sleeve wall, outside | 3,675 | no hand check | none | 9,520 lb (42.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 205,710 | toe | 3,919 | 2,667 | 1.47 | 9,190 lb (40.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 83,786 | toe | 3,824 | 2,667 | 1.43 | 9,410 lb (41.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | apron | 4,579 | 3,556 | 1.29 | 7,860 lb (35.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | apron | 4,568 | 3,556 | 1.28 | 7,880 lb (35.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | arms | 3,707 | 2,500 | 1.48 | 9,710 lb (43.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | arms | 4,142 | 2,500 | 1.66 | 8,690 lb (38.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | mast wall, inside | 3,585 | no hand check | none | 9,760 lb (43.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | mast wall, inside | 3,453 | no hand check | none | 10,140 lb (45.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | sleeve collars, outside | 3,673 | no hand check | none | 9,530 lb (42.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | sleeve collars, outside | 3,690 | no hand check | none | 9,490 lb (42.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | sleeve wall, outside | 1,716 | no hand check | none | 20,400 lb (90.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | sleeve wall, outside | 2,117 | no hand check | none | 16,530 lb (73.5 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 202,937 | toe | 3,198 | 2,667 | 1.20 | 11,260 lb (50.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.3 in (7.6 mm) | 83,048 | toe | 3,138 | 2,667 | 1.18 | 11,470 lb (51.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | apron | 5,590 | 3,556 | 1.57 | 6,440 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | apron | 5,585 | 3,556 | 1.57 | 6,450 lb (28.7 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | arms | 2,746 | 2,500 | 1.10 | 13,110 lb (58.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | arms | 3,990 | 2,500 | 1.60 | 9,020 lb (40.1 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | mast wall, inside | 4,178 | no hand check | none | 8,380 lb (37.3 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | mast wall, inside | 3,796 | no hand check | none | 9,220 lb (41.0 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | sleeve collars, outside | 4,461 | no hand check | none | 7,850 lb (34.9 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | sleeve collars, outside | 4,425 | no hand check | none | 7,910 lb (35.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | sleeve wall, outside | 1,941 | no hand check | none | 18,030 lb (80.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | sleeve wall, outside | 2,186 | no hand check | none | 16,010 lb (71.2 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 203,107 | toe | 3,869 | 2,667 | 1.45 | 9,310 lb (41.4 kN) |
| TJ12 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.3 in (7.6 mm) | 83,161 | toe | 3,820 | 2,667 | 1.43 | 9,430 lb (41.9 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | apron | 4,740 | 3,556 | 1.33 | 7,590 lb (33.8 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | apron | 4,733 | 3,556 | 1.33 | 7,610 lb (33.9 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | arms | 5,572 | 2,500 | 2.23 | 6,460 lb (28.7 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | arms | 5,911 | 2,500 | 2.36 | 6,090 lb (27.1 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | arms to sleeve weld, from the arms' moment at their root | 2,563 | 2,652 | 0.97 | 8,190 lb (36.4 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | arms to sleeve weld, from the arms' moment at their root | 2,570 | 2,652 | 0.97 | 8,170 lb (36.3 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | toe | 3,167 | 2,667 | 1.19 | 11,370 lb (50.6 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | toe | 3,076 | 2,667 | 1.15 | 11,700 lb (52.0 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | toe to apron groove weld, mean over the joint | 3,963 | 3,597 | 1.10 | 5,300 lb (23.6 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | toe to apron groove weld, mean over the joint | 3,972 | 3,597 | 1.10 | 5,290 lb (23.5 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 354,249 | toe to apron groove weld, the hardest inch of the joint | 4,982 | 3,597 | 1.39 | 4,220 lb (18.8 kN) |
| TJ12 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 191,869 | toe to apron groove weld, the hardest inch of the joint | 4,989 | 3,597 | 1.39 | 4,210 lb (18.7 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | apron | 5,609 | 3,556 | 1.58 | 6,420 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | apron | 5,595 | 3,556 | 1.57 | 6,430 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | arms | 5,535 | 2,500 | 2.21 | 6,500 lb (28.9 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | arms | 4,920 | 2,500 | 1.97 | 7,320 lb (32.6 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | arms to sleeve weld, from the arms' moment at their root | 3,001 | 2,652 | 1.13 | 7,000 lb (31.1 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | arms to sleeve weld, from the arms' moment at their root | 3,010 | 2,652 | 1.13 | 6,980 lb (31.0 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | toe | 3,507 | 2,667 | 1.31 | 10,260 lb (45.6 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | toe | 3,485 | 2,667 | 1.31 | 10,330 lb (46.0 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | toe to apron groove weld, mean over the joint | 5,575 | 3,597 | 1.55 | 3,770 lb (16.8 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | toe to apron groove weld, mean over the joint | 5,657 | 3,597 | 1.57 | 3,710 lb (16.5 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 354,322 | toe to apron groove weld, the hardest inch of the joint | 6,014 | 3,597 | 1.67 | 3,490 lb (15.5 kN) |
| TJ12 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,023 | toe to apron groove weld, the hardest inch of the joint | 6,100 | 3,597 | 1.70 | 3,440 lb (15.3 kN) |
| TJ12 collars 1.5x0.237 toe tip heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,300 | apron | 5,602 | 3,556 | 1.58 | 6,430 lb (28.6 kN) |
| TJ12 collars 1.5x0.237 toe tip heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,300 | arms | 5,535 | 2,500 | 2.21 | 6,500 lb (28.9 kN) |
| TJ12 collars 1.5x0.237 toe tip heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,300 | heel of the rolled angle | 6,702 | no hand check | none | 5,370 lb (23.9 kN) |
| TJ12 collars 1.5x0.237 toe tip heel 0.5 | carriage | 0.15 in (3.8 mm) | 360,300 | toe | 3,331 | 2,667 | 1.25 | 10,810 lb (48.1 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | apron | 4,080 | 3,556 | 1.15 | 8,820 lb (39.2 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | arms | 4,346 | 2,500 | 1.74 | 8,280 lb (36.8 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | arms to sleeve weld, from the arms' moment at their root | 2,602 | 2,652 | 0.98 | 8,070 lb (35.9 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | toe | 1,932 | 2,667 | 0.72 | 18,630 lb (82.9 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | toe to apron groove weld, mean over the joint | 3,949 | 3,556 | 1.11 | 5,320 lb (23.7 kN) |
| TJ12 cover 0.375 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 176,426 | toe to apron groove weld, the hardest inch of the joint | 4,251 | 3,556 | 1.20 | 4,940 lb (22.0 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 388,569 | base plate | 5,322 | 4,934 | 1.08 | 6,760 lb (30.1 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,197 | base plate | 4,999 | 4,934 | 1.01 | 7,200 lb (32.0 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,918 | base plate | 5,191 | 4,934 | 1.05 | 6,930 lb (30.8 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 388,569 | mast | 5,369 | 3,078 | 1.74 | 6,520 lb (29.0 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,197 | mast | 5,644 | 3,078 | 1.83 | 6,200 lb (27.6 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,918 | mast | 5,416 | 3,078 | 1.76 | 6,460 lb (28.7 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 388,569 | mast weld, on the throat | 2,828 | 2,940 | 0.96 | 7,430 lb (33.1 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,197 | mast weld, on the throat | 2,864 | 2,940 | 0.97 | 7,330 lb (32.6 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,918 | mast weld, on the throat | 2,791 | 2,940 | 0.95 | 7,530 lb (33.5 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 388,569 | pad under the plate | 102 | 40 | 2.55 | 3,710 lb (16.5 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,197 | pad under the plate | 118 | 40 | 2.95 | 3,210 lb (14.3 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,918 | pad under the plate | 151 | 40 | 3.77 | 2,500 lb (11.1 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 388,569 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 40 | 1.15 | 8,260 lb (36.7 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 214,197 | pad under the plate, mean over 1 in (25.4 mm) square | 48 | 40 | 1.19 | 7,930 lb (35.3 kN) |
| TJ12 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,918 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.13 | 8,390 lb (37.3 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 387,800 | base plate | 4,910 | 4,934 | 1.00 | 7,330 lb (32.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 212,315 | base plate | 4,635 | 4,934 | 0.94 | 7,770 lb (34.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,232 | base plate | 4,823 | 4,934 | 0.98 | 7,460 lb (33.2 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 69,677 | base plate | 4,577 | 4,934 | 0.93 | 7,870 lb (35.0 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 387,800 | mast | 5,590 | 3,078 | 1.82 | 6,260 lb (27.8 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 212,315 | mast | 5,841 | 3,078 | 1.90 | 5,990 lb (26.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,232 | mast | 5,624 | 3,078 | 1.83 | 6,220 lb (27.7 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 69,677 | mast | 5,655 | 3,078 | 1.84 | 6,190 lb (27.5 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 387,800 | mast weld, on the throat | 2,863 | 2,940 | 0.97 | 7,340 lb (32.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 212,315 | mast weld, on the throat | 2,959 | 2,940 | 1.01 | 7,100 lb (31.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,232 | mast weld, on the throat | 2,999 | 2,940 | 1.02 | 7,000 lb (31.1 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 69,677 | mast weld, on the throat | 3,158 | 2,940 | 1.07 | 6,650 lb (29.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 387,800 | pad under the plate | 98 | 40 | 2.45 | 3,850 lb (17.1 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 212,315 | pad under the plate | 97 | 40 | 2.42 | 3,920 lb (17.4 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,232 | pad under the plate | 89 | 40 | 2.23 | 4,250 lb (18.9 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 69,677 | pad under the plate | 147 | 40 | 3.67 | 2,570 lb (11.4 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 387,800 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 40 | 1.14 | 8,290 lb (36.9 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 212,315 | pad under the plate, mean over 1 in (25.4 mm) square | 48 | 40 | 1.19 | 7,950 lb (35.4 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 105,232 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 40 | 1.15 | 8,230 lb (36.6 kN) |
| TJ12 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 69,677 | pad under the plate, mean over 1 in (25.4 mm) square | 51 | 40 | 1.27 | 7,490 lb (33.3 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,911 | base plate | 5,137 | 4,934 | 1.04 | 7,010 lb (31.2 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 228,689 | base plate | 4,908 | 4,934 | 0.99 | 7,330 lb (32.6 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 113,006 | base plate | 5,081 | 4,934 | 1.03 | 7,090 lb (31.5 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,911 | mast | 4,997 | 3,078 | 1.62 | 7,000 lb (31.1 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 228,689 | mast | 5,175 | 3,078 | 1.68 | 6,760 lb (30.1 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 113,006 | mast | 5,197 | 3,078 | 1.69 | 6,730 lb (29.9 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,911 | mast weld, on the throat | 2,667 | 2,940 | 0.91 | 7,870 lb (35.0 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 228,689 | mast weld, on the throat | 2,559 | 2,940 | 0.87 | 8,210 lb (36.5 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 113,006 | mast weld, on the throat | 2,647 | 2,940 | 0.90 | 7,930 lb (35.3 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,911 | pad under the plate | 94 | 40 | 2.35 | 4,010 lb (17.8 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 228,689 | pad under the plate | 100 | 40 | 2.50 | 3,770 lb (16.8 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 113,006 | pad under the plate | 123 | 40 | 3.08 | 3,070 lb (13.7 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,911 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.12 | 8,470 lb (37.7 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 228,689 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 40 | 1.17 | 8,080 lb (35.9 kN) |
| TJ12 doubler 0.75 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 113,006 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.13 | 8,370 lb (37.2 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,523 | base plate | 4,940 | 4,934 | 1.00 | 7,290 lb (32.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 226,650 | base plate | 4,562 | 4,934 | 0.92 | 7,890 lb (35.1 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 111,059 | base plate | 4,741 | 4,934 | 0.96 | 7,590 lb (33.8 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,523 | mast | 5,129 | 3,078 | 1.67 | 6,820 lb (30.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 226,650 | mast | 5,288 | 3,078 | 1.72 | 6,620 lb (29.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 111,059 | mast | 5,310 | 3,078 | 1.73 | 6,590 lb (29.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,523 | mast weld, on the throat | 2,710 | 2,940 | 0.92 | 7,750 lb (34.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 226,650 | mast weld, on the throat | 2,636 | 2,940 | 0.90 | 7,970 lb (35.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 111,059 | mast weld, on the throat | 2,794 | 2,940 | 0.95 | 7,520 lb (33.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate | 94 | 40 | 2.35 | 4,010 lb (17.8 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 226,650 | pad under the plate | 92 | 40 | 2.30 | 4,110 lb (18.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 111,059 | pad under the plate | 87 | 40 | 2.17 | 4,370 lb (19.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.12 | 8,410 lb (37.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 226,650 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 40 | 1.17 | 8,070 lb (35.9 kN) |
| TJ12 doubler 0.75 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 111,059 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.13 | 8,360 lb (37.2 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux cpu | mast and base | 0.15 in (3.8 mm) | 418,523 | base plate | 4,940 | 4,934 | 1.00 | 7,290 lb (32.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux cpu | mast and base | 0.15 in (3.8 mm) | 418,523 | mast | 5,129 | 3,078 | 1.67 | 6,820 lb (30.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux cpu | mast and base | 0.15 in (3.8 mm) | 418,523 | mast weld, on the throat | 2,710 | 2,940 | 0.92 | 7,750 lb (34.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux cpu | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate | 94 | 40 | 2.35 | 4,010 lb (17.8 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux cpu | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.12 | 8,410 lb (37.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux gpu | mast and base | 0.15 in (3.8 mm) | 418,523 | base plate | 4,940 | 4,934 | 1.00 | 7,290 lb (32.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux gpu | mast and base | 0.15 in (3.8 mm) | 418,523 | mast | 5,129 | 3,078 | 1.67 | 6,820 lb (30.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux gpu | mast and base | 0.15 in (3.8 mm) | 418,523 | mast weld, on the throat | 2,710 | 2,940 | 0.92 | 7,750 lb (34.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux gpu | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate | 94 | 40 | 2.35 | 4,010 lb (17.8 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run linux gpu | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.12 | 8,410 lb (37.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run windows 8 threads | mast and base | 0.15 in (3.8 mm) | 418,523 | base plate | 4,940 | 4,934 | 1.00 | 7,290 lb (32.4 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run windows 8 threads | mast and base | 0.15 in (3.8 mm) | 418,523 | mast | 5,129 | 3,078 | 1.67 | 6,820 lb (30.3 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run windows 8 threads | mast and base | 0.15 in (3.8 mm) | 418,523 | mast weld, on the throat | 2,710 | 2,940 | 0.92 | 7,750 lb (34.5 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run windows 8 threads | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate | 94 | 40 | 2.35 | 4,010 lb (17.8 kN) |
| TJ12 doubler 0.75 weld fillet pad contact run windows 8 threads | mast and base | 0.15 in (3.8 mm) | 418,523 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 40 | 1.12 | 8,410 lb (37.4 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | apron | 5,307 | 2,667 | 1.99 | 6,780 lb (30.2 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | apron | 4,799 | 2,667 | 1.80 | 7,500 lb (33.4 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | apron above the stop, side push | 2,891 | no hand check | none | 12,450 lb (55.4 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | apron above the stop, side push | 2,890 | no hand check | none | 12,460 lb (55.4 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | arms | 3,988 | 1,875 | 2.13 | 9,030 lb (40.2 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | arms | 6,019 | 1,875 | 3.21 | 5,980 lb (26.6 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | arms to sleeve weld, from the arms' moment at their root | 2,553 | 2,652 | 0.96 | 8,230 lb (36.6 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | arms to sleeve weld, from the arms' moment at their root | 2,575 | 2,652 | 0.97 | 8,150 lb (36.3 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | sleeve between its end bands, side push | 2,076 | no hand check | none | 16,860 lb (75.0 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | sleeve between its end bands, side push | 2,703 | no hand check | none | 12,950 lb (57.6 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | toe | 1,631 | 2,000 | 0.82 | 22,070 lb (98.2 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | toe | 1,617 | 2,000 | 0.81 | 22,260 lb (99.0 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | toe to apron groove weld, mean over the joint | 2,986 | 2,698 | 1.11 | 7,030 lb (31.3 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | toe to apron groove weld, mean over the joint | 3,118 | 2,698 | 1.16 | 6,730 lb (29.9 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,725 | toe to apron groove weld, the hardest inch of the joint | 3,304 | 2,698 | 1.22 | 6,360 lb (28.3 kN) |
| TJ12 front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 113,111 | toe to apron groove weld, the hardest inch of the joint | 3,434 | 2,698 | 1.27 | 6,120 lb (27.2 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | apron | 2,853 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | apron | 2,853 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | apron | 2,852 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | arms | 4,857 | 2,500 | 1.94 | 7,410 lb (33.0 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | arms | 4,305 | 2,500 | 1.72 | 8,360 lb (37.2 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | arms | 6,502 | 2,500 | 2.60 | 5,540 lb (24.6 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | arms to sleeve weld, from the arms' moment at their root | 2,559 | 2,652 | 0.96 | 8,210 lb (36.5 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | arms to sleeve weld, from the arms' moment at their root | 2,568 | 2,652 | 0.97 | 8,180 lb (36.4 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | arms to sleeve weld, from the arms' moment at their root | 2,602 | 2,652 | 0.98 | 8,070 lb (35.9 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | toe | 1,561 | 2,000 | 0.78 | 23,070 lb (102.6 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | toe | 1,553 | 2,000 | 0.78 | 23,180 lb (103.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | toe | 1,562 | 2,000 | 0.78 | 23,050 lb (102.5 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | toe to apron groove weld, mean over the joint | 2,883 | 2,698 | 1.07 | 7,280 lb (32.4 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | toe to apron groove weld, mean over the joint | 2,898 | 2,698 | 1.07 | 7,250 lb (32.2 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | toe to apron groove weld, mean over the joint | 2,909 | 2,698 | 1.08 | 7,220 lb (32.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 423,506 | toe to apron groove weld, the hardest inch of the joint | 3,102 | 2,698 | 1.15 | 6,770 lb (30.1 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 226,480 | toe to apron groove weld, the hardest inch of the joint | 3,119 | 2,698 | 1.16 | 6,730 lb (29.9 kN) |
| TJ12 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,150 | toe to apron groove weld, the hardest inch of the joint | 3,139 | 2,698 | 1.16 | 6,690 lb (29.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | apron | 2,852 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | apron | 2,852 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | apron | 2,852 | 2,667 | 1.07 | 12,620 lb (56.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | arms | 4,793 | 2,500 | 1.92 | 7,510 lb (33.4 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | arms | 4,238 | 2,500 | 1.70 | 8,500 lb (37.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | arms | 6,404 | 2,500 | 2.56 | 5,620 lb (25.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | arms to sleeve weld, from the arms' moment at their root | 2,537 | 2,652 | 0.96 | 8,280 lb (36.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | arms to sleeve weld, from the arms' moment at their root | 2,545 | 2,652 | 0.96 | 8,250 lb (36.7 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | arms to sleeve weld, from the arms' moment at their root | 2,578 | 2,652 | 0.97 | 8,150 lb (36.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | toe | 1,561 | 2,000 | 0.78 | 23,060 lb (102.6 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | toe | 1,553 | 2,000 | 0.78 | 23,180 lb (103.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | toe | 1,554 | 2,000 | 0.78 | 23,170 lb (103.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | toe to apron groove weld, mean over the joint | 2,883 | 2,698 | 1.07 | 7,280 lb (32.4 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | toe to apron groove weld, mean over the joint | 2,901 | 2,698 | 1.08 | 7,240 lb (32.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | toe to apron groove weld, mean over the joint | 2,910 | 2,698 | 1.08 | 7,220 lb (32.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 453,685 | toe to apron groove weld, the hardest inch of the joint | 3,103 | 2,698 | 1.15 | 6,770 lb (30.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 243,726 | toe to apron groove weld, the hardest inch of the joint | 3,122 | 2,698 | 1.16 | 6,730 lb (29.9 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 112,806 | toe to apron groove weld, the hardest inch of the joint | 3,139 | 2,698 | 1.16 | 6,690 lb (29.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | apron | 6,894 | 2,667 | 2.58 | 5,220 lb (23.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | apron | 7,707 | 2,667 | 2.89 | 4,670 lb (20.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | apron | 5,162 | 2,667 | 1.94 | 6,970 lb (31.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | apron above the stop, side push | 2,895 | no hand check | none | 12,440 lb (55.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | apron above the stop, side push | 2,896 | no hand check | none | 12,430 lb (55.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | apron above the stop, side push | 2,894 | no hand check | none | 12,440 lb (55.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | arms | 5,714 | 2,500 | 2.29 | 6,300 lb (28.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | arms | 4,876 | 2,500 | 1.95 | 7,380 lb (32.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | arms | 8,359 | 2,500 | 3.34 | 4,310 lb (19.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | arms to sleeve weld, from the arms' moment at their root | 2,527 | 2,652 | 0.95 | 8,310 lb (37.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | arms to sleeve weld, from the arms' moment at their root | 2,537 | 2,652 | 0.96 | 8,280 lb (36.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | arms to sleeve weld, from the arms' moment at their root | 2,569 | 2,652 | 0.97 | 8,170 lb (36.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | sleeve between its end bands, side push | 2,140 | no hand check | none | 16,360 lb (72.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | sleeve between its end bands, side push | 2,191 | no hand check | none | 15,970 lb (71.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | sleeve between its end bands, side push | 2,801 | no hand check | none | 12,500 lb (55.6 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | toe | 1,630 | 2,000 | 0.81 | 22,090 lb (98.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | toe | 1,631 | 2,000 | 0.82 | 22,080 lb (98.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | toe | 1,614 | 2,000 | 0.81 | 22,310 lb (99.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | toe to apron groove weld, mean over the joint | 3,141 | 2,698 | 1.16 | 6,690 lb (29.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | toe to apron groove weld, mean over the joint | 2,992 | 2,698 | 1.11 | 7,020 lb (31.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | toe to apron groove weld, mean over the joint | 3,072 | 2,698 | 1.14 | 6,840 lb (30.4 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 454,422 | toe to apron groove weld, the hardest inch of the joint | 3,471 | 2,698 | 1.29 | 6,050 lb (26.9 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 243,925 | toe to apron groove weld, the hardest inch of the joint | 3,313 | 2,698 | 1.23 | 6,340 lb (28.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 112,977 | toe to apron groove weld, the hardest inch of the joint | 3,390 | 2,698 | 1.26 | 6,190 lb (27.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | apron | 2,714 | 2,667 | 1.02 | 13,260 lb (59.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | apron | 2,713 | 2,667 | 1.02 | 13,270 lb (59.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | apron | 2,712 | 2,667 | 1.02 | 13,270 lb (59.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | arms | 4,138 | 2,500 | 1.66 | 8,700 lb (38.7 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | arms | 3,625 | 2,500 | 1.45 | 9,930 lb (44.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | arms | 5,458 | 2,500 | 2.18 | 6,600 lb (29.4 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | arms to sleeve weld, from the arms' moment at their root | 2,234 | 2,652 | 0.84 | 9,400 lb (41.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | arms to sleeve weld, from the arms' moment at their root | 2,244 | 2,652 | 0.85 | 9,360 lb (41.6 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | arms to sleeve weld, from the arms' moment at their root | 2,262 | 2,652 | 0.85 | 9,280 lb (41.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | mast wall, inside | 5,527 | no hand check | none | 6,330 lb (28.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | mast wall, inside | 5,164 | no hand check | none | 6,780 lb (30.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | mast wall, inside | 4,751 | no hand check | none | 7,370 lb (32.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | sleeve collars, outside | 4,767 | no hand check | none | 7,340 lb (32.6 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | sleeve collars, outside | 4,793 | no hand check | none | 7,300 lb (32.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | sleeve collars, outside | 4,727 | no hand check | none | 7,400 lb (32.9 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | sleeve wall, outside | 2,445 | no hand check | none | 14,310 lb (63.7 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | sleeve wall, outside | 2,397 | no hand check | none | 14,600 lb (64.9 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | sleeve wall, outside | 2,404 | no hand check | none | 14,560 lb (64.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 525,796 | toe | 1,701 | 2,000 | 0.85 | 21,170 lb (94.2 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 265,525 | toe | 1,697 | 2,000 | 0.85 | 21,210 lb (94.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 109,167 | toe | 1,617 | 2,000 | 0.81 | 22,270 lb (99.1 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | apron | 3,861 | 2,667 | 1.45 | 9,320 lb (41.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | arms | 6,287 | 2,500 | 2.51 | 5,730 lb (25.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | arms to sleeve weld, from the arms' moment at their root | 2,546 | 2,652 | 0.96 | 8,250 lb (36.7 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | toe | 2,553 | 2,000 | 1.28 | 14,100 lb (62.7 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | toe to apron groove weld, mean over the joint | 2,923 | 2,698 | 1.08 | 7,180 lb (31.9 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 240,194 | toe to apron groove weld, the hardest inch of the joint | 3,973 | 2,698 | 1.47 | 5,290 lb (23.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | apron | 4,043 | 2,667 | 1.52 | 8,900 lb (39.6 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | arms | 4,854 | 2,500 | 1.94 | 7,420 lb (33.0 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | arms to sleeve weld, from the arms' moment at their root | 2,982 | 2,652 | 1.12 | 7,040 lb (31.3 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | toe | 2,676 | 2,000 | 1.34 | 13,450 lb (59.8 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | toe to apron groove weld, mean over the joint | 4,160 | 2,698 | 1.54 | 5,050 lb (22.5 kN) |
| TJ12 front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 240,187 | toe to apron groove weld, the hardest inch of the joint | 4,487 | 2,698 | 1.66 | 4,680 lb (20.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | apron | 2,388 | 2,167 | 1.10 | 15,080 lb (67.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | apron | 2,387 | 2,167 | 1.10 | 15,080 lb (67.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | arms | 3,709 | 1,969 | 1.88 | 9,710 lb (43.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | arms | 5,131 | 1,969 | 2.61 | 7,020 lb (31.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | arms to sleeve weld, from the arms' moment at their root | 2,686 | 2,785 | 0.96 | 7,820 lb (34.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | arms to sleeve weld, from the arms' moment at their root | 2,710 | 2,785 | 0.97 | 7,750 lb (34.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | toe | 1,172 | 1,500 | 0.78 | 30,710 lb (136.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | toe | 1,191 | 1,500 | 0.79 | 30,230 lb (134.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | toe to apron groove weld, mean over the joint | 2,310 | 2,197 | 1.05 | 9,090 lb (40.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | toe to apron groove weld, mean over the joint | 2,334 | 2,197 | 1.06 | 9,000 lb (40.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 240,901 | toe to apron groove weld, the hardest inch of the joint | 2,472 | 2,197 | 1.13 | 8,500 lb (37.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 104,951 | toe to apron groove weld, the hardest inch of the joint | 2,499 | 2,197 | 1.14 | 8,400 lb (37.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | apron | 4,311 | 2,167 | 1.99 | 8,350 lb (37.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | apron | 6,369 | 2,167 | 2.94 | 5,650 lb (25.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | apron | 4,916 | 2,167 | 2.27 | 7,320 lb (32.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | arms | 4,322 | 1,969 | 2.20 | 8,330 lb (37.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | arms | 4,193 | 1,969 | 2.13 | 8,590 lb (38.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | arms | 6,247 | 1,969 | 3.17 | 5,760 lb (25.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | arms to sleeve weld, from the arms' moment at their root | 2,680 | 2,785 | 0.96 | 7,840 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | arms to sleeve weld, from the arms' moment at their root | 2,676 | 2,785 | 0.96 | 7,850 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | arms to sleeve weld, from the arms' moment at their root | 2,699 | 2,785 | 0.97 | 7,780 lb (34.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | sleeve between its end bands, side push | 2,136 | no hand check | none | 16,390 lb (72.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | sleeve between its end bands, side push | 2,150 | no hand check | none | 16,280 lb (72.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | sleeve between its end bands, side push | 2,803 | no hand check | none | 12,490 lb (55.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | toe | 1,283 | 1,500 | 0.86 | 28,050 lb (124.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | toe | 1,262 | 1,500 | 0.84 | 28,520 lb (126.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | toe | 1,281 | 1,500 | 0.85 | 28,110 lb (125.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | toe to apron groove weld, mean over the joint | 2,532 | 2,197 | 1.15 | 8,290 lb (36.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | toe to apron groove weld, mean over the joint | 2,387 | 2,197 | 1.09 | 8,800 lb (39.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | toe to apron groove weld, mean over the joint | 2,452 | 2,197 | 1.12 | 8,560 lb (38.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 456,143 | toe to apron groove weld, the hardest inch of the joint | 2,771 | 2,197 | 1.26 | 7,580 lb (33.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 241,550 | toe to apron groove weld, the hardest inch of the joint | 2,631 | 2,197 | 1.20 | 7,980 lb (35.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,104 | toe to apron groove weld, the hardest inch of the joint | 2,675 | 2,197 | 1.22 | 7,850 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | apron | 2,278 | 2,167 | 1.05 | 15,800 lb (70.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | apron | 2,271 | 2,167 | 1.05 | 15,850 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | arms | 3,147 | 1,969 | 1.60 | 11,440 lb (50.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | arms | 4,376 | 1,969 | 2.22 | 8,230 lb (36.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | arms to sleeve weld, from the arms' moment at their root | 2,360 | 2,785 | 0.85 | 8,900 lb (39.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | arms to sleeve weld, from the arms' moment at their root | 2,380 | 2,785 | 0.85 | 8,820 lb (39.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | mast wall, inside | 5,392 | no hand check | none | 6,490 lb (28.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | mast wall, inside | 4,994 | no hand check | none | 7,010 lb (31.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | sleeve collars, outside | 5,029 | no hand check | none | 6,960 lb (31.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | sleeve collars, outside | 4,969 | no hand check | none | 7,040 lb (31.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | sleeve wall, outside | 2,497 | no hand check | none | 14,010 lb (62.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | sleeve wall, outside | 2,526 | no hand check | none | 13,860 lb (61.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 264,870 | toe | 1,234 | 1,500 | 0.82 | 29,170 lb (129.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 107,314 | toe | 1,216 | 1,500 | 0.81 | 29,610 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | apron | 2,271 | 2,167 | 1.05 | 15,850 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | arms | 4,086 | 1,969 | 2.08 | 8,810 lb (39.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | arms to sleeve weld, from the arms' moment at their root | 2,306 | 2,785 | 0.83 | 9,110 lb (40.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | mast wall, inside | 5,725 | no hand check | none | 6,110 lb (27.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | sleeve collars, outside | 4,971 | no hand check | none | 7,040 lb (31.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | sleeve wall, outside | 2,593 | no hand check | none | 13,500 lb (60.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 257,313 | toe | 1,217 | 1,500 | 0.81 | 29,590 lb (131.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | apron | 2,770 | 2,167 | 1.28 | 13,000 lb (57.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | apron | 2,773 | 2,167 | 1.28 | 12,980 lb (57.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | arms | 4,063 | 1,969 | 2.06 | 8,860 lb (39.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | arms | 4,747 | 1,969 | 2.41 | 7,580 lb (33.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | arms to sleeve weld, from the arms' moment at their root | 2,377 | 2,785 | 0.85 | 8,830 lb (39.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | arms to sleeve weld, from the arms' moment at their root | 2,387 | 2,785 | 0.86 | 8,800 lb (39.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | mast wall, inside | 5,627 | no hand check | none | 6,220 lb (27.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | mast wall, inside | 5,257 | no hand check | none | 6,660 lb (29.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | sleeve collars, outside | 5,001 | no hand check | none | 7,000 lb (31.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | sleeve collars, outside | 5,034 | no hand check | none | 6,950 lb (30.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | sleeve wall, outside | 2,614 | no hand check | none | 13,390 lb (59.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | sleeve wall, outside | 2,513 | no hand check | none | 13,930 lb (62.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 261,548 | toe | 1,750 | 1,500 | 1.17 | 20,570 lb (91.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 105,463 | toe | 1,733 | 1,500 | 1.16 | 20,780 lb (92.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | apron | 3,298 | 2,167 | 1.52 | 10,920 lb (48.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | apron | 3,288 | 2,167 | 1.52 | 10,950 lb (48.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | arms | 3,651 | 1,969 | 1.85 | 9,860 lb (43.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | arms | 4,933 | 1,969 | 2.51 | 7,300 lb (32.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | arms to sleeve weld, from the arms' moment at their root | 2,809 | 2,785 | 1.01 | 7,480 lb (33.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | arms to sleeve weld, from the arms' moment at their root | 2,819 | 2,785 | 1.01 | 7,450 lb (33.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | mast wall, inside | 6,428 | no hand check | none | 5,440 lb (24.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | mast wall, inside | 5,770 | no hand check | none | 6,070 lb (27.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | sleeve collars, outside | 5,874 | no hand check | none | 5,960 lb (26.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | sleeve collars, outside | 5,785 | no hand check | none | 6,050 lb (26.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | sleeve wall, outside | 2,857 | no hand check | none | 12,250 lb (54.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | sleeve wall, outside | 2,923 | no hand check | none | 11,970 lb (53.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 261,813 | toe | 2,207 | 1,500 | 1.47 | 16,310 lb (72.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 105,702 | toe | 2,189 | 1,500 | 1.46 | 16,450 lb (73.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | apron | 2,861 | 2,167 | 1.32 | 12,590 lb (56.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | apron | 2,865 | 2,167 | 1.32 | 12,560 lb (55.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | arms | 4,182 | 1,969 | 2.12 | 8,610 lb (38.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | arms | 5,911 | 1,969 | 3.00 | 6,090 lb (27.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | arms to sleeve weld, from the arms' moment at their root | 2,686 | 2,785 | 0.96 | 7,820 lb (34.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | arms to sleeve weld, from the arms' moment at their root | 2,705 | 2,785 | 0.97 | 7,760 lb (34.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | toe | 1,755 | 1,500 | 1.17 | 20,510 lb (91.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | toe | 1,749 | 1,500 | 1.17 | 20,580 lb (91.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | toe to apron groove weld, mean over the joint | 2,366 | 2,197 | 1.08 | 8,870 lb (39.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | toe to apron groove weld, mean over the joint | 2,407 | 2,197 | 1.10 | 8,720 lb (38.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 238,173 | toe to apron groove weld, the hardest inch of the joint | 2,993 | 2,197 | 1.36 | 7,020 lb (31.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.3 in (7.6 mm) | 103,556 | toe to apron groove weld, the hardest inch of the joint | 3,041 | 2,197 | 1.38 | 6,900 lb (30.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | apron | 3,306 | 2,167 | 1.53 | 10,890 lb (48.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | apron | 3,305 | 2,167 | 1.53 | 10,890 lb (48.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | arms | 4,208 | 1,969 | 2.14 | 8,550 lb (38.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | arms | 5,777 | 1,969 | 2.93 | 6,230 lb (27.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | arms to sleeve weld, from the arms' moment at their root | 3,124 | 2,785 | 1.12 | 6,720 lb (29.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | arms to sleeve weld, from the arms' moment at their root | 3,163 | 2,785 | 1.14 | 6,640 lb (29.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | toe | 2,005 | 1,500 | 1.34 | 17,960 lb (79.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | toe | 1,989 | 1,500 | 1.33 | 18,100 lb (80.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | toe to apron groove weld, mean over the joint | 3,219 | 2,197 | 1.47 | 6,520 lb (29.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | toe to apron groove weld, mean over the joint | 3,266 | 2,197 | 1.49 | 6,430 lb (28.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 238,759 | toe to apron groove weld, the hardest inch of the joint | 3,465 | 2,197 | 1.58 | 6,060 lb (27.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.3 in (7.6 mm) | 104,004 | toe to apron groove weld, the hardest inch of the joint | 3,515 | 2,197 | 1.60 | 5,980 lb (26.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | apron | 2,272 | 2,167 | 1.05 | 15,840 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | arms | 4,050 | 1,969 | 2.06 | 8,890 lb (39.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | arms to sleeve weld, from the arms' moment at their root | 2,409 | 2,785 | 0.86 | 8,720 lb (38.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | mast wall, inside | 5,066 | no hand check | none | 6,910 lb (30.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | sleeve collars, outside | 2,985 | no hand check | none | 11,730 lb (52.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | sleeve wall, outside | 1,950 | no hand check | none | 17,940 lb (79.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 108,344 | toe | 1,216 | 1,500 | 0.81 | 29,600 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | apron | 2,273 | 2,167 | 1.05 | 15,840 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | arms | 4,296 | 1,969 | 2.18 | 8,380 lb (37.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | arms to sleeve weld, from the arms' moment at their root | 2,355 | 2,785 | 0.85 | 8,920 lb (39.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | mast wall, inside | 5,677 | no hand check | none | 6,170 lb (27.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | sleeve collars, outside | 2,949 | no hand check | none | 11,870 lb (52.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | sleeve wall, outside | 2,057 | no hand check | none | 17,010 lb (75.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 270,196 | toe | 1,216 | 1,500 | 0.81 | 29,620 lb (131.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | apron | 2,272 | 2,167 | 1.05 | 15,840 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | arms | 4,215 | 1,969 | 2.14 | 8,540 lb (38.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | arms to sleeve weld, from the arms' moment at their root | 2,377 | 2,785 | 0.85 | 8,830 lb (39.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | mast wall, inside | 5,019 | no hand check | none | 6,970 lb (31.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | sleeve collars, outside | 4,792 | no hand check | none | 7,300 lb (32.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | sleeve wall, outside | 2,488 | no hand check | none | 14,070 lb (62.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 111,218 | toe | 1,216 | 1,500 | 0.81 | 29,600 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | apron | 2,273 | 2,167 | 1.05 | 15,840 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | arms | 4,329 | 1,969 | 2.20 | 8,320 lb (37.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | arms to sleeve weld, from the arms' moment at their root | 2,324 | 2,785 | 0.83 | 9,040 lb (40.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | mast wall, inside | 5,775 | no hand check | none | 6,060 lb (27.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | sleeve collars, outside | 4,782 | no hand check | none | 7,320 lb (32.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | sleeve wall, outside | 2,573 | no hand check | none | 13,600 lb (60.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,614 | toe | 1,216 | 1,500 | 0.81 | 29,600 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | apron | 2,388 | 2,167 | 1.10 | 15,080 lb (67.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | arms | 3,484 | 1,969 | 1.77 | 10,330 lb (46.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | arms to sleeve weld, from the arms' moment at their root | 2,678 | 2,785 | 0.96 | 7,840 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | toe | 1,183 | 1,500 | 0.79 | 30,430 lb (135.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | toe to apron groove weld, mean over the joint | 2,316 | 2,197 | 1.05 | 9,070 lb (40.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 471,844 | toe to apron groove weld, the hardest inch of the joint | 2,477 | 2,197 | 1.13 | 8,480 lb (37.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | apron | 5,019 | 2,167 | 2.32 | 7,170 lb (31.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | apron | 6,411 | 2,167 | 2.96 | 5,620 lb (25.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | apron | 4,965 | 2,167 | 2.29 | 7,250 lb (32.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | apron above the stop, side push | 2,338 | no hand check | none | 15,400 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | apron, moving 1 in (25.4 mm) mean | 1,856 | no hand check | none | 19,400 lb (86.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | apron, moving 1 in (25.4 mm) mean | 1,928 | no hand check | none | 18,680 lb (83.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | apron, moving 1 in (25.4 mm) mean | 1,968 | no hand check | none | 18,290 lb (81.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | arms | 4,306 | 1,969 | 2.19 | 8,360 lb (37.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | arms | 4,163 | 1,969 | 2.11 | 8,650 lb (38.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | arms | 6,200 | 1,969 | 3.15 | 5,810 lb (25.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | arms to sleeve weld, from the arms' moment at their root | 2,667 | 2,785 | 0.96 | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | arms to sleeve weld, from the arms' moment at their root | 2,664 | 2,785 | 0.96 | 7,880 lb (35.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | arms to sleeve weld, from the arms' moment at their root | 2,686 | 2,785 | 0.96 | 7,820 lb (34.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | arms, moving 1 in (25.4 mm) mean | 2,289 | no hand check | none | 15,730 lb (70.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | arms, moving 1 in (25.4 mm) mean | 2,362 | no hand check | none | 15,240 lb (67.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | arms, moving 1 in (25.4 mm) mean | 2,439 | no hand check | none | 14,760 lb (65.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | sleeve between its end bands, side push | 2,226 | no hand check | none | 15,720 lb (69.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | sleeve between its end bands, side push | 2,154 | no hand check | none | 16,250 lb (72.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | sleeve between its end bands, side push | 2,660 | no hand check | none | 13,160 lb (58.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | toe | 1,284 | 1,500 | 0.86 | 28,050 lb (124.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | toe | 1,261 | 1,500 | 0.84 | 28,550 lb (127.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | toe | 1,281 | 1,500 | 0.85 | 28,110 lb (125.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | toe to apron groove weld, mean over the joint | 2,554 | 2,197 | 1.16 | 8,220 lb (36.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | toe to apron groove weld, mean over the joint | 2,400 | 2,197 | 1.09 | 8,750 lb (38.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | toe to apron groove weld, mean over the joint | 2,455 | 2,197 | 1.12 | 8,550 lb (38.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | toe to apron groove weld, the hardest inch of the joint | 2,794 | 2,197 | 1.27 | 7,520 lb (33.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | toe to apron groove weld, the hardest inch of the joint | 2,644 | 2,197 | 1.20 | 7,940 lb (35.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | toe to apron groove weld, the hardest inch of the joint | 2,678 | 2,197 | 1.22 | 7,840 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 471,242 | toe, moving 1 in (25.4 mm) mean | 1,203 | no hand check | none | 29,930 lb (133.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 250,263 | toe, moving 1 in (25.4 mm) mean | 1,195 | no hand check | none | 30,120 lb (134.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,549 | toe, moving 1 in (25.4 mm) mean | 1,189 | no hand check | none | 30,280 lb (134.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | apron | 2,277 | 2,167 | 1.05 | 15,810 lb (70.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | apron | 2,272 | 2,167 | 1.05 | 15,850 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | arms | 3,214 | 1,969 | 1.63 | 11,200 lb (49.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | arms | 4,394 | 1,969 | 2.23 | 8,190 lb (36.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | arms to sleeve weld, from the arms' moment at their root | 2,396 | 2,785 | 0.86 | 8,770 lb (39.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | arms to sleeve weld, from the arms' moment at their root | 2,408 | 2,785 | 0.86 | 8,720 lb (38.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | mast wall, inside | 5,056 | no hand check | none | 6,920 lb (30.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | mast wall, inside | 4,450 | no hand check | none | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | sleeve collars, outside | 4,503 | no hand check | none | 7,770 lb (34.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | sleeve collars, outside | 4,458 | no hand check | none | 7,850 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | sleeve wall, outside | 2,251 | no hand check | none | 15,550 lb (69.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | sleeve wall, outside | 2,240 | no hand check | none | 15,630 lb (69.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 281,214 | toe | 1,230 | 1,500 | 0.82 | 29,260 lb (130.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,984 | toe | 1,216 | 1,500 | 0.81 | 29,600 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | apron | 2,269 | 2,167 | 1.05 | 15,860 lb (70.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | arms | 4,168 | 1,969 | 2.12 | 8,640 lb (38.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | arms to sleeve weld, from the arms' moment at their root | 2,345 | 2,785 | 0.84 | 8,960 lb (39.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | mast wall, inside | 5,179 | no hand check | none | 6,760 lb (30.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | sleeve collars, outside | 4,447 | no hand check | none | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | sleeve wall, outside | 2,263 | no hand check | none | 15,460 lb (68.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 283,066 | toe | 1,216 | 1,500 | 0.81 | 29,610 lb (131.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | apron | 2,771 | 2,167 | 1.28 | 12,990 lb (57.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | apron | 2,773 | 2,167 | 1.28 | 12,980 lb (57.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | arms | 4,090 | 1,969 | 2.08 | 8,800 lb (39.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | arms | 4,840 | 1,969 | 2.46 | 7,440 lb (33.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | arms to sleeve weld, from the arms' moment at their root | 2,413 | 2,785 | 0.87 | 8,700 lb (38.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | arms to sleeve weld, from the arms' moment at their root | 2,424 | 2,785 | 0.87 | 8,660 lb (38.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | mast wall, inside | 4,943 | no hand check | none | 7,080 lb (31.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | mast wall, inside | 4,339 | no hand check | none | 8,070 lb (35.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | sleeve collars, outside | 4,449 | no hand check | none | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | sleeve collars, outside | 4,520 | no hand check | none | 7,740 lb (34.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | sleeve wall, outside | 2,281 | no hand check | none | 15,340 lb (68.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | sleeve wall, outside | 2,279 | no hand check | none | 15,350 lb (68.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 277,750 | toe | 1,782 | 1,500 | 1.19 | 20,200 lb (89.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 113,153 | toe | 1,733 | 1,500 | 1.16 | 20,780 lb (92.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | apron | 3,300 | 2,167 | 1.52 | 10,910 lb (48.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | apron | 3,294 | 2,167 | 1.52 | 10,930 lb (48.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | arms | 3,720 | 1,969 | 1.89 | 9,680 lb (43.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | arms | 5,050 | 1,969 | 2.56 | 7,130 lb (31.7 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | arms to sleeve weld, from the arms' moment at their root | 2,849 | 2,785 | 1.02 | 7,370 lb (32.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | arms to sleeve weld, from the arms' moment at their root | 2,862 | 2,785 | 1.03 | 7,340 lb (32.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | mast wall, inside | 5,801 | no hand check | none | 6,030 lb (26.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | mast wall, inside | 5,170 | no hand check | none | 6,770 lb (30.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | sleeve collars, outside | 5,261 | no hand check | none | 6,650 lb (29.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | sleeve collars, outside | 5,168 | no hand check | none | 6,770 lb (30.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | sleeve wall, outside | 2,575 | no hand check | none | 13,590 lb (60.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | sleeve wall, outside | 2,604 | no hand check | none | 13,440 lb (59.8 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 277,772 | toe | 2,210 | 1,500 | 1.47 | 16,290 lb (72.5 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 113,412 | toe | 2,217 | 1,500 | 1.48 | 16,240 lb (72.2 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | apron | 2,864 | 2,167 | 1.32 | 12,570 lb (55.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | apron, moving 1 in (25.4 mm) mean | 2,155 | no hand check | none | 16,700 lb (74.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | arms | 4,070 | 1,969 | 2.07 | 8,840 lb (39.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | arms to sleeve weld, from the arms' moment at their root | 2,680 | 2,785 | 0.96 | 7,840 lb (34.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | arms, moving 1 in (25.4 mm) mean | 2,829 | no hand check | none | 12,730 lb (56.6 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | toe | 1,771 | 1,500 | 1.18 | 20,320 lb (90.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | toe to apron groove weld, mean over the joint | 2,373 | 2,197 | 1.08 | 8,850 lb (39.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | toe to apron groove weld, the hardest inch of the joint | 3,003 | 2,197 | 1.37 | 6,990 lb (31.1 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 465,886 | toe, moving 1 in (25.4 mm) mean | 1,611 | no hand check | none | 22,350 lb (99.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | apron | 3,307 | 2,167 | 1.53 | 10,880 lb (48.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | apron, moving 1 in (25.4 mm) mean | 2,374 | no hand check | none | 15,160 lb (67.4 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | arms | 3,975 | 1,969 | 2.02 | 9,060 lb (40.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | arms to sleeve weld, from the arms' moment at their root | 3,114 | 2,785 | 1.12 | 6,740 lb (30.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | arms, moving 1 in (25.4 mm) mean | 2,540 | no hand check | none | 14,170 lb (63.0 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | toe | 2,021 | 1,500 | 1.35 | 17,820 lb (79.3 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | toe to apron groove weld, mean over the joint | 3,229 | 2,197 | 1.47 | 6,500 lb (28.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | toe to apron groove weld, the hardest inch of the joint | 3,471 | 2,197 | 1.58 | 6,050 lb (26.9 kN) |
| TJ12 front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 467,350 | toe, moving 1 in (25.4 mm) mean | 1,922 | no hand check | none | 18,730 lb (83.3 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | apron | 2,372 | 2,167 | 1.09 | 15,180 lb (67.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | apron | 2,383 | 2,167 | 1.10 | 15,110 lb (67.2 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | arms | 2,605 | 1,260 | 2.07 | 13,820 lb (61.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | arms | 3,711 | 1,260 | 2.95 | 9,700 lb (43.1 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | arms to sleeve weld, from the arms' moment at their root | 1,758 | 1,782 | 0.99 | 11,950 lb (53.2 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | arms to sleeve weld, from the arms' moment at their root | 1,772 | 1,782 | 0.99 | 11,850 lb (52.7 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | toe | 1,172 | 1,500 | 0.78 | 30,710 lb (136.6 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | toe | 1,191 | 1,500 | 0.79 | 30,230 lb (134.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | toe to apron groove weld, mean over the joint | 2,311 | 2,197 | 1.05 | 9,090 lb (40.4 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | toe to apron groove weld, mean over the joint | 2,333 | 2,197 | 1.06 | 9,000 lb (40.0 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 257,645 | toe to apron groove weld, the hardest inch of the joint | 2,476 | 2,197 | 1.13 | 8,480 lb (37.7 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,686 | toe to apron groove weld, the hardest inch of the joint | 2,495 | 2,197 | 1.14 | 8,420 lb (37.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | apron | 4,306 | 2,167 | 1.99 | 8,360 lb (37.2 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | apron | 5,093 | 2,167 | 2.35 | 7,070 lb (31.4 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | apron above the stop, side push | 2,335 | no hand check | none | 15,420 lb (68.6 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | apron above the stop, side push | 2,336 | no hand check | none | 15,410 lb (68.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | arms | 3,061 | 1,260 | 2.43 | 11,760 lb (52.3 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | arms | 4,992 | 1,260 | 3.96 | 7,210 lb (32.1 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | arms to sleeve weld, from the arms' moment at their root | 1,753 | 1,782 | 0.98 | 11,980 lb (53.3 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | arms to sleeve weld, from the arms' moment at their root | 1,766 | 1,782 | 0.99 | 11,890 lb (52.9 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | sleeve between its end bands, side push | 2,120 | no hand check | none | 16,510 lb (73.4 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | sleeve between its end bands, side push | 2,573 | no hand check | none | 13,600 lb (60.5 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | toe | 1,262 | 1,500 | 0.84 | 28,530 lb (126.9 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | toe | 1,280 | 1,500 | 0.85 | 28,120 lb (125.1 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | toe to apron groove weld, mean over the joint | 2,353 | 2,197 | 1.07 | 8,920 lb (39.7 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | toe to apron groove weld, mean over the joint | 2,455 | 2,197 | 1.12 | 8,550 lb (38.0 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 258,029 | toe to apron groove weld, the hardest inch of the joint | 2,590 | 2,197 | 1.18 | 8,110 lb (36.1 kN) |
| TJ12 front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 109,830 | toe to apron groove weld, the hardest inch of the joint | 2,687 | 2,197 | 1.22 | 7,820 lb (34.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | apron | 2,374 | 2,167 | 1.10 | 15,160 lb (67.4 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | apron | 2,374 | 2,167 | 1.10 | 15,170 lb (67.5 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | apron | 2,373 | 2,167 | 1.10 | 15,170 lb (67.5 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | arms | 5,045 | 2,625 | 1.92 | 7,140 lb (31.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | arms | 4,472 | 2,625 | 1.70 | 8,050 lb (35.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | arms | 6,702 | 2,625 | 2.55 | 5,370 lb (23.9 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | arms to sleeve weld, from the arms' moment at their root | 2,683 | 2,785 | 0.96 | 7,830 lb (34.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | arms to sleeve weld, from the arms' moment at their root | 2,693 | 2,785 | 0.97 | 7,800 lb (34.7 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | arms to sleeve weld, from the arms' moment at their root | 2,727 | 2,785 | 0.98 | 7,700 lb (34.3 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | toe | 1,183 | 1,500 | 0.79 | 30,430 lb (135.4 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | toe | 1,172 | 1,500 | 0.78 | 30,720 lb (136.6 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | toe | 1,191 | 1,500 | 0.79 | 30,230 lb (134.5 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | toe to apron groove weld, mean over the joint | 2,307 | 2,197 | 1.05 | 9,100 lb (40.5 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | toe to apron groove weld, mean over the joint | 2,310 | 2,197 | 1.05 | 9,090 lb (40.4 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | toe to apron groove weld, mean over the joint | 2,341 | 2,197 | 1.07 | 8,970 lb (39.9 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 402,277 | toe to apron groove weld, the hardest inch of the joint | 2,467 | 2,197 | 1.12 | 8,510 lb (37.9 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 219,132 | toe to apron groove weld, the hardest inch of the joint | 2,473 | 2,197 | 1.13 | 8,490 lb (37.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,464 | toe to apron groove weld, the hardest inch of the joint | 2,510 | 2,197 | 1.14 | 8,360 lb (37.2 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | apron | 2,860 | 2,167 | 1.32 | 12,590 lb (56.0 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | arms | 5,695 | 2,625 | 2.17 | 6,320 lb (28.1 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | arms to sleeve weld, from the arms' moment at their root | 2,692 | 2,785 | 0.97 | 7,800 lb (34.7 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | toe | 1,755 | 1,500 | 1.17 | 20,510 lb (91.2 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | toe to apron groove weld, mean over the joint | 2,380 | 2,197 | 1.08 | 8,820 lb (39.2 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 216,004 | toe to apron groove weld, the hardest inch of the joint | 3,008 | 2,197 | 1.37 | 6,980 lb (31.0 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | apron | 3,287 | 2,167 | 1.52 | 10,950 lb (48.7 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | arms | 5,093 | 2,625 | 1.94 | 7,070 lb (31.4 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | arms to sleeve weld, from the arms' moment at their root | 3,132 | 2,785 | 1.12 | 6,710 lb (29.8 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | toe | 2,020 | 1,500 | 1.35 | 17,820 lb (79.3 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | toe to apron groove weld, mean over the joint | 3,234 | 2,197 | 1.47 | 6,490 lb (28.9 kN) |
| TJ12 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 216,473 | toe to apron groove weld, the hardest inch of the joint | 3,481 | 2,197 | 1.58 | 6,030 lb (26.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | apron | 2,375 | 2,167 | 1.10 | 15,160 lb (67.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | apron | 2,374 | 2,167 | 1.10 | 15,160 lb (67.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | apron | 2,373 | 2,167 | 1.10 | 15,170 lb (67.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | arms | 4,980 | 2,625 | 1.90 | 7,230 lb (32.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | arms | 4,400 | 2,625 | 1.68 | 8,180 lb (36.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | arms | 6,602 | 2,625 | 2.52 | 5,450 lb (24.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | arms to sleeve weld, from the arms' moment at their root | 2,660 | 2,785 | 0.96 | 7,900 lb (35.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | arms to sleeve weld, from the arms' moment at their root | 2,669 | 2,785 | 0.96 | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | arms to sleeve weld, from the arms' moment at their root | 2,702 | 2,785 | 0.97 | 7,770 lb (34.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | toe | 1,182 | 1,500 | 0.79 | 30,450 lb (135.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | toe | 1,172 | 1,500 | 0.78 | 30,710 lb (136.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | toe | 1,191 | 1,500 | 0.79 | 30,230 lb (134.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | toe to apron groove weld, mean over the joint | 2,317 | 2,197 | 1.05 | 9,060 lb (40.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | toe to apron groove weld, mean over the joint | 2,319 | 2,197 | 1.06 | 9,060 lb (40.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | toe to apron groove weld, mean over the joint | 2,341 | 2,197 | 1.07 | 8,970 lb (39.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 432,800 | toe to apron groove weld, the hardest inch of the joint | 2,478 | 2,197 | 1.13 | 8,470 lb (37.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 236,432 | toe to apron groove weld, the hardest inch of the joint | 2,483 | 2,197 | 1.13 | 8,460 lb (37.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 105,025 | toe to apron groove weld, the hardest inch of the joint | 2,511 | 2,197 | 1.14 | 8,360 lb (37.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | apron | 4,707 | 2,167 | 2.17 | 7,650 lb (34.0 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | apron | 5,205 | 2,167 | 2.40 | 6,920 lb (30.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | apron | 5,302 | 2,167 | 2.45 | 6,790 lb (30.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | apron above the stop, side push | 2,340 | no hand check | none | 15,380 lb (68.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | apron above the stop, side push | 2,342 | no hand check | none | 15,370 lb (68.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | apron above the stop, side push | 2,341 | no hand check | none | 15,380 lb (68.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | arms | 6,014 | 2,625 | 2.29 | 5,990 lb (26.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | arms | 5,140 | 2,625 | 1.96 | 7,000 lb (31.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | arms | 8,694 | 2,625 | 3.31 | 4,140 lb (18.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | arms to sleeve weld, from the arms' moment at their root | 2,651 | 2,785 | 0.95 | 7,920 lb (35.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | arms to sleeve weld, from the arms' moment at their root | 2,659 | 2,785 | 0.95 | 7,900 lb (35.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | arms to sleeve weld, from the arms' moment at their root | 2,690 | 2,785 | 0.97 | 7,810 lb (34.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | sleeve between its end bands, side push | 2,222 | no hand check | none | 15,750 lb (70.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | sleeve between its end bands, side push | 2,271 | no hand check | none | 15,410 lb (68.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | sleeve between its end bands, side push | 2,876 | no hand check | none | 12,170 lb (54.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | toe | 1,283 | 1,500 | 0.86 | 28,050 lb (124.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | toe | 1,250 | 1,500 | 0.83 | 28,800 lb (128.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | toe | 1,281 | 1,500 | 0.85 | 28,110 lb (125.0 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | toe to apron groove weld, mean over the joint | 2,540 | 2,197 | 1.16 | 8,270 lb (36.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | toe to apron groove weld, mean over the joint | 2,420 | 2,197 | 1.10 | 8,680 lb (38.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | toe to apron groove weld, mean over the joint | 2,489 | 2,197 | 1.13 | 8,440 lb (37.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 433,429 | toe to apron groove weld, the hardest inch of the joint | 2,779 | 2,197 | 1.26 | 7,560 lb (33.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 236,701 | toe to apron groove weld, the hardest inch of the joint | 2,656 | 2,197 | 1.21 | 7,910 lb (35.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 105,125 | toe to apron groove weld, the hardest inch of the joint | 2,717 | 2,197 | 1.24 | 7,730 lb (34.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | apron | 2,266 | 2,167 | 1.05 | 15,890 lb (70.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | apron | 2,266 | 2,167 | 1.05 | 15,890 lb (70.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | apron | 2,260 | 2,167 | 1.04 | 15,930 lb (70.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | arms | 4,311 | 2,625 | 1.64 | 8,350 lb (37.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | arms | 3,798 | 2,625 | 1.45 | 9,480 lb (42.2 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | arms | 5,650 | 2,625 | 2.15 | 6,370 lb (28.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | arms to sleeve weld, from the arms' moment at their root | 2,346 | 2,785 | 0.84 | 8,950 lb (39.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | arms to sleeve weld, from the arms' moment at their root | 2,357 | 2,785 | 0.85 | 8,910 lb (39.6 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | arms to sleeve weld, from the arms' moment at their root | 2,376 | 2,785 | 0.85 | 8,840 lb (39.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | mast wall, inside | 5,740 | no hand check | none | 6,100 lb (27.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | mast wall, inside | 5,624 | no hand check | none | 6,220 lb (27.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | mast wall, inside | 4,982 | no hand check | none | 7,030 lb (31.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | sleeve collars, outside | 4,978 | no hand check | none | 7,030 lb (31.3 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | sleeve collars, outside | 5,009 | no hand check | none | 6,990 lb (31.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | sleeve collars, outside | 4,943 | no hand check | none | 7,080 lb (31.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | sleeve wall, outside | 2,548 | no hand check | none | 13,730 lb (61.1 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | sleeve wall, outside | 2,490 | no hand check | none | 14,060 lb (62.5 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | sleeve wall, outside | 2,515 | no hand check | none | 13,920 lb (61.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 507,925 | toe | 1,256 | 1,500 | 0.84 | 28,650 lb (127.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 260,179 | toe | 1,234 | 1,500 | 0.82 | 29,160 lb (129.7 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 106,849 | toe | 1,216 | 1,500 | 0.81 | 29,620 lb (131.8 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | apron | 2,260 | 2,167 | 1.04 | 15,930 lb (70.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | arms | 5,544 | 2,625 | 2.11 | 6,490 lb (28.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | arms to sleeve weld, from the arms' moment at their root | 2,337 | 2,785 | 0.84 | 8,990 lb (40.0 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | mast wall, inside | 5,575 | no hand check | none | 6,280 lb (27.9 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | sleeve collars, outside | 4,967 | no hand check | none | 7,050 lb (31.4 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | sleeve wall, outside | 2,594 | no hand check | none | 13,490 lb (60.0 kN) |
| TJ12 front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 254,455 | toe | 1,217 | 1,500 | 0.81 | 29,590 lb (131.6 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | apron | 2,374 | 2,167 | 1.10 | 15,160 lb (67.4 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | apron | 2,373 | 2,167 | 1.10 | 15,170 lb (67.5 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | arms | 4,372 | 2,625 | 1.67 | 8,230 lb (36.6 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | arms | 6,564 | 2,625 | 2.50 | 5,480 lb (24.4 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | arms to sleeve weld, from the arms' moment at their root | 2,659 | 2,785 | 0.95 | 7,900 lb (35.1 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | arms to sleeve weld, from the arms' moment at their root | 2,692 | 2,785 | 0.97 | 7,800 lb (34.7 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | toe | 1,172 | 1,500 | 0.78 | 30,720 lb (136.6 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | toe | 1,191 | 1,500 | 0.79 | 30,230 lb (134.5 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | toe to apron groove weld, mean over the joint | 2,324 | 2,197 | 1.06 | 9,040 lb (40.2 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | toe to apron groove weld, mean over the joint | 2,341 | 2,197 | 1.07 | 8,970 lb (39.9 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 245,546 | toe to apron groove weld, the hardest inch of the joint | 2,489 | 2,197 | 1.13 | 8,440 lb (37.5 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 109,426 | toe to apron groove weld, the hardest inch of the joint | 2,511 | 2,197 | 1.14 | 8,360 lb (37.2 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | apron | 2,265 | 2,167 | 1.05 | 15,900 lb (70.7 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | apron | 2,259 | 2,167 | 1.04 | 15,940 lb (70.9 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | arms | 3,852 | 2,625 | 1.47 | 9,350 lb (41.6 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | arms | 5,739 | 2,625 | 2.19 | 6,270 lb (27.9 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | arms to sleeve weld, from the arms' moment at their root | 2,391 | 2,785 | 0.86 | 8,780 lb (39.1 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | arms to sleeve weld, from the arms' moment at their root | 2,411 | 2,785 | 0.87 | 8,710 lb (38.7 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | mast wall, inside | 5,026 | no hand check | none | 6,960 lb (31.0 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | mast wall, inside | 4,455 | no hand check | none | 7,860 lb (35.0 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | sleeve collars, outside | 4,483 | no hand check | none | 7,810 lb (34.7 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | sleeve collars, outside | 4,446 | no hand check | none | 7,870 lb (35.0 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | sleeve wall, outside | 2,244 | no hand check | none | 15,600 lb (69.4 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | sleeve wall, outside | 2,236 | no hand check | none | 15,660 lb (69.7 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 276,562 | toe | 1,230 | 1,500 | 0.82 | 29,260 lb (130.2 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 114,526 | toe | 1,216 | 1,500 | 0.81 | 29,590 lb (131.6 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | apron | 2,260 | 2,167 | 1.04 | 15,930 lb (70.9 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | arms | 5,659 | 2,625 | 2.16 | 6,360 lb (28.3 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | arms to sleeve weld, from the arms' moment at their root | 2,373 | 2,785 | 0.85 | 8,850 lb (39.4 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | mast wall, inside | 5,179 | no hand check | none | 6,760 lb (30.1 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | sleeve collars, outside | 4,444 | no hand check | none | 7,880 lb (35.1 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | sleeve wall, outside | 2,262 | no hand check | none | 15,470 lb (68.8 kN) |
| TJ12 front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 280,220 | toe | 1,216 | 1,500 | 0.81 | 29,620 lb (131.8 kN) |
| TJ12 pad contact | mast and base | 0.15 in (3.8 mm) | 299,894 | base plate | 4,516 | 4,934 | 0.92 | 7,970 lb (35.5 kN) |
| TJ12 pad contact | mast and base | 0.2 in (5.1 mm) | 147,982 | base plate | 4,431 | 4,934 | 0.90 | 8,130 lb (36.2 kN) |
| TJ12 pad contact | mast and base | 0.3 in (7.6 mm) | 59,966 | base plate | 4,369 | 4,934 | 0.89 | 8,240 lb (36.7 kN) |
| TJ12 pad contact | mast and base | 0.15 in (3.8 mm) | 299,894 | mast | 5,524 | 3,078 | 1.79 | 6,340 lb (28.2 kN) |
| TJ12 pad contact | mast and base | 0.2 in (5.1 mm) | 147,982 | mast | 5,417 | 3,078 | 1.76 | 6,460 lb (28.7 kN) |
| TJ12 pad contact | mast and base | 0.3 in (7.6 mm) | 59,966 | mast | 5,633 | 3,078 | 1.83 | 6,210 lb (27.6 kN) |
| TJ12 pad contact | mast and base | 0.15 in (3.8 mm) | 299,894 | pad under the plate | 100 | 40 | 2.50 | 3,770 lb (16.8 kN) |
| TJ12 pad contact | mast and base | 0.2 in (5.1 mm) | 147,982 | pad under the plate | 131 | 40 | 3.27 | 2,890 lb (12.9 kN) |
| TJ12 pad contact | mast and base | 0.3 in (7.6 mm) | 59,966 | pad under the plate | 110 | 40 | 2.75 | 3,440 lb (15.3 kN) |
| TJ12 pad contact | mast and base | 0.15 in (3.8 mm) | 299,894 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 40 | 1.17 | 8,090 lb (36.0 kN) |
| TJ12 pad contact | mast and base | 0.2 in (5.1 mm) | 147,982 | pad under the plate, mean over 1 in (25.4 mm) square | 50 | 40 | 1.26 | 7,520 lb (33.5 kN) |
| TJ12 pad contact | mast and base | 0.3 in (7.6 mm) | 59,966 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 40 | 1.22 | 7,750 lb (34.5 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | apron | 3,950 | 3,556 | 1.11 | 9,110 lb (40.5 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | arms | 4,302 | 2,500 | 1.72 | 8,370 lb (37.2 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | arms to sleeve weld, from the arms' moment at their root | 2,570 | 2,652 | 0.97 | 8,170 lb (36.3 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | toe | 2,031 | 2,667 | 0.76 | 17,720 lb (78.8 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | toe to apron groove weld, mean over the joint | 3,860 | 3,556 | 1.09 | 5,440 lb (24.2 kN) |
| TJ12 root loss 0.0625 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,650 | toe to apron groove weld, the hardest inch of the joint | 4,131 | 3,556 | 1.16 | 5,080 lb (22.6 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | apron | 3,950 | 3,556 | 1.11 | 9,110 lb (40.5 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | arms | 4,302 | 2,500 | 1.72 | 8,370 lb (37.2 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | arms to sleeve weld, from the arms' moment at their root | 2,570 | 2,652 | 0.97 | 8,170 lb (36.3 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | toe | 2,056 | 2,667 | 0.77 | 17,510 lb (77.9 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | toe to apron groove weld, mean over the joint | 4,099 | 3,741 | 1.10 | 5,120 lb (22.8 kN) |
| TJ12 root loss 0.1875 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,498 | toe to apron groove weld, the hardest inch of the joint | 4,416 | 3,741 | 1.18 | 4,760 lb (21.2 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | apron | 3,765 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | apron | 3,765 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | apron | 3,752 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | arms | 4,028 | 2,500 | 1.61 | 8,940 lb (39.8 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | arms | 3,493 | 2,500 | 1.40 | 10,310 lb (45.9 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | arms | 5,314 | 2,500 | 2.13 | 6,780 lb (30.2 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | arms to sleeve weld, from the arms' moment at their root | 2,178 | 2,652 | 0.82 | 9,640 lb (42.9 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | arms to sleeve weld, from the arms' moment at their root | 2,189 | 2,652 | 0.83 | 9,600 lb (42.7 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | arms to sleeve weld, from the arms' moment at their root | 2,208 | 2,652 | 0.83 | 9,510 lb (42.3 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | mast wall, inside | 6,183 | no hand check | none | 5,660 lb (25.2 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | mast wall, inside | 5,793 | no hand check | none | 6,040 lb (26.9 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | mast wall, inside | 4,995 | no hand check | none | 7,010 lb (31.2 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | sleeve collars, outside | 5,401 | no hand check | none | 6,480 lb (28.8 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | sleeve collars, outside | 5,422 | no hand check | none | 6,450 lb (28.7 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | sleeve collars, outside | 5,395 | no hand check | none | 6,490 lb (28.9 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | sleeve wall, outside | 2,821 | no hand check | none | 12,410 lb (55.2 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | sleeve wall, outside | 2,705 | no hand check | none | 12,940 lb (57.6 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | sleeve wall, outside | 2,744 | no hand check | none | 12,750 lb (56.7 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 437,287 | toe | 2,236 | 2,667 | 0.84 | 16,100 lb (71.6 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 224,758 | toe | 2,176 | 2,667 | 0.82 | 16,540 lb (73.6 kN) |
| TJ12 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 92,417 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | apron | 3,766 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | apron | 3,765 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | apron | 3,753 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | arms | 4,141 | 2,500 | 1.66 | 8,690 lb (38.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | arms | 3,645 | 2,500 | 1.46 | 9,880 lb (43.9 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | arms | 5,456 | 2,500 | 2.18 | 6,600 lb (29.4 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | arms to sleeve weld, from the arms' moment at their root | 2,235 | 2,652 | 0.84 | 9,400 lb (41.8 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | arms to sleeve weld, from the arms' moment at their root | 2,245 | 2,652 | 0.85 | 9,350 lb (41.6 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | arms to sleeve weld, from the arms' moment at their root | 2,264 | 2,652 | 0.85 | 9,280 lb (41.3 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | mast wall, inside | 5,528 | no hand check | none | 6,330 lb (28.2 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | mast wall, inside | 5,166 | no hand check | none | 6,770 lb (30.1 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | mast wall, inside | 4,781 | no hand check | none | 7,320 lb (32.6 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | sleeve collars, outside | 4,770 | no hand check | none | 7,340 lb (32.6 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | sleeve collars, outside | 4,796 | no hand check | none | 7,300 lb (32.5 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | sleeve collars, outside | 4,765 | no hand check | none | 7,350 lb (32.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | sleeve wall, outside | 2,443 | no hand check | none | 14,320 lb (63.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | sleeve wall, outside | 2,398 | no hand check | none | 14,600 lb (64.9 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | sleeve wall, outside | 2,400 | no hand check | none | 14,580 lb (64.9 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 466,528 | toe | 2,232 | 2,667 | 0.84 | 16,130 lb (71.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 240,602 | toe | 2,151 | 2,667 | 0.81 | 16,730 lb (74.4 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 99,248 | toe | 2,115 | 2,667 | 0.79 | 17,020 lb (75.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | apron | 3,753 | 3,556 | 1.06 | 9,590 lb (42.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | arms | 5,313 | 2,500 | 2.13 | 6,780 lb (30.2 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | arms to sleeve weld, from the arms' moment at their root | 2,215 | 2,652 | 0.84 | 9,480 lb (42.2 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | mast wall, inside | 5,470 | no hand check | none | 6,400 lb (28.5 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | sleeve collars, outside | 4,721 | no hand check | none | 7,410 lb (33.0 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | sleeve wall, outside | 2,267 | no hand check | none | 15,440 lb (68.7 kN) |
| TJ12 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 462,344 | toe | 2,114 | 2,667 | 0.79 | 17,030 lb (75.8 kN) |
| TJ12 sleeve contact | carriage | 0.15 in (3.8 mm) | 383,026 | apron | 3,767 | 3,556 | 1.06 | 9,560 lb (42.5 kN) |
| TJ12 sleeve contact | carriage | 0.2 in (5.1 mm) | 191,721 | apron | 3,758 | 3,556 | 1.06 | 9,580 lb (42.6 kN) |
| TJ12 sleeve contact | carriage | 0.3 in (7.6 mm) | 79,035 | apron | 3,758 | 3,556 | 1.06 | 9,580 lb (42.6 kN) |
| TJ12 sleeve contact | carriage | 0.15 in (3.8 mm) | 383,026 | arms | 2,824 | 2,500 | 1.13 | 12,750 lb (56.7 kN) |
| TJ12 sleeve contact | carriage | 0.2 in (5.1 mm) | 191,721 | arms | 2,345 | 2,500 | 0.94 | 15,350 lb (68.3 kN) |
| TJ12 sleeve contact | carriage | 0.3 in (7.6 mm) | 79,035 | arms | 3,367 | 2,500 | 1.35 | 10,690 lb (47.6 kN) |
| TJ12 sleeve contact | carriage | 0.15 in (3.8 mm) | 383,026 | mast wall, inside | 2,413 | no hand check | none | 14,510 lb (64.5 kN) |
| TJ12 sleeve contact | carriage | 0.2 in (5.1 mm) | 191,721 | mast wall, inside | 2,389 | no hand check | none | 14,650 lb (65.2 kN) |
| TJ12 sleeve contact | carriage | 0.3 in (7.6 mm) | 79,035 | mast wall, inside | 2,224 | no hand check | none | 15,740 lb (70.0 kN) |
| TJ12 sleeve contact | carriage | 0.15 in (3.8 mm) | 383,026 | sleeve wall, outside | 7,132 | no hand check | none | 4,910 lb (21.8 kN) |
| TJ12 sleeve contact | carriage | 0.2 in (5.1 mm) | 191,721 | sleeve wall, outside | 6,917 | no hand check | none | 5,060 lb (22.5 kN) |
| TJ12 sleeve contact | carriage | 0.3 in (7.6 mm) | 79,035 | sleeve wall, outside | 6,919 | no hand check | none | 5,060 lb (22.5 kN) |
| TJ12 sleeve contact | carriage | 0.15 in (3.8 mm) | 383,026 | toe | 2,221 | 2,667 | 0.83 | 16,210 lb (72.1 kN) |
| TJ12 sleeve contact | carriage | 0.2 in (5.1 mm) | 191,721 | toe | 2,153 | 2,667 | 0.81 | 16,720 lb (74.4 kN) |
| TJ12 sleeve contact | carriage | 0.3 in (7.6 mm) | 79,035 | toe | 2,136 | 2,667 | 0.80 | 16,860 lb (75.0 kN) |
| TJ12 toe edge | carriage | 0.12 in (3 mm) | 599,729 | apron | 4,591 | 3,556 | 1.29 | 7,840 lb (34.9 kN) |
| TJ12 toe edge | carriage | 0.15 in (3.8 mm) | 310,451 | apron | 4,590 | 3,556 | 1.29 | 7,840 lb (34.9 kN) |
| TJ12 toe edge | carriage | 0.2 in (5.1 mm) | 150,705 | apron | 4,565 | 3,556 | 1.28 | 7,890 lb (35.1 kN) |
| TJ12 toe edge | carriage | 0.3 in (7.6 mm) | 60,203 | apron | 4,574 | 3,556 | 1.29 | 7,870 lb (35.0 kN) |
| TJ12 toe edge | carriage | 0.12 in (3 mm) | 599,729 | arms | 5,937 | 2,500 | 2.37 | 6,060 lb (27.0 kN) |
| TJ12 toe edge | carriage | 0.15 in (3.8 mm) | 310,451 | arms | 5,557 | 2,500 | 2.22 | 6,480 lb (28.8 kN) |
| TJ12 toe edge | carriage | 0.2 in (5.1 mm) | 150,705 | arms | 5,794 | 2,500 | 2.32 | 6,210 lb (27.6 kN) |
| TJ12 toe edge | carriage | 0.3 in (7.6 mm) | 60,203 | arms | 6,341 | 2,500 | 2.54 | 5,680 lb (25.3 kN) |
| TJ12 toe edge | carriage | 0.12 in (3 mm) | 599,729 | toe | 3,207 | 2,667 | 1.20 | 11,220 lb (49.9 kN) |
| TJ12 toe edge | carriage | 0.15 in (3.8 mm) | 310,451 | toe | 3,245 | 2,667 | 1.22 | 11,090 lb (49.3 kN) |
| TJ12 toe edge | carriage | 0.2 in (5.1 mm) | 150,705 | toe | 3,147 | 2,667 | 1.18 | 11,440 lb (50.9 kN) |
| TJ12 toe edge | carriage | 0.3 in (7.6 mm) | 60,203 | toe | 3,138 | 2,667 | 1.18 | 11,470 lb (51.0 kN) |
| TJ12 toe tip | carriage | 0.12 in (3 mm) | 599,311 | apron | 5,599 | 3,556 | 1.57 | 6,430 lb (28.6 kN) |
| TJ12 toe tip | carriage | 0.15 in (3.8 mm) | 310,094 | apron | 5,603 | 3,556 | 1.58 | 6,430 lb (28.6 kN) |
| TJ12 toe tip | carriage | 0.2 in (5.1 mm) | 151,099 | apron | 5,595 | 3,556 | 1.57 | 6,430 lb (28.6 kN) |
| TJ12 toe tip | carriage | 0.3 in (7.6 mm) | 60,360 | apron | 5,595 | 3,556 | 1.57 | 6,430 lb (28.6 kN) |
| TJ12 toe tip | carriage | 0.12 in (3 mm) | 599,311 | arms | 5,415 | 2,500 | 2.17 | 6,650 lb (29.6 kN) |
| TJ12 toe tip | carriage | 0.15 in (3.8 mm) | 310,094 | arms | 5,487 | 2,500 | 2.19 | 6,560 lb (29.2 kN) |
| TJ12 toe tip | carriage | 0.2 in (5.1 mm) | 151,099 | arms | 5,077 | 2,500 | 2.03 | 7,090 lb (31.5 kN) |
| TJ12 toe tip | carriage | 0.3 in (7.6 mm) | 60,360 | arms | 7,048 | 2,500 | 2.82 | 5,110 lb (22.7 kN) |
| TJ12 toe tip | carriage | 0.12 in (3 mm) | 599,311 | toe | 3,956 | 2,667 | 1.48 | 9,100 lb (40.5 kN) |
| TJ12 toe tip | carriage | 0.15 in (3.8 mm) | 310,094 | toe | 3,936 | 2,667 | 1.48 | 9,150 lb (40.7 kN) |
| TJ12 toe tip | carriage | 0.2 in (5.1 mm) | 151,099 | toe | 3,890 | 2,667 | 1.46 | 9,260 lb (41.2 kN) |
| TJ12 toe tip | carriage | 0.3 in (7.6 mm) | 60,360 | toe | 3,820 | 2,667 | 1.43 | 9,420 lb (41.9 kN) |
| TJ12 weld fillet | mast and base | 0.15 in (3.8 mm) | 321,127 | base plate | 320 | 4,934 | 0.06 | 112,560 lb (500.7 kN) |
| TJ12 weld fillet | mast and base | 0.2 in (5.1 mm) | 181,374 | base plate | 321 | 4,934 | 0.07 | 112,290 lb (499.5 kN) |
| TJ12 weld fillet | mast and base | 0.3 in (7.6 mm) | 93,156 | base plate | 320 | 4,934 | 0.06 | 112,440 lb (500.2 kN) |
| TJ12 weld fillet | mast and base | 0.15 in (3.8 mm) | 321,127 | mast | 5,275 | 3,078 | 1.71 | 6,640 lb (29.5 kN) |
| TJ12 weld fillet | mast and base | 0.2 in (5.1 mm) | 181,374 | mast | 5,062 | 3,078 | 1.64 | 6,910 lb (30.7 kN) |
| TJ12 weld fillet | mast and base | 0.3 in (7.6 mm) | 93,156 | mast | 5,318 | 3,078 | 1.73 | 6,580 lb (29.3 kN) |
| TJ12 weld fillet | mast and base | 0.15 in (3.8 mm) | 321,127 | mast weld, on the throat | 2,732 | 2,940 | 0.93 | 7,690 lb (34.2 kN) |
| TJ12 weld fillet | mast and base | 0.2 in (5.1 mm) | 181,374 | mast weld, on the throat | 2,592 | 2,940 | 0.88 | 8,100 lb (36.0 kN) |
| TJ12 weld fillet | mast and base | 0.3 in (7.6 mm) | 93,156 | mast weld, on the throat | 2,697 | 2,940 | 0.92 | 7,790 lb (34.7 kN) |
| TJ12 weld fillet | mast and base | 0.15 in (3.8 mm) | 321,127 | pad under the plate | 87 | 40 | 2.17 | 4,330 lb (19.3 kN) |
| TJ12 weld fillet | mast and base | 0.2 in (5.1 mm) | 181,374 | pad under the plate | 80 | 40 | 2.00 | 4,750 lb (21.1 kN) |
| TJ12 weld fillet | mast and base | 0.3 in (7.6 mm) | 93,156 | pad under the plate | 72 | 40 | 1.80 | 5,280 lb (23.5 kN) |
| TJ12 weld fillet | mast and base | 0.15 in (3.8 mm) | 321,127 | pad under the plate, mean over 1 in (25.4 mm) square | 51 | 40 | 1.28 | 7,370 lb (32.8 kN) |
| TJ12 weld fillet | mast and base | 0.2 in (5.1 mm) | 181,374 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 40 | 1.30 | 7,300 lb (32.5 kN) |
| TJ12 weld fillet | mast and base | 0.3 in (7.6 mm) | 93,156 | pad under the plate, mean over 1 in (25.4 mm) square | 51 | 40 | 1.28 | 7,370 lb (32.8 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 321,127 | base plate | 4,568 | 4,934 | 0.93 | 7,880 lb (35.1 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 181,374 | base plate | 4,459 | 4,934 | 0.90 | 8,070 lb (35.9 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 93,156 | base plate | 4,420 | 4,934 | 0.90 | 8,140 lb (36.2 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 321,127 | mast | 9,356 | 3,078 | 3.04 | 3,740 lb (16.6 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 181,374 | mast | 9,010 | 3,078 | 2.93 | 3,880 lb (17.3 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 93,156 | mast | 9,537 | 3,078 | 3.10 | 3,670 lb (16.3 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 321,127 | mast weld, on the throat | 4,791 | 2,940 | 1.63 | 4,380 lb (19.5 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 181,374 | mast weld, on the throat | 4,584 | 2,940 | 1.56 | 4,580 lb (20.4 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 93,156 | mast weld, on the throat | 4,724 | 2,940 | 1.61 | 4,450 lb (19.8 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 321,127 | pad under the plate | 101 | 40 | 2.52 | 3,750 lb (16.7 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 181,374 | pad under the plate | 113 | 40 | 2.83 | 3,350 lb (14.9 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 93,156 | pad under the plate | 110 | 40 | 2.75 | 3,430 lb (15.3 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 321,127 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 40 | 1.18 | 8,060 lb (35.9 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 181,374 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 40 | 1.23 | 7,680 lb (34.2 kN) |
| TJ12 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 93,156 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 40 | 1.22 | 7,750 lb (34.5 kN) |
| TJ4 | carriage | 0.15 in (3.8 mm) | 281,846 | apron | 3,235 | 3,111 | 1.04 | 11,130 lb (49.5 kN) |
| TJ4 | carriage | 0.2 in (5.1 mm) | 137,068 | apron | 3,237 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 | carriage | 0.3 in (7.6 mm) | 54,774 | apron | 3,230 | 3,111 | 1.04 | 11,140 lb (49.6 kN) |
| TJ4 | carriage | 0.15 in (3.8 mm) | 281,846 | arms | 3,550 | 2,031 | 1.75 | 10,140 lb (45.1 kN) |
| TJ4 | carriage | 0.2 in (5.1 mm) | 137,068 | arms | 3,546 | 2,031 | 1.75 | 10,150 lb (45.1 kN) |
| TJ4 | carriage | 0.3 in (7.6 mm) | 54,774 | arms | 5,180 | 2,031 | 2.55 | 6,950 lb (30.9 kN) |
| TJ4 | carriage | 0.15 in (3.8 mm) | 281,846 | toe | 1,812 | 2,222 | 0.82 | 19,870 lb (88.4 kN) |
| TJ4 | carriage | 0.2 in (5.1 mm) | 137,068 | toe | 1,790 | 2,222 | 0.81 | 20,110 lb (89.5 kN) |
| TJ4 | carriage | 0.3 in (7.6 mm) | 54,774 | toe | 1,757 | 2,222 | 0.79 | 20,490 lb (91.1 kN) |
| TJ4 | mast and base | 0.15 in (3.8 mm) | 247,441 | base plate | 400 | 4,479 | 0.09 | 89,980 lb (400.3 kN) |
| TJ4 | mast and base | 0.2 in (5.1 mm) | 122,374 | base plate | 377 | 4,479 | 0.08 | 95,490 lb (424.8 kN) |
| TJ4 | mast and base | 0.3 in (7.6 mm) | 48,679 | base plate | 394 | 4,479 | 0.09 | 91,330 lb (406.3 kN) |
| TJ4 | mast and base | 0.15 in (3.8 mm) | 247,441 | mast | 4,047 | 4,044 | 1.00 | 8,650 lb (38.5 kN) |
| TJ4 | mast and base | 0.2 in (5.1 mm) | 122,374 | mast | 4,045 | 4,044 | 1.00 | 8,650 lb (38.5 kN) |
| TJ4 | mast and base | 0.3 in (7.6 mm) | 48,679 | mast | 4,045 | 4,044 | 1.00 | 8,650 lb (38.5 kN) |
| TJ4 | mast and base | 0.15 in (3.8 mm) | 247,441 | pad under the plate | 89 | 43 | 2.07 | 4,230 lb (18.8 kN) |
| TJ4 | mast and base | 0.2 in (5.1 mm) | 122,374 | pad under the plate | 90 | 43 | 2.09 | 4,220 lb (18.8 kN) |
| TJ4 | mast and base | 0.3 in (7.6 mm) | 48,679 | pad under the plate | 64 | 43 | 1.49 | 5,950 lb (26.5 kN) |
| TJ4 | mast and base | 0.15 in (3.8 mm) | 247,441 | pad under the plate, mean over 1 in (25.4 mm) square | 53 | 43 | 1.23 | 7,130 lb (31.7 kN) |
| TJ4 | mast and base | 0.2 in (5.1 mm) | 122,374 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 43 | 1.20 | 7,360 lb (32.7 kN) |
| TJ4 | mast and base | 0.3 in (7.6 mm) | 48,679 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 43 | 1.22 | 7,240 lb (32.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | apron | 3,443 | 3,111 | 1.11 | 10,460 lb (46.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | apron | 3,445 | 3,111 | 1.11 | 10,450 lb (46.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | arms | 2,732 | 1,523 | 1.79 | 13,180 lb (58.6 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | arms | 3,717 | 1,523 | 2.44 | 9,690 lb (43.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | arms to sleeve weld, from the arms' moment at their root | 2,260 | 2,155 | 1.05 | 9,290 lb (41.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | arms to sleeve weld, from the arms' moment at their root | 2,248 | 2,155 | 1.04 | 9,340 lb (41.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | toe | 1,672 | 2,222 | 0.75 | 21,540 lb (95.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | toe | 1,637 | 2,222 | 0.74 | 21,990 lb (97.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | toe to apron groove weld, mean over the joint | 3,387 | 3,151 | 1.07 | 6,200 lb (27.6 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | toe to apron groove weld, mean over the joint | 3,431 | 3,151 | 1.09 | 6,120 lb (27.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 186,376 | toe to apron groove weld, the hardest inch of the joint | 3,623 | 3,151 | 1.15 | 5,800 lb (25.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,475 | toe to apron groove weld, the hardest inch of the joint | 3,674 | 3,151 | 1.17 | 5,720 lb (25.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | apron | 3,971 | 3,111 | 1.28 | 9,070 lb (40.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | apron | 5,759 | 3,111 | 1.85 | 6,250 lb (27.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | apron above the stop, side push | 3,401 | no hand check | none | 10,590 lb (47.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | apron above the stop, side push | 3,401 | no hand check | none | 10,590 lb (47.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | arms | 3,135 | 1,523 | 2.06 | 11,480 lb (51.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | arms | 4,792 | 1,523 | 3.15 | 7,510 lb (33.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | arms to sleeve weld, from the arms' moment at their root | 2,249 | 2,155 | 1.04 | 9,340 lb (41.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | arms to sleeve weld, from the arms' moment at their root | 2,214 | 2,155 | 1.03 | 9,490 lb (42.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | sleeve between its end bands, side push | 2,094 | no hand check | none | 16,710 lb (74.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | sleeve between its end bands, side push | 1,686 | no hand check | none | 20,760 lb (92.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | toe | 1,792 | 2,222 | 0.81 | 20,090 lb (89.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | toe | 1,705 | 2,222 | 0.77 | 21,110 lb (93.9 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | toe to apron groove weld, mean over the joint | 3,478 | 3,151 | 1.10 | 6,040 lb (26.9 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | toe to apron groove weld, mean over the joint | 3,610 | 3,151 | 1.15 | 5,820 lb (25.9 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 185,972 | toe to apron groove weld, the hardest inch of the joint | 3,822 | 3,151 | 1.21 | 5,490 lb (24.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 84,606 | toe to apron groove weld, the hardest inch of the joint | 3,963 | 3,151 | 1.26 | 5,300 lb (23.6 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | apron | 3,254 | 3,111 | 1.05 | 11,060 lb (49.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | apron | 3,247 | 3,111 | 1.04 | 11,090 lb (49.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | arms | 1,773 | 1,523 | 1.16 | 20,310 lb (90.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | arms | 2,279 | 1,523 | 1.50 | 15,790 lb (70.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | arms to sleeve weld, from the arms' moment at their root | 1,651 | 2,155 | 0.77 | 12,720 lb (56.6 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | arms to sleeve weld, from the arms' moment at their root | 1,617 | 2,155 | 0.75 | 12,980 lb (57.7 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | mast wall, inside | 6,059 | no hand check | none | 5,780 lb (25.7 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | mast wall, inside | 4,979 | no hand check | none | 7,030 lb (31.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | sleeve collars, outside | 4,425 | no hand check | none | 7,910 lb (35.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | sleeve collars, outside | 4,328 | no hand check | none | 8,090 lb (36.0 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | sleeve wall, outside | 2,674 | no hand check | none | 13,090 lb (58.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | sleeve wall, outside | 2,531 | no hand check | none | 13,830 lb (61.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 200,164 | toe | 1,782 | 2,222 | 0.80 | 20,200 lb (89.9 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,838 | toe | 1,735 | 2,222 | 0.78 | 20,750 lb (92.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | apron | 4,735 | 3,111 | 1.52 | 7,600 lb (33.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | arms | 2,701 | 1,523 | 1.77 | 13,330 lb (59.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | arms to sleeve weld, from the arms' moment at their root | 1,982 | 2,155 | 0.92 | 10,600 lb (47.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | mast wall, inside | 5,996 | no hand check | none | 5,840 lb (26.0 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | sleeve collars, outside | 5,249 | no hand check | none | 6,670 lb (29.7 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | sleeve wall, outside | 3,004 | no hand check | none | 11,650 lb (51.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 79,493 | toe | 3,136 | 2,222 | 1.41 | 11,480 lb (51.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | apron | 4,317 | 3,111 | 1.39 | 8,340 lb (37.1 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | arms | 3,612 | 1,523 | 2.37 | 9,970 lb (44.3 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | arms to sleeve weld, from the arms' moment at their root | 2,259 | 2,155 | 1.05 | 9,300 lb (41.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | toe | 2,690 | 2,222 | 1.21 | 13,380 lb (59.5 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | toe to apron groove weld, mean over the joint | 3,456 | 3,151 | 1.10 | 6,080 lb (27.0 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 183,976 | toe to apron groove weld, the hardest inch of the joint | 4,517 | 3,151 | 1.43 | 4,650 lb (20.7 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | apron | 4,756 | 3,111 | 1.53 | 7,570 lb (33.7 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | arms | 3,128 | 1,523 | 2.05 | 11,510 lb (51.2 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | arms to sleeve weld, from the arms' moment at their root | 2,643 | 2,155 | 1.23 | 7,950 lb (35.4 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | toe | 2,830 | 2,222 | 1.27 | 12,720 lb (56.6 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | toe to apron groove weld, mean over the joint | 4,719 | 3,151 | 1.50 | 4,450 lb (19.8 kN) |
| TJ4 arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 184,215 | toe to apron groove weld, the hardest inch of the joint | 5,064 | 3,151 | 1.61 | 4,150 lb (18.5 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | apron | 3,245 | 3,111 | 1.04 | 11,090 lb (49.3 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | arms | 1,983 | 1,523 | 1.30 | 18,160 lb (80.8 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | arms to sleeve weld, from the arms' moment at their root | 1,432 | 2,155 | 0.66 | 14,660 lb (65.2 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | mast wall, inside | 5,816 | no hand check | none | 6,020 lb (26.8 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | sleeve collars, outside | 4,725 | no hand check | none | 7,410 lb (33.0 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | sleeve wall, outside | 2,719 | no hand check | none | 12,870 lb (57.2 kN) |
| TJ4 arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,004 | toe | 1,754 | 2,222 | 0.79 | 20,530 lb (91.3 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 293,209 | base plate | 486 | 3,359 | 0.14 | 74,040 lb (329.3 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 142,233 | base plate | 470 | 3,359 | 0.14 | 76,530 lb (340.4 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 55,953 | base plate | 485 | 3,359 | 0.14 | 74,170 lb (329.9 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 293,209 | mast | 3,982 | 4,044 | 0.98 | 8,790 lb (39.1 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 142,233 | mast | 3,982 | 4,044 | 0.98 | 8,790 lb (39.1 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 55,953 | mast | 3,983 | 4,044 | 0.98 | 8,790 lb (39.1 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 293,209 | pad under the plate | 57 | 32 | 1.78 | 6,650 lb (29.6 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 142,233 | pad under the plate | 64 | 32 | 2.00 | 5,900 lb (26.2 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 55,953 | pad under the plate | 62 | 32 | 1.94 | 6,110 lb (27.2 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.15 in (3.8 mm) | 293,209 | pad under the plate, mean over 1 in (25.4 mm) square | 48 | 32 | 1.48 | 7,970 lb (35.5 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.2 in (5.1 mm) | 142,233 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 32 | 1.42 | 8,320 lb (37.0 kN) |
| TJ4 base 0.75x8+2 | mast and base | 0.3 in (7.6 mm) | 55,953 | pad under the plate, mean over 1 in (25.4 mm) square | 47 | 32 | 1.47 | 8,070 lb (35.9 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 291,540 | base plate | 1,514 | 1,612 | 0.94 | 23,780 lb (105.8 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 160,499 | base plate | 1,455 | 1,612 | 0.90 | 24,740 lb (110.0 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 80,211 | base plate | 1,532 | 1,612 | 0.95 | 23,500 lb (104.5 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 291,540 | mast | 5,933 | 4,044 | 1.47 | 5,900 lb (26.2 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 160,499 | mast | 6,120 | 4,044 | 1.51 | 5,720 lb (25.4 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 80,211 | mast | 6,198 | 4,044 | 1.53 | 5,650 lb (25.1 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 291,540 | mast weld, on the throat | 3,332 | 3,541 | 0.94 | 6,300 lb (28.0 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 160,499 | mast weld, on the throat | 3,330 | 3,541 | 0.94 | 6,310 lb (28.1 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 80,211 | mast weld, on the throat | 3,626 | 3,541 | 1.02 | 5,790 lb (25.8 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 291,540 | pad under the plate | 57 | 43 | 1.33 | 6,670 lb (29.7 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 160,499 | pad under the plate | 61 | 43 | 1.42 | 6,220 lb (27.7 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 80,211 | pad under the plate | 53 | 43 | 1.23 | 7,090 lb (31.5 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 291,540 | pad under the plate, mean over 1 in (25.4 mm) square | 31 | 43 | 0.72 | 12,290 lb (54.7 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 160,499 | pad under the plate, mean over 1 in (25.4 mm) square | 30 | 43 | 0.69 | 12,720 lb (56.6 kN) |
| TJ4 base 1.25x6+2 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 80,211 | pad under the plate, mean over 1 in (25.4 mm) square | 30 | 43 | 0.69 | 12,740 lb (56.7 kN) |
| TJ4 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 185,625 | base plate | 1,080 | 1,209 | 0.89 | 33,330 lb (148.3 kN) |
| TJ4 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 185,625 | mast | 5,825 | 4,044 | 1.44 | 6,010 lb (26.7 kN) |
| TJ4 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 185,625 | mast weld, on the throat | 3,301 | 3,541 | 0.93 | 6,360 lb (28.3 kN) |
| TJ4 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 185,625 | pad under the plate | 45 | 32 | 1.41 | 8,330 lb (37.1 kN) |
| TJ4 base 1.25x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 185,625 | pad under the plate, mean over 1 in (25.4 mm) square | 23 | 32 | 0.71 | 16,690 lb (74.2 kN) |
| TJ4 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 127,487 | base plate | 488 | 2,519 | 0.19 | 73,700 lb (327.8 kN) |
| TJ4 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 127,487 | mast | 4,014 | 4,044 | 0.99 | 8,720 lb (38.8 kN) |
| TJ4 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 127,487 | pad under the plate | 79 | 43 | 1.84 | 4,770 lb (21.2 kN) |
| TJ4 base 1x6+2 | mast and base | 0.2 in (5.1 mm) | 127,487 | pad under the plate, mean over 1 in (25.4 mm) square | 40 | 43 | 0.94 | 9,360 lb (41.6 kN) |
| TJ4 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 154,184 | base plate | 2,178 | 2,519 | 0.86 | 16,530 lb (73.5 kN) |
| TJ4 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 154,184 | mast | 6,884 | 4,044 | 1.70 | 5,080 lb (22.6 kN) |
| TJ4 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 154,184 | mast weld, on the throat | 3,803 | 3,541 | 1.07 | 5,520 lb (24.6 kN) |
| TJ4 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 154,184 | pad under the plate | 68 | 43 | 1.58 | 5,600 lb (24.9 kN) |
| TJ4 base 1x6+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 154,184 | pad under the plate, mean over 1 in (25.4 mm) square | 36 | 43 | 0.84 | 10,480 lb (46.6 kN) |
| TJ4 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 158,715 | base plate | 2,219 | 2,751 | 0.81 | 16,220 lb (72.2 kN) |
| TJ4 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 158,715 | mast | 6,882 | 4,044 | 1.70 | 5,090 lb (22.6 kN) |
| TJ4 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 158,715 | mast weld, on the throat | 3,991 | 3,541 | 1.13 | 5,260 lb (23.4 kN) |
| TJ4 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 158,715 | pad under the plate | 74 | 33 | 2.24 | 5,110 lb (22.7 kN) |
| TJ4 base 1x6+3 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 158,715 | pad under the plate, mean over 1 in (25.4 mm) square | 36 | 33 | 1.11 | 10,370 lb (46.1 kN) |
| TJ4 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 309,709 | base plate | 487 | 1,889 | 0.26 | 73,970 lb (329.0 kN) |
| TJ4 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 149,663 | base plate | 459 | 1,889 | 0.24 | 78,410 lb (348.8 kN) |
| TJ4 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 58,517 | base plate | 471 | 1,889 | 0.25 | 76,410 lb (339.9 kN) |
| TJ4 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 309,709 | mast | 3,967 | 4,044 | 0.98 | 8,820 lb (39.2 kN) |
| TJ4 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 149,663 | mast | 3,962 | 4,044 | 0.98 | 8,830 lb (39.3 kN) |
| TJ4 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 58,517 | mast | 3,960 | 4,044 | 0.98 | 8,840 lb (39.3 kN) |
| TJ4 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 309,709 | pad under the plate | 51 | 32 | 1.59 | 7,460 lb (33.2 kN) |
| TJ4 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 149,663 | pad under the plate | 47 | 32 | 1.47 | 8,110 lb (36.1 kN) |
| TJ4 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 58,517 | pad under the plate | 41 | 32 | 1.28 | 9,230 lb (41.1 kN) |
| TJ4 base 1x8+2 | mast and base | 0.15 in (3.8 mm) | 309,709 | pad under the plate, mean over 1 in (25.4 mm) square | 32 | 32 | 1.00 | 11,820 lb (52.6 kN) |
| TJ4 base 1x8+2 | mast and base | 0.2 in (5.1 mm) | 149,663 | pad under the plate, mean over 1 in (25.4 mm) square | 32 | 32 | 0.99 | 11,890 lb (52.9 kN) |
| TJ4 base 1x8+2 | mast and base | 0.3 in (7.6 mm) | 58,517 | pad under the plate, mean over 1 in (25.4 mm) square | 31 | 32 | 0.98 | 12,060 lb (53.6 kN) |
| TJ4 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 177,305 | base plate | 1,640 | 1,889 | 0.87 | 21,950 lb (97.6 kN) |
| TJ4 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 177,305 | mast | 6,376 | 4,044 | 1.58 | 5,490 lb (24.4 kN) |
| TJ4 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 177,305 | mast weld, on the throat | 3,508 | 3,541 | 0.99 | 5,990 lb (26.6 kN) |
| TJ4 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 177,305 | pad under the plate | 50 | 32 | 1.56 | 7,640 lb (34.0 kN) |
| TJ4 base 1x8+2 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 177,305 | pad under the plate, mean over 1 in (25.4 mm) square | 27 | 32 | 0.83 | 14,180 lb (63.1 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 303,181 | apron | 3,241 | 3,111 | 1.04 | 11,110 lb (49.4 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 152,363 | apron | 3,238 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 303,181 | arms | 3,570 | 2,031 | 1.76 | 10,090 lb (44.9 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 152,363 | arms | 3,562 | 2,031 | 1.75 | 10,110 lb (45.0 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 303,181 | arms to sleeve weld, from the arms' moment at their root | 2,123 | 2,155 | 0.99 | 9,890 lb (44.0 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 152,363 | arms to sleeve weld, from the arms' moment at their root | 2,167 | 2,155 | 1.01 | 9,690 lb (43.1 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.15 in (3.8 mm) | 303,181 | toe | 1,800 | 2,222 | 0.81 | 20,000 lb (89.0 kN) |
| TJ4 collars 1.5x0.237 | carriage | 0.2 in (5.1 mm) | 152,363 | toe | 1,770 | 2,222 | 0.80 | 20,340 lb (90.5 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | apron | 3,424 | 3,111 | 1.10 | 10,510 lb (46.8 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | apron | 3,421 | 3,111 | 1.10 | 10,520 lb (46.8 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | apron | 3,423 | 3,111 | 1.10 | 10,520 lb (46.8 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | arms | 3,621 | 2,031 | 1.78 | 9,940 lb (44.2 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | arms | 3,634 | 2,031 | 1.79 | 9,910 lb (44.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | arms | 5,320 | 2,031 | 2.62 | 6,770 lb (30.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | arms to sleeve weld, from the arms' moment at their root | 2,176 | 2,155 | 1.01 | 9,650 lb (42.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | arms to sleeve weld, from the arms' moment at their root | 2,219 | 2,155 | 1.03 | 9,460 lb (42.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | arms to sleeve weld, from the arms' moment at their root | 2,307 | 2,155 | 1.07 | 9,100 lb (40.5 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | toe | 1,688 | 2,222 | 0.76 | 21,330 lb (94.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | toe | 1,674 | 2,222 | 0.75 | 21,500 lb (95.6 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | toe | 1,652 | 2,222 | 0.74 | 21,800 lb (97.0 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | toe to apron groove weld, mean over the joint | 3,412 | 3,151 | 1.08 | 6,150 lb (27.4 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | toe to apron groove weld, mean over the joint | 3,374 | 3,151 | 1.07 | 6,220 lb (27.7 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | toe to apron groove weld, mean over the joint | 3,442 | 3,151 | 1.09 | 6,100 lb (27.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 319,304 | toe to apron groove weld, the hardest inch of the joint | 3,647 | 3,151 | 1.16 | 5,760 lb (25.6 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 173,998 | toe to apron groove weld, the hardest inch of the joint | 3,610 | 3,151 | 1.15 | 5,820 lb (25.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 81,157 | toe to apron groove weld, the hardest inch of the joint | 3,687 | 3,151 | 1.17 | 5,700 lb (25.4 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | apron | 6,371 | 3,111 | 2.05 | 5,650 lb (25.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | apron | 4,569 | 3,111 | 1.47 | 7,880 lb (35.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | apron | 4,866 | 3,111 | 1.56 | 7,400 lb (32.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | apron above the stop, side push | 3,402 | no hand check | none | 10,580 lb (47.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | apron above the stop, side push | 3,401 | no hand check | none | 10,580 lb (47.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | apron above the stop, side push | 3,404 | no hand check | none | 10,570 lb (47.0 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | arms | 4,571 | 2,031 | 2.25 | 7,880 lb (35.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | arms | 4,294 | 2,031 | 2.11 | 8,380 lb (37.3 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | arms | 6,996 | 2,031 | 3.44 | 5,150 lb (22.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | arms to sleeve weld, from the arms' moment at their root | 2,167 | 2,155 | 1.01 | 9,690 lb (43.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | arms to sleeve weld, from the arms' moment at their root | 2,212 | 2,155 | 1.03 | 9,490 lb (42.2 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | arms to sleeve weld, from the arms' moment at their root | 2,289 | 2,155 | 1.06 | 9,170 lb (40.8 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | sleeve between its end bands, side push | 2,083 | no hand check | none | 16,800 lb (74.7 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | sleeve between its end bands, side push | 2,216 | no hand check | none | 15,800 lb (70.3 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | sleeve between its end bands, side push | 2,219 | no hand check | none | 15,770 lb (70.1 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | toe | 1,811 | 2,222 | 0.82 | 19,880 lb (88.4 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | toe | 1,792 | 2,222 | 0.81 | 20,090 lb (89.4 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | toe | 1,801 | 2,222 | 0.81 | 19,990 lb (88.9 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | toe to apron groove weld, mean over the joint | 3,695 | 3,151 | 1.17 | 5,680 lb (25.3 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | toe to apron groove weld, mean over the joint | 3,440 | 3,151 | 1.09 | 6,110 lb (27.2 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | toe to apron groove weld, mean over the joint | 3,643 | 3,151 | 1.16 | 5,760 lb (25.6 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 319,745 | toe to apron groove weld, the hardest inch of the joint | 4,052 | 3,151 | 1.29 | 5,180 lb (23.0 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 174,157 | toe to apron groove weld, the hardest inch of the joint | 3,779 | 3,151 | 1.20 | 5,560 lb (24.7 kN) |
| TJ4 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 81,176 | toe to apron groove weld, the hardest inch of the joint | 3,986 | 3,151 | 1.26 | 5,270 lb (23.4 kN) |
| TJ4 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 320,626 | apron | 3,657 | 3,111 | 1.18 | 9,840 lb (43.8 kN) |
| TJ4 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 320,626 | arms | 3,689 | 2,031 | 1.82 | 9,760 lb (43.4 kN) |
| TJ4 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 320,626 | heel of the rolled angle | 4,465 | no hand check | none | 8,060 lb (35.9 kN) |
| TJ4 collars 1.5x0.237 heel 0.5 | carriage | 0.15 in (3.8 mm) | 320,626 | toe | 1,731 | 2,222 | 0.78 | 20,800 lb (92.5 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | apron | 4,906 | 3,111 | 1.58 | 7,340 lb (32.6 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | apron | 4,638 | 3,111 | 1.49 | 7,760 lb (34.5 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | apron | 4,444 | 3,111 | 1.43 | 8,100 lb (36.0 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | apron above the stop, side push | 3,212 | no hand check | none | 11,210 lb (49.9 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | apron above the stop, side push | 3,216 | no hand check | none | 11,200 lb (49.8 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | apron above the stop, side push | 3,222 | no hand check | none | 11,170 lb (49.7 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | arms | 4,455 | 2,031 | 2.19 | 8,080 lb (35.9 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | arms | 4,161 | 2,031 | 2.05 | 8,650 lb (38.5 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | arms | 6,786 | 2,031 | 3.34 | 5,300 lb (23.6 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | arms to sleeve weld, from the arms' moment at their root | 2,123 | 2,155 | 0.99 | 9,890 lb (44.0 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | arms to sleeve weld, from the arms' moment at their root | 2,157 | 2,155 | 1.00 | 9,740 lb (43.3 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | arms to sleeve weld, from the arms' moment at their root | 2,234 | 2,155 | 1.04 | 9,400 lb (41.8 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | sleeve between its end bands, side push | 2,014 | no hand check | none | 17,370 lb (77.3 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | sleeve between its end bands, side push | 2,117 | no hand check | none | 16,530 lb (73.5 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | sleeve between its end bands, side push | 2,133 | no hand check | none | 16,410 lb (73.0 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.15 in (3.8 mm) | 303,272 | toe | 1,974 | 2,222 | 0.89 | 18,240 lb (81.1 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.2 in (5.1 mm) | 152,783 | toe | 1,927 | 2,222 | 0.87 | 18,680 lb (83.1 kN) |
| TJ4 collars 1.5x0.237 side 0.3 | carriage | 0.3 in (7.6 mm) | 61,545 | toe | 1,914 | 2,222 | 0.86 | 18,800 lb (83.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | apron | 3,236 | 3,111 | 1.04 | 11,130 lb (49.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | apron | 3,241 | 3,111 | 1.04 | 11,110 lb (49.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | apron | 3,231 | 3,111 | 1.04 | 11,140 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | arms | 1,676 | 2,031 | 0.83 | 21,480 lb (95.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | arms | 1,590 | 2,031 | 0.78 | 22,640 lb (100.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | arms | 2,394 | 2,031 | 1.18 | 15,040 lb (66.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | mast wall, inside | 2,848 | no hand check | none | 12,290 lb (54.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | mast wall, inside | 2,673 | no hand check | none | 13,090 lb (58.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | mast wall, inside | 2,495 | no hand check | none | 14,030 lb (62.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | sleeve collars, outside | 2,485 | no hand check | none | 14,080 lb (62.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | sleeve collars, outside | 2,490 | no hand check | none | 14,060 lb (62.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | sleeve collars, outside | 2,470 | no hand check | none | 14,170 lb (63.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | sleeve wall, outside | 1,308 | no hand check | none | 26,760 lb (119.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | sleeve wall, outside | 1,309 | no hand check | none | 26,740 lb (118.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | sleeve wall, outside | 1,288 | no hand check | none | 27,180 lb (120.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.15 in (3.8 mm) | 356,610 | toe | 1,808 | 2,222 | 0.81 | 19,910 lb (88.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.2 in (5.1 mm) | 181,916 | toe | 1,795 | 2,222 | 0.81 | 20,050 lb (89.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact | carriage | 0.3 in (7.6 mm) | 75,197 | toe | 1,746 | 2,222 | 0.79 | 20,610 lb (91.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | apron | 3,240 | 3,111 | 1.04 | 11,110 lb (49.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | apron | 3,239 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | apron | 3,228 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | arms | 2,241 | 2,031 | 1.10 | 16,060 lb (71.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | arms | 2,070 | 2,031 | 1.02 | 17,390 lb (77.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | arms | 2,782 | 2,031 | 1.37 | 12,940 lb (57.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | arms to sleeve weld, from the arms' moment at their root | 1,451 | 2,155 | 0.67 | 14,470 lb (64.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | arms to sleeve weld, from the arms' moment at their root | 1,466 | 2,155 | 0.68 | 14,330 lb (63.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | arms to sleeve weld, from the arms' moment at their root | 1,482 | 2,155 | 0.69 | 14,170 lb (63.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | mast wall, inside | 6,639 | no hand check | none | 5,270 lb (23.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | mast wall, inside | 6,241 | no hand check | none | 5,610 lb (25.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | mast wall, inside | 5,905 | no hand check | none | 5,930 lb (26.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | sleeve collars, outside | 4,857 | no hand check | none | 7,210 lb (32.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | sleeve collars, outside | 4,857 | no hand check | none | 7,210 lb (32.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | sleeve collars, outside | 4,793 | no hand check | none | 7,300 lb (32.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | sleeve wall, outside | 3,103 | no hand check | none | 11,280 lb (50.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | sleeve wall, outside | 2,955 | no hand check | none | 11,840 lb (52.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | sleeve wall, outside | 2,757 | no hand check | none | 12,690 lb (56.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 356,505 | toe | 1,808 | 2,222 | 0.81 | 19,910 lb (88.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 182,734 | toe | 1,790 | 2,222 | 0.81 | 20,110 lb (89.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 75,068 | toe | 1,754 | 2,222 | 0.79 | 20,520 lb (91.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | apron | 3,229 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | arms | 2,784 | 2,031 | 1.37 | 12,930 lb (57.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | arms to sleeve weld, from the arms' moment at their root | 1,418 | 2,155 | 0.66 | 14,810 lb (65.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | mast wall, inside | 6,803 | no hand check | none | 5,140 lb (22.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | sleeve collars, outside | 4,810 | no hand check | none | 7,280 lb (32.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | sleeve wall, outside | 3,143 | no hand check | none | 11,130 lb (49.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 421,227 | toe | 1,769 | 2,222 | 0.80 | 20,350 lb (90.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | apron | 3,230 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | arms | 2,776 | 2,031 | 1.37 | 12,970 lb (57.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | arms to sleeve weld, from the arms' moment at their root | 1,412 | 2,155 | 0.66 | 14,870 lb (66.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | mast wall, inside | 6,583 | no hand check | none | 5,320 lb (23.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | sleeve collars, outside | 4,819 | no hand check | none | 7,260 lb (32.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | sleeve wall, outside | 3,088 | no hand check | none | 11,330 lb (50.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.11 | carriage | 0.3 in (7.6 mm) | 360,494 | toe | 1,737 | 2,222 | 0.78 | 20,730 lb (92.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | apron | 3,229 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | arms | 2,778 | 2,031 | 1.37 | 12,960 lb (57.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | arms to sleeve weld, from the arms' moment at their root | 1,429 | 2,155 | 0.66 | 14,690 lb (65.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | mast wall, inside | 6,333 | no hand check | none | 5,530 lb (24.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | sleeve collars, outside | 4,789 | no hand check | none | 7,310 lb (32.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | sleeve wall, outside | 2,861 | no hand check | none | 12,230 lb (54.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 296,436 | toe | 1,769 | 2,222 | 0.80 | 20,350 lb (90.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | apron | 3,229 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | arms | 2,768 | 2,031 | 1.36 | 13,010 lb (57.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | arms to sleeve weld, from the arms' moment at their root | 1,425 | 2,155 | 0.66 | 14,740 lb (65.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | mast wall, inside | 7,114 | no hand check | none | 4,920 lb (21.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | sleeve collars, outside | 4,786 | no hand check | none | 7,310 lb (32.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | sleeve wall, outside | 3,102 | no hand check | none | 11,280 lb (50.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.13 | carriage | 0.3 in (7.6 mm) | 222,730 | toe | 1,753 | 2,222 | 0.79 | 20,540 lb (91.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | apron | 3,233 | 3,111 | 1.04 | 11,140 lb (49.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | arms | 2,816 | 2,031 | 1.39 | 12,780 lb (56.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | arms to sleeve weld, from the arms' moment at their root | 1,455 | 2,155 | 0.68 | 14,440 lb (64.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | mast wall, inside | 6,987 | no hand check | none | 5,010 lb (22.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | sleeve collars, outside | 4,825 | no hand check | none | 7,250 lb (32.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | sleeve wall, outside | 3,171 | no hand check | none | 11,040 lb (49.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 169,204 | toe | 1,737 | 2,222 | 0.78 | 20,730 lb (92.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | apron | 4,153 | 3,111 | 1.33 | 8,670 lb (38.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | apron | 4,159 | 3,111 | 1.34 | 8,660 lb (38.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | arms | 3,407 | 2,031 | 1.68 | 10,570 lb (47.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | arms | 4,039 | 2,031 | 1.99 | 8,910 lb (39.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | arms to sleeve weld, from the arms' moment at their root | 1,470 | 2,155 | 0.68 | 14,290 lb (63.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | arms to sleeve weld, from the arms' moment at their root | 1,483 | 2,155 | 0.69 | 14,160 lb (63.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | mast wall, inside | 6,438 | no hand check | none | 5,440 lb (24.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | mast wall, inside | 5,995 | no hand check | none | 5,840 lb (26.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | sleeve collars, outside | 4,848 | no hand check | none | 7,220 lb (32.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | sleeve collars, outside | 4,767 | no hand check | none | 7,340 lb (32.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | sleeve wall, outside | 2,974 | no hand check | none | 11,770 lb (52.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | sleeve wall, outside | 2,842 | no hand check | none | 12,320 lb (54.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 180,201 | toe | 2,622 | 2,222 | 1.18 | 13,730 lb (61.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 73,846 | toe | 2,603 | 2,222 | 1.17 | 13,830 lb (61.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | apron | 4,726 | 3,111 | 1.52 | 7,620 lb (33.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | apron | 4,716 | 3,111 | 1.52 | 7,630 lb (33.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | arms | 2,532 | 2,031 | 1.25 | 14,220 lb (63.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | arms | 3,362 | 2,031 | 1.66 | 10,710 lb (47.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | arms to sleeve weld, from the arms' moment at their root | 1,811 | 2,155 | 0.84 | 11,590 lb (51.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | arms to sleeve weld, from the arms' moment at their root | 1,833 | 2,155 | 0.85 | 11,460 lb (51.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | mast wall, inside | 7,977 | no hand check | none | 4,390 lb (19.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | mast wall, inside | 7,174 | no hand check | none | 4,880 lb (21.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | sleeve collars, outside | 5,930 | no hand check | none | 5,900 lb (26.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | sleeve collars, outside | 5,858 | no hand check | none | 5,970 lb (26.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | sleeve wall, outside | 3,570 | no hand check | none | 9,800 lb (43.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | sleeve wall, outside | 3,304 | no hand check | none | 10,590 lb (47.1 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 180,504 | toe | 3,192 | 2,222 | 1.44 | 11,280 lb (50.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 73,728 | toe | 3,139 | 2,222 | 1.41 | 11,470 lb (51.0 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | apron | 4,165 | 3,111 | 1.34 | 8,640 lb (38.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | apron | 4,129 | 3,111 | 1.33 | 8,720 lb (38.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | arms | 3,180 | 2,031 | 1.57 | 11,320 lb (50.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | arms | 3,088 | 2,031 | 1.52 | 11,660 lb (51.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | mast wall, inside | 3,000 | no hand check | none | 11,670 lb (51.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | mast wall, inside | 2,849 | no hand check | none | 12,290 lb (54.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | sleeve collars, outside | 2,575 | no hand check | none | 13,590 lb (60.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | sleeve collars, outside | 2,565 | no hand check | none | 13,650 lb (60.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | sleeve wall, outside | 1,506 | no hand check | none | 23,250 lb (103.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | sleeve wall, outside | 1,304 | no hand check | none | 26,840 lb (119.4 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.15 in (3.8 mm) | 356,384 | toe | 2,726 | 2,222 | 1.23 | 13,210 lb (58.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe edge | carriage | 0.2 in (5.1 mm) | 178,994 | toe | 2,628 | 2,222 | 1.18 | 13,700 lb (60.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | apron | 4,726 | 3,111 | 1.52 | 7,620 lb (33.9 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | apron | 4,739 | 3,111 | 1.52 | 7,600 lb (33.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | arms | 2,114 | 2,031 | 1.04 | 17,030 lb (75.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | arms | 1,804 | 2,031 | 0.89 | 19,960 lb (88.8 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | mast wall, inside | 3,593 | no hand check | none | 9,740 lb (43.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | mast wall, inside | 3,344 | no hand check | none | 10,470 lb (46.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | sleeve collars, outside | 3,264 | no hand check | none | 10,720 lb (47.7 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | sleeve collars, outside | 3,269 | no hand check | none | 10,710 lb (47.6 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | sleeve wall, outside | 1,706 | no hand check | none | 20,510 lb (91.2 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | sleeve wall, outside | 1,669 | no hand check | none | 20,970 lb (93.3 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.15 in (3.8 mm) | 355,888 | toe | 3,238 | 2,222 | 1.46 | 11,120 lb (49.5 kN) |
| TJ4 collars 1.5x0.237 sleeve contact toe tip | carriage | 0.2 in (5.1 mm) | 179,410 | toe | 3,201 | 2,222 | 1.44 | 11,240 lb (50.0 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | apron | 4,322 | 3,111 | 1.39 | 8,330 lb (37.1 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | apron | 4,316 | 3,111 | 1.39 | 8,340 lb (37.1 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | arms | 4,816 | 2,031 | 2.37 | 7,470 lb (33.2 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | arms | 4,715 | 2,031 | 2.32 | 7,640 lb (34.0 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | arms to sleeve weld, from the arms' moment at their root | 2,176 | 2,155 | 1.01 | 9,650 lb (42.9 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | arms to sleeve weld, from the arms' moment at their root | 2,215 | 2,155 | 1.03 | 9,480 lb (42.2 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | toe | 2,721 | 2,222 | 1.22 | 13,230 lb (58.8 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | toe | 2,689 | 2,222 | 1.21 | 13,390 lb (59.6 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | toe to apron groove weld, mean over the joint | 3,474 | 3,151 | 1.10 | 6,040 lb (26.9 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | toe to apron groove weld, mean over the joint | 3,467 | 3,151 | 1.10 | 6,060 lb (27.0 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.15 in (3.8 mm) | 315,007 | toe to apron groove weld, the hardest inch of the joint | 4,540 | 3,151 | 1.44 | 4,630 lb (20.6 kN) |
| TJ4 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 171,477 | toe to apron groove weld, the hardest inch of the joint | 4,539 | 3,151 | 1.44 | 4,630 lb (20.6 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | apron | 4,730 | 3,111 | 1.52 | 7,610 lb (33.9 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | apron | 4,729 | 3,111 | 1.52 | 7,610 lb (33.9 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | arms | 4,118 | 2,031 | 2.03 | 8,740 lb (38.9 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | arms | 4,172 | 2,031 | 2.05 | 8,630 lb (38.4 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | arms to sleeve weld, from the arms' moment at their root | 2,557 | 2,155 | 1.19 | 8,210 lb (36.5 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | arms to sleeve weld, from the arms' moment at their root | 2,597 | 2,155 | 1.21 | 8,090 lb (36.0 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | toe | 2,831 | 2,222 | 1.27 | 12,720 lb (56.6 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | toe | 2,831 | 2,222 | 1.27 | 12,720 lb (56.6 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | toe to apron groove weld, mean over the joint | 4,764 | 3,151 | 1.51 | 4,410 lb (19.6 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | toe to apron groove weld, mean over the joint | 4,715 | 3,151 | 1.50 | 4,450 lb (19.8 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 314,841 | toe to apron groove weld, the hardest inch of the joint | 5,107 | 3,151 | 1.62 | 4,110 lb (18.3 kN) |
| TJ4 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 171,685 | toe to apron groove weld, the hardest inch of the joint | 5,067 | 3,151 | 1.61 | 4,140 lb (18.4 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 319,884 | base plate | 4,789 | 4,479 | 1.07 | 7,520 lb (33.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 174,520 | base plate | 4,261 | 4,479 | 0.95 | 8,450 lb (37.6 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 85,837 | base plate | 4,675 | 4,479 | 1.04 | 7,700 lb (34.3 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 56,603 | base plate | 4,366 | 4,479 | 0.97 | 8,240 lb (36.7 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 319,884 | mast | 5,772 | 4,044 | 1.43 | 6,060 lb (27.0 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 174,520 | mast | 5,949 | 4,044 | 1.47 | 5,880 lb (26.2 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 85,837 | mast | 6,097 | 4,044 | 1.51 | 5,740 lb (25.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 56,603 | mast | 5,717 | 4,044 | 1.41 | 6,120 lb (27.2 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 319,884 | mast weld, on the throat | 3,316 | 3,541 | 0.94 | 6,330 lb (28.2 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 174,520 | mast weld, on the throat | 3,184 | 3,541 | 0.90 | 6,600 lb (29.4 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 85,837 | mast weld, on the throat | 3,112 | 3,541 | 0.88 | 6,750 lb (30.0 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 56,603 | mast weld, on the throat | 3,278 | 3,541 | 0.93 | 6,410 lb (28.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 319,884 | pad under the plate | 87 | 43 | 2.02 | 4,360 lb (19.4 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 174,520 | pad under the plate | 96 | 43 | 2.23 | 3,930 lb (17.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 85,837 | pad under the plate | 115 | 43 | 2.67 | 3,300 lb (14.7 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 56,603 | pad under the plate | 181 | 43 | 4.21 | 2,090 lb (9.3 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 319,884 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 43 | 1.07 | 8,190 lb (36.4 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 174,520 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 43 | 1.04 | 8,420 lb (37.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 85,837 | pad under the plate, mean over 1 in (25.4 mm) square | 43 | 43 | 0.99 | 8,890 lb (39.5 kN) |
| TJ4 doubler 0.5 edge weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 56,603 | pad under the plate, mean over 1 in (25.4 mm) square | 57 | 43 | 1.33 | 6,630 lb (29.5 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 318,929 | base plate | 4,424 | 4,479 | 0.99 | 8,140 lb (36.2 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 173,347 | base plate | 4,119 | 4,479 | 0.92 | 8,740 lb (38.9 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 84,962 | base plate | 4,394 | 4,479 | 0.98 | 8,190 lb (36.4 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 55,843 | base plate | 4,107 | 4,479 | 0.92 | 8,770 lb (39.0 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 318,929 | mast | 5,957 | 4,044 | 1.47 | 5,880 lb (26.2 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 173,347 | mast | 6,110 | 4,044 | 1.51 | 5,730 lb (25.5 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 84,962 | mast | 6,249 | 4,044 | 1.55 | 5,600 lb (24.9 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 55,843 | mast | 5,907 | 4,044 | 1.46 | 5,930 lb (26.4 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 318,929 | mast weld, on the throat | 3,616 | 3,541 | 1.02 | 5,810 lb (25.8 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 173,347 | mast weld, on the throat | 3,338 | 3,541 | 0.94 | 6,290 lb (28.0 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 84,962 | mast weld, on the throat | 3,401 | 3,541 | 0.96 | 6,170 lb (27.4 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 55,843 | mast weld, on the throat | 3,420 | 3,541 | 0.97 | 6,140 lb (27.3 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 318,929 | pad under the plate | 87 | 43 | 2.02 | 4,360 lb (19.4 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 173,347 | pad under the plate | 88 | 43 | 2.05 | 4,320 lb (19.2 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 84,962 | pad under the plate | 87 | 43 | 2.02 | 4,350 lb (19.3 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 55,843 | pad under the plate | 161 | 43 | 3.74 | 2,360 lb (10.5 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 318,929 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 43 | 1.08 | 8,150 lb (36.3 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 173,347 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 43 | 1.04 | 8,490 lb (37.8 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 84,962 | pad under the plate, mean over 1 in (25.4 mm) square | 44 | 43 | 1.01 | 8,700 lb (38.7 kN) |
| TJ4 doubler 0.5 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 55,843 | pad under the plate, mean over 1 in (25.4 mm) square | 50 | 43 | 1.17 | 7,550 lb (33.6 kN) |
| TJ4 doubler 0.75 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 58,757 | base plate | 3,989 | 4,479 | 0.89 | 9,020 lb (40.1 kN) |
| TJ4 doubler 0.75 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 58,757 | mast | 5,520 | 4,044 | 1.36 | 6,340 lb (28.2 kN) |
| TJ4 doubler 0.75 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 58,757 | mast weld, on the throat | 3,073 | 3,541 | 0.87 | 6,830 lb (30.4 kN) |
| TJ4 doubler 0.75 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 58,757 | pad under the plate | 149 | 43 | 3.47 | 2,540 lb (11.3 kN) |
| TJ4 doubler 0.75 weld fillet pad contact | mast and base | 0.4 in (10.2 mm) | 58,757 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 43 | 1.14 | 7,740 lb (34.4 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | apron | 2,484 | 2,333 | 1.06 | 14,490 lb (64.5 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | apron | 2,484 | 2,333 | 1.06 | 14,490 lb (64.5 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | apron | 2,484 | 2,333 | 1.06 | 14,490 lb (64.5 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | arms | 3,621 | 2,031 | 1.78 | 9,940 lb (44.2 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | arms | 3,634 | 2,031 | 1.79 | 9,910 lb (44.1 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | arms | 5,279 | 2,031 | 2.60 | 6,820 lb (30.3 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | arms to sleeve weld, from the arms' moment at their root | 2,176 | 2,155 | 1.01 | 9,650 lb (42.9 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | arms to sleeve weld, from the arms' moment at their root | 2,217 | 2,155 | 1.03 | 9,470 lb (42.1 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | arms to sleeve weld, from the arms' moment at their root | 2,296 | 2,155 | 1.07 | 9,150 lb (40.7 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | toe | 1,270 | 1,667 | 0.76 | 28,360 lb (126.2 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | toe | 1,270 | 1,667 | 0.76 | 28,340 lb (126.1 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | toe | 1,251 | 1,667 | 0.75 | 28,770 lb (128.0 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | toe to apron groove weld, mean over the joint | 2,529 | 2,364 | 1.07 | 8,300 lb (36.9 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | toe to apron groove weld, mean over the joint | 2,533 | 2,364 | 1.07 | 8,290 lb (36.9 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | toe to apron groove weld, mean over the joint | 2,563 | 2,364 | 1.08 | 8,190 lb (36.4 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 380,946 | toe to apron groove weld, the hardest inch of the joint | 2,709 | 2,364 | 1.15 | 7,750 lb (34.5 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 203,342 | toe to apron groove weld, the hardest inch of the joint | 2,718 | 2,364 | 1.15 | 7,730 lb (34.4 kN) |
| TJ4 front 0.75x8 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 97,228 | toe to apron groove weld, the hardest inch of the joint | 2,750 | 2,364 | 1.16 | 7,640 lb (34.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | apron | 2,083 | 1,917 | 1.09 | 17,280 lb (76.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | apron | 2,085 | 1,917 | 1.09 | 17,270 lb (76.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | apron | 2,085 | 1,917 | 1.09 | 17,270 lb (76.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | arms | 3,752 | 2,156 | 1.74 | 9,590 lb (42.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | arms | 3,804 | 2,156 | 1.76 | 9,460 lb (42.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | arms | 5,505 | 2,156 | 2.55 | 6,540 lb (29.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | arms to sleeve weld, from the arms' moment at their root | 2,303 | 2,287 | 1.01 | 9,120 lb (40.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | arms to sleeve weld, from the arms' moment at their root | 2,348 | 2,287 | 1.03 | 8,940 lb (39.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | arms to sleeve weld, from the arms' moment at their root | 2,438 | 2,287 | 1.07 | 8,610 lb (38.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | toe | 975 | 1,250 | 0.78 | 36,920 lb (164.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | toe | 967 | 1,250 | 0.77 | 37,210 lb (165.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | toe | 929 | 1,250 | 0.74 | 38,740 lb (172.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | toe to apron groove weld, mean over the joint | 2,070 | 1,946 | 1.06 | 10,140 lb (45.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | toe to apron groove weld, mean over the joint | 2,073 | 1,946 | 1.07 | 10,130 lb (45.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | toe to apron groove weld, mean over the joint | 2,091 | 1,946 | 1.07 | 10,050 lb (44.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 362,796 | toe to apron groove weld, the hardest inch of the joint | 2,208 | 1,946 | 1.13 | 9,510 lb (42.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 194,882 | toe to apron groove weld, the hardest inch of the joint | 2,209 | 1,946 | 1.14 | 9,510 lb (42.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 88,304 | toe to apron groove weld, the hardest inch of the joint | 2,234 | 1,946 | 1.15 | 9,400 lb (41.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | apron | 4,968 | 1,917 | 2.59 | 7,250 lb (32.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | apron | 7,102 | 1,917 | 3.70 | 5,070 lb (22.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | apron | 6,410 | 1,917 | 3.34 | 5,620 lb (25.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | apron above the stop, side push | 2,076 | no hand check | none | 17,340 lb (77.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | apron above the stop, side push | 2,075 | no hand check | none | 17,350 lb (77.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | apron above the stop, side push | 2,076 | no hand check | none | 17,350 lb (77.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | apron, moving 1 in (25.4 mm) mean | 1,569 | no hand check | none | 22,950 lb (102.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | apron, moving 1 in (25.4 mm) mean | 1,584 | no hand check | none | 22,730 lb (101.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | apron, moving 1 in (25.4 mm) mean | 1,653 | no hand check | none | 21,780 lb (96.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | arms | 4,979 | 2,156 | 2.31 | 7,230 lb (32.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | arms | 4,838 | 2,156 | 2.24 | 7,440 lb (33.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | arms | 4,546 | 2,156 | 2.11 | 7,920 lb (35.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | arms to sleeve weld, from the arms' moment at their root | 2,295 | 2,287 | 1.00 | 9,150 lb (40.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | arms to sleeve weld, from the arms' moment at their root | 2,293 | 2,287 | 1.00 | 9,160 lb (40.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | arms to sleeve weld, from the arms' moment at their root | 2,340 | 2,287 | 1.02 | 8,970 lb (39.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | arms, moving 1 in (25.4 mm) mean | 2,535 | no hand check | none | 14,200 lb (63.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | arms, moving 1 in (25.4 mm) mean | 2,558 | no hand check | none | 14,070 lb (62.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | arms, moving 1 in (25.4 mm) mean | 2,597 | no hand check | none | 13,860 lb (61.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | sleeve between its end bands, side push | 2,079 | no hand check | none | 16,830 lb (74.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | sleeve between its end bands, side push | 2,173 | no hand check | none | 16,110 lb (71.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | sleeve between its end bands, side push | 2,309 | no hand check | none | 15,160 lb (67.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | toe | 1,053 | 1,250 | 0.84 | 34,180 lb (152.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | toe | 1,046 | 1,250 | 0.84 | 34,410 lb (153.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | toe | 1,039 | 1,250 | 0.83 | 34,660 lb (154.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | toe to apron groove weld, mean over the joint | 2,244 | 1,946 | 1.15 | 9,360 lb (41.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | toe to apron groove weld, mean over the joint | 2,234 | 1,946 | 1.15 | 9,400 lb (41.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | toe to apron groove weld, mean over the joint | 2,144 | 1,946 | 1.10 | 9,800 lb (43.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | toe to apron groove weld, the hardest inch of the joint | 2,466 | 1,946 | 1.27 | 8,520 lb (37.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | toe to apron groove weld, the hardest inch of the joint | 2,448 | 1,946 | 1.26 | 8,580 lb (38.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | toe to apron groove weld, the hardest inch of the joint | 2,348 | 1,946 | 1.21 | 8,940 lb (39.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.12 in (3 mm) | 669,160 | toe, moving 1 in (25.4 mm) mean | 975 | no hand check | none | 36,910 lb (164.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.15 in (3.8 mm) | 363,224 | toe, moving 1 in (25.4 mm) mean | 967 | no hand check | none | 37,210 lb (165.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 194,861 | toe, moving 1 in (25.4 mm) mean | 959 | no hand check | none | 37,550 lb (167.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | apron | 1,981 | 1,917 | 1.03 | 18,170 lb (80.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | apron | 1,978 | 1,917 | 1.03 | 18,200 lb (81.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | apron | 1,980 | 1,917 | 1.03 | 18,180 lb (80.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | arms | 2,376 | 2,156 | 1.10 | 15,150 lb (67.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | arms | 2,199 | 2,156 | 1.02 | 16,370 lb (72.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | arms | 2,937 | 2,156 | 1.36 | 12,260 lb (54.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | arms to sleeve weld, from the arms' moment at their root | 1,552 | 2,287 | 0.68 | 13,530 lb (60.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | arms to sleeve weld, from the arms' moment at their root | 1,568 | 2,287 | 0.69 | 13,400 lb (59.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | arms to sleeve weld, from the arms' moment at their root | 1,585 | 2,287 | 0.69 | 13,250 lb (58.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | mast wall, inside | 7,469 | no hand check | none | 4,690 lb (20.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | mast wall, inside | 6,853 | no hand check | none | 5,110 lb (22.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | mast wall, inside | 6,287 | no hand check | none | 5,570 lb (24.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | sleeve collars, outside | 5,177 | no hand check | none | 6,760 lb (30.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | sleeve collars, outside | 5,175 | no hand check | none | 6,760 lb (30.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | sleeve collars, outside | 5,140 | no hand check | none | 6,810 lb (30.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | sleeve wall, outside | 3,305 | no hand check | none | 10,590 lb (47.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | sleeve wall, outside | 3,138 | no hand check | none | 11,150 lb (49.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | sleeve wall, outside | 2,791 | no hand check | none | 12,540 lb (55.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 397,478 | toe | 1,029 | 1,250 | 0.82 | 34,970 lb (155.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 198,915 | toe | 1,014 | 1,250 | 0.81 | 35,500 lb (157.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 81,743 | toe | 978 | 1,250 | 0.78 | 36,820 lb (163.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | apron | 1,980 | 1,917 | 1.03 | 18,180 lb (80.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | apron, moving 1 in (25.4 mm) mean | 1,556 | no hand check | none | 23,140 lb (102.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | arms | 2,934 | 2,156 | 1.36 | 12,270 lb (54.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | arms to sleeve weld, from the arms' moment at their root | 1,526 | 2,287 | 0.67 | 13,760 lb (61.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | arms, moving 1 in (25.4 mm) mean | 1,520 | no hand check | none | 23,690 lb (105.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | mast wall, inside | 6,729 | no hand check | none | 5,200 lb (23.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | mast wall, inside, moving 1/2 in (12.7 mm) mean | 4,529 | no hand check | none | 7,730 lb (34.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | sleeve collars, outside | 5,108 | no hand check | none | 6,850 lb (30.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 4,681 | no hand check | none | 7,480 lb (33.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | sleeve wall, outside | 3,043 | no hand check | none | 11,500 lb (51.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 1,913 | no hand check | none | 18,300 lb (81.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | toe | 978 | 1,250 | 0.78 | 36,800 lb (163.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 302,978 | toe, moving 1 in (25.4 mm) mean | 848 | no hand check | none | 42,440 lb (188.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | apron | 1,980 | 1,917 | 1.03 | 18,180 lb (80.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | arms | 2,969 | 2,156 | 1.38 | 12,130 lb (54.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | arms to sleeve weld, from the arms' moment at their root | 1,553 | 2,287 | 0.68 | 13,520 lb (60.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | mast wall, inside | 6,429 | no hand check | none | 5,440 lb (24.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | sleeve collars, outside | 5,146 | no hand check | none | 6,800 lb (30.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | sleeve wall, outside | 3,377 | no hand check | none | 10,360 lb (46.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 175,717 | toe | 978 | 1,250 | 0.78 | 36,820 lb (163.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | apron | 2,807 | 1,917 | 1.46 | 12,830 lb (57.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | apron, moving 1 in (25.4 mm) mean | 2,194 | no hand check | none | 16,410 lb (73.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | arms | 3,554 | 2,156 | 1.65 | 10,130 lb (45.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | arms to sleeve weld, from the arms' moment at their root | 1,902 | 2,287 | 0.83 | 11,040 lb (49.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | arms, moving 1 in (25.4 mm) mean | 1,892 | no hand check | none | 19,030 lb (84.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | mast wall, inside | 7,765 | no hand check | none | 4,510 lb (20.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | mast wall, inside, moving 1/2 in (12.7 mm) mean | 5,644 | no hand check | none | 6,200 lb (27.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | sleeve collars, outside | 6,225 | no hand check | none | 5,620 lb (25.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 5,659 | no hand check | none | 6,190 lb (27.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | sleeve wall, outside | 4,030 | no hand check | none | 8,680 lb (38.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 2,674 | no hand check | none | 13,090 lb (58.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | toe | 1,748 | 1,250 | 1.40 | 20,600 lb (91.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | carriage | 0.3 in (7.6 mm) | 174,352 | toe, moving 1 in (25.4 mm) mean | 1,624 | no hand check | none | 22,170 lb (98.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | apron | 2,542 | 1,917 | 1.33 | 14,160 lb (63.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | apron | 2,531 | 1,917 | 1.32 | 14,230 lb (63.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | apron, moving 1 in (25.4 mm) mean | 1,947 | no hand check | none | 18,490 lb (82.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | apron, moving 1 in (25.4 mm) mean | 2,031 | no hand check | none | 17,730 lb (78.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | arms | 3,274 | 2,156 | 1.52 | 10,990 lb (48.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | arms | 4,157 | 2,156 | 1.93 | 8,660 lb (38.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | arms to sleeve weld, from the arms' moment at their root | 1,572 | 2,287 | 0.69 | 13,360 lb (59.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | arms to sleeve weld, from the arms' moment at their root | 1,586 | 2,287 | 0.69 | 13,240 lb (58.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | arms, moving 1 in (25.4 mm) mean | 2,345 | no hand check | none | 15,350 lb (68.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | arms, moving 1 in (25.4 mm) mean | 2,434 | no hand check | none | 14,790 lb (65.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | mast wall, inside | 6,853 | no hand check | none | 5,110 lb (22.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | mast wall, inside | 6,384 | no hand check | none | 5,480 lb (24.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | mast wall, inside, moving 1/2 in (12.7 mm) mean | 4,755 | no hand check | none | 7,360 lb (32.7 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | mast wall, inside, moving 1/2 in (12.7 mm) mean | 4,958 | no hand check | none | 7,060 lb (31.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | sleeve collars, outside | 5,165 | no hand check | none | 6,780 lb (30.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | sleeve collars, outside | 5,110 | no hand check | none | 6,850 lb (30.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 4,693 | no hand check | none | 7,460 lb (33.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 4,689 | no hand check | none | 7,460 lb (33.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | sleeve wall, outside | 3,155 | no hand check | none | 11,090 lb (49.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | sleeve wall, outside | 2,973 | no hand check | none | 11,770 lb (52.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 2,111 | no hand check | none | 16,580 lb (73.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 2,355 | no hand check | none | 14,870 lb (66.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | toe | 1,517 | 1,250 | 1.21 | 23,730 lb (105.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | toe | 1,477 | 1,250 | 1.18 | 24,380 lb (108.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.2 in (5.1 mm) | 196,519 | toe, moving 1 in (25.4 mm) mean | 1,352 | no hand check | none | 26,640 lb (118.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | carriage | 0.3 in (7.6 mm) | 80,394 | toe, moving 1 in (25.4 mm) mean | 1,358 | no hand check | none | 26,510 lb (117.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | apron | 2,808 | 1,917 | 1.46 | 12,820 lb (57.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | apron | 2,809 | 1,917 | 1.47 | 12,820 lb (57.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | arms | 2,664 | 2,156 | 1.24 | 13,520 lb (60.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | arms | 3,516 | 2,156 | 1.63 | 10,240 lb (45.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | arms to sleeve weld, from the arms' moment at their root | 1,913 | 2,287 | 0.84 | 10,980 lb (48.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | arms to sleeve weld, from the arms' moment at their root | 1,935 | 2,287 | 0.85 | 10,850 lb (48.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | mast wall, inside | 8,146 | no hand check | none | 4,300 lb (19.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | mast wall, inside | 7,543 | no hand check | none | 4,640 lb (20.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | sleeve collars, outside | 6,241 | no hand check | none | 5,610 lb (25.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | sleeve collars, outside | 6,167 | no hand check | none | 5,680 lb (25.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | sleeve wall, outside | 3,747 | no hand check | none | 9,340 lb (41.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | sleeve wall, outside | 3,459 | no hand check | none | 10,120 lb (45.0 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.2 in (5.1 mm) | 196,831 | toe | 1,808 | 1,250 | 1.45 | 19,910 lb (88.6 kN) |
| TJ4 front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 80,416 | toe | 1,750 | 1,250 | 1.40 | 20,570 lb (91.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | apron | 2,628 | 1,917 | 1.37 | 13,700 lb (60.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | arms | 4,540 | 2,156 | 2.11 | 7,930 lb (35.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | arms to sleeve weld, from the arms' moment at their root | 2,344 | 2,287 | 1.02 | 8,960 lb (39.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | toe | 1,496 | 1,250 | 1.20 | 24,070 lb (107.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | toe to apron groove weld, mean over the joint | 2,126 | 1,946 | 1.09 | 9,880 lb (43.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe edge groove pjp | carriage | 0.2 in (5.1 mm) | 192,539 | toe to apron groove weld, the hardest inch of the joint | 2,790 | 1,946 | 1.43 | 7,530 lb (33.5 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | apron | 2,811 | 1,917 | 1.47 | 12,800 lb (56.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | apron | 2,813 | 1,917 | 1.47 | 12,800 lb (56.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | arms | 4,278 | 2,156 | 1.98 | 8,410 lb (37.4 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | arms | 4,339 | 2,156 | 2.01 | 8,300 lb (36.9 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | arms to sleeve weld, from the arms' moment at their root | 2,682 | 2,287 | 1.17 | 7,830 lb (34.8 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | arms to sleeve weld, from the arms' moment at their root | 2,724 | 2,287 | 1.19 | 7,710 lb (34.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | toe | 1,631 | 1,250 | 1.30 | 22,080 lb (98.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | toe | 1,629 | 1,250 | 1.30 | 22,100 lb (98.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | toe to apron groove weld, mean over the joint | 2,805 | 1,946 | 1.44 | 7,490 lb (33.3 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | toe to apron groove weld, mean over the joint | 2,816 | 1,946 | 1.45 | 7,460 lb (33.2 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.15 in (3.8 mm) | 358,019 | toe to apron groove weld, the hardest inch of the joint | 3,004 | 1,946 | 1.54 | 6,990 lb (31.1 kN) |
| TJ4 front 1x6 collars 1.5x0.237 toe tip groove pjp | carriage | 0.2 in (5.1 mm) | 192,644 | toe to apron groove weld, the hardest inch of the joint | 3,015 | 1,946 | 1.55 | 6,960 lb (31.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | apron | 5,259 | 1,917 | 2.74 | 6,850 lb (30.5 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | apron | 3,991 | 1,917 | 2.08 | 9,020 lb (40.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | apron above the stop, side push | 2,076 | no hand check | none | 17,340 lb (77.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | apron above the stop, side push | 2,077 | no hand check | none | 17,340 lb (77.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | arms | 4,522 | 2,156 | 2.10 | 7,960 lb (35.4 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | arms | 7,193 | 2,156 | 3.34 | 5,000 lb (22.2 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | arms to sleeve weld, from the arms' moment at their root | 2,316 | 2,287 | 1.01 | 9,070 lb (40.3 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | arms to sleeve weld, from the arms' moment at their root | 2,394 | 2,287 | 1.05 | 8,770 lb (39.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | sleeve between its end bands, side push | 2,298 | no hand check | none | 15,230 lb (67.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | sleeve between its end bands, side push | 1,805 | no hand check | none | 19,390 lb (86.3 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | toe | 1,045 | 1,250 | 0.84 | 34,440 lb (153.2 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | toe | 1,009 | 1,250 | 0.81 | 35,680 lb (158.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | toe to apron groove weld, mean over the joint | 2,117 | 1,946 | 1.09 | 9,920 lb (44.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | toe to apron groove weld, mean over the joint | 2,218 | 1,946 | 1.14 | 9,470 lb (42.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.2 in (5.1 mm) | 203,306 | toe to apron groove weld, the hardest inch of the joint | 2,317 | 1,946 | 1.19 | 9,060 lb (40.3 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | carriage | 0.3 in (7.6 mm) | 92,286 | toe to apron groove weld, the hardest inch of the joint | 2,415 | 1,946 | 1.24 | 8,700 lb (38.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | apron | 1,978 | 1,917 | 1.03 | 18,200 lb (81.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | apron | 1,979 | 1,917 | 1.03 | 18,200 lb (81.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | arms | 2,508 | 2,156 | 1.16 | 14,350 lb (63.8 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | arms | 3,354 | 2,156 | 1.56 | 10,730 lb (47.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | arms to sleeve weld, from the arms' moment at their root | 1,741 | 2,287 | 0.76 | 12,060 lb (53.6 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | arms to sleeve weld, from the arms' moment at their root | 1,773 | 2,287 | 0.78 | 11,840 lb (52.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | mast wall, inside | 6,596 | no hand check | none | 5,310 lb (23.6 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | mast wall, inside | 5,329 | no hand check | none | 6,570 lb (29.2 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | sleeve collars, outside | 4,715 | no hand check | none | 7,420 lb (33.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | sleeve collars, outside | 4,636 | no hand check | none | 7,550 lb (33.6 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | sleeve wall, outside | 2,828 | no hand check | none | 12,380 lb (55.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | sleeve wall, outside | 2,692 | no hand check | none | 13,000 lb (57.8 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 213,203 | toe | 1,014 | 1,250 | 0.81 | 35,490 lb (157.9 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,524 | toe | 978 | 1,250 | 0.78 | 36,820 lb (163.8 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | apron | 1,979 | 1,917 | 1.03 | 18,190 lb (80.9 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | arms | 3,410 | 2,156 | 1.58 | 10,560 lb (47.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | arms to sleeve weld, from the arms' moment at their root | 1,738 | 2,287 | 0.76 | 12,080 lb (53.7 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | mast wall, inside | 6,049 | no hand check | none | 5,790 lb (25.8 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | sleeve collars, outside | 4,665 | no hand check | none | 7,500 lb (33.4 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | sleeve wall, outside | 2,963 | no hand check | none | 11,810 lb (52.5 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | carriage | 0.3 in (7.6 mm) | 197,178 | toe | 975 | 1,250 | 0.78 | 36,900 lb (164.1 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | apron | 2,808 | 1,917 | 1.46 | 12,820 lb (57.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | arms | 3,965 | 2,156 | 1.84 | 9,080 lb (40.4 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | arms to sleeve weld, from the arms' moment at their root | 2,145 | 2,287 | 0.94 | 9,790 lb (43.5 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | mast wall, inside | 6,339 | no hand check | none | 5,520 lb (24.6 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | sleeve collars, outside | 5,554 | no hand check | none | 6,300 lb (28.0 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | sleeve wall, outside | 3,164 | no hand check | none | 11,060 lb (49.2 kN) |
| TJ4 front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | carriage | 0.3 in (7.6 mm) | 86,195 | toe | 1,750 | 1,250 | 1.40 | 20,570 lb (91.5 kN) |
| TJ4 pad contact | mast and base | 0.15 in (3.8 mm) | 247,441 | base plate | 3,997 | 4,479 | 0.89 | 9,010 lb (40.1 kN) |
| TJ4 pad contact | mast and base | 0.2 in (5.1 mm) | 122,374 | base plate | 3,831 | 4,479 | 0.86 | 9,400 lb (41.8 kN) |
| TJ4 pad contact | mast and base | 0.3 in (7.6 mm) | 48,679 | base plate | 3,884 | 4,479 | 0.87 | 9,270 lb (41.2 kN) |
| TJ4 pad contact | mast and base | 0.15 in (3.8 mm) | 247,441 | mast | 5,384 | 4,044 | 1.33 | 6,500 lb (28.9 kN) |
| TJ4 pad contact | mast and base | 0.2 in (5.1 mm) | 122,374 | mast | 5,382 | 4,044 | 1.33 | 6,500 lb (28.9 kN) |
| TJ4 pad contact | mast and base | 0.3 in (7.6 mm) | 48,679 | mast | 5,398 | 4,044 | 1.33 | 6,480 lb (28.8 kN) |
| TJ4 pad contact | mast and base | 0.15 in (3.8 mm) | 247,441 | pad under the plate | 104 | 43 | 2.42 | 3,650 lb (16.2 kN) |
| TJ4 pad contact | mast and base | 0.2 in (5.1 mm) | 122,374 | pad under the plate | 111 | 43 | 2.58 | 3,410 lb (15.2 kN) |
| TJ4 pad contact | mast and base | 0.3 in (7.6 mm) | 48,679 | pad under the plate | 105 | 43 | 2.44 | 3,610 lb (16.1 kN) |
| TJ4 pad contact | mast and base | 0.15 in (3.8 mm) | 247,441 | pad under the plate, mean over 1 in (25.4 mm) square | 48 | 43 | 1.12 | 7,890 lb (35.1 kN) |
| TJ4 pad contact | mast and base | 0.2 in (5.1 mm) | 122,374 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 43 | 1.14 | 7,690 lb (34.2 kN) |
| TJ4 pad contact | mast and base | 0.3 in (7.6 mm) | 48,679 | pad under the plate, mean over 1 in (25.4 mm) square | 46 | 43 | 1.06 | 8,280 lb (36.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | apron | 3,425 | 3,111 | 1.10 | 10,510 lb (46.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | apron | 3,425 | 3,111 | 1.10 | 10,510 lb (46.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | apron | 3,424 | 3,111 | 1.10 | 10,510 lb (46.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | arms | 3,546 | 2,031 | 1.75 | 10,150 lb (45.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | arms | 3,580 | 2,031 | 1.76 | 10,060 lb (44.7 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | arms | 5,233 | 2,031 | 2.58 | 6,880 lb (30.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | arms to sleeve weld, from the arms' moment at their root | 2,158 | 2,155 | 1.00 | 9,730 lb (43.3 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | arms to sleeve weld, from the arms' moment at their root | 2,200 | 2,155 | 1.02 | 9,550 lb (42.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | arms to sleeve weld, from the arms' moment at their root | 2,286 | 2,155 | 1.06 | 9,190 lb (40.9 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | toe | 1,678 | 2,222 | 0.76 | 21,460 lb (95.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | toe | 1,672 | 2,222 | 0.75 | 21,540 lb (95.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | toe | 1,637 | 2,222 | 0.74 | 22,000 lb (97.9 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | toe to apron groove weld, mean over the joint | 3,412 | 3,151 | 1.08 | 6,160 lb (27.4 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | toe to apron groove weld, mean over the joint | 3,377 | 3,151 | 1.07 | 6,220 lb (27.7 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | toe to apron groove weld, mean over the joint | 3,454 | 3,151 | 1.10 | 6,080 lb (27.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.15 in (3.8 mm) | 332,972 | toe to apron groove weld, the hardest inch of the joint | 3,647 | 3,151 | 1.16 | 5,760 lb (25.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.2 in (5.1 mm) | 182,411 | toe to apron groove weld, the hardest inch of the joint | 3,613 | 3,151 | 1.15 | 5,810 lb (25.8 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | carriage | 0.3 in (7.6 mm) | 84,599 | toe to apron groove weld, the hardest inch of the joint | 3,698 | 3,151 | 1.17 | 5,680 lb (25.3 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | apron | 3,239 | 3,111 | 1.04 | 11,110 lb (49.4 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | apron | 3,239 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | apron | 3,229 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | arms | 2,483 | 2,031 | 1.22 | 14,500 lb (64.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | arms | 2,374 | 2,031 | 1.17 | 15,160 lb (67.4 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | arms | 3,205 | 2,031 | 1.58 | 11,230 lb (50.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | arms to sleeve weld, from the arms' moment at their root | 1,606 | 2,155 | 0.75 | 13,080 lb (58.2 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | arms to sleeve weld, from the arms' moment at their root | 1,633 | 2,155 | 0.76 | 12,860 lb (57.2 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | arms to sleeve weld, from the arms' moment at their root | 1,663 | 2,155 | 0.77 | 12,620 lb (56.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | mast wall, inside | 5,728 | no hand check | none | 6,110 lb (27.2 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | mast wall, inside | 6,237 | no hand check | none | 5,610 lb (25.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | mast wall, inside | 5,021 | no hand check | none | 6,970 lb (31.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | sleeve collars, outside | 4,392 | no hand check | none | 7,970 lb (35.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | sleeve collars, outside | 4,436 | no hand check | none | 7,890 lb (35.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | sleeve collars, outside | 4,357 | no hand check | none | 8,030 lb (35.7 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | sleeve wall, outside | 2,794 | no hand check | none | 12,530 lb (55.7 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | sleeve wall, outside | 2,680 | no hand check | none | 13,060 lb (58.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | sleeve wall, outside | 2,549 | no hand check | none | 13,730 lb (61.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 380,435 | toe | 1,819 | 2,222 | 0.82 | 19,790 lb (88.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 196,923 | toe | 1,770 | 2,222 | 0.80 | 20,340 lb (90.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 80,829 | toe | 1,736 | 2,222 | 0.78 | 20,740 lb (92.3 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | apron | 3,229 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | arms | 3,233 | 2,031 | 1.59 | 11,140 lb (49.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | arms to sleeve weld, from the arms' moment at their root | 1,595 | 2,155 | 0.74 | 13,170 lb (58.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | mast wall, inside | 5,972 | no hand check | none | 5,860 lb (26.1 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | sleeve collars, outside | 4,382 | no hand check | none | 7,990 lb (35.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | sleeve wall, outside | 2,837 | no hand check | none | 12,340 lb (54.9 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | carriage | 0.3 in (7.6 mm) | 486,174 | toe | 1,754 | 2,222 | 0.79 | 20,520 lb (91.3 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | apron | 3,230 | 3,111 | 1.04 | 11,140 lb (49.6 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | arms | 3,252 | 2,031 | 1.60 | 11,070 lb (49.2 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | arms to sleeve weld, from the arms' moment at their root | 1,609 | 2,155 | 0.75 | 13,050 lb (58.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | mast wall, inside | 6,154 | no hand check | none | 5,690 lb (25.3 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | sleeve collars, outside | 4,327 | no hand check | none | 8,090 lb (36.0 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | sleeve wall, outside | 2,708 | no hand check | none | 12,930 lb (57.5 kN) |
| TJ4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | carriage | 0.3 in (7.6 mm) | 320,593 | toe | 1,735 | 2,222 | 0.78 | 20,750 lb (92.3 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | apron | 3,239 | 3,111 | 1.04 | 11,110 lb (49.4 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | apron | 3,238 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | apron | 3,232 | 3,111 | 1.04 | 11,140 lb (49.6 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | arms | 2,665 | 2,031 | 1.31 | 13,510 lb (60.1 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | arms | 2,585 | 2,031 | 1.27 | 13,930 lb (62.0 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | arms | 3,558 | 2,031 | 1.75 | 10,120 lb (45.0 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | arms to sleeve weld, from the arms' moment at their root | 1,702 | 2,155 | 0.79 | 12,340 lb (54.9 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | arms to sleeve weld, from the arms' moment at their root | 1,732 | 2,155 | 0.80 | 12,120 lb (53.9 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | arms to sleeve weld, from the arms' moment at their root | 1,772 | 2,155 | 0.82 | 11,850 lb (52.7 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | mast wall, inside | 5,783 | no hand check | none | 6,050 lb (26.9 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | mast wall, inside | 5,230 | no hand check | none | 6,690 lb (29.8 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | mast wall, inside | 4,958 | no hand check | none | 7,060 lb (31.4 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | sleeve collars, outside | 3,948 | no hand check | none | 8,870 lb (39.5 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | sleeve collars, outside | 3,979 | no hand check | none | 8,800 lb (39.1 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | sleeve collars, outside | 3,937 | no hand check | none | 8,890 lb (39.5 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | sleeve wall, outside | 2,582 | no hand check | none | 13,550 lb (60.3 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | sleeve wall, outside | 2,322 | no hand check | none | 15,070 lb (67.0 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | sleeve wall, outside | 2,239 | no hand check | none | 15,630 lb (69.5 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.15 in (3.8 mm) | 403,956 | toe | 1,803 | 2,222 | 0.81 | 19,960 lb (88.8 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.2 in (5.1 mm) | 210,101 | toe | 1,766 | 2,222 | 0.79 | 20,380 lb (90.7 kN) |
| TJ4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | carriage | 0.3 in (7.6 mm) | 87,051 | toe | 1,735 | 2,222 | 0.78 | 20,750 lb (92.3 kN) |
| TJ4 sleeve contact | carriage | 0.15 in (3.8 mm) | 339,190 | apron | 3,236 | 3,111 | 1.04 | 11,120 lb (49.5 kN) |
| TJ4 sleeve contact | carriage | 0.2 in (5.1 mm) | 169,057 | apron | 3,244 | 3,111 | 1.04 | 11,100 lb (49.4 kN) |
| TJ4 sleeve contact | carriage | 0.3 in (7.6 mm) | 69,715 | apron | 3,228 | 3,111 | 1.04 | 11,150 lb (49.6 kN) |
| TJ4 sleeve contact | carriage | 0.15 in (3.8 mm) | 339,190 | arms | 1,902 | 2,031 | 0.94 | 18,930 lb (84.2 kN) |
| TJ4 sleeve contact | carriage | 0.2 in (5.1 mm) | 169,057 | arms | 1,566 | 2,031 | 0.77 | 22,980 lb (102.2 kN) |
| TJ4 sleeve contact | carriage | 0.3 in (7.6 mm) | 69,715 | arms | 2,752 | 2,031 | 1.35 | 13,080 lb (58.2 kN) |
| TJ4 sleeve contact | carriage | 0.15 in (3.8 mm) | 339,190 | mast wall, inside | 2,078 | no hand check | none | 16,840 lb (74.9 kN) |
| TJ4 sleeve contact | carriage | 0.2 in (5.1 mm) | 169,057 | mast wall, inside | 1,968 | no hand check | none | 17,780 lb (79.1 kN) |
| TJ4 sleeve contact | carriage | 0.3 in (7.6 mm) | 69,715 | mast wall, inside | 1,841 | no hand check | none | 19,010 lb (84.6 kN) |
| TJ4 sleeve contact | carriage | 0.15 in (3.8 mm) | 339,190 | sleeve wall, outside | 6,113 | no hand check | none | 5,730 lb (25.5 kN) |
| TJ4 sleeve contact | carriage | 0.2 in (5.1 mm) | 169,057 | sleeve wall, outside | 5,965 | no hand check | none | 5,870 lb (26.1 kN) |
| TJ4 sleeve contact | carriage | 0.3 in (7.6 mm) | 69,715 | sleeve wall, outside | 5,991 | no hand check | none | 5,840 lb (26.0 kN) |
| TJ4 sleeve contact | carriage | 0.15 in (3.8 mm) | 339,190 | toe | 1,813 | 2,222 | 0.82 | 19,850 lb (88.3 kN) |
| TJ4 sleeve contact | carriage | 0.2 in (5.1 mm) | 169,057 | toe | 1,777 | 2,222 | 0.80 | 20,260 lb (90.1 kN) |
| TJ4 sleeve contact | carriage | 0.3 in (7.6 mm) | 69,715 | toe | 1,743 | 2,222 | 0.78 | 20,660 lb (91.9 kN) |
| TJ4 toe edge | carriage | 0.12 in (3 mm) | 530,771 | apron | 4,151 | 3,111 | 1.33 | 8,670 lb (38.6 kN) |
| TJ4 toe edge | carriage | 0.15 in (3.8 mm) | 277,156 | apron | 4,152 | 3,111 | 1.33 | 8,670 lb (38.6 kN) |
| TJ4 toe edge | carriage | 0.2 in (5.1 mm) | 134,548 | apron | 4,135 | 3,111 | 1.33 | 8,710 lb (38.7 kN) |
| TJ4 toe edge | carriage | 0.3 in (7.6 mm) | 53,539 | apron | 4,127 | 3,111 | 1.33 | 8,720 lb (38.8 kN) |
| TJ4 toe edge | carriage | 0.12 in (3 mm) | 530,771 | arms | 5,005 | 2,031 | 2.46 | 7,190 lb (32.0 kN) |
| TJ4 toe edge | carriage | 0.15 in (3.8 mm) | 277,156 | arms | 4,680 | 2,031 | 2.30 | 7,690 lb (34.2 kN) |
| TJ4 toe edge | carriage | 0.2 in (5.1 mm) | 134,548 | arms | 4,618 | 2,031 | 2.27 | 7,800 lb (34.7 kN) |
| TJ4 toe edge | carriage | 0.3 in (7.6 mm) | 53,539 | arms | 5,981 | 2,031 | 2.94 | 6,020 lb (26.8 kN) |
| TJ4 toe edge | carriage | 0.12 in (3 mm) | 530,771 | toe | 2,770 | 2,222 | 1.25 | 13,000 lb (57.8 kN) |
| TJ4 toe edge | carriage | 0.15 in (3.8 mm) | 277,156 | toe | 2,720 | 2,222 | 1.22 | 13,240 lb (58.9 kN) |
| TJ4 toe edge | carriage | 0.2 in (5.1 mm) | 134,548 | toe | 2,627 | 2,222 | 1.18 | 13,700 lb (60.9 kN) |
| TJ4 toe edge | carriage | 0.3 in (7.6 mm) | 53,539 | toe | 2,598 | 2,222 | 1.17 | 13,850 lb (61.6 kN) |
| TJ4 toe tip | carriage | 0.12 in (3 mm) | 531,345 | apron | 4,730 | 3,111 | 1.52 | 7,610 lb (33.9 kN) |
| TJ4 toe tip | carriage | 0.15 in (3.8 mm) | 277,693 | apron | 4,725 | 3,111 | 1.52 | 7,620 lb (33.9 kN) |
| TJ4 toe tip | carriage | 0.2 in (5.1 mm) | 134,758 | apron | 4,733 | 3,111 | 1.52 | 7,610 lb (33.9 kN) |
| TJ4 toe tip | carriage | 0.3 in (7.6 mm) | 53,633 | apron | 4,719 | 3,111 | 1.52 | 7,630 lb (33.9 kN) |
| TJ4 toe tip | carriage | 0.12 in (3 mm) | 531,345 | arms | 4,541 | 2,031 | 2.24 | 7,930 lb (35.3 kN) |
| TJ4 toe tip | carriage | 0.15 in (3.8 mm) | 277,693 | arms | 4,062 | 2,031 | 2.00 | 8,860 lb (39.4 kN) |
| TJ4 toe tip | carriage | 0.2 in (5.1 mm) | 134,758 | arms | 4,159 | 2,031 | 2.05 | 8,660 lb (38.5 kN) |
| TJ4 toe tip | carriage | 0.3 in (7.6 mm) | 53,633 | arms | 5,868 | 2,031 | 2.89 | 6,130 lb (27.3 kN) |
| TJ4 toe tip | carriage | 0.12 in (3 mm) | 531,345 | toe | 3,251 | 2,222 | 1.46 | 11,070 lb (49.2 kN) |
| TJ4 toe tip | carriage | 0.15 in (3.8 mm) | 277,693 | toe | 3,241 | 2,222 | 1.46 | 11,110 lb (49.4 kN) |
| TJ4 toe tip | carriage | 0.2 in (5.1 mm) | 134,758 | toe | 3,188 | 2,222 | 1.43 | 11,290 lb (50.2 kN) |
| TJ4 toe tip | carriage | 0.3 in (7.6 mm) | 53,633 | toe | 3,166 | 2,222 | 1.42 | 11,370 lb (50.6 kN) |
| TJ4 weld fillet | mast and base | 0.15 in (3.8 mm) | 264,676 | base plate | 407 | 4,479 | 0.09 | 88,370 lb (393.1 kN) |
| TJ4 weld fillet | mast and base | 0.2 in (5.1 mm) | 148,003 | base plate | 379 | 4,479 | 0.08 | 95,070 lb (422.9 kN) |
| TJ4 weld fillet | mast and base | 0.3 in (7.6 mm) | 75,565 | base plate | 398 | 4,479 | 0.09 | 90,350 lb (401.9 kN) |
| TJ4 weld fillet | mast and base | 0.15 in (3.8 mm) | 264,676 | mast | 5,753 | 4,044 | 1.42 | 6,080 lb (27.0 kN) |
| TJ4 weld fillet | mast and base | 0.2 in (5.1 mm) | 148,003 | mast | 5,931 | 4,044 | 1.47 | 5,900 lb (26.2 kN) |
| TJ4 weld fillet | mast and base | 0.3 in (7.6 mm) | 75,565 | mast | 5,989 | 4,044 | 1.48 | 5,840 lb (26.0 kN) |
| TJ4 weld fillet | mast and base | 0.15 in (3.8 mm) | 264,676 | mast weld, on the throat | 3,365 | 3,541 | 0.95 | 6,240 lb (27.8 kN) |
| TJ4 weld fillet | mast and base | 0.2 in (5.1 mm) | 148,003 | mast weld, on the throat | 3,329 | 3,541 | 0.94 | 6,310 lb (28.1 kN) |
| TJ4 weld fillet | mast and base | 0.3 in (7.6 mm) | 75,565 | mast weld, on the throat | 3,265 | 3,541 | 0.92 | 6,430 lb (28.6 kN) |
| TJ4 weld fillet | mast and base | 0.15 in (3.8 mm) | 264,676 | pad under the plate | 96 | 43 | 2.23 | 3,930 lb (17.5 kN) |
| TJ4 weld fillet | mast and base | 0.2 in (5.1 mm) | 148,003 | pad under the plate | 89 | 43 | 2.07 | 4,250 lb (18.9 kN) |
| TJ4 weld fillet | mast and base | 0.3 in (7.6 mm) | 75,565 | pad under the plate | 65 | 43 | 1.51 | 5,780 lb (25.7 kN) |
| TJ4 weld fillet | mast and base | 0.15 in (3.8 mm) | 264,676 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 43 | 1.20 | 7,350 lb (32.7 kN) |
| TJ4 weld fillet | mast and base | 0.2 in (5.1 mm) | 148,003 | pad under the plate, mean over 1 in (25.4 mm) square | 51 | 43 | 1.18 | 7,480 lb (33.3 kN) |
| TJ4 weld fillet | mast and base | 0.3 in (7.6 mm) | 75,565 | pad under the plate, mean over 1 in (25.4 mm) square | 52 | 43 | 1.20 | 7,310 lb (32.5 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 264,676 | base plate | 3,975 | 4,479 | 0.89 | 9,060 lb (40.3 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 148,003 | base plate | 3,823 | 4,479 | 0.85 | 9,420 lb (41.9 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 75,565 | base plate | 3,902 | 4,479 | 0.87 | 9,230 lb (41.1 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 264,676 | mast | 8,346 | 4,044 | 2.06 | 4,190 lb (18.6 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 148,003 | mast | 8,627 | 4,044 | 2.13 | 4,060 lb (18.1 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 75,565 | mast | 8,730 | 4,044 | 2.16 | 4,010 lb (17.8 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 264,676 | mast weld, on the throat | 4,842 | 3,541 | 1.37 | 4,340 lb (19.3 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 148,003 | mast weld, on the throat | 4,755 | 3,541 | 1.34 | 4,420 lb (19.7 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 75,565 | mast weld, on the throat | 4,704 | 3,541 | 1.33 | 4,460 lb (19.8 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 264,676 | pad under the plate | 97 | 43 | 2.26 | 3,890 lb (17.3 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 148,003 | pad under the plate | 111 | 43 | 2.58 | 3,410 lb (15.2 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 75,565 | pad under the plate | 82 | 43 | 1.91 | 4,620 lb (20.6 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.15 in (3.8 mm) | 264,676 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 43 | 1.13 | 7,770 lb (34.6 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.2 in (5.1 mm) | 148,003 | pad under the plate, mean over 1 in (25.4 mm) square | 49 | 43 | 1.14 | 7,700 lb (34.3 kN) |
| TJ4 weld fillet pad contact | mast and base | 0.3 in (7.6 mm) | 75,565 | pad under the plate, mean over 1 in (25.4 mm) square | 45 | 43 | 1.04 | 8,480 lb (37.7 kN) |

How the rating reads this table: each reading on its finest mesh. The pad is read at its highest node; that value sits under the plate's edge and may still grow with the mesh. No reading is more than 1.15 times its hand check. The arms' high reading is where each arm meets the sleeve's wall along one line; the pad's is under the jack, where the plate does not spread the load as a rigid plate would. The pad in this model is bonded to the plate and can pull, which a real pad cannot, so its figure may still be low. The base plate's bending is far below the hand check.

**TJ12 does not meet the load sized for** once the solid model's reading is counted. It stays on the page with what governs, until the part that governs is changed and run again.

### Harder cases

The same models with the load, the supports or the joints made truer to the build or less kind. Each line is one reading on its finest mesh, beside the same reading as built on that mesh. Rated on (the rating is the lowest reading over these and the build as modeled): *sleeve contact*; *pad contact*; *weld fillet*; *weld fillet pad contact*; *play real*; *groove pjp*. Printed beside the rating as de-rated figures, for a beam that is not fully seated on the lip: *toe tip*; *toe edge*. Anything else in the table is a trial. *toe tip*: the beam on the outer third of the lip; *toe edge*: the beam on one side third of the lip's width; *weld fillet pad contact*: both of the next two at once; *weld fillet*: the mast standing on the base plate unfused and joined only by its fillet weld, modeled as a ring (the weld's line force is read under it and put on the throat); *sleeve contact*: the sleeve bearing on a length of mast through contact, in place of ideal supports at its ends; *pad contact*: the pad free to part from the base plate (pushes only, friction 0.3*).

| build | case | reading | mesh | psi per 1,000 lb (4.45 kN) on the toe | as built | ratio | first yield at |
|---|---|---|---|---|---|---|---|
| TJ12 | collars 1.0x0.237 sleeve contact | apron | 0.2 in (5.1 mm) | 3,759 | 3,766 | 1.00 | 9,580 lb (42.6 kN) |
| TJ12 | collars 1.0x0.237 sleeve contact | arms | 0.2 in (5.1 mm) | 2,206 | 4,380 | 0.50 | 16,320 lb (72.6 kN) |
| TJ12 | collars 1.0x0.237 sleeve contact | mast wall, inside | 0.2 in (5.1 mm) | 3,500 | not run | - | 10,000 lb (44.5 kN) |
| TJ12 | collars 1.0x0.237 sleeve contact | sleeve collars, outside | 0.2 in (5.1 mm) | 3,950 | not run | - | 8,860 lb (39.4 kN) |
| TJ12 | collars 1.0x0.237 sleeve contact | sleeve wall, outside | 0.2 in (5.1 mm) | 1,824 | not run | - | 19,190 lb (85.4 kN) |
| TJ12 | collars 1.0x0.237 sleeve contact | toe | 0.2 in (5.1 mm) | 2,144 | 2,145 | 1.00 | 16,790 lb (74.7 kN) |
| TJ12 | collars 1.5x0.237 | apron | 0.15 in (3.8 mm) | 3,770 | 3,770 | 1.00 | 9,550 lb (42.5 kN) |
| TJ12 | collars 1.5x0.237 | arms | 0.15 in (3.8 mm) | 4,779 | 4,728 | 1.01 | 7,530 lb (33.5 kN) |
| TJ12 | collars 1.5x0.237 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,510 | not run | - | 8,370 lb (37.2 kN) |
| TJ12 | collars 1.5x0.237 | toe | 0.15 in (3.8 mm) | 2,227 | 2,215 | 1.01 | 16,170 lb (71.9 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 3,960 | 3,770 | 1.05 | 9,090 lb (40.4 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 4,859 | 4,728 | 1.03 | 7,410 lb (33.0 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,561 | not run | - | 8,200 lb (36.5 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 2,055 | 2,215 | 0.93 | 17,520 lb (77.9 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,878 | not run | - | 5,420 lb (24.1 kN) |
| TJ12 | collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 4,162 | not run | - | 5,050 lb (22.5 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 9,167 | 3,770 | 2.43 | 3,930 lb (17.5 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 3,872 | not run | - | 9,300 lb (41.4 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 5,727 | 4,728 | 1.21 | 6,290 lb (28.0 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,554 | not run | - | 8,220 lb (36.6 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,313 | not run | - | 15,130 lb (67.3 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 2,234 | 2,215 | 1.01 | 16,120 lb (71.7 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 4,263 | not run | - | 4,930 lb (21.9 kN) |
| TJ12 | collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 4,680 | not run | - | 4,490 lb (20.0 kN) |
| TJ12 | collars 1.5x0.237 heel 0.5 | apron | 0.15 in (3.8 mm) | 4,197 | 3,770 | 1.11 | 8,580 lb (38.2 kN) |
| TJ12 | collars 1.5x0.237 heel 0.5 | arms | 0.15 in (3.8 mm) | 4,954 | 4,728 | 1.05 | 7,270 lb (32.3 kN) |
| TJ12 | collars 1.5x0.237 heel 0.5 | heel of the rolled angle | 0.15 in (3.8 mm) | 5,032 | not run | - | 7,150 lb (31.8 kN) |
| TJ12 | collars 1.5x0.237 heel 0.5 | toe | 0.15 in (3.8 mm) | 2,100 | 2,215 | 0.95 | 17,140 lb (76.2 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | apron | 0.15 in (3.8 mm) | 7,058 | 3,770 | 1.87 | 5,100 lb (22.7 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 3,682 | not run | - | 9,780 lb (43.5 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | arms | 0.15 in (3.8 mm) | 5,602 | 4,728 | 1.18 | 6,430 lb (28.6 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,503 | not run | - | 8,390 lb (37.3 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,242 | not run | - | 15,610 lb (69.4 kN) |
| TJ12 | collars 1.5x0.237 side 0.3 | toe | 0.15 in (3.8 mm) | 2,417 | 2,215 | 1.09 | 14,890 lb (66.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | apron | 0.15 in (3.8 mm) | 3,771 | 3,770 | 1.00 | 9,550 lb (42.5 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | arms | 0.15 in (3.8 mm) | 2,365 | 4,728 | 0.50 | 15,220 lb (67.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | mast wall, inside | 0.15 in (3.8 mm) | 3,602 | not run | - | 9,720 lb (43.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | sleeve collars, outside | 0.15 in (3.8 mm) | 3,686 | not run | - | 9,500 lb (42.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | sleeve wall, outside | 0.15 in (3.8 mm) | 1,844 | not run | - | 18,990 lb (84.5 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact | toe | 0.15 in (3.8 mm) | 2,223 | 2,215 | 1.00 | 16,200 lb (72.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,768 | 3,770 | 1.00 | 9,550 lb (42.5 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 3,857 | 4,728 | 0.82 | 9,330 lb (41.5 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,079 | not run | - | 10,100 lb (44.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 7,055 | not run | - | 4,960 lb (22.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 6,182 | not run | - | 5,660 lb (25.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 3,243 | not run | - | 10,790 lb (48.0 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 2,228 | 2,215 | 1.01 | 16,160 lb (71.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | apron | 0.3 in (7.6 mm) | 3,752 | 3,764 | 1.00 | 9,590 lb (42.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms | 0.3 in (7.6 mm) | 4,971 | 6,174 | 0.81 | 7,240 lb (32.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,039 | not run | - | 10,300 lb (45.8 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | mast wall, inside | 0.3 in (7.6 mm) | 6,889 | not run | - | 5,080 lb (22.6 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve collars, outside | 0.3 in (7.6 mm) | 6,144 | not run | - | 5,700 lb (25.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,127 | not run | - | 11,190 lb (49.8 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | toe | 0.3 in (7.6 mm) | 2,115 | 2,097 | 1.01 | 17,020 lb (75.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron | 0.3 in (7.6 mm) | 3,751 | 3,764 | 1.00 | 9,600 lb (42.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms | 0.3 in (7.6 mm) | 4,958 | 6,174 | 0.80 | 7,260 lb (32.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,053 | not run | - | 10,230 lb (45.5 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside | 0.3 in (7.6 mm) | 6,952 | not run | - | 5,030 lb (22.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside | 0.3 in (7.6 mm) | 6,116 | not run | - | 5,720 lb (25.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,890 | not run | - | 12,110 lb (53.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe | 0.3 in (7.6 mm) | 2,115 | 2,097 | 1.01 | 17,020 lb (75.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 3,753 | 3,764 | 1.00 | 9,590 lb (42.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 5,022 | 6,174 | 0.81 | 7,170 lb (31.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,063 | not run | - | 10,180 lb (45.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 6,858 | not run | - | 5,100 lb (22.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 6,158 | not run | - | 5,680 lb (25.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,224 | not run | - | 10,860 lb (48.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 2,115 | 2,097 | 1.01 | 17,020 lb (75.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | apron | 0.2 in (5.1 mm) | 4,576 | 3,766 | 1.22 | 7,870 lb (35.0 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | arms | 0.2 in (5.1 mm) | 4,990 | 4,380 | 1.14 | 7,210 lb (32.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,103 | not run | - | 9,990 lb (44.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside | 0.2 in (5.1 mm) | 6,944 | not run | - | 5,040 lb (22.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 6,165 | not run | - | 5,680 lb (25.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 3,105 | not run | - | 11,270 lb (50.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe edge | toe | 0.2 in (5.1 mm) | 3,123 | 2,145 | 1.46 | 11,530 lb (51.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.2 in (5.1 mm) | 5,596 | 3,766 | 1.49 | 6,430 lb (28.6 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.2 in (5.1 mm) | 3,911 | 4,380 | 0.89 | 9,210 lb (41.0 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,518 | not run | - | 8,340 lb (37.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.2 in (5.1 mm) | 7,759 | not run | - | 4,510 lb (20.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 7,325 | not run | - | 4,780 lb (21.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 3,588 | not run | - | 9,750 lb (43.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.2 in (5.1 mm) | 3,919 | 2,145 | 1.83 | 9,190 lb (40.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | apron | 0.2 in (5.1 mm) | 4,579 | 3,766 | 1.22 | 7,860 lb (35.0 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | arms | 0.2 in (5.1 mm) | 3,707 | 4,380 | 0.85 | 9,710 lb (43.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | mast wall, inside | 0.2 in (5.1 mm) | 3,585 | not run | - | 9,760 lb (43.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 3,673 | not run | - | 9,530 lb (42.4 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 1,716 | not run | - | 20,400 lb (90.7 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe edge | toe | 0.2 in (5.1 mm) | 3,198 | 2,145 | 1.49 | 11,260 lb (50.1 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | apron | 0.2 in (5.1 mm) | 5,590 | 3,766 | 1.48 | 6,440 lb (28.6 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | arms | 0.2 in (5.1 mm) | 2,746 | 4,380 | 0.63 | 13,110 lb (58.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | mast wall, inside | 0.2 in (5.1 mm) | 4,178 | not run | - | 8,380 lb (37.3 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 4,461 | not run | - | 7,850 lb (34.9 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 1,941 | not run | - | 18,030 lb (80.2 kN) |
| TJ12 | collars 1.5x0.237 sleeve contact toe tip | toe | 0.2 in (5.1 mm) | 3,869 | 2,145 | 1.80 | 9,310 lb (41.4 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | apron | 0.15 in (3.8 mm) | 4,740 | 3,770 | 1.26 | 7,590 lb (33.8 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | arms | 0.15 in (3.8 mm) | 5,572 | 4,728 | 1.18 | 6,460 lb (28.7 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,563 | not run | - | 8,190 lb (36.4 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | toe | 0.15 in (3.8 mm) | 3,167 | 2,215 | 1.43 | 11,370 lb (50.6 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,963 | not run | - | 5,300 lb (23.6 kN) |
| TJ12 | collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 4,982 | not run | - | 4,220 lb (18.8 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | apron | 0.15 in (3.8 mm) | 5,609 | 3,770 | 1.49 | 6,420 lb (28.6 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | arms | 0.15 in (3.8 mm) | 5,535 | 4,728 | 1.17 | 6,500 lb (28.9 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 3,001 | not run | - | 7,000 lb (31.1 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | toe | 0.15 in (3.8 mm) | 3,507 | 2,215 | 1.58 | 10,260 lb (45.6 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 5,575 | not run | - | 3,770 lb (16.8 kN) |
| TJ12 | collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 6,014 | not run | - | 3,490 lb (15.5 kN) |
| TJ12 | collars 1.5x0.237 toe tip heel 0.5 | apron | 0.15 in (3.8 mm) | 5,602 | 3,770 | 1.49 | 6,430 lb (28.6 kN) |
| TJ12 | collars 1.5x0.237 toe tip heel 0.5 | arms | 0.15 in (3.8 mm) | 5,535 | 4,728 | 1.17 | 6,500 lb (28.9 kN) |
| TJ12 | collars 1.5x0.237 toe tip heel 0.5 | heel of the rolled angle | 0.15 in (3.8 mm) | 6,702 | not run | - | 5,370 lb (23.9 kN) |
| TJ12 | collars 1.5x0.237 toe tip heel 0.5 | toe | 0.15 in (3.8 mm) | 3,331 | 2,215 | 1.50 | 10,810 lb (48.1 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 4,080 | 3,766 | 1.08 | 8,820 lb (39.2 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 4,346 | 4,380 | 0.99 | 8,280 lb (36.8 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,602 | not run | - | 8,070 lb (35.9 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 1,932 | 2,145 | 0.90 | 18,630 lb (82.9 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,949 | not run | - | 5,320 lb (23.7 kN) |
| TJ12 | cover 0.375 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 4,251 | not run | - | 4,940 lb (22.0 kN) |
| TJ12 | doubler 0.5 edge weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 5,322 | 321 | 16.58 | 6,760 lb (30.1 kN) |
| TJ12 | doubler 0.5 edge weld fillet pad contact | mast | 0.15 in (3.8 mm) | 5,369 | 3,215 | 1.67 | 6,520 lb (29.0 kN) |
| TJ12 | doubler 0.5 edge weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 2,828 | not run | - | 7,430 lb (33.1 kN) |
| TJ12 | doubler 0.5 edge weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 46 | 52 | 0.88 | 8,260 lb (36.7 kN) |
| TJ12 | doubler 0.5 weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 4,910 | 321 | 15.30 | 7,330 lb (32.6 kN) |
| TJ12 | doubler 0.5 weld fillet pad contact | mast | 0.15 in (3.8 mm) | 5,590 | 3,215 | 1.74 | 6,260 lb (27.8 kN) |
| TJ12 | doubler 0.5 weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 2,863 | not run | - | 7,340 lb (32.6 kN) |
| TJ12 | doubler 0.5 weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 46 | 52 | 0.88 | 8,290 lb (36.9 kN) |
| TJ12 | doubler 0.75 edge weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 5,137 | 321 | 16.00 | 7,010 lb (31.2 kN) |
| TJ12 | doubler 0.75 edge weld fillet pad contact | mast | 0.15 in (3.8 mm) | 4,997 | 3,215 | 1.55 | 7,000 lb (31.1 kN) |
| TJ12 | doubler 0.75 edge weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 2,667 | not run | - | 7,870 lb (35.0 kN) |
| TJ12 | doubler 0.75 edge weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 45 | 52 | 0.86 | 8,470 lb (37.7 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 4,940 | 321 | 15.39 | 7,290 lb (32.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact | mast | 0.15 in (3.8 mm) | 5,129 | 3,215 | 1.60 | 6,820 lb (30.3 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 2,710 | not run | - | 7,750 lb (34.5 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 45 | 52 | 0.87 | 8,410 lb (37.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux cpu | base plate | 0.15 in (3.8 mm) | 4,940 | 321 | 15.39 | 7,290 lb (32.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux cpu | mast | 0.15 in (3.8 mm) | 5,129 | 3,215 | 1.60 | 6,820 lb (30.3 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux cpu | mast weld, on the throat | 0.15 in (3.8 mm) | 2,710 | not run | - | 7,750 lb (34.5 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux cpu | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 45 | 52 | 0.87 | 8,410 lb (37.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux gpu | base plate | 0.15 in (3.8 mm) | 4,940 | 321 | 15.39 | 7,290 lb (32.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux gpu | mast | 0.15 in (3.8 mm) | 5,129 | 3,215 | 1.60 | 6,820 lb (30.3 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux gpu | mast weld, on the throat | 0.15 in (3.8 mm) | 2,710 | not run | - | 7,750 lb (34.5 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run linux gpu | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 45 | 52 | 0.87 | 8,410 lb (37.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run windows 8 threads | base plate | 0.15 in (3.8 mm) | 4,940 | 321 | 15.39 | 7,290 lb (32.4 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run windows 8 threads | mast | 0.15 in (3.8 mm) | 5,129 | 3,215 | 1.60 | 6,820 lb (30.3 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run windows 8 threads | mast weld, on the throat | 0.15 in (3.8 mm) | 2,710 | not run | - | 7,750 lb (34.5 kN) |
| TJ12 | doubler 0.75 weld fillet pad contact run windows 8 threads | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 45 | 52 | 0.87 | 8,410 lb (37.4 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.2 in (5.1 mm) | 5,307 | 3,766 | 1.41 | 6,780 lb (30.2 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.2 in (5.1 mm) | 2,891 | not run | - | 12,450 lb (55.4 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.2 in (5.1 mm) | 3,988 | 4,380 | 0.91 | 9,030 lb (40.2 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,553 | not run | - | 8,230 lb (36.6 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.2 in (5.1 mm) | 2,076 | not run | - | 16,860 lb (75.0 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.2 in (5.1 mm) | 1,631 | 2,145 | 0.76 | 22,070 lb (98.2 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,986 | not run | - | 7,030 lb (31.3 kN) |
| TJ12 | front 0.75x8 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,304 | not run | - | 6,360 lb (28.3 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,853 | 3,770 | 0.76 | 12,620 lb (56.1 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 4,857 | 4,728 | 1.03 | 7,410 lb (33.0 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,559 | not run | - | 8,210 lb (36.5 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,561 | 2,215 | 0.70 | 23,070 lb (102.6 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,883 | not run | - | 7,280 lb (32.4 kN) |
| TJ12 | front 0.75x8 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,102 | not run | - | 6,770 lb (30.1 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,852 | 3,770 | 0.76 | 12,620 lb (56.1 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 4,793 | 4,728 | 1.01 | 7,510 lb (33.4 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,537 | not run | - | 8,280 lb (36.8 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,561 | 2,215 | 0.70 | 23,060 lb (102.6 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,883 | not run | - | 7,280 lb (32.4 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,103 | not run | - | 6,770 lb (30.1 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 6,894 | 3,770 | 1.83 | 5,220 lb (23.2 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 2,895 | not run | - | 12,440 lb (55.3 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 5,714 | 4,728 | 1.21 | 6,300 lb (28.0 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,527 | not run | - | 8,310 lb (37.0 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,140 | not run | - | 16,360 lb (72.8 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 1,630 | 2,215 | 0.74 | 22,090 lb (98.3 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,141 | not run | - | 6,690 lb (29.8 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,471 | not run | - | 6,050 lb (26.9 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 2,714 | 3,770 | 0.72 | 13,260 lb (59.0 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 4,138 | 4,728 | 0.88 | 8,700 lb (38.7 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,234 | not run | - | 9,400 lb (41.8 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 5,527 | not run | - | 6,330 lb (28.2 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 4,767 | not run | - | 7,340 lb (32.6 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,445 | not run | - | 14,310 lb (63.7 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,701 | 2,215 | 0.77 | 21,170 lb (94.2 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | apron | 0.2 in (5.1 mm) | 3,861 | 3,766 | 1.03 | 9,320 lb (41.5 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | arms | 0.2 in (5.1 mm) | 6,287 | 4,380 | 1.44 | 5,730 lb (25.5 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,546 | not run | - | 8,250 lb (36.7 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe | 0.2 in (5.1 mm) | 2,553 | 2,145 | 1.19 | 14,100 lb (62.7 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,923 | not run | - | 7,180 lb (31.9 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,973 | not run | - | 5,290 lb (23.5 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | apron | 0.2 in (5.1 mm) | 4,043 | 3,766 | 1.07 | 8,900 lb (39.6 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | arms | 0.2 in (5.1 mm) | 4,854 | 4,380 | 1.11 | 7,420 lb (33.0 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,982 | not run | - | 7,040 lb (31.3 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe | 0.2 in (5.1 mm) | 2,676 | 2,145 | 1.25 | 13,450 lb (59.8 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 4,160 | not run | - | 5,050 lb (22.5 kN) |
| TJ12 | front 0.75x8 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 4,487 | not run | - | 4,680 lb (20.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 2,388 | 3,766 | 0.63 | 15,080 lb (67.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 3,709 | 4,380 | 0.85 | 9,710 lb (43.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,686 | not run | - | 7,820 lb (34.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 1,172 | 2,145 | 0.55 | 30,710 lb (136.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,310 | not run | - | 9,090 lb (40.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,472 | not run | - | 8,500 lb (37.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 4,311 | 3,770 | 1.14 | 8,350 lb (37.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 2,338 | not run | - | 15,400 lb (68.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 4,322 | 4,728 | 0.91 | 8,330 lb (37.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,680 | not run | - | 7,840 lb (34.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,136 | not run | - | 16,390 lb (72.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 1,283 | 2,215 | 0.58 | 28,050 lb (124.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,532 | not run | - | 8,290 lb (36.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,771 | not run | - | 7,580 lb (33.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.2 in (5.1 mm) | 2,278 | 3,766 | 0.60 | 15,800 lb (70.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.2 in (5.1 mm) | 3,147 | 4,380 | 0.72 | 11,440 lb (50.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,360 | not run | - | 8,900 lb (39.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.2 in (5.1 mm) | 5,392 | not run | - | 6,490 lb (28.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.2 in (5.1 mm) | 5,029 | not run | - | 6,960 lb (31.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.2 in (5.1 mm) | 2,497 | not run | - | 14,010 lb (62.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.2 in (5.1 mm) | 1,234 | 2,145 | 0.58 | 29,170 lb (129.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,271 | 3,764 | 0.60 | 15,850 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 4,086 | 6,174 | 0.66 | 8,810 lb (39.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,306 | not run | - | 9,110 lb (40.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,725 | not run | - | 6,110 lb (27.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,971 | not run | - | 7,040 lb (31.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,593 | not run | - | 13,500 lb (60.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,217 | 2,097 | 0.58 | 29,590 lb (131.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | apron | 0.2 in (5.1 mm) | 2,770 | 3,766 | 0.74 | 13,000 lb (57.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | arms | 0.2 in (5.1 mm) | 4,063 | 4,380 | 0.93 | 8,860 lb (39.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,377 | not run | - | 8,830 lb (39.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside | 0.2 in (5.1 mm) | 5,627 | not run | - | 6,220 lb (27.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 5,001 | not run | - | 7,000 lb (31.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 2,614 | not run | - | 13,390 lb (59.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe edge | toe | 0.2 in (5.1 mm) | 1,750 | 2,145 | 0.82 | 20,570 lb (91.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.2 in (5.1 mm) | 3,298 | 3,766 | 0.88 | 10,920 lb (48.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.2 in (5.1 mm) | 3,651 | 4,380 | 0.83 | 9,860 lb (43.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,809 | not run | - | 7,480 lb (33.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.2 in (5.1 mm) | 6,428 | not run | - | 5,440 lb (24.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 5,874 | not run | - | 5,960 lb (26.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 2,857 | not run | - | 12,250 lb (54.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.2 in (5.1 mm) | 2,207 | 2,145 | 1.03 | 16,310 lb (72.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | apron | 0.2 in (5.1 mm) | 2,861 | 3,766 | 0.76 | 12,590 lb (56.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | arms | 0.2 in (5.1 mm) | 4,182 | 4,380 | 0.95 | 8,610 lb (38.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,686 | not run | - | 7,820 lb (34.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe | 0.2 in (5.1 mm) | 1,755 | 2,145 | 0.82 | 20,510 lb (91.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,366 | not run | - | 8,870 lb (39.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,993 | not run | - | 7,020 lb (31.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | apron | 0.2 in (5.1 mm) | 3,306 | 3,766 | 0.88 | 10,890 lb (48.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | arms | 0.2 in (5.1 mm) | 4,208 | 4,380 | 0.96 | 8,550 lb (38.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 3,124 | not run | - | 6,720 lb (29.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe | 0.2 in (5.1 mm) | 2,005 | 2,145 | 0.93 | 17,960 lb (79.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,219 | not run | - | 6,520 lb (29.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,465 | not run | - | 6,060 lb (27.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | apron | 0.3 in (7.6 mm) | 2,272 | 3,764 | 0.60 | 15,840 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | arms | 0.3 in (7.6 mm) | 4,050 | 6,174 | 0.66 | 8,890 lb (39.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,409 | not run | - | 8,720 lb (38.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | mast wall, inside | 0.3 in (7.6 mm) | 5,066 | not run | - | 6,910 lb (30.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | sleeve collars, outside | 0.3 in (7.6 mm) | 2,985 | not run | - | 11,730 lb (52.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | sleeve wall, outside | 0.3 in (7.6 mm) | 1,950 | not run | - | 17,940 lb (79.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,600 lb (131.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,273 | 3,764 | 0.60 | 15,840 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 4,296 | 6,174 | 0.70 | 8,380 lb (37.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,355 | not run | - | 8,920 lb (39.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,677 | not run | - | 6,170 lb (27.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 2,949 | not run | - | 11,870 lb (52.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,057 | not run | - | 17,010 lb (75.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 1.5x0.375 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,620 lb (131.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | apron | 0.3 in (7.6 mm) | 2,272 | 3,764 | 0.60 | 15,840 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | arms | 0.3 in (7.6 mm) | 4,215 | 6,174 | 0.68 | 8,540 lb (38.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,377 | not run | - | 8,830 lb (39.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | mast wall, inside | 0.3 in (7.6 mm) | 5,019 | not run | - | 6,970 lb (31.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | sleeve collars, outside | 0.3 in (7.6 mm) | 4,792 | not run | - | 7,300 lb (32.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | sleeve wall, outside | 0.3 in (7.6 mm) | 2,488 | not run | - | 14,070 lb (62.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,600 lb (131.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,273 | 3,764 | 0.60 | 15,840 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 4,329 | 6,174 | 0.70 | 8,320 lb (37.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,324 | not run | - | 9,040 lb (40.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,775 | not run | - | 6,060 lb (27.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,782 | not run | - | 7,320 lb (32.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,573 | not run | - | 13,600 lb (60.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 12 in (305 mm) collars 3.0x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,600 lb (131.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,388 | 3,770 | 0.63 | 15,080 lb (67.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 3,484 | 4,728 | 0.74 | 10,330 lb (46.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,678 | not run | - | 7,840 lb (34.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,183 | 2,215 | 0.53 | 30,430 lb (135.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,316 | not run | - | 9,070 lb (40.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,477 | not run | - | 8,480 lb (37.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 5,019 | 3,770 | 1.33 | 7,170 lb (31.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 2,338 | not run | - | 15,400 lb (68.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | apron, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 1,856 | not run | - | 19,400 lb (86.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 4,306 | 4,728 | 0.91 | 8,360 lb (37.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,667 | not run | - | 7,870 lb (35.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | arms, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 2,289 | not run | - | 15,730 lb (70.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,226 | not run | - | 15,720 lb (69.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 1,284 | 2,215 | 0.58 | 28,050 lb (124.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,554 | not run | - | 8,220 lb (36.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,794 | not run | - | 7,520 lb (33.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp side 0.3 | toe, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 1,203 | not run | - | 29,930 lb (133.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.2 in (5.1 mm) | 2,277 | 3,766 | 0.60 | 15,810 lb (70.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.2 in (5.1 mm) | 3,214 | 4,380 | 0.73 | 11,200 lb (49.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,396 | not run | - | 8,770 lb (39.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.2 in (5.1 mm) | 5,056 | not run | - | 6,920 lb (30.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.2 in (5.1 mm) | 4,503 | not run | - | 7,770 lb (34.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.2 in (5.1 mm) | 2,251 | not run | - | 15,550 lb (69.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.2 in (5.1 mm) | 1,230 | 2,145 | 0.57 | 29,260 lb (130.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,269 | 3,764 | 0.60 | 15,860 lb (70.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 4,168 | 6,174 | 0.68 | 8,640 lb (38.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,345 | not run | - | 8,960 lb (39.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,179 | not run | - | 6,760 lb (30.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,447 | not run | - | 7,870 lb (35.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,263 | not run | - | 15,460 lb (68.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,610 lb (131.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | apron | 0.2 in (5.1 mm) | 2,771 | 3,766 | 0.74 | 12,990 lb (57.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | arms | 0.2 in (5.1 mm) | 4,090 | 4,380 | 0.93 | 8,800 lb (39.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,413 | not run | - | 8,700 lb (38.7 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside | 0.2 in (5.1 mm) | 4,943 | not run | - | 7,080 lb (31.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 4,449 | not run | - | 7,870 lb (35.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 2,281 | not run | - | 15,340 lb (68.2 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe edge | toe | 0.2 in (5.1 mm) | 1,782 | 2,145 | 0.83 | 20,200 lb (89.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.2 in (5.1 mm) | 3,300 | 3,766 | 0.88 | 10,910 lb (48.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.2 in (5.1 mm) | 3,720 | 4,380 | 0.85 | 9,680 lb (43.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,849 | not run | - | 7,370 lb (32.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.2 in (5.1 mm) | 5,801 | not run | - | 6,030 lb (26.8 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 5,261 | not run | - | 6,650 lb (29.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 2,575 | not run | - | 13,590 lb (60.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.2 in (5.1 mm) | 2,210 | 2,145 | 1.03 | 16,290 lb (72.5 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | apron | 0.15 in (3.8 mm) | 2,864 | 3,770 | 0.76 | 12,570 lb (55.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | apron, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 2,155 | not run | - | 16,700 lb (74.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | arms | 0.15 in (3.8 mm) | 4,070 | 4,728 | 0.86 | 8,840 lb (39.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,680 | not run | - | 7,840 lb (34.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | arms, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 2,829 | not run | - | 12,730 lb (56.6 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | toe | 0.15 in (3.8 mm) | 1,771 | 2,215 | 0.80 | 20,320 lb (90.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,373 | not run | - | 8,850 lb (39.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,003 | not run | - | 6,990 lb (31.1 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe edge groove pjp | toe, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 1,611 | not run | - | 22,350 lb (99.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | apron | 0.15 in (3.8 mm) | 3,307 | 3,770 | 0.88 | 10,880 lb (48.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | apron, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 2,374 | not run | - | 15,160 lb (67.4 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | arms | 0.15 in (3.8 mm) | 3,975 | 4,728 | 0.84 | 9,060 lb (40.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 3,114 | not run | - | 6,740 lb (30.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | arms, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 2,540 | not run | - | 14,170 lb (63.0 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | toe | 0.15 in (3.8 mm) | 2,021 | 2,215 | 0.91 | 17,820 lb (79.3 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,229 | not run | - | 6,500 lb (28.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,471 | not run | - | 6,050 lb (26.9 kN) |
| TJ12 | front 1x6 arms 0.5x4 sleeve 14 in (356 mm) collars 1.5x0.237 toe tip groove pjp | toe, moving 1 in (25.4 mm) mean | 0.15 in (3.8 mm) | 1,922 | not run | - | 18,730 lb (83.3 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 2,372 | 3,766 | 0.63 | 15,180 lb (67.5 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 2,605 | 4,380 | 0.59 | 13,820 lb (61.5 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,758 | not run | - | 11,950 lb (53.2 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 1,172 | 2,145 | 0.55 | 30,710 lb (136.6 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,311 | not run | - | 9,090 lb (40.4 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,476 | not run | - | 8,480 lb (37.7 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.2 in (5.1 mm) | 4,306 | 3,766 | 1.14 | 8,360 lb (37.2 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.2 in (5.1 mm) | 2,335 | not run | - | 15,420 lb (68.6 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.2 in (5.1 mm) | 3,061 | 4,380 | 0.70 | 11,760 lb (52.3 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,753 | not run | - | 11,980 lb (53.3 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.2 in (5.1 mm) | 2,120 | not run | - | 16,510 lb (73.4 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.2 in (5.1 mm) | 1,262 | 2,145 | 0.59 | 28,530 lb (126.9 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,353 | not run | - | 8,920 lb (39.7 kN) |
| TJ12 | front 1x6 arms 0.5x5 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,590 | not run | - | 8,110 lb (36.1 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,374 | 3,770 | 0.63 | 15,160 lb (67.4 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 5,045 | 4,728 | 1.07 | 7,140 lb (31.8 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,683 | not run | - | 7,830 lb (34.8 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,183 | 2,215 | 0.53 | 30,430 lb (135.4 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,307 | not run | - | 9,100 lb (40.5 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,467 | not run | - | 8,510 lb (37.9 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | apron | 0.2 in (5.1 mm) | 2,860 | 3,766 | 0.76 | 12,590 lb (56.0 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | arms | 0.2 in (5.1 mm) | 5,695 | 4,380 | 1.30 | 6,320 lb (28.1 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,692 | not run | - | 7,800 lb (34.7 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe | 0.2 in (5.1 mm) | 1,755 | 2,145 | 0.82 | 20,510 lb (91.2 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,380 | not run | - | 8,820 lb (39.2 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,008 | not run | - | 6,980 lb (31.0 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | apron | 0.2 in (5.1 mm) | 3,287 | 3,766 | 0.87 | 10,950 lb (48.7 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | arms | 0.2 in (5.1 mm) | 5,093 | 4,380 | 1.16 | 7,070 lb (31.4 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 3,132 | not run | - | 6,710 lb (29.8 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe | 0.2 in (5.1 mm) | 2,020 | 2,145 | 0.94 | 17,820 lb (79.3 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,234 | not run | - | 6,490 lb (28.9 kN) |
| TJ12 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,481 | not run | - | 6,030 lb (26.8 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,375 | 3,770 | 0.63 | 15,160 lb (67.4 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 4,980 | 4,728 | 1.05 | 7,230 lb (32.2 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,660 | not run | - | 7,900 lb (35.1 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,182 | 2,215 | 0.53 | 30,450 lb (135.4 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,317 | not run | - | 9,060 lb (40.3 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,478 | not run | - | 8,470 lb (37.7 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 4,707 | 3,770 | 1.25 | 7,650 lb (34.0 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 2,340 | not run | - | 15,380 lb (68.4 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 6,014 | 4,728 | 1.27 | 5,990 lb (26.6 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,651 | not run | - | 7,920 lb (35.2 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,222 | not run | - | 15,750 lb (70.1 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 1,283 | 2,215 | 0.58 | 28,050 lb (124.8 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,540 | not run | - | 8,270 lb (36.8 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,779 | not run | - | 7,560 lb (33.6 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 2,266 | 3,770 | 0.60 | 15,890 lb (70.7 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 4,311 | 4,728 | 0.91 | 8,350 lb (37.1 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,346 | not run | - | 8,950 lb (39.8 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 5,740 | not run | - | 6,100 lb (27.1 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 4,978 | not run | - | 7,030 lb (31.3 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,548 | not run | - | 13,730 lb (61.1 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,256 | 2,215 | 0.57 | 28,650 lb (127.4 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,260 | 3,764 | 0.60 | 15,930 lb (70.9 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 5,544 | 6,174 | 0.90 | 6,490 lb (28.9 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,337 | not run | - | 8,990 lb (40.0 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,575 | not run | - | 6,280 lb (27.9 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,967 | not run | - | 7,050 lb (31.4 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,594 | not run | - | 13,490 lb (60.0 kN) |
| TJ12 | front 1x6 sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,217 | 2,097 | 0.58 | 29,590 lb (131.6 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 2,374 | 3,766 | 0.63 | 15,160 lb (67.4 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 4,372 | 4,380 | 1.00 | 8,230 lb (36.6 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,659 | not run | - | 7,900 lb (35.1 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 1,172 | 2,145 | 0.55 | 30,720 lb (136.6 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,324 | not run | - | 9,040 lb (40.2 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,489 | not run | - | 8,440 lb (37.5 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.2 in (5.1 mm) | 2,265 | 3,766 | 0.60 | 15,900 lb (70.7 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.2 in (5.1 mm) | 3,852 | 4,380 | 0.88 | 9,350 lb (41.6 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,391 | not run | - | 8,780 lb (39.1 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.2 in (5.1 mm) | 5,026 | not run | - | 6,960 lb (31.0 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.2 in (5.1 mm) | 4,483 | not run | - | 7,810 lb (34.7 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.2 in (5.1 mm) | 2,244 | not run | - | 15,600 lb (69.4 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.2 in (5.1 mm) | 1,230 | 2,145 | 0.57 | 29,260 lb (130.2 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 2,260 | 3,764 | 0.60 | 15,930 lb (70.9 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 5,659 | 6,174 | 0.92 | 6,360 lb (28.3 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,373 | not run | - | 8,850 lb (39.4 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 5,179 | not run | - | 6,760 lb (30.1 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,444 | not run | - | 7,880 lb (35.1 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,262 | not run | - | 15,470 lb (68.8 kN) |
| TJ12 | front 1x6 sleeve 14 in (356 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,216 | 2,097 | 0.58 | 29,620 lb (131.8 kN) |
| TJ12 | pad contact | base plate | 0.15 in (3.8 mm) | 4,516 | 321 | 14.07 | 7,970 lb (35.5 kN) |
| TJ12 | pad contact | mast | 0.15 in (3.8 mm) | 5,524 | 3,215 | 1.72 | 6,340 lb (28.2 kN) |
| TJ12 | pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 47 | 52 | 0.90 | 8,090 lb (36.0 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 3,950 | 3,766 | 1.05 | 9,110 lb (40.5 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 4,302 | 4,380 | 0.98 | 8,370 lb (37.2 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,570 | not run | - | 8,170 lb (36.3 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 2,031 | 2,145 | 0.95 | 17,720 lb (78.8 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,860 | not run | - | 5,440 lb (24.2 kN) |
| TJ12 | root loss 0.0625 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 4,131 | not run | - | 5,080 lb (22.6 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 3,950 | 3,766 | 1.05 | 9,110 lb (40.5 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 4,302 | 4,380 | 0.98 | 8,370 lb (37.2 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,570 | not run | - | 8,170 lb (36.3 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 2,056 | 2,145 | 0.96 | 17,510 lb (77.9 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 4,099 | not run | - | 5,120 lb (22.8 kN) |
| TJ12 | root loss 0.1875 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 4,416 | not run | - | 4,760 lb (21.2 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,765 | 3,770 | 1.00 | 9,560 lb (42.5 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 4,028 | 4,728 | 0.85 | 8,940 lb (39.8 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,178 | not run | - | 9,640 lb (42.9 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 6,183 | not run | - | 5,660 lb (25.2 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 5,401 | not run | - | 6,480 lb (28.8 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,821 | not run | - | 12,410 lb (55.2 kN) |
| TJ12 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 2,236 | 2,215 | 1.01 | 16,100 lb (71.6 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,766 | 3,770 | 1.00 | 9,560 lb (42.5 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 4,141 | 4,728 | 0.88 | 8,690 lb (38.7 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,235 | not run | - | 9,400 lb (41.8 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 5,528 | not run | - | 6,330 lb (28.2 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 4,770 | not run | - | 7,340 lb (32.6 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,443 | not run | - | 14,320 lb (63.7 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 2,232 | 2,215 | 1.01 | 16,130 lb (71.7 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron | 0.3 in (7.6 mm) | 3,753 | 3,764 | 1.00 | 9,590 lb (42.7 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms | 0.3 in (7.6 mm) | 5,313 | 6,174 | 0.86 | 6,780 lb (30.2 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,215 | not run | - | 9,480 lb (42.2 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside | 0.3 in (7.6 mm) | 5,470 | not run | - | 6,400 lb (28.5 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,721 | not run | - | 7,410 lb (33.0 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,267 | not run | - | 15,440 lb (68.7 kN) |
| TJ12 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe | 0.3 in (7.6 mm) | 2,114 | 2,097 | 1.01 | 17,030 lb (75.8 kN) |
| TJ12 | sleeve contact | apron | 0.15 in (3.8 mm) | 3,767 | 3,770 | 1.00 | 9,560 lb (42.5 kN) |
| TJ12 | sleeve contact | arms | 0.15 in (3.8 mm) | 2,824 | 4,728 | 0.60 | 12,750 lb (56.7 kN) |
| TJ12 | sleeve contact | mast wall, inside | 0.15 in (3.8 mm) | 2,413 | not run | - | 14,510 lb (64.5 kN) |
| TJ12 | sleeve contact | sleeve wall, outside | 0.15 in (3.8 mm) | 7,132 | not run | - | 4,910 lb (21.8 kN) |
| TJ12 | sleeve contact | toe | 0.15 in (3.8 mm) | 2,221 | 2,215 | 1.00 | 16,210 lb (72.1 kN) |
| TJ12 | toe edge | apron | 0.12 in (3 mm) | 4,591 | 3,765 | 1.22 | 7,840 lb (34.9 kN) |
| TJ12 | toe edge | arms | 0.12 in (3 mm) | 5,937 | 4,712 | 1.26 | 6,060 lb (27.0 kN) |
| TJ12 | toe edge | toe | 0.12 in (3 mm) | 3,207 | 2,230 | 1.44 | 11,220 lb (49.9 kN) |
| TJ12 | toe tip | apron | 0.12 in (3 mm) | 5,599 | 3,765 | 1.49 | 6,430 lb (28.6 kN) |
| TJ12 | toe tip | arms | 0.12 in (3 mm) | 5,415 | 4,712 | 1.15 | 6,650 lb (29.6 kN) |
| TJ12 | toe tip | toe | 0.12 in (3 mm) | 3,956 | 2,230 | 1.77 | 9,100 lb (40.5 kN) |
| TJ12 | weld fillet | base plate | 0.15 in (3.8 mm) | 320 | 321 | 1.00 | 112,560 lb (500.7 kN) |
| TJ12 | weld fillet | mast | 0.15 in (3.8 mm) | 5,275 | 3,215 | 1.64 | 6,640 lb (29.5 kN) |
| TJ12 | weld fillet | mast weld, on the throat | 0.15 in (3.8 mm) | 2,732 | not run | - | 7,690 lb (34.2 kN) |
| TJ12 | weld fillet | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 51 | 52 | 0.99 | 7,370 lb (32.8 kN) |
| TJ12 | weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 4,568 | 321 | 14.23 | 7,880 lb (35.1 kN) |
| TJ12 | weld fillet pad contact | mast | 0.15 in (3.8 mm) | 9,356 | 3,215 | 2.91 | 3,740 lb (16.6 kN) |
| TJ12 | weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 4,791 | not run | - | 4,380 lb (19.5 kN) |
| TJ12 | weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 47 | 52 | 0.91 | 8,060 lb (35.9 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | apron | 0.2 in (5.1 mm) | 3,443 | 3,237 | 1.06 | 10,460 lb (46.5 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | arms | 0.2 in (5.1 mm) | 2,732 | 3,546 | 0.77 | 13,180 lb (58.6 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,260 | not run | - | 9,290 lb (41.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe | 0.2 in (5.1 mm) | 1,672 | 1,790 | 0.93 | 21,540 lb (95.8 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,387 | not run | - | 6,200 lb (27.6 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,623 | not run | - | 5,800 lb (25.8 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.2 in (5.1 mm) | 3,971 | 3,237 | 1.23 | 9,070 lb (40.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.2 in (5.1 mm) | 3,401 | not run | - | 10,590 lb (47.1 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.2 in (5.1 mm) | 3,135 | 3,546 | 0.88 | 11,480 lb (51.1 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,249 | not run | - | 9,340 lb (41.5 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.2 in (5.1 mm) | 2,094 | not run | - | 16,710 lb (74.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.2 in (5.1 mm) | 1,792 | 1,790 | 1.00 | 20,090 lb (89.4 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,478 | not run | - | 6,040 lb (26.9 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 3,822 | not run | - | 5,490 lb (24.4 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.2 in (5.1 mm) | 3,254 | 3,237 | 1.01 | 11,060 lb (49.2 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.2 in (5.1 mm) | 1,773 | 3,546 | 0.50 | 20,310 lb (90.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,651 | not run | - | 12,720 lb (56.6 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.2 in (5.1 mm) | 6,059 | not run | - | 5,780 lb (25.7 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.2 in (5.1 mm) | 4,425 | not run | - | 7,910 lb (35.2 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.2 in (5.1 mm) | 2,674 | not run | - | 13,090 lb (58.2 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.2 in (5.1 mm) | 1,782 | 1,790 | 1.00 | 20,200 lb (89.9 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.3 in (7.6 mm) | 4,735 | 3,230 | 1.47 | 7,600 lb (33.8 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.3 in (7.6 mm) | 2,701 | 5,180 | 0.52 | 13,330 lb (59.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,982 | not run | - | 10,600 lb (47.2 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.3 in (7.6 mm) | 5,996 | not run | - | 5,840 lb (26.0 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.3 in (7.6 mm) | 5,249 | not run | - | 6,670 lb (29.7 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.3 in (7.6 mm) | 3,004 | not run | - | 11,650 lb (51.8 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.3 in (7.6 mm) | 3,136 | 1,757 | 1.78 | 11,480 lb (51.1 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | apron | 0.2 in (5.1 mm) | 4,317 | 3,237 | 1.33 | 8,340 lb (37.1 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | arms | 0.2 in (5.1 mm) | 3,612 | 3,546 | 1.02 | 9,970 lb (44.3 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,259 | not run | - | 9,300 lb (41.4 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | toe | 0.2 in (5.1 mm) | 2,690 | 1,790 | 1.50 | 13,380 lb (59.5 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 3,456 | not run | - | 6,080 lb (27.0 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 4,517 | not run | - | 4,650 lb (20.7 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | apron | 0.2 in (5.1 mm) | 4,756 | 3,237 | 1.47 | 7,570 lb (33.7 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | arms | 0.2 in (5.1 mm) | 3,128 | 3,546 | 0.88 | 11,510 lb (51.2 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,643 | not run | - | 7,950 lb (35.4 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | toe | 0.2 in (5.1 mm) | 2,830 | 1,790 | 1.58 | 12,720 lb (56.6 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 4,719 | not run | - | 4,450 lb (19.8 kN) |
| TJ4 | arms 0.5x4 sleeve 10 in (254 mm) collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 5,064 | not run | - | 4,150 lb (18.5 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.3 in (7.6 mm) | 3,245 | 3,230 | 1.00 | 11,090 lb (49.3 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.3 in (7.6 mm) | 1,983 | 5,180 | 0.38 | 18,160 lb (80.8 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,432 | not run | - | 14,660 lb (65.2 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.3 in (7.6 mm) | 5,816 | not run | - | 6,020 lb (26.8 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.3 in (7.6 mm) | 4,725 | not run | - | 7,410 lb (33.0 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.3 in (7.6 mm) | 2,719 | not run | - | 12,870 lb (57.2 kN) |
| TJ4 | arms 0.5x4 sleeve 8 in (203 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.3 in (7.6 mm) | 1,754 | 1,757 | 1.00 | 20,530 lb (91.3 kN) |
| TJ4 | collars 1.5x0.237 | apron | 0.15 in (3.8 mm) | 3,241 | 3,235 | 1.00 | 11,110 lb (49.4 kN) |
| TJ4 | collars 1.5x0.237 | arms | 0.15 in (3.8 mm) | 3,570 | 3,550 | 1.01 | 10,090 lb (44.9 kN) |
| TJ4 | collars 1.5x0.237 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,123 | not run | - | 9,890 lb (44.0 kN) |
| TJ4 | collars 1.5x0.237 | toe | 0.15 in (3.8 mm) | 1,800 | 1,812 | 0.99 | 20,000 lb (89.0 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 3,424 | 3,235 | 1.06 | 10,510 lb (46.8 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 3,621 | 3,550 | 1.02 | 9,940 lb (44.2 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,176 | not run | - | 9,650 lb (42.9 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,688 | 1,812 | 0.93 | 21,330 lb (94.9 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,412 | not run | - | 6,150 lb (27.4 kN) |
| TJ4 | collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,647 | not run | - | 5,760 lb (25.6 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | apron | 0.15 in (3.8 mm) | 6,371 | 3,235 | 1.97 | 5,650 lb (25.1 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 3,402 | not run | - | 10,580 lb (47.1 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | arms | 0.15 in (3.8 mm) | 4,571 | 3,550 | 1.29 | 7,880 lb (35.1 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,167 | not run | - | 9,690 lb (43.1 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,083 | not run | - | 16,800 lb (74.7 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | toe | 0.15 in (3.8 mm) | 1,811 | 1,812 | 1.00 | 19,880 lb (88.4 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,695 | not run | - | 5,680 lb (25.3 kN) |
| TJ4 | collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 4,052 | not run | - | 5,180 lb (23.0 kN) |
| TJ4 | collars 1.5x0.237 heel 0.5 | apron | 0.15 in (3.8 mm) | 3,657 | 3,235 | 1.13 | 9,840 lb (43.8 kN) |
| TJ4 | collars 1.5x0.237 heel 0.5 | arms | 0.15 in (3.8 mm) | 3,689 | 3,550 | 1.04 | 9,760 lb (43.4 kN) |
| TJ4 | collars 1.5x0.237 heel 0.5 | heel of the rolled angle | 0.15 in (3.8 mm) | 4,465 | not run | - | 8,060 lb (35.9 kN) |
| TJ4 | collars 1.5x0.237 heel 0.5 | toe | 0.15 in (3.8 mm) | 1,731 | 1,812 | 0.96 | 20,800 lb (92.5 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | apron | 0.15 in (3.8 mm) | 4,906 | 3,235 | 1.52 | 7,340 lb (32.6 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | apron above the stop, side push | 0.15 in (3.8 mm) | 3,212 | not run | - | 11,210 lb (49.9 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | arms | 0.15 in (3.8 mm) | 4,455 | 3,550 | 1.25 | 8,080 lb (35.9 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,123 | not run | - | 9,890 lb (44.0 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | sleeve between its end bands, side push | 0.15 in (3.8 mm) | 2,014 | not run | - | 17,370 lb (77.3 kN) |
| TJ4 | collars 1.5x0.237 side 0.3 | toe | 0.15 in (3.8 mm) | 1,974 | 1,812 | 1.09 | 18,240 lb (81.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | apron | 0.15 in (3.8 mm) | 3,236 | 3,235 | 1.00 | 11,130 lb (49.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | arms | 0.15 in (3.8 mm) | 1,676 | 3,550 | 0.47 | 21,480 lb (95.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | mast wall, inside | 0.15 in (3.8 mm) | 2,848 | not run | - | 12,290 lb (54.7 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | sleeve collars, outside | 0.15 in (3.8 mm) | 2,485 | not run | - | 14,080 lb (62.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | sleeve wall, outside | 0.15 in (3.8 mm) | 1,308 | not run | - | 26,760 lb (119.0 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact | toe | 0.15 in (3.8 mm) | 1,808 | 1,812 | 1.00 | 19,910 lb (88.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,240 | 3,235 | 1.00 | 11,110 lb (49.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 2,241 | 3,550 | 0.63 | 16,060 lb (71.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 1,451 | not run | - | 14,470 lb (64.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 6,639 | not run | - | 5,270 lb (23.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 4,857 | not run | - | 7,210 lb (32.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 3,103 | not run | - | 11,280 lb (50.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,808 | 1,812 | 1.00 | 19,910 lb (88.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | apron | 0.3 in (7.6 mm) | 3,229 | 3,230 | 1.00 | 11,150 lb (49.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms | 0.3 in (7.6 mm) | 2,784 | 5,180 | 0.54 | 12,930 lb (57.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,418 | not run | - | 14,810 lb (65.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | mast wall, inside | 0.3 in (7.6 mm) | 6,803 | not run | - | 5,140 lb (22.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,810 | not run | - | 7,280 lb (32.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,143 | not run | - | 11,130 lb (49.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.1 | toe | 0.3 in (7.6 mm) | 1,769 | 1,757 | 1.01 | 20,350 lb (90.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | apron | 0.3 in (7.6 mm) | 3,230 | 3,230 | 1.00 | 11,150 lb (49.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | arms | 0.3 in (7.6 mm) | 2,776 | 5,180 | 0.54 | 12,970 lb (57.7 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,412 | not run | - | 14,870 lb (66.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | mast wall, inside | 0.3 in (7.6 mm) | 6,583 | not run | - | 5,320 lb (23.7 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,819 | not run | - | 7,260 lb (32.3 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,088 | not run | - | 11,330 lb (50.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.11 | toe | 0.3 in (7.6 mm) | 1,737 | 1,757 | 0.99 | 20,730 lb (92.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron | 0.3 in (7.6 mm) | 3,229 | 3,230 | 1.00 | 11,150 lb (49.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms | 0.3 in (7.6 mm) | 2,778 | 5,180 | 0.54 | 12,960 lb (57.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,429 | not run | - | 14,690 lb (65.3 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside | 0.3 in (7.6 mm) | 6,333 | not run | - | 5,530 lb (24.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,789 | not run | - | 7,310 lb (32.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,861 | not run | - | 12,230 lb (54.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe | 0.3 in (7.6 mm) | 1,769 | 1,757 | 1.01 | 20,350 lb (90.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | apron | 0.3 in (7.6 mm) | 3,229 | 3,230 | 1.00 | 11,150 lb (49.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | arms | 0.3 in (7.6 mm) | 2,768 | 5,180 | 0.53 | 13,010 lb (57.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,425 | not run | - | 14,740 lb (65.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | mast wall, inside | 0.3 in (7.6 mm) | 7,114 | not run | - | 4,920 lb (21.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,786 | not run | - | 7,310 lb (32.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,102 | not run | - | 11,280 lb (50.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.13 | toe | 0.3 in (7.6 mm) | 1,753 | 1,757 | 1.00 | 20,540 lb (91.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 3,233 | 3,230 | 1.00 | 11,140 lb (49.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 2,816 | 5,180 | 0.54 | 12,780 lb (56.8 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,455 | not run | - | 14,440 lb (64.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 6,987 | not run | - | 5,010 lb (22.3 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,825 | not run | - | 7,250 lb (32.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,171 | not run | - | 11,040 lb (49.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 1,737 | 1,757 | 0.99 | 20,730 lb (92.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | apron | 0.2 in (5.1 mm) | 4,153 | 3,237 | 1.28 | 8,670 lb (38.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | arms | 0.2 in (5.1 mm) | 3,407 | 3,546 | 0.96 | 10,570 lb (47.0 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,470 | not run | - | 14,290 lb (63.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside | 0.2 in (5.1 mm) | 6,438 | not run | - | 5,440 lb (24.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 4,848 | not run | - | 7,220 lb (32.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 2,974 | not run | - | 11,770 lb (52.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe edge | toe | 0.2 in (5.1 mm) | 2,622 | 1,790 | 1.46 | 13,730 lb (61.1 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.2 in (5.1 mm) | 4,726 | 3,237 | 1.46 | 7,620 lb (33.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.2 in (5.1 mm) | 2,532 | 3,546 | 0.71 | 14,220 lb (63.3 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,811 | not run | - | 11,590 lb (51.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.2 in (5.1 mm) | 7,977 | not run | - | 4,390 lb (19.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 5,930 | not run | - | 5,900 lb (26.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 3,570 | not run | - | 9,800 lb (43.6 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.2 in (5.1 mm) | 3,192 | 1,790 | 1.78 | 11,280 lb (50.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | apron | 0.15 in (3.8 mm) | 4,165 | 3,235 | 1.29 | 8,640 lb (38.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | arms | 0.15 in (3.8 mm) | 3,180 | 3,550 | 0.90 | 11,320 lb (50.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | mast wall, inside | 0.15 in (3.8 mm) | 3,000 | not run | - | 11,670 lb (51.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | sleeve collars, outside | 0.15 in (3.8 mm) | 2,575 | not run | - | 13,590 lb (60.5 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | sleeve wall, outside | 0.15 in (3.8 mm) | 1,506 | not run | - | 23,250 lb (103.4 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe edge | toe | 0.15 in (3.8 mm) | 2,726 | 1,812 | 1.50 | 13,210 lb (58.8 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | apron | 0.15 in (3.8 mm) | 4,726 | 3,235 | 1.46 | 7,620 lb (33.9 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | arms | 0.15 in (3.8 mm) | 2,114 | 3,550 | 0.60 | 17,030 lb (75.8 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | mast wall, inside | 0.15 in (3.8 mm) | 3,593 | not run | - | 9,740 lb (43.3 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | sleeve collars, outside | 0.15 in (3.8 mm) | 3,264 | not run | - | 10,720 lb (47.7 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | sleeve wall, outside | 0.15 in (3.8 mm) | 1,706 | not run | - | 20,510 lb (91.2 kN) |
| TJ4 | collars 1.5x0.237 sleeve contact toe tip | toe | 0.15 in (3.8 mm) | 3,238 | 1,812 | 1.79 | 11,120 lb (49.5 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | apron | 0.15 in (3.8 mm) | 4,322 | 3,235 | 1.34 | 8,330 lb (37.1 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | arms | 0.15 in (3.8 mm) | 4,816 | 3,550 | 1.36 | 7,470 lb (33.2 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,176 | not run | - | 9,650 lb (42.9 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | toe | 0.15 in (3.8 mm) | 2,721 | 1,812 | 1.50 | 13,230 lb (58.8 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,474 | not run | - | 6,040 lb (26.9 kN) |
| TJ4 | collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 4,540 | not run | - | 4,630 lb (20.6 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | apron | 0.15 in (3.8 mm) | 4,730 | 3,235 | 1.46 | 7,610 lb (33.9 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | arms | 0.15 in (3.8 mm) | 4,118 | 3,550 | 1.16 | 8,740 lb (38.9 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,557 | not run | - | 8,210 lb (36.5 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | toe | 0.15 in (3.8 mm) | 2,831 | 1,812 | 1.56 | 12,720 lb (56.6 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 4,764 | not run | - | 4,410 lb (19.6 kN) |
| TJ4 | collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 5,107 | not run | - | 4,110 lb (18.3 kN) |
| TJ4 | doubler 0.5 edge weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 4,789 | 400 | 11.97 | 7,520 lb (33.5 kN) |
| TJ4 | doubler 0.5 edge weld fillet pad contact | mast | 0.15 in (3.8 mm) | 5,772 | 4,047 | 1.43 | 6,060 lb (27.0 kN) |
| TJ4 | doubler 0.5 edge weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 3,316 | not run | - | 6,330 lb (28.2 kN) |
| TJ4 | doubler 0.5 edge weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 46 | 53 | 0.87 | 8,190 lb (36.4 kN) |
| TJ4 | doubler 0.5 weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 4,424 | 400 | 11.06 | 8,140 lb (36.2 kN) |
| TJ4 | doubler 0.5 weld fillet pad contact | mast | 0.15 in (3.8 mm) | 5,957 | 4,047 | 1.47 | 5,880 lb (26.2 kN) |
| TJ4 | doubler 0.5 weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 3,616 | not run | - | 5,810 lb (25.8 kN) |
| TJ4 | doubler 0.5 weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 46 | 53 | 0.87 | 8,150 lb (36.3 kN) |
| TJ4 | doubler 0.75 weld fillet pad contact | base plate | 0.4 in (10.2 mm) | 3,989 | not run | - | 9,020 lb (40.1 kN) |
| TJ4 | doubler 0.75 weld fillet pad contact | mast | 0.4 in (10.2 mm) | 5,520 | not run | - | 6,340 lb (28.2 kN) |
| TJ4 | doubler 0.75 weld fillet pad contact | mast weld, on the throat | 0.4 in (10.2 mm) | 3,073 | not run | - | 6,830 lb (30.4 kN) |
| TJ4 | doubler 0.75 weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.4 in (10.2 mm) | 49 | not run | - | 7,740 lb (34.4 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,484 | 3,235 | 0.77 | 14,490 lb (64.5 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 3,621 | 3,550 | 1.02 | 9,940 lb (44.2 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,176 | not run | - | 9,650 lb (42.9 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,270 | 1,812 | 0.70 | 28,360 lb (126.2 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,529 | not run | - | 8,300 lb (36.9 kN) |
| TJ4 | front 0.75x8 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,709 | not run | - | 7,750 lb (34.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 2,083 | 3,235 | 0.64 | 17,280 lb (76.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 3,752 | 3,550 | 1.06 | 9,590 lb (42.7 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,303 | not run | - | 9,120 lb (40.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 975 | 1,812 | 0.54 | 36,920 lb (164.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,070 | not run | - | 10,140 lb (45.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 2,208 | not run | - | 9,510 lb (42.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | apron | 0.12 in (3 mm) | 4,968 | not run | - | 7,250 lb (32.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.12 in (3 mm) | 2,076 | not run | - | 17,340 lb (77.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | apron, moving 1 in (25.4 mm) mean | 0.12 in (3 mm) | 1,569 | not run | - | 22,950 lb (102.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | arms | 0.12 in (3 mm) | 4,979 | not run | - | 7,230 lb (32.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.12 in (3 mm) | 2,295 | not run | - | 9,150 lb (40.7 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | arms, moving 1 in (25.4 mm) mean | 0.12 in (3 mm) | 2,535 | not run | - | 14,200 lb (63.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.12 in (3 mm) | 2,079 | not run | - | 16,830 lb (74.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | toe | 0.12 in (3 mm) | 1,053 | not run | - | 34,180 lb (152.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.12 in (3 mm) | 2,244 | not run | - | 9,360 lb (41.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.12 in (3 mm) | 2,466 | not run | - | 8,520 lb (37.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 groove pjp side 0.3 | toe, moving 1 in (25.4 mm) mean | 0.12 in (3 mm) | 975 | not run | - | 36,910 lb (164.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 1,981 | 3,235 | 0.61 | 18,170 lb (80.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 2,376 | 3,550 | 0.67 | 15,150 lb (67.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 1,552 | not run | - | 13,530 lb (60.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 7,469 | not run | - | 4,690 lb (20.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 5,177 | not run | - | 6,760 lb (30.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 3,305 | not run | - | 10,590 lb (47.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,029 | 1,812 | 0.57 | 34,970 lb (155.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron | 0.3 in (7.6 mm) | 1,980 | 3,230 | 0.61 | 18,180 lb (80.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 1,556 | not run | - | 23,140 lb (102.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms | 0.3 in (7.6 mm) | 2,934 | 5,180 | 0.57 | 12,270 lb (54.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,526 | not run | - | 13,760 lb (61.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 1,520 | not run | - | 23,690 lb (105.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside | 0.3 in (7.6 mm) | 6,729 | not run | - | 5,200 lb (23.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 4,529 | not run | - | 7,730 lb (34.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside | 0.3 in (7.6 mm) | 5,108 | not run | - | 6,850 lb (30.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 4,681 | not run | - | 7,480 lb (33.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,043 | not run | - | 11,500 lb (51.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 1,913 | not run | - | 18,300 lb (81.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe | 0.3 in (7.6 mm) | 978 | 1,757 | 0.56 | 36,800 lb (163.7 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 848 | not run | - | 42,440 lb (188.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 1,980 | 3,230 | 0.61 | 18,180 lb (80.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 2,969 | 5,180 | 0.57 | 12,130 lb (54.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,553 | not run | - | 13,520 lb (60.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 6,429 | not run | - | 5,440 lb (24.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 5,146 | not run | - | 6,800 lb (30.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 3,377 | not run | - | 10,360 lb (46.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 978 | 1,757 | 0.56 | 36,820 lb (163.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | apron | 0.3 in (7.6 mm) | 2,807 | 3,230 | 0.87 | 12,830 lb (57.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | apron, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 2,194 | not run | - | 16,410 lb (73.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | arms | 0.3 in (7.6 mm) | 3,554 | 5,180 | 0.69 | 10,130 lb (45.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,902 | not run | - | 11,040 lb (49.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | arms, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 1,892 | not run | - | 19,030 lb (84.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | mast wall, inside | 0.3 in (7.6 mm) | 7,765 | not run | - | 4,510 lb (20.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | mast wall, inside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 5,644 | not run | - | 6,200 lb (27.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | sleeve collars, outside | 0.3 in (7.6 mm) | 6,225 | not run | - | 5,620 lb (25.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 5,659 | not run | - | 6,190 lb (27.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | sleeve wall, outside | 0.3 in (7.6 mm) | 4,030 | not run | - | 8,680 lb (38.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 0.3 in (7.6 mm) | 2,674 | not run | - | 13,090 lb (58.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | toe | 0.3 in (7.6 mm) | 1,748 | 1,757 | 0.99 | 20,600 lb (91.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real pipes 0.15 toe tip | toe, moving 1 in (25.4 mm) mean | 0.3 in (7.6 mm) | 1,624 | not run | - | 22,170 lb (98.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | apron | 0.2 in (5.1 mm) | 2,542 | 3,237 | 0.79 | 14,160 lb (63.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | apron, moving 1 in (25.4 mm) mean | 0.2 in (5.1 mm) | 1,947 | not run | - | 18,490 lb (82.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | arms | 0.2 in (5.1 mm) | 3,274 | 3,546 | 0.92 | 10,990 lb (48.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,572 | not run | - | 13,360 lb (59.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | arms, moving 1 in (25.4 mm) mean | 0.2 in (5.1 mm) | 2,345 | not run | - | 15,350 lb (68.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside | 0.2 in (5.1 mm) | 6,853 | not run | - | 5,110 lb (22.7 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | mast wall, inside, moving 1/2 in (12.7 mm) mean | 0.2 in (5.1 mm) | 4,755 | not run | - | 7,360 lb (32.7 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside | 0.2 in (5.1 mm) | 5,165 | not run | - | 6,780 lb (30.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | sleeve collars, outside, moving 1/2 in (12.7 mm) mean | 0.2 in (5.1 mm) | 4,693 | not run | - | 7,460 lb (33.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside | 0.2 in (5.1 mm) | 3,155 | not run | - | 11,090 lb (49.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | sleeve wall, outside, moving 1/2 in (12.7 mm) mean | 0.2 in (5.1 mm) | 2,111 | not run | - | 16,580 lb (73.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | toe | 0.2 in (5.1 mm) | 1,517 | 1,790 | 0.85 | 23,730 lb (105.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe edge | toe, moving 1 in (25.4 mm) mean | 0.2 in (5.1 mm) | 1,352 | not run | - | 26,640 lb (118.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.2 in (5.1 mm) | 2,808 | 3,237 | 0.87 | 12,820 lb (57.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.2 in (5.1 mm) | 2,664 | 3,546 | 0.75 | 13,520 lb (60.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,913 | not run | - | 10,980 lb (48.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.2 in (5.1 mm) | 8,146 | not run | - | 4,300 lb (19.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.2 in (5.1 mm) | 6,241 | not run | - | 5,610 lb (25.0 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.2 in (5.1 mm) | 3,747 | not run | - | 9,340 lb (41.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.2 in (5.1 mm) | 1,808 | 1,790 | 1.01 | 19,910 lb (88.6 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | apron | 0.2 in (5.1 mm) | 2,628 | 3,237 | 0.81 | 13,700 lb (60.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | arms | 0.2 in (5.1 mm) | 4,540 | 3,546 | 1.28 | 7,930 lb (35.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,344 | not run | - | 8,960 lb (39.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe | 0.2 in (5.1 mm) | 1,496 | 1,790 | 0.84 | 24,070 lb (107.1 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,126 | not run | - | 9,880 lb (43.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe edge groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,790 | not run | - | 7,530 lb (33.5 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | apron | 0.15 in (3.8 mm) | 2,811 | 3,235 | 0.87 | 12,800 lb (56.9 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | arms | 0.15 in (3.8 mm) | 4,278 | 3,550 | 1.21 | 8,410 lb (37.4 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,682 | not run | - | 7,830 lb (34.8 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe | 0.15 in (3.8 mm) | 1,631 | 1,812 | 0.90 | 22,080 lb (98.2 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 2,805 | not run | - | 7,490 lb (33.3 kN) |
| TJ4 | front 1x6 collars 1.5x0.237 toe tip groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,004 | not run | - | 6,990 lb (31.1 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | apron | 0.2 in (5.1 mm) | 5,259 | 3,237 | 1.62 | 6,850 lb (30.5 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | apron above the stop, side push | 0.2 in (5.1 mm) | 2,076 | not run | - | 17,340 lb (77.1 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | arms | 0.2 in (5.1 mm) | 4,522 | 3,546 | 1.28 | 7,960 lb (35.4 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 2,316 | not run | - | 9,070 lb (40.3 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | sleeve between its end bands, side push | 0.2 in (5.1 mm) | 2,298 | not run | - | 15,230 lb (67.7 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe | 0.2 in (5.1 mm) | 1,045 | 1,790 | 0.58 | 34,440 lb (153.2 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, mean over the joint | 0.2 in (5.1 mm) | 2,117 | not run | - | 9,920 lb (44.1 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp side 0.3 | toe to apron groove weld, the hardest inch of the joint | 0.2 in (5.1 mm) | 2,317 | not run | - | 9,060 lb (40.3 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.2 in (5.1 mm) | 1,978 | 3,237 | 0.61 | 18,200 lb (81.0 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.2 in (5.1 mm) | 2,508 | 3,546 | 0.71 | 14,350 lb (63.8 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.2 in (5.1 mm) | 1,741 | not run | - | 12,060 lb (53.6 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.2 in (5.1 mm) | 6,596 | not run | - | 5,310 lb (23.6 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.2 in (5.1 mm) | 4,715 | not run | - | 7,420 lb (33.0 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.2 in (5.1 mm) | 2,828 | not run | - | 12,380 lb (55.1 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.2 in (5.1 mm) | 1,014 | 1,790 | 0.57 | 35,490 lb (157.9 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | apron | 0.3 in (7.6 mm) | 1,979 | 3,230 | 0.61 | 18,190 lb (80.9 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms | 0.3 in (7.6 mm) | 3,410 | 5,180 | 0.66 | 10,560 lb (47.0 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,738 | not run | - | 12,080 lb (53.7 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | mast wall, inside | 0.3 in (7.6 mm) | 6,049 | not run | - | 5,790 lb (25.8 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,665 | not run | - | 7,500 lb (33.4 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,963 | not run | - | 11,810 lb (52.5 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.15 | toe | 0.3 in (7.6 mm) | 975 | 1,757 | 0.55 | 36,900 lb (164.1 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | apron | 0.3 in (7.6 mm) | 2,808 | 3,230 | 0.87 | 12,820 lb (57.0 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms | 0.3 in (7.6 mm) | 3,965 | 5,180 | 0.77 | 9,080 lb (40.4 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 2,145 | not run | - | 9,790 lb (43.5 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | mast wall, inside | 0.3 in (7.6 mm) | 6,339 | not run | - | 5,520 lb (24.6 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve collars, outside | 0.3 in (7.6 mm) | 5,554 | not run | - | 6,300 lb (28.0 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | sleeve wall, outside | 0.3 in (7.6 mm) | 3,164 | not run | - | 11,060 lb (49.2 kN) |
| TJ4 | front 1x6 sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real toe tip | toe | 0.3 in (7.6 mm) | 1,750 | 1,757 | 1.00 | 20,570 lb (91.5 kN) |
| TJ4 | pad contact | base plate | 0.15 in (3.8 mm) | 3,997 | 400 | 9.99 | 9,010 lb (40.1 kN) |
| TJ4 | pad contact | mast | 0.15 in (3.8 mm) | 5,384 | 4,047 | 1.33 | 6,500 lb (28.9 kN) |
| TJ4 | pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 48 | 53 | 0.90 | 7,890 lb (35.1 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | apron | 0.15 in (3.8 mm) | 3,425 | 3,235 | 1.06 | 10,510 lb (46.8 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | arms | 0.15 in (3.8 mm) | 3,546 | 3,550 | 1.00 | 10,150 lb (45.1 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 2,158 | not run | - | 9,730 lb (43.3 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe | 0.15 in (3.8 mm) | 1,678 | 1,812 | 0.93 | 21,460 lb (95.5 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, mean over the joint | 0.15 in (3.8 mm) | 3,412 | not run | - | 6,160 lb (27.4 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 groove pjp | toe to apron groove weld, the hardest inch of the joint | 0.15 in (3.8 mm) | 3,647 | not run | - | 5,760 lb (25.6 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,239 | 3,235 | 1.00 | 11,110 lb (49.4 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 2,483 | 3,550 | 0.70 | 14,500 lb (64.5 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 1,606 | not run | - | 13,080 lb (58.2 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 5,728 | not run | - | 6,110 lb (27.2 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 4,392 | not run | - | 7,970 lb (35.5 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,794 | not run | - | 12,530 lb (55.7 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,819 | 1,812 | 1.00 | 19,790 lb (88.0 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | apron | 0.3 in (7.6 mm) | 3,229 | 3,230 | 1.00 | 11,150 lb (49.6 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms | 0.3 in (7.6 mm) | 3,233 | 5,180 | 0.62 | 11,140 lb (49.6 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,595 | not run | - | 13,170 lb (58.6 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | mast wall, inside | 0.3 in (7.6 mm) | 5,972 | not run | - | 5,860 lb (26.1 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,382 | not run | - | 7,990 lb (35.5 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,837 | not run | - | 12,340 lb (54.9 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.1 | toe | 0.3 in (7.6 mm) | 1,754 | 1,757 | 1.00 | 20,520 lb (91.3 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | apron | 0.3 in (7.6 mm) | 3,230 | 3,230 | 1.00 | 11,140 lb (49.6 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms | 0.3 in (7.6 mm) | 3,252 | 5,180 | 0.63 | 11,070 lb (49.2 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | arms to sleeve weld, from the arms' moment at their root | 0.3 in (7.6 mm) | 1,609 | not run | - | 13,050 lb (58.0 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | mast wall, inside | 0.3 in (7.6 mm) | 6,154 | not run | - | 5,690 lb (25.3 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve collars, outside | 0.3 in (7.6 mm) | 4,327 | not run | - | 8,090 lb (36.0 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | sleeve wall, outside | 0.3 in (7.6 mm) | 2,708 | not run | - | 12,930 lb (57.5 kN) |
| TJ4 | sleeve 10 in (254 mm) collars 1.5x0.237 sleeve contact play real pipes 0.12 | toe | 0.3 in (7.6 mm) | 1,735 | 1,757 | 0.99 | 20,750 lb (92.3 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | apron | 0.15 in (3.8 mm) | 3,239 | 3,235 | 1.00 | 11,110 lb (49.4 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms | 0.15 in (3.8 mm) | 2,665 | 3,550 | 0.75 | 13,510 lb (60.1 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | arms to sleeve weld, from the arms' moment at their root | 0.15 in (3.8 mm) | 1,702 | not run | - | 12,340 lb (54.9 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | mast wall, inside | 0.15 in (3.8 mm) | 5,783 | not run | - | 6,050 lb (26.9 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve collars, outside | 0.15 in (3.8 mm) | 3,948 | not run | - | 8,870 lb (39.5 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | sleeve wall, outside | 0.15 in (3.8 mm) | 2,582 | not run | - | 13,550 lb (60.3 kN) |
| TJ4 | sleeve 12 in (305 mm) collars 1.5x0.237 sleeve contact play real | toe | 0.15 in (3.8 mm) | 1,803 | 1,812 | 1.00 | 19,960 lb (88.8 kN) |
| TJ4 | sleeve contact | apron | 0.15 in (3.8 mm) | 3,236 | 3,235 | 1.00 | 11,120 lb (49.5 kN) |
| TJ4 | sleeve contact | arms | 0.15 in (3.8 mm) | 1,902 | 3,550 | 0.54 | 18,930 lb (84.2 kN) |
| TJ4 | sleeve contact | mast wall, inside | 0.15 in (3.8 mm) | 2,078 | not run | - | 16,840 lb (74.9 kN) |
| TJ4 | sleeve contact | sleeve wall, outside | 0.15 in (3.8 mm) | 6,113 | not run | - | 5,730 lb (25.5 kN) |
| TJ4 | sleeve contact | toe | 0.15 in (3.8 mm) | 1,813 | 1,812 | 1.00 | 19,850 lb (88.3 kN) |
| TJ4 | toe edge | apron | 0.12 in (3 mm) | 4,151 | not run | - | 8,670 lb (38.6 kN) |
| TJ4 | toe edge | arms | 0.12 in (3 mm) | 5,005 | not run | - | 7,190 lb (32.0 kN) |
| TJ4 | toe edge | toe | 0.12 in (3 mm) | 2,770 | not run | - | 13,000 lb (57.8 kN) |
| TJ4 | toe tip | apron | 0.12 in (3 mm) | 4,730 | not run | - | 7,610 lb (33.9 kN) |
| TJ4 | toe tip | arms | 0.12 in (3 mm) | 4,541 | not run | - | 7,930 lb (35.3 kN) |
| TJ4 | toe tip | toe | 0.12 in (3 mm) | 3,251 | not run | - | 11,070 lb (49.2 kN) |
| TJ4 | weld fillet | base plate | 0.15 in (3.8 mm) | 407 | 400 | 1.02 | 88,370 lb (393.1 kN) |
| TJ4 | weld fillet | mast | 0.15 in (3.8 mm) | 5,753 | 4,047 | 1.42 | 6,080 lb (27.0 kN) |
| TJ4 | weld fillet | mast weld, on the throat | 0.15 in (3.8 mm) | 3,365 | not run | - | 6,240 lb (27.8 kN) |
| TJ4 | weld fillet | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 52 | 53 | 0.97 | 7,350 lb (32.7 kN) |
| TJ4 | weld fillet pad contact | base plate | 0.15 in (3.8 mm) | 3,975 | 400 | 9.94 | 9,060 lb (40.3 kN) |
| TJ4 | weld fillet pad contact | mast | 0.15 in (3.8 mm) | 8,346 | 4,047 | 2.06 | 4,190 lb (18.6 kN) |
| TJ4 | weld fillet pad contact | mast weld, on the throat | 0.15 in (3.8 mm) | 4,842 | not run | - | 4,340 lb (19.3 kN) |
| TJ4 | weld fillet pad contact | pad under the plate, mean over 1 in (25.4 mm) square | 0.15 in (3.8 mm) | 49 | 53 | 0.92 | 7,770 lb (34.6 kN) |

### Trial builds

Other front bars, arms, sleeve lengths and sleeve collars, run in the same carriage model as the harder cases above. **None is adopted: the cut lists, drawings and ratings on this page are the builds as defined.** Each cell is the lowest part of that run and its first yield on the finest mesh run; in parentheses, the lowest first yield of the same run on the next coarser mesh, which may be at another part. Where the two differ by more than a tenth the run is not settled. "Pipes alone" is the real-play run with only the mast, sleeve and collars meshed finer (the rest at 0.3 in (7.6 mm)); it reads the mast wall and the collars and is not a rating. With the side push the apron is read on its section above the stop; its highest single node sits beside the line the stop is modeled as and changes with every mesh, so it is left out of these cells (it stays in the table above). A part not named in a row is as built.

| build | changed | straight lift | with the side push | beam on the tip | beam on the edge | sleeve's real play | real play, beam on the tip | real play, beam on the edge |
|---|---|---|---|---|---|---|---|---|
| TJ12 | as built | toe to apron groove weld, the hardest inch of the joint, 5,050 lb (22.5 kN) at 0.15 in (3.8 mm) (5,000 lb (22.2 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,490 lb (20.0 kN) at 0.15 in (3.8 mm) (4,690 lb (20.9 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 3,490 lb (15.5 kN) at 0.15 in (3.8 mm) (3,440 lb (15.3 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,220 lb (18.8 kN) at 0.15 in (3.8 mm) (4,210 lb (18.7 kN) at 0.2 in (5.1 mm)) | mast wall, inside, 4,960 lb (22.1 kN) at 0.15 in (3.8 mm) (5,240 lb (23.3 kN) at 0.2 in (5.1 mm)); pipes alone at 0.15 in (3.8 mm): 5,100 lb (22.7 kN), 0.12 in (3 mm): 5,030 lb (22.4 kN), 0.1 in (2.5 mm): 5,080 lb (22.6 kN) | mast wall, inside, 4,510 lb (20.1 kN) at 0.2 in (5.1 mm) (4,810 lb (21.4 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 5,040 lb (22.4 kN) at 0.2 in (5.1 mm) (5,640 lb (25.1 kN) at 0.3 in (7.6 mm)) |
| TJ12 | sleeve 10 in (254 mm) | not run | not run | not run | not run | mast wall, inside, 5,660 lb (25.2 kN) at 0.15 in (3.8 mm) (6,040 lb (26.9 kN) at 0.2 in (5.1 mm)) | not run | not run |
| TJ12 | sleeve 12 in (305 mm) | not run | not run | not run | not run | mast wall, inside, 6,330 lb (28.2 kN) at 0.15 in (3.8 mm) (6,770 lb (30.1 kN) at 0.2 in (5.1 mm)); pipes alone at 0.12 in (3 mm): 6,400 lb (28.5 kN) | not run | not run |
| TJ12 | front bar 3/4 x 8 in (19 x 203 mm) | toe to apron groove weld, the hardest inch of the joint, 6,770 lb (30.1 kN) at 0.15 in (3.8 mm) (6,730 lb (29.9 kN) at 0.2 in (5.1 mm)) | not run | not run | not run | not run | not run | not run |
| TJ12 | front bar 3/4 x 8 in (19 x 203 mm), sleeve 12 in (305 mm) | toe to apron groove weld, the hardest inch of the joint, 6,770 lb (30.1 kN) at 0.15 in (3.8 mm) (6,730 lb (29.9 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 6,050 lb (26.9 kN) at 0.15 in (3.8 mm) (6,340 lb (28.2 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,680 lb (20.8 kN) at 0.2 in (5.1 mm) | toe to apron groove weld, the hardest inch of the joint, 5,290 lb (23.5 kN) at 0.2 in (5.1 mm) | mast wall, inside, 6,330 lb (28.2 kN) at 0.15 in (3.8 mm) (6,780 lb (30.2 kN) at 0.2 in (5.1 mm)) | not run | not run |
| TJ12 | front bar 3/4 x 8 in (19 x 203 mm), arms 1/2 x 4 in (12.7 x 102 mm), sleeve 12 in (305 mm) | not run | toe to apron groove weld, the hardest inch of the joint, 6,360 lb (28.3 kN) at 0.2 in (5.1 mm) (5,980 lb (26.6 kN) at 0.3 in (7.6 mm)) | not run | not run | not run | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm) | arms, 7,140 lb (31.8 kN) at 0.15 in (3.8 mm) (7,800 lb (34.7 kN) at 0.2 in (5.1 mm)) | not run | toe to apron groove weld, the hardest inch of the joint, 6,030 lb (26.8 kN) at 0.2 in (5.1 mm) | arms, 6,320 lb (28.1 kN) at 0.2 in (5.1 mm) | not run | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), sleeve 12 in (305 mm) | arms, 7,230 lb (32.2 kN) at 0.15 in (3.8 mm) (7,870 lb (35.0 kN) at 0.2 in (5.1 mm)) | arms, 5,990 lb (26.6 kN) at 0.15 in (3.8 mm) (7,000 lb (31.1 kN) at 0.2 in (5.1 mm)) | not run | not run | mast wall, inside, 6,100 lb (27.1 kN) at 0.15 in (3.8 mm) (6,220 lb (27.7 kN) at 0.2 in (5.1 mm)); pipes alone at 0.15 in (3.8 mm): 6,280 lb (27.9 kN) | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), sleeve 14 in (356 mm) | arms to sleeve weld, from the arms' moment at their root, 7,900 lb (35.1 kN) at 0.2 in (5.1 mm) (5,480 lb (24.4 kN) at 0.3 in (7.6 mm)) | not run | not run | not run | mast wall, inside, 6,960 lb (31.0 kN) at 0.2 in (5.1 mm) (6,270 lb (27.9 kN) at 0.3 in (7.6 mm)); pipes alone at 0.15 in (3.8 mm): 6,360 lb (28.3 kN) | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), arms 1/2 x 4 in (12.7 x 102 mm), sleeve 12 in (305 mm) | arms to sleeve weld, from the arms' moment at their root, 7,820 lb (34.8 kN) at 0.2 in (5.1 mm) (7,020 lb (31.2 kN) at 0.3 in (7.6 mm)) | toe to apron groove weld, the hardest inch of the joint, 7,580 lb (33.7 kN) at 0.15 in (3.8 mm) (7,850 lb (34.9 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 6,060 lb (27.0 kN) at 0.2 in (5.1 mm) (5,980 lb (26.6 kN) at 0.3 in (7.6 mm)) | toe to apron groove weld, the hardest inch of the joint, 7,020 lb (31.2 kN) at 0.2 in (5.1 mm) (6,090 lb (27.1 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 6,490 lb (28.9 kN) at 0.2 in (5.1 mm) (7,010 lb (31.2 kN) at 0.3 in (7.6 mm)); pipes alone at 0.15 in (3.8 mm): 6,110 lb (27.2 kN) | mast wall, inside, 5,440 lb (24.2 kN) at 0.2 in (5.1 mm) (6,050 lb (26.9 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 6,220 lb (27.7 kN) at 0.2 in (5.1 mm) (6,660 lb (29.6 kN) at 0.3 in (7.6 mm)) |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), arms 1/2 x 4 in (12.7 x 102 mm), sleeve 12 in (305 mm), collars 1.5 in (38.1 mm) long, 0.375 in (9.5 mm) wall | not run | not run | not run | not run | mast wall, inside, 6,910 lb (30.7 kN) at 0.3 in (7.6 mm); pipes alone at 0.15 in (3.8 mm): 6,170 lb (27.4 kN) | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), arms 1/2 x 4 in (12.7 x 102 mm), sleeve 12 in (305 mm), collars 3.0 in (76.2 mm) long, 0.237 in (6 mm) wall | not run | not run | not run | not run | mast wall, inside, 6,970 lb (31.0 kN) at 0.3 in (7.6 mm); pipes alone at 0.15 in (3.8 mm): 6,060 lb (27.0 kN) | not run | not run |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), arms 1/2 x 4 in (12.7 x 102 mm), sleeve 14 in (356 mm) | arms to sleeve weld, from the arms' moment at their root, 7,840 lb (34.9 kN) at 0.15 in (3.8 mm) | toe to apron groove weld, the hardest inch of the joint, 7,520 lb (33.5 kN) at 0.15 in (3.8 mm) (7,880 lb (35.1 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 6,050 lb (26.9 kN) at 0.15 in (3.8 mm) | toe to apron groove weld, the hardest inch of the joint, 6,990 lb (31.1 kN) at 0.15 in (3.8 mm) | mast wall, inside, 6,920 lb (30.8 kN) at 0.2 in (5.1 mm) (7,850 lb (34.9 kN) at 0.3 in (7.6 mm)); pipes alone at 0.15 in (3.8 mm): 6,760 lb (30.1 kN) | mast wall, inside, 6,030 lb (26.8 kN) at 0.2 in (5.1 mm) (6,770 lb (30.1 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 7,080 lb (31.5 kN) at 0.2 in (5.1 mm) (7,440 lb (33.1 kN) at 0.3 in (7.6 mm)) |
| TJ12 | front bar 1 x 6 in (25.4 x 152 mm), arms 1/2 x 5 in (12.7 x 127 mm), sleeve 12 in (305 mm) | toe to apron groove weld, the hardest inch of the joint, 8,480 lb (37.7 kN) at 0.2 in (5.1 mm) (8,420 lb (37.5 kN) at 0.3 in (7.6 mm)) | toe to apron groove weld, the hardest inch of the joint, 8,110 lb (36.1 kN) at 0.2 in (5.1 mm) (7,210 lb (32.1 kN) at 0.3 in (7.6 mm)) | not run | not run | not run | not run | not run |
| TJ4 | as built | toe to apron groove weld, the hardest inch of the joint, 5,760 lb (25.6 kN) at 0.15 in (3.8 mm) (5,820 lb (25.9 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 5,180 lb (23.0 kN) at 0.15 in (3.8 mm) (5,560 lb (24.7 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,110 lb (18.3 kN) at 0.15 in (3.8 mm) (4,140 lb (18.4 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,630 lb (20.6 kN) at 0.15 in (3.8 mm) (4,630 lb (20.6 kN) at 0.2 in (5.1 mm)) | mast wall, inside, 5,270 lb (23.4 kN) at 0.15 in (3.8 mm) (5,610 lb (25.0 kN) at 0.2 in (5.1 mm)); pipes alone at 0.15 in (3.8 mm): 5,010 lb (22.3 kN), 0.13 in (3.3 mm): 4,920 lb (21.9 kN), 0.12 in (3 mm): 5,530 lb (24.6 kN), 0.11 in (2.8 mm): 5,320 lb (23.7 kN), 0.1 in (2.5 mm): 5,140 lb (22.9 kN) | mast wall, inside, 4,390 lb (19.5 kN) at 0.2 in (5.1 mm) (4,880 lb (21.7 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 5,440 lb (24.2 kN) at 0.2 in (5.1 mm) (5,840 lb (26.0 kN) at 0.3 in (7.6 mm)) |
| TJ4 | sleeve 10 in (254 mm) | toe to apron groove weld, the hardest inch of the joint, 5,760 lb (25.6 kN) at 0.15 in (3.8 mm) (5,810 lb (25.8 kN) at 0.2 in (5.1 mm)) | not run | not run | not run | mast wall, inside, 6,110 lb (27.2 kN) at 0.15 in (3.8 mm) (5,610 lb (25.0 kN) at 0.2 in (5.1 mm)); pipes alone at 0.12 in (3 mm): 5,690 lb (25.3 kN), 0.1 in (2.5 mm): 5,860 lb (26.1 kN) | not run | not run |
| TJ4 | sleeve 12 in (305 mm) | not run | not run | not run | not run | mast wall, inside, 6,050 lb (26.9 kN) at 0.15 in (3.8 mm) (6,690 lb (29.8 kN) at 0.2 in (5.1 mm)) | not run | not run |
| TJ4 | arms 1/2 x 4 in (12.7 x 102 mm), sleeve 10 in (254 mm) | toe to apron groove weld, the hardest inch of the joint, 5,800 lb (25.8 kN) at 0.2 in (5.1 mm) (5,720 lb (25.4 kN) at 0.3 in (7.6 mm)) | toe to apron groove weld, the hardest inch of the joint, 5,490 lb (24.4 kN) at 0.2 in (5.1 mm) (5,300 lb (23.6 kN) at 0.3 in (7.6 mm)) | toe to apron groove weld, the hardest inch of the joint, 4,150 lb (18.5 kN) at 0.2 in (5.1 mm) | toe to apron groove weld, the hardest inch of the joint, 4,650 lb (20.7 kN) at 0.2 in (5.1 mm) | mast wall, inside, 5,780 lb (25.7 kN) at 0.2 in (5.1 mm) (7,030 lb (31.3 kN) at 0.3 in (7.6 mm)) | mast wall, inside, 5,840 lb (26.0 kN) at 0.3 in (7.6 mm) | not run |
| TJ4 | arms 1/2 x 4 in (12.7 x 102 mm), sleeve 8 in (203 mm) | not run | not run | not run | not run | mast wall, inside, 6,020 lb (26.8 kN) at 0.3 in (7.6 mm) | not run | not run |
| TJ4 | front bar 3/4 x 8 in (19 x 203 mm) | toe to apron groove weld, the hardest inch of the joint, 7,750 lb (34.5 kN) at 0.15 in (3.8 mm) (7,730 lb (34.4 kN) at 0.2 in (5.1 mm)) | not run | not run | not run | not run | not run | not run |
| TJ4 | front bar 1 x 6 in (25.4 x 152 mm) | arms to sleeve weld, from the arms' moment at their root, 9,120 lb (40.6 kN) at 0.15 in (3.8 mm) (8,940 lb (39.8 kN) at 0.2 in (5.1 mm)) | arms, 7,230 lb (32.2 kN) at 0.12 in (3 mm) (7,440 lb (33.1 kN) at 0.15 in (3.8 mm)) | toe to apron groove weld, the hardest inch of the joint, 6,990 lb (31.1 kN) at 0.15 in (3.8 mm) (6,960 lb (31.0 kN) at 0.2 in (5.1 mm)) | toe to apron groove weld, the hardest inch of the joint, 7,530 lb (33.5 kN) at 0.2 in (5.1 mm) | mast wall, inside, 4,690 lb (20.9 kN) at 0.15 in (3.8 mm) (5,110 lb (22.7 kN) at 0.2 in (5.1 mm)); pipes alone at 0.15 in (3.8 mm): 5,440 lb (24.2 kN), 0.12 in (3 mm): 5,200 lb (23.1 kN) | mast wall, inside, 4,300 lb (19.1 kN) at 0.2 in (5.1 mm) (4,640 lb (20.6 kN) at 0.3 in (7.6 mm)); pipes alone at 0.15 in (3.8 mm): 4,510 lb (20.1 kN) | mast wall, inside, 5,110 lb (22.7 kN) at 0.2 in (5.1 mm) (5,480 lb (24.4 kN) at 0.3 in (7.6 mm)) |
| TJ4 | front bar 1 x 6 in (25.4 x 152 mm), sleeve 10 in (254 mm) | not run | arms, 7,960 lb (35.4 kN) at 0.2 in (5.1 mm) (5,000 lb (22.2 kN) at 0.3 in (7.6 mm)) | not run | not run | mast wall, inside, 5,310 lb (23.6 kN) at 0.2 in (5.1 mm) (6,570 lb (29.2 kN) at 0.3 in (7.6 mm)); pipes alone at 0.15 in (3.8 mm): 5,790 lb (25.8 kN) | mast wall, inside, 5,520 lb (24.6 kN) at 0.3 in (7.6 mm) | not run |

Method: solid FE (case f20, `analysis/03_solid_fea.py`), quadratic tetrahedra, meshes as listed; every reading of every run is in the harder-cases table above and in `results/tables/fea_toe_carriage.csv`. What the rows show, read from them: thicker arms take the arms off the bottom of TJ12's list and change nothing on TJ4, whose arms are not its lowest part; a thicker front bar lifts the toe-to-apron groove weld on both; a longer sleeve lowers the mast wall's stress under the sleeve's real play; longer or thicker collars do not. Where a zone's highest node is in doubt, the solid case also writes its mean over a patch of stated size (`results/tables/fea_toe_carriage.csv`, rows named "moving ... mean"); those are check rows and no cell here uses them.

### Trial base plates

The same mast-and-base model with other base bars (thickness x width + how far the plate runs beyond the toe, inches). Tried, not adopted: nothing else on this page uses them yet.

| build | base bar | finest mesh | pad, psi per 1,000 lb (4.45 kN) on the toe | read as | load at which the wet pad reaches its allowable | load sized for |
|---|---|---|---|---|---|---|
| TJ4 | as built, 0.75x6+2 | 0.15 in (3.8 mm) | 53 | mean over a square | 7,130 lb (31.7 kN) | 4,560 lb (20.3 kN) |
| TJ12 | as built, 0.75x6+2 | 0.15 in (3.8 mm) | 52 | mean over a square | 7,300 lb (32.5 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 0.75x8+2 | 0.15 in (3.8 mm) | 47 | mean over a square | 8,070 lb (35.9 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1.25x6+2 weld fillet pad contact | 0.15 in (3.8 mm) | 31 | mean over a square | 12,380 lb (55.1 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1.25x8+2 weld fillet pad contact | 0.15 in (3.8 mm) | 23 | mean over a square | 16,160 lb (71.9 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1x6+2 | 0.2 in (5.1 mm) | 40 | mean over a square | 9,380 lb (41.7 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1x6+2 weld fillet pad contact | 0.2 in (5.1 mm) | 37 | mean over a square | 10,290 lb (45.8 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1x6+3 weld fillet pad contact | 0.2 in (5.1 mm) | 37 | mean over a square | 10,270 lb (45.7 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1x8+2 | 0.15 in (3.8 mm) | 32 | mean over a square | 11,650 lb (51.8 kN) | 6,080 lb (27.0 kN) |
| TJ12 | 1x8+2 weld fillet pad contact | 0.2 in (5.1 mm) | 28 | mean over a square | 13,500 lb (60.1 kN) | 6,080 lb (27.0 kN) |
| TJ4 | 0.75x8+2 | 0.15 in (3.8 mm) | 48 | mean over a square | 7,970 lb (35.5 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1.25x6+2 weld fillet pad contact | 0.15 in (3.8 mm) | 31 | mean over a square | 12,290 lb (54.7 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1.25x8+2 weld fillet pad contact | 0.2 in (5.1 mm) | 23 | mean over a square | 16,690 lb (74.2 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1x6+2 | 0.2 in (5.1 mm) | 40 | mean over a square | 9,360 lb (41.6 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1x6+2 weld fillet pad contact | 0.2 in (5.1 mm) | 36 | mean over a square | 10,480 lb (46.6 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1x6+3 weld fillet pad contact | 0.2 in (5.1 mm) | 36 | mean over a square | 10,370 lb (46.1 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1x8+2 | 0.15 in (3.8 mm) | 32 | mean over a square | 11,820 lb (52.6 kN) | 4,560 lb (20.3 kN) |
| TJ4 | 1x8+2 weld fillet pad contact | 0.2 in (5.1 mm) | 27 | mean over a square | 14,180 lb (63.1 kN) | 4,560 lb (20.3 kN) |

### The same plates under the harder case

Mast joined only by its fillet weld and pad free to part from the plate, the case the builds are rated on. First yield of each reading on the finest mesh run; the pad is read as its mean over a square. Method: solid FE, contact under the plate, one mesh each for the trial plates.

| build | base bar | finest mesh | mast | mast weld, on the throat | base plate | pad | lowest | load sized for |
|---|---|---|---|---|---|---|---|---|
| TJ12 | 1.25x6+2 | 0.15 in (4 mm) | 6,050 lb (26.9 kN) | 6,900 lb (30.7 kN) | 21,020 lb (93.5 kN) | 12,380 lb (55.1 kN) | **6,050 lb (26.9 kN)** (below) | 6,080 lb (27.0 kN) |
| TJ12 | 1.25x8+2 | 0.15 in (4 mm) | 6,460 lb (28.7 kN) | 8,250 lb (36.7 kN) | 28,700 lb (127.7 kN) | 16,160 lb (71.9 kN) | **6,460 lb (28.7 kN)** | 6,080 lb (27.0 kN) |
| TJ12 | 1x6+2 | 0.20 in (5 mm) | 5,210 lb (23.2 kN) | 5,850 lb (26.0 kN) | 14,090 lb (62.7 kN) | 10,290 lb (45.8 kN) | **5,210 lb (23.2 kN)** (below) | 6,080 lb (27.0 kN) |
| TJ12 | 1x6+3 | 0.20 in (5 mm) | 5,220 lb (23.2 kN) | 6,160 lb (27.4 kN) | 14,110 lb (62.8 kN) | 10,270 lb (45.7 kN) | **5,220 lb (23.2 kN)** (below) | 6,080 lb (27.0 kN) |
| TJ12 | 1x8+2 | 0.20 in (5 mm) | 5,820 lb (25.9 kN) | 6,450 lb (28.7 kN) | 19,770 lb (87.9 kN) | 13,500 lb (60.1 kN) | **5,820 lb (25.9 kN)** (below) | 6,080 lb (27.0 kN) |
| TJ12 | as built, 0.75x6+2, 0.5 in (12.7 mm) doubler welded at its edges only | 0.15 in (4 mm) | 6,520 lb (29.0 kN) | 7,430 lb (33.1 kN) | 6,760 lb (30.1 kN) | 8,260 lb (36.7 kN) | **6,520 lb (29.0 kN)** | 6,080 lb (27.0 kN) |
| TJ12 | as built, 0.75x6+2, 0.5 in (12.7 mm) doubler (fused to the plate) | 0.15 in (4 mm) | 6,260 lb (27.8 kN) | 7,340 lb (32.6 kN) | 7,330 lb (32.6 kN) | 8,290 lb (36.9 kN) | **6,260 lb (27.8 kN)** | 6,080 lb (27.0 kN) |
| TJ12 | as built, 0.75x6+2, 0.75 in (19 mm) doubler welded at its edges only | 0.15 in (4 mm) | 7,000 lb (31.1 kN) | 7,870 lb (35.0 kN) | 7,010 lb (31.2 kN) | 8,470 lb (37.7 kN) | **7,000 lb (31.1 kN)** | 6,080 lb (27.0 kN) |
| TJ12 | as built, 0.75x6+2, 0.75 in (19 mm) doubler (fused to the plate) | 0.15 in (4 mm) | 6,820 lb (30.3 kN) | 7,750 lb (34.5 kN) | 7,290 lb (32.4 kN) | 8,410 lb (37.4 kN) | **6,820 lb (30.3 kN)** | 6,080 lb (27.0 kN) |
| TJ12 | as built, 0.75x6+2 | 0.15 in (4 mm) | 3,740 lb (16.6 kN) | 4,380 lb (19.5 kN) | 7,880 lb (35.1 kN) | 8,060 lb (35.9 kN) | **3,740 lb (16.6 kN)** (below) | 6,080 lb (27.0 kN) |
| TJ4 | 1.25x6+2 | 0.15 in (4 mm) | 5,900 lb (26.2 kN) | 6,300 lb (28.0 kN) | 23,780 lb (105.8 kN) | 12,290 lb (54.7 kN) | **5,900 lb (26.2 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | 1.25x8+2 | 0.20 in (5 mm) | 6,010 lb (26.7 kN) | 6,360 lb (28.3 kN) | 33,330 lb (148.3 kN) | 16,690 lb (74.2 kN) | **6,010 lb (26.7 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | 1x6+2 | 0.20 in (5 mm) | 5,080 lb (22.6 kN) | 5,520 lb (24.6 kN) | 16,530 lb (73.5 kN) | 10,480 lb (46.6 kN) | **5,080 lb (22.6 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | 1x6+3 | 0.20 in (5 mm) | 5,090 lb (22.6 kN) | 5,260 lb (23.4 kN) | 16,220 lb (72.2 kN) | 10,370 lb (46.1 kN) | **5,090 lb (22.6 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | 1x8+2 | 0.20 in (5 mm) | 5,490 lb (24.4 kN) | 5,990 lb (26.6 kN) | 21,950 lb (97.6 kN) | 14,180 lb (63.1 kN) | **5,490 lb (24.4 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | as built, 0.75x6+2, 0.5 in (12.7 mm) doubler welded at its edges only | 0.15 in (4 mm) | 6,060 lb (27.0 kN) | 6,330 lb (28.2 kN) | 7,520 lb (33.5 kN) | 8,190 lb (36.4 kN) | **6,060 lb (27.0 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | as built, 0.75x6+2, 0.5 in (12.7 mm) doubler (fused to the plate) | 0.15 in (4 mm) | 5,880 lb (26.2 kN) | 5,810 lb (25.8 kN) | 8,140 lb (36.2 kN) | 8,150 lb (36.3 kN) | **5,810 lb (25.8 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | as built, 0.75x6+2, 0.75 in (19 mm) doubler (fused to the plate) | 0.40 in (10 mm) | 6,340 lb (28.2 kN) | 6,830 lb (30.4 kN) | 9,020 lb (40.1 kN) | 7,740 lb (34.4 kN) | **6,340 lb (28.2 kN)** | 4,560 lb (20.3 kN) |
| TJ4 | as built, 0.75x6+2 | 0.15 in (4 mm) | 4,190 lb (18.6 kN) | 4,340 lb (19.3 kN) | 9,060 lb (40.3 kN) | 7,770 lb (34.6 kN) | **4,190 lb (18.6 kN)** (below) | 4,560 lb (20.3 kN) |

Plates that reach the load sized for: TJ12 on 1.25x8+2 (6,460 lb (28.7 kN)); TJ12 on as built, 0.75x6+2, 0.5 in (12.7 mm) doubler welded at its edges only (6,520 lb (29.0 kN)); TJ12 on as built, 0.75x6+2, 0.5 in (12.7 mm) doubler (fused to the plate) (6,260 lb (27.8 kN)); TJ12 on as built, 0.75x6+2, 0.75 in (19 mm) doubler welded at its edges only (7,000 lb (31.1 kN)); TJ12 on as built, 0.75x6+2, 0.75 in (19 mm) doubler (fused to the plate) (6,820 lb (30.3 kN)); TJ4 on 1.25x6+2 (5,900 lb (26.2 kN)); TJ4 on 1.25x8+2 (6,010 lb (26.7 kN)); TJ4 on 1x6+2 (5,080 lb (22.6 kN)); TJ4 on 1x6+3 (5,090 lb (22.6 kN)); TJ4 on 1x8+2 (5,490 lb (24.4 kN)); TJ4 on as built, 0.75x6+2, 0.5 in (12.7 mm) doubler welded at its edges only (6,060 lb (27.0 kN)); TJ4 on as built, 0.75x6+2, 0.5 in (12.7 mm) doubler (fused to the plate) (5,810 lb (25.8 kN)); TJ4 on as built, 0.75x6+2, 0.75 in (19 mm) doubler (fused to the plate) (6,340 lb (28.2 kN)). 
Adopted: TJ4 carries a 0.5 in (12.7 mm) doubler, TJ12 carries a 0.75 in (19 mm) doubler; no thicker or wider base plate is adopted. A doubler is adopted only after three meshes; rows on fewer meshes are trials.

## Tipping and sliding

Hand check, the carriage as a rigid body on its base plate: the side force on the toe, as a share of the lifted load, at which the load's line of action leaves the base plate. The lever is the distance from the load to the base plate's edge; the height is the toe's top above the ground. The same share is the slope of the ground or of the beam's underside that produces it. Wood on steel is taken at a friction of 0.2, the low end of the published range of 0.2 to 0.6 and its value for wet wood [FRIC-WOOD-METAL], so where tipping needs more than that share the toe or the base slides first. The carriage's own weight is left out.

| build | toe | beam on the lip | direction | lever | toe's height | tips at this share of the load | first to go | limit as a slope |
|---|---|---|---|---|---|---|---|---|
| TJ4 | toe down | fully seated | sideways | 3 in (76.2 mm) | 1.62 in (41.1 mm) | 1.85 | slides at 0.3 | 11.3 deg |
| TJ4 | toe down | fully seated | forward, away from the mast | 3.25 in (82.5 mm) | 1.62 in (41.1 mm) | 2.00 | slides at 0.3 | 11.3 deg |
| TJ4 | toe down | on the outer third of the lip | sideways | 3 in (76.2 mm) | 1.62 in (41.1 mm) | 1.85 | slides at 0.3 | 11.3 deg |
| TJ4 | toe down | on the outer third of the lip | forward, away from the mast | 2.42 in (61.5 mm) | 1.62 in (41.1 mm) | 1.49 | slides at 0.3 | 11.3 deg |
| TJ4 | toe down | on one side third of the lip | sideways | 1 in (25.4 mm) | 1.62 in (41.1 mm) | 0.61 | slides at 0.3 | 11.3 deg |
| TJ4 | toe down | on one side third of the lip | forward, away from the mast | 3.25 in (82.5 mm) | 1.62 in (41.1 mm) | 2.00 | slides at 0.3 | 11.3 deg |
| TJ4 | full lift | fully seated | sideways | 3 in (76.2 mm) | 5.34 in (136 mm) | 0.56 | slides at 0.3 | 11.3 deg |
| TJ4 | full lift | fully seated | forward, away from the mast | 3.25 in (82.5 mm) | 5.34 in (136 mm) | 0.61 | slides at 0.3 | 11.3 deg |
| TJ4 | full lift | on the outer third of the lip | sideways | 3 in (76.2 mm) | 5.34 in (136 mm) | 0.56 | slides at 0.3 | 11.3 deg |
| TJ4 | full lift | on the outer third of the lip | forward, away from the mast | 2.42 in (61.5 mm) | 5.34 in (136 mm) | 0.45 | slides at 0.3 | 11.3 deg |
| TJ4 | full lift | on one side third of the lip | sideways | 1 in (25.4 mm) | 5.34 in (136 mm) | 0.19 | tips | 10.6 deg |
| TJ4 | full lift | on one side third of the lip | forward, away from the mast | 3.25 in (82.5 mm) | 5.34 in (136 mm) | 0.61 | slides at 0.3 | 11.3 deg |
| TJ4 | any height | anywhere on the lip | sideways, the carriage swinging about the mast (sleeve greased, ram seat dry) | 7.88 in (200 mm) | any | 0.39 | slides at 0.2 | 11.3 deg |
| TJ4 | any height | anywhere on the lip | sideways, the carriage swinging about the mast (sleeve and ram seat greased) | 7.88 in (200 mm) | any | 0.11 | swings | 6.2 deg |
| TJ12 | toe down | fully seated | sideways | 3 in (76.2 mm) | 1.62 in (41.1 mm) | 1.85 | slides at 0.3 | 11.3 deg |
| TJ12 | toe down | fully seated | forward, away from the mast | 3.5 in (88.9 mm) | 1.62 in (41.1 mm) | 2.15 | slides at 0.3 | 11.3 deg |
| TJ12 | toe down | on the outer third of the lip | sideways | 3 in (76.2 mm) | 1.62 in (41.1 mm) | 1.85 | slides at 0.3 | 11.3 deg |
| TJ12 | toe down | on the outer third of the lip | forward, away from the mast | 2.5 in (63.5 mm) | 1.62 in (41.1 mm) | 1.54 | slides at 0.3 | 11.3 deg |
| TJ12 | toe down | on one side third of the lip | sideways | 1 in (25.4 mm) | 1.62 in (41.1 mm) | 0.61 | slides at 0.3 | 11.3 deg |
| TJ12 | toe down | on one side third of the lip | forward, away from the mast | 3.5 in (88.9 mm) | 1.62 in (41.1 mm) | 2.15 | slides at 0.3 | 11.3 deg |
| TJ12 | full lift | fully seated | sideways | 3 in (76.2 mm) | 5.68 in (144 mm) | 0.53 | slides at 0.3 | 11.3 deg |
| TJ12 | full lift | fully seated | forward, away from the mast | 3.5 in (88.9 mm) | 5.68 in (144 mm) | 0.62 | slides at 0.3 | 11.3 deg |
| TJ12 | full lift | on the outer third of the lip | sideways | 3 in (76.2 mm) | 5.68 in (144 mm) | 0.53 | slides at 0.3 | 11.3 deg |
| TJ12 | full lift | on the outer third of the lip | forward, away from the mast | 2.5 in (63.5 mm) | 5.68 in (144 mm) | 0.44 | slides at 0.3 | 11.3 deg |
| TJ12 | full lift | on one side third of the lip | sideways | 1 in (25.4 mm) | 5.68 in (144 mm) | 0.18 | tips | 10 deg |
| TJ12 | full lift | on one side third of the lip | forward, away from the mast | 3.5 in (88.9 mm) | 5.68 in (144 mm) | 0.62 | slides at 0.3 | 11.3 deg |
| TJ12 | any height | anywhere on the lip | sideways, the carriage swinging about the mast (sleeve greased, ram seat dry) | 9.75 in (248 mm) | any | 0.40 | slides at 0.2 | 11.3 deg |
| TJ12 | any height | anywhere on the lip | sideways, the carriage swinging about the mast (sleeve and ram seat greased) | 9.75 in (248 mm) | any | 0.12 | swings | 6.6 deg |

Lowest: TJ4, any height, the beam anywhere on the lip, sideways, the carriage swinging about the mast (sleeve and ram seat greased): 0.11 of the load, a slope of 6.2 deg. Fully seated, the carriage slides before it tips in every case of tipping, at 0.2 of the load (11.3 deg). Seat the beam across the full width of the lip, keep the base plate level on its pad, and stop if the beam starts to walk sideways. The mast and sleeve are round, so nothing but friction stops the carriage swinging about the mast: with the ram's seat greased as well as the sleeve, a side force of 0.11 of the load turns it. Grease the mast, never the ram's seat; three ways to take this case away are sized below; none is in the build yet. Not in this check: the pad and the ground giving way under one edge, the carriage tilting in the sleeve's play, and the base plate bending; no solid model has pushed the carriage sideways yet.

## Stopping the swing

Hand sizing of three stops, for a side force on the toe of 0.3 of the rating with sleeve and ram seat both greased, so friction helps least. The stop takes the turning moment left after friction, as a force at its distance from the mast's axis. Guides: each angle is a cantilever off the base plate, pushed by the apron's edge near its top at full lift; its stress is that moment over the angle's section modulus, and its 1/4 in (6 mm) fillet is checked as a line group around the angle's foot against the allowable of [AISC360] J2.4. Back key: the bar as a beam between the base plate and the cap, pushed at mid-height. Square mast: the force is the moment over the tube's half-diagonal reach; no stress is worked out. Wet wood slides on the lip at 0.2 of the load, below what the stops are sized for; dry wood can hold up to 0.6, and the last column is the side force at which each stop itself reaches first yield. No other part of the carriage has been checked for side force. The guides' stress is the solid model's reading (case f23, below); the key and the square mast are hand figures.

| build | stop | what it is | moment to take | force on the stop | at | stress, share of first yield | weld, share of allowable | added steel | it needs | it costs | stop yields at this side share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TJ4 | guides | two pieces of 3 x 3 x 3/8 angle, 5 in tall, standing on the base plate one each side of the apron's foot, welded all around | 8,536 in-lb (964 N m) | 1,366 lb (6.1 kN) | 6.25 in (159 mm) from the mast's axis | 0.76 | 0.35 | 6.0 lb, $8.79 | a base plate at least 12.25 in wide under the apron, or the angles welded to the plate's edges on a 6 in plate | nothing in the load path changes; the carriage still lifts off the mast | 0.36 |
| TJ4 | back key | a 2.5 x 0.5 flat bar standing 1 in behind the sleeve from the base plate to a cap plate on the mast's top; two lugs on the sleeve straddle it | 8,536 in-lb (964 N m) | 3,104 lb (13.8 kN) | 2.75 in (70 mm) from the mast's axis | 0.66 | not worked out | 7.2 lb, $10.66 | a longer base plate behind the mast (the bar's foot), a cap plate, two lugs | the cap keeps the carriage on the mast for good; the lugs must clear the bar by less than the sleeve's play or the bar does nothing until the carriage has turned | 0.40 |
| TJ4 | square mast | mast of 2-1/2 x 2-1/2 x 1/4 square tube in a sleeve of 3 x 3 x 3/16 square tube | 8,536 in-lb (964 N m) | 4,242 lb (18.9 kN) | 2.01 in (51 mm) from the mast's axis | not worked out | not worked out | tube in place of pipe, not priced | tube with the weld seam ground flush inside the sleeve; mast section modulus 1.54 in3 against 1.00 in3 for the pipe | every solid model of mast, sleeve and their welds is for round pipe and would be run again; the play between the tubes is about three times the pipes' | not worked out |
| TJ12 | guides | two pieces of 3 x 3 x 3/8 angle, 5.5 in tall, standing on the base plate one each side of the apron's foot, welded all around | 10,461 in-lb (1,182 N m) | 1,328 lb (5.9 kN) | 7.88 in (200 mm) from the mast's axis | 0.74 | 0.37 | 6.6 lb, $9.67 | a base plate at least 12.25 in wide under the apron, or the angles welded to the plate's edges on a 6 in plate | nothing in the load path changes; the carriage still lifts off the mast | 0.36 |
| TJ12 | back key | a 2.5 x 0.5 flat bar standing 1 in behind the sleeve from the base plate to a cap plate on the mast's top; two lugs on the sleeve straddle it | 10,461 in-lb (1,182 N m) | 3,487 lb (15.5 kN) | 3.00 in (76 mm) from the mast's axis | 0.77 | not worked out | 7.6 lb, $11.13 | a longer base plate behind the mast (the bar's foot), a cap plate, two lugs | the cap keeps the carriage on the mast for good; the lugs must clear the bar by less than the sleeve's play or the bar does nothing until the carriage has turned | 0.35 |
| TJ12 | square mast | mast of 3 x 3 x 1/4 square tube in a sleeve of 3-1/2 x 3-1/2 x 3/16 square tube | 10,461 in-lb (1,182 N m) | 4,270 lb (19.0 kN) | 2.45 in (62 mm) from the mast's axis | not worked out | not worked out | tube in place of pipe, not priced | tube with the weld seam ground flush inside the sleeve; mast section modulus 2.33 in3 against 1.62 in3 for the pipe | every solid model of mast, sleeve and their welds is for round pipe and would be run again; the play between the tubes is about three times the pipes' | not worked out |

The guides are the lightest and leave every checked part as it is: 6.6 lb (2.99 kg) of angle, the weld at most 0.37 of its allowable. **The angle as sized (3 x 3 x 3/8 angle) reads up to 0.76 of first yield at the sizing force in the solid model, 3.7 times the hand figure.** A 2 x 2 x 1/4 angle, the first size, reads up to 1.43 and was dropped: it would bend before it stopped a push of 0.3 of the rating. A 2 x 2 x 3/8 angle, the size until 2026-12-26, reads up to 0.87 itself, but the root weld of the wing under it read over its allowable on its hardest inch at every wing length run ("Root of a wing" below); the wider angle spreads the push along the root. The guide is not in the lifting load path: it only limits how far the carriage can swing. They need room beside the apron, which a base plate as wide as the apron does not have; three ways to give it are compared below. The back key works at a short lever, so it is three times the steel and does nothing until the sleeve has turned through the lugs' clearance. A square mast stops the swing by its shape and gives up the solid models run so far.

### Mounting the guides

The guides as sized above, two pieces of 3 x 3 x 3/8 angle, fixed three ways to a base plate as wide as the apron. Hand checks only, at a side force of 0.3 of the rating with the sleeve and ram seat greased. The share columns are the stress over first yield (guide, plate) or over the weld's allowable; the stop's limit is the side force at which the weaker of the two reaches it. Added cost is whole sticks bought, against the build without guides. Tipping is the side force, as a share of the load, at which the carriage tips sideways at full lift with the beam fully seated (lever: half the footprint at the toe, over the toe's height).

| build | mount | what it is | guide, hand | guide, solid screening | joint | stop holds to side share | added weight | added cost, 1 / each of 4 | footprint at the toe | sideways tipping at full lift (now) |
|---|---|---|---|---|---|---|---|---|---|---|
| TJ4 | wide plate | the base plate made wide enough for the guides to stand on its top face beside the apron; base plate 14 in wide over its whole length (the guides need 12.375 in); the plate's own checks run again at that width | 0.20 | 0.76 | 0.35: fillet all around each guide's foot on the plate's face | 0.36 | 38.0 lb | $301.42 / $131.26 | 14.00 in (356 mm) | 1.31 (0.56) |
| TJ4 | wings | a short flat bar butt-welded (complete penetration, both faces) to each side edge of the base plate under the apron; a guide stands on each; two 9 in pieces of 0.75 x 3.5 flat bar; the plate stays 6 in wide | 0.20 | 0.76 | 0.39: the guide's foot filleted all around on the wing; the wing's root, a double-bevel groove 9 in long in the 0.75 in plates (throats 0.25 in at each face, axial plus bending through the thickness), at 0.39 of its allowable | 0.36 | 19.4 lb | $108.95 / $42.34 | 13.00 in (330 mm) | 1.22 (0.56) |
| TJ4 | edge welds | each guide's leg set against the base plate's side edge and welded to it, foot on the pad; no added plate; the fillets on a 3/4 in edge are short | 0.20 | 0.76 | 0.72: 0.25 in effective fillets: 3 in along the plate's top corner and 0.75 in down each end of the leg, as a line group turning about the plate's bottom corner; the leg stands 0.062 in off the plate's edge, so the fillets are made that much larger | 0.36 | 6.9 lb | $48.54 / $12.13 | 12.12 in (308 mm) | 1.14 (0.56) |
| TJ12 | wide plate | the base plate made wide enough for the guides to stand on its top face beside the apron; base plate 14 in wide over its whole length (the guides need 12.375 in); the plate's own checks run again at that width | 0.21 | 0.74 | 0.37: fillet all around each guide's foot on the plate's face | 0.36 | 50.8 lb | $290.17 / $91.68 | 14.00 in (356 mm) | 1.23 (0.53) |
| TJ12 | wings | a short flat bar butt-welded (complete penetration, both faces) to each side edge of the base plate under the apron; a guide stands on each; two 9 in pieces of 0.75 x 3.5 flat bar; the plate stays 6 in wide | 0.21 | 0.74 | 0.41: the guide's foot filleted all around on the wing; the wing's root, a double-bevel groove 9 in long in the 0.75 in plates (throats 0.25 in at each face, axial plus bending through the thickness), at 0.41 of its allowable | 0.36 | 20.0 lb | $108.95 / $42.34 | 13.00 in (330 mm) | 1.14 (0.53) |
| TJ12 | edge welds | each guide's leg set against the base plate's side edge and welded to it, foot on the pad; no added plate; the fillets on a 3/4 in edge are short | 0.21 | 0.74 | 0.74: 0.25 in effective fillets: 3 in along the plate's top corner and 0.75 in down each end of the leg, as a line group turning about the plate's bottom corner; the leg stands 0.062 in off the plate's edge, so the fillets are made that much larger | 0.36 | 7.5 lb | $48.54 / $24.27 | 12.12 in (308 mm) | 1.07 (0.53) |

Edge welds are the cheapest and fail first: the fillets on a 0.75 in (19 mm) edge reach their allowable at 0.72 to 0.74 of it at the sizing force. The wide plate and the wings hold the same (the guide's own foot weld governs both), and both widen the footprint; the wide plate adds 38 to 51 lb (227 N), the wings 19 lb (85 N). Both builds use the wings.

### Solid check of a guide

Solid case f23 (`analysis/03_solid_fea.py`): one angle with its rolled fillet standing on its wing, the apron's edge pushing on the inside of one leg over the top 1 in (25.4 mm), as at full lift, at the leg's middle or at its heel. Linear, quadratic tetrahedra; read 3 mm clear of the foot. The hand figure is the push times its height over the angle's section modulus. The solid reads higher because the push is on one leg, off the angle's shear center: the leg bends across its width and the angle twists, and the stress follows the leg's thickness, not its length.

| angle | build | pushed at | reading near the foot, per 1,000 lb (454 kg) of push, by mesh | share of first yield at the sizing force (finest mesh) |
|---|---|---|---|---|
| 2 x 2 x 0.25 | TJ12 | center | 36,138 psi (249 MPa) at 0.06 in (1.5 mm), 36,999 psi (255 MPa) at 0.05 in (1.3 mm), 37,696 psi (260 MPa) at 0.04 in (1 mm) | 1.39 |
| 2 x 2 x 0.25 | TJ4 | center | 34,347 psi (237 MPa) at 0.06 in (1.5 mm), 35,276 psi (243 MPa) at 0.05 in (1.3 mm), 36,487 psi (252 MPa) at 0.04 in (1 mm) | 1.38 |
| 2 x 2 x 0.25 | TJ4 | heel | 30,477 psi (210 MPa) at 0.06 in (1.5 mm) | 1.16 |
| 2 x 2 x 0.375 | TJ12 | center | 25,921 psi (179 MPa) at 0.06 in (1.5 mm), 24,769 psi (171 MPa) at 0.05 in (1.3 mm), 22,515 psi (155 MPa) at 0.04 in (1 mm), 22,425 psi (155 MPa) at 0.035 in (0.9 mm), 22,105 psi (152 MPa) at 0.03 in (0.8 mm) | 0.82 |
| 2 x 2 x 0.375 | TJ12 | heel | 21,618 psi (149 MPa) at 0.05 in (1.3 mm), 22,798 psi (157 MPa) at 0.04 in (1 mm) | 0.84 |
| 2 x 2 x 0.375 | TJ4 | center | 21,934 psi (151 MPa) at 0.06 in (1.5 mm), 22,560 psi (156 MPa) at 0.05 in (1.3 mm), 21,258 psi (147 MPa) at 0.04 in (1 mm) | 0.81 |
| 2 x 2 x 0.375 | TJ4 | heel | 23,696 psi (163 MPa) at 0.06 in (1.5 mm), 20,187 psi (139 MPa) at 0.05 in (1.3 mm), 20,640 psi (142 MPa) at 0.04 in (1 mm) | 0.78 |
| 3 x 3 x 0.375 | TJ12 | center | 18,729 psi (129 MPa) at 0.06 in (1.5 mm), 19,021 psi (131 MPa) at 0.05 in (1.3 mm) | 0.70 |
| 3 x 3 x 0.375 | TJ12 | heel | 20,088 psi (139 MPa) at 0.06 in (1.5 mm), 18,666 psi (129 MPa) at 0.05 in (1.3 mm) | 0.69 |
| 3 x 3 x 0.375 | TJ4 | center | 17,527 psi (121 MPa) at 0.06 in (1.5 mm), 17,422 psi (120 MPa) at 0.05 in (1.3 mm) | 0.66 |
| 3 x 3 x 0.375 | TJ4 | heel | 17,546 psi (121 MPa) at 0.06 in (1.5 mm), 17,373 psi (120 MPa) at 0.05 in (1.3 mm) | 0.66 |

Method: solid FE, CalculiX, meshes as listed (nodes in `results/tables/fea_toe_guides.csv`); compared with the hand figure above. The page's figure for each angle (`toe.GUIDE_SOLID`) is the highest reading at its two finest meshes, both builds, either push: 2 x 2 x 1/4: 37,700 psi (260 MPa), 2 x 2 x 3/8: 22,800 psi (157 MPa), 3 x 3 x 3/8: 20,100 psi (139 MPa). The same guides were also modeled in a second program; see `solidworks/comparison/README.md`.

### Root of a wing

The same case with the wing's root modeled as its groove weld (bevels and cover fillets only, as the builder's welder makes it), and the force through the root read inch by inch. Two readings of the hardest inch are printed. *Fixed inches* cuts the root into 1 in (25.4 mm) bands from one end; *moving inch* slides the same 1 in (25.4 mm) window along the root in 0.1 in (2.5 mm) steps and takes the highest. The fixed bands split a peak that falls on a band's edge, which happens for wings an odd number of inches long, so they read low there; the moving inch is the figure to use. Shares are of the weld's allowable at the sizing force on the guide.

| build | wing | guide angle | pushed at | fixed inches, share by mesh | moving inch, share | moving inch centered at |
|---|---|---|---|---|---|---|
| TJ12 | 5 in (127 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 1.11 at 0.06 in (1.5 mm), 1.13 at 0.05 in (1.3 mm) | 1.28 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 5 in (127 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 1.16 at 0.06 in (1.5 mm), 1.17 at 0.05 in (1.3 mm) | 1.31 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 7 in (178 mm) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | heel | 1.03 at 0.06 in (1.5 mm) | 1.06 at 0.06 in (1.5 mm) | -1.2 in from the wing's middle |
| TJ12 | 7 in (178 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.97 at 0.06 in (1.5 mm), 0.98 at 0.05 in (1.3 mm) | 1.12 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 7 in (178 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 1.02 at 0.06 in (1.5 mm), 1.02 at 0.05 in (1.3 mm) | 1.16 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 9 in (229 mm) (as defined) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | center | 0.87 at 0.06 in (1.5 mm) | 0.88 at 0.06 in (1.5 mm) | -1.1 in from the wing's middle |
| TJ12 | 9 in (229 mm) (as defined) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | heel | 0.94 at 0.06 in (1.5 mm), 0.92 at 0.05 in (1.3 mm), 0.94 at 0.042 in (1.1 mm), 0.94 at 0.036 in (0.9 mm) | 0.94 at 0.036 in (0.9 mm) | -1.0 in from the wing's middle |
| TJ12 | 9 in (229 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.92 at 0.06 in (1.5 mm), 0.91 at 0.05 in (1.3 mm) | 1.05 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 9 in (229 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 0.96 at 0.06 in (1.5 mm), 0.95 at 0.05 in (1.3 mm), 0.97 at 0.042 in (1.1 mm), 0.99 at 0.036 in (0.9 mm) | 1.09 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 9 in (229 mm) | 4 x 4 x 3/8 in (102 x 102 x 9.5 mm) | heel | 0.83 at 0.06 in (1.5 mm) | 0.92 at 0.06 in (1.5 mm) | -1.8 in from the wing's middle |
| TJ12 | 10 in (254 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 1.03 at 0.06 in (1.5 mm) | 1.03 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 10 in (254 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 1.06 at 0.06 in (1.5 mm), 1.04 at 0.042 in (1.1 mm) | 1.06 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ12 | 11 in (279 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.90 at 0.06 in (1.5 mm) | 1.03 at 0.06 in (1.5 mm) | -0.7 in from the wing's middle |
| TJ12 | 11 in (279 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 0.92 at 0.06 in (1.5 mm), 0.94 at 0.042 in (1.1 mm) | 1.08 at 0.06 in (1.5 mm) | -0.7 in from the wing's middle |
| TJ4 | 5 in (127 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 1.04 at 0.06 in (1.5 mm), 1.05 at 0.05 in (1.3 mm) | 1.19 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 5 in (127 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 1.09 at 0.06 in (1.5 mm), 1.10 at 0.05 in (1.3 mm) | 1.23 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 7 in (178 mm) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | heel | 0.97 at 0.06 in (1.5 mm), 0.98 at 0.05 in (1.3 mm) | 0.99 at 0.05 in (1.3 mm) | -1.2 in from the wing's middle |
| TJ4 | 7 in (178 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.91 at 0.06 in (1.5 mm), 0.92 at 0.05 in (1.3 mm) | 1.05 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 7 in (178 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 0.95 at 0.06 in (1.5 mm), 0.96 at 0.05 in (1.3 mm) | 1.09 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 9 in (229 mm) (as defined) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | center | 0.81 at 0.06 in (1.5 mm) | 0.81 at 0.06 in (1.5 mm) | -1.1 in from the wing's middle |
| TJ4 | 9 in (229 mm) (as defined) | 3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) (as defined) | heel | 0.88 at 0.06 in (1.5 mm), 0.87 at 0.05 in (1.3 mm), 0.89 at 0.042 in (1.1 mm) | 0.90 at 0.042 in (1.1 mm) | -1.0 in from the wing's middle |
| TJ4 | 9 in (229 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.86 at 0.06 in (1.5 mm), 0.86 at 0.05 in (1.3 mm) | 0.99 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 9 in (229 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 0.90 at 0.06 in (1.5 mm), 0.89 at 0.05 in (1.3 mm) | 1.03 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 9 in (229 mm) | 4 x 4 x 3/8 in (102 x 102 x 9.5 mm) | heel | 0.78 at 0.06 in (1.5 mm) | 0.87 at 0.06 in (1.5 mm) | -1.8 in from the wing's middle |
| TJ4 | 10 in (254 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.96 at 0.06 in (1.5 mm) | 0.97 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 10 in (254 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 1.00 at 0.06 in (1.5 mm) | 1.00 at 0.06 in (1.5 mm) | -0.5 in from the wing's middle |
| TJ4 | 11 in (279 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | center | 0.84 at 0.06 in (1.5 mm) | 0.97 at 0.06 in (1.5 mm) | -0.7 in from the wing's middle |
| TJ4 | 11 in (279 mm) | 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) | heel | 0.87 at 0.06 in (1.5 mm) | 1.01 at 0.06 in (1.5 mm) | -0.7 in from the wing's middle |

Method: solid FE (case f23 with its root option), linear, quadratic tetrahedra, meshes as listed; nodal forces through the root summed per inch and put on the weld's throat with their moment about the root's middle (`results/tables/fea_toe_guides_root.csv`; the force through the root is printed there and sums to the push). The even hand figure is in the same table. **With the push at the heel the moving inch is over the weld's allowable on: TJ12 with a 5 in (127 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.31); TJ12 with a 7 in (178 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.16); TJ12 with a 7 in (178 mm) wing (1.06); TJ12 with a 9 in (229 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.09); TJ12 with a 10 in (254 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.06); TJ12 with a 11 in (279 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.08); TJ4 with a 5 in (127 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.23); TJ4 with a 7 in (178 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.09); TJ4 with a 9 in (229 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.03); TJ4 with a 10 in (254 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.00); TJ4 with a 11 in (279 mm) wing and 2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) guides (1.01).** Under it: TJ12 as defined (0.94); TJ12 with a 9 in (229 mm) wing and 4 x 4 x 3/8 in (102 x 102 x 9.5 mm) guides (0.92); TJ4 with a 7 in (178 mm) wing (0.99); TJ4 as defined (0.90); TJ4 with a 9 in (229 mm) wing and 4 x 4 x 3/8 in (102 x 102 x 9.5 mm) guides (0.87). A longer wing lowers the reading by less with each added inch, because the push enters the root over a short length near the guide. A guide angle with longer legs spreads the push over more of the root and lowers it further; such an angle is a trial: its own stress is in the solid check of a guide above, and its fit beside the apron has not been checked. The moving inch has been read on one mesh only; the fixed inches rise a few hundredths with each finer mesh. The guide is not in the lifting load path, so none of this changes a rating. The rows of the first guide design (2 x 2 x 3/8 in (50.8 x 50.8 x 9.5 mm) angles, 5 in (127 mm) wings) are kept above; the builds as defined read under the allowable.

## Why these sizes

From a search over stock sizes: mast pipe 2, 2-1/2 or 3 in (76.2 mm); sleeve 6, 8 or 10 in (254 mm); arms 3 x 3/8, 4 x 3/8 or 4 x 1/2; front bar 4 or 6 in (152 mm) wide, 1/2 or 3/4 thick; lip 1-1/2 to 3 in (76.2 mm); base bar 6 or 8 in (203 mm) wide, 3/8 to 3/4 thick, running 0 to 6 in (152 mm) beyond the toe. Kept: every combination that rates at least the target and whose dry sleeve does not lock on the mast. Cheapest first:

| build | rank | each of 4 | weight | rating | governed by | mast | sleeve | arms | front bar | lip | base bar | base beyond the toe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TJ4 | 1 of 96 | $174.65 | 56 lb (249 N) | 5,678 lb (25.3 kN) | toe on the beam's underside: side-grain bearing | 2-1/2" Sch 40 | 8 in (203 mm) | 4 x 0.375 | 6 x 0.75 | 2.5 in (63.5 mm) | 6 x 0.75 | 2 in (50.8 mm) |
| TJ4 | 2 of 96 | $174.65 | 57 lb (254 N) | 5,678 lb (25.3 kN) | toe on the beam's underside: side-grain bearing | 2-1/2" Sch 40 | 10 in (254 mm) | 4 x 0.375 | 6 x 0.75 | 2.5 in (63.5 mm) | 6 x 0.75 | 2 in (50.8 mm) |
| TJ4 | 3 of 96 | $174.65 | 57 lb (254 N) | 5,587 lb (24.9 kN) | mast to base plate: fillet all around | 2-1/2" Sch 40 | 8 in (203 mm) | 4 x 0.375 | 6 x 0.75 | 3 in (76.2 mm) | 6 x 0.75 | 2 in (50.8 mm) |
| TJ4 | 4 of 96 | $174.65 | 59 lb (262 N) | 5,587 lb (24.9 kN) | mast to base plate: fillet all around | 2-1/2" Sch 40 | 10 in (254 mm) | 4 x 0.375 | 6 x 0.75 | 3 in (76.2 mm) | 6 x 0.75 | 2 in (50.8 mm) |
| TJ4 | 5 of 96 | $174.65 | 59 lb (262 N) | 5,678 lb (25.3 kN) | toe on the beam's underside: side-grain bearing | 2-1/2" Sch 40 | 8 in (203 mm) | 4 x 0.375 | 6 x 0.75 | 2.5 in (63.5 mm) | 6 x 0.75 | 4 in (102 mm) |

What the search showed:

- **No size searched brings TJ12 to its target with welds a small welder can make.** The toe-to-apron groove, counted only to its bevels and cover fillets, holds 5,839 lb (26.0 kN). The build is kept as defined and shown short of its target.
- **The wood sets the toe.** Wet side-grain bearing is low, so the lip has to be as long as a 4x beam allows (3 in (76.2 mm)) and 6 in (152 mm) wide; a short lip keeps the steel small and cannot carry the load.
- **A long lip needs a 3/4 in (19 mm) front bar.** With a 1/2 in (12.7 mm) apron and toe, bending through the plate's thickness limits both below the targets.
- **The toe-to-apron joint needs a groove weld.** Two plain fillets carry about a third of what the apron can. The foot of the apron is beveled from both faces and filled in passes, and rated as a partial-penetration groove, so a small welder that cannot burn through the middle still makes it.
- **The mast's weld governs before the mast.** A fillet as large as the pipe's wall, all around, on a 2-1/2 or 3 in (76.2 mm) pipe; a 2 in (50.8 mm) mast is too small for either build.
- **The base plate is thick.** The load's line is at the toe, so the pad pushes up on the plate in front of the jack; a 1/2 in (12.7 mm) plate yields there.

## Cut list

### TJ4

| # | part | stock | cut | qty | weight | what it is |
|---|---|---|---|---|---|---|
| 1 | base plate | flat bar 3/4 x 6 | 13-1/2 in (343 mm) | 1 | 17.2 lb (77 N) | 6 x 0.75 flat bar |
| 2 | doubler | flat bar 1/2 x 6 | 8 in (203 mm) | 1 | 6.8 lb (30 N) | 6 x 0.5 flat bar on top of the base plate, from its back end to the jack's front edge; the mast and the jack stand on it |
| 3 | mast | 2-1/2" Sch 40 pipe | 15-7/8 in (403 mm) | 1 | 7.7 lb (34 N) | 2-1/2" Sch 40 pipe, both ends square |
| 4 | sleeve | 3" Sch 40 pipe | 8 in (203 mm) | 1 | 5.1 lb (23 N) | 3" Sch 40 pipe, both ends square, bore deburred |
| 5 | arm | flat bar 3/8 x 4 | 7-5/8 in (194 mm) | 2 | 6.5 lb (29 N) | 4 x 0.375 flat bar, on edge |
| 6 | apron | flat bar 3/4 x 6 | 11-1/4 in (286 mm) | 1 | 14.4 lb (64 N) | 6 x 0.75 flat bar, hanging in front of the jack |
| 7 | toe plate | flat bar 3/4 x 6 | 3-1/4 in (83 mm) | 1 | 4.2 lb (19 N) | 6 x 0.75 flat bar, under the apron's foot |
| 8 | seat plate | flat bar 3/8 x 4 | 4-1/4 in (108 mm) | 1 | 1.8 lb (8 N) | 4 x 3/8 flat bar across the underside of the arms; the ram bears on it |
| 9 | sleeve collar | 3-1/2" Sch 40 pipe | 1-1/2 in (38 mm) | 2 | 2.3 lb (10 N) | 3-1/2" Sch 40 pipe, a ring 1.5 in (38.1 mm) long slid over each end of the sleeve, flush with it, welded both edges |
| 10 | wing | flat bar 3/4 x 3.5 | 9 in (229 mm) | 2 | 13.4 lb (60 N) | 3.5 x 0.75 flat bar, butt-welded through its thickness to the base plate's side edge under the apron, flush top and bottom |
| 11 | guide | angle 3 x 3 x 3/8 | 5 in (127 mm) | 2 | 6.0 lb (27 N) | 3 x 3 x 3/8 angle, standing on the wing beside the apron's foot, one leg 0.0625 in (1.6 mm) clear of the apron, welded all around its foot |

| to buy | for 1 | cost | for 4 | cost | price | source |
|---|---|---|---|---|---|---|
| flat bar 3/4 x 6 | 1 x 4 ft | $103.56 | 1 x 10 ft | $225.12 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| flat bar 1/2 x 6 | 1 x 10 ft | $149.84 | 1 x 10 ft | $149.84 | listed | [SSLP] |
| 2-1/2" Sch 40 pipe | 1 x 10.5 ft | $121.78 | 1 x 10.5 ft | $121.78 | listed | [SSLP] |
| 3" Sch 40 pipe | 1 x 10.5 ft | $155.59 | 1 x 10.5 ft | $155.59 | listed | [SSLP] |
| flat bar 3/8 x 4 | 1 x 4 ft | $41.75 | 1 x 10 ft | $76.15 | listed | [SSLP] |
| 3-1/2" Sch 40 pipe | 1 x 0.5 ft | $25.00 | 3 x 0.5 ft | $75.00 | estimate | [FERG-NIP] |
| flat bar 3/4 x 3.5 | 1 x 4 ft | $60.41 | 2 x 4 ft | $120.82 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| angle 3 x 3 x 3/8 | 1 x 4 ft | $48.54 | 1 x 4 ft | $48.54 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| Pittsburgh 4 ton bottle jack, Harbor Freight item 56684 | 1 each | $29.99 | 4 each | $119.96 | listed | [HF-BJ4] |

### TJ12

| # | part | stock | cut | qty | weight | what it is |
|---|---|---|---|---|---|---|
| 1 | base plate | flat bar 3/4 x 6 | 16 in (406 mm) | 1 | 20.4 lb (91 N) | 6 x 0.75 flat bar |
| 2 | doubler | flat bar 3/4 x 6 | 10 in (254 mm) | 1 | 12.8 lb (57 N) | 6 x 0.75 flat bar on top of the base plate, from its back end to the jack's front edge; the mast and the jack stand on it |
| 3 | mast | 3" Sch 40 pipe | 16-1/2 in (419 mm) | 1 | 10.4 lb (46 N) | 3" Sch 40 pipe, both ends square |
| 4 | sleeve | 3-1/2" Sch 40 pipe | 8 in (203 mm) | 1 | 6.1 lb (27 N) | 3-1/2" Sch 40 pipe, both ends square, bore deburred |
| 5 | arm | flat bar 3/8 x 4 | 9-1/2 in (241 mm) | 2 | 8.1 lb (36 N) | 4 x 0.375 flat bar, on edge |
| 6 | apron | flat bar 3/4 x 6 | 11-7/8 in (302 mm) | 1 | 15.2 lb (68 N) | 6 x 0.75 flat bar, hanging in front of the jack |
| 7 | toe plate | flat bar 3/4 x 6 | 3-3/4 in (95 mm) | 1 | 4.8 lb (21 N) | 6 x 0.75 flat bar, under the apron's foot |
| 8 | seat plate | flat bar 3/8 x 4 | 4-3/4 in (121 mm) | 1 | 2.0 lb (9 N) | 4 x 3/8 flat bar across the underside of the arms; the ram bears on it |
| 9 | sleeve collar | 4" Sch 40 pipe | 1-1/2 in (38 mm) | 2 | 2.7 lb (12 N) | 4" Sch 40 pipe, a ring 1.5 in (38.1 mm) long slid over each end of the sleeve, flush with it, welded both edges |
| 10 | wing | flat bar 3/4 x 3.5 | 9 in (229 mm) | 2 | 13.4 lb (60 N) | 3.5 x 0.75 flat bar, butt-welded through its thickness to the base plate's side edge under the apron, flush top and bottom |
| 11 | guide | angle 3 x 3 x 3/8 | 5-1/2 in (140 mm) | 2 | 6.6 lb (29 N) | 3 x 3 x 3/8 angle, standing on the wing beside the apron's foot, one leg 0.0625 in (1.6 mm) clear of the apron, welded all around its foot |

| to buy | for 1 | cost | for 4 | cost | price | source |
|---|---|---|---|---|---|---|
| flat bar 3/4 x 6 | 1 x 4 ft | $103.56 | 4 x 4 ft | $414.24 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| 3" Sch 40 pipe | 1 x 10.5 ft | $155.59 | 1 x 10.5 ft | $155.59 | listed | [SSLP] |
| 3-1/2" Sch 40 pipe | 1 x 10.5 ft | $196.09 | 1 x 10.5 ft | $196.09 | estimate | [by weight at the 2 to 3 in pipe price] |
| flat bar 3/8 x 4 | 1 x 4 ft | $41.75 | 1 x 10 ft | $76.15 | listed | [SSLP] |
| 4" Sch 40 pipe | 1 x 0.5 ft | $29.31 | 3 x 0.5 ft | $87.93 | estimate | [4 x 6 in black nipple, by weight from the 3 x 6 in nipple's $20.59 (Zoro G2606371)] |
| flat bar 3/4 x 3.5 | 1 x 4 ft | $60.41 | 2 x 4 ft | $120.82 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| angle 3 x 3 x 3/8 | 1 x 4 ft | $48.54 | 1 x 4 ft | $48.54 | estimate | [by weight at the 1/2 x 6 flat price, +15 % for a 4 ft cut] |
| Pittsburgh 12 ton low-profile bottle jack, Harbor Freight item 56738 | 1 each | $39.99 | 4 each | $159.96 | estimate | [HF-BJ12] |

Steel from a Houston steel yard that sells cut lengths over the counter ([SSLP] in [`bibliography.md`](../bibliography.md)); 3/4 in (19 mm) flat bar and 3-1/2 in (88.9 mm) pipe are priced by weight (estimate) until a listing is read. The bottle jacks are Harbor Freight store items ([HF-BJ4], [HF-BJ12]).

### Fabrication sheets and solid model

| build | sheets to print | solid model | steel in the model | steel in the cut list |
|---|---|---|---|---|
| TJ4 | [US Letter](../fab/TJ4_letter.pdf), [A4](../fab/TJ4_a4.pdf) (3 sheets: arrangement, cut list, build steps) | [`cad/step/toe_TJ4.step`](../../cad/step/toe_TJ4.step) | 85 lb (379 N) | 85 lb (379 N) |
| TJ12 | [US Letter](../fab/TJ12_letter.pdf), [A4](../fab/TJ12_a4.pdf) (3 sheets: arrangement, cut list, build steps) | [`cad/step/toe_TJ12.step`](../../cad/step/toe_TJ12.step) | 102 lb (455 N) | 102 lb (455 N) |

The sheets and the STEP assembly are made from the same definition as this page (`osj/tools/toe_cad.py`, `osj/tools/toe_fab.py`); the model's weight against the cut list's is the check that they agree. The jack in the model is an outline, not the maker's geometry.

## Build steps

The welds are sized for a small stick or flux-cored welder (about 70 A, 3/32 in (2.4 mm) rods or 0.030 in (0.8 mm) wire): fillets over 3/16 in (4.8 mm) and both groove joints are laid in passes, slag cleaned between passes; no weld is counted for penetration past its bevel.

1. **Measure the jack.** Base length and width, height with the ram and screw down, where the ram sits on the base, and the hydraulic stroke. If any differs from the table above, stop: the cut list is for the jack as listed.
2. **Cut** every piece. Square both ends of both pipes; deburr the sleeve's bore so it slides on the mast.
2a. **Doubler** (TJ4): lay the doubler on the base plate, flush with its back end and both sides, clamp it flat, and weld it all around with 0.25 in (6.3 mm) fillets (the front edge, at the jack's front, included). The mast and the jack stand on the doubler, not on the plate.
2b. **Wings:** bevel one long edge of each wing 45 deg from both faces, 0.375 in (9.5 mm) deep each side, to a sharp edge. Butt each wing against a side edge of the base plate, top and bottom flush, 9 in (229 mm) long along the plate and centered on where its guide will stand: from 6 in (152 mm) behind the line of the apron's front face to 3 in (76.2 mm) ahead of it. Clamp both to a flat table and fill both bevels in passes, alternating sides. Grind the underside flush so the plate sits flat on its pad.
3. **Mast:** stand the mast square on the base plate (on the doubler, where there is one) at its place behind the jack, tack at four points, check square both ways, then weld all around with a fillet as large as the pipe's wall, in two passes.
3a. **Sleeve collars:** slide one collar over each end of the sleeve, flush with the sleeve's end, and weld each collar to the sleeve with a 3/16 in (4.8 mm) fillet on both edges. The collars are cut from the next pipe size up; one 6" Sch 40 black nipple gives both (TJ4: 3-1/2" [FERG-NIP]; TJ12: 4", priced by weight), and a threaded end may stay on a collar's outside. Do not use galvanized pipe: zinc must not be welded. The collar's bore is 0.013 in (0.3 mm) bigger than the sleeve on the radius: file down any weld seam inside it until it slides on. Clean the sleeve's bore of spatter afterwards so it still slides on the mast.
4. **Arms to sleeve:** clamp the two arms on edge against the sides of the sleeve, flush with its top end, parallel and level; weld each arm to the sleeve with a 1/4 in (6.3 mm) fillet along the top and bottom edges of the arm.
5. **Seat plate:** weld it across the underside of the arms, centered where the ram will be, 1/4 in (6.3 mm) fillet all around each arm. Its underside is the face the ram pushes on: keep it flat and free of spatter.
6. **Apron:** bevel the foot of the apron 45 deg on both faces, 0.375 in (9.5 mm) deep each side, to a sharp edge. Butt the arms' front ends against the back of the apron at its top, square, and weld each arm to it with 1/4 in (6.3 mm) fillets on both sides.
7. **Toe:** set the apron's beveled foot on the back end of the toe plate, square, the toe pointing forward. Fill each bevel in passes, root first, alternating sides to keep the apron square, and finish with a 1/4 in (6.3 mm) cover fillet each side. The check counts only the bevels and the cover fillets, with 1/8 in (3.2 mm) taken off each side's throat, so the middle need not fuse. This is the joint the tool depends on: no undercut, no cold lap; grind out and reweld anything doubtful.
8. **Fit:** slide the sleeve onto the mast, stand the jack on the base plate under the seat plate, and check that the toe clears the base plate by 1/8 in (3.2 mm) with the jack down and that the frame runs up the mast without binding.
8a. **Guides:** with the jack down and the frame on the mast, stand a guide on each wing beside the apron's foot: the leg that stands out flush with the apron's front face, the other leg running back along the apron's side with a 0.0625 in (1.6 mm) shim between. Nothing of a guide stands in front of the apron's face, where the beam is. Weld each guide's foot all around with 0.25 in (6.3 mm) fillets, in passes. Take out the shims and run the frame up and down: the apron must slide between the guides without binding.
9. **Finish:** paint everything except the mast and the sleeve's bore; grease those.

## Use steps

1. Lay the pad on level ground, its front edge under the beam: two 2x8 side by side, 24 in (610 mm) long, along the base plate, on firm ground; on clay, and on soft ground of any kind, the site kit's pad B or pad C ([`site_kit.md`](../site_kit.md)), chosen from the carriage's table on [`soil.md`](../soil.md) for the load and the soil. On the worst Houston clay that is pad C for a lift up to 4,910 lb (21.8 kN) and a shared lift (more jacks) beyond it.
2. Set the base plate on the pad with the toe under the beam as far as it will go, the frame square to the beam, between joists. Grease the mast.
3. Pump until the toe takes load. Check that the base plate sits flat, the mast is plumb and the toe is fully under the beam's edge.
4. Lift in short strokes. Follow the beam up with a crib or packers beside the jack, never more than 1/2 in (12.7 mm) behind.
5. Stop before the end of the jack's stroke. Set the crib or a screw jack to carry the load, lower the bottle jack, and take the carriage out.
6. Never leave load on it, never work under a beam it alone holds, and never use the jack's extension screw to gain height under the seat plate.

## What is not done

- Not built and not tested. The solid models are linear, coarse, and treat every weld as full strength.
- The sleeve's edges bearing on the mast (a line contact), the sleeve's play, and the jack's own base, ram and seals under any side load the play allows.
- The beam: lifted on 3 in (76.2 mm) of its edge it can split or roll; that check is not made.
- Sideways stability across the base plate, and use on a slope.
- The jack's real dimensions: the ram's place on the base and the stroke are assumed, and the 12 ton jack's regular price was not read (a member coupon price was).
- The guides are new on 2026-12-26 (3 x 3 x 3/8 in (76.2 x 76.2 x 9.5 mm) angles on 9 in (229 mm) wings, set behind the apron's front face). The fillet around the wider foot is checked by hand only; the guide's long leg now runs beside the arms at the same clearance as beside the apron, and the arms' edges against it are not checked; no carriage has been built with them.
- TJ4's rating is held while the mast wall's reading under the sleeve's real play is looked at: on a trial build its highest node keeps rising with a finer mesh while the mean over a 1/2 in (12.7 mm) patch around it eases. Rereads of the kept results are not back.
- The trial builds (front bar, arms, sleeve length, collars) are on two meshes at most and none is adopted.
- A version with no welds was screened by hand and is a different tool: it needs a square mast, a sleeve built of two cheek plates with cross bolts in place of the pipe, and a rolled angle for the toe. None of the solid models here apply to it; it is not a build.
